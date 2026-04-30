"""Deterministic simultaneous-turn engine for The Exit Window."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import math
import random
from typing import Any, Iterable, Sequence

from .config import GameConfig
from .models import (
    HEDGE_CATEGORIES,
    PRICE_POSTURES,
    ActionOption,
    ExitOffer,
    Order,
    PlayerState,
    TurnReport,
    VALID_ACTIONS,
    WorldState,
)


EVENT_CATEGORIES = {
    "rate_shock": "capital",
    "regulatory_enforcement": "regulation",
    "supply_crunch": "supply",
    "talent_strike": "talent",
    "demand_backlash": "demand",
    "demand_boom": "demand",
}


ACTION_TEXT: dict[str, dict[str, str]] = {
    "expand": {
        "name": "Expand Capacity",
        "public": "Adds real production capacity; helps meet demand but raises supply pressure.",
        "private": "Cash investment into durable capacity.",
        "risk": "Can get squeezed if input costs spike before demand arrives.",
    },
    "product": {
        "name": "Improve Product",
        "public": "Raises quality and makes premium pricing more credible.",
        "private": "Slow compounding; no immediate balance-sheet trick.",
        "risk": "Expensive tempo loss if the exit window opens early.",
    },
    "brand": {
        "name": "Build Brand",
        "public": "Raises reputation and demand appeal.",
        "private": "Cleaner narrative for exit diligence.",
        "risk": "Soft value can be damaged by scandals and failed premium pricing.",
    },
    "patent": {
        "name": "File Patent",
        "public": "Signals future moat; pays off after a delay.",
        "private": "Delayed moat, strong if you survive the sleeping period; moats reduce banked-offer clawback.",
        "risk": "Opportunity cost now; adds IP diligence exposure, but matured moats protect offer value.",
    },
    "hire": {
        "name": "Hire Team",
        "public": "Adds team capacity and execution credibility.",
        "private": "Raises fixed wage exposure.",
        "risk": "Talent shocks punish bloated teams.",
    },
    "stabilize": {
        "name": "Stabilize",
        "public": "Signals discipline and lower operating stress.",
        "private": "Recovers some stress and a little risk; repeated use adds operational drift.",
        "risk": "Repeated stabilize adds operational drift and may reduce brand/public trust.",
    },
    "hedge": {
        "name": "Hedge Macro Risk",
        "public": "Buys protection against one warning category.",
        "private": "Blocks matching event pain once.",
        "risk": "Dead spend if the warning does not resolve.",
    },
    "clean_capital": {
        "name": "Raise Clean Capital",
        "public": "Visible clean financing; warms investor appetite.",
        "private": "Cash now with safer debt service.",
        "risk": "Still debt; slower than toxic money.",
    },
    "toxic_capital": {
        "name": "Take Toxic Capital",
        "public": "Fast financing and frothy growth signal.",
        "private": "Cash plus toxic debt, risk, and future diligence exposure.",
        "risk": "Toxic debt reduces offer lock quality and creates static dirty-offer repricing risk.",
    },
    "roadshow": {
        "name": "Investor Roadshow",
        "public": "Pushes market sentiment and gives a better read on the exit window.",
        "private": "Adds an exit forecast signal and improves process_quality for offer locking.",
        "risk": "Narrative spend without fundamentals can invite scrutiny.",
    },
    "term_sheet": {
        "name": "Lock Term Sheet",
        "public": "Starts exclusive buyer talks and makes an exit window easier to use.",
        "private": "Starts a staged buyer process: exclusive, diligence, then closeable.",
        "risk": "Costs tempo and can strand you if the market snaps shut before close.",
    },
    "blitz_expand": {
        "name": "Blitz Expand",
        "public": "Sudden capacity jump and reported growth story.",
        "private": "Tempo move with stress, risk, and regulatory heat.",
        "risk": "Debt-funded scale can implode under rate or supply shocks.",
    },
    "subsidized_dump": {
        "name": "Subsidized Dumping",
        "public": "Steals share and compresses rivals' margins.",
        "private": "Creates disruption_score that can improve offers but increases risk/regulatory exposure if overused.",
        "risk": "Hurts trust, margins, and regulatory posture; high disruption invites backlash.",
    },
    "fake_traction": {
        "name": "Fake Traction",
        "public": "Reported growth spike that can open the window.",
        "private": "Boosts valuation now; creates fake exposure that decays into scandal pressure.",
        "risk": "Diligence leaks and backlash punish this hard.",
    },
    "accelerated_moat": {
        "name": "Accelerated Moat",
        "public": "Fast moat signal.",
        "private": "Moat delay shortened by legal/IP mess.",
        "risk": "IP shortcuts add diligence risk.",
    },
    "hoard": {
        "name": "Hoard Inputs",
        "public": "Raises supply pressure and gives inventory safety.",
        "private": "Can profit from crunches or sell inputs later.",
        "risk": "Too much hoarding attracts regulators and backlash.",
    },
    "sell_inputs": {
        "name": "Sell Inputs",
        "public": "Monetizes scarce inventory during tight supply.",
        "private": "Converts inventory to cash at current input-price markup.",
        "risk": "Gouging raises scandal and regulatory heat.",
    },
    "diligence_leak": {
        "name": "Diligence Leak",
        "public": "Targets a rival's hidden dirt.",
        "private": "Punishes fake/high-risk targets, reprices dirty banked offers, and grants diligence credit.",
        "risk": "Bad leak damages your own credibility.",
    },
    "lobby": {
        "name": "Lobby Regulators",
        "public": "Reduces regulatory heat and builds influence.",
        "private": "Also hedges regulation once.",
        "risk": "Costs tempo and can look self-serving.",
    },
    "rollup_acquisition": {
        "name": "Roll-up Acquisition",
        "public": "Buys instant scale and a consolidation narrative.",
        "private": "Adds capacity and reported growth; usually financed with toxic paper.",
        "risk": "Integration risk and toxic debt cliffs arrive later.",
    },
    "exit_prepare": {
        "name": "Prepare Exit",
        "public": "Signals banker process and exit readiness.",
        "private": "Required for clean exit_now outside emergency exits.",
        "risk": "Telegraphs intent.",
    },
    "exit_now": {
        "name": "Exit Now",
        "public": "Locks a buyer offer before the final phase; final-phase exits can end the game.",
        "private": "Requires a closeable buyer process unless the window is frothy enough for an emergency offer.",
        "risk": "Banked offers can be clawed back by later risk, debt, defaults, and scandals.",
    },
}


@dataclass
class _TurnEffect:
    appeal_bonus: float = 0.0
    reported_bonus: float = 0.0
    margin_penalty_per_unit: float = 0.0
    sold_inputs_revenue: float = 0.0


class ExitWindowGame:
    """A small deterministic engine with hidden simultaneous orders."""

    def __init__(
        self,
        player_ids: Sequence[str],
        seed: int = 0,
        config: GameConfig | None = None,
    ) -> None:
        self.config = config or GameConfig()
        if not self.config.min_players <= len(player_ids) <= self.config.max_players:
            raise ValueError("The Exit Window supports 2-6 players.")
        if len(set(player_ids)) != len(player_ids):
            raise ValueError("player_ids must be unique.")

        self.rng = random.Random(seed)
        self.players: dict[str, PlayerState] = {
            pid: PlayerState(
                player_id=pid,
                cash=self.config.starting_cash,
                capacity=self.config.starting_capacity,
                quality=self.config.starting_quality,
                brand=self.config.starting_brand,
                team=self.config.starting_team,
                inventory=self.config.starting_inventory,
                influence=self.config.starting_influence,
            )
            for pid in player_ids
        }
        self.player_order = list(player_ids)
        self.world = WorldState(
            demand_base=self.config.demand_per_player * len(player_ids),
            input_cost=self.config.initial_input_cost,
            wage_level=self.config.initial_wage_level,
            capital_heat=self.config.initial_capital_heat,
            regulatory_heat=self.config.initial_regulatory_heat,
            public_trust=self.config.initial_public_trust,
            market_sentiment=self.config.initial_market_sentiment,
            investor_appetite=self.config.initial_investor_appetite,
            rate_environment=self.config.initial_rate_environment,
            buyer_diligence=self.config.initial_buyer_diligence,
            exit_window_score=self.config.initial_exit_window_score,
        )
        self.world.market_maturity = self._market_maturity()
        self.world.effective_exit_window_score = self._effective_exit_window_score()
        self._update_phase_fields()
        self.action_log: list[dict[str, Any]] = []
        self.window_state_history: list[tuple[int, str, float]] = []
        self.market_history: list[dict[str, Any]] = []
        self.last_resolved_event: str | None = None
        self._defaults_this_turn = 0
        self._previous_reported_total = self.world.demand_base
        self._last_reported_growth = 1.0

    def _update_phase_fields(self) -> None:
        if self.world.turn <= 0:
            self.world.quarter = 1
            self.world.turn_in_quarter = 0
        else:
            self.world.quarter = 1 + max(0, self.world.turn - 1) // self.config.quarter_length
            self.world.turn_in_quarter = 1 + max(0, self.world.turn - 1) % self.config.quarter_length
        self.world.phase_name = self._phase_name_for_turn(max(1, self.world.turn))

    def _phase_name_for_turn(self, turn: int) -> str:
        if turn <= 8:
            return "seed"
        if turn <= 16:
            return "positioning"
        if turn <= 24:
            return "growth"
        if turn <= 32:
            return "bubble"
        if turn <= 40:
            return "scrutiny"
        if turn <= 48:
            return "consolidation"
        if turn <= 56:
            return "late_window"
        return "final_exit"

    def _is_final_phase(self) -> bool:
        return self.world.turn >= self.config.final_phase_start_turn

    def _quarter_end(self) -> bool:
        return self.world.turn > 0 and self.world.turn % self.config.quarter_length == 0

    def legal_actions(self, player_id: str) -> list[ActionOption]:
        return [option for option in self.action_options(player_id) if option.legal]

    def action_options(self, player_id: str, include_unavailable: bool = False) -> list[ActionOption]:
        p = self._player(player_id)
        options = [self._action_option(player_id, action) for action in VALID_ACTIONS]
        if include_unavailable:
            return options
        return [option for option in options if option.legal]

    def _action_option(self, player_id: str, action: str) -> ActionOption:
        p = self._player(player_id)
        legal, reason = self._action_legality(player_id, action)
        text = ACTION_TEXT[action]
        risk_warning = text["risk"]
        private_summary = text["private"]
        raw_score = round(self.world.exit_window_score, 2)
        effective_score = round(self._effective_exit_window_score(), 2)
        market_maturity = round(self._market_maturity(), 3)
        timing_context = (
            f" Window raw {raw_score:.2f}, effective {effective_score:.2f}, "
            f"market maturity {market_maturity:.2f}."
        )
        targets: tuple[str, ...] = ()
        categories: tuple[str, ...] = ()
        postures: tuple[str, ...] = PRICE_POSTURES
        emergency = False
        earliest_legal_turn: int | None = None
        blocked_by_timing = False
        offer_preview: dict[str, object] = {}
        if action == "hedge":
            categories = HEDGE_CATEGORIES
            if self.world.queued_event:
                risk_warning = f"{risk_warning} Current warning {self.world.queued_event} maps to hedge category {EVENT_CATEGORIES[self.world.queued_event]}."
        elif action == "subsidized_dump":
            postures = ("dump", "discount")
        elif action == "diligence_leak":
            targets = tuple(pid for pid in self.player_order if pid != player_id and not self.players[pid].exited)
        elif action == "sell_inputs":
            private_summary = f"Sells {self.config.sell_inputs_units} inventory at input_cost * sell_inputs_markup."
        elif action == "exit_now":
            offer_preview = self._exit_offer_preview(player_id)
            normal_close_available = offer_preview["legal_offer_type"] in {"banked_offer", "final_exit"}
            emergency_path = (
                self.config.allow_emergency_exit
                and self.exit_window_state() == "frothy"
                and self.world.turn >= self.config.emergency_exit_min_turn
            )
            emergency = legal and not normal_close_available
            earliest_legal_turn = (
                self.config.emergency_exit_min_turn
                if emergency_path and not normal_close_available
                else self.config.offer_min_turn
                if not self._is_final_phase()
                else self.config.exit_now_min_turn
            )
            blocked_by_timing = self.world.turn < earliest_legal_turn and not emergency_path
            haircut = self._exit_haircut(player_id)[0]
            if normal_close_available:
                risk_warning = (
                    f"{offer_preview['public_reason']} Current expected diligence haircut is {haircut:.2f}."
                    f"{timing_context} Offers start turn {self.config.offer_min_turn}; final exits start turn {self.config.final_phase_start_turn}."
                )
            elif legal and emergency:
                risk_warning = (
                    f"Frothy emergency offer; severe timing risk plus expected haircut {haircut:.2f}."
                    f"{timing_context} Emergency legal after turn {self.config.emergency_exit_min_turn}."
                )
            else:
                risk_warning = (
                    f"Requires closeable buyer process plus an exit window; current stage is {p.buyer_process_stage} "
                    f"and expected haircut is {haircut:.2f}.{timing_context} Earliest offer turn {self.config.offer_min_turn}; final close turn {self.config.final_phase_start_turn}."
                )
        elif action == "term_sheet":
            earliest_legal_turn = self.config.term_sheet_min_turn
            blocked_by_timing = self.world.turn < self.config.term_sheet_min_turn
            risk_warning = (
                f"{risk_warning}{timing_context} Buyer process can start after turn {self.config.term_sheet_min_turn}."
            )
        stage = p.buyer_process_stage if action in {"term_sheet", "exit_now"} else None
        turns_remaining = p.buyer_process_turns_remaining if action in {"term_sheet", "exit_now"} else None
        expected_haircut = self._exit_haircut(player_id)[0] if action in {"term_sheet", "exit_now"} else None
        return ActionOption(
            action=action,
            display_name=text["name"],
            cost=self._action_cost(action),
            requirements=self._action_requirements(action),
            public_effect_summary=text["public"],
            private_effect_summary=private_summary,
            risk_warning=risk_warning,
            postures=postures,
            categories=categories,
            targets=targets,
            emergency=emergency,
            legal=legal,
            reason=reason,
            stage=stage,
            turns_remaining=turns_remaining,
            expected_haircut=expected_haircut,
            posture_effects=self._posture_effect_metadata(),
            earliest_legal_turn=earliest_legal_turn,
            blocked_by_timing=blocked_by_timing,
            raw_exit_window_score=raw_score,
            effective_exit_window_score=effective_score,
            market_maturity=market_maturity,
            expected_game_phase=self._expected_game_phase(),
            offer_preview=offer_preview,
            quarter=self.world.quarter,
            turn_in_quarter=self.world.turn_in_quarter,
        )

    def _action_legality(self, player_id: str, action: str) -> tuple[bool, str]:
        p = self._player(player_id)
        if p.exited:
            return False, "player already exited"
        state = self.exit_window_state()
        cash_checks = {
            "expand": self.config.expand_cost,
            "product": self.config.product_cost,
            "brand": self.config.brand_cost,
            "patent": self.config.patent_cost,
            "hire": self.config.hire_cost_per_wage * self.world.wage_level,
            "hedge": self.config.hedge_cost,
            "blitz_expand": self.config.blitz_cost,
            "subsidized_dump": self.config.subsidized_dump_cost,
            "fake_traction": self.config.fake_traction_cost,
            "accelerated_moat": self.config.accelerated_moat_cost,
            "hoard": self.config.hoard_units * self.world.input_cost,
            "diligence_leak": self.config.diligence_leak_cost,
            "lobby": self.config.lobby_cost,
            "roadshow": self.config.roadshow_cost,
            "term_sheet": self.config.term_sheet_cost,
            "rollup_acquisition": self.config.rollup_cost,
        }
        if action in cash_checks and p.cash < cash_checks[action]:
            return False, f"needs cash >= {cash_checks[action]:.1f}"
        if action in {"expand", "blitz_expand", "rollup_acquisition"} and p.capacity >= self.config.capacity_cap:
            return False, "capacity is already capped"
        if action == "product" and p.quality >= self.config.quality_cap:
            return False, "quality is already capped"
        if action == "brand" and p.brand >= self.config.brand_cap:
            return False, "brand is already capped"
        if action == "patent" and p.moat + len(p.pending_moats) >= self.config.moat_cap:
            return False, "patent moat cap is already committed"
        if action == "accelerated_moat" and p.moat + len(p.pending_moats) >= self.config.moat_cap:
            return False, "moat cap is already committed"
        if action == "hire" and p.team >= self.config.team_cap:
            return False, "team is already capped"
        if action == "sell_inputs" and p.inventory < self.config.sell_inputs_units:
            return False, f"needs inventory >= {self.config.sell_inputs_units}"
        if action == "diligence_leak" and not any(pid != player_id and not other.exited for pid, other in self.players.items()):
            return False, "no active target"
        if action == "exit_prepare" and state not in {"opening", "open", "frothy"}:
            return False, "exit window is closed"
        if action == "term_sheet":
            if self.world.turn < self.config.term_sheet_min_turn:
                return (
                    False,
                    f"buyer market not mature enough; term_sheet legal after turn {self.config.term_sheet_min_turn}",
                )
            if p.offer_cooldown_turns > 0:
                return False, "recent offer cooldown"
            if state not in {"opening", "open", "frothy"}:
                return False, "exit window is closed"
            if p.buyer_process_stage != "none":
                return False, "buyer process already active"
        if action == "exit_now":
            if self.world.turn < self.config.offer_min_turn:
                return False, f"buyer offer market not mature until turn {self.config.offer_min_turn}"
            if p.offer_cooldown_turns > 0:
                return False, "recent offer cooldown"
            emergency_available = (
                self.config.allow_emergency_exit
                and state == "frothy"
                and self.world.turn >= self.config.emergency_exit_min_turn
            )
            if emergency_available:
                return True, "frothy emergency offer available with severe clawback risk"
            if p.buyer_process_stage != "closeable":
                return False, "buyer process is not closeable"
            if self._is_final_phase():
                if state not in {"opening", "open", "frothy"}:
                    return False, "window is not opening/open/frothy"
                return True, "final-phase close available"
            if state not in {"open", "frothy"}:
                return False, "window is not open/frothy"
            return True, "closeable buyer process can bank a pre-final offer"
        return True, "legal"

    def _action_cost(self, action: str) -> str:
        costs = {
            "expand": self.config.expand_cost,
            "product": self.config.product_cost,
            "brand": self.config.brand_cost,
            "patent": self.config.patent_cost,
            "hire": self.config.hire_cost_per_wage * self.world.wage_level,
            "hedge": self.config.hedge_cost,
            "blitz_expand": self.config.blitz_cost,
            "subsidized_dump": self.config.subsidized_dump_cost,
            "fake_traction": self.config.fake_traction_cost,
            "accelerated_moat": self.config.accelerated_moat_cost,
            "hoard": self.config.hoard_units * self.world.input_cost,
            "diligence_leak": self.config.diligence_leak_cost,
            "lobby": self.config.lobby_cost,
            "roadshow": self.config.roadshow_cost,
            "term_sheet": self.config.term_sheet_cost,
            "rollup_acquisition": self.config.rollup_cost,
        }
        if action == "clean_capital":
            return f"adds {self.config.clean_debt:.0f} clean debt"
        if action == "toxic_capital":
            return f"adds {self.config.toxic_debt:.0f} toxic debt"
        if action == "sell_inputs":
            return f"{self.config.sell_inputs_units} inventory"
        return f"{costs[action]:.1f} cash" if action in costs else "none"

    def _action_requirements(self, action: str) -> tuple[str, ...]:
        requirements = {
            "patent": (f"moat + pending_moats < {self.config.moat_cap}",),
            "hedge": ("choose category",),
            "subsidized_dump": ("posture must be dump or discount",),
            "sell_inputs": (f"inventory >= {self.config.sell_inputs_units}",),
            "diligence_leak": ("choose active target",),
            "term_sheet": (
                "exit window opening/open/frothy",
                "no active buyer process",
                "no recent offer cooldown",
                f"world.turn >= {self.config.term_sheet_min_turn}",
            ),
            "exit_prepare": ("exit window opening/open/frothy",),
            "exit_now": (
                f"world.turn >= {self.config.offer_min_turn} for pre-final offer",
                "buyer_process_stage == closeable",
                "exit window open/frothy for banked offers",
                f"world.turn >= {self.config.exit_now_min_turn} for final close",
                f"emergency offer only in frothy after turn {self.config.emergency_exit_min_turn}",
                "recent offer cooldown must be 0",
            ),
        }
        return requirements.get(action, ())

    def validate_order(self, order: Order) -> None:
        if order.action not in VALID_ACTIONS:
            raise ValueError(f"unknown action: {order.action}")
        if order.posture not in PRICE_POSTURES:
            raise ValueError(f"unknown price posture: {order.posture}")

        matches = [opt for opt in self.legal_actions(order.player_id) if opt.action == order.action]
        if not matches:
            raise ValueError(f"{order.action} is not legal for {order.player_id}")
        option = matches[0]
        if order.posture not in option.postures:
            raise ValueError(f"{order.action} cannot use {order.posture} posture")
        if option.categories and order.category not in option.categories:
            raise ValueError(f"{order.action} requires category in {option.categories}")
        if not option.categories and order.category is not None:
            raise ValueError(f"{order.action} does not take a category")
        if option.targets and order.target_id not in option.targets:
            raise ValueError(f"{order.action} requires target in {option.targets}")
        if not option.targets and order.target_id is not None:
            raise ValueError(f"{order.action} does not take a target")

    def play_turn(self, orders: Iterable[Order | dict[str, Any]]) -> TurnReport:
        if self.world.turn >= self.config.max_turns or self.all_exited:
            return self._report(None)

        parsed = [Order.from_obj(order) for order in orders]
        by_player = {order.player_id: order for order in parsed}
        active_ids = [pid for pid in self.player_order if not self.players[pid].exited]
        unknown = set(by_player) - set(self.player_order)
        if unknown:
            raise ValueError(f"unknown player ids in orders: {sorted(unknown)}")

        full_orders = [
            by_player.get(pid, Order(player_id=pid, action="stabilize", posture="standard"))
            for pid in active_ids
        ]
        for order in full_orders:
            self.validate_order(order)

        old_quarter = self.world.quarter
        self.world.turn += 1
        self._update_phase_fields()
        if self.world.quarter != old_quarter:
            self.world.events_this_quarter = 0
        self._defaults_this_turn = 0
        self._decrement_turn_cooldowns()
        self._mature_delayed_effects()
        effects = {pid: _TurnEffect() for pid in self.player_order}
        self._apply_non_market_actions(full_orders, effects)
        resolved_event = self._resolve_queued_event()
        units = self._allocate_demand(full_orders, effects, resolved_event)
        self._apply_financials(full_orders, effects, units, resolved_event)
        self._update_world_pressure(full_orders, resolved_event)
        self._update_exit_window(resolved_event)
        if self.config.quarterly_review_enabled and self._quarter_end():
            self._apply_quarterly_review()
        self._resolve_exit_actions(full_orders)
        self._advance_buyer_processes()
        self._queue_next_event()
        self._record_market_state(resolved_event)
        self._clear_used_hedges(resolved_event)
        self.last_resolved_event = resolved_event
        return self._report(resolved_event)

    @property
    def all_exited(self) -> bool:
        return all(p.exited for p in self.players.values())

    def final_scores(self) -> dict[str, float]:
        scores: dict[str, float] = {}
        for pid in self.players:
            scores[pid] = self._final_due_diligence_score(pid)
        return scores

    def score_player(self, player_id: str, emergency_exit: bool = False) -> float:
        p = self._player(player_id)
        recent_real = self._recent_average(p.units_history, self.config.scoring_recent_window)
        recent_reported = self._recent_average(p.reported_history, self.config.scoring_recent_window)
        report_discount = max(
            0.25,
            1.0
            - p.risk * self.config.fake_reported_discount_per_risk * (0.7 + self.world.buyer_diligence / 8.0)
            - p.diligence_hits * 0.16,
        )
        clean_survivor_bonus = (
            self.config.clean_survivor_score_bonus if p.default_count == 0 and p.risk <= 1.5 and p.stress <= 1.5 else 0.0
        )
        bad_market_survivor_bonus = (
            self.config.bad_market_survivor_score_bonus
            if self.exit_window_state() in {"closed", "closing"} and p.default_count == 0 and p.risk <= 1.5
            else 0.0
        )
        reported_weight = 1.6 + self.world.investor_appetite * 0.12
        inventory_option_value = min(
            self.config.hoarder_inventory_offer_value_cap,
            p.inventory * max(0.5, self.world.input_cost * 0.45),
        )
        enterprise = (
            10.0
            + p.cash
            + recent_real * 3.6
            + recent_reported * report_discount * reported_weight
            + p.total_real_units * 0.18
            + p.capacity * 1.0
            + p.quality * 1.7
            + p.brand * 1.7
            + p.team * 2.0
            + p.moat * self.config.moat_score_bonus
            + p.influence * 0.5
            + p.opponents_exposed * 8.0
            + inventory_option_value
            + p.disruption_score * self.config.disruption_score_value
            + p.diligence_credit * self.config.diligence_credit_score_value
            + clean_survivor_bonus
            + bad_market_survivor_bonus
        )
        state = self.exit_window_state()
        window_mult = {
            "closed": 0.82,
            "closing": 0.94,
            "opening": 1.06,
            "open": 1.18,
            "frothy": 1.28,
        }[state]
        enterprise *= window_mult * (1.0 + p.moat * self.config.moat_multiplier)
        haircut, _components = self._exit_haircut(player_id)
        enterprise *= haircut
        p.exit_haircut_last = haircut
        p.exit_readiness_last = haircut
        penalties = (
            p.clean_debt * 0.65
            + p.toxic_debt * 1.15
            + p.risk * 4.25
            + p.stress * 5.5
            + p.default_count * self.config.default_score_penalty
            + p.diligence_hits * self.config.diligence_exit_penalty
            + p.operational_drift * self.config.operational_drift_score_penalty
            + self.world.scandal_pressure * p.risk * 0.30
        )
        score = enterprise - penalties
        if emergency_exit:
            score *= self.config.emergency_exit_penalty
        return round(score, 2)

    def _exit_haircut(self, player_id: str) -> tuple[float, dict[str, float]]:
        p = self._player(player_id)
        recent_real = self._recent_average(p.units_history, self.config.scoring_recent_window)
        history_depth = min(1.0, len(p.units_history) / self.config.exit_history_full_turns)
        traction_depth = min(
            1.0,
            recent_real / max(1.0, p.capacity * self.config.exit_capacity_utilization_target),
        )
        fundamental_depth = min(1.0, (p.quality + p.brand + p.moat) / self.config.exit_fundamental_target)
        window_patience = min(1.0, self.world.exit_window_open_turns / self.config.exit_window_full_turns)
        closeable_stage_bonus = self.config.exit_closeable_stage_bonus if p.buyer_process_stage == "closeable" else 0.0
        operating_age = len(p.units_history)
        operating_age_drag = 0.0
        if operating_age < self.config.exit_now_min_turn:
            operating_age_drag = (self.config.exit_now_min_turn - operating_age) * 0.025
        drift_drag = min(
            self.config.operational_drift_haircut_drag_cap,
            p.operational_drift * self.config.operational_drift_haircut_drag,
        )
        disruption_bonus = min(
            self.config.disruption_haircut_bonus_cap,
            p.disruption_score * self.config.disruption_haircut_bonus_per_point,
        )
        process_quality_bonus = p.process_quality * self.config.process_quality_haircut_bonus_per_point
        diligence_drag = min(
            self.config.exit_diligence_drag_cap,
            p.diligence_hits * self.config.exit_diligence_hit_drag
            + p.risk * self.config.exit_risk_drag
            + p.stress * self.config.exit_stress_drag
            + p.toxic_debt * self.config.exit_toxic_debt_drag
            + max(0.0, self.world.buyer_diligence - 4.0) * self.config.exit_buyer_diligence_drag,
        )
        haircut = self._clamp(
            self.config.exit_haircut_base
            + self.config.exit_haircut_history_weight * history_depth
            + self.config.exit_haircut_traction_weight * traction_depth
            + self.config.exit_haircut_fundamental_weight * fundamental_depth
            + self.config.exit_haircut_window_weight * window_patience
            + closeable_stage_bonus
            + disruption_bonus
            + process_quality_bonus
            - diligence_drag
            - operating_age_drag
            - drift_drag,
            self.config.exit_haircut_floor,
            self.config.exit_haircut_ceiling,
        )
        components = {
            "history_depth": round(history_depth, 4),
            "traction_depth": round(traction_depth, 4),
            "fundamental_depth": round(fundamental_depth, 4),
            "window_patience": round(window_patience, 4),
            "closeable_stage_bonus": round(closeable_stage_bonus, 4),
            "diligence_drag": round(diligence_drag, 4),
            "operating_age_drag": round(operating_age_drag, 4),
            "operational_drift_drag": round(drift_drag, 4),
            "disruption_bonus": round(disruption_bonus, 4),
            "process_quality_bonus": round(process_quality_bonus, 4),
        }
        return round(haircut, 4), components

    def _offer_lock_ratio(self, player_id: str) -> float:
        p = self._player(player_id)
        ratio = self.config.offer_lock_base + self.config.offer_lock_maturity_weight * self._market_maturity()
        if self.exit_window_state() == "frothy":
            ratio += self.config.offer_lock_frothy_bonus
        if p.buyer_process_stage == "closeable":
            ratio += self.config.offer_lock_closeable_bonus
        ratio += min(
            self.config.disruption_offer_lock_bonus_cap,
            p.disruption_score * self.config.disruption_offer_lock_bonus_per_point,
        )
        ratio += p.process_quality * self.config.process_quality_lock_bonus_per_point
        ratio += p.moat * self.config.moat_offer_lock_bonus_per_moat
        ratio += min(
            self.config.diligence_credit_offer_lock_bonus_cap,
            p.diligence_credit * self.config.diligence_credit_offer_lock_bonus_per_point,
        )
        ratio -= self._dirty_lock_drag(p)
        return round(self._clamp(ratio, 0.50, 0.98), 4)

    def _dirty_lock_drag(self, p: PlayerState) -> float:
        drag = (
            p.risk * self.config.offer_lock_risk_drag
            + p.toxic_debt * self.config.offer_lock_toxic_debt_drag
            + p.stress * self.config.offer_lock_stress_drag
            + p.default_count * self.config.offer_lock_default_drag
        )
        return min(self.config.offer_lock_dirty_drag_cap, drag)

    def _offer_protection_reduction(self, p: PlayerState) -> float:
        moat_reduction = min(
            self.config.moat_clawback_reduction_cap,
            p.moat * self.config.moat_clawback_reduction_per_moat,
        )
        process_reduction = min(
            self.config.process_quality_static_clawback_reduction_cap,
            p.process_quality * self.config.process_quality_static_clawback_reduction_per_point,
        )
        disruption_reduction = min(
            self.config.disruption_clawback_reduction_cap,
            p.disruption_score * self.config.disruption_clawback_reduction_per_point,
        )
        return min(0.35, moat_reduction + process_reduction + disruption_reduction)

    def _create_exit_offer(self, player_id: str) -> ExitOffer:
        p = self._player(player_id)
        raw_score = self.score_player(player_id, emergency_exit=False)
        lock_ratio = self._offer_lock_ratio(player_id)
        locked_score = round(raw_score * lock_ratio, 2)
        offer = ExitOffer(
            offer_id=f"{player_id}-offer-{len(p.offers) + 1}-t{self.world.turn}",
            turn=self.world.turn,
            raw_score=raw_score,
            locked_score=locked_score,
            lock_ratio=lock_ratio,
            window_state=self.exit_window_state(),
            buyer_diligence_at_offer=round(self.world.buyer_diligence, 4),
            risk_at_offer=round(p.risk, 4),
            stress_at_offer=round(p.stress, 4),
            clean_debt_at_offer=round(p.clean_debt, 4),
            toxic_debt_at_offer=round(p.toxic_debt, 4),
            default_count_at_offer=p.default_count,
            scandal_pressure_at_offer=round(self.world.scandal_pressure, 4),
            fake_exposure_at_offer=round(p.fake_exposure, 4),
            extra_clawback=0.0,
            diligence_leak_hits=0,
            static_dirty_clawback_last=0.0,
            delta_clawback_last=0.0,
            protection_reduction_last=0.0,
        )
        p.offers.append(offer)
        p.offers.sort(key=lambda item: item.locked_score, reverse=True)
        del p.offers[self.config.max_offers_kept :]
        for current in p.offers:
            current.clawback = round(self._offer_clawback(player_id, current), 2)
            current.final_value = round(max(0.0, current.locked_score - current.clawback), 2)
        best = max(p.offers, key=lambda item: item.final_value)
        p.best_offer_score = best.final_value
        p.best_offer_turn = best.turn
        p.offer_cooldown_turns = self.config.buyer_process_cooldown_after_offer
        p.post_offer_distraction_turns = 2
        p.buyer_process_stage = "none"
        p.buyer_process_turns_remaining = 0
        p.buyer_process_entered_turn = None
        p.buyer_process_expires_turn = None
        p.prepared_exit = False
        p.term_sheet_turns = 0
        return offer

    def _offer_clawback(self, player_id: str, offer: ExitOffer) -> float:
        return self._offer_clawback_components(player_id, offer)["total"]

    def _offer_clawback_components(self, player_id: str, offer: ExitOffer) -> dict[str, float]:
        p = self._player(player_id)
        risk_delta = max(0.0, p.risk - offer.risk_at_offer)
        stress_delta = max(0.0, p.stress - offer.stress_at_offer)
        debt_delta = max(
            0.0,
            (p.clean_debt + p.toxic_debt) - (offer.clean_debt_at_offer + offer.toxic_debt_at_offer),
        )
        default_delta = max(0, p.default_count - offer.default_count_at_offer)
        scandal_delta = max(0.0, self.world.scandal_pressure - offer.scandal_pressure_at_offer)
        positive_locked_score = max(0.0, offer.locked_score)
        hard_default_clawback = positive_locked_score * self.config.offer_default_hard_haircut * default_delta
        risk_clawback = risk_delta * self.config.offer_clawback_risk_delta
        stress_clawback = stress_delta * self.config.offer_clawback_stress_delta
        debt_clawback = debt_delta * self.config.offer_clawback_debt_delta
        default_clawback = default_delta * self.config.offer_clawback_default_delta
        scandal_clawback = scandal_delta * self.config.offer_clawback_scandal_delta
        delta_clawback = (
            risk_clawback
            + stress_clawback
            + debt_clawback
            + default_clawback
            + scandal_clawback
            + hard_default_clawback
        )
        static_dirty = (
            offer.risk_at_offer * self.config.offer_static_risk_clawback
            + offer.toxic_debt_at_offer * self.config.offer_static_toxic_debt_clawback
            + offer.stress_at_offer * self.config.offer_static_stress_clawback
            + offer.default_count_at_offer * self.config.offer_static_default_clawback
            + offer.scandal_pressure_at_offer * self.config.offer_static_scandal_clawback
            + offer.fake_exposure_at_offer * self.config.offer_static_fake_exposure_clawback
        )
        diligence_factor = max(0.0, self.world.buyer_diligence - offer.buyer_diligence_at_offer) / 6.0
        static_dirty *= min(1.0, 0.35 + diligence_factor)
        static_dirty = min(static_dirty, positive_locked_score * self.config.offer_static_clawback_cap_ratio)
        protection_reduction = self._offer_protection_reduction(p)
        pre_protection = delta_clawback + static_dirty + offer.extra_clawback
        total = max(0.0, pre_protection * (1.0 - protection_reduction))
        offer.static_dirty_clawback_last = round(static_dirty, 4)
        offer.delta_clawback_last = round(delta_clawback, 4)
        offer.protection_reduction_last = round(protection_reduction, 4)
        offer.clawback = round(total, 2)
        offer.final_value = round(max(0.0, offer.locked_score - offer.clawback), 2)
        return {
            "risk": round(risk_clawback, 4),
            "stress": round(stress_clawback, 4),
            "debt": round(debt_clawback, 4),
            "default": round(default_clawback, 4),
            "scandal": round(scandal_clawback, 4),
            "hard_default": round(hard_default_clawback, 4),
            "delta_clawback": round(delta_clawback, 4),
            "static_dirty": round(static_dirty, 4),
            "extra": round(offer.extra_clawback, 4),
            "pre_protection": round(pre_protection, 4),
            "protection_reduction": round(protection_reduction, 4),
            "total": round(total, 4),
        }

    def _best_offer_value(self, player_id: str) -> float:
        p = self._player(player_id)
        best = 0.0
        for offer in p.offers:
            offer.clawback = round(self._offer_clawback(player_id, offer), 2)
            offer.final_value = round(max(0.0, offer.locked_score - offer.clawback), 2)
            best = max(best, offer.final_value)
        if p.offers:
            best_offer = max(p.offers, key=lambda item: item.final_value)
            p.best_offer_score = best_offer.final_value
            p.best_offer_turn = best_offer.turn
        return round(best, 2)

    def _final_due_diligence_score(self, player_id: str) -> float:
        p = self._player(player_id)
        current = self.score_player(player_id)
        offer_value = self._best_offer_value(player_id)
        if p.final_exited or (p.exited and p.exit_turn is not None and p.exit_turn >= self.config.final_phase_start_turn):
            return round(max(current * self.config.final_offer_bonus, offer_value), 2)
        if offer_value > 0:
            return round(max(current, offer_value), 2)
        if self.world.turn >= self.config.max_turns:
            return round(current - self.config.missed_exit_penalty - p.cash * self.config.missed_exit_cash_discount, 2)
        return round(current, 2)

    def _exit_offer_preview(self, player_id: str) -> dict[str, object]:
        p = self._player(player_id)
        state = self.exit_window_state()
        legal_type = "none"
        reason = "No offer can be locked yet."
        if (
            self.config.allow_emergency_exit
            and self.world.turn >= self.config.emergency_exit_min_turn
            and state == "frothy"
            and p.offer_cooldown_turns == 0
        ):
            legal_type = "emergency_offer"
            reason = "Frothy emergency offer can be locked before the process is closeable."
        if p.buyer_process_stage == "closeable" and p.offer_cooldown_turns == 0:
            if self._is_final_phase() and state in {"opening", "open", "frothy"}:
                legal_type = "final_exit"
                reason = "Final phase close would end active turns."
            elif self.world.turn >= self.config.offer_min_turn and state in {"open", "frothy"}:
                legal_type = "banked_offer"
                reason = "Pre-final close would bank an offer; player keeps operating."
        return {
            "legal_offer_type": legal_type,
            "estimated_lock_ratio": self._offer_lock_ratio(player_id),
            "dirty_lock_drag": round(self._dirty_lock_drag(p), 4),
            "public_reason": reason,
            "would_end_player_turns": legal_type == "final_exit",
            "best_offer_score": p.best_offer_score,
            "best_offer_turn": p.best_offer_turn,
        }

    def _buyer_process_can_close(self, p: PlayerState) -> bool:
        return p.buyer_process_stage == "closeable"

    def _start_buyer_process(self, p: PlayerState) -> None:
        p.prepared_exit = True
        p.buyer_process_stage = "exclusive"
        p.buyer_process_turns_remaining = self.config.buyer_stage_exclusive_turns
        p.buyer_process_entered_turn = self.world.turn
        p.buyer_process_expires_turn = (
            self.world.turn
            + self.config.buyer_stage_exclusive_turns
            + self.config.buyer_stage_diligence_turns
            + self.config.buyer_stage_closeable_turns
        )
        p.term_sheet_turns = (
            self.config.buyer_stage_exclusive_turns
            + self.config.buyer_stage_diligence_turns
            + self.config.buyer_stage_closeable_turns
        )

    def _advance_buyer_processes(self) -> None:
        for p in self.players.values():
            if p.exited or p.buyer_process_stage == "none":
                continue
            if p.buyer_process_entered_turn == self.world.turn:
                continue
            p.buyer_process_turns_remaining = max(0, p.buyer_process_turns_remaining - 1)
            p.term_sheet_turns = max(0, p.term_sheet_turns - 1)
            if p.buyer_process_turns_remaining > 0:
                continue
            if p.buyer_process_stage == "exclusive":
                p.buyer_process_stage = "diligence"
                p.buyer_process_turns_remaining = self.config.buyer_stage_diligence_turns
                p.buyer_process_entered_turn = self.world.turn
            elif p.buyer_process_stage == "diligence":
                p.buyer_process_stage = "closeable"
                p.buyer_process_turns_remaining = self.config.buyer_stage_closeable_turns
                p.buyer_process_entered_turn = self.world.turn
            elif p.buyer_process_stage == "closeable":
                p.buyer_process_stage = "none"
                p.buyer_process_turns_remaining = 0
                p.buyer_process_entered_turn = None
                p.buyer_process_expires_turn = None
                p.prepared_exit = False
                p.term_sheet_turns = 0
                p.process_quality = max(0, p.process_quality - self.config.process_quality_decay_on_failed_window)

    def _posture_effect_metadata(self) -> dict[str, dict[str, object]]:
        return {
            "dump": {
                "price": self.config.price_postures["dump"].price,
                "appeal": self.config.price_postures["dump"].appeal,
                "exit_timing": "can raise reported units but hurts trust/margins if paired with dirty actions",
            },
            "discount": {
                "price": self.config.price_postures["discount"].price,
                "appeal": self.config.price_postures["discount"].appeal,
                "exit_timing": "safer volume posture; lower margin",
            },
            "standard": {
                "price": self.config.price_postures["standard"].price,
                "appeal": self.config.price_postures["standard"].appeal,
                "exit_timing": "neutral posture; cleanest default",
            },
            "premium": {
                "price": self.config.price_postures["premium"].price,
                "appeal": self.config.price_postures["premium"].appeal,
                "exit_timing": "best with quality+brand+moat; weaker volume but higher margin signal",
            },
        }

    def exit_window_state(self) -> str:
        score = self._effective_exit_window_score()
        if score < self.config.exit_opening_min:
            return "closed"
        if score < self.config.exit_open_min:
            return "closing" if self.world.exit_window_trend < 0 else "opening"
        if score < self.config.exit_frothy_min:
            return "open"
        return "frothy"

    def _market_maturity(self) -> float:
        return self._clamp(
            self.world.turn / max(1, self.config.exit_market_maturity_full_turn),
            0.0,
            1.0,
        )

    def _effective_exit_window_score(self) -> float:
        return max(0.0, self.world.exit_window_score - self._market_maturity_drag())

    def _market_maturity_drag(self) -> float:
        drag = max(0, self.config.exit_market_maturity_full_turn - self.world.turn)
        return drag * self.config.exit_market_maturity_drag_per_missing_turn

    def _expected_game_phase(self) -> str:
        return self.world.phase_name

    def _player(self, player_id: str) -> PlayerState:
        try:
            return self.players[player_id]
        except KeyError as exc:
            raise ValueError(f"unknown player_id: {player_id}") from exc

    def _progress_required(self, current_level: int, track: str) -> int:
        if track in {"quality", "brand"}:
            if current_level < 3:
                return 1
            if current_level < 6:
                return 2
            if current_level < 9:
                return 3
            return 4
        if current_level < 4:
            return 1
        if current_level < 7:
            return 2
        return 3

    def _apply_progress_gain(self, p: PlayerState, track: str, amount: int = 1) -> None:
        if track == "quality":
            if p.quality < self.config.early_direct_quality_cap:
                p.quality = min(self.config.quality_cap, p.quality + amount)
                return
            p.product_progress += amount
            while p.quality < self.config.quality_cap:
                required = self._progress_required(p.quality, "quality")
                if p.product_progress < required:
                    break
                p.product_progress -= required
                p.quality += 1
        elif track == "brand":
            if p.brand < self.config.early_direct_brand_cap:
                p.brand = min(self.config.brand_cap, p.brand + amount)
                return
            p.brand_progress += amount
            while p.brand < self.config.brand_cap:
                required = self._progress_required(p.brand, "brand")
                if p.brand_progress < required:
                    break
                p.brand_progress -= required
                p.brand += 1
        elif track == "team":
            if p.team < self.config.early_direct_team_cap:
                p.team = min(self.config.team_cap, p.team + amount)
                return
            p.team_progress += amount
            while p.team < self.config.team_cap:
                required = self._progress_required(p.team, "team")
                if p.team_progress < required:
                    break
                p.team_progress -= required
                p.team += 1

    def _mature_delayed_effects(self) -> None:
        for p in self.players.values():
            prior_fake = p.fake_exposure
            p.fake_exposure *= self.config.fake_traction_decay
            p.disruption_score *= self.config.disruption_decay
            self.world.scandal_pressure += max(0.0, prior_fake - p.fake_exposure) * self.config.fake_scandal_lag
            matured = 0
            next_pending: list[int] = []
            for turns in p.pending_moats:
                turns -= 1
                if turns <= 0:
                    matured += 1
                else:
                    next_pending.append(turns)
            if matured:
                p.moat = min(self.config.moat_cap, p.moat + matured)
            p.pending_moats = next_pending

    def _decrement_turn_cooldowns(self) -> None:
        for p in self.players.values():
            p.offer_cooldown_turns = max(0, p.offer_cooldown_turns - 1)
            p.post_offer_distraction_turns = max(0, p.post_offer_distraction_turns - 1)

    def _apply_non_market_actions(self, orders: list[Order], effects: dict[str, _TurnEffect]) -> None:
        leaks: list[tuple[str, str]] = []
        for order in orders:
            p = self.players[order.player_id]
            if self.world.turn == 1:
                p.opening_action = order.action
            self.action_log.append(
                {
                    "turn": self.world.turn,
                    "player_id": order.player_id,
                    "action": order.action,
                    "posture": order.posture,
                    "category": order.category,
                    "target_id": order.target_id,
                }
            )
            if order.action != "stabilize":
                p.operational_drift = max(0.0, p.operational_drift - self.config.non_stabilize_drift_recovery)

            if order.action == "expand":
                p.cash -= self.config.expand_cost
                p.capacity = min(self.config.capacity_cap, p.capacity + self.config.expand_capacity_gain)
            elif order.action == "product":
                p.cash -= self.config.product_cost
                self._apply_progress_gain(p, "quality", self.config.product_progress_base)
                self.world.public_trust += 0.12
            elif order.action == "brand":
                p.cash -= self.config.brand_cost
                self._apply_progress_gain(p, "brand", self.config.brand_progress_base)
                p.last_brand_action_turn = self.world.turn
                self.world.market_sentiment += 0.16
            elif order.action == "patent":
                p.cash -= self.config.patent_cost
                p.pending_moats.append(self.config.patent_delay)
                p.risk += self.config.standard_patent_risk
                self.world.investor_appetite += 0.08
            elif order.action == "hire":
                p.cash -= self.config.hire_cost_per_wage * self.world.wage_level
                self._apply_progress_gain(p, "team", self.config.team_progress_base)
            elif order.action == "stabilize":
                repeat = (
                    p.last_major_action == "stabilize"
                    or (
                        p.last_stabilize_turn is not None
                        and self.world.turn - p.last_stabilize_turn <= self.config.stabilize_repeat_window
                    )
                )
                cash_gain = self.config.stabilize_repeat_cash_gain if repeat else self.config.stabilize_cash_gain
                stress_reduction = (
                    self.config.stabilize_repeat_stress_reduction
                    if repeat
                    else self.config.stabilize_stress_reduction
                )
                p.cash += cash_gain
                p.stress = max(0.0, p.stress - stress_reduction)
                p.risk = max(0.0, p.risk - self.config.stabilize_risk_reduction)
                p.consecutive_stabilizes = p.consecutive_stabilizes + 1 if repeat else 1
                p.operational_drift += self.config.stabilize_drift_gain
                p.last_stabilize_turn = self.world.turn
                if p.consecutive_stabilizes >= self.config.stabilize_brand_decay_threshold:
                    p.brand = max(0, p.brand - self.config.stabilize_brand_decay_amount)
                    self.world.public_trust = max(0.0, self.world.public_trust - self.config.stabilize_trust_penalty)
            elif order.action == "hedge":
                p.cash -= self.config.hedge_cost
                p.hedges.add(str(order.category))
                p.influence = min(7, p.influence + 1)
                p.stress = max(0.0, p.stress - 0.4)
            elif order.action == "clean_capital":
                p.cash += self.config.clean_cash
                p.clean_debt += self.config.clean_debt
                self.world.capital_heat += 1.0
                self.world.investor_appetite += 0.25
            elif order.action == "toxic_capital":
                p.cash += self.config.toxic_cash
                p.toxic_debt += self.config.toxic_debt
                p.risk += self.config.toxic_risk
                p.stress += self.config.toxic_stress
                self.world.capital_heat += 2.0
                self.world.investor_appetite += 0.75
                self.world.market_sentiment += 0.35
                self.world.scandal_pressure += 0.15
            elif order.action == "roadshow":
                p.cash -= self.config.roadshow_cost
                p.influence = min(7, p.influence + 1)
                p.roadshow_count += 1
                p.last_roadshow_turn = self.world.turn
                p.process_quality = min(
                    self.config.process_quality_max,
                    p.process_quality + self.config.roadshow_process_quality_gain,
                )
                self.world.market_sentiment += self.config.roadshow_sentiment
                self.world.investor_appetite += self.config.roadshow_appetite_gain
                self.world.buyer_diligence += self.config.roadshow_buyer_diligence_gain
                forecast = self.world.exit_window_score + self.world.exit_window_trend + self.config.roadshow_forecast_bonus
                if forecast >= self.config.exit_frothy_min:
                    p.exit_forecast = "frothy soon"
                elif forecast >= self.config.exit_open_min:
                    p.exit_forecast = "open soon"
                elif forecast >= self.config.exit_opening_min:
                    p.exit_forecast = "opening soon"
                else:
                    p.exit_forecast = "closed unless sentiment improves"
            elif order.action == "term_sheet":
                p.cash -= self.config.term_sheet_cost
                self._start_buyer_process(p)
                p.influence = min(7, p.influence + 1)
                p.process_quality = min(
                    self.config.process_quality_max,
                    p.process_quality + self.config.term_sheet_process_quality_gain,
                )
                self.world.market_sentiment += self.config.term_sheet_sentiment_gain
                self.world.buyer_diligence += self.config.term_sheet_buyer_diligence_gain
            elif order.action == "blitz_expand":
                p.cash -= self.config.blitz_cost
                p.capacity = min(self.config.capacity_cap, p.capacity + self.config.blitz_capacity_gain)
                p.risk += self.config.blitz_risk
                p.stress += self.config.blitz_stress
                self.world.regulatory_heat += 1.0
                self.world.capital_heat += 0.5
                self.world.market_sentiment += 0.25
                self.world.scandal_pressure += 0.2
            elif order.action == "subsidized_dump":
                p.cash -= self.config.subsidized_dump_cost
                p.risk += 0.05
                effects[p.player_id].appeal_bonus += self.config.subsidized_dump_appeal_bonus
                effects[p.player_id].margin_penalty_per_unit += self.config.subsidized_dump_margin_penalty
                effects[p.player_id].reported_bonus += 20.0 + p.capacity * 0.75
                self.world.public_trust -= 0.16
                self.world.regulatory_heat += 0.25
                self.world.market_sentiment += 0.15
                self.world.scandal_pressure += 0.08
            elif order.action == "fake_traction":
                p.cash -= self.config.fake_traction_cost
                fake_units = self.config.fake_traction_units + p.brand + p.capacity * 0.25
                if order.posture == "dump":
                    fake_units *= 0.75
                effects[p.player_id].reported_bonus += fake_units
                p.fake_exposure += 2.0
                p.risk += self.config.fake_traction_risk
                self.world.capital_heat += 0.5
                self.world.market_sentiment += 0.9
                self.world.investor_appetite += 0.65
                self.world.scandal_pressure += 0.25
                self.world.public_trust -= 0.2
            elif order.action == "accelerated_moat":
                p.cash -= self.config.accelerated_moat_cost
                p.pending_moats.append(self.config.accelerated_moat_delay)
                p.risk += self.config.accelerated_moat_risk
                self.world.regulatory_heat += 0.3
                self.world.scandal_pressure += 0.15
            elif order.action == "hoard":
                p.cash -= self.config.hoard_units * self.world.input_cost
                p.inventory += self.config.hoard_units
                p.risk += self.config.hoard_risk
                self.world.input_cost += self.config.hoard_supply_pressure
                self.world.supply_pressure += 1.2
                self.world.regulatory_heat += 1.0
                self.world.scandal_pressure += 0.25
            elif order.action == "sell_inputs":
                sold = min(self.config.sell_inputs_units, p.inventory)
                p.inventory -= sold
                revenue = sold * self.world.input_cost * self.config.sell_inputs_markup
                p.cash += revenue
                if self.world.supply_pressure >= 4.5:
                    p.influence = min(4, p.influence + 1)
                effects[p.player_id].sold_inputs_revenue += revenue
                self.world.public_trust -= 0.2
                self.world.regulatory_heat += 0.4
                self.world.scandal_pressure += 0.2
            elif order.action == "diligence_leak":
                p.cash -= self.config.diligence_leak_cost
                p.risk += 0.5
                leaks.append((p.player_id, str(order.target_id)))
            elif order.action == "lobby":
                p.cash -= self.config.lobby_cost
                p.influence = min(7, p.influence + 1)
                p.hedges.add("regulation")
                self.world.regulatory_heat = max(0.0, self.world.regulatory_heat - self.config.lobby_regulatory_reduction)
                self.world.buyer_diligence = max(0.0, self.world.buyer_diligence - 0.35)
            elif order.action == "rollup_acquisition":
                p.cash -= self.config.rollup_cost
                p.capacity = min(self.config.capacity_cap, p.capacity + self.config.rollup_capacity_gain)
                p.team = min(self.config.team_cap, p.team + 1)
                p.toxic_debt += self.config.rollup_toxic_debt
                p.risk += self.config.rollup_risk
                effects[p.player_id].reported_bonus += self.config.rollup_reported_units
                self.world.capital_heat += 1.0
                self.world.investor_appetite += 0.7
                self.world.market_sentiment += 0.45
                self.world.scandal_pressure += 0.6
            elif order.action == "exit_prepare":
                p.prepared_exit = True
            elif order.action == "exit_now":
                pass
            p.last_major_action = order.action
        for attacker_id, target_id in leaks:
            self._resolve_diligence_leak(attacker_id, target_id)

    def _resolve_diligence_leak(self, attacker_id: str, target_id: str) -> None:
        attacker = self.players[attacker_id]
        target = self.players[target_id]
        process_bonus = (
            self.config.diligence_leak_process_bonus
            if target.buyer_process_stage in {"exclusive", "diligence", "closeable"}
            else 0.0
        )
        dirt = (
            target.risk
            + target.stress * 0.75
            + target.toxic_debt / 8.0
            + target.fake_exposure * 1.5
            + target.diligence_hits * 2.0
            + process_bonus
        )
        if dirt >= self.config.diligence_leak_threshold:
            target.brand = max(0, target.brand - self.config.diligence_leak_brand_penalty)
            target.risk += self.config.diligence_leak_risk_penalty
            target.fake_exposure += min(1.5, dirt * 0.12)
            target.diligence_hits += 1
            if target.offers:
                added = (
                    self.config.diligence_leak_offer_clawback
                    + target.risk * self.config.diligence_leak_offer_clawback_per_risk
                    + target.toxic_debt * self.config.diligence_leak_offer_clawback_per_toxic_debt
                )
                for offer in target.offers:
                    offer.extra_clawback += added
                    offer.diligence_leak_hits += 1
                    self._offer_clawback(target_id, offer)
            if target.buyer_process_stage in {"diligence", "closeable"}:
                target.buyer_process_stage = "diligence"
                target.buyer_process_turns_remaining = max(
                    target.buyer_process_turns_remaining,
                    self.config.diligence_leak_process_delay_turns,
                )
                target.buyer_process_entered_turn = self.world.turn
            attacker.opponents_exposed += 1
            attacker.diligence_credit += self.config.diligence_leak_attacker_credit
            attacker.influence = min(7, attacker.influence + 1)
            self.world.regulatory_heat += 0.8
            self.world.scandal_pressure += min(2.8, dirt * 0.24)
            self.world.public_trust -= 0.25
            self.world.buyer_diligence += 0.75
        else:
            attacker.brand = max(0, attacker.brand - 1)
            attacker.risk += 1.0
            attacker.stress += 0.5
            self.world.public_trust -= 0.3
            self.world.regulatory_heat += 0.4
            self.world.scandal_pressure += 0.1

    def _resolve_queued_event(self) -> str | None:
        event = self.world.queued_event
        self.world.queued_event = None
        if not event:
            return None
        self.world.event_history.append(event)
        self.world.events_this_quarter += 1
        if event == "rate_shock":
            self.world.capital_heat = max(0.0, self.world.capital_heat - 2.0)
            self.world.rate_environment += 1.0
            self.world.investor_appetite -= 1.0
        elif event == "regulatory_enforcement":
            self.world.regulatory_heat = max(0.0, self.world.regulatory_heat - 3.0)
            self.world.buyer_diligence += 1.0
            self.world.scandal_pressure = max(0.0, self.world.scandal_pressure - 0.7)
            for p in self.players.values():
                if p.exited or "regulation" in p.hedges:
                    continue
                dirt = p.risk + p.toxic_debt / 10.0 + p.fake_exposure
                if dirt >= 3.0:
                    p.cash -= self.config.regulatory_fine
                    p.stress += 1.0
                    p.diligence_hits += 1
        elif event == "supply_crunch":
            self.world.input_cost += 1.0
            self.world.supply_pressure = max(0.0, self.world.supply_pressure - 1.0)
        elif event == "talent_strike":
            self.world.wage_level += 1.0
        elif event == "demand_backlash":
            self.world.public_trust = max(0.0, self.world.public_trust - 0.45)
            self.world.market_sentiment -= 0.55
            self.world.investor_appetite -= 0.30
            for p in self.players.values():
                if p.fake_exposure >= 1.0 and "demand" not in p.hedges:
                    p.brand = max(0, p.brand - 1)
        elif event == "demand_boom":
            self.world.public_trust = min(10.0, self.world.public_trust + 0.4)
            self.world.capital_heat += 0.4
            self.world.market_sentiment += 0.8
            self.world.investor_appetite += 0.5
        return event

    def _allocate_demand(
        self,
        orders: list[Order],
        effects: dict[str, _TurnEffect],
        event: str | None,
    ) -> dict[str, int]:
        active_orders = [order for order in orders if not self.players[order.player_id].exited]
        if not active_orders:
            return {}
        demand = self.world.demand_base * (0.82 + self.world.public_trust / 10.0)
        if event == "demand_boom":
            demand *= 1.28
        elif event == "demand_backlash":
            demand *= 0.68
        demand_int = max(len(active_orders), int(round(demand)))

        appeals: dict[str, float] = {}
        for order in active_orders:
            p = self.players[order.player_id]
            if order.action in {"hoard", "sell_inputs", "exit_now"}:
                appeals[p.player_id] = 0.0
                continue
            posture = self.config.price_postures[order.posture]
            stat_support = 1.0 + p.quality * 0.12 + p.brand * 0.10 + p.moat * 0.18 + p.team * 0.04
            if p.pending_moats:
                stat_support *= max(0.55, 1.0 - 0.15 * len(p.pending_moats))
            if order.posture == "premium":
                if p.quality + p.brand + p.moat < 5:
                    stat_support *= 0.72
                else:
                    stat_support *= 1.12
            appeal_mult = max(0.05, posture.appeal + effects[p.player_id].appeal_bonus)
            appeals[p.player_id] = p.capacity * appeal_mult * stat_support

        remaining = set(appeals)
        units = {pid: 0 for pid in appeals}
        remaining_demand = demand_int
        while remaining and remaining_demand > 0:
            total_appeal = sum(appeals[pid] for pid in remaining)
            if total_appeal <= 0:
                break
            raw = {pid: remaining_demand * appeals[pid] / total_appeal for pid in remaining}
            capped = [pid for pid, amount in raw.items() if amount >= self.players[pid].capacity]
            if capped:
                for pid in capped:
                    units[pid] = self.players[pid].capacity
                    remaining.remove(pid)
                remaining_demand = demand_int - sum(units.values())
                continue
            floors = {pid: math.floor(raw[pid]) for pid in remaining}
            for pid, amount in floors.items():
                units[pid] = amount
            left = remaining_demand - sum(floors.values())
            remainders = sorted(
                ((pid, raw[pid] - floors[pid]) for pid in remaining),
                key=lambda item: (-item[1], self.player_order.index(item[0])),
            )
            for pid, _ in remainders[:left]:
                units[pid] += 1
            break
        return units

    def _apply_financials(
        self,
        orders: list[Order],
        effects: dict[str, _TurnEffect],
        units: dict[str, int],
        event: str | None,
    ) -> None:
        total_units = max(1, sum(units.values()))
        price_war_active = any(order.action == "subsidized_dump" for order in orders)
        for order in orders:
            p = self.players[order.player_id]
            if p.exited:
                continue
            real_units = units.get(p.player_id, 0)
            price = self.config.price_postures[order.posture].price
            inventory_used = min(p.inventory, real_units)
            p.inventory -= inventory_used
            input_units = real_units - inventory_used
            input_cost = self.world.input_cost
            if "supply" not in p.hedges:
                input_cost += self.world.supply_pressure * self.config.supply_pressure_input_multiplier
            if event == "supply_crunch" and "supply" not in p.hedges:
                input_cost += self.config.supply_crunch_surcharge
            cogs = input_units * input_cost
            wage_cost = p.team * self.world.wage_level
            if event == "talent_strike" and "talent" not in p.hedges:
                wage_cost += p.team * self.config.talent_strike_wage_surcharge

            debt_service = math.ceil(p.clean_debt * self.config.clean_debt_service_rate)
            debt_service += math.ceil(p.toxic_debt * self.config.toxic_debt_service_rate)
            if event == "rate_shock" and "capital" not in p.hedges:
                debt_service += math.ceil((p.clean_debt + p.toxic_debt) * self.config.rate_shock_debt_service_rate)

            revenue = real_units * price
            margin_penalty = real_units * effects[p.player_id].margin_penalty_per_unit
            if price_war_active and order.action != "subsidized_dump" and order.posture not in {"dump", "discount"}:
                margin_penalty += real_units * self.config.price_war_rival_margin_penalty
            if self.world.supply_pressure >= 2.0 and p.inventory <= 0 and order.action not in {"hoard", "sell_inputs"}:
                margin_penalty += real_units * self.config.supply_pressure_competitor_penalty
            profit = revenue - cogs - wage_cost - debt_service - margin_penalty
            if p.post_offer_distraction_turns > 0:
                profit -= 1.0
            p.cash += profit

            if order.posture == "dump" and real_units > 0:
                self.world.public_trust -= 0.15
                if real_units >= total_units * 0.3:
                    self.world.regulatory_heat += 0.4
                    if order.action == "subsidized_dump":
                        p.influence = min(3, p.influence + 1)
                    if order.action != "subsidized_dump":
                        p.brand = max(0, p.brand - 1)
            if order.posture == "premium" and real_units > 0:
                if p.quality + p.brand + p.moat >= 5 and real_units >= max(2, p.capacity // 2):
                    p.brand = min(self.config.brand_cap, p.brand + 1)
                elif p.quality + p.brand + p.moat < 4:
                    p.brand = max(0, p.brand - 1)

            if profit < 0:
                p.stress += min(2.0, abs(profit) / 6.0)
                if p.toxic_debt:
                    p.stress += 0.4
            else:
                p.stress = max(0.0, p.stress - min(1.0, profit / 10.0))

            reported_units = real_units + effects[p.player_id].reported_bonus
            p.last_real_units = real_units
            p.last_reported_units = round(reported_units, 2)
            p.last_profit = round(profit, 2)
            p.total_real_units += real_units
            p.total_reported_units += reported_units
            p.units_history.append(real_units)
            p.reported_history.append(reported_units)
            p.profit_history.append(profit)
            if order.action == "subsidized_dump":
                own_share = real_units / total_units
                rival_units = max(0, total_units - real_units)
                disruption_gain = (
                    self.config.subsidized_dump_disruption_base
                    + own_share * self.config.subsidized_dump_disruption_market_share
                    + rival_units * self.config.subsidized_dump_disruption_rival_units
                )
                p.disruption_score += disruption_gain
                if p.disruption_score >= self.config.disruption_backlash_risk_threshold:
                    p.risk += 0.5
                    self.world.regulatory_heat += 0.5
                    self.world.public_trust -= 0.1

            if p.cash < 0:
                emergency = math.ceil(abs(p.cash) + self.config.emergency_financing_buffer)
                p.toxic_debt += emergency
                p.cash = self.config.emergency_financing_buffer
                p.risk += 0.5
                p.stress += 1.0
            if p.stress >= self.config.stress_default_threshold or (
                p.clean_debt + p.toxic_debt >= self.config.debt_default_threshold
            ):
                self._default_player(p)

        reported_total = sum(p.last_reported_units for p in self.players.values() if not p.exited)
        if self._previous_reported_total > 0:
            self._last_reported_growth = reported_total / self._previous_reported_total
        self._previous_reported_total = max(1.0, reported_total)

    def _default_player(self, p: PlayerState) -> None:
        p.default_count += 1
        self._defaults_this_turn += 1
        p.cash = 3.0
        p.clean_debt *= 0.55
        p.toxic_debt *= 0.65
        p.capacity = max(1, p.capacity - 2)
        p.brand = max(0, p.brand - 2)
        p.team = max(1, p.team - 1)
        p.risk = max(0.0, p.risk - 1.5)
        p.stress = 2.5
        self.world.public_trust = max(0.0, self.world.public_trust - 0.8)
        self.world.capital_heat = max(0.0, self.world.capital_heat - 1.0)

    def _update_world_pressure(self, orders: list[Order], event: str | None) -> None:
        actions = [order.action for order in orders]
        hires = actions.count("hire")
        expands = actions.count("expand") + actions.count("blitz_expand")
        hoards = actions.count("hoard")
        clean_actions = sum(actions.count(action) for action in ("product", "brand", "hire", "lobby"))
        dirty = sum(
            actions.count(action)
            for action in ("toxic_capital", "blitz_expand", "subsidized_dump", "fake_traction", "accelerated_moat", "hoard", "rollup_acquisition")
        )
        defaults = self._defaults_this_turn
        active = [p for p in self.players.values() if not p.exited]
        active_count = max(1, len(active))
        total_toxic = sum(p.toxic_debt for p in active)
        total_fake = sum(p.fake_exposure for p in active)

        self.world.input_cost += hoards * 0.18 + max(0, expands - 1) * 0.08 - 0.08
        self.world.wage_level += hires * 0.15 - 0.04
        self.world.capital_heat += actions.count("clean_capital") * 0.1 + actions.count("toxic_capital") * 0.25 - 0.18
        avg_risk = sum(p.risk for p in active) / active_count
        self.world.regulatory_heat += avg_risk * 0.05 + dirty * 0.08 - 0.08
        self.world.public_trust += 0.08 + clean_actions * 0.025 - dirty * 0.02 - self.world.scandal_pressure * 0.012 - defaults * 0.35
        self.world.market_sentiment += max(0.0, self._last_reported_growth - 1.0) * 0.28 - self.world.scandal_pressure * 0.055
        self.world.investor_appetite += max(0.0, self._last_reported_growth - 1.0) * 0.20 - self.world.rate_environment * 0.035 - defaults * 0.3
        toxic_backlash = total_toxic / (70.0 * active_count) + total_fake / (24.0 * active_count)
        self.world.scandal_pressure = max(0.0, self.world.scandal_pressure - 0.05 + avg_risk * 0.035 + toxic_backlash)
        self.world.rate_environment = max(0.0, self.world.rate_environment - 0.03 + self.world.capital_heat * 0.01)
        self.world.buyer_diligence += self.world.scandal_pressure * 0.038 + total_toxic / (140.0 * active_count) - self.world.investor_appetite * 0.012
        self.world.supply_pressure += hoards * 0.55 + max(0, expands - 1) * 0.12 - 0.16
        if self.world.phase_name == "bubble":
            self.world.market_sentiment += 0.20
            self.world.investor_appetite += 0.15
        elif self.world.phase_name in {"consolidation", "late_window", "final_exit"}:
            recovery = {"consolidation": 0.28, "late_window": 0.75, "final_exit": 1.05}[self.world.phase_name]
            self.world.scandal_pressure = max(0.0, self.world.scandal_pressure - recovery)
            self.world.buyer_diligence = max(0.0, self.world.buyer_diligence - recovery * 1.25)
            self.world.public_trust += recovery * 1.8

        if event == "demand_boom":
            self.world.demand_base += 1.0
        elif event == "demand_backlash":
            self.world.demand_base -= 1.2
        else:
            self.world.demand_base += (self.world.public_trust - 5.0) * 0.03

        self.world.input_cost = self._clamp(self.world.input_cost, 1.0, 6.0)
        self.world.wage_level = self._clamp(self.world.wage_level, 1.0, 5.0)
        self.world.capital_heat = self._clamp(self.world.capital_heat, 0.0, 10.0)
        self.world.regulatory_heat = self._clamp(self.world.regulatory_heat, 0.0, 10.0)
        self.world.public_trust = self._clamp(self.world.public_trust, 0.0, 10.0)
        self.world.market_sentiment = self._clamp(self.world.market_sentiment, 0.0, 10.0)
        self.world.investor_appetite = self._clamp(self.world.investor_appetite, 0.0, 10.0)
        self.world.scandal_pressure = self._clamp(self.world.scandal_pressure, 0.0, 10.0)
        self.world.rate_environment = self._clamp(self.world.rate_environment, 0.0, 10.0)
        self.world.buyer_diligence = self._clamp(self.world.buyer_diligence, 0.0, 10.0)
        self.world.supply_pressure = self._clamp(self.world.supply_pressure, 0.0, 10.0)
        floor = self.config.demand_per_player * max(1, len([p for p in self.players.values() if not p.exited])) * 0.55
        ceiling = self.config.demand_per_player * len(self.players) * 1.8
        self.world.demand_base = self._clamp(self.world.demand_base, floor, ceiling)

    def _update_exit_window(self, event: str | None) -> None:
        defaults = self._defaults_this_turn
        prior_score = self.world.exit_window_score
        prior_state = self.exit_window_state()
        delta = -0.20
        delta += {
            "seed": -0.05,
            "positioning": 0.12,
            "growth": 0.35,
            "bubble": 0.85,
            "scrutiny": -0.25,
            "consolidation": 0.55,
            "late_window": 1.25,
            "final_exit": 1.10,
        }.get(self.world.phase_name, 0.0)
        delta += (self.world.market_sentiment - 5.0) * 0.17
        delta += (self.world.investor_appetite - 5.0) * 0.15
        delta += (self.world.public_trust - 5.0) * 0.09
        if self.world.capital_heat > 4.0:
            delta += (self.world.capital_heat - 4.0) * 0.09
        delta -= self.world.scandal_pressure * 0.18
        delta -= max(0.0, self.world.rate_environment - 3.0) * 0.18
        delta -= max(0.0, self.world.buyer_diligence - 5.0) * 0.14
        if self._last_reported_growth > 1.04:
            delta += min(1.10, (self._last_reported_growth - 1.0) * 2.35)
        if event == "demand_boom":
            delta += 0.75
        elif event == "rate_shock":
            delta -= 0.8
        elif event == "regulatory_enforcement":
            delta -= 0.7
        elif event == "demand_backlash":
            delta -= 0.85
        delta -= defaults * 0.75
        if prior_score >= self.config.exit_frothy_min:
            delta -= 0.75 + self.world.scandal_pressure * 0.04
            self.world.buyer_diligence = min(10.0, self.world.buyer_diligence + 0.25)
        if (
            prior_state in {"open", "frothy"}
            and self.world.exit_window_open_turns >= 2
            and self.world.phase_name != "final_exit"
        ):
            delta -= self.config.mid_window_volatility_drag * (self.world.exit_window_open_turns - 1)
        if self.world.phase_name in {"late_window", "final_exit"} and prior_score < self.config.exit_open_min:
            delta += (self.config.exit_open_min - prior_score) * 0.22
        self.world.exit_window_trend = delta
        self.world.exit_window_score = self._clamp(self.world.exit_window_score + delta, 0.0, 10.0)
        if self.world.phase_name == "bubble":
            self.world.exit_window_score = max(self.world.exit_window_score, self.config.exit_open_min + 2.1)
        if self.world.phase_name == "scrutiny" and self.world.turn_in_quarter <= 4:
            self.world.exit_window_score = max(self.world.exit_window_score, self.config.exit_open_min + 1.8)
        if self.world.phase_name == "final_exit":
            self.world.exit_window_score = max(self.world.exit_window_score, self.config.exit_open_min + 0.1)
        self.world.market_maturity = self._market_maturity()
        self.world.effective_exit_window_score = self._effective_exit_window_score()
        state = self.exit_window_state()
        if state in {"open", "frothy"}:
            if self.world.exit_window_open_since_turn is None:
                self.world.exit_window_open_since_turn = self.world.turn
                self.world.exit_window_open_turns = 1
            else:
                self.world.exit_window_open_turns += 1
        else:
            self.world.exit_window_open_since_turn = None
            self.world.exit_window_open_turns = 0
        self.window_state_history.append((self.world.turn, state, round(self._effective_exit_window_score(), 2)))

    def _apply_quarterly_review(self) -> None:
        active = [p for p in self.players.values() if not p.exited]
        total_revenue = 0.0
        for p in active:
            if p.cash <= 6.0:
                p.stress += self.config.quarterly_review_stress_from_low_cash
            quarter_start = self.world.turn - self.config.quarter_length + 1
            worked_process = any(
                entry["player_id"] == p.player_id
                and entry["action"] in {"roadshow", "term_sheet"}
                and quarter_start <= int(entry["turn"]) <= self.world.turn
                for entry in self.action_log
            )
            if not worked_process:
                p.process_quality = max(0, p.process_quality - 1)
            if (
                p.last_brand_action_turn is None
                or self.world.turn - p.last_brand_action_turn >= self.config.quarterly_review_inactive_brand_turns
            ):
                p.brand = max(0, p.brand - self.config.quarterly_review_brand_decay)
            recent_units = p.units_history[-self.config.quarter_length :]
            avg_units = self._recent_average(recent_units, self.config.quarter_length)
            if avg_units < p.capacity * self.config.quarterly_review_idle_capacity_utilization_threshold:
                p.stress += self.config.quarterly_review_idle_capacity_stress
            if p.risk >= 5:
                self.world.buyer_diligence += self.config.quarterly_review_high_risk_diligence_gain
            if p.offers:
                self._best_offer_value(p.player_id)
            recent_profit = p.profit_history[-self.config.quarter_length :]
            total_revenue += sum(max(0.0, value) for value in recent_profit)

        reported_total = max(1.0, sum(p.last_reported_units for p in self.players.values()))
        leader = max(active, key=lambda p: p.last_reported_units, default=None)
        event_counts = Counter(self.world.event_history[-self.world.events_this_quarter :]) if self.world.events_this_quarter else Counter()
        self.world.quarter_history.append(
            {
                "quarter": self.world.quarter,
                "turn": self.world.turn,
                "total_revenue": round(total_revenue, 2),
                "average_input_cost": round(self.world.input_cost, 2),
                "capital_heat": round(self.world.capital_heat, 2),
                "regulatory_heat": round(self.world.regulatory_heat, 2),
                "public_trust": round(self.world.public_trust, 2),
                "event_counts_this_quarter": dict(event_counts),
                "leading_player_public_id": leader.player_id if leader else None,
                "top_market_share": round((leader.last_reported_units / reported_total), 2) if leader else 0.0,
            }
        )
        self.world.buyer_diligence = self._clamp(self.world.buyer_diligence, 0.0, 10.0)

    def _record_market_state(self, resolved_event: str | None) -> None:
        self.market_history.append(
            {
                "turn": self.world.turn,
                "quarter": self.world.quarter,
                "phase_name": self.world.phase_name,
                "exit_window_state": self.exit_window_state(),
                "exit_window_score": round(self.world.exit_window_score, 2),
                "effective_exit_window_score": round(self._effective_exit_window_score(), 2),
                "market_maturity": round(self._market_maturity(), 3),
                "market_sentiment": round(self.world.market_sentiment, 2),
                "investor_appetite": round(self.world.investor_appetite, 2),
                "public_trust": round(self.world.public_trust, 2),
                "scandal_pressure": round(self.world.scandal_pressure, 2),
                "rate_environment": round(self.world.rate_environment, 2),
                "buyer_diligence": round(self.world.buyer_diligence, 2),
                "supply_pressure": round(self.world.supply_pressure, 2),
                "resolved_event": resolved_event,
                "queued_event": self.world.queued_event,
            }
        )

    def _resolve_exit_actions(self, orders: list[Order]) -> None:
        for order in orders:
            p = self.players[order.player_id]
            if p.exited:
                continue
            state = self.exit_window_state()
            if order.action == "exit_prepare" and state in {"opening", "open", "frothy"}:
                p.prepared_exit = True
            elif order.action == "exit_now":
                legal, _reason = self._action_legality(p.player_id, "exit_now")
                if not legal:
                    continue
                self._create_exit_offer(p.player_id)
                if self._is_final_phase():
                    p.exited = True
                    p.final_exited = True
                    p.exit_turn = self.world.turn
                    p.exit_score = self._final_due_diligence_score(p.player_id)
                else:
                    p.exit_score = None
                    p.exit_turn = None

    def _queue_next_event(self) -> None:
        active = [p for p in self.players.values() if not p.exited]
        if not active:
            self.world.queued_event = None
            return
        n = len(active)
        total_debt = sum(p.clean_debt + p.toxic_debt for p in active)
        total_inventory = sum(p.inventory for p in active)
        total_team = sum(p.team for p in active)
        avg_risk = sum(p.risk for p in active) / n
        fake_pressure = sum(p.fake_exposure for p in active) / n
        pressures = {
            "rate_shock": self.world.capital_heat * 0.86 + self.world.rate_environment + total_debt / (14.0 * n),
            "regulatory_enforcement": self.world.regulatory_heat + self.world.scandal_pressure * 0.7 + avg_risk * 0.6,
            "supply_crunch": self.world.input_cost + self.world.supply_pressure + total_inventory / (7.0 * n),
            "talent_strike": self.world.wage_level + total_team / (3.0 * n),
            "demand_backlash": (10.0 - self.world.public_trust) * 0.55 + self.world.scandal_pressure * 0.8 + fake_pressure * 0.8,
            "demand_boom": (
                self.world.market_sentiment * 0.58
                + self.world.investor_appetite * 0.45
                + self.world.public_trust * 0.18
                + max(0.0, self._last_reported_growth - 1.0) * 0.55
                - self.world.scandal_pressure * 0.75
                - max(0.0, self.world.rate_environment - 3.0) * 0.35
            ),
        }
        if self.world.scandal_pressure >= 4.0:
            pressures["demand_boom"] -= (self.world.scandal_pressure - 4.0) * 1.2
        adjusted_pressures = dict(pressures)
        recent_events = self.world.event_history[-self.config.event_repeat_cooldown_turns :]
        for recent_event in recent_events:
            if recent_event in adjusted_pressures:
                adjusted_pressures[recent_event] -= self.config.event_repeat_pressure_penalty
        ranked = sorted(
            adjusted_pressures.items(),
            key=lambda item: (item[1] + self.rng.random() * 0.35, item[0]),
            reverse=True,
        )
        event, pressure = ranked[0]
        threshold = self.config.event_threshold
        if self.world.events_this_quarter >= self.config.quarter_event_budget:
            threshold += 4.0
        self.world.queued_event = event if pressure >= threshold else None

    def _clear_used_hedges(self, event: str | None) -> None:
        if not event:
            return
        category = EVENT_CATEGORIES[event]
        for p in self.players.values():
            p.hedges.discard(category)

    def _report(self, resolved_event: str | None) -> TurnReport:
        self._update_phase_fields()
        return TurnReport(
            turn=self.world.turn,
            resolved_event=resolved_event,
            queued_warning=self.world.queued_event,
            public=self.public_report(resolved_event),
            private={pid: self.private_report(pid) for pid in self.player_order},
        )

    def public_report(self, resolved_event: str | None = None) -> dict[str, Any]:
        reported_total = max(1.0, sum(p.last_reported_units for p in self.players.values()))
        return {
            "world": {
                **self.world.to_dict(),
                "exit_window_state": self.exit_window_state(),
                "raw_exit_window_score": round(self.world.exit_window_score, 2),
                "effective_exit_window_score": round(self._effective_exit_window_score(), 2),
                "market_maturity": round(self._market_maturity(), 3),
                "market_maturity_drag": round(self._market_maturity_drag(), 2),
                "exit_market_maturity_full_turn": self.config.exit_market_maturity_full_turn,
                "final_phase_start_turn": self.config.final_phase_start_turn,
                "offer_min_turn": self.config.offer_min_turn,
                "term_sheet_min_turn": self.config.term_sheet_min_turn,
                "resolved_event": resolved_event,
                "market_narrative": self._market_narrative(),
                "queued_event_category": EVENT_CATEGORIES.get(self.world.queued_event),
                "quarterly_review": self.world.quarter_history[-1] if self._quarter_end() and self.world.quarter_history else None,
            },
            "players": {
                pid: {
                    "capacity": p.capacity,
                    "quality": p.quality,
                    "brand": p.brand,
                    "team": p.team,
                    "moat": p.moat,
                    "influence": p.influence,
                    "debt_band": self._band(p.clean_debt + p.toxic_debt, (8, 20, 36), ("light", "moderate", "heavy", "distressed")),
                    "cash_band": self._band(p.cash, (0, 6, 14, 26), ("broke", "low", "ok", "strong", "flush")),
                    "stress_band": self._band(p.stress, (1, 3, 5), ("calm", "strained", "high", "critical")),
                    "risk_band": self._band(p.risk, (1.5, 3.5, 6.0), ("low", "medium", "high", "toxic")),
                    "operational_drift_band": self._band(
                        p.operational_drift,
                        (2, 5),
                        ("focused", "drifting", "stale"),
                    ),
                    "disruption_band": self._band(
                        p.disruption_score,
                        (0, 4, 10),
                        ("none", "annoying", "disruptive", "market_breaker"),
                    ),
                    "diligence_credit_band": self._band(
                        p.diligence_credit,
                        (0, 20),
                        ("none", "casework", "enforcer"),
                    ),
                    "inventory_band": self._band(p.inventory, (1, 4, 8), ("empty", "light", "stocked", "heavy")),
                    "last_reported_units": round(p.last_reported_units, 2),
                    "reported_growth_signal": self._growth_signal(p.reported_history),
                    "market_share_estimate": round(p.last_reported_units / reported_total, 2),
                    "reputation": self._band(p.brand + p.quality + p.moat - p.diligence_hits, (3, 6, 9), ("fragile", "credible", "strong", "commanding")),
                    "visible_scandals": p.diligence_hits,
                    "known_raises": self._band(p.clean_debt + p.toxic_debt, (0, 10, 25), ("none", "some", "large", "aggressive")),
                    "buyer_process_stage": p.buyer_process_stage,
                    "buyer_process_turns_remaining": p.buyer_process_turns_remaining,
                    "buyer_process_expires_turn": p.buyer_process_expires_turn,
                    "buyer_process": p.buyer_process_stage,
                    "buyer_process_expiring": p.buyer_process_stage == "closeable" and p.buyer_process_turns_remaining == 1,
                    "offer_locked": bool(p.offers),
                    "offer_count": len(p.offers),
                    "best_offer_band": self._offer_band(p.best_offer_score),
                    "offer_cooldown_turns": p.offer_cooldown_turns,
                    "final_exited": p.final_exited,
                    "exited": p.exited,
                    "exit_score": p.exit_score,
                    "prepared_exit": p.prepared_exit,
                }
                for pid, p in self.players.items()
            },
            "events": list(self.world.event_history),
            "warning": self.world.queued_event,
        }

    def private_report(self, player_id: str) -> dict[str, Any]:
        p = self._player(player_id)
        haircut, components = self._exit_haircut(player_id)
        state = self.exit_window_state()
        early_window_drag = self._market_maturity_drag()
        offers = []
        for offer in p.offers:
            offer.clawback = round(self._offer_clawback(player_id, offer), 2)
            offer.final_value = round(max(0.0, offer.locked_score - offer.clawback), 2)
            offers.append(
                {
                    "offer_id": offer.offer_id,
                    "turn": offer.turn,
                    "raw_score": offer.raw_score,
                    "locked_score": offer.locked_score,
                    "lock_ratio": offer.lock_ratio,
                    "window_state": offer.window_state,
                    "current_clawback": offer.clawback,
                    "final_value": offer.final_value,
                    "buyer_diligence_at_offer": offer.buyer_diligence_at_offer,
                    "risk_at_offer": offer.risk_at_offer,
                    "stress_at_offer": offer.stress_at_offer,
                    "clean_debt_at_offer": offer.clean_debt_at_offer,
                    "toxic_debt_at_offer": offer.toxic_debt_at_offer,
                    "default_count_at_offer": offer.default_count_at_offer,
                    "scandal_pressure_at_offer": offer.scandal_pressure_at_offer,
                    "fake_exposure_at_offer": offer.fake_exposure_at_offer,
                    "extra_clawback": round(offer.extra_clawback, 4),
                    "diligence_leak_hits": offer.diligence_leak_hits,
                    "static_dirty_clawback_last": offer.static_dirty_clawback_last,
                    "delta_clawback_last": offer.delta_clawback_last,
                    "protection_reduction_last": offer.protection_reduction_last,
                    "clawback_components": self._offer_clawback_components(player_id, offer),
                }
            )
        return {
            "player": p.to_dict(),
            "offers": offers,
            "best_offer_score": self._best_offer_value(player_id),
            "offer_preview": self._exit_offer_preview(player_id),
            "operational_drift": round(p.operational_drift, 4),
            "disruption_score": round(p.disruption_score, 4),
            "process_quality": p.process_quality,
            "diligence_credit": round(p.diligence_credit, 4),
            "exit_haircut": haircut,
            "exit_haircut_components": components,
            "operational_drift_drag": components.get("operational_drift_drag", 0.0),
            "disruption_bonus": components.get("disruption_bonus", 0.0),
            "process_quality_bonus": components.get("process_quality_bonus", 0.0),
            "moat_clawback_reduction": round(
                min(self.config.moat_clawback_reduction_cap, p.moat * self.config.moat_clawback_reduction_per_moat),
                4,
            ),
            "process_quality_static_clawback_reduction": round(
                min(
                    self.config.process_quality_static_clawback_reduction_cap,
                    p.process_quality * self.config.process_quality_static_clawback_reduction_per_point,
                ),
                4,
            ),
            "disruption_clawback_reduction": round(
                min(
                    self.config.disruption_clawback_reduction_cap,
                    p.disruption_score * self.config.disruption_clawback_reduction_per_point,
                ),
                4,
            ),
            "process_quality_decay_risk": "decays by 1 at quarter-end if no roadshow or term_sheet this quarter",
            "best_offer_clawback_components": (
                self._offer_clawback_components(player_id, max(p.offers, key=lambda offer: offer.final_value))
                if p.offers
                else {}
            ),
            "raw_exit_window_score": round(self.world.exit_window_score, 2),
            "effective_exit_window_score": round(self._effective_exit_window_score(), 2),
            "market_maturity": round(self._market_maturity(), 3),
            "market_maturity_drag": round(self._market_maturity_drag(), 2),
            "exit_market_maturity_full_turn": self.config.exit_market_maturity_full_turn,
            "early_exit_window_drag": round(early_window_drag, 2),
            "phase_name": self.world.phase_name,
            "quarter": self.world.quarter,
            "turn_in_quarter": self.world.turn_in_quarter,
            "buyer_process_stage": p.buyer_process_stage,
            "buyer_process_turns_remaining": p.buyer_process_turns_remaining,
            "buyer_process_expires_turn": p.buyer_process_expires_turn,
            "can_exit_now_full_process": self._buyer_process_can_close(p)
            and state in {"open", "frothy"}
            and self.world.turn >= self.config.exit_now_min_turn,
            "emergency_exit_available": self.config.allow_emergency_exit
            and state == "frothy"
            and self.world.turn >= self.config.emergency_exit_min_turn,
            "queued_event_category": EVENT_CATEGORIES.get(self.world.queued_event),
            "progression": {
                "product_progress": p.product_progress,
                "brand_progress": p.brand_progress,
                "team_progress": p.team_progress,
                "progress_required": {
                    "quality": self._progress_required(p.quality, "quality"),
                    "brand": self._progress_required(p.brand, "brand"),
                    "team": self._progress_required(p.team, "team"),
                },
            },
            "legal_actions": [option.to_dict() for option in self.legal_actions(player_id)],
            "all_actions": [option.to_dict() for option in self.action_options(player_id, include_unavailable=True)],
            "last_financials": {
                "real_units": p.last_real_units,
                "reported_units": p.last_reported_units,
                "profit": p.last_profit,
            },
            "rumors": {
                pid: {
                    "risk_band": self._band(other.risk, (1.5, 3.5, 6.0), ("low", "medium", "high", "toxic")),
                    "stress_band": self._band(other.stress, (1, 3, 5), ("calm", "strained", "high", "critical")),
                    "debt_band": self._band(other.clean_debt + other.toxic_debt, (8, 20, 36), ("light", "moderate", "heavy", "distressed")),
                    "reported_units": round(other.last_reported_units, 2),
                }
                for pid, other in self.players.items()
                if pid != player_id
            },
        }

    def _offer_band(self, score: float | None) -> str:
        if score is None or score <= 0:
            return "none"
        return self._band(score, (50, 100, 160), ("weak", "credible", "strong", "blockbuster"))

    def _market_narrative(self) -> str:
        if self.world.scandal_pressure >= 6:
            return "scandal cycle"
        if self.world.rate_environment >= 6:
            return "rate anxiety"
        if self.world.supply_pressure >= 5:
            return "supply squeeze"
        if self.world.market_sentiment >= 7 and self.world.investor_appetite >= 7:
            return "frothy buyers"
        if self.world.public_trust >= 7:
            return "quality bid"
        return "mixed market"

    @staticmethod
    def _growth_signal(values: Sequence[float | int]) -> str:
        if len(values) < 2:
            return "unproven"
        prior = max(1.0, float(values[-2]))
        growth = float(values[-1]) / prior
        if growth >= 1.5:
            return "explosive"
        if growth >= 1.15:
            return "growing"
        if growth <= 0.75:
            return "shrinking"
        return "flat"

    @staticmethod
    def _band(value: float, cuts: tuple[float, ...], labels: tuple[str, ...]) -> str:
        for cut, label in zip(cuts, labels):
            if value <= cut:
                return label
        return labels[-1]

    @staticmethod
    def _recent_average(values: Sequence[float | int], turns: int = 3) -> float:
        if not values:
            return 0.0
        recent = values[-turns:]
        return float(sum(recent) / len(recent))

    @staticmethod
    def _clamp(value: float, low: float, high: float) -> float:
        return min(high, max(low, value))
