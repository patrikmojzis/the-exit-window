from __future__ import annotations

from collections import Counter
import unittest

from exit_window import ExitWindowGame, Order
from exit_window.sim import run_game


class V51ConversionTests(unittest.TestCase):
    def test_v5_1_repeated_stabilize_adds_operational_drift(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5101)
        game.players["a"].stress = 4.0
        game.players["a"].brand = 4
        cash = game.players["a"].cash

        game.play_turn([Order("a", "stabilize"), Order("b", "product")])
        first_gain = game.players["a"].cash - cash
        after_first = game.players["a"].cash
        game.play_turn([Order("a", "stabilize"), Order("b", "product")])
        second_gain = game.players["a"].cash - after_first
        game.play_turn([Order("a", "stabilize"), Order("b", "product")])

        self.assertGreaterEqual(game.players["a"].operational_drift, 3.0)
        self.assertLess(second_gain, first_gain)
        self.assertLess(game.players["a"].brand, 4)
        public_player = game.public_report()["players"]["a"]
        self.assertIn("operational_drift_band", public_player)
        self.assertNotIn("operational_drift", public_player)

    def test_v5_1_non_stabilize_recovers_drift(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5102)
        game.players["a"].cash = 40
        for _ in range(3):
            game.play_turn([Order("a", "stabilize"), Order("b", "product")])
        drift = game.players["a"].operational_drift

        game.play_turn([Order("a", "product"), Order("b", "product")])

        self.assertLess(game.players["a"].operational_drift, drift)
        self.assertIn("operational_drift", game.private_report("a"))
        self.assertNotIn("operational_drift", game.public_report()["players"]["a"])

    def test_v5_1_drift_reduces_exit_haircut_and_score(self) -> None:
        game = ExitWindowGame(["steady", "stale"], seed=5103)
        for pid in ("steady", "stale"):
            p = game.players[pid]
            p.units_history = [4] * 64
            p.reported_history = [4] * 64
            p.cash = 20
            p.quality = 5
            p.brand = 5
            p.buyer_process_stage = "closeable"
        game.world.turn = 64
        game.world.exit_window_score = 8.0
        game.world.exit_window_open_turns = 8
        game.players["stale"].operational_drift = 8.0

        steady_haircut = game._exit_haircut("steady")[0]
        stale_haircut, components = game._exit_haircut("stale")

        self.assertLess(stale_haircut, steady_haircut)
        self.assertLess(game.score_player("stale"), game.score_player("steady"))
        self.assertGreater(components["operational_drift_drag"], 0)

    def test_v5_1_subsidized_dump_creates_disruption_score(self) -> None:
        game = ExitWindowGame(["war", "clean"], seed=5104)
        game.play_turn([Order("war", "subsidized_dump", "dump"), Order("clean", "product")])

        self.assertGreater(game.players["war"].disruption_score, 0)
        base_score = game.score_player("war")
        game.players["war"].disruption_score += 8
        self.assertGreater(game.score_player("war"), base_score)
        public_player = game.public_report()["players"]["war"]
        self.assertIn("disruption_band", public_player)
        self.assertNotIn("disruption_score", public_player)

    def test_v5_1_disruption_bonus_improves_offer_lock_but_adds_backlash(self) -> None:
        game = ExitWindowGame(["war", "clean"], seed=5105)
        baseline_lock = game._offer_lock_ratio("war")
        game.players["war"].disruption_score = game.config.disruption_backlash_risk_threshold + 1
        risk = game.players["war"].risk
        heat = game.world.regulatory_heat
        trust = game.world.public_trust

        self.assertGreater(game._offer_lock_ratio("war"), baseline_lock)
        _haircut, components = game._exit_haircut("war")
        self.assertGreater(components["disruption_bonus"], 0)
        game.play_turn([Order("war", "subsidized_dump", "dump"), Order("clean", "product")])
        self.assertGreater(game.players["war"].risk, risk)
        self.assertGreater(game.world.regulatory_heat, heat)
        self.assertLess(game.world.public_trust, trust)

    def test_v5_1_roadshow_and_term_sheet_increase_process_quality(self) -> None:
        game = ExitWindowGame(["timer", "b"], seed=5106)
        baseline_lock = game._offer_lock_ratio("timer")
        game.play_turn([Order("timer", "roadshow"), Order("b", "product")])
        self.assertEqual(game.players["timer"].process_quality, 1)

        game.world.turn = game.config.term_sheet_min_turn
        game.world.exit_window_score = 10.0
        game.world.exit_window_trend = 1.0
        game.play_turn([Order("timer", "term_sheet"), Order("b", "product")])

        self.assertEqual(game.players["timer"].process_quality, 2)
        self.assertGreater(game._offer_lock_ratio("timer"), baseline_lock)
        self.assertEqual(game.private_report("timer")["process_quality"], 2)
        self.assertNotIn("process_quality", game.public_report()["players"]["timer"])

    def test_v5_1_offer_default_hard_clawback(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5107)
        game.world.turn = game.config.offer_min_turn
        game.world.exit_window_score = 10
        game.players["a"].buyer_process_stage = "closeable"
        offer = game._create_exit_offer("a")
        before = game._best_offer_value("a")

        game.players["a"].default_count += 1
        after = game._best_offer_value("a")

        self.assertLess(after, before)
        self.assertGreaterEqual(before - after, offer.locked_score * game.config.offer_default_hard_haircut)

    def test_v5_1_inventory_option_value_is_capped(self) -> None:
        game = ExitWindowGame(["h", "b"], seed=5108)
        h = game.players["h"]
        h.inventory = 200
        h.cash = 0
        game.world.input_cost = 6.0
        capped_score = game.score_player("h")
        h.inventory = 0
        uncapped_without_inventory = game.score_player("h")

        self.assertLessEqual(capped_score - uncapped_without_inventory, game.config.hoarder_inventory_offer_value_cap * 1.4)
        self.assertGreater(capped_score, uncapped_without_inventory)

    def test_v5_1_public_report_no_new_private_leaks(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5109)
        game.players["a"].operational_drift = 4.5
        game.players["a"].disruption_score = 7.0
        game.players["a"].process_quality = 3
        public_player = game.public_report()["players"]["a"]
        private = game.private_report("a")

        for hidden in ("operational_drift", "disruption_score", "process_quality", "cash", "risk", "stress", "offers", "best_offer_score"):
            self.assertNotIn(hidden, public_player)
        self.assertEqual(private["operational_drift"], 4.5)
        self.assertEqual(private["disruption_score"], 7.0)
        self.assertEqual(private["process_quality"], 3)

    def test_v5_1_64_turn_smoke_shape(self) -> None:
        rosters = [
            ["clean_growth", "toxic_blitz", "patent_sleeper", "hoarder_supply_shark", "regulator_diligence_shark", "exit_timer"],
            ["clean_growth", "toxic_blitz", "lean_operator", "hoarder_supply_shark", "price_war_griefer", "exit_timer"],
            ["clean_growth", "patent_sleeper", "lean_operator", "regulator_diligence_shark", "price_war_griefer", "toxic_blitz"],
        ]
        lengths: list[int] = []
        actions: Counter[str] = Counter()
        price_or_timer_offer = False
        for offset, seed in enumerate(range(5110, 5122)):
            roster = rosters[offset % len(rosters)]
            result = run_game(seed, roster)
            game = result.game
            lengths.append(game.world.turn)
            self.assertTrue(all(p.exit_turn is None or p.exit_turn >= game.config.final_phase_start_turn for p in game.players.values()))
            for entry in game.action_log:
                actions[str(entry["action"])] += 1
            for pid, bot in result.roster.items():
                if bot in {"price_war_griefer", "exit_timer"} and game.players[pid].offers:
                    price_or_timer_offer = True

        self.assertGreaterEqual(sum(lengths) / len(lengths), 60.0)
        self.assertLess(actions["stabilize"] / max(1, sum(actions.values())), 0.30)
        self.assertTrue(price_or_timer_offer)


if __name__ == "__main__":
    unittest.main()
