# The Exit Window

Pure Python V4.1 engine/simulator/API for **The Exit Window**, an async simultaneous-turn economic strategy game about buying timing with liabilities and escaping before diligence catches up.

No UI yet. This repo is the economy probe: deterministic engine, bot harness, tests, and generated balance report.

## Run

```bash
python3 -m unittest discover -s tests
python3 -m exit_window.sim --games 400 --seed 999 --out balance_report.md --snapshots-out balance_snapshots.md
python3 -m exit_window.api --port 8000
```

Python 3.11+ is required. The current implementation has no runtime dependencies outside the standard library.

## Docker

Build and run the API locally:

```bash
docker build -t the-exit-window-api .
docker run --rm -p 8000:8000 the-exit-window-api
```

Or use Compose:

```bash
cp .env.example .env
docker compose up --build
```

Compose binds to localhost by default. For a public server, edit `.env`:

```bash
PUBLIC_BASE_URL=https://your-domain.example
HOST_BIND=0.0.0.0
HOST_PORT=8000
```

Then run:

```bash
docker compose up -d --build
```

Healthcheck:

```bash
curl -s http://localhost:8000/health
```

The API is in-memory. Restarting the container clears active games.

## Local JSON API

The API is standard-library HTTP, not FastAPI, to keep agent experiments dependency-free.

- `GET /health`
- `POST /games`
- `GET /games/{game_id}`
- `GET /games/{game_id}/players/{player_id}`
- `GET /games/{game_id}/players/{player_id}/legal-actions`
- `GET /games/{game_id}/players/{player_id}/legal-actions?include_unavailable=true`
- `POST /games/{game_id}/players/{player_id}/orders`
- `POST /games/{game_id}/resolve`
- `GET /games/{game_id}/history`
- `GET /games/{game_id}/history?compact=true`
- `POST /simulations`

Example:

```bash
curl -s -X POST localhost:8000/games \
  -d '{"player_ids":["a","b"],"seed":7}'

curl -s localhost:8000/games/{game_id}/players/a/legal-actions

curl -s -X POST localhost:8000/games/{game_id}/players/a/orders \
  -d '{"action":"product","posture":"standard"}'
```

Executable smoke flow, with the API server already running:

```bash
python3 - <<'PY'
import json
import urllib.request

BASE = "http://127.0.0.1:8000"

def post(path, payload):
    body = json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=body, method="POST", headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req).read())

def get(path):
    return json.loads(urllib.request.urlopen(BASE + path).read())

created = post("/games", {"player_ids": ["a", "b"], "seed": 7})
game_id = created["game_id"]
print({"created_keys": sorted(created), "players": created["players"]})
print({"first_legal": get(f"/games/{game_id}/players/a/legal-actions?include_unavailable=1")["actions"][0]})
print(post(f"/games/{game_id}/players/a/orders", {"action": "product", "posture": "standard"}))
print(post(f"/games/{game_id}/players/b/orders", {"action": "brand", "posture": "standard"}))
resolved = post(f"/games/{game_id}/resolve", {})
print({"report_keys": sorted(resolved["report"]), "turn": resolved["report"]["turn"]})
print({"history_len": len(get(f"/games/{game_id}/history")["history"])})
PY
```

Expected shape: created payload has `game_id`, `players`, and `public`; legal actions contain `action_id`, cost, `requirements`, `requires`, effect summaries, `stage`, `turns_remaining`, `expected_haircut`, `earliest_legal_turn`, `blocked_by_timing`, raw/effective window scores, `market_maturity`, `expected_game_phase`, `posture_effects`, risk warning, and legality; resolved turns contain `turn`, public/private reports, resolved event, and next warning.

## V4.1 Longform Pacing

Default matches are 16 turns. `term_sheet` is not legal before turn 3. Normal `exit_now` is not legal before turn 8. Frothy emergency exits are not legal before turn 6 and take a 0.55 score penalty.

`term_sheet` starts a buyer process: `exclusive -> diligence -> closeable -> expired`. The stage durations are 2, 2, and 3 turns. `exit_now` needs `buyer_process_stage == "closeable"` plus an `open` or `frothy` exit window.

The public market has maturity gating. Reports expose both `raw_exit_window_score` and `effective_exit_window_score`; early turns apply a drag so hype can create signals before it creates a stable full exit market.

Exit valuation now gets a diligence haircut from operating history, utilization, fundamentals, window patience, process stage, risk, stress, toxic debt, buyer diligence, and prior diligence hits. A term sheet gives access to timing, not a flat score bonus.

## Use The Engine

```python
from exit_window import ExitWindowGame, Order

game = ExitWindowGame(["a", "b"], seed=7)
print([option.to_dict() for option in game.legal_actions("a")])

report = game.play_turn([
    Order("a", "toxic_capital", "discount"),
    Order("b", "product", "standard"),
])

print(report.public)
print(report.private["a"])
```

`legal_actions(player_id)` returns only currently playable options. Use `action_options(player_id, include_unavailable=True)` when an agent wants every action plus illegal reasons. API clients use `/legal-actions?include_unavailable=true`.

## Package Layout

- `exit_window/config.py` - exposed rule knobs for balance sweeps.
- `exit_window/models.py` - JSON-friendly dataclasses for orders, state, reports.
- `exit_window/engine.py` - deterministic simultaneous-turn engine.
- `exit_window/bots.py` - dumb archetype bots.
- `exit_window/sim.py` - rotating 6-player simulation harness and report writer.
- `exit_window/api.py` - local JSON API for agent play.
- `tests/test_engine.py` - required behavior coverage.
- `balance_report.md` - latest 400-game smoke report.
- `balance_snapshots.md` - smaller multi-seed regression snapshots.
- `DECISIONS.md` - formulas, simplifications, and balance notes.

## Bot Archetypes

- `clean_growth`
- `toxic_blitz`
- `patent_sleeper`
- `hoarder_supply_shark`
- `regulator_diligence_shark`
- `lean_operator`
- `price_war_griefer`
- `exit_timer`

The harness samples 6 bots from 8 archetypes each game by deterministic seed, because the engine enforces the 2-6 player rule.

## Current Balance Read

The latest generated report intentionally calls out remaining balance smells. V4.1 hits the longform pacing target, but dumb-bot balance is not solved: clean/regulator are too strong and hoarder/price-war are too weak.
