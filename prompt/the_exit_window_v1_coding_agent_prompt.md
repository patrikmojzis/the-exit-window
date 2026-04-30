# Coding-agent prompt — The Exit Window V1 engine/simulator

Build a pure Python deterministic engine/simulator for **The Exit Window**, an asynchronous simultaneous-turn economic strategy game. Do **not** build UI yet.

## Product thesis

This is not “startups with many stats.” The core fantasy is:

> Can you buy timing with liabilities, shape the market around you, and survive the exit diligence story you created?

Every action must have a conversion path:

`action → intermediate advantage → market effect → exit score / opponent damage`

## Hard requirements

- Python 3.11+
- deterministic seedable RNG
- simple package or scripts, no heavyweight framework
- typed dataclasses or Pydantic models
- JSON-serializable state/reports/orders
- `legal_actions(player_id)` is mandatory
- simultaneous hidden orders
- 2–6 players
- default 12 turns unless players exit early
- simulation harness with dumb bots and balance report

## Core state

Player public-ish state:
- cash, clean_debt, toxic_debt
- capacity, quality, brand, team, moat, influence
- inventory
- stress, risk
- default_count
- exited: bool
- exit_score: optional number

World state:
- turn
- demand_base
- input_cost
- wage_level
- capital_heat
- regulatory_heat
- public_trust
- exit_window meter/state: closed / opening / open / closing
- queued_event warning
- event history

## Turn order

1. Receive orders from all non-exited players.
2. Validate against `legal_actions`.
3. Mature delayed effects: patents/moats, investigations, fake traction decay.
4. Apply non-market action costs/effects.
5. Resolve queued macro event.
6. Allocate demand and compute real units sold.
7. Compute reported units / fake traction separately from real units.
8. Apply revenue, COGS, wages, debt service, stress/defaults.
9. Update world pressure meters.
10. Update exit window meter.
11. Resolve exit actions.
12. Emit public and private reports.

## Price postures

- dump: low price, high demand appeal, hurts brand/public trust
- discount: moderate volume, lower margin
- standard: baseline
- premium: lower volume unless quality+brand+moat supports it; can improve brand if successful

## Actions V1

Base actions:
- `expand`: normal capacity growth
- `product`: quality +1
- `brand`: brand +1
- `patent`: pay now, moat +1 after delay
- `hire`: team +1, raises wage pressure
- `stabilize`: cash discipline; reduce stress
- `hedge(category)`: category = capital/supply/regulation/talent/demand
- `clean_capital`: safer debt/cash
- `toxic_capital`: faster cash, risk/debt/stress exposure

Dirty/timing actions:
- `blitz_expand`: bigger immediate capacity jump; requires cash, adds risk/stress/reg heat
- `subsidized_dump`: only legal with dump/discount posture; spend cash to boost demand appeal while compressing margins and public trust
- `fake_traction`: boosts reported units/valuation this turn; adds risk; vulnerable to diligence leak/audit
- `accelerated_moat`: faster moat, more expensive, adds risk
- `hoard`: buy inventory, raise supply pressure/reg heat
- `sell_inputs`: sell inventory at markup, helps hoarder conversion path
- `diligence_leak(target)`: punishes/reveals dirty high-risk target; backfires against clean target
- `lobby`: lower/redirect regulatory pressure
- `exit_prepare`: prepare to exit while window is opening/open
- `exit_now`: lock exit score if legal

## Exit window

Make the title literal.

World has `exit_window_score` 0–10.

Increases with:
- capital_heat
- public_trust
- demand_boom
- high total reported growth

Decreases with:
- rate_shock
- regulatory_enforcement
- demand_backlash
- public_trust collapse
- many defaults

States:
- 0–3 closed
- 4–5 opening
- 6–8 open
- 9–10 frothy/open but high crash risk

Legal exits:
- `exit_prepare` legal when opening/open/frothy
- `exit_now` legal if prepared and window not closed
- unprepared emergency exit possible with penalty when frothy/open, optional

Exit score should use:
- real traction
- reported traction, discounted by risk/diligence
- cash
- capacity/product/brand/team/moat
- clean debt penalty
- toxic debt harsher penalty
- risk/stress/default penalty
- moat/premium multiplier
- window multiplier

Dirty strategies should be able to win by exiting before audits bite, but not reliably.

## Events

Events are pressure-driven, not pure random. Queue warnings one turn before resolution.

- rate_shock: high capital heat/debt
- regulatory_enforcement: high regulatory heat/risk
- supply_crunch: high input cost/hoarding
- talent_strike: high wage pressure/team arms race
- demand_backlash: low public trust/fake traction/dumping
- demand_boom: high trust/capital heat/demand

Hedges mitigate selected event category.

## Reports

Public report:
- public stats
- public debt
- broad bands for cash/stress/risk/inventory, not exact
- market news/events/warnings
- exits/valuations

Private report:
- exact player state
- exact cash/stress/risk/inventory
- legal actions
- last turn financials
- known/rumored info

## Bots for simulation

Implement at least:
- clean_growth
- toxic_blitz opportunistic, not hardcoded T1/T2
- patent_sleeper
- hoarder_supply_shark
- regulator_diligence_shark
- lean_operator
- price_war_griefer
- exit_timer: tries to cash out early

## Simulation report

Run at least 500 games and generate `balance_report.md` with:
- win rate by bot
- average exit turn
- average final/exit score
- default rate
- action frequencies
- opening actions
- event frequencies
- exit window states by turn
- toxic debt/risk distributions
- suspected dominant strategies
- dead actions underused by bots

## Tests

Add tests for:
- legal action validation
- simultaneous order handling
- demand allocation
- event queueing
- debt service / stress / default
- diligence leak backfire vs dirty target success
- exit_prepare / exit_now legality
- deterministic seed reproducibility

## Deliverables

- source files
- tests
- README with run commands
- generated `balance_report.md`
- `DECISIONS.md` documenting simplifications and formulas

## Important instruction

Do not tune by vibes. Expose key rule knobs in config so sweeps can test:
- toxic cash/debt/risk
- debt service
- stress/default thresholds
- event thresholds
- exit window thresholds
- fake traction valuation/risk
- diligence leak severity
- moat multiplier
- hoard/supply-crunch severity
- price posture multipliers

First goal is not “fun UI.” First goal is discovering whether the economy has multiple viable conversion paths.
