"""Deterministic simultaneous-turn engine for The Exit Window."""

from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Any, Iterable, Sequence

from .config import GameConfig
from .models import (
    HEDGE_CATEGORIES,
    PRICE_POSTURES,
    ActionOption,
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
            exit_window_score=self.config.initial_exit_window_score,
        )
        self.action_log: list[dict[str, Any]] = []
        self.window_state_history: list[tuple[int, str, float]] = []
        self.last_resolved_event: str | None = None
        self._defaults_this_turn = 0
        self._previous_reported_total = self.world.demand_base
        self._last_reported_growth = 1.0

    def legal_actions(self, player_id: str) -> list[ActionOption]:
        p = self._player(player_id)
        if p.exited:
            return []

        options: list[ActionOption] = [
            ActionOption("stabilize"),
            ActionOption("clean_capital"),
            ActionOption("toxic_capital"),
        ]
        if p.cash >= self.config.expand_cost:
            options.append(ActionOption("expand"))
        if p.cash >= self.config.product_cost and p.quality < 6:
            options.append(ActionOption("product"))
        if p.cash >= self.config.brand_cost and p.brand < 7:
            options.append(ActionOption("brand"))
        if p.cash >= self.config.patent_cost:
            options.append(ActionOption("patent"))
        if p.cash >= self.config.hire_cost_per_wage * self.world.wage_level and p.team < 7:
            options.append(ActionOption("hire"))
        if p.cash >= self.config.hedge_cost:
            options.append(ActionOption("hedge", categories=HEDGE_CATEGORIES))
        if p.cash >= self.config.blitz_cost:
            options.append(ActionOption("blitz_expand"))
        if p.cash >= self.config.subsidized_dump_cost:
            options.append(ActionOption("subsidized_dump", postures=("dump", "discount")))
        if p.cash >= self.config.fake_traction_cost:
            options.append(ActionOption("fake_traction"))
        if p.cash >= self.config.accelerated_moat_cost:
            options.append(ActionOption("accelerated_moat"))
        if p.cash >= self.config.hoard_units * self.world.input_cost:
            options.append(ActionOption("hoard"))
        if p.inventory >= self.config.sell_inputs_units:
            options.append(ActionOption("sell_inputs"))
        if p.cash >= self.config.diligence_leak_cost:
            targets = tuple(pid for pid in self.player_order if pid != player_id and not self.players[pid].exited)
            if targets:
                options.append(ActionOption("diligence_leak", targets=targets))
        if p.cash >= self.config.lobby_cost:
            options.append(ActionOption("lobby"))

        state = self.exit_window_state()
        if state in {"opening", "open", "frothy"}:
            options.append(ActionOption("exit_prepare"))
        if p.prepared_exit and state != "closed":
            options.append(ActionOption("exit_now"))
        elif self.config.allow_emergency_exit and state in {"open", "frothy"}:
            options.append(ActionOption("exit_now", emergency=True))
        return options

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

        self.world.turn += 1
        self._defaults_this_turn = 0
        self._mature_delayed_effects()
        effects = {pid: _TurnEffect() for pid in self.player_order}
        self._apply_non_market_actions(full_orders, effects)
        resolved_event = self._resolve_queued_event()
        units = self._allocate_demand(full_orders, effects, resolved_event)
        self._apply_financials(full_orders, effects, units, resolved_event)
        self._update_world_pressure(full_orders, resolved_event)
        self._update_exit_window(resolved_event)
        self._resolve_exit_actions(full_orders)
        self._queue_next_event()
        self._clear_used_hedges(resolved_event)
        self.last_resolved_event = resolved_event
        return self._report(resolved_event)

    @property
    def all_exited(self) -> bool:
        return all(p.exited for p in self.players.values())

    def final_scores(self) -> dict[str, float]:
        return {
            pid: (p.exit_score if p.exit_score is not None else self.score_player(pid))
            for pid, p in self.players.items()
        }

    def score_player(self, player_id: str, emergency_exit: bool = False) -> float:
        p = self._player(player_id)
        recent_real = self._recent_average(p.units_history)
        recent_reported = self._recent_average(p.reported_history)
        report_discount = max(
            0.25,
            1.0
            - p.risk * self.config.fake_reported_discount_per_risk
            - p.diligence_hits * 0.16,
        )
        clean_survivor_bonus = 6.0 if p.default_count == 0 and p.risk <= 1.5 and p.stress <= 1.5 else 0.0
        enterprise = (
            10.0
            + p.cash
            + recent_real * 4.0
            + recent_reported * report_discount * 2.25
            + p.total_real_units * 0.18
            + p.capacity * 1.0
            + p.quality * 3.0
            + p.brand * 3.0
            + p.team * 1.5
            + p.moat * 4.0
            + p.influence
            + clean_survivor_bonus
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
        penalties = (
            p.clean_debt * 0.65
            + p.toxic_debt * 1.35
            + p.risk * 3.0
            + p.stress * 5.0
            + p.default_count * 18.0
            + p.diligence_hits * self.config.diligence_exit_penalty
        )
        score = enterprise - penalties
        if emergency_exit:
            score *= self.config.emergency_exit_penalty
        return round(score, 2)

    def exit_window_state(self) -> str:
        score = self.world.exit_window_score
        if score < self.config.exit_opening_min:
            return "closed"
        if score < self.config.exit_open_min:
            return "closing" if self.world.exit_window_trend < 0 else "opening"
        if score < self.config.exit_frothy_min:
            return "open"
        return "frothy"

    def _player(self, player_id: str) -> PlayerState:
        try:
            return self.players[player_id]
        except KeyError as exc:
            raise ValueError(f"unknown player_id: {player_id}") from exc

    def _mature_delayed_effects(self) -> None:
        for p in self.players.values():
            p.fake_exposure *= self.config.fake_traction_decay
            matured = 0
            next_pending: list[int] = []
            for turns in p.pending_moats:
                turns -= 1
                if turns <= 0:
                    matured += 1
                else:
                    next_pending.append(turns)
            if matured:
                p.moat += matured
            p.pending_moats = next_pending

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

            if order.action == "expand":
                p.cash -= self.config.expand_cost
                p.capacity += self.config.expand_capacity_gain
            elif order.action == "product":
                p.cash -= self.config.product_cost
                p.quality = min(6, p.quality + 1)
            elif order.action == "brand":
                p.cash -= self.config.brand_cost
                p.brand = min(7, p.brand + 1)
            elif order.action == "patent":
                p.cash -= self.config.patent_cost
                p.pending_moats.append(self.config.patent_delay)
            elif order.action == "hire":
                p.cash -= self.config.hire_cost_per_wage * self.world.wage_level
                p.team = min(7, p.team + 1)
            elif order.action == "stabilize":
                p.cash += self.config.stabilize_cash_gain
                p.stress = max(0.0, p.stress - self.config.stabilize_stress_reduction)
                p.risk = max(0.0, p.risk - self.config.stabilize_risk_reduction)
            elif order.action == "hedge":
                p.cash -= self.config.hedge_cost
                p.hedges.add(str(order.category))
            elif order.action == "clean_capital":
                p.cash += self.config.clean_cash
                p.clean_debt += self.config.clean_debt
                self.world.capital_heat += 1.0
            elif order.action == "toxic_capital":
                p.cash += self.config.toxic_cash
                p.toxic_debt += self.config.toxic_debt
                p.risk += self.config.toxic_risk
                p.stress += self.config.toxic_stress
                self.world.capital_heat += 2.0
            elif order.action == "blitz_expand":
                p.cash -= self.config.blitz_cost
                p.capacity += self.config.blitz_capacity_gain
                p.risk += self.config.blitz_risk
                p.stress += self.config.blitz_stress
                self.world.regulatory_heat += 1.0
                self.world.capital_heat += 0.5
            elif order.action == "subsidized_dump":
                p.cash -= self.config.subsidized_dump_cost
                p.risk += 0.7
                effects[p.player_id].appeal_bonus += self.config.subsidized_dump_appeal_bonus
                effects[p.player_id].margin_penalty_per_unit += self.config.subsidized_dump_margin_penalty
                self.world.public_trust -= 0.6
                self.world.regulatory_heat += 0.7
            elif order.action == "fake_traction":
                p.cash -= self.config.fake_traction_cost
                fake_units = self.config.fake_traction_units + p.brand + p.capacity * 0.25
                effects[p.player_id].reported_bonus += fake_units
                p.fake_exposure += 2.0
                p.risk += self.config.fake_traction_risk
                self.world.capital_heat += 0.5
                self.world.public_trust -= 0.2
            elif order.action == "accelerated_moat":
                p.cash -= self.config.accelerated_moat_cost
                p.pending_moats.append(self.config.accelerated_moat_delay)
                p.risk += self.config.accelerated_moat_risk
                self.world.regulatory_heat += 0.3
            elif order.action == "hoard":
                p.cash -= self.config.hoard_units * self.world.input_cost
                p.inventory += self.config.hoard_units
                p.risk += self.config.hoard_risk
                self.world.input_cost += self.config.hoard_supply_pressure
                self.world.regulatory_heat += 1.0
            elif order.action == "sell_inputs":
                sold = min(self.config.sell_inputs_units, p.inventory)
                p.inventory -= sold
                revenue = sold * self.world.input_cost * self.config.sell_inputs_markup
                p.cash += revenue
                effects[p.player_id].sold_inputs_revenue += revenue
                self.world.public_trust -= 0.2
                self.world.regulatory_heat += 0.4
            elif order.action == "diligence_leak":
                p.cash -= self.config.diligence_leak_cost
                p.risk += 0.2
                leaks.append((p.player_id, str(order.target_id)))
            elif order.action == "lobby":
                p.cash -= self.config.lobby_cost
                p.influence = min(7, p.influence + 1)
                p.hedges.add("regulation")
                self.world.regulatory_heat = max(0.0, self.world.regulatory_heat - self.config.lobby_regulatory_reduction)
            elif order.action in {"exit_prepare", "exit_now"}:
                pass
        for attacker_id, target_id in leaks:
            self._resolve_diligence_leak(attacker_id, target_id)

    def _resolve_diligence_leak(self, attacker_id: str, target_id: str) -> None:
        attacker = self.players[attacker_id]
        target = self.players[target_id]
        dirt = (
            target.risk
            + target.stress * 0.75
            + target.toxic_debt / 8.0
            + target.fake_exposure * 1.5
            + target.diligence_hits * 2.0
        )
        if dirt >= self.config.diligence_leak_threshold:
            target.brand = max(0, target.brand - self.config.diligence_leak_brand_penalty)
            target.risk += self.config.diligence_leak_risk_penalty
            target.diligence_hits += 1
            attacker.influence = min(7, attacker.influence + 1)
            self.world.regulatory_heat += 0.8
        else:
            attacker.brand = max(0, attacker.brand - 1)
            attacker.risk += 1.0
            attacker.stress += 0.5
            self.world.public_trust -= 0.3
            self.world.regulatory_heat += 0.4

    def _resolve_queued_event(self) -> str | None:
        event = self.world.queued_event
        self.world.queued_event = None
        if not event:
            return None
        self.world.event_history.append(event)
        if event == "rate_shock":
            self.world.capital_heat = max(0.0, self.world.capital_heat - 2.0)
        elif event == "regulatory_enforcement":
            self.world.regulatory_heat = max(0.0, self.world.regulatory_heat - 3.0)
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
        elif event == "talent_strike":
            self.world.wage_level += 1.0
        elif event == "demand_backlash":
            self.world.public_trust = max(0.0, self.world.public_trust - 1.2)
            for p in self.players.values():
                if p.fake_exposure >= 1.0 and "demand" not in p.hedges:
                    p.brand = max(0, p.brand - 1)
        elif event == "demand_boom":
            self.world.public_trust = min(10.0, self.world.public_trust + 0.4)
            self.world.capital_heat += 0.4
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
            posture = self.config.price_postures[order.posture]
            stat_support = 1.0 + p.quality * 0.12 + p.brand * 0.10 + p.moat * 0.18 + p.team * 0.04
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
            profit = revenue - cogs - wage_cost - debt_service - margin_penalty
            p.cash += profit

            if order.posture == "dump" and real_units > 0:
                self.world.public_trust -= 0.15
                if real_units >= total_units * 0.3:
                    self.world.regulatory_heat += 0.4
                    p.brand = max(0, p.brand - 1)
            if order.posture == "premium" and real_units > 0:
                if p.quality + p.brand + p.moat >= 5 and real_units >= max(2, p.capacity // 2):
                    p.brand = min(7, p.brand + 1)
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
        dirty = sum(
            actions.count(action)
            for action in ("toxic_capital", "blitz_expand", "subsidized_dump", "fake_traction", "accelerated_moat", "hoard")
        )
        defaults = self._defaults_this_turn

        self.world.input_cost += hoards * 0.18 + max(0, expands - 1) * 0.08 - 0.08
        self.world.wage_level += hires * 0.15 - 0.04
        self.world.capital_heat += actions.count("clean_capital") * 0.1 + actions.count("toxic_capital") * 0.25 - 0.18
        avg_risk = sum(p.risk for p in self.players.values() if not p.exited) / max(1, len(self.players))
        self.world.regulatory_heat += avg_risk * 0.05 + dirty * 0.08 - 0.08
        self.world.public_trust += 0.04 - dirty * 0.03 - defaults * 0.4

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
        floor = self.config.demand_per_player * max(1, len([p for p in self.players.values() if not p.exited])) * 0.55
        ceiling = self.config.demand_per_player * len(self.players) * 1.8
        self.world.demand_base = self._clamp(self.world.demand_base, floor, ceiling)

    def _update_exit_window(self, event: str | None) -> None:
        defaults = self._defaults_this_turn
        delta = -0.12
        if self.world.capital_heat > 4.0:
            delta += (self.world.capital_heat - 4.0) * 0.22
        if self.world.public_trust >= 5.0:
            delta += (self.world.public_trust - 5.0) * 0.13
        else:
            delta -= (5.0 - self.world.public_trust) * 0.14
        if self._last_reported_growth > 1.04:
            delta += min(1.25, (self._last_reported_growth - 1.0) * 2.8)
        if event == "demand_boom":
            delta += 1.1
        elif event == "rate_shock":
            delta -= 0.8
        elif event == "regulatory_enforcement":
            delta -= 0.55
        elif event == "demand_backlash":
            delta -= 0.75
        delta -= defaults * 0.75
        self.world.exit_window_trend = delta
        self.world.exit_window_score = self._clamp(self.world.exit_window_score + delta, 0.0, 10.0)
        self.window_state_history.append((self.world.turn, self.exit_window_state(), round(self.world.exit_window_score, 2)))

    def _resolve_exit_actions(self, orders: list[Order]) -> None:
        state = self.exit_window_state()
        for order in orders:
            p = self.players[order.player_id]
            if p.exited:
                continue
            if order.action == "exit_prepare" and state in {"opening", "open", "frothy"}:
                p.prepared_exit = True
            elif order.action == "exit_now":
                emergency = not p.prepared_exit
                if (p.prepared_exit and state != "closed") or (
                    emergency and self.config.allow_emergency_exit and state in {"open", "frothy"}
                ):
                    p.exit_score = self.score_player(p.player_id, emergency_exit=emergency)
                    p.exit_turn = self.world.turn
                    p.exited = True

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
            "rate_shock": self.world.capital_heat + total_debt / (12.0 * n),
            "regulatory_enforcement": self.world.regulatory_heat + avg_risk * 0.6,
            "supply_crunch": self.world.input_cost + total_inventory / (5.0 * n),
            "talent_strike": self.world.wage_level + total_team / (3.0 * n),
            "demand_backlash": (10.0 - self.world.public_trust) + fake_pressure,
            "demand_boom": self.world.public_trust + self.world.capital_heat * 0.35 + max(0.0, self._last_reported_growth - 1.0),
        }
        if self.world.event_history:
            pressures[self.world.event_history[-1]] -= 1.2
        ranked = sorted(
            pressures.items(),
            key=lambda item: (item[1] + self.rng.random() * 0.35, item[0]),
            reverse=True,
        )
        event, pressure = ranked[0]
        self.world.queued_event = event if pressure >= self.config.event_threshold else None

    def _clear_used_hedges(self, event: str | None) -> None:
        if not event:
            return
        category = EVENT_CATEGORIES[event]
        for p in self.players.values():
            p.hedges.discard(category)

    def _report(self, resolved_event: str | None) -> TurnReport:
        return TurnReport(
            turn=self.world.turn,
            resolved_event=resolved_event,
            queued_warning=self.world.queued_event,
            public=self.public_report(resolved_event),
            private={pid: self.private_report(pid) for pid in self.player_order},
        )

    def public_report(self, resolved_event: str | None = None) -> dict[str, Any]:
        return {
            "world": {
                **self.world.to_dict(),
                "exit_window_state": self.exit_window_state(),
                "resolved_event": resolved_event,
            },
            "players": {
                pid: {
                    "capacity": p.capacity,
                    "quality": p.quality,
                    "brand": p.brand,
                    "team": p.team,
                    "moat": p.moat,
                    "influence": p.influence,
                    "clean_debt": round(p.clean_debt, 2),
                    "toxic_debt": round(p.toxic_debt, 2),
                    "cash_band": self._band(p.cash, (0, 6, 14, 26), ("broke", "low", "ok", "strong", "flush")),
                    "stress_band": self._band(p.stress, (1, 3, 5), ("calm", "strained", "high", "critical")),
                    "risk_band": self._band(p.risk, (1.5, 3.5, 6.0), ("low", "medium", "high", "toxic")),
                    "inventory_band": self._band(p.inventory, (1, 4, 8), ("empty", "light", "stocked", "heavy")),
                    "last_reported_units": round(p.last_reported_units, 2),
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
        return {
            "player": p.to_dict(),
            "legal_actions": [option.to_dict() for option in self.legal_actions(player_id)],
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
