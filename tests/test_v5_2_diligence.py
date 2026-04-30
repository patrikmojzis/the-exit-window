from __future__ import annotations

import unittest

from exit_window import ExitWindowGame, Order
from exit_window.sim import run_game


def _force_offer_context(game: ExitWindowGame) -> None:
    game.world.turn = game.config.offer_min_turn
    game.world.exit_window_score = 8.0
    game.world.effective_exit_window_score = 8.0
    game.world.exit_window_open_turns = 6
    for player in game.players.values():
        player.units_history = [4] * 24
        player.reported_history = [4] * 24
        player.cash = 80
        player.quality = 8
        player.brand = 8
        player.team = 5
        player.total_real_units = 160
        player.total_reported_units = 160
        player.buyer_process_stage = "closeable"


class V52DiligenceTests(unittest.TestCase):
    def test_v5_2_dirty_offer_has_static_clawback(self) -> None:
        game = ExitWindowGame(["dirty", "b"], seed=5201)
        _force_offer_context(game)
        p = game.players["dirty"]
        p.risk = 4
        p.toxic_debt = 24
        p.stress = 3
        p.fake_exposure = 2

        offer = game._create_exit_offer("dirty")
        clawback = game._offer_clawback("dirty", offer)

        self.assertGreater(clawback, 0)
        self.assertGreater(offer.static_dirty_clawback_last, 0)
        self.assertLess(offer.final_value, offer.locked_score)

    def test_v5_2_clean_offer_has_low_static_clawback(self) -> None:
        game = ExitWindowGame(["clean", "b"], seed=5202)
        _force_offer_context(game)

        offer = game._create_exit_offer("clean")
        game._offer_clawback("clean", offer)

        self.assertLessEqual(offer.static_dirty_clawback_last, 1.0)
        self.assertAlmostEqual(offer.final_value, offer.locked_score, delta=2.0)

    def test_v5_2_moat_reduces_offer_clawback(self) -> None:
        game = ExitWindowGame(["plain", "moated"], seed=5203)
        _force_offer_context(game)
        for pid in ("plain", "moated"):
            p = game.players[pid]
            p.risk = 4
            p.toxic_debt = 24
            p.stress = 3
        game.players["moated"].moat = 3

        plain_offer = game._create_exit_offer("plain")
        moated_offer = game._create_exit_offer("moated")
        moated_offer.locked_score = plain_offer.locked_score
        plain_clawback = game._offer_clawback("plain", plain_offer)
        moated_clawback = game._offer_clawback("moated", moated_offer)

        self.assertLess(moated_clawback, plain_clawback)
        self.assertGreater(moated_offer.protection_reduction_last, 0)
        self.assertGreater(game.score_player("moated"), game.score_player("plain"))

    def test_v5_2_diligence_leak_reprices_banked_offer(self) -> None:
        game = ExitWindowGame(["reg", "target"], seed=5204)
        _force_offer_context(game)
        target = game.players["target"]
        target.risk = 4
        target.toxic_debt = 28
        target.fake_exposure = 2
        offer = game._create_exit_offer("target")
        before_score = game.score_player("reg")

        game.play_turn([Order("reg", "diligence_leak", target_id="target"), Order("target", "brand")])

        self.assertGreater(offer.extra_clawback, 0)
        self.assertEqual(offer.diligence_leak_hits, 1)
        self.assertGreater(game.players["reg"].diligence_credit, 0)
        self.assertGreater(game.score_player("reg"), before_score)
        public_target = game.public_report()["players"]["target"]
        self.assertNotIn("extra_clawback", public_target)
        self.assertNotIn("static_dirty_clawback_last", public_target)

    def test_v5_2_failed_leak_does_not_add_offer_clawback(self) -> None:
        game = ExitWindowGame(["reg", "clean"], seed=5205)
        _force_offer_context(game)
        offer = game._create_exit_offer("clean")

        game.play_turn([Order("reg", "diligence_leak", target_id="clean"), Order("clean", "brand")])

        self.assertEqual(offer.extra_clawback, 0)
        self.assertEqual(game.players["reg"].diligence_credit, 0)
        self.assertGreater(game.players["reg"].risk, 0)

    def test_v5_2_dirty_lock_drag_reduces_offer_lock_ratio(self) -> None:
        game = ExitWindowGame(["clean", "toxic"], seed=5206)
        _force_offer_context(game)
        clean_lock = game._offer_lock_ratio("clean")
        toxic = game.players["toxic"]
        toxic.risk = 5
        toxic.toxic_debt = 30
        toxic.stress = 4

        toxic_lock = game._offer_lock_ratio("toxic")

        self.assertLess(toxic_lock, clean_lock)
        self.assertGreaterEqual(toxic_lock, 0.50)
        self.assertLessEqual(toxic_lock, 0.98)

    def test_v5_2_process_quality_decays_if_unused(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5207)
        game.players["a"].process_quality = 3
        game.world.turn = game.config.quarter_length

        game._apply_quarterly_review()

        self.assertEqual(game.players["a"].process_quality, 2)
        self.assertIn("process_quality_decay_risk", game.private_report("a"))

    def test_v5_2_no_public_private_leakage(self) -> None:
        game = ExitWindowGame(["a", "b"], seed=5208)
        _force_offer_context(game)
        game.players["a"].risk = 4
        game.players["a"].toxic_debt = 20
        game.players["a"].diligence_credit = 12
        game._create_exit_offer("a")

        public_player = game.public_report()["players"]["a"]
        private = game.private_report("a")

        for hidden in (
            "diligence_credit",
            "offers",
            "best_offer_score",
            "extra_clawback",
            "static_dirty_clawback_last",
            "delta_clawback_last",
            "protection_reduction_last",
            "cash",
            "risk",
            "stress",
        ):
            self.assertNotIn(hidden, public_player)
        self.assertIn("diligence_credit_band", public_player)
        self.assertIn("diligence_credit", private)
        self.assertIn("static_dirty_clawback_last", private["offers"][0])
        self.assertIn("protection_reduction_last", private["offers"][0])

    def test_v5_2_64_turn_smoke_shape(self) -> None:
        rosters = [
            ["clean_growth", "toxic_blitz", "patent_sleeper", "hoarder_supply_shark", "regulator_diligence_shark", "exit_timer"],
            ["clean_growth", "toxic_blitz", "lean_operator", "hoarder_supply_shark", "price_war_griefer", "exit_timer"],
            ["clean_growth", "patent_sleeper", "lean_operator", "regulator_diligence_shark", "price_war_griefer", "toxic_blitz"],
        ]
        lengths: list[int] = []
        offer_before_40 = 0
        for offset, seed in enumerate(range(5209, 5221)):
            result = run_game(seed, rosters[offset % len(rosters)])
            game = result.game
            lengths.append(game.world.turn)
            self.assertTrue(all(p.exit_turn is None or p.exit_turn >= game.config.final_phase_start_turn for p in game.players.values()))
            if any(offer.turn < 40 for p in game.players.values() for offer in p.offers):
                offer_before_40 += 1

        self.assertGreaterEqual(sum(lengths) / len(lengths), 60.0)
        self.assertGreaterEqual(offer_before_40, 8)


if __name__ == "__main__":
    unittest.main()
