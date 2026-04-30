# Playtest Log: playtest_4p_20260431

Seed: `20260431`
Players: `clean`, `toxic`, `hoarder`, `regulator`
Turn count: 5 resolved turns
Winner: `clean` with `122.43`

Method: each role agent received only API JSON: public state, its private state, legal actions with `include_unavailable`, and prior turn reports through the orchestrator. No player agent inspected source, formulas, bot code, or balance reports.

Final scores:
- `clean`: `122.43`
- `regulator`: `98.16`
- `hoarder`: `92.35`
- `toxic`: `86.06`

## Turn 0

Public summary before orders: exit window `closed`, score `3.95`; no warning; all players looked equal with `ok` cash, `low` risk, no buyer process, no reported units.

Orders:
- `clean`: `product`, `standard`. Explanation: product was the clean compounding lane while everyone looked equal and the window was closed.
- `toxic`: `toxic_capital`, `premium`. Explanation: low scandal and diligence made early ugly capital attractive.
- `hoarder`: `hoard`, `standard`. Explanation: `sell_inputs` was illegal until inventory reached 2, so hoarding was the supply-control opener.
- `regulator`: `clean_capital`, `standard`. Explanation: no rival had public dirt yet, so a leak would be blind; clean capital gave dry powder.

Resolve outcome: no event resolved; warning became `rate_shock`; window moved to `opening`, score `4.19`. Hoarder became `stocked`, supply pressure rose to `1.59`, input cost to `1.52`.

Observer note: role identity was strong immediately. Hoarder visibly gave up current sales for inventory.

## Turn 1

Public summary before orders: window `opening`, score `4.19`; warning `rate_shock`; hoarder had stocked inventory, toxic and regulator had cash, clean had product edge.

Orders:
- `clean`: `hedge`, `standard`, category `capital`. Explanation: rate shock was queued, and clean inferred capital hedge was cheap insurance.
- `toxic`: `term_sheet`, `premium`. Explanation: the window was opening and rate shock made a fast prepared exit more urgent.
- `hoarder`: `sell_inputs`, `standard`. Explanation: inventory was high enough, input cost was elevated, and supply pressure made the stockpile monetizable.
- `regulator`: `term_sheet`, `standard`. Explanation: regulator had a clean balance sheet and wanted to race the window before rate shock.

Resolve outcome: `rate_shock` resolved; warning became `demand_boom`; window shut to `closed`, score `3.11`. Toxic and regulator became prepared; hoarder converted inventory into stronger cash; clean stayed unprepared.

Observer note: hedge was understandable but maybe too opaque. The agent guessed `rate_shock -> capital`; the API should say that directly.

## Turn 2

Public summary before orders: window `closed`, score `3.11`; warning `demand_boom`; toxic and regulator had exclusive buyer processes; hoarder had light inventory and strong cash; clean had no buyer process.

Orders:
- `clean`: `expand`, `standard`. Explanation: closed window plus queued demand boom made real capacity the best clean move.
- `toxic`: `fake_traction`, `premium`. Explanation: toxic was prepared but stranded by the closed window, so it tried to force the market back open.
- `hoarder`: `hoard`, `standard`. Explanation: demand boom and supply pressure made another supply-control move attractive.
- `regulator`: `diligence_leak`, `standard`, target `toxic`. Explanation: toxic had exclusive talks, moderate debt, and visible financing signals, so it was the obvious dirty target.

Resolve outcome: `demand_boom` resolved; warning stayed `demand_boom`; window reopened to `opening`, score `5.06`. Toxic spiked to `49.0` reported units and `0.83` market share, but also became `high` risk with 1 visible scandal. Scandal pressure jumped to `2.71`; supply pressure to `3.02`.

Observer note: this was the best counterplay moment. Fake traction worked, but the leak made the escape dirty and visibly dangerous.

## Turn 3

Public summary before orders: window `opening`, score `5.06`; warning `demand_boom`; toxic looked huge but dirty; regulator was prepared and clean; clean and hoarder had no buyer process.

Orders:
- `clean`: `term_sheet`, `standard`. Explanation: clean had real explosive growth and needed exclusivity before the window was stolen.
- `toxic`: `exit_now`, `premium`. Explanation: fake traction created a window, but high risk and a visible scandal made waiting suicidal.
- `hoarder`: `term_sheet`, `standard`. Explanation: hoarding had worked, but sitting on inventory with weak reported units was becoming a trap.
- `regulator`: `exit_now`, `standard`. Explanation: regulator was prepared, toxic was dirty, and the term sheet should be used before expiry.

Resolve outcome: `demand_boom` resolved; warning became `rate_shock`; window stayed `opening`, score `6.00`. Regulator exited for `98.16`; toxic exited for `86.06`. Clean and hoarder became prepared.

Observer note: the regulator did its job. Toxic’s hype converted poorly once scandal and diligence were visible.

## Turn 4

Public summary before orders: window `opening`, score `6.00`; warning `rate_shock`; clean and hoarder were prepared; regulator and toxic were exited.

Orders:
- `clean`: `exit_now`, `standard`. Explanation: clean was prepared, quality-led, debt-light, and rate shock was queued.
- `hoarder`: `exit_now`, `standard`. Explanation: hoarder was prepared, had strong cash and positive profit, and should not wait through rate shock.

Resolve outcome: `rate_shock` resolved; window fell to `closing`, score `4.72`. Clean exited for `122.43`; hoarder exited for `92.35`.

Observer note: clean won; regulator beat toxic; hoarder had a real loop but not enough exit punch.

