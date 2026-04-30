# V5.2 Decisions

## V5.2 Due Diligence Repricing

V5.1 fixed the lifecycle and made long games active, but dirty banked offers were still too safe if the dirt already existed at offer time. V5.2 keeps the 64-turn offer ledger and makes final diligence re-underwrite absolute dirt, not just post-offer deltas.

Dirty lock drag:

```text
dirty_drag = min(0.20,
  risk * 0.012
  + toxic_debt * 0.006
  + stress * 0.010
  + default_count * 0.060
)
offer_lock_ratio -= dirty_drag
```

Static dirty-offer clawback:

```text
static_dirty =
  risk_at_offer * 5.0
  + toxic_debt_at_offer * 0.65
  + stress_at_offer * 3.0
  + default_count_at_offer * 40.0
  + scandal_pressure_at_offer * 4.0
  + fake_exposure_at_offer * 8.0

static_dirty *= min(1.0, 0.35 + max(0, buyer_diligence_now - buyer_diligence_at_offer) / 6.0)
static_dirty = min(static_dirty, locked_score * 0.45)
```

Protection:

```text
protection = min(0.35,
  min(0.26, moat * 0.065)
  + min(0.06, process_quality * 0.012)
  + min(0.10, disruption_score * 0.002)
)

final_clawback = (delta_clawback + static_dirty + extra_clawback) * (1 - protection)
```

Successful `diligence_leak` now reprices target banked offers directly:

```text
extra_clawback += 35.0 + target_risk * 4.0 + target_toxic_debt * 0.5
diligence_leak_hits += 1
attacker.diligence_credit += 14.0
```

`diligence_credit` converts into score (`* 16.0`) and offer-lock quality for the regulator path. Moats now also improve offer locks (`+0.020` per moat), add direct score (`+13.0` per moat), and reduce final clawback, giving patent sleeper a real due-diligence identity.

V5.2 verification on the 200-game seed-999 smoke: tests pass; average game length 63.74; 91.5% of games reach turn 64; stabilize share 6.2%; top seed-999 bot is `price_war_griefer` at 24.7%; `toxic_blitz` 18.2%, `exit_timer` 9.4%, `lean_operator` 6.8%, `patent_sleeper` 18.0%, `regulator_diligence_shark` 23.8%, `clean_growth` 19.7%, and `hoarder_supply_shark` 13.5%. Successful leaks: 207. Average toxic static dirty clawback: 28.5. Alternate 200-game seed 4301337 kept the shape: average length 63.67, 89.0% reach turn 64, top bot `regulator_diligence_shark` at 33.1%, no final exits before final phase, and no single event above 40%. Public/private leakage checks pass in unit coverage. Top remaining balance smell: dirty archetypes still default too often, and `toxic_blitz` still stabilizes too much after banking offers. Verdict: V5.2 is ready for a full 60+ turn human/agent live playtest, but not a solved dumb-bot meta.

## V5.1 Agency and Conversion Pass

V5 got the lifecycle right but made too many late turns feel like a repair queue. V5.1 keeps the 64-turn offer ledger and changes conversion texture, not action count.

Operational drift:

```text
stabilize adds operational_drift += 1.0
non-stabilize actions recover drift by 0.35
score penalty = operational_drift * 5.0
haircut drag = min(0.28, operational_drift * 0.022)
three repeated stabilizes can decay brand and public trust
```

Disruption conversion:

```text
disruption_score *= 0.97 each turn
subsidized_dump gain =
  4.0
  + own_market_share * 18.0
  + rival_units * 0.20
score value = disruption_score * 8.0
offer lock bonus = min(0.16, disruption_score * 0.008)
haircut bonus = min(0.14, disruption_score * 0.007)
```

Process quality:

```text
roadshow: process_quality +1
term_sheet: process_quality +1
cap = 6
offer lock bonus = process_quality * 0.012
haircut bonus = process_quality * 0.006
expired closeable process decays process_quality by 1
```

Offer/default clawback is harsher:

```text
clawback =
  risk_delta * 14.0
  + stress_delta * 7.0
  + debt_delta * 1.1
  + default_delta * 85.0
  + scandal_delta * 10.0
  + locked_score * 0.25 * default_delta
```

Hoarder inventory option value is capped at 10.0 in exit scoring. That keeps supply control viable without letting a pile of inputs become an uncapped shadow exit.

V5.1 also makes productive actions cheaper and makes dumb bots treat `stabilize` as a last-resort survival action. This is deliberate: a 64-turn game should be about making moves, not watching bots ice their own offense for thirty turns.

V5.1 verification on the 200-game seed-999 smoke: average game length 64.00; 100.0% of games reach turn 64; median first banked offer turn 27; median first final exit turn 61; stabilize share 10.8%; clean_growth 8.8%; hoarder_supply_shark 7.7%; price_war_griefer 4.8%; exit_timer 33.1%; top bot toxic_blitz 35.1%. Public/private leakage checks pass in unit coverage: public reports expose only drift/disruption bands and offer bands, while exact drift, disruption, process quality, cash, risk, stress, offers, and clawbacks remain private. Cross-seed 4301337 kept the lifecycle shape, but exposed the remaining balance smell harder: exit_timer 39.9% and toxic_blitz 39.0%. Verdict: V5.1 is ready for a 60+ turn human/agent live playtest as an agency/lifecycle patch, but not as solved dumb-bot balance; the next pass should target toxic/exit-timer top-end volatility and patent/regulator under-conversion.

## V5 64-Turn Offer Ledger

V4.1 gates prevented the 4-turn speedrun, but still made the game feel like a delayed sprint. V5 changes the lifecycle: 64 turns, 8 quarters, and `exit_now` before the final phase banks an offer instead of eliminating the player. Final-phase `exit_now` can still end active play.

Offer lock:

```text
lock_ratio = clamp(0.50, 0.98,
  0.68
  + 0.22 * market_maturity
  + 0.05 if frothy
  + 0.05 if buyer_process_stage == closeable
)
locked_score = current_score * lock_ratio
```

Offer clawback:

```text
clawback =
  max(0, risk_delta) * 12.0
  + max(0, stress_delta) * 5.0
  + max(0, debt_delta) * 1.1
  + max(0, default_delta) * 45.0
  + max(0, scandal_delta) * 10.0
```

Progression is longform now. Product, brand, and team gain direct early levels, then require progress points. Patents can stack up to the moat cap and mature after 8 turns. Quarterly reviews add pressure for low cash, stale brand, idle capacity, and high risk. Stabilize has repeat fatigue, so it remains a survival tool but is a bad default plan.

Market cycle:

- seed/positioning: build and read the market
- growth/bubble: first real buyer-offer cycle
- scrutiny: diligence and clawbacks bite
- consolidation/late window: second buyer-process setup
- final exit: final closes can end play

V5 verification on the 200-game seed-999 smoke: average game length 63.80; 90.0% of games reach turn 64; median first banked offer turn 26; median first final exit turn 59; no final exits before final phase; top bot win rates are clean_growth 41.5% and hoarder_supply_shark 39.1%. The old speedrun remains blocked as a game-ending line because pre-final `exit_now` only banks offers.

Top remaining balance smell: stabilize is still 39.2% of actions, price_war_griefer and exit_timer are 0% win-rate bots in this smoke, and clean/hoarder are above the 35% smell line. V5 is ready for a 60+ turn live match as a lifecycle/API test, not as solved balance.

## V4.1 Longform Lifecycle

V4.1 changes pacing, not action count. `max_turns` is now 16 and the target live-match shape is 14-16 turns. Early turns are for positioning, midgame is buyer-process and market manipulation, and late game is diligence/exit timing.

Rules:

- `term_sheet_min_turn = 3`
- `exit_now_min_turn = 8`
- `emergency_exit_min_turn = 6`
- buyer stages are 2 turns exclusive, 2 turns diligence, 3 turns closeable
- raw window score is preserved, but state uses `effective_exit_window_score`
- `effective_exit_window_score = raw_exit_window_score - max(0, 8 - world.turn) * 0.15`
- `roadshow` is more of a timing/narrative tool: it raises sentiment/appetite, adds buyer diligence, and costs real cash
- event selection applies a repeat cooldown penalty so one event type cannot monopolize long games as easily

Missed exits now hurt more. Final scoring at max turn applies `missed_exit_penalty` plus a cash discount, because hoarding cash after missing the market should not beat a closed deal.

V4.1 verification: tests pass; the old `product -> expand -> term_sheet -> exit_now` line still cannot exit before turn 8; seed-999 400-game average length is 15.82 turns; median first exit turn is 14; no exits occurred before turn 8; roadshow share is 4.8%. The patch is ready for a 30-minute live match from a pacing/API standpoint.

Top balance smell: dumb bots still over-reward safe clean/regulator lines. In the seed-999 400-game smoke, `clean_growth` wins 51.6% and `regulator_diligence_shark` wins 47.4%, while `hoarder_supply_shark` and `price_war_griefer` are still functionally dead. Do not call this balance-solved.

## Buyer Process

V4 makes `term_sheet` a process, not a score button:

`none -> exclusive -> diligence -> closeable -> expired`

Stage durations are now 2 turns exclusive, 2 turns diligence, and 3 turns closeable. `term_sheet` starts the process, sets `prepared_exit` for compatibility, and exposes stage/turn metadata through legal actions and reports. `exit_now` requires `buyer_process_stage == "closeable"`, an `open` or `frothy` window, and the V4.1 turn gate. Emergency exits are legal only in `frothy` after turn 6 and take the 0.55 emergency penalty.

## Exit Depth Haircut

The term-sheet flat valuation bonus is gone. Exit score keeps the V3 enterprise stack, then applies:

```text
history_depth = min(1.0, len(units_history) / 10)
traction_depth = min(1.0, avg_units_last_3 / max(1.0, capacity * 0.70))
fundamental_depth = min(1.0, (quality + brand + moat) / 7.0)
window_patience = min(1.0, exit_window_open_turns / 4)
diligence_drag = min(0.35,
  diligence_hits * 0.08
  + risk * 0.025
  + stress * 0.03
  + toxic_debt * 0.005
  + max(0, buyer_diligence - 4.0) * 0.02
)
operating_age_drag = max(0, 8 - len(units_history)) * 0.025
exit_haircut = clamp(0.45, 1.08,
  0.38
  + 0.24 * history_depth
  + 0.20 * traction_depth
  + 0.18 * fundamental_depth
  + 0.10 * window_patience
  + 0.06 * closeable_stage_bonus
  - diligence_drag
  - operating_age_drag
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

## V4.1 Verdict

Rubric status: tests pass; the live mirror regression is fixed; legal-action metadata exposes stage, turns remaining, expected haircut, turn gates, maturity scores, requires, risk warnings, and posture effects; compact history includes orders without private leaks; deterministic runs remain stable. Pacing passes. Balance does not: clean/regulator still dominate dumb-bot smoke, and hoarder/price-war need a V4.2 conversion pass.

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
