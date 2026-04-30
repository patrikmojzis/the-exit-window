# The Exit Window

Pure Python V5.2 engine/simulator/API for **The Exit Window**, an async simultaneous-turn economic strategy game about building value, banking buyer offers, surviving clawbacks, and closing in the final market cycle.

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

Expected shape: created payload has `game_id`, `players`, and `public`; legal actions contain `action_id`, cost, `requirements`, `requires`, effect summaries, `stage`, `turns_remaining`, `expected_haircut`, `earliest_legal_turn`, `blocked_by_timing`, raw/effective window scores, `market_maturity`, `expected_game_phase`, `quarter`, `turn_in_quarter`, `offer_preview`, `posture_effects`, risk warning, and legality; resolved turns contain `turn`, public/private reports, resolved event, and next warning.

## V5.2 Due Diligence Repricing

V5.2 keeps the 64-turn offer ledger but makes dirty banked offers less safe. Buyer diligence now re-underwrites absolute dirt that existed at offer time: risk, toxic debt, stress, defaults, scandal pressure, and fake exposure can all create static clawback.

Dirty companies also get a lower offer lock ratio. `toxic_capital` can still buy tempo, but toxic debt and risk now reduce offer quality before the offer is even banked.

Successful `diligence_leak` can add extra clawback to a target's banked offers and grants private `diligence_credit` to the attacker. Moats from patents reduce offer clawback and improve offer lock quality, so patent sleeper has a clearer diligence-defense identity.

Public reports expose only `diligence_credit_band`, offer bands, drift bands, and disruption bands. Private reports expose exact offer clawback components, static dirty clawback, extra leak clawback, protection reductions, and diligence credit.

## V5.1 Agency And Conversion

V5.1 keeps the 64-turn offer ledger but makes passive repair play worse. Repeated `stabilize` adds private `operational_drift`, reduces exit quality, and can decay brand/public trust. Non-stabilize actions slowly recover drift.

`subsidized_dump` now builds private `disruption_score`: price-war players can convert a disruption narrative into score, offer-lock, and exit-haircut bonuses, but overuse still creates regulatory/risk backlash.

`roadshow` and `term_sheet` build private `process_quality`, improving offer lock and exit haircut. That gives `exit_timer` a real conversion path instead of just waiting for the window.

Post-offer defaults now claw back banked offers harder, including a hard default haircut. Hoarder inventory still has option value, but the exit-score contribution is capped so warehouse value cannot quietly dominate the ledger.

Public reports expose only bands for drift/disruption. Private reports expose exact `operational_drift`, `disruption_score`, `process_quality`, exact offers, clawbacks, and haircut components.

## V5 64-Turn Offer Ledger

Default matches are 64 turns across 8 quarters. Most games run to the final phase; `exit_now` before turn 56 banks a buyer offer instead of eliminating the player. Players keep operating, and later debt, risk, defaults, stress, and scandal pressure can claw back banked offers.

`term_sheet` starts a buyer process: `exclusive -> diligence -> closeable -> expired`. The stage durations are 4, 4, and 4 turns. Pre-final `exit_now` needs `buyer_process_stage == "closeable"` plus an `open` or `frothy` window and records an offer. Final-phase `exit_now` can end the player's active game.

Reports expose quarter, turn-in-quarter, phase, raw/effective window score, market maturity, public offer bands, and private exact offer/clawback details. Legal actions include `offer_preview`, `quarter`, `turn_in_quarter`, `earliest_legal_turn`, `blocked_by_timing`, and `expected_game_phase`.

V5 also slows longform progression: product, brand, and team improvements use progress tracks after early levels; patents take longer but can stack; quarterly reviews decay neglected brands and punish idle capacity; repeated stabilize is fatigued.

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

The latest generated report intentionally calls out remaining balance smells. V5.1 preserves the 64-turn lifecycle and materially reduces stabilize spam. Balance is still a smoke test, not truth from the mountaintop; trust the red flags in `balance_report.md` more than any single headline number.
