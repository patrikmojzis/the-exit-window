# Playtest Log: playtest_3p_20260430

Seed: `20260430`
Players: `clean`, `toxic`, `timer`
Turn count: 4 resolved turns
Winner: `clean` with `183.31`

Method: each role agent received only API JSON: public state, its private state, legal actions with `include_unavailable`, and prior turn reports through the orchestrator. No player agent inspected source, formulas, bot code, or balance reports.

Final scores:
- `clean`: `183.31`
- `timer`: `127.51`
- `toxic`: `121.72`

## Turn 0

Public summary before orders: exit window `closed`, score `3.95`; no warning; all players looked equal with `ok` cash, `low` risk, no buyer process, no reported units.

Orders:
- `clean`: `product`, `standard`. Explanation: the window was closed, cash was enough to invest, and real product compounding looked better than early exit prep.
- `toxic`: `toxic_capital`, `premium`. Explanation: diligence and scandal pressure were quiet, so ugly capital could buy tempo before the exit window moved.
- `timer`: `roadshow`, `premium`. Explanation: the window was closed and the timer needed a forecast before spending on exit execution.

Resolve outcome: no event resolved; warning became `demand_boom`; window moved to `opening`, score `4.28`. Clean gained quality; toxic gained cash/debt; timer gained influence.

Observer note: readable opening split. Each role found a different first move from the same JSON.

## Turn 1

Public summary before orders: window `opening`, score `4.28`; warning `demand_boom`; toxic had `some` known raises and moderate debt; clean had better product.

Orders:
- `clean`: `expand`, `standard`. Explanation: demand boom was queued, input costs were low, and clean had enough cash to turn demand into real units.
- `toxic`: `term_sheet`, `premium`. Explanation: the window was opening and scandal pressure was still tiny, so toxic wanted prepared exit status before debt became a problem.
- `timer`: `term_sheet`, `premium`. Explanation: forecast/window state said opening soon, so timer locked exclusivity before the crowd.

Resolve outcome: `demand_boom` resolved; warning became `rate_shock`; window moved to `open`, score `6.09`. Clean reached `6.0` units and `0.43` share; toxic and timer became prepared with exclusive buyer talks.

Observer note: this was the first timing fork: fundamentals versus prepared exit.

## Turn 2

Public summary before orders: window `open`, score `6.09`; warning `rate_shock`; clean had explosive real growth but no buyer process; toxic and timer had exclusive processes.

Orders:
- `clean`: `term_sheet`, `standard`. Explanation: clean had the strongest fundamentals, but rivals were already in buyer processes, so preparation was worth the cost.
- `toxic`: `exit_now`, `premium`. Explanation: open window, active term sheet, low scandal pressure, and queued rate shock made this the moment to leave.
- `timer`: `exit_now`, `premium`. Explanation: timer was prepared, the window was open, and rate shock threatened the window next turn.

Resolve outcome: `rate_shock` resolved; warning became `demand_boom`; window fell to `closing`, score `5.45`. Timer exited for `127.51`; toxic exited for `121.72`; clean became prepared.

Observer note: timer beat toxic despite weaker fundamentals because its clean prepared exit was better. Toxic was scary but not dominant here.

## Turn 3

Public summary before orders: window `closing`, score `5.45`; warning `demand_boom`; only clean remained active, prepared, and in exclusive talks.

Orders:
- `clean`: `exit_now`, `standard`. Explanation: clean was prepared, debt-light, had better quality and units than exited rivals, and the window was already closing.

Resolve outcome: `demand_boom` resolved; window rose to `open`, score `6.62`. Clean exited for `183.31`.

Observer note: clean’s one-turn delay paid off in this seed. The choice was legible and not formula-driven from the agent view.

