"""Dependency-free local JSON API for agent play.

Run:
    python3 -m exit_window.api --port 8000
"""

from __future__ import annotations

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from typing import Any
from urllib.parse import parse_qs, urlparse
from uuid import uuid4

from .bots import BOT_REGISTRY
from .engine import ExitWindowGame
from .models import Order
from .sim import render_balance_report, simulate


class GameService:
    def __init__(self) -> None:
        self.games: dict[str, ExitWindowGame] = {}
        self.pending_orders: dict[str, dict[str, Order]] = {}
        self.history: dict[str, list[dict[str, Any]]] = {}

    def create_game(self, payload: dict[str, Any]) -> dict[str, Any]:
        player_ids = payload.get("player_ids") or payload.get("players") or ["p0", "p1"]
        seed = int(payload.get("seed", 0))
        game_id = str(payload.get("game_id") or uuid4().hex[:10])
        game = ExitWindowGame([str(pid) for pid in player_ids], seed=seed)
        self.games[game_id] = game
        self.pending_orders[game_id] = {}
        self.history[game_id] = []
        return {"game_id": game_id, "public": game.public_report(), "players": list(game.player_order)}

    def public_state(self, game_id: str) -> dict[str, Any]:
        game = self._game(game_id)
        return {"game_id": game_id, "public": game.public_report(), "pending_orders": sorted(self.pending_orders[game_id])}

    def private_state(self, game_id: str, player_id: str) -> dict[str, Any]:
        game = self._game(game_id)
        return {"game_id": game_id, "player_id": player_id, "private": game.private_report(player_id)}

    def legal_actions(self, game_id: str, player_id: str, include_unavailable: bool = False) -> dict[str, Any]:
        game = self._game(game_id)
        actions = game.action_options(player_id, include_unavailable=include_unavailable)
        return {"game_id": game_id, "player_id": player_id, "actions": [action.to_dict() for action in actions]}

    def submit_order(self, game_id: str, player_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        game = self._game(game_id)
        order = Order.from_obj({**payload, "player_id": player_id})
        game.validate_order(order)
        self.pending_orders[game_id][player_id] = order
        active = [pid for pid in game.player_order if not game.players[pid].exited]
        missing = [pid for pid in active if pid not in self.pending_orders[game_id]]
        return {
            "game_id": game_id,
            "accepted": order.to_dict(),
            "ready_to_resolve": not missing,
            "missing_orders": missing,
        }

    def resolve(self, game_id: str, allow_missing: bool = False) -> dict[str, Any]:
        game = self._game(game_id)
        active = [pid for pid in game.player_order if not game.players[pid].exited]
        missing = [pid for pid in active if pid not in self.pending_orders[game_id]]
        if missing and not allow_missing:
            raise ValueError(f"missing orders for active players: {missing}")
        orders = [self.pending_orders[game_id][pid] for pid in active if pid in self.pending_orders[game_id]]
        submitted_orders = [order.to_dict() for order in orders]
        report = game.play_turn(orders).to_dict()
        self.pending_orders[game_id] = {}
        self.history[game_id].append({"orders": submitted_orders, "report": report})
        return {"game_id": game_id, "report": report}

    def game_history(self, game_id: str, compact: bool = False) -> dict[str, Any]:
        self._game(game_id)
        if not compact:
            return {"game_id": game_id, "history": [entry["report"] for entry in self.history[game_id]]}
        return {
            "game_id": game_id,
            "history": [
                {
                    "turn": entry["report"]["turn"],
                    "orders": entry["orders"],
                    "resolved_event": entry["report"]["resolved_event"],
                    "queued_warning": entry["report"]["queued_warning"],
                    "public": entry["report"]["public"],
                }
                for entry in self.history[game_id]
            ],
        }

    def bot_simulation(self, payload: dict[str, Any]) -> dict[str, Any]:
        games = int(payload.get("games", 100))
        seed = int(payload.get("seed", 42))
        data = simulate(games=games, seed=seed)
        return {
            "summary": _jsonify_simulation(data),
            "markdown": render_balance_report(data),
        }

    def _game(self, game_id: str) -> ExitWindowGame:
        try:
            return self.games[game_id]
        except KeyError as exc:
            raise KeyError(f"unknown game_id: {game_id}") from exc


def make_handler(service: GameService) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:  # noqa: N802
            self._handle("POST")

        def do_GET(self) -> None:  # noqa: N802
            self._handle("GET")

        def log_message(self, format: str, *args: Any) -> None:
            return

        def _handle(self, method: str) -> None:
            try:
                parsed = urlparse(self.path)
                parts = [part for part in parsed.path.split("/") if part]
                payload = self._read_json()
                if method == "POST" and parts == ["games"]:
                    self._send(201, service.create_game(payload))
                    return
                if method == "GET" and parts in (["health"], ["api", "health"]):
                    self._send(200, {"ok": True})
                    return
                if method == "POST" and parts == ["simulations"]:
                    self._send(200, service.bot_simulation(payload))
                    return
                if len(parts) >= 2 and parts[0] == "games":
                    game_id = parts[1]
                    if method == "GET" and len(parts) == 2:
                        self._send(200, service.public_state(game_id))
                        return
                    if method == "POST" and len(parts) == 3 and parts[2] == "resolve":
                        self._send(200, service.resolve(game_id, allow_missing=bool(payload.get("allow_missing", False))))
                        return
                    if method == "GET" and len(parts) == 3 and parts[2] == "history":
                        compact = _query_bool(parsed.query, "compact")
                        self._send(200, service.game_history(game_id, compact=compact))
                        return
                    if len(parts) >= 4 and parts[2] == "players":
                        player_id = parts[3]
                        if method == "GET" and len(parts) == 4:
                            self._send(200, service.private_state(game_id, player_id))
                            return
                        if method == "GET" and len(parts) == 5 and parts[4] == "legal-actions":
                            include = _query_bool(parsed.query, "include_unavailable")
                            self._send(200, service.legal_actions(game_id, player_id, include_unavailable=include))
                            return
                        if method == "POST" and len(parts) == 5 and parts[4] == "orders":
                            self._send(202, service.submit_order(game_id, player_id, payload))
                            return
                self._send(404, {"error": "not found"})
            except (ValueError, KeyError) as exc:
                self._send(400, {"error": str(exc)})

        def _read_json(self) -> dict[str, Any]:
            if self.command == "GET":
                return {}
            length = int(self.headers.get("Content-Length", "0"))
            if length == 0:
                return {}
            raw = self.rfile.read(length)
            return json.loads(raw.decode("utf-8"))

        def _send(self, status: int, payload: dict[str, Any]) -> None:
            body = json.dumps(payload, sort_keys=True).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return Handler


def _query_bool(query: str, key: str) -> bool:
    value = parse_qs(query).get(key, ["false"])[-1].lower()
    return value in {"1", "true", "yes", "on"}


def _jsonify_simulation(data: dict[str, Any]) -> dict[str, Any]:
    bot_names = data["bot_names"]
    return {
        "games": data["games"],
        "seed": data["seed"],
        "wins": {bot: data["wins"][bot] for bot in bot_names},
        "appearances": {bot: data["appearances"][bot] for bot in bot_names},
        "events": dict(data["event_counts"]),
    }


def run_server(host: str = "127.0.0.1", port: int = 8000) -> None:
    service = GameService()
    server = ThreadingHTTPServer((host, port), make_handler(service))
    print(f"The Exit Window API listening on http://{host}:{port}")
    server.serve_forever()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    run_server(args.host, args.port)


if __name__ == "__main__":
    main()
