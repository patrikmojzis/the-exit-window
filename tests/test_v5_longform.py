from __future__ import annotations

import unittest

from exit_window import ExitWindowGame, Order
from exit_window.sim import run_game


class V5LongformTests(unittest.TestCase):
    def test_v5_max_turns_and_phase_fields(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5001)
        self.assertEqual(game.config.max_turns, 64)
        expected = {
            1: (1, 1, "seed"),
            8: (1, 8, "seed"),
            9: (2, 1, "positioning"),
            56: (7, 8, "late_window"),
            64: (8, 8, "final_exit"),
        }
        while game.world.turn < 64:
            game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])
            if game.world.turn in expected:
                quarter, turn_in_quarter, phase = expected[game.world.turn]
                self.assertEqual(game.world.quarter, quarter)
                self.assertEqual(game.world.turn_in_quarter, turn_in_quarter)
                self.assertEqual(game.world.phase_name, phase)

    def test_v5_exit_now_banks_offer_before_final_phase_without_eliminating_player(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5002)
        game.world.turn = game.config.offer_min_turn
        game.world.exit_window_score = 10.0
        game.world.exit_window_trend = 1.0
        game.players["a"].buyer_process_stage = "closeable"
        game.players["a"].buyer_process_turns_remaining = 3

        game.play_turn([Order("a", "exit_now"), Order("b", "stabilize")])

        self.assertFalse(game.players["a"].exited)
        self.assertFalse(game.players["a"].final_exited)
        self.assertEqual(len(game.players["a"].offers), 1)
        self.assertIsNotNone(game.players["a"].best_offer_score)
        self.assertIn("stabilize", {option.action for option in game.legal_actions("a")})

    def test_v5_exit_now_final_phase_can_end_player(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5003)
        game.world.turn = game.config.final_phase_start_turn
        game.world.exit_window_score = 10.0
        game.world.exit_window_trend = 1.0
        game.players["a"].buyer_process_stage = "closeable"
        game.players["a"].buyer_process_turns_remaining = 3

        game.play_turn([Order("a", "exit_now"), Order("b", "stabilize")])

        self.assertTrue(game.players["a"].exited)
        self.assertTrue(game.players["a"].final_exited)
        self.assertIsNotNone(game.players["a"].exit_score)

    def test_v5_offer_clawback_reduces_dirty_later_offer_value(self) -> None:
        game = ExitWindowGame(["dirty", "clean"], seed=5004)
        game.world.turn = game.config.offer_min_turn
        game.world.exit_window_score = 10.0
        game.players["dirty"].buyer_process_stage = "closeable"
        game.players["clean"].buyer_process_stage = "closeable"
        game._create_exit_offer("dirty")
        game._create_exit_offer("clean")
        dirty_before = game._best_offer_value("dirty")
        clean_before = game._best_offer_value("clean")

        dirty = game.players["dirty"]
        dirty.risk += 4
        dirty.toxic_debt += 20
        dirty.stress += 3
        dirty.default_count += 1

        self.assertLess(game._best_offer_value("dirty"), dirty_before)
        self.assertEqual(game._best_offer_value("clean"), clean_before)

    def test_v5_stabilize_fatigue(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5005)
        start = game.players["a"].cash
        game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])
        after_first = game.players["a"].cash
        game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])
        after_second = game.players["a"].cash
        game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])

        self.assertEqual(game.players["a"].consecutive_stabilizes, 3)
        self.assertLess(after_second - after_first, after_first - start)

    def test_v5_product_brand_progression_slows_after_early_levels(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5006)
        game.players["a"].cash = 50
        game.players["a"].quality = 3

        game.play_turn([Order("a", "product"), Order("b", "stabilize")])
        self.assertEqual(game.players["a"].quality, 3)
        self.assertEqual(game.players["a"].product_progress, 1)

        game.play_turn([Order("a", "product"), Order("b", "stabilize")])
        self.assertEqual(game.players["a"].quality, 4)

    def test_v5_patent_sleeper_can_stack_multiple_patents(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5007)
        game.players["a"].cash = 100
        game.play_turn([Order("a", "patent"), Order("b", "stabilize")])
        game.players["a"].cash = 100
        game.play_turn([Order("a", "patent"), Order("b", "stabilize")])

        self.assertEqual(len(game.players["a"].pending_moats), 2)
        for _ in range(game.config.patent_delay):
            game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])
        self.assertGreaterEqual(game.players["a"].moat, 2)

    def test_v5_quarterly_review_applies_decay_and_pressure(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5008)
        game.players["a"].brand = 5
        game.players["a"].capacity = 80
        for _ in range(game.config.quarter_length):
            game.play_turn([Order("a", "stabilize"), Order("b", "stabilize")])

        self.assertLess(game.players["a"].brand, 5)
        self.assertGreater(game.players["a"].stress, 0)
        self.assertTrue(game.world.quarter_history)

    def test_v5_event_budget_limits_event_spam(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5009)
        game.world.events_this_quarter = game.config.quarter_event_budget
        game.world.capital_heat = 7.0
        game.world.rate_environment = 3.0
        game._queue_next_event()
        self.assertIsNone(game.world.queued_event)

        game.world.capital_heat = 10.0
        game.players["a"].clean_debt = 80
        game.players["b"].clean_debt = 80
        game._queue_next_event()
        self.assertEqual(game.world.queued_event, "rate_shock")

    def test_v5_public_report_no_offer_private_leaks(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5010)
        game.world.turn = game.config.offer_min_turn
        game.world.exit_window_score = 10.0
        game.players["a"].buyer_process_stage = "closeable"
        game._create_exit_offer("a")

        public_player = game.public_report()["players"]["a"]
        private = game.private_report("a")
        self.assertEqual(public_player["offer_count"], 1)
        self.assertIn(public_player["best_offer_band"], {"weak", "credible", "strong", "blockbuster", "none"})
        for hidden in ("offers", "best_offer_score", "cash", "risk", "stress"):
            self.assertNotIn(hidden, public_player)
        self.assertTrue(private["offers"])
        self.assertIn("current_clawback", private["offers"][0])

    def test_v5_legacy_live_speedrun_still_not_game_ending(self) -> None:
        game = ExitWindowGame(["clawd", "coding_agent"], seed=4301337)
        game.play_turn([Order("clawd", "product"), Order("coding_agent", "product")])
        game.play_turn([Order("clawd", "expand"), Order("coding_agent", "expand")])
        while game.world.turn < game.config.term_sheet_min_turn:
            game.play_turn([Order("clawd", "stabilize"), Order("coding_agent", "stabilize")])
        game.world.exit_window_score = 10.0
        game.world.exit_window_trend = 1.0
        game.play_turn([Order("clawd", "term_sheet"), Order("coding_agent", "term_sheet")])
        while game.world.turn < game.config.final_phase_start_turn:
            game.world.exit_window_score = 10.0
            game.world.exit_window_trend = 1.0
            orders = []
            for pid in ("clawd", "coding_agent"):
                action = "exit_now" if "exit_now" in {option.action for option in game.legal_actions(pid)} else "stabilize"
                orders.append(Order(pid, action))
            game.play_turn(orders)
            self.assertFalse(game.players["clawd"].exited)
            self.assertFalse(game.players["coding_agent"].exited)
        self.assertTrue(game.players["clawd"].offers)

    def test_v5_64_turn_bot_smoke_runs_to_completion(self) -> None:
        rosters = [
            ["clean_growth", "toxic_blitz", "patent_sleeper", "hoarder_supply_shark", "regulator_diligence_shark", "exit_timer"],
            ["clean_growth", "toxic_blitz", "lean_operator", "hoarder_supply_shark", "price_war_griefer", "exit_timer"],
            ["clean_growth", "patent_sleeper", "lean_operator", "regulator_diligence_shark", "price_war_griefer", "toxic_blitz"],
        ]
        lengths = []
        offer_games = 0
        for offset, seed in enumerate(range(5000, 5012)):
            result = run_game(seed, rosters[offset % len(rosters)])
            game = result.game
            lengths.append(game.world.turn)
            self.assertTrue(all(p.exit_turn is None or p.exit_turn >= game.config.final_phase_start_turn for p in game.players.values()))
            if any(p.offers and min(offer.turn for offer in p.offers) < 40 for p in game.players.values()):
                offer_games += 1
            repeat = run_game(seed, rosters[offset % len(rosters)])
            self.assertEqual(result.scores, repeat.scores)

        self.assertGreaterEqual(sum(lengths) / len(lengths), 60.0)
        self.assertTrue(all(length >= 56 for length in lengths))
        self.assertGreaterEqual(offer_games, 6)


if __name__ == "__main__":
    unittest.main()
