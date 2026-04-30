# API Review

API used:
- `POST /games`
- `GET /games/{game_id}`
- `GET /games/{game_id}/players/{player_id}`
- `GET /games/{game_id}/players/{player_id}/legal-actions?include_unavailable=true`
- `POST /games/{game_id}/players/{player_id}/orders`
- `POST /games/{game_id}/resolve`
- `GET /games/{game_id}/history`

Server command used:

```bash
python3 -m exit_window.api --host 127.0.0.1 --port 8000
```

## Smoke Flow Exercised

```bash
curl -s -X POST http://127.0.0.1:8000/games \
  -H 'Content-Type: application/json' \
  -d '{"game_id":"playtest_3p_20260430","seed":20260430,"player_ids":["clean","toxic","timer"]}'

curl -s 'http://127.0.0.1:8000/games/playtest_3p_20260430/players/clean/legal-actions?include_unavailable=true'

curl -s -X POST http://127.0.0.1:8000/games/playtest_3p_20260430/players/clean/orders \
  -H 'Content-Type: application/json' \
  -d '{"action":"product","posture":"standard"}'

curl -s -X POST http://127.0.0.1:8000/games/playtest_3p_20260430/resolve \
  -H 'Content-Type: application/json' \
  -d '{}'
```

The same flow worked for the 4-player game. `include_unavailable=true` worked. `include_unavailable=1` also worked during packet generation.

## Worked Well

- Legal actions are the source of truth. `legal`, `reason`, `requirements`, `cost`, `risk_warning`, `targets`, `categories`, and public/private effect summaries were enough for agents to play.
- Public state was readable: risk bands, buyer process, prepared exit, visible scandals, reported growth, market share, cash bands, and event warnings all influenced decisions.
- Private state added useful exact context without leaking everyone’s formulas.
- Order submission and resolve flow was simple. Validation errors were not hit during the playtest.

## Fields Agents Relied On

- World: `exit_window_state`, `exit_window_score`, `exit_window_trend`, `warning`, `queued_event`, `investor_appetite`, `capital_heat`, `buyer_diligence`, `scandal_pressure`, `input_cost`, `supply_pressure`, `public_trust`.
- Public player: `buyer_process`, `prepared_exit`, `exit_score`, `cash_band`, `debt_band`, `risk_band`, `visible_scandals`, `known_raises`, `reported_growth_signal`, `last_reported_units`, `market_share_estimate`, `inventory_band`, `quality`, `capacity`.
- Private player: exact cash/profit/risk-style fields, `term_sheet_turns`, role-specific exposure fields when present.
- Legal action: `reason`, `requirements`, `targets`, `categories`, `risk_warning`.

## Missing or Too Vague

- Posture consequences. Agents need schema-level help choosing `standard` versus `premium` versus `discount` versus `dump`.
- Hedge category mapping. Warnings should say which hedge category applies.
- Term-sheet expiry and boost details should be explicit enough for agents to time exits without guessing.
- `sell_inputs` should expose expected cash range or current conversion basis.
- Diligence leak should produce a clearer report entry: target, public effect, and whether it found meaningful dirt.
- `/history` should include submitted orders. It currently gives reports, but not the action log needed for replay.

## Endpoint/Doc Mismatches

No hard mismatch found in this playtest. The `include_unavailable=true` query worked through normal query parsing from the client side.

The main ergonomic issue is size: resolve/history reports include repeated full action metadata under private reports. That is useful for agents on a turn, but noisy for logs. Add `?compact=true` or split action metadata out.

## V4 Addendum

V4 fixes the main API timing gaps. Legal actions now expose `stage`, `turns_remaining`, `expected_haircut`, `requires`, `posture_effects`, and clearer `risk_warning` text. `hedge` names the queued event category, `sell_inputs` states its conversion basis, and public/private reports include buyer-process stage without leaking exact private haircut components. `/history?compact=true` now includes submitted orders plus compact public reports for replay.

## V4.1 Addendum

V4.1 adds pacing metadata for agents: `earliest_legal_turn`, `blocked_by_timing`, `raw_exit_window_score`, `effective_exit_window_score`, `market_maturity`, and `expected_game_phase`. Public/private reports also expose market maturity and effective window score, while private reports include the current early-window drag. This makes “why can’t I close yet?” visible without reading engine code.

## V5 Addendum

V5 adds offer-ledger API state. Legal actions now include `offer_preview`, `quarter`, and `turn_in_quarter`. Public reports expose phase/quarter fields, public offer count, offer cooldown, and best-offer band. Private reports expose exact offers, current clawback, best offer score, and progression counters.

The important API semantic change: `exit_now` before `final_phase_start_turn` means “bank a buyer offer and keep playing.” In final phase it can end active turns. Agents can see this through `offer_preview.would_end_player_turns`.

## V5.1 Addendum

V5.1 adds agency/conversion fields without leaking exact private values publicly. Public player rows expose `operational_drift_band` and `disruption_band`; private reports expose exact `operational_drift`, `disruption_score`, `process_quality`, and the relevant haircut/clawback components.

Legal action text now warns that repeated `stabilize` creates drift, `subsidized_dump` creates disruption with backlash risk, and `roadshow` improves process quality. That gives agents a better reason to choose active role actions instead of treating stabilize as a safe pass.

## V5.2 Addendum

V5.2 adds due-diligence repricing fields while preserving public/private boundaries. Public player rows expose `diligence_credit_band`; private reports expose exact `diligence_credit`, offer static dirty clawback, delta clawback, extra leak clawback, and protection reduction.

Legal action text now tells agents that `toxic_capital` hurts offer lock quality, `diligence_leak` can reprice dirty banked offers, and patents/moats reduce clawback. `exit_now.offer_preview` includes the owner's dirty lock drag because legal actions are player-private API calls.
