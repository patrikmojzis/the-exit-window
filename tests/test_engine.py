from __future__ import annotations

import unittest

from exit_window import ExitWindowGame, GameConfig, Order
from exit_window.api import GameService, _query_bool
from exit_window.bots import BOT_REGISTRY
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
        game.world.exit_window_score = 9.0
        game.world.exit_window_trend = 1
        game.world.capital_heat = 7
        game.world.public_trust = 7

        self.assertIn("exit_prepare", {option.action for option in game.legal_actions("a")})
        game.play_turn([Order("a", "exit_prepare"), Order("b", "stabilize")])

        self.assertTrue(game.players["a"].prepared_exit)
        self.assertNotIn("exit_now", {option.action for option in game.legal_actions("a")})
        self.assertEqual(game.players["a"].buyer_process_stage, "none")

    def test_term_sheet_starts_buyer_process_without_free_score_bonus(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=81)
        game.world.turn = game.config.term_sheet_min_turn
        game.world.exit_window_score = 8.0
        game.world.exit_window_trend = 1

        self.assertIn("term_sheet", {option.action for option in game.legal_actions("a")})
        game.play_turn([Order("a", "term_sheet"), Order("b", "stabilize")])

        self.assertTrue(game.players["a"].prepared_exit)
        self.assertEqual(game.players["a"].buyer_process_stage, "exclusive")
        self.assertGreater(game.players["a"].term_sheet_turns, 0)
        scored_with_timer = game.score_player("a")
        game.players["a"].term_sheet_turns = 0
        self.assertEqual(scored_with_timer, game.score_player("a"))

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
        for pid in first.game.players:
            self.assertEqual(first.game.players[pid].buyer_process_stage, second.game.players[pid].buyer_process_stage)
            self.assertEqual(
                first.game.players[pid].buyer_process_turns_remaining,
                second.game.players[pid].buyer_process_turns_remaining,
            )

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
            "requires",
            "stage",
            "turns_remaining",
            "expected_haircut",
            "posture_effects",
            "earliest_legal_turn",
            "blocked_by_timing",
            "raw_exit_window_score",
            "effective_exit_window_score",
            "market_maturity",
            "expected_game_phase",
        ):
            self.assertIn(key, option)

        unavailable = game.action_options("a", include_unavailable=True)
        exit_now = next(action for action in unavailable if action.action == "exit_now")
        self.assertFalse(exit_now.legal)
        self.assertNotEqual(exit_now.reason, "legal")
        self.assertIn("closeable", exit_now.risk_warning)

    def test_public_state_hides_exact_private_financials(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=10)
        game.players["a"].cash = 19.25
        game.players["a"].risk = 4.5
        game.players["a"].toxic_debt = 17
        game.players["a"].roadshow_count = 2

        public_player = game.public_report()["players"]["a"]
        private_player = game.private_report("a")["player"]

        self.assertIn("cash_band", public_player)
        self.assertIn("risk_band", public_player)
        self.assertIn("debt_band", public_player)
        self.assertNotIn("cash", public_player)
        self.assertNotIn("risk", public_player)
        self.assertNotIn("toxic_debt", public_player)
        self.assertNotIn("roadshow_count", public_player)
        self.assertEqual(private_player["cash"], 19.25)
        self.assertEqual(private_player["risk"], 4.5)
        self.assertEqual(private_player["toxic_debt"], 17)
        self.assertEqual(private_player["roadshow_count"], 2)

    def test_toxic_blitz_can_win_early_but_gets_hurt_by_diligence(self) -> None:
        early = ExitWindowGame(["toxic", "clean"], seed=11)
        early.play_turn([Order("toxic", "toxic_capital", "discount"), Order("clean", "product")])
        early.play_turn([Order("toxic", "rollup_acquisition", "discount"), Order("clean", "product")])
        early.play_turn([Order("toxic", "fake_traction", "discount"), Order("clean", "brand")])
        while early.world.turn < early.config.term_sheet_min_turn:
            early.world.exit_window_score = 10.0
            early.world.exit_window_trend = 1.0
            early.play_turn([Order("toxic", "stabilize", "discount"), Order("clean", "brand")])
        early.world.exit_window_score = 9.0
        early.world.exit_window_trend = 1.0
        early.play_turn([Order("toxic", "term_sheet"), Order("clean", "brand")])
        while early.players["toxic"].buyer_process_stage != "closeable":
            early.world.exit_window_score = 10.0
            early.world.exit_window_trend = 1.0
            clean_legal = {option.action for option in early.legal_actions("clean")}
            clean_action = "product" if "product" in clean_legal else "brand" if "brand" in clean_legal else "stabilize"
            early.play_turn([Order("toxic", "stabilize"), Order("clean", clean_action)])
        self.assertEqual(early.players["toxic"].buyer_process_stage, "closeable")
        while early.world.turn < early.config.offer_min_turn:
            early.world.exit_window_score = 10.0
            early.world.exit_window_trend = 1.0
            early.play_turn([Order("toxic", "stabilize"), Order("clean", "stabilize")])
        early.world.exit_window_score = 10.0
        early.world.exit_window_trend = 1.0
        clean_legal = {option.action for option in early.legal_actions("clean")}
        clean_action = "product" if "product" in clean_legal else "brand" if "brand" in clean_legal else "stabilize"
        early.play_turn([Order("toxic", "exit_now"), Order("clean", clean_action)])

        self.assertFalse(early.players["toxic"].exited)
        self.assertEqual(len(early.players["toxic"].offers), 1)

        delayed = ExitWindowGame(["toxic", "clean", "reg"], seed=12)
        delayed.play_turn([Order("toxic", "toxic_capital", "discount"), Order("clean", "product"), Order("reg", "product")])
        delayed.play_turn([Order("toxic", "rollup_acquisition", "discount"), Order("clean", "product"), Order("reg", "diligence_leak", target_id="toxic")])
        delayed.play_turn([Order("toxic", "fake_traction", "discount"), Order("clean", "brand"), Order("reg", "diligence_leak", target_id="toxic")])

        self.assertGreater(delayed.players["toxic"].diligence_hits, 0)
        self.assertLess(delayed.score_player("toxic"), early.players["toxic"].offers[0].raw_score)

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

    def test_v4_live_mirror_line_exit_now_illegal_on_turn_3(self) -> None:
        game = ExitWindowGame(["clawd", "coding_agent"], seed=4301337)
        game.play_turn([Order("clawd", "product", "standard"), Order("coding_agent", "product", "standard")])
        game.play_turn([Order("clawd", "expand", "standard"), Order("coding_agent", "expand", "standard")])
        self.assertNotIn("term_sheet", {option.action for option in game.legal_actions("clawd")})
        with self.assertRaises(ValueError):
            game.play_turn([Order("clawd", "term_sheet", "standard"), Order("coding_agent", "term_sheet", "standard")])
        while game.world.turn < game.config.term_sheet_min_turn:
            game.play_turn([Order("clawd", "stabilize", "standard"), Order("coding_agent", "stabilize", "standard")])
        game.world.exit_window_score = 9.0
        game.world.exit_window_trend = 1.0
        self.assertIn("term_sheet", {option.action for option in game.legal_actions("clawd")})
        game.play_turn([Order("clawd", "term_sheet", "standard"), Order("coding_agent", "term_sheet", "standard")])

        self.assertIn(game.players["clawd"].buyer_process_stage, {"exclusive", "diligence"})
        self.assertNotEqual(game.players["clawd"].buyer_process_stage, "closeable")
        self.assertNotIn("exit_now", {option.action for option in game.legal_actions("clawd")})
        with self.assertRaises(ValueError):
            game.play_turn([Order("clawd", "exit_now", "standard"), Order("coding_agent", "exit_now", "standard")])
        self.assertFalse(game.players["clawd"].exited)
        self.assertFalse(game.players["coding_agent"].exited)
        self.assertIsNone(game.players["clawd"].exit_score)
        self.assertIsNone(game.players["coding_agent"].exit_score)

    def test_v4_buyer_process_reaches_closeable_after_longer_full_turns(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=1701)
        game.world.turn = game.config.term_sheet_min_turn
        game.world.exit_window_score = 9.0
        game.world.exit_window_trend = 1.0
        game.play_turn([Order("a", "term_sheet"), Order("b", "stabilize")])
        self.assertEqual(game.players["a"].buyer_process_stage, "exclusive")
        self.assertEqual(
            game.players["a"].buyer_process_expires_turn,
            game.world.turn
            + game.config.buyer_stage_exclusive_turns
            + game.config.buyer_stage_diligence_turns
            + game.config.buyer_stage_closeable_turns,
        )

        for _ in range(game.config.buyer_stage_exclusive_turns):
            game.world.exit_window_score = 9.0
            game.world.exit_window_trend = 1.0
            game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])
        self.assertEqual(game.players["a"].buyer_process_stage, "diligence")

        for _ in range(game.config.buyer_stage_diligence_turns):
            game.world.exit_window_score = 9.0
            game.world.exit_window_trend = 1.0
            game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])
        self.assertEqual(game.players["a"].buyer_process_stage, "closeable")
        self.assertEqual(game.players["a"].buyer_process_turns_remaining, game.config.buyer_stage_closeable_turns)
        if game.exit_window_state() in {"open", "frothy"} and game.world.turn >= game.config.exit_now_min_turn:
            self.assertIn("exit_now", {option.action for option in game.legal_actions("a")})

    def test_v4_exit_haircut_rewards_depth(self) -> None:
        game = ExitWindowGame(["early", "late"], seed=1702)
        game.world.exit_window_score = 7.0
        game.world.exit_window_trend = 1.0
        game.world.exit_window_open_turns = 3
        for pid in ("early", "late"):
            p = game.players[pid]
            p.capacity = 8
            p.quality = 1
            p.brand = 1
            p.buyer_process_stage = "closeable"
        game.world.turn = game.config.exit_now_min_turn
        game.players["early"].units_history = [1] * 8
        game.players["late"].units_history = [6] * 45

        early = game._exit_haircut("early")[0]
        late = game._exit_haircut("late")[0]

        self.assertGreater(late, early + 0.10)
        self.assertGreaterEqual(early, game.config.exit_haircut_floor)
        self.assertLessEqual(late, game.config.exit_haircut_ceiling)

    def test_v4_dirty_diligence_leak_delays_closeable_exit(self) -> None:
        game = ExitWindowGame(["attacker", "target"], seed=1703)
        game.world.turn = game.config.exit_now_min_turn
        game.world.exit_window_score = 8.0
        game.world.exit_window_trend = 1.0
        target = game.players["target"]
        target.buyer_process_stage = "closeable"
        target.buyer_process_turns_remaining = 2
        target.prepared_exit = True
        target.risk = 3
        target.toxic_debt = 20
        target.fake_exposure = 1

        game.play_turn([Order("attacker", "diligence_leak", target_id="target"), Order("target", "exit_now")])

        self.assertFalse(target.exited)
        self.assertEqual(target.buyer_process_stage, "diligence")
        self.assertGreaterEqual(target.diligence_hits, 1)

    def test_v4_clean_diligence_leak_backfires_without_delay(self) -> None:
        game = ExitWindowGame(["attacker", "target"], seed=1704)
        game.world.turn = game.config.exit_now_min_turn
        game.world.exit_window_score = 8.0
        game.world.exit_window_trend = 1.0
        target = game.players["target"]
        target.buyer_process_stage = "closeable"
        target.buyer_process_turns_remaining = 2
        target.prepared_exit = True
        before_attacker_risk = game.players["attacker"].risk

        game.play_turn([Order("attacker", "diligence_leak", target_id="target"), Order("target", "exit_now")])

        self.assertTrue(target.exited)
        self.assertGreater(game.players["attacker"].risk, before_attacker_risk)
        self.assertEqual(target.diligence_hits, 0)

    def test_v4_legal_actions_metadata_includes_exit_fields(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=1705)
        actions = [option.to_dict() for option in game.action_options("a", include_unavailable=True)]
        for action in actions:
            for key in (
                "action_id",
                "requirements",
                "requires",
                "risk_warning",
                "posture_effects",
                "stage",
                "turns_remaining",
                "expected_haircut",
                "earliest_legal_turn",
                "blocked_by_timing",
                "raw_exit_window_score",
                "effective_exit_window_score",
                "market_maturity",
                "expected_game_phase",
            ):
                self.assertIn(key, action)
        exit_now = next(action for action in actions if action["action"] == "exit_now")
        self.assertIn("closeable", exit_now["risk_warning"])

    def test_v4_history_compact_includes_orders_without_private_leaks(self) -> None:
        service = GameService()
        created = service.create_game({"player_ids": ["a", "b"], "seed": 1706})
        game_id = created["game_id"]
        service.submit_order(game_id, "a", {"action": "product", "posture": "standard"})
        service.submit_order(game_id, "b", {"action": "brand", "posture": "standard"})
        service.resolve(game_id)

        compact = service.game_history(game_id, compact=True)
        default = service.game_history(game_id)
        self.assertIn("orders", compact["history"][0])
        public_player = compact["history"][0]["public"]["players"]["a"]
        for hidden in ("cash", "risk", "stress", "fake_exposure"):
            self.assertNotIn(hidden, public_player)
        self.assertIn("private", default["history"][0])

    def test_v4_1_term_sheet_not_legal_before_market_maturity(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=4301)
        game.world.exit_window_score = 10.0
        game.world.exit_window_trend = 1.0
        option = next(action for action in game.action_options("a", include_unavailable=True) if action.action == "term_sheet")
        self.assertFalse(option.legal)
        self.assertTrue(option.blocked_by_timing)
        self.assertIn("buyer market", option.reason)

        for _ in range(game.config.term_sheet_min_turn):
            game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])
        game.world.exit_window_score = 9.0
        game.world.exit_window_trend = 1.0
        self.assertIn("term_sheet", {action.action for action in game.legal_actions("a")})

    def test_v4_1_exit_now_not_legal_before_min_exit_turn(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=4302)
        game.world.turn = game.config.offer_min_turn - 1
        game.world.exit_window_score = 10.0
        game.world.exit_window_trend = 1.0
        game.players["a"].buyer_process_stage = "closeable"
        game.players["a"].buyer_process_turns_remaining = 2

        option = next(action for action in game.action_options("a", include_unavailable=True) if action.action == "exit_now")
        self.assertFalse(option.legal)
        self.assertIn(f"turn {game.config.offer_min_turn}", option.reason)

        game.world.turn = game.config.offer_min_turn
        self.assertIn("exit_now", {action.action for action in game.legal_actions("a")})

    def test_v4_1_effective_exit_window_score_uses_maturity_drag(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=4303)
        game.world.turn = 2
        game.world.exit_window_score = 7.5
        self.assertLess(game._effective_exit_window_score(), game.world.exit_window_score)
        self.assertLess(game._market_maturity(), 1.0)

        game.world.turn = game.config.exit_market_maturity_full_turn
        self.assertAlmostEqual(game._effective_exit_window_score(), game.world.exit_window_score)
        self.assertEqual(game._market_maturity(), 1.0)

    def test_v4_1_roadshow_adds_diligence_not_big_market_pump(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=4304)
        before_sentiment = game.world.market_sentiment
        before_appetite = game.world.investor_appetite
        before_diligence = game.world.buyer_diligence

        game.play_turn([Order("a", "roadshow"), Order("b", "stabilize")])

        self.assertEqual(game.players["a"].roadshow_count, 1)
        self.assertLessEqual(game.world.market_sentiment - before_sentiment, game.config.roadshow_sentiment + 0.35)
        self.assertLessEqual(game.world.investor_appetite - before_appetite, game.config.roadshow_appetite_gain + 0.35)
        self.assertGreater(game.world.buyer_diligence, before_diligence)

    def test_v4_1_live_mirror_line_still_not_short(self) -> None:
        game = ExitWindowGame(["clawd", "coding_agent"], seed=4301337)
        game.play_turn([Order("clawd", "product", "standard"), Order("coding_agent", "product", "standard")])
        game.play_turn([Order("clawd", "expand", "standard"), Order("coding_agent", "expand", "standard")])
        self.assertNotIn("term_sheet", {option.action for option in game.legal_actions("clawd")})
        with self.assertRaises(ValueError):
            game.play_turn([Order("clawd", "term_sheet", "standard"), Order("coding_agent", "term_sheet", "standard")])

        while game.world.turn < game.config.term_sheet_min_turn:
            game.play_turn([Order("clawd", "stabilize"), Order("coding_agent", "stabilize")])
        game.world.exit_window_score = 9.0
        game.world.exit_window_trend = 1.0
        game.play_turn([Order("clawd", "term_sheet", "standard"), Order("coding_agent", "term_sheet", "standard")])
        while game.world.turn < game.config.final_phase_start_turn:
            game.world.exit_window_score = 9.0
            game.world.exit_window_trend = 1.0
            orders = []
            for pid in ("clawd", "coding_agent"):
                legal = {option.action for option in game.legal_actions(pid)}
                action = "exit_now" if "exit_now" in legal else "stabilize"
                orders.append(Order(pid, action))
            game.play_turn(orders)
            self.assertFalse(game.players["clawd"].exited)
            self.assertFalse(game.players["coding_agent"].exited)
        self.assertFalse(game.players["clawd"].exited)
        self.assertFalse(game.players["coding_agent"].exited)

    def test_v4_1_no_public_private_leakage_after_new_metadata(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=4305)
        game.players["a"].cash = 18.5
        game.players["a"].risk = 3.25
        game.players["a"].stress = 2.5
        game.players["a"].fake_exposure = 1.25
        game.players["a"].roadshow_count = 3

        public_player = game.public_report()["players"]["a"]
        for hidden in ("cash", "risk", "stress", "fake_exposure", "roadshow_count"):
            self.assertNotIn(hidden, public_player)
        action = game.action_options("a", include_unavailable=True)[0].to_dict()
        for hidden in ("cash", "risk", "stress", "fake_exposure", "roadshow_count"):
            self.assertNotIn(hidden, action)

    def test_v4_1_event_cooldown_prevents_three_identical_events_in_a_row(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=4306)
        game.world.event_history = ["rate_shock", "rate_shock"]
        game.world.capital_heat = 6.0
        game.world.rate_environment = 4.0
        game.world.regulatory_heat = 10.0
        game.world.scandal_pressure = 8.0

        game._queue_next_event()

        self.assertNotEqual(game.world.queued_event, "rate_shock")

    def test_v4_1_2p_match_runs_at_least_10_turns_under_reasonable_script(self) -> None:
        game = ExitWindowGame(["quality", "scale"], seed=4302001)
        lines = {
            "quality": ["product", "brand", "product", "hire", "brand", "product", "stabilize"],
            "scale": ["expand", "clean_capital", "product", "expand", "brand", "stabilize", "product"],
        }
        both_exited_turn = None
        while not game.all_exited and game.world.turn < game.config.max_turns:
            orders = []
            for pid in ("quality", "scale"):
                if game.players[pid].exited:
                    continue
                legal = {option.action for option in game.legal_actions(pid)}
                if "exit_now" in legal and game.world.turn >= 10:
                    action = "exit_now"
                elif "term_sheet" in legal and game.players[pid].buyer_process_stage == "none":
                    action = "term_sheet"
                else:
                    action = lines[pid][game.world.turn] if game.world.turn < len(lines[pid]) else "stabilize"
                    if action not in legal:
                        action = "stabilize"
                orders.append(Order(pid, action, "standard"))
            game.play_turn(orders)
            if game.all_exited:
                both_exited_turn = game.world.turn

        self.assertTrue(both_exited_turn is None or both_exited_turn >= 10)
        self.assertGreaterEqual(game.world.turn, 10)
        self.assertTrue(all(p.exit_turn is None or p.exit_turn >= game.config.exit_now_min_turn for p in game.players.values()))

    def test_v4_1_6p_bot_smoke_average_length_shape(self) -> None:
        rosters = [
            ["clean_growth", "toxic_blitz", "patent_sleeper", "hoarder_supply_shark", "regulator_diligence_shark", "exit_timer"],
            ["clean_growth", "toxic_blitz", "lean_operator", "hoarder_supply_shark", "price_war_griefer", "exit_timer"],
            ["clean_growth", "patent_sleeper", "lean_operator", "regulator_diligence_shark", "price_war_griefer", "toxic_blitz"],
        ]
        lengths = []
        for offset, seed in enumerate(range(5000, 5012)):
            result = run_game(seed, rosters[offset % len(rosters)])
            lengths.append(result.game.world.turn)
            self.assertTrue(all(p.exit_turn is None or p.exit_turn >= result.game.config.exit_now_min_turn for p in result.game.players.values()))

        self.assertGreaterEqual(sum(lengths) / len(lengths), 12.0)
        self.assertTrue(any(length >= 15 for length in lengths))

    def test_regression_clawd_vs_coding_agent_clean_speedrun_not_full_value(self) -> None:
        game = ExitWindowGame(["clawd", "coding_agent"], seed=4301337)
        game.play_turn([Order("clawd", "product", "standard"), Order("coding_agent", "product", "standard")])
        game.play_turn([Order("clawd", "expand", "standard"), Order("coding_agent", "expand", "standard")])
        self.assertNotIn("term_sheet", {option.action for option in game.legal_actions("clawd")})
        with self.assertRaises(ValueError):
            game.play_turn([Order("clawd", "term_sheet", "standard"), Order("coding_agent", "term_sheet", "standard")])
        while game.world.turn < game.config.term_sheet_min_turn:
            game.play_turn([Order("clawd", "stabilize", "standard"), Order("coding_agent", "stabilize", "standard")])
        game.world.exit_window_score = 9.0
        game.world.exit_window_trend = 1.0
        game.play_turn([Order("clawd", "term_sheet", "standard"), Order("coding_agent", "term_sheet", "standard")])

        self.assertNotIn("exit_now", {option.action for option in game.legal_actions("clawd")})
        self.assertNotIn("exit_now", {option.action for option in game.legal_actions("coding_agent")})
        with self.assertRaises(ValueError):
            game.play_turn([Order("clawd", "exit_now", "standard"), Order("coding_agent", "exit_now", "standard")])
        self.assertFalse(game.players["clawd"].exited)
        self.assertFalse(game.players["coding_agent"].exited)
        self.assertIsNone(game.players["clawd"].exit_score)
        self.assertIsNone(game.players["coding_agent"].exit_score)
        self.assertNotEqual(game.players["clawd"].buyer_process_stage, "closeable")

        while game.players["clawd"].buyer_process_stage != "closeable":
            game.world.exit_window_score = 9.0
            game.world.exit_window_trend = 1.0
            game.play_turn([Order("clawd", "stabilize", "standard"), Order("coding_agent", "stabilize", "standard")])
        while game.world.turn < game.config.offer_min_turn:
            game.world.exit_window_score = 9.0
            game.world.exit_window_trend = 1.0
            game.play_turn([Order("clawd", "stabilize", "standard"), Order("coding_agent", "stabilize", "standard")])
        game.world.exit_window_score = 9.0
        game.world.exit_window_trend = 1.0
        game.play_turn([Order("clawd", "exit_now", "standard"), Order("coding_agent", "exit_now", "standard")])
        self.assertFalse(game.players["clawd"].exited)
        self.assertFalse(game.players["coding_agent"].exited)

    def test_v4_2p_divergent_line_seed_4302001(self) -> None:
        game = ExitWindowGame(["quality", "scale"], seed=4302001)
        lines = {
            "quality": ["product", "product", "term_sheet", "brand", "stabilize"],
            "scale": ["expand", "clean_capital", "term_sheet", "stabilize", "product"],
        }
        while not game.all_exited and game.world.turn < game.config.max_turns:
            orders = []
            for pid in ("quality", "scale"):
                if game.players[pid].exited:
                    continue
                legal = {option.action for option in game.legal_actions(pid)}
                if "exit_now" in legal:
                    action = "exit_now"
                else:
                    action = lines[pid][game.world.turn] if game.world.turn < len(lines[pid]) else "stabilize"
                    if action == "term_sheet" and action not in legal:
                        action = "roadshow"
                    if action not in legal:
                        action = "stabilize"
                orders.append(Order(pid, action, "standard"))
            game.play_turn(orders)

        self.assertGreaterEqual(game.world.turn, 6)
        scores = game.final_scores()
        self.assertNotEqual(scores["quality"], scores["scale"])
        process_actions = [
            entry
            for entry in game.action_log
            if entry["action"] not in {"term_sheet", "exit_now"} and entry["turn"] >= 4
        ]
        self.assertTrue(process_actions)

    def test_v4_3p_playtest_seed_20260430_no_turn4_mass_exit(self) -> None:
        result = run_game(20260430, ["clean_growth", "toxic_blitz", "exit_timer"])
        early_exits = [p for p in result.game.players.values() if p.exit_turn is not None and p.exit_turn < 5]
        self.assertLessEqual(len(early_exits), 1)
        self.assertGreaterEqual(result.game.world.turn, 6)
        self.assertGreater(len(set(result.scores.values())), 1)

    def test_v4_4p_playtest_seed_20260431_process_counterplay(self) -> None:
        result = run_game(
            20260431,
            ["clean_growth", "toxic_blitz", "hoarder_supply_shark", "regulator_diligence_shark"],
        )
        game = result.game
        self.assertGreaterEqual(game.world.turn, 6)
        self.assertTrue(any(snapshot["supply_pressure"] > 1.5 for snapshot in game.market_history))
        for p in game.players.values():
            if p.exit_turn is not None:
                prior_actions = [entry for entry in game.action_log if entry["player_id"] == p.player_id and entry["turn"] == p.exit_turn]
                self.assertTrue(prior_actions)

    def test_v4_6p_bot_smoke_runs_to_completion(self) -> None:
        bots = [
            "clean_growth",
            "toxic_blitz",
            "patent_sleeper",
            "hoarder_supply_shark",
            "regulator_diligence_shark",
            "exit_timer",
        ]
        first = run_game(999, bots)
        second = run_game(999, bots)
        self.assertEqual(set(first.scores), set(first.roster))
        self.assertEqual(first.scores, second.scores)


if __name__ == "__main__":
    unittest.main()
