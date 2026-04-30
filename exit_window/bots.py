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
    for order in preferences:
        if _matches(order, legal):
            return order
    for action in ("stabilize", "brand", "product", "expand", "clean_capital"):
        order = Order(player_id, action, fallback_posture)
        if _matches(order, legal):
            return order
    return Order(player_id, legal[0].action, legal[0].postures[0])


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
    candidates = [
        p
        for pid, p in game.players.items()
        if pid != player_id and not p.exited
    ]
    if not candidates:
        return None
    target = max(
        candidates,
        key=lambda p: (
            p.risk + p.stress * 0.6 + p.toxic_debt / 8.0 + p.fake_exposure * 2.0 - p.diligence_hits * 2.5,
            game.score_player(p.player_id),
        ),
    )
    return target.player_id


def _exit_preferences(
    game: ExitWindowGame,
    player_id: str,
    eager: bool = False,
    score_threshold: float = 110.0,
) -> list[Order]:
    p = game.players[player_id]
    score = game.score_player(player_id)
    risky = p.risk >= 4 or p.stress >= 3 or p.toxic_debt >= 20
    late = game.world.turn >= game.config.max_turns - 3
    wants_out = eager or late or risky or score >= score_threshold
    prefs: list[Order] = []
    if wants_out and not p.prepared_exit:
        prefs.append(Order(player_id, "exit_prepare"))
    if wants_out:
        prefs.append(Order(player_id, "exit_now"))
    if not wants_out and (game.world.turn >= 4 or eager or risky):
        prefs.append(Order(player_id, "exit_prepare"))
    return prefs


def clean_growth(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    posture = "premium" if p.quality + p.brand + p.moat >= 5 else "standard"
    prefs = _exit_preferences(game, player_id, score_threshold=130.0)
    prefs += [
        Order(player_id, "product", posture) if p.quality < 4 else Order(player_id, "brand", posture),
        Order(player_id, "expand", "standard") if p.capacity < 9 else Order(player_id, "brand", posture),
        Order(player_id, "clean_capital") if p.cash < 7 else Order(player_id, "hire", posture),
    ]
    return choose_valid(game, player_id, prefs)


def toxic_blitz(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    state = game.exit_window_state()
    prefs: list[Order] = []
    prefs += _exit_preferences(game, player_id, eager=state in {"open", "frothy"} or p.fake_exposure >= 1.5)
    if state in {"opening", "open", "frothy"} and p.prepared_exit:
        prefs.insert(0, Order(player_id, "exit_now"))
    if p.stress >= 3:
        prefs.append(Order(player_id, "stabilize", "discount"))
    if game.world.turn == 0 and p.toxic_debt < 20:
        prefs.append(Order(player_id, "toxic_capital", "discount"))
    if game.world.turn == 1 and p.capacity < 7:
        prefs.append(Order(player_id, "rollup_acquisition", "discount"))
    if 1 <= game.world.turn <= 2 and p.capacity < 9:
        prefs.append(Order(player_id, "blitz_expand", "discount"))
    if state in {"opening", "open"} and p.fake_exposure < 1.5 and not p.prepared_exit and game.world.turn <= 5:
        prefs.append(Order(player_id, "fake_traction", "discount"))
    if state in {"opening", "open"} and p.fake_exposure < 1.5:
        prefs.append(Order(player_id, "fake_traction", "discount"))
    prefs += [
        Order(player_id, "blitz_expand", "discount") if p.capacity < 12 else Order(player_id, "subsidized_dump", "dump"),
        Order(player_id, "toxic_capital", "discount") if p.cash < 9 and p.toxic_debt < 28 else Order(player_id, "brand", "discount"),
        Order(player_id, "subsidized_dump", "dump") if state in {"opening", "open", "frothy"} else Order(player_id, "brand", "discount"),
        Order(player_id, "fake_traction", "discount"),
        Order(player_id, "brand", "discount"),
    ]
    return choose_valid(game, player_id, prefs, fallback_posture="discount")


def patent_sleeper(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    posture = "premium" if p.moat or p.quality + p.brand >= 5 else "standard"
    prefs = _exit_preferences(game, player_id, eager=p.moat >= 2 and game.world.turn >= 8, score_threshold=140.0) if game.world.turn >= 6 else []
    prefs += [
        Order(player_id, "accelerated_moat", "standard") if game.world.turn == 1 and p.moat + len(p.pending_moats) < 2 else Order(player_id, "patent", "standard") if game.world.turn <= 3 and p.moat + len(p.pending_moats) < 2 else Order(player_id, "product", posture),
        Order(player_id, "accelerated_moat", "standard") if p.cash >= 10 and p.stress <= 1.5 and p.moat + len(p.pending_moats) < 2 else Order(player_id, "brand", posture),
        Order(player_id, "product", posture),
        Order(player_id, "brand", posture),
        Order(player_id, "clean_capital") if p.cash < 7 else Order(player_id, "hire", posture),
    ]
    return choose_valid(game, player_id, prefs)


def hoarder_supply_shark(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    prefs = _exit_preferences(game, player_id, eager=p.cash >= 34 and game.world.turn >= 7, score_threshold=125.0)
    prefs += [
        Order(player_id, "sell_inputs", "discount") if game.world.supply_pressure >= 3.0 or game.world.input_cost >= 2.3 or p.inventory >= 9 else Order(player_id, "hoard", "discount"),
        Order(player_id, "hoard", "discount") if p.inventory < 8 and p.cash >= 10 and game.world.regulatory_heat < 6 else Order(player_id, "sell_inputs", "discount"),
        Order(player_id, "clean_capital", "discount") if p.cash < 7 else Order(player_id, "brand", "standard"),
        Order(player_id, "expand", "discount"),
        Order(player_id, "brand", "standard"),
        Order(player_id, "clean_capital") if p.cash < 6 else Order(player_id, "product", "standard"),
    ]
    return choose_valid(game, player_id, prefs, fallback_posture="discount")


def regulator_diligence_shark(game: ExitWindowGame, player_id: str) -> Order:
    target = _target_dirty_leader(game, player_id)
    target_dirt = 0.0
    if target:
        t = game.players[target]
        target_dirt = t.risk + t.stress * 0.6 + t.toxic_debt / 8.0 + t.fake_exposure * 2.0
    prefs = _exit_preferences(game, player_id, score_threshold=120.0)
    if target and target_dirt >= 4.2 and game.players[target].diligence_hits < 2:
        prefs.append(Order(player_id, "diligence_leak", "standard", target_id=target))
    if game.world.regulatory_heat >= 4:
        prefs.append(Order(player_id, "lobby", "standard"))
    elif game.world.queued_event == "regulatory_enforcement":
        prefs.append(Order(player_id, "hedge", "standard", category="regulation"))
    prefs += [
        Order(player_id, "roadshow", "standard") if game.exit_window_state() in {"opening", "open"} and not game.players[player_id].prepared_exit else Order(player_id, "product", "standard"),
        Order(player_id, "product", "standard") if game.players[player_id].quality < 3 else Order(player_id, "brand", "standard"),
        Order(player_id, "brand", "standard"),
        Order(player_id, "clean_capital") if game.players[player_id].cash < 7 else Order(player_id, "stabilize", "standard"),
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
        eager=game.world.turn >= 3 and game.exit_window_state() in {"open", "frothy"} and p.default_count == 0,
        score_threshold=105.0,
    )
    if warning and warning not in {"demand_boom", "demand_backlash"}:
        prefs.append(Order(player_id, "hedge", "standard", category=category))
    prefs += [
        Order(player_id, "roadshow", "standard") if game.world.turn <= 2 or game.exit_window_state() in {"opening", "open"} else Order(player_id, "stabilize", "standard"),
        Order(player_id, "stabilize", "standard") if p.stress > 1.5 or p.risk > 2 else Order(player_id, "product", "standard"),
        Order(player_id, "roadshow", "standard") if game.exit_window_state() == "opening" and not p.prepared_exit else Order(player_id, "brand", "standard"),
        Order(player_id, "brand", "standard") if p.brand < 3 else Order(player_id, "expand", "standard"),
        Order(player_id, "brand", "standard"),
        Order(player_id, "expand", "standard"),
        Order(player_id, "clean_capital") if p.cash < 6 else Order(player_id, "hire", "standard"),
    ]
    return choose_valid(game, player_id, prefs)


def price_war_griefer(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    prefs = _exit_preferences(game, player_id, eager=p.risk >= 4 and game.exit_window_state() in {"open", "frothy"})
    if p.stress >= 3:
        prefs.append(Order(player_id, "stabilize", "dump"))
    if game.exit_window_state() in {"opening", "open"} and p.fake_exposure < 1.0 and game.world.turn <= 5:
        prefs.append(Order(player_id, "fake_traction", "dump"))
    prefs += [
        Order(player_id, "subsidized_dump", "dump") if game.world.turn <= 7 else Order(player_id, "brand", "dump"),
        Order(player_id, "toxic_capital", "dump") if p.cash < 9 and p.toxic_debt < 18 else Order(player_id, "brand", "dump"),
        Order(player_id, "rollup_acquisition", "discount") if p.cash >= 10 and game.exit_window_state() in {"opening", "open"} else Order(player_id, "subsidized_dump", "dump"),
        Order(player_id, "expand", "dump"),
        Order(player_id, "fake_traction", "dump") if game.exit_window_state() in {"opening", "open"} else Order(player_id, "stabilize", "dump"),
    ]
    return choose_valid(game, player_id, prefs, fallback_posture="dump")


def exit_timer(game: ExitWindowGame, player_id: str) -> Order:
    p = game.players[player_id]
    if game.exit_window_state() in {"opening", "open"} and p.risk < 4 and p.fake_exposure < 1.0 and not p.prepared_exit:
        prefs: list[Order] = [Order(player_id, "fake_traction", "standard"), Order(player_id, "exit_now"), Order(player_id, "exit_prepare")]
    else:
        prefs = [Order(player_id, "exit_now"), Order(player_id, "exit_prepare")]
    prefs += [
        Order(player_id, "roadshow", "standard") if game.world.turn <= 2 or game.exit_window_state() == "closed" else Order(player_id, "exit_prepare", "standard"),
        Order(player_id, "toxic_capital", "standard") if p.cash < 9 and game.world.turn <= 4 else Order(player_id, "brand", "standard"),
        Order(player_id, "product", "standard"),
        Order(player_id, "expand", "standard"),
        Order(player_id, "clean_capital"),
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
