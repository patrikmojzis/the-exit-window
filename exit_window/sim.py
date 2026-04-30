"""Simulation harness and balance report generator."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import random
import statistics
from typing import Any

from .bots import BOT_REGISTRY
from .config import GameConfig
from .engine import ExitWindowGame
from .models import VALID_ACTIONS


@dataclass
class GameResult:
    seed: int
    roster: dict[str, str]
    scores: dict[str, float]
    winner_pid: str
    winner_bot: str
    game: ExitWindowGame


def run_game(seed: int, bot_names: list[str], config: GameConfig | None = None) -> GameResult:
    player_ids = [f"p{i}" for i in range(len(bot_names))]
    roster = dict(zip(player_ids, bot_names, strict=True))
    game = ExitWindowGame(player_ids, seed=seed, config=config)
    while game.world.turn < game.config.max_turns and not game.all_exited:
        orders = [
            BOT_REGISTRY[roster[pid]](game, pid)
            for pid in player_ids
            if not game.players[pid].exited
        ]
        game.play_turn(orders)
    scores = game.final_scores()
    winner_pid = max(player_ids, key=lambda pid: scores[pid])
    return GameResult(seed, roster, scores, winner_pid, roster[winner_pid], game)


def simulate(games: int = 500, seed: int = 42, config: GameConfig | None = None) -> dict[str, Any]:
    bot_names = list(BOT_REGISTRY)
    wins: Counter[str] = Counter()
    appearances: Counter[str] = Counter()
    scores: dict[str, list[float]] = defaultdict(list)
    exit_turns: dict[str, list[int]] = defaultdict(list)
    defaults: dict[str, list[int]] = defaultdict(list)
    toxic_debt: dict[str, list[float]] = defaultdict(list)
    risk: dict[str, list[float]] = defaultdict(list)
    action_counts: Counter[tuple[str, str]] = Counter()
    action_by_turn: Counter[tuple[int, str, str]] = Counter()
    opening_actions: Counter[tuple[str, str]] = Counter()
    event_counts: Counter[str] = Counter()
    window_states_by_turn: dict[int, Counter[str]] = defaultdict(Counter)
    market_by_turn: dict[int, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    loss_reasons: Counter[tuple[str, str]] = Counter()
    action_score: dict[str, list[float]] = defaultdict(list)
    game_lengths: list[int] = []
    first_banked_offer_turns: list[int] = []
    first_final_exit_turns: list[int] = []
    final_exit_turns: list[int] = []
    term_sheet_first_turns: Counter[int] = Counter()
    exit_now_first_turns: Counter[int] = Counter()
    exits_before_final_phase = 0
    games_ending_before_final_phase = 0
    games_reaching_64 = 0
    games_with_offer_before_40 = 0
    banked_offers_per_game: list[int] = []
    offer_clawbacks: list[float] = []
    offer_usage_by_bot: Counter[str] = Counter()
    final_exits_by_bot: Counter[str] = Counter()
    offer_clawback_by_bot: dict[str, list[float]] = defaultdict(list)
    operational_drift: dict[str, list[float]] = defaultdict(list)
    disruption_score: dict[str, list[float]] = defaultdict(list)
    process_quality: dict[str, list[int]] = defaultdict(list)
    diligence_credit: dict[str, list[float]] = defaultdict(list)
    dirty_lock_drag: dict[str, list[float]] = defaultdict(list)
    static_dirty_clawback: dict[str, list[float]] = defaultdict(list)
    delta_clawback: dict[str, list[float]] = defaultdict(list)
    extra_clawback: dict[str, list[float]] = defaultdict(list)
    moat: dict[str, list[int]] = defaultdict(list)
    moat_protection: dict[str, list[float]] = defaultdict(list)
    offer_value_spread: dict[str, list[float]] = defaultdict(list)
    successful_leaks: Counter[str] = Counter()
    leak_repriced_offers: Counter[str] = Counter()
    inventory_cap_hits: Counter[str] = Counter()
    offer_beats_current_count = 0
    quarter_action_counts: Counter[tuple[int, str]] = Counter()
    quarter_event_counts: Counter[tuple[int, str]] = Counter()

    for game_index in range(games):
        roster_bots = random.Random(seed + game_index).sample(bot_names, 6)
        result = run_game(seed + game_index, roster_bots, config=config)
        game = result.game
        game_lengths.append(game.world.turn)
        if game.world.turn < game.config.final_phase_start_turn:
            games_ending_before_final_phase += 1
        if game.world.turn >= game.config.max_turns:
            games_reaching_64 += 1
        wins[result.winner_bot] += 1
        game_offer_turns = [offer.turn for p in game.players.values() for offer in p.offers]
        if game_offer_turns:
            first_banked_offer_turns.append(min(game_offer_turns))
            if min(game_offer_turns) < 40:
                games_with_offer_before_40 += 1
        banked_offers_per_game.append(len(game_offer_turns))
        game_exit_turns = [p.exit_turn for p in game.players.values() if p.exit_turn is not None]
        if game_exit_turns:
            first_final_exit_turns.append(min(game_exit_turns))
            final_exit_turns.append(max(game_exit_turns))
            exits_before_final_phase += sum(1 for turn in game_exit_turns if turn < game.config.final_phase_start_turn)

        pid_to_bot = result.roster
        for pid, bot in pid_to_bot.items():
            p = game.players[pid]
            final_score = result.scores[pid]
            appearances[bot] += 1
            scores[bot].append(final_score)
            defaults[bot].append(p.default_count)
            toxic_debt[bot].append(p.toxic_debt)
            risk[bot].append(p.risk)
            operational_drift[bot].append(p.operational_drift)
            disruption_score[bot].append(p.disruption_score)
            process_quality[bot].append(p.process_quality)
            diligence_credit[bot].append(p.diligence_credit)
            dirty_lock_drag[bot].append(game._dirty_lock_drag(p))
            moat[bot].append(p.moat)
            moat_protection[bot].append(
                min(game.config.moat_clawback_reduction_cap, p.moat * game.config.moat_clawback_reduction_per_moat)
            )
            if p.diligence_credit:
                successful_leaks[bot] += round(p.diligence_credit / game.config.diligence_leak_attacker_credit)
            if p.inventory * max(0.5, game.world.input_cost * 0.45) > game.config.hoarder_inventory_offer_value_cap:
                inventory_cap_hits[bot] += 1
            if p.exit_turn is not None:
                exit_turns[bot].append(p.exit_turn)
                final_exits_by_bot[bot] += 1
            if p.offers:
                offer_usage_by_bot[bot] += len(p.offers)
                game._best_offer_value(pid)
                offer_clawbacks.extend(offer.clawback for offer in p.offers)
                offer_clawback_by_bot[bot].extend(offer.clawback for offer in p.offers)
                static_dirty_clawback[bot].extend(offer.static_dirty_clawback_last for offer in p.offers)
                delta_clawback[bot].extend(offer.delta_clawback_last for offer in p.offers)
                extra_clawback[bot].extend(offer.extra_clawback for offer in p.offers)
                offer_value_spread[bot].extend(offer.locked_score - offer.final_value for offer in p.offers)
                leak_repriced_offers[bot] += sum(1 for offer in p.offers if offer.diligence_leak_hits)
                if game._best_offer_value(pid) >= game.score_player(pid):
                    offer_beats_current_count += 1
            if p.opening_action:
                opening_actions[(bot, p.opening_action)] += 1
            if pid != result.winner_pid:
                loss_reasons[(bot, _loss_reason(game, pid, final_score))] += 1

        for entry in game.action_log:
            action_counts[(pid_to_bot[entry["player_id"]], entry["action"])] += 1
            action_by_turn[(entry["turn"], pid_to_bot[entry["player_id"]], entry["action"])] += 1
            quarter = 1 + max(0, int(entry["turn"]) - 1) // game.config.quarter_length
            quarter_action_counts[(quarter, entry["action"])] += 1
            action_score[entry["action"]].append(result.scores[entry["player_id"]])
        for action_name, counter in (("term_sheet", term_sheet_first_turns), ("exit_now", exit_now_first_turns)):
            turns = [entry["turn"] for entry in game.action_log if entry["action"] == action_name]
            if turns:
                counter[min(turns)] += 1
        event_counts.update(game.world.event_history)
        for turn, state, _score in game.window_state_history:
            window_states_by_turn[turn][state] += 1
        for snapshot in game.market_history:
            turn = snapshot["turn"]
            if snapshot.get("resolved_event"):
                quarter_event_counts[(int(snapshot.get("quarter", 0)), str(snapshot["resolved_event"]))] += 1
            for key in ("market_sentiment", "investor_appetite", "public_trust", "scandal_pressure", "rate_environment", "buyer_diligence", "supply_pressure"):
                market_by_turn[turn][key].append(snapshot[key])

    return {
        "games": games,
        "seed": seed,
        "bot_names": bot_names,
        "wins": wins,
        "appearances": appearances,
        "scores": scores,
        "exit_turns": exit_turns,
        "defaults": defaults,
        "toxic_debt": toxic_debt,
        "risk": risk,
        "action_counts": action_counts,
        "action_by_turn": action_by_turn,
        "opening_actions": opening_actions,
        "event_counts": event_counts,
        "window_states_by_turn": window_states_by_turn,
        "market_by_turn": market_by_turn,
        "loss_reasons": loss_reasons,
        "action_score": action_score,
        "game_lengths": game_lengths,
        "first_banked_offer_turns": first_banked_offer_turns,
        "first_final_exit_turns": first_final_exit_turns,
        "final_exit_turns": final_exit_turns,
        "term_sheet_first_turns": term_sheet_first_turns,
        "exit_now_first_turns": exit_now_first_turns,
        "exits_before_final_phase": exits_before_final_phase,
        "games_ending_before_final_phase": games_ending_before_final_phase,
        "games_reaching_64": games_reaching_64,
        "games_with_offer_before_40": games_with_offer_before_40,
        "banked_offers_per_game": banked_offers_per_game,
        "offer_clawbacks": offer_clawbacks,
        "offer_usage_by_bot": offer_usage_by_bot,
        "final_exits_by_bot": final_exits_by_bot,
        "offer_clawback_by_bot": offer_clawback_by_bot,
        "operational_drift": operational_drift,
        "disruption_score": disruption_score,
        "process_quality": process_quality,
        "diligence_credit": diligence_credit,
        "dirty_lock_drag": dirty_lock_drag,
        "static_dirty_clawback": static_dirty_clawback,
        "delta_clawback": delta_clawback,
        "extra_clawback": extra_clawback,
        "moat": moat,
        "moat_protection": moat_protection,
        "offer_value_spread": offer_value_spread,
        "successful_leaks": successful_leaks,
        "leak_repriced_offers": leak_repriced_offers,
        "inventory_cap_hits": inventory_cap_hits,
        "offer_beats_current_count": offer_beats_current_count,
        "quarter_action_counts": quarter_action_counts,
        "quarter_event_counts": quarter_event_counts,
    }


def render_balance_report(data: dict[str, Any]) -> str:
    games = data["games"]
    bot_names = data["bot_names"]
    action_total = sum(data["action_counts"].values())
    roadshow_total = sum(count for (_bot, action), count in data["action_counts"].items() if action == "roadshow")
    stabilize_total = sum(count for (_bot, action), count in data["action_counts"].items() if action == "stabilize")
    games_reaching_share = data["games_reaching_64"] / max(1, games)
    offer_before_40_share = data["games_with_offer_before_40"] / max(1, games)
    lines = [
        "# The Exit Window V5.2 Due Diligence Repricing Balance Report",
        "",
        f"Games: {games}",
        f"Seed: {data['seed']}",
        "Players per game: 6, sampled from 8 bot archetypes by deterministic seed.",
        f"Average game length: {_mean(data['game_lengths']):.2f} turns.",
        f"Median game length: {_median(data['game_lengths']):.2f} turns.",
        f"Games reaching turn 64: {data['games_reaching_64']}/{games} ({games_reaching_share:.1%}).",
        f"Average first banked offer turn: {_mean(data['first_banked_offer_turns']):.2f}.",
        f"Median first banked offer turn: {_median(data['first_banked_offer_turns']):.2f}.",
        f"Average first final exit turn: {_mean(data['first_final_exit_turns']):.2f}.",
        f"Median first final exit turn: {_median(data['first_final_exit_turns']):.2f}.",
        f"Average final exit turn: {_mean(data['final_exit_turns']):.2f}.",
        f"Banked offers per game: {_mean(data['banked_offers_per_game']):.2f}.",
        f"Average offer clawback: {_mean(data['offer_clawbacks']):.2f}.",
        f"Games with a banked offer before turn 40: {data['games_with_offer_before_40']}/{games} ({offer_before_40_share:.1%}).",
        f"Best banked offer beats current score in {data['offer_beats_current_count']} player-results.",
        f"Roadshow share of actions: {roadshow_total / max(1, action_total):.1%}.",
        f"Stabilize share of actions: {stabilize_total / max(1, action_total):.1%}.",
        f"Final exits before final phase: {data['exits_before_final_phase']}.",
        f"Games ending before final phase: {data['games_ending_before_final_phase']}.",
        "",
        "## V3 baseline for comparison",
        "",
        "- clean_growth: 29.4%",
        "- price_war_griefer: 22.2%",
        "- patent_sleeper: 21.0%",
        "- regulator_diligence_shark: 16.2%",
        "- toxic_blitz: 13.8%",
        "- exit_timer: 12.3%",
        "- hoarder_supply_shark: 11.0%",
        "- lean_operator: 8.4%",
        "",
        "## Win rate by bot",
        "",
    ]
    for bot in bot_names:
        apps = data["appearances"][bot]
        wins = data["wins"][bot]
        avg_score = _mean(data["scores"][bot])
        default_rate = _mean([1 if d else 0 for d in data["defaults"][bot]])
        avg_exit = _mean(data["exit_turns"][bot])
        exit_text = f"{avg_exit:.2f}" if avg_exit == avg_exit else "n/a"
        lines.append(
            f"- {bot}: {wins}/{apps} appearances = {wins / max(1, apps):.1%}; "
            f"avg score {avg_score:.1f}; avg exit turn {exit_text}; default rate {default_rate:.1%}"
        )

    red_flags = _red_flags(data)
    lines += ["", "## Red flags", ""]
    if red_flags:
        lines.extend(f"- {flag}" for flag in red_flags)
    else:
        lines.append("- None tripped in this smoke run. Suspiciously wholesome, but acceptable.")

    lines += ["", "## Event frequencies", ""]
    event_total = sum(data["event_counts"].values())
    for event, count in data["event_counts"].most_common():
        lines.append(f"- {event}: {count} ({count / max(1, event_total):.1%})")

    lines += ["", "## First timing distributions", ""]
    term_bits = ", ".join(f"turn {turn}:{count}" for turn, count in sorted(data["term_sheet_first_turns"].items()))
    exit_bits = ", ".join(f"turn {turn}:{count}" for turn, count in sorted(data["exit_now_first_turns"].items()))
    lines.append(f"- first term_sheet by game: {term_bits or 'none'}")
    lines.append(f"- first exit_now by game: {exit_bits or 'none'}")

    lines += ["", "## Offer ledger by bot", ""]
    for bot in bot_names:
        lines.append(
            f"- {bot}: banked offers {data['offer_usage_by_bot'][bot]}, "
            f"final exits {data['final_exits_by_bot'][bot]}, "
            f"avg clawback {_mean(data['offer_clawback_by_bot'][bot]):.1f}"
        )

    lines += ["", "## Agency metrics by bot", ""]
    for bot in bot_names:
        bot_actions = [(action, count) for (b, action), count in data["action_counts"].items() if b == bot]
        total = sum(count for _, count in bot_actions)
        stabilize_count = sum(count for action, count in bot_actions if action == "stabilize")
        lines.append(
            f"- {bot}: stabilize share {stabilize_count / max(1, total):.1%}; "
            f"avg drift {_mean(data['operational_drift'][bot]):.1f}; "
            f"avg/max disruption {_mean(data['disruption_score'][bot]):.1f}/{_max(data['disruption_score'][bot]):.1f}; "
            f"avg/max process quality {_mean(data['process_quality'][bot]):.1f}/{_max(data['process_quality'][bot]):.1f}; "
            f"avg diligence credit {_mean(data['diligence_credit'][bot]):.1f}; "
            f"avg moat {_mean(data['moat'][bot]):.1f}; "
            f"inventory cap hits {data['inventory_cap_hits'][bot]}"
        )

    lines += ["", "## Offer repricing by bot", ""]
    for bot in bot_names:
        lines.append(
            f"- {bot}: dirty lock drag {_mean(data['dirty_lock_drag'][bot]):.3f}; "
            f"static dirty clawback {_mean(data['static_dirty_clawback'][bot]):.1f}; "
            f"delta clawback {_mean(data['delta_clawback'][bot]):.1f}; "
            f"extra leak clawback {_mean(data['extra_clawback'][bot]):.1f}; "
            f"moat protection {_mean(data['moat_protection'][bot]):.2f}; "
            f"successful leaks {data['successful_leaks'][bot]}; "
            f"leak-repriced offers {data['leak_repriced_offers'][bot]}; "
            f"locked-to-final spread {_mean(data['offer_value_spread'][bot]):.1f}"
        )

    lines += ["", "## Action frequencies", ""]
    for bot in bot_names:
        bot_actions = [(action, count) for (b, action), count in data["action_counts"].items() if b == bot]
        total = sum(count for _, count in bot_actions)
        bits = ", ".join(f"{action}:{count}" for action, count in sorted(bot_actions))
        lines.append(f"- {bot} ({total}): {bits}")

    lines += ["", "## Actions by turn", ""]
    for turn in sorted({turn for turn, _bot, _action in data["action_by_turn"]}):
        turn_actions = Counter()
        for (t, _bot, action), count in data["action_by_turn"].items():
            if t == turn:
                turn_actions[action] += count
        bits = ", ".join(f"{action}:{count}" for action, count in turn_actions.most_common(8))
        lines.append(f"- turn {turn}: {bits}")

    lines += ["", "## Quarter action counts", ""]
    for quarter in sorted({quarter for quarter, _action in data["quarter_action_counts"]}):
        quarter_actions = Counter()
        for (q, action), count in data["quarter_action_counts"].items():
            if q == quarter:
                quarter_actions[action] += count
        bits = ", ".join(f"{action}:{count}" for action, count in quarter_actions.most_common(8))
        lines.append(f"- quarter {quarter}: {bits}")

    lines += ["", "## Quarter event counts", ""]
    for quarter in sorted({quarter for quarter, _event in data["quarter_event_counts"]}):
        quarter_events = Counter()
        for (q, event), count in data["quarter_event_counts"].items():
            if q == quarter:
                quarter_events[event] += count
        bits = ", ".join(f"{event}:{count}" for event, count in quarter_events.most_common())
        lines.append(f"- quarter {quarter}: {bits}")

    lines += ["", "## Opening actions", ""]
    for (bot, action), count in data["opening_actions"].most_common():
        lines.append(f"- {bot}: {action} ({count})")

    lines += ["", "## Exit window states by turn", ""]
    if data["window_states_by_turn"]:
        for turn in sorted(data["window_states_by_turn"]):
            bits = ", ".join(f"{state}:{count}" for state, count in sorted(data["window_states_by_turn"][turn].items()))
            lines.append(f"- turn {turn}: {bits}")
    else:
        lines.append("- no completed turns")

    lines += ["", "## Market state by turn", ""]
    for turn in sorted(data["market_by_turn"]):
        states = data["market_by_turn"][turn]
        lines.append(
            f"- turn {turn}: sentiment {_mean(states['market_sentiment']):.1f}, "
            f"appetite {_mean(states['investor_appetite']):.1f}, trust {_mean(states['public_trust']):.1f}, "
            f"scandal {_mean(states['scandal_pressure']):.1f}, rates {_mean(states['rate_environment']):.1f}, "
            f"diligence {_mean(states['buyer_diligence']):.1f}, supply {_mean(states['supply_pressure']):.1f}"
        )

    lines += ["", "## Toxic debt and risk distributions", ""]
    for bot in bot_names:
        lines.append(
            f"- {bot}: toxic debt avg {_mean(data['toxic_debt'][bot]):.1f}, "
            f"p90 {_percentile(data['toxic_debt'][bot], 90):.1f}; "
            f"risk avg {_mean(data['risk'][bot]):.1f}, p90 {_percentile(data['risk'][bot], 90):.1f}"
        )

    lines += ["", "## Suspected dominant strategies", ""]
    win_rates = {
        bot: data["wins"][bot] / max(1, data["appearances"][bot])
        for bot in bot_names
    }
    leaders = sorted(win_rates.items(), key=lambda item: item[1], reverse=True)[:3]
    for bot, rate in leaders:
        smell = "balance smell" if rate > 0.35 else "viable"
        lines.append(f"- {bot}: {rate:.1%} win rate, {smell}.")
    if leaders and leaders[0][1] <= 0.35:
        lines.append("- No single bot cleared the 35% smell line in this run.")

    lines += ["", "## Why players lost", ""]
    for bot in bot_names:
        reasons = [(reason, count) for (b, reason), count in data["loss_reasons"].items() if b == bot]
        bits = ", ".join(f"{reason}:{count}" for reason, count in sorted(reasons))
        lines.append(f"- {bot}: {bits or 'n/a'}")

    lines += ["", "## Rough action ROI", ""]
    for action in sorted(VALID_ACTIONS):
        values = data["action_score"].get(action, [])
        if values:
            lines.append(f"- {action}: avg final score after use {_mean(values):.1f}; uses {len(values)}")
        else:
            lines.append(f"- {action}: no uses")

    lines += ["", "## Dead actions underused by bots", ""]
    action_totals: Counter[str] = Counter()
    for (_, action), count in data["action_counts"].items():
        action_totals[action] += count
    dead = sorted(action for action in VALID_ACTIONS if action_totals[action] < games * 0.02)
    if dead:
        for action in dead:
            lines.append(f"- {action}: {action_totals[action]} uses")
    else:
        lines.append("- None under the 2%-of-games threshold.")

    lines += [
        "",
        "## Read",
        "",
        "- This is a dumb-bot smoke test, not solved balance.",
        "- The useful question is whether each archetype has a conversion path the engine can express.",
        "- Any bot above 35% of appearances deserves suspicion before celebration.",
    ]
    return "\n".join(lines) + "\n"


def regression_snapshots(seeds: list[int], games: int = 120) -> str:
    lines = ["# Balance Regression Snapshots", ""]
    for seed in seeds:
        data = simulate(games=games, seed=seed)
        rates = {
            bot: data["wins"][bot] / max(1, data["appearances"][bot])
            for bot in data["bot_names"]
        }
        leaders = sorted(rates.items(), key=lambda item: item[1], reverse=True)[:4]
        bits = ", ".join(f"{bot}:{rate:.1%}" for bot, rate in leaders)
        lines.append(f"- seed {seed}, games {games}: {bits}")
    return "\n".join(lines) + "\n"


def _red_flags(data: dict[str, Any]) -> list[str]:
    games = data["games"]
    bot_names = data["bot_names"]
    config = GameConfig()
    flags: list[str] = []
    avg_length = _mean(data["game_lengths"])
    if avg_length == avg_length and not config.target_average_game_length_min <= avg_length <= config.target_average_game_length_max:
        flags.append(
            f"average game length is {avg_length:.2f}, outside target "
            f"{config.target_average_game_length_min:.1f}-{config.target_average_game_length_max:.1f}."
        )
    if data["games_ending_before_final_phase"]:
        flags.append(f"{data['games_ending_before_final_phase']} games ended before the final phase.")
    if data["games_reaching_64"] / max(1, games) < 0.75:
        flags.append(f"only {data['games_reaching_64'] / max(1, games):.1%} of games reached turn 64.")
    median_offer = _median(data["first_banked_offer_turns"])
    if median_offer == median_offer and not 24 <= median_offer <= 44:
        flags.append(f"median first banked offer turn is off target at {median_offer:.2f}.")
    median_final_exit = _median(data["first_final_exit_turns"])
    if median_final_exit == median_final_exit and median_final_exit < config.final_phase_start_turn:
        flags.append(f"median first final exit turn is too early at {median_final_exit:.2f}.")
    if data["exits_before_final_phase"]:
        flags.append(f"{data['exits_before_final_phase']} final exits occurred before final phase.")
    if data["games_with_offer_before_40"] / max(1, games) < 0.5:
        flags.append("more than 50% of games have no banked offer before turn 40.")
    win_rates = {
        bot: data["wins"][bot] / max(1, data["appearances"][bot])
        for bot in bot_names
    }
    for bot, rate in sorted(win_rates.items(), key=lambda item: item[1], reverse=True):
        if rate > config.target_top_bot_win_rate_max:
            flags.append(f"{bot} clears {config.target_top_bot_win_rate_max:.0%} win-rate smell line at {rate:.1%}.")
        elif rate <= 0.0:
            flags.append(f"{bot} has 0% win rate.")
        elif rate < config.target_floor_bot_win_rate:
            flags.append(f"{bot} is below the {config.target_floor_bot_win_rate:.0%} floor at {rate:.1%}; treat as underpowered unless intentional.")
    for bot in ("toxic_blitz", "exit_timer", "lean_operator"):
        if win_rates[bot] > config.target_top_bot_win_rate_max:
            flags.append(f"{bot} remains above top-end target at {win_rates[bot]:.1%}.")
    for bot in ("patent_sleeper", "regulator_diligence_shark"):
        if win_rates[bot] < config.target_floor_bot_win_rate:
            flags.append(f"{bot} remains below target floor at {win_rates[bot]:.1%}.")
    if win_rates["price_war_griefer"] <= 0:
        flags.append("price_war_griefer is dead at 0%.")

    event_total = sum(data["event_counts"].values())
    if event_total:
        event, count = data["event_counts"].most_common(1)[0]
        share = count / event_total
        if share > config.max_single_event_share_warning:
            flags.append(f"{event} dominates event mix at {share:.1%}.")
    action_total = sum(data["action_counts"].values())
    roadshow_total = sum(count for (_bot, action), count in data["action_counts"].items() if action == "roadshow")
    stabilize_total = sum(count for (_bot, action), count in data["action_counts"].items() if action == "stabilize")
    if action_total and stabilize_total / action_total > config.target_stabilize_share_max:
        flags.append(f"stabilize is {stabilize_total / action_total:.1%} of all actions.")
    for bot in bot_names:
        bot_total = sum(count for (b, _action), count in data["action_counts"].items() if b == bot)
        bot_stabilize = sum(count for (b, action), count in data["action_counts"].items() if b == bot and action == "stabilize")
        if bot_total and bot_stabilize / bot_total > config.target_stabilize_share_max:
            flags.append(f"{bot} stabilize share is high at {bot_stabilize / bot_total:.1%}.")
        avg_drift = _mean(data["operational_drift"][bot])
        if avg_drift == avg_drift and avg_drift > 8 and bot != "toxic_blitz":
            flags.append(f"{bot} average operational drift is high at {avg_drift:.1f}.")
        default_rate = _mean([1 if d else 0 for d in data["defaults"][bot]])
        if default_rate == default_rate and default_rate > 0.70:
            flags.append(f"{bot} default rate is above 70% at {default_rate:.1%}.")
    if _mean(data["disruption_score"]["price_war_griefer"]) < 3:
        flags.append("price_war_griefer disruption_score average is below 3.")
    if _mean(data["process_quality"]["exit_timer"]) < 2:
        flags.append("exit_timer process_quality average is below 2.")
    if sum(data["successful_leaks"].values()) == 0:
        flags.append("successful diligence leaks are 0; regulator conversion is dead.")
    toxic_static = _mean(data["static_dirty_clawback"]["toxic_blitz"])
    if toxic_static == toxic_static and toxic_static < 20:
        flags.append(f"toxic_blitz average static dirty clawback is low at {toxic_static:.1f}.")
    patent_protection = _mean(data["moat_protection"]["patent_sleeper"])
    if patent_protection == patent_protection and patent_protection <= 0:
        flags.append("patent_sleeper average moat protection is 0.")
    hoarder_apps = max(1, data["appearances"]["hoarder_supply_shark"])
    if data["inventory_cap_hits"]["hoarder_supply_shark"] / hoarder_apps > 0.50:
        flags.append("hoarder inventory value cap is hit in more than 50% of hoarder appearances.")
    if _mean(data["banked_offers_per_game"]) < 3:
        flags.append("banked offers per game is below 3.")

    state_counts: Counter[str] = Counter()
    for counts in data["window_states_by_turn"].values():
        state_counts.update(counts)
    state_total = sum(state_counts.values())
    if state_total:
        frothy_share = state_counts["frothy"] / state_total
        if frothy_share > 0.35:
            flags.append(f"frothy window appears in {frothy_share:.1%} of observed turn states.")

    action_totals: Counter[str] = Counter()
    for (_, action), count in data["action_counts"].items():
        action_totals[action] += count
    for action in VALID_ACTIONS:
        if action_totals[action] == 0:
            flags.append(f"{action} used 0 times by bots.")
    for action in ("clean_capital", "blitz_expand"):
        if action_totals[action] == 0:
            flags.append(f"{action} is zero-use in this smoke.")
    for bot in ("toxic_blitz", "hoarder_supply_shark"):
        if data["offer_usage_by_bot"][bot] == 0:
            flags.append(f"{bot} banked no offers.")
    for action in ("hedge", "sell_inputs", "hire"):
        if 0 < action_totals[action] < games * 0.04:
            flags.append(f"{action} remains niche at {action_totals[action]} uses.")

    avg_scores = {bot: _mean(data["scores"][bot]) for bot in bot_names}
    score_median = statistics.median(avg_scores.values()) if avg_scores else float("nan")
    for bot in bot_names:
        if avg_scores[bot] > score_median and win_rates[bot] < 0.05:
            flags.append(f"{bot} has high avg score ({avg_scores[bot]:.1f}) but low win rate ({win_rates[bot]:.1%}).")

    expected_exit = {
        "clean_growth": (56.0, 64.0),
        "toxic_blitz": (56.0, 64.0),
        "patent_sleeper": (56.0, 64.0),
        "hoarder_supply_shark": (56.0, 64.0),
        "regulator_diligence_shark": (56.0, 64.0),
        "lean_operator": (56.0, 64.0),
        "price_war_griefer": (56.0, 64.0),
        "exit_timer": (56.0, 64.0),
    }
    for bot, (low, high) in expected_exit.items():
        avg_exit = _mean(data["exit_turns"][bot])
        if avg_exit == avg_exit and not low <= avg_exit <= high:
            flags.append(f"{bot} exits off-tempo at avg turn {avg_exit:.2f} (expected {low:.1f}-{high:.1f}).")
    return flags


def _mean(values: list[float | int]) -> float:
    return float(statistics.mean(values)) if values else float("nan")


def _median(values: list[float | int]) -> float:
    return float(statistics.median(values)) if values else float("nan")


def _max(values: list[float | int]) -> float:
    return float(max(values)) if values else float("nan")


def _percentile(values: list[float | int], percentile: int) -> float:
    if not values:
        return float("nan")
    ordered = sorted(values)
    index = min(len(ordered) - 1, round((percentile / 100) * (len(ordered) - 1)))
    return float(ordered[index])


def _loss_reason(game: ExitWindowGame, player_id: str, final_score: float) -> str:
    p = game.players[player_id]
    if p.default_count:
        return "default"
    debt = p.clean_debt + p.toxic_debt
    if p.risk * 3 + p.stress * 5 + debt > 28:
        return "penalties"
    if p.exit_turn is None and game.exit_window_state() == "closed":
        return "missed_window"
    if final_score < 55:
        return "low_valuation"
    return "outscored"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--games", type=int, default=500)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", default="balance_report.md")
    parser.add_argument("--snapshots-out", default="balance_snapshots.md")
    args = parser.parse_args()
    data = simulate(games=args.games, seed=args.seed)
    report = render_balance_report(data)
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(report)
    snapshots = regression_snapshots([42, 314, 2026], games=max(60, min(160, args.games // 3)))
    with open(args.snapshots_out, "w", encoding="utf-8") as handle:
        handle.write(snapshots)
    print(report)
    print(snapshots)


if __name__ == "__main__":
    main()
