# V4 Decisions

## Buyer Process

V4 makes `term_sheet` a process, not a score button:

`none -> exclusive -> diligence -> closeable -> expired`

Stage durations are 1 turn exclusive, 1 turn diligence, and 2 turns closeable. `term_sheet` starts the process, sets `prepared_exit` for compatibility, and exposes stage/turn metadata through legal actions and reports. `exit_now` requires `buyer_process_stage == "closeable"` and an `open` or `frothy` window. Emergency exits are legal only in `frothy` and take the 0.55 emergency penalty.

## Exit Depth Haircut

The term-sheet flat valuation bonus is gone. Exit score keeps the V3 enterprise stack, then applies:

```text
history_depth = min(1.0, len(units_history) / 6)
traction_depth = min(1.0, avg_units_last_3 / max(1.0, capacity * 0.70))
fundamental_depth = min(1.0, (quality + brand + moat) / 7.0)
window_patience = min(1.0, exit_window_open_turns / 3)
diligence_drag = min(0.35,
  diligence_hits * 0.08
  + risk * 0.025
  + stress * 0.03
  + toxic_debt * 0.005
  + max(0, buyer_diligence - 4.0) * 0.02
)
exit_haircut = clamp(0.55, 1.05,
  0.45
  + 0.18 * history_depth
  + 0.20 * traction_depth
  + 0.15 * fundamental_depth
  + 0.12 * window_patience
  + 0.10 * closeable_stage_bonus
  - diligence_drag
)
```

This keeps early exits possible, but thin exits now close at a discount unless the player has operating history, utilization, fundamentals, or patience inside the window.

## Diligence Leak Counterplay

`diligence_leak` now gets a buyer-process bonus against targets in exclusive, diligence, or closeable:

```text
target_dirt =
  risk
  + stress * 0.75
  + toxic_debt / 8
  + fake_exposure * 1.5
  + diligence_hits * 2
  + process_bonus
```

If a leak succeeds against a target in diligence or closeable, the target is pushed back to diligence for at least one turn. Same-turn exits re-check the stage, so a successful leak can actually interrupt a close.

## Regression Fixed

The live mirror line `product -> expand -> term_sheet -> exit_now` no longer produces a full-value 4-turn tie. On turn 3, `exit_now` is illegal because the buyer process is not closeable. When the line eventually reaches closeable, the exit haircut prevents a free full-value close before the game has enough operating depth.

## V4 Verdict

Rubric status: tests pass; the live mirror regression is fixed; legal-action metadata exposes stage, turns remaining, expected haircut, requires, risk warnings, and posture effects; compact history includes orders without private leaks; deterministic runs remain stable. The 400-game seed-999 smoke has no bot above 35%, with regulator/hoarder/timer clustered near the top. Remaining smells: price-war is still underpowered in dumb-bot play, and rate shocks are barely over the event-mix warning line. This patch is ready for another small live match, not a balance victory lap.

## V3 Correction Pass

V3 keeps the dependency-free engine/API shape and focuses on playability knobs:

- `term_sheet` gives timing specialists a short buyer-process lock without becoming a free valuation engine.
- Toxic tempo can spike early through rollups/fake traction/emergency exits, but late scandal, diligence, default, and missed-window penalties bite hard.
- Patents are no longer stackable as clean certainty: standard patent pipeline is capped, more expensive, delayed, and adds IP diligence exposure.
- Hoarding now consumes the action instead of also selling product, so `sell_inputs` is the real conversion path.
- Diligence targeting uses public risk/debt/share signals rather than picking random weak targets.
- Final non-exits take a missed-window haircut, so “valuable but never sold” is not the same as exiting.
- The balance report now flags dominant archetypes, sub-5% archetypes, frothy-window overhang, event concentration, dead/niche actions, high-score-low-win bots, and off-tempo exits.

## Scope

Built the engine/simulator plus a local JSON API. No UI, no persistence, no auth. The deliverable is a deterministic agent-playable economy probe with JSON-serializable state and reports.

## State Model

Players track cash, clean debt, toxic debt, capacity, quality, brand, team, moat, influence, inventory, stress, risk, defaults, exit prep, exit score, delayed moats, hedges, and fake-traction exposure.

World tracks demand, input cost, wages, capital heat, regulatory heat, public trust, market sentiment, investor appetite, scandal pressure, rate environment, buyer diligence, supply pressure, queued macro event, event history, and the exit-window score/state.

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

## Agent Action Metadata

`legal_actions(player_id)` returns the playable action list with:

- `action_id`
- display name
- cost
- requirements
- public/private effect summaries
- valid postures/categories/targets
- risk warning
- legality reason

`action_options(player_id, include_unavailable=True)` adds illegal actions with reasons, so agents can learn the rules without reading source.

## Exit Window

`exit_window_score` is 0-10:

- `<4`: `closed`
- `4-6`: `opening` or `closing`, depending on trend
- `6-9`: `open`
- `9+`: `frothy`

`exit_prepare` is legal while opening/open/frothy, but it does not make a deal closeable. `term_sheet` starts the buyer process. `exit_now` is legal only when the buyer process is closeable and the window is open/frothy, except frothy emergency exits with the 0.55 penalty.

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

Dirty can win by creating a reported-value spike and leaving early. If buyer diligence/scandal pressure catches up first, it gets ugly fast.

## Events

Events are pressure-driven with small seeded jitter for tie-breaking. A queued warning resolves one turn later. V2 makes the window more narrative-driven:

- `rate_shock`: capital heat and debt
- `regulatory_enforcement`: regulatory heat and risk
- `supply_crunch`: input cost and inventory hoarding
- `talent_strike`: wage level and team arms race
- `demand_backlash`: low trust and fake exposure
- `demand_boom`: trust, capital heat, reported growth

Player actions push market variables:

- roadshows raise sentiment/appetite and give private exit forecasts
- fake traction and rollups open the window faster but add scandal pressure
- hoarding raises supply pressure and input costs
- leaks raise buyer diligence and punish dirty targets
- clean product/brand improves trust and reputation more slowly

Hedges mitigate the matching event category once.

## Simplifications

- No negotiations or player-to-player contracts.
- Public/private information exists in reports, but dumb bots inspect engine state.
- Inventory is abstract input stock, not a typed commodity.
- Diligence leak is immediate, not queued as a separate investigation.
- Forced final scoring uses the exit formula with the current window state, then applies a missed-exit haircut at the final bell.
- Balance is intentionally exposed through `GameConfig`, not buried in clever code.
- The API is in-memory only; restarting the process loses games.

## Current Balance Read

The generated report should be treated as a smoke test, not truth from a mountain. If a bot clears roughly 35% wins per appearance, it is a balance smell. That is useful: the engine is built to make those smells visible.

V3 report should be read as a living smoke test. The useful outcome is not perfect balance; it is that the report now exposes:

- win rates by archetype
- exit timing and defaults
- actions by turn
- market state by turn
- loss reasons
- rough action ROI
- dead and niche actions
- red-flag warnings
- multi-seed snapshots

Next tuning pass should watch regulator/patent interaction and whether hoarder/lean need more human-grade heuristics.
