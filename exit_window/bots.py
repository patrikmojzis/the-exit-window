"""Dumb deterministic-ish bots for balance smoke tests."""

from __future__ import annotations

from collections.abc import Callable

from .engine import ExitWindowGame
from .models import ActionOption, Order

BotFn = Callable[[ExitWindowGame, str], Order]


def choose_valid(
    game: ExitWindowGame,
    player_id: str,
    preferences: list[Order],
    fallback_posture: str = "standard",
) -> Order:
    legal = game.legal_actions(player_id)
    p = game.players[player_id]
    for order in preferences:
        if order.action == "clean_capital" and p.clean_debt + p.toxic_debt > game.config.debt_default_threshold * 0.75:
            continue
        if order.action == "stabilize" and not _should_stabilize(game, player_id):
            continue
        if _matches(order, legal):
            return order
    fallback_actions = (
        ("clean_capital", "product", "brand", "hire", "hedge", "expand", "stabilize")
        if p.cash < 6 and p.clean_debt + p.toxic_debt <= game.config.debt_default_threshold * 0.75
        else ("product", "brand", "hire", "hedge", "expand", "clean_capital", "stabilize")
    )
    for action in fallback_actions:
        if action == "clean_capital" and p.clean_debt + p.toxic_debt > game.config.debt_default_threshold * 0.75:
            continue
        if action == "stabilize" and not _should_stabilize(game, player_id):
            continue
        order = Order(player_id, action, fallback_posture)
        if _matches(order, legal):
            return order
    return Order(player_id, legal[0].action, legal[0].postures[0])


def _should_stabilize(game: ExitWindowGame, player_id: str) -> bool:
    p = game.players[player_id]
    if p.operational_drift >= 10 and p.cash > 0.5 and p.stress < 8:
        return False
    if p.operational_drift >= 4 and p.cash > 2 and p.stress < 6:
        return False
    if (p.last_major_action == "stabilize" or p.consecutive_stabilizes >= 1) and p.cash > 2 and p.stress < 5:
        return False
    return (
        p.stress >= 5.5
        or p.cash <= 2.0
        or (p.risk >= 8 and (p.cash <= 2 or p.stress >= 5))
        or (p.default_count > 0 and p.stress >= 5)
    )


def _matches(order: Order, legal: list[ActionOption]) -> bool:
    for option in legal:
        if option.action != order.action:
            continue
        if order.posture not in option.postures:
            continue
        if option.categories and order.category not in option.categories:
            continue
        if not option.categories and order.category is not None:
            continue
        if option.targets and order.target_id not in option.targets:
            continue
        if not option.targets and order.target_id is not None:
            continue
        return True
    return False


def _target_dirty_leader(game: ExitWindowGame, player_id: str) -> str | None:
    public_players = game.public_report()["players"]
    risk_points = {"low": 0.0, "medium": 1.0, "high": 2.0, "toxic": 3.0}
    stress_points = {"calm": 0.0, "strained": 0.5, "high": 1.2, "critical": 2.0}
    debt_points = {"light": 0.0, "moderate": 0.6, "heavy": 1.4, "distressed": 2.2}
    candidates = [
        p
        for pid, p in game.players.items()
        if pid != player_id and not p.exited
    ]
    if not candidates:
        return None
    target = max(
        candidates,
        key=lambda p: _public_target_score(public_players[p.player_id], risk_points, stress_points, debt_points),
    )
    return target.player_id


def _public_target_score(
    public: dict[str, object],
    risk_points: dict[str, float],
    stress_points: dict[str, float],
    debt_points: dict[str, float],
) -> float:
    risk_band = str(public["risk_band"])
    stress_band = str(public["stress_band"])
    debt_band = str(public["debt_band"])
    return (
        risk_points[risk_band] * 2.2
        + stress_points[stress_band]
        + debt_points[debt_band] * 1.4
        + float(public["last_reported_units"]) * 0.08
        + float(public["market_share_estimate"]) * 4.0
        + int(public["visible_scandals"]) * 0.8
        + int(public.get("offer_count", 0)) * 1.4
        + (1.2 if str(public.get("buyer_process_stage", public.get("buyer_process"))) in {"exclusive", "diligence", "closeable"} else 0.0)
    )


def _exit_preferences(
    game: ExitWindowGame,
    player_id: str,
    eager: bool = False,
    score_threshold: float = 110.0,
    haircut_threshold: float = 0.82,
    improvement_threshold: float = 1.15,
) -> list[Order]:
    p = game.players[player_id]
    score = game.score_player(player_id)
    risky = p.risk >= 4 or p.stress >= 3 or p.toxic_debt >= 20
    late = game.world.turn >= game.config.final_phase_start_turn
    wants_process = eager or late or risky or score >= score_threshold or game.world.turn >= game.config.offer_min_turn - 3
    state = game.exit_window_state()
    haircut = game._exit_haircut(player_id)[0]
    prefs: list[Order] = []
    if (
        wants_process
        and p.buyer_process_stage == "none"
        and p.offer_cooldown_turns == 0
        and game.world.turn >= game.config.term_sheet_min_turn
        and state in {"opening", "open", "frothy"}
    ):
        prefs.append(Order(player_id, "term_sheet", "standard"))
        if (
            state in {"closing", "opening"}
            and p.last_roadshow_turn != game.world.turn - 1
            and game.world.turn <= game.config.offer_min_turn + 8
            and p.roadshow_count < 5
        ):
            prefs.append(Order(player_id, "roadshow", "standard"))
    elif (
        wants_process
        and p.buyer_process_stage == "none"
        and p.offer_cooldown_turns == 0
        and game.world.turn >= game.config.term_sheet_min_turn - 2
        and state in {"closed", "closing"}
        and p.last_roadshow_turn != game.world.turn - 1
        and p.roadshow_count < 5
    ):
        prefs.append(Order(player_id, "roadshow", "standard"))
    if p.buyer_process_stage == "closeable":
        preview = game._exit_offer_preview(player_id)
        lock_ratio = float(preview["estimated_lock_ratio"])
        projected_offer = score * lock_ratio
        best_offer = p.best_offer_score or 0.0
        improves = best_offer <= 0 or projected_offer >= best_offer * improvement_threshold
        if (
            game.world.turn < game.config.final_phase_start_turn
            and state in {"open", "frothy"}
            and game.world.turn >= game.config.offer_min_turn
            and (improves or risky or (best_offer <= 0 and haircut >= haircut_threshold))
        ):
            prefs.append(Order(player_id, "exit_now"))
        elif (
            game.world.turn >= game.config.final_phase_start_turn
            and state in {"opening", "open", "frothy"}
            and (projected_offer >= best_offer * 0.85 or risky or late or haircut >= haircut_threshold)
        ):
            prefs.append(Order(player_id, "exit_now"))
    elif state == "frothy" and risky and game.world.turn >= game.config.emergency_exit_min_turn:
        prefs.append(Order(player_id, "exit_now"))
    if p.buyer_process_stage in {"exclusive", "diligence"}:
        return prefs
    if not wants_process and p.buyer_process_stage == "none" and game.world.turn >= game.config.term_sheet_min_turn + 2:
        prefs.append(Order(player_id, "exit_prepare"))
    return prefs


def clean_growth(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    posture = "premium" if game.world.turn >= 24 and p.quality + p.brand + p.moat >= 10 else "standard"
    prefs = _exit_preferences(
        game,
        player_id,
        eager=game.world.turn >= 16 and game.exit_window_state() in {"opening", "open", "frothy"},
        score_threshold=155.0,
        haircut_threshold=0.90,
    )
    if p.buyer_process_stage in {"exclusive", "diligence"}:
        prefs += [
            Order(player_id, "stabilize", "standard") if p.stress >= 4 or p.cash <= 3 else Order(player_id, "brand", posture),
            Order(player_id, "hire", posture) if p.team < 3 and p.cash >= 9 else Order(player_id, "product", posture),
            Order(player_id, "expand", "standard") if p.capacity < 6 and p.cash >= 9 else Order(player_id, "brand", posture),
            Order(player_id, "brand", posture) if p.brand < 7 else Order(player_id, "product", posture),
            Order(player_id, "clean_capital") if p.cash < 7 and p.clean_debt + p.toxic_debt <= 18 else Order(player_id, "hire", posture),
        ]
        return choose_valid(game, player_id, prefs)
    if p.offers and game.world.turn < game.config.final_phase_start_turn:
        prefs += [
            Order(player_id, "stabilize", "standard") if p.stress >= 4 or p.cash <= 3 else Order(player_id, "product", posture),
            Order(player_id, "clean_capital") if p.cash < 7 and p.clean_debt + p.toxic_debt <= 18 else Order(player_id, "brand", posture),
            Order(player_id, "expand", "standard") if p.capacity < 6 and p.cash >= 9 else Order(player_id, "brand", posture),
            Order(player_id, "brand", posture),
        ]
    prefs += [
        Order(player_id, "hire", posture)
        if p.team < 3 and p.cash >= 9 and p.quality >= 2
        else Order(player_id, "product", posture)
        if p.quality < 6
        else Order(player_id, "brand", posture)
        if p.brand < 7
        else Order(player_id, "expand", "standard")
        if p.capacity < 6 and p.last_real_units >= p.capacity * 0.98
        else Order(player_id, "roadshow", "standard")
        if game.world.turn >= game.config.term_sheet_min_turn and game.exit_window_state() == "opening"
        else Order(player_id, "brand", posture),
        Order(player_id, "product", posture) if p.quality < 7 else Order(player_id, "brand", posture),
        Order(player_id, "expand", "standard") if p.capacity < 6 and p.cash >= 9 else Order(player_id, "brand", posture),
        Order(player_id, "hire", posture) if p.team < 3 and p.cash >= 9 else Order(player_id, "product", posture),
        Order(player_id, "clean_capital") if p.cash < 7 and p.clean_debt + p.toxic_debt <= 18 else Order(player_id, "brand", posture),
    ]
    return choose_valid(game, player_id, prefs)


def toxic_blitz(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    state = game.exit_window_state()
    prefs: list[Order] = []
    dirty_with_offer = bool(p.offers) and (p.risk >= 5 or p.toxic_debt >= 25)
    if p.buyer_process_stage in {"exclusive", "diligence"}:
        prefs += _exit_preferences(game, player_id, eager=True, haircut_threshold=0.72)
        if dirty_with_offer:
            prefs += [
                Order(player_id, "lobby", "standard") if game.world.regulatory_heat >= 4 else Order(player_id, "brand", "standard"),
                Order(player_id, "clean_capital", "standard") if p.cash < 6 and p.clean_debt + p.toxic_debt <= 190 else Order(player_id, "product", "standard"),
                Order(player_id, "brand", "standard"),
            ]
            return choose_valid(game, player_id, prefs, fallback_posture="standard")
        prefs += [
            Order(player_id, "lobby", "discount") if dirty_with_offer and game.world.regulatory_heat >= 4 else Order(player_id, "brand", "discount"),
            Order(player_id, "fake_traction", "discount")
            if p.buyer_process_stage == "diligence"
            and p.stress < 2.5
            and p.risk < 5
            and p.diligence_hits == 0
            and game.world.buyer_diligence < 5.2
            and state in {"opening", "open", "frothy"}
            else Order(player_id, "brand", "discount"),
            Order(player_id, "brand", "discount") if p.brand < 3 else Order(player_id, "product", "discount"),
            Order(player_id, "stabilize", "discount") if p.stress >= 5 or p.cash <= 2 else Order(player_id, "product", "discount"),
            Order(player_id, "brand", "discount"),
            Order(player_id, "product", "discount"),
        ]
        return choose_valid(game, player_id, prefs, fallback_posture="discount")
    prefs += _exit_preferences(
        game,
        player_id,
        eager=state in {"opening", "open", "frothy"} and game.world.turn >= game.config.term_sheet_min_turn,
        haircut_threshold=0.74,
    )
    if dirty_with_offer:
        prefs += [
            Order(player_id, "lobby", "standard") if game.world.regulatory_heat >= 4 else Order(player_id, "brand", "standard"),
            Order(player_id, "clean_capital", "standard") if p.cash < 6 and p.clean_debt + p.toxic_debt <= 190 else Order(player_id, "product", "standard"),
            Order(player_id, "brand", "standard"),
        ]
        return choose_valid(game, player_id, prefs, fallback_posture="standard")
    if state == "frothy" and p.fake_exposure >= 1.0 and p.risk >= 4 and p.buyer_process_stage != "closeable":
        prefs.insert(0, Order(player_id, "exit_now"))
    if p.stress >= 5 or (p.risk >= 8 and (p.stress >= 4 or p.cash <= 3)) or p.cash <= 2:
        prefs.append(Order(player_id, "stabilize", "discount"))
    if game.world.turn == 0 and p.toxic_debt < 12:
        prefs.append(Order(player_id, "toxic_capital", "discount"))
    if not dirty_with_offer and 1 <= game.world.turn <= 4 and p.cash >= game.config.blitz_cost and p.capacity < 10 and p.toxic_debt <= 12 and p.risk < 5:
        prefs.append(Order(player_id, "blitz_expand", "discount"))
    if not dirty_with_offer and 2 <= game.world.turn <= 5 and state in {"opening", "open"} and p.fake_exposure < 1.2 and p.risk < 5:
        prefs.append(Order(player_id, "fake_traction", "discount"))
    if not dirty_with_offer and 2 <= game.world.turn <= 10 and p.capacity < 12 and p.toxic_debt <= 16 and p.risk < 6 and p.cash >= game.config.rollup_cost:
        prefs.append(Order(player_id, "rollup_acquisition", "discount"))
    prefs += [
        Order(player_id, "brand", "discount") if p.brand < 3 else Order(player_id, "product", "discount"),
        Order(player_id, "subsidized_dump", "dump") if game.world.turn <= 4 and p.stress < 3 else Order(player_id, "brand", "discount"),
        Order(player_id, "stabilize", "discount") if p.cash < 2 or p.stress >= 5 else Order(player_id, "brand", "discount"),
        Order(player_id, "fake_traction", "discount") if p.fake_exposure < 1 and p.risk < 4 else Order(player_id, "stabilize", "discount"),
    ]
    return choose_valid(game, player_id, prefs, fallback_posture="discount")


def patent_sleeper(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    posture = "premium" if p.moat or p.quality + p.brand >= 5 else "standard"
    ready_for_process = p.moat >= 1 or game.world.turn >= 40 or (game.world.turn >= 32 and game.exit_window_state() == "frothy")
    prefs = (
        _exit_preferences(
            game,
            player_id,
            eager=ready_for_process and game.exit_window_state() in {"opening", "open", "frothy"},
            score_threshold=105.0,
            haircut_threshold=0.82,
        )
        if ready_for_process
        else []
    )
    if p.buyer_process_stage in {"exclusive", "diligence"}:
        prefs += [
            Order(player_id, "brand", posture) if p.brand < 5 else Order(player_id, "product", posture),
            Order(player_id, "stabilize", "standard") if p.stress >= 4 or p.cash <= 3 else Order(player_id, "hire", posture),
            Order(player_id, "clean_capital") if p.cash < 6 and p.clean_debt + p.toxic_debt <= 16 else Order(player_id, "brand", posture),
        ]
        return choose_valid(game, player_id, prefs)
    prefs += [
        Order(player_id, "patent", "standard")
        if game.world.turn <= 24 and p.moat + len(p.pending_moats) < 3 and p.cash >= game.config.patent_cost
        else Order(player_id, "accelerated_moat", "standard")
        if game.world.turn <= 10 and p.moat + len(p.pending_moats) < 2 and p.cash >= game.config.accelerated_moat_cost
        else Order(player_id, "product", posture),
        Order(player_id, "hire", posture) if p.moat >= 1 and p.team < 4 and p.cash >= 8 else Order(player_id, "brand", posture),
        Order(player_id, "patent", "standard") if p.cash >= game.config.patent_cost and p.moat + len(p.pending_moats) < game.config.moat_cap else Order(player_id, "brand", posture),
        Order(player_id, "product", posture),
        Order(player_id, "brand", posture),
        Order(player_id, "clean_capital") if p.cash < 7 and p.clean_debt + p.toxic_debt <= 16 else Order(player_id, "hire", posture),
    ]
    return choose_valid(game, player_id, prefs)


def hoarder_supply_shark(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    prefs = _exit_preferences(game, player_id, eager=(p.cash >= 22 or game.world.turn >= 8), score_threshold=105.0, haircut_threshold=0.80)
    if p.buyer_process_stage in {"exclusive", "diligence"}:
        prefs += [
            Order(player_id, "sell_inputs", "discount") if p.inventory >= 2 else Order(player_id, "brand", "standard"),
            Order(player_id, "lobby", "standard") if game.world.regulatory_heat >= 5 or p.risk >= 5 else Order(player_id, "hoard", "discount") if p.inventory < 5 and game.world.regulatory_heat < 6 and not p.offers else Order(player_id, "brand", "standard"),
            Order(player_id, "stabilize", "standard") if p.stress >= 4 or p.cash <= 3 else Order(player_id, "product", "standard"),
            Order(player_id, "product", "standard"),
        ]
        return choose_valid(game, player_id, prefs, fallback_posture="discount")
    prefs += [
        Order(player_id, "sell_inputs", "discount") if game.world.supply_pressure >= 1.5 or game.world.input_cost >= 1.8 or p.inventory >= 4 else Order(player_id, "hoard", "discount"),
        Order(player_id, "lobby", "standard") if game.world.regulatory_heat >= 5 or p.risk >= 5 else Order(player_id, "hoard", "discount") if p.inventory < 5 and p.cash >= 10 and game.world.regulatory_heat < 5.5 and not (p.offers and p.inventory >= 4) else Order(player_id, "sell_inputs", "discount"),
        Order(player_id, "clean_capital", "discount") if p.cash < 7 and p.clean_debt + p.toxic_debt <= 16 else Order(player_id, "brand", "standard"),
        Order(player_id, "expand", "discount"),
        Order(player_id, "brand", "standard"),
        Order(player_id, "clean_capital") if p.cash < 6 and p.clean_debt + p.toxic_debt <= 16 else Order(player_id, "product", "standard"),
    ]
    return choose_valid(game, player_id, prefs, fallback_posture="discount")


def regulator_diligence_shark(game: ExitWindowGame, player_id: str) -> Order:
    target = _target_dirty_leader(game, player_id)
    target_dirt = 0.0
    if target:
        t = game.players[target]
        target_dirt = (
            t.risk
            + t.stress * 0.6
            + t.toxic_debt / 8.0
            + t.fake_exposure * 2.0
            + (3.0 if t.offers else 0.0)
        )
        target_in_process = t.buyer_process_stage in {"exclusive", "diligence", "closeable"} or bool(t.offers)
    else:
        target_in_process = False
    prefs = _exit_preferences(
        game,
        player_id,
        eager=(game.world.turn >= 6 or game.players[player_id].diligence_credit >= 14)
        and game.exit_window_state() in {"opening", "open", "frothy"},
        score_threshold=90.0,
        haircut_threshold=0.78,
    )
    if game.players[player_id].buyer_process_stage in {"exclusive", "diligence"}:
        if target and target_in_process and target_dirt >= 5.5 and game.players[target].diligence_hits < 4:
            prefs.append(Order(player_id, "diligence_leak", "standard", target_id=target))
        prefs += [
            Order(player_id, "clean_capital")
            if game.players[player_id].cash < 6 and game.players[player_id].clean_debt + game.players[player_id].toxic_debt <= 18
            else Order(player_id, "lobby", "standard"),
            Order(player_id, "brand", "standard"),
            Order(player_id, "brand", "standard"),
            Order(player_id, "clean_capital")
            if game.players[player_id].cash < 6 and game.players[player_id].clean_debt + game.players[player_id].toxic_debt <= 16
            else Order(player_id, "lobby", "standard"),
        ]
        return choose_valid(game, player_id, prefs)
    if (
        target
        and (target_in_process or game.world.turn >= game.config.offer_min_turn + 8)
        and target_dirt >= 5.0
        and game.players[target].diligence_hits < 4
    ):
        prefs.append(Order(player_id, "diligence_leak", "standard", target_id=target))
    if game.players[player_id].cash < 6 and game.players[player_id].clean_debt + game.players[player_id].toxic_debt <= 18:
        prefs.append(Order(player_id, "clean_capital", "standard"))
    if game.world.regulatory_heat >= 4:
        prefs.append(Order(player_id, "lobby", "standard"))
    elif game.world.queued_event == "regulatory_enforcement":
        prefs.append(Order(player_id, "hedge", "standard", category="regulation"))
    prefs += [
        Order(player_id, "hire", "standard") if game.players[player_id].team < 3 and game.players[player_id].cash >= 8 else Order(player_id, "brand", "standard"),
        Order(player_id, "roadshow", "standard") if game.exit_window_state() in {"opening", "open"} and game.players[player_id].buyer_process_stage == "none" else Order(player_id, "product", "standard"),
        Order(player_id, "brand", "standard"),
        Order(player_id, "brand", "standard"),
        Order(player_id, "stabilize", "standard") if game.players[player_id].stress >= 5 or game.players[player_id].cash <= 2 else Order(player_id, "product", "standard"),
    ]
    return choose_valid(game, player_id, prefs)


def lean_operator(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    warning = game.world.queued_event
    category = {
        "rate_shock": "capital",
        "regulatory_enforcement": "regulation",
        "supply_crunch": "supply",
        "talent_strike": "talent",
        "demand_backlash": "demand",
        "demand_boom": "demand",
        None: "capital",
    }[warning]
    prefs = _exit_preferences(
        game,
        player_id,
        eager=game.world.turn >= 28 and game.exit_window_state() in {"opening", "open", "frothy"} and p.default_count == 0,
        score_threshold=155.0,
        haircut_threshold=0.92,
    )
    if p.buyer_process_stage in {"exclusive", "diligence"}:
        prefs += [
            Order(player_id, "hedge", "standard", category=category)
            if warning and category not in p.hedges
            else Order(player_id, "product", "standard") if p.quality < 7 else Order(player_id, "brand", "standard"),
            Order(player_id, "product", "standard") if p.quality < 8 else Order(player_id, "brand", "standard"),
            Order(player_id, "clean_capital") if p.cash < 6 and p.clean_debt + p.toxic_debt <= 16 else Order(player_id, "brand", "standard"),
        ]
        return choose_valid(game, player_id, prefs)
    if p.quality < 7:
        prefs.append(Order(player_id, "product", "standard"))
    if warning and warning not in {"demand_boom", "demand_backlash"} and category not in p.hedges and game.world.turn <= 6:
        prefs.append(Order(player_id, "hedge", "standard", category=category))
    prefs += [
        Order(player_id, "hire", "standard") if p.team < 3 and p.cash >= 9 and game.world.turn <= 4 else Order(player_id, "product", "standard"),
        Order(player_id, "clean_capital") if p.cash < 6 and p.clean_debt + p.toxic_debt <= 16 else Order(player_id, "brand", "standard"),
        Order(player_id, "stabilize", "standard") if p.stress >= 5 or p.cash <= 2 else Order(player_id, "product", "standard"),
        Order(player_id, "roadshow", "standard") if game.exit_window_state() == "opening" and p.buyer_process_stage == "none" else Order(player_id, "brand", "standard"),
        Order(player_id, "brand", "standard") if p.brand < 7 else Order(player_id, "expand", "standard"),
        Order(player_id, "brand", "standard"),
        Order(player_id, "expand", "standard"),
        Order(player_id, "stabilize", "standard") if p.cash < 6 else Order(player_id, "hire", "standard"),
    ]
    return choose_valid(game, player_id, prefs)


def price_war_griefer(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    prefs = _exit_preferences(
        game,
        player_id,
        eager=(p.disruption_score >= 20 or game.world.turn >= 6) and game.exit_window_state() in {"opening", "open", "frothy"},
        score_threshold=95.0,
        haircut_threshold=0.76,
    )
    if p.buyer_process_stage in {"exclusive", "diligence"}:
        prefs += [
            Order(player_id, "subsidized_dump", "dump") if game.world.turn <= 36 and p.cash >= 1 and p.stress < 7 else Order(player_id, "brand", "dump"),
            Order(player_id, "stabilize", "dump") if p.stress >= 5 or p.risk >= 7 or p.cash <= 2 else Order(player_id, "brand", "dump"),
            Order(player_id, "product", "standard"),
            Order(player_id, "product", "standard"),
            Order(player_id, "clean_capital") if p.cash < 6 and p.clean_debt + p.toxic_debt <= 16 else Order(player_id, "brand", "dump"),
        ]
        return choose_valid(game, player_id, prefs, fallback_posture="dump")
    if p.disruption_score >= 20 and p.buyer_process_stage == "none":
        prefs.append(Order(player_id, "term_sheet", "dump"))
    if p.cash < 5 and p.clean_debt + p.toxic_debt <= 24:
        prefs.append(Order(player_id, "clean_capital", "dump"))
    if p.cash < 4 and p.toxic_debt < 36 and game.world.turn <= 24:
        prefs.append(Order(player_id, "toxic_capital", "dump"))
    if p.stress >= 5 or p.cash <= 2:
        prefs += [Order(player_id, "brand", "dump"), Order(player_id, "product", "standard"), Order(player_id, "stabilize", "dump")]
    prefs += [
        Order(player_id, "subsidized_dump", "dump")
        if game.world.turn <= 36 and p.cash >= 1 and p.stress < 7
        else Order(player_id, "product", "standard")
        if p.quality < 5 and p.cash >= 5
        else Order(player_id, "roadshow", "dump")
        if game.exit_window_state() in {"closed", "closing", "opening"} and p.cash >= 3
        else Order(player_id, "stabilize", "dump")
        if p.cash < 3 or p.stress >= 5
        else Order(player_id, "brand", "dump"),
        Order(player_id, "product", "standard") if p.quality < 5 else Order(player_id, "brand", "dump"),
        Order(player_id, "expand", "dump") if p.capacity < 10 and p.cash >= 7 else Order(player_id, "brand", "dump"),
        Order(player_id, "expand", "dump"),
        Order(player_id, "brand", "dump") if game.exit_window_state() in {"opening", "open"} else Order(player_id, "product", "standard"),
    ]
    return choose_valid(game, player_id, prefs, fallback_posture="dump")


def exit_timer(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    state = game.exit_window_state()
    haircut = game._exit_haircut(player_id)[0]
    damaging_warning = game.world.queued_event in {"rate_shock", "regulatory_enforcement", "demand_backlash"}
    exit_prefs = _exit_preferences(
        game,
        player_id,
        eager=state in {"opening", "open", "frothy"},
        score_threshold=100.0,
        haircut_threshold=0.82,
        improvement_threshold=1.20,
    )
    if (
        state in {"opening", "open"}
        and game.world.turn >= game.config.term_sheet_min_turn
        and p.risk < 4
        and p.fake_exposure < 1.0
        and p.buyer_process_stage == "none"
    ):
        prefs: list[Order] = exit_prefs + [Order(player_id, "term_sheet", "standard"), Order(player_id, "fake_traction", "standard"), Order(player_id, "exit_prepare")]
    else:
        process_filler = (
            Order(player_id, "stabilize", "standard")
            if p.buyer_process_stage in {"exclusive", "diligence"} and (p.stress >= 5 or p.cash <= 2)
            else Order(player_id, "roadshow", "standard")
            if p.buyer_process_stage in {"exclusive", "diligence"}
            and p.last_roadshow_turn != game.world.turn - 1
            and p.process_quality < game.config.process_quality_max
            else Order(player_id, "product", "standard")
            if p.buyer_process_stage in {"exclusive", "diligence"}
            else Order(player_id, "product", "standard")
        )
        prefs = exit_prefs + [process_filler, Order(player_id, "term_sheet", "standard"), Order(player_id, "exit_prepare")]
    prefs += [
        Order(player_id, "roadshow", "standard")
        if game.world.turn >= 2
        and p.last_roadshow_turn != game.world.turn - 1
        and p.process_quality < game.config.process_quality_max
        and state in {"closed", "opening"}
        else Order(player_id, "brand", "standard"),
        Order(player_id, "toxic_capital", "standard") if p.cash < 9 and game.world.turn <= 4 else Order(player_id, "brand", "standard"),
        Order(player_id, "product", "standard"),
        Order(player_id, "expand", "standard"),
        Order(player_id, "clean_capital") if p.clean_debt + p.toxic_debt <= 16 else Order(player_id, "brand", "standard"),
    ]
    return choose_valid(game, player_id, prefs)


BOT_REGISTRY: dict[str, BotFn] = {
    "clean_growth": clean_growth,
    "toxic_blitz": toxic_blitz,
    "patent_sleeper": patent_sleeper,
    "hoarder_supply_shark": hoarder_supply_shark,
    "regulator_diligence_shark": regulator_diligence_shark,
    "lean_operator": lean_operator,
    "price_war_griefer": price_war_griefer,
    "exit_timer": exit_timer,
}
