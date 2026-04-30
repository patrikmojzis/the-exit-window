# Design Review

Verdict: V3 is good enough for a first small human/agent match. Not “balanced and done,” but genuinely agent-playable. The two games produced readable plans, timing pressure, counterplay, and at least one sharp reversal without exposing formulas.

## Scores

- Legibility: 4/5
- Strategic depth: 4/5
- Role identity: 4/5
- Timing tension: 4/5
- Counterplay: 4/5
- Replayability: 3/5
- API ergonomics: 4/5

## What Worked

- Agents could choose plausible actions from legal-action metadata alone.
- The exit window created real timing pressure: term sheets, queued shocks, and prepared exits mattered.
- Toxic was scary but beatable. In the 4-player game, fake traction produced huge public growth, but diligence/scandal penalties knocked toxic below regulator and clean.
- Hoarder finally had a visible loop: `hoard -> sell_inputs -> hoard -> term_sheet -> exit`.
- Regulator found a real target using public signals instead of random harassment.
- Hidden/public separation mattered. The regulator acted on public risk bands and visible scandal, while toxic had private urgency from risk/fake exposure.

## What Did Not Work Yet

- Posture is still too opaque. Agents used `premium` or `standard` by vibe, not because the API explained consequences.
- Hedge worked as metadata, but category mapping is not explicit enough. `rate_shock -> capital` should not require inference.
- Hoarder’s strategy is legible but under-rewarded. It made money and exited cleanly, yet still scored below regulator and clean.
- Term-sheet timing is a little fuzzy. Agents knew it was short-lived, but wanted exact remaining turns and expiry effects.
- History omits submitted orders, so playtest logs require external bookkeeping.

## Role Paths

Clean Growth: has a clear plan. Product plus expand into demand was intuitive and won both games it played.

Toxic Blitz: has a fun plan and a visible cliff. Good now: scary if it times the window, bad if diligence/scandal catches it.

Exit Timer: has the cleanest action chain, but only played one short game. Needs more seeds before declaring the role healthy.

Hoarder: no longer dead, but still needs a stronger endgame conversion.

Regulator: finally has an “aha” path: do not leak blindly, target the dirty leader, exit clean.

## Top 5 V4 Changes

1. Make posture effects explicit in legal action metadata. Add `posture_effects` or `recommended_postures` with concrete tradeoffs.
2. Add event-category mapping to `warning`/`queued_event`, especially for `hedge`. Example: `{ "queued_event": "rate_shock", "hedge_category": "capital" }`.
3. Add exact `term_sheet_turns_remaining`, expiry warning, and expected exit-prep status to public/private state.
4. Give hoarder a stronger endgame: `sell_all_inputs`, monopoly premium, or inventory-backed exit value, with clear risk.
5. Put submitted orders into `/history` and add a compact report mode that omits repeated full legal-action metadata.

## V4 Addendum

The live 2-player mirror failure was `product -> expand -> term_sheet -> exit_now`: both agents could convert a thin clean company into a full-value early tie. V4 fixes that by making `term_sheet` start a staged buyer process and by applying an exit-depth haircut. The new expected outcome is: turn-3 `exit_now` is illegal, closeable exits arrive later, and thin closes are discounted. This makes the next live match more about building value, manipulating narrative, and surviving diligence than simply grabbing the first hot window.

## V4.1 Addendum

V4 fixed the speedrun, but live pacing still felt like a sprint. V4.1 targets a 14-16 turn lifecycle: term sheets are gated until turn 3, full closes until turn 8, buyer stages last 2/2/3 turns, and early market hype is discounted by maturity drag.

The seed-999 400-game smoke now averages 15.82 turns with median first exit on turn 14 and no exits before turn 8. That is good for a 30-minute live match. The balance smell is not gone: clean/regulator dumb bots still dominate, while hoarder and price-war need a focused V4.2 conversion patch.

## V5 Addendum

V5 changes the core live-match shape: pre-final `exit_now` banks buyer offers instead of ending play, and final-phase exits are the only true exits. This supports a 64-turn match because early wins become liabilities to protect, not a reason to stop playing.

The seed-999 200-game smoke now averages 63.80 turns, reaches turn 64 in 90.0% of games, has median first banked offer on turn 26, and has no final exits before the final phase. That is a real lifecycle.

Remaining smells are blunt: stabilize is still 39.2% of actions, clean and hoarder are above the 35% smell line, and price-war/exit-timer are 0% win-rate bots. V5 is ready for a live lifecycle playtest, not a balance victory lap.

## V5.1 Addendum

V5.1 is the “make the 64 turns active” pass. Repeated stabilize now creates operational drift, price-war dumping builds disruption that can convert into offers, and roadshow/term-sheet timing builds process quality.

Live play should now watch three things: whether players avoid stale stabilize loops, whether price-war can tell a believable disruption story before defaults claw it back, and whether banked offers create memorable “protect the deal” decisions instead of just a hidden score stash.

## V5.2 Addendum

V5.2 is the due-diligence counterplay pass. Dirty banked offers now face static repricing even if the dirt existed before the offer, successful regulator leaks can directly damage banked offers, and patents/moats protect offer value.

Seed-999 smoke now lands in a playable band: 63.74 average turns, 91.5% of games reach turn 64, no bot above 35%, and every core archetype is nonzero. Cross-seed 4301337 also stayed under the top-end cap. The remaining smell is not lifecycle; it is high default rates for dirty/regulator/price-war lines.

Live play should watch four things: whether dirty players feel pressure to clean up after banking offers, whether regulators can identify meaningful public targets, whether patent sleeper feels defensible rather than merely slow, and whether price-war creates disruption stories without defaulting into slapstick.
