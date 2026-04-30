from __future__ import annotations

import unittest

from exit_window import ExitWindowGame, GameConfig, Order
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


if __name__ == "__main__":
    unittest.main()
