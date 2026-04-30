# Decisions

## Scope

Built the engine/simulator only. No UI, no persistence, no network layer. The deliverable is a deterministic economy probe with JSON-serializable state and reports.

## State Model

Players track cash, clean debt, toxic debt, capacity, quality, brand, team, moat, influence, inventory, stress, risk, defaults, exit prep, exit score, delayed moats, hedges, and fake-traction exposure.

World tracks demand, input cost, wages, capital heat, regulatory heat, public trust, queued macro event, event history, and the exit-window score/state.

## Turn Resolution

Orders are validated for all active players before mutation. Missing active-player orders default to `stabilize`.

Resolution follows the prompt:

1. validate hidden simultaneous orders
2. mature delayed moats and fake exposure
3. apply non-market action effects
4. resolve queued event
5. allocate demand
6. compute reported units separately from real units
7. apply revenue, costs, debt service, stress, defaults
8. update pressure meters
9. update exit window
10. resolve exits
11. emit public/private reports

## Exit Window

`exit_window_score` is 0-10:

- `<4`: `closed`
- `4-6`: `opening` or `closing`, depending on trend
- `6-9`: `open`
- `9+`: `frothy`

`exit_prepare` is legal while opening/open/frothy. `exit_now` is legal if prepared and not closed. Emergency unprepared exits are allowed in open/frothy with a score haircut.

## Scoring

Exit score values:

- real recent traction
- reported recent traction, discounted by risk and diligence hits
- cash
- capacity, quality, brand, team, moat, influence
- low-risk/no-default survivor bonus
- window multiplier
- moat multiplier

It penalizes:

- clean debt
- toxic debt harder
- risk
- stress
- defaults
- diligence hits

Dirty can win by creating a reported-value spike and leaving early. If a regulator catches it first, it gets ugly fast.

## Events

Events are pressure-driven with small seeded jitter for tie-breaking. A queued warning resolves one turn later.

- `rate_shock`: capital heat and debt
- `regulatory_enforcement`: regulatory heat and risk
- `supply_crunch`: input cost and inventory hoarding
- `talent_strike`: wage level and team arms race
- `demand_backlash`: low trust and fake exposure
- `demand_boom`: trust, capital heat, reported growth

Hedges mitigate the matching event category once.

## Simplifications

- No negotiations or player-to-player contracts.
- Public/private information exists in reports, but dumb bots inspect engine state.
- Inventory is abstract input stock, not a typed commodity.
- Diligence leak is immediate, not queued as a separate investigation.
- Forced final scoring uses the same score formula as exits, with the current window state.
- Balance is intentionally exposed through `GameConfig`, not buried in clever code.

## Current Balance Read

The generated report should be treated as a smoke test, not truth from a mountain. If a bot clears roughly 35% wins per appearance, it is a balance smell. That is useful: the engine is built to make those smells visible.

Latest report:

- `clean_growth`: strong baseline, probably over-rewarded.
- `patent_sleeper`: strong delayed-payoff strategy, also above smell line.
- `toxic_blitz`: viable timing strategy.
- `lean_operator`: occasionally wins, but too passive.
- `hoarder_supply_shark`, `regulator_diligence_shark`, and `price_war_griefer`: mechanically represented, but underpowered or too self-damaging.

Next tuning pass should not just inflate weak scores. Give hoarding, regulation, and price-war play sharper opponent-damage conversion paths.
