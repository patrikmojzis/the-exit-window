from __future__ import annotations

import unittest

from exit_window import ExitWindowGame, GameConfig, Order
from exit_window.api import GameService, _query_bool
from exit_window.sim import run_game


class EngineTests(unittest.TestCase):
    def test_legal_action_validation_blocks_bad_posture(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=1)
        self.assertNotIn("exit_prepare", {option.action for option in game.legal_actions("a")})
        starting_cash = game.players["a"].cash

        with self.assertRaises(ValueError):
            game.play_turn(
                [
                    Order("a", "subsidized_dump", "standard"),
                    Order("b", "stabilize", "standard"),
                ]
            )

        self.assertEqual(game.world.turn, 0)
        self.assertEqual(game.players["a"].cash, starting_cash)

    def test_simultaneous_orders_validate_before_any_mutation(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=2)
        starting = game.players["a"].to_dict()

        with self.assertRaises(ValueError):
            game.play_turn(
                [
                    Order("a", "toxic_capital", "standard"),
                    Order("b", "diligence_leak", "standard"),
                ]
            )

        self.assertEqual(game.world.turn, 0)
        self.assertEqual(game.players["a"].to_dict(), starting)

    def test_demand_allocation_respects_appeal_and_capacity(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=3)
        game.world.demand_base = 8
        game.players["a"].capacity = 8
        game.players["a"].quality = 5
        game.players["a"].brand = 5
        game.players["b"].capacity = 8

        game.play_turn([Order("a", "stabilize", "standard"), Order("b", "stabilize", "standard")])

        self.assertGreater(game.players["a"].last_real_units, game.players["b"].last_real_units)
        self.assertLessEqual(game.players["a"].last_real_units, game.players["a"].capacity)
        self.assertLessEqual(game.players["b"].last_real_units, game.players["b"].capacity)

    def test_event_queueing_is_pressure_driven(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=4)
        game.world.capital_heat = 8
        game.world.public_trust = 1
        game.players["a"].clean_debt = 30
        game.players["b"].toxic_debt = 30

        game._queue_next_event()

        self.assertEqual(game.world.queued_event, "rate_shock")

    def test_debt_service_can_push_player_into_default(self) -> None:
        config = GameConfig(stress_default_threshold=1.0, debt_default_threshold=10.0)
        game = ExitWindowGame(["a", "b"], seed=5, config=config)
        game.players["a"].clean_debt = 12

        game.play_turn([Order("a", "stabilize", "standard"), Order("b", "stabilize", "standard")])

        self.assertGreaterEqual(game.players["a"].default_count, 1)
        self.assertGreater(game.players["a"].stress, 0)

    def test_diligence_leak_success_and_backfire(self) -> None:
        dirty = ExitWindowGame(["attacker", "target"], seed=6)
        dirty.players["target"].risk = 3
        dirty.players["target"].toxic_debt = 16

        dirty.play_turn(
            [
                Order("attacker", "diligence_leak", target_id="target"),
                Order("target", "stabilize"),
            ]
        )

        self.assertEqual(dirty.players["target"].diligence_hits, 1)
        self.assertEqual(dirty.players["target"].brand, 0)

        clean = ExitWindowGame(["attacker", "target"], seed=7)
        clean.play_turn(
            [
                Order("attacker", "diligence_leak", target_id="target"),
                Order("target", "stabilize"),
            ]
        )

        self.assertEqual(clean.players["target"].diligence_hits, 0)
        self.assertGreater(clean.players["attacker"].risk, 0)
        self.assertEqual(clean.players["attacker"].brand, 0)

    def test_exit_prepare_and_exit_now_legality(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=8)
        game.world.exit_window_score = 6.5
        game.world.exit_window_trend = 1
        game.world.capital_heat = 7
        game.world.public_trust = 7

        self.assertIn("exit_prepare", {option.action for option in game.legal_actions("a")})
        game.play_turn([Order("a", "exit_prepare"), Order("b", "stabilize")])

        self.assertTrue(game.players["a"].prepared_exit)
        self.assertIn("exit_now", {option.action for option in game.legal_actions("a")})

        game.play_turn([Order("a", "exit_now"), Order("b", "stabilize")])

        self.assertTrue(game.players["a"].exited)
        self.assertIsNotNone(game.players["a"].exit_score)

    def test_term_sheet_locks_short_exit_bonus(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=81)
        game.world.exit_window_score = 6.4
        game.world.exit_window_trend = 1

        self.assertIn("term_sheet", {option.action for option in game.legal_actions("a")})
        game.play_turn([Order("a", "term_sheet"), Order("b", "stabilize")])

        self.assertTrue(game.players["a"].prepared_exit)
        self.assertGreater(game.players["a"].term_sheet_turns, 0)
        boosted = game.score_player("a")
        game.players["a"].term_sheet_turns = 0
        self.assertGreater(boosted, game.score_player("a"))

    def test_seed_reproducibility(self) -> None:
        bots = [
            "clean_growth",
            "toxic_blitz",
            "lean_operator",
            "patent_sleeper",
            "hoarder_supply_shark",
            "exit_timer",
        ]
        first = run_game(123, bots)
        second = run_game(123, bots)

        self.assertEqual(first.scores, second.scores)
        self.assertEqual(first.game.world.event_history, second.game.world.event_history)
        self.assertEqual(first.game.action_log, second.game.action_log)
        self.assertEqual(first.game.window_state_history, second.game.window_state_history)

    def test_legal_actions_include_agent_metadata(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=9)
        option = game.legal_actions("a")[0].to_dict()

        for key in (
            "action_id",
            "display_name",
            "cost",
            "requirements",
            "public_effect_summary",
            "private_effect_summary",
            "risk_warning",
            "postures",
            "legal",
            "reason",
        ):
            self.assertIn(key, option)

        unavailable = game.action_options("a", include_unavailable=True)
        exit_now = next(action for action in unavailable if action.action == "exit_now")
        self.assertFalse(exit_now.legal)
        self.assertNotEqual(exit_now.reason, "legal")

    def test_public_state_hides_exact_private_financials(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=10)
        game.players["a"].cash = 19.25
        game.players["a"].risk = 4.5
        game.players["a"].toxic_debt = 17

        public_player = game.public_report()["players"]["a"]
        private_player = game.private_report("a")["player"]

        self.assertIn("cash_band", public_player)
        self.assertIn("risk_band", public_player)
        self.assertIn("debt_band", public_player)
        self.assertNotIn("cash", public_player)
        self.assertNotIn("risk", public_player)
        self.assertNotIn("toxic_debt", public_player)
        self.assertEqual(private_player["cash"], 19.25)
        self.assertEqual(private_player["risk"], 4.5)
        self.assertEqual(private_player["toxic_debt"], 17)

    def test_toxic_blitz_can_win_early_but_gets_hurt_by_diligence(self) -> None:
        early = ExitWindowGame(["toxic", "clean"], seed=11)
        early.play_turn([Order("toxic", "toxic_capital", "discount"), Order("clean", "product")])
        early.play_turn([Order("toxic", "rollup_acquisition", "discount"), Order("clean", "product")])
        early.play_turn([Order("toxic", "fake_traction", "discount"), Order("clean", "brand")])
        early.world.exit_window_score = 8.0
        early.world.exit_window_trend = 1.0
        early.play_turn([Order("toxic", "exit_prepare"), Order("clean", "brand")])
        early.world.exit_window_score = 8.0
        early.world.exit_window_trend = 1.0
        early.play_turn([Order("toxic", "exit_now"), Order("clean", "product")])

        self.assertGreater(early.final_scores()["toxic"], early.final_scores()["clean"])

        delayed = ExitWindowGame(["toxic", "clean", "reg"], seed=12)
        delayed.play_turn([Order("toxic", "toxic_capital", "discount"), Order("clean", "product"), Order("reg", "product")])
        delayed.play_turn([Order("toxic", "rollup_acquisition", "discount"), Order("clean", "product"), Order("reg", "diligence_leak", target_id="toxic")])
        delayed.play_turn([Order("toxic", "fake_traction", "discount"), Order("clean", "brand"), Order("reg", "diligence_leak", target_id="toxic")])

        self.assertGreater(delayed.players["toxic"].diligence_hits, 0)
        self.assertLess(delayed.score_player("toxic"), early.players["toxic"].exit_score)

    def test_hoarding_raises_supply_pressure_and_sell_inputs_profit(self) -> None:
        game = ExitWindowGame(["h", "c"], seed=13)
        before_supply = game.world.supply_pressure
        game.play_turn([Order("h", "hoard", "discount"), Order("c", "product")])
        self.assertGreater(game.world.supply_pressure, before_supply)

        game.world.input_cost = 3.0
        game.players["h"].inventory = 4
        cash_before = game.players["h"].cash
        game.play_turn([Order("h", "sell_inputs", "discount"), Order("c", "stabilize")])
        self.assertGreater(game.players["h"].cash, cash_before)

    def test_price_war_steals_demand_but_compresses_margin(self) -> None:
        war = ExitWindowGame(["w", "c"], seed=14)
        war.players["w"].capacity = 8
        war.players["c"].capacity = 8
        war.play_turn([Order("w", "subsidized_dump", "dump"), Order("c", "product", "standard")])

        calm = ExitWindowGame(["w", "c"], seed=14)
        calm.players["w"].capacity = 8
        calm.players["c"].capacity = 8
        calm.play_turn([Order("w", "stabilize", "standard"), Order("c", "product", "standard")])

        self.assertGreater(war.players["w"].last_real_units, calm.players["w"].last_real_units)
        self.assertLess(war.players["w"].last_profit, calm.players["w"].last_profit)
        self.assertGreater(war.players["w"].risk, calm.players["w"].risk)

    def test_exit_window_moves_from_player_actions(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=15)
        start = game.world.exit_window_score
        game.play_turn([Order("a", "roadshow"), Order("b", "fake_traction")])
        self.assertGreater(game.world.exit_window_score, start)

        game.world.scandal_pressure = 8
        game.world.rate_environment = 8
        before = game.world.exit_window_score
        game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])
        self.assertLess(game.world.exit_window_score, before)

    def test_api_flow_create_submit_resolve_history(self) -> None:
        service = GameService()
        created = service.create_game({"player_ids": ["a", "b"], "seed": 16})
        game_id = created["game_id"]

        legal = service.legal_actions(game_id, "a")
        self.assertTrue(legal["actions"])
        service.submit_order(game_id, "a", {"action": "product", "posture": "standard"})
        service.submit_order(game_id, "b", {"action": "brand", "posture": "standard"})
        resolved = service.resolve(game_id)

        self.assertEqual(resolved["report"]["turn"], 1)
        self.assertEqual(len(service.game_history(game_id)["history"]), 1)

    def test_api_include_unavailable_query_parsing_is_not_brittle(self) -> None:
        self.assertTrue(_query_bool("foo=bar&include_unavailable=true", "include_unavailable"))
        self.assertTrue(_query_bool("include_unavailable=1", "include_unavailable"))
        self.assertFalse(_query_bool("include_unavailable=false", "include_unavailable"))


if __name__ == "__main__":
    unittest.main()
