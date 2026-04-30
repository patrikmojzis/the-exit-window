"""Simulation harness and balance report generator."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import statistics
from typing import Any

from .bots import BOT_REGISTRY
from .config import GameConfig
from .engine import ExitWindowGame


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
    opening_actions: Counter[tuple[str, str]] = Counter()
    event_counts: Counter[str] = Counter()
    window_states_by_turn: dict[int, Counter[str]] = defaultdict(Counter)

    for game_index in range(games):
        # Rotate 8 bot archetypes through 6-seat games without making the roster
        # selection itself the balance result.
        start = game_index % len(bot_names)
        rotated = bot_names[start:] + bot_names[:start]
        roster_bots = rotated[:6]
        result = run_game(seed + game_index, roster_bots, config=config)
        game = result.game
        wins[result.winner_bot] += 1

        pid_to_bot = result.roster
        for pid, bot in pid_to_bot.items():
            p = game.players[pid]
            appearances[bot] += 1
            scores[bot].append(result.scores[pid])
            defaults[bot].append(p.default_count)
            toxic_debt[bot].append(p.toxic_debt)
            risk[bot].append(p.risk)
            if p.exit_turn is not None:
                exit_turns[bot].append(p.exit_turn)
            if p.opening_action:
                opening_actions[(bot, p.opening_action)] += 1

        for entry in game.action_log:
            action_counts[(pid_to_bot[entry["player_id"]], entry["action"])] += 1
        event_counts.update(game.world.event_history)
        for turn, state, _score in game.window_state_history:
            window_states_by_turn[turn][state] += 1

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
        "opening_actions": opening_actions,
        "event_counts": event_counts,
        "window_states_by_turn": window_states_by_turn,
    }


def render_balance_report(data: dict[str, Any]) -> str:
    games = data["games"]
    bot_names = data["bot_names"]
    lines = [
        "# The Exit Window V1 Balance Report",
        "",
        f"Games: {games}",
        f"Seed: {data['seed']}",
        "Players per game: 6, rotating through 8 bot archetypes.",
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

    lines += ["", "## Event frequencies", ""]
    for event, count in data["event_counts"].most_common():
        lines.append(f"- {event}: {count}")

    lines += ["", "## Action frequencies", ""]
    for bot in bot_names:
        bot_actions = [(action, count) for (b, action), count in data["action_counts"].items() if b == bot]
        total = sum(count for _, count in bot_actions)
        bits = ", ".join(f"{action}:{count}" for action, count in sorted(bot_actions))
        lines.append(f"- {bot} ({total}): {bits}")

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

    lines += ["", "## Dead actions underused by bots", ""]
    action_totals: Counter[str] = Counter()
    for (_, action), count in data["action_counts"].items():
        action_totals[action] += count
    all_actions = {
        "expand",
        "product",
        "brand",
        "patent",
        "hire",
        "stabilize",
        "hedge",
        "clean_capital",
        "toxic_capital",
        "blitz_expand",
        "subsidized_dump",
        "fake_traction",
        "accelerated_moat",
        "hoard",
        "sell_inputs",
        "diligence_leak",
        "lobby",
        "exit_prepare",
        "exit_now",
    }
    dead = sorted(action for action in all_actions if action_totals[action] < games * 0.02)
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


def _mean(values: list[float | int]) -> float:
    return float(statistics.mean(values)) if values else float("nan")


def _percentile(values: list[float | int], percentile: int) -> float:
    if not values:
        return float("nan")
    ordered = sorted(values)
    index = min(len(ordered) - 1, round((percentile / 100) * (len(ordered) - 1)))
    return float(ordered[index])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--games", type=int, default=500)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", default="balance_report.md")
    args = parser.parse_args()
    data = simulate(games=args.games, seed=args.seed)
    report = render_balance_report(data)
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(report)
    print(report)


if __name__ == "__main__":
    main()
