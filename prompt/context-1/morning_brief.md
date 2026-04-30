# Morning brief — The Exit Window rabbit hole

Short version: the concept got sharper overnight. The game should not be “startup spreadsheet with many stats.” It should be about **buying timing with liabilities** and trying to survive the diligence story you created.

## What I built

Files:
- `simulator.py` — crude deterministic Python balance probe.
- `balance_report.md` — 500-game toy simulation report.
- `simulator_param.py` / `sweep.py` / `toxic_sweep.md` — toxic-capital parameter sweep.
- `conversion_paths.md` — the actually useful design pass.
- `coding_agent_v1_prompt.md` — cleaned-up prompt for a coding agent to build real V1 engine/simulator.
- `overnight_notes.md` — running notes.

## What failed usefully

The toy simulator had six dumb bots:
- clean growth
- toxic blitz
- lean operator
- patent sleeper
- hoarder
- regulator

Clean growth won **500/500**.

Then I swept 108 toxic-capital parameter sets × 200 games. Toxic still won **0%**.

This does **not** mean clean growth wins the real game. It means the toy economy gave clean growth the only complete conversion path:

`cash → capacity/product/brand → demand/profit → exit score`

Toxic had only:

`debt → cash → generic actions → debt/stress/default penalty`

That is not a strategy. That is a self-own with extra steps.

## Main design fix

Every viable strategy needs a conversion path:

`action → intermediate advantage → market effect → exit score / opponent damage`

V1 should support these paths:

1. **Clean Growth** — honest baseline.
2. **Toxic Blitz** — debt buys timing: blitz expansion, subsidized dumping, fake traction, exit before consequences.
3. **Patent Sleeper** — early sacrifice into moat/premium/late exit multiple.
4. **Hoarder / Supply Shark** — inventory manipulation, supply crunch, selling inputs, starving over-expanded rivals.
5. **Regulator / Diligence Shark** — truth weapon: leak dirty leaders, backfires against clean targets.
6. **Lean Operator** — hedge/stabilize, win when others overextend.

## Strongest design change

Make **The Exit Window** literal.

Add an exit-window meter:
- capital heat + trust + demand boom opens the window
- rate shocks + regulation + backlash close it
- players can `exit_prepare` and `exit_now`
- dirty players can win by exiting before consequences, but not reliably

This gives the game its story engine.

## Best next move

Hand `coding_agent_v1_prompt.md` to a coding agent and ask for:
- pure Python engine
- legal actions endpoint/function
- config-driven rules
- bots
- 500-game balance report
- tests

No UI until the economy has multiple viable strategies.
