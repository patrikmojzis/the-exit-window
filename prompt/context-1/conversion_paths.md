# The Exit Window — Conversion-path design pass

The first simulator was useful because it failed loudly: clean growth dominated because it had the only complete loop.

A strategy game action is only real if it has a conversion path:

`action → intermediate advantage → market effect → exit score / opponent damage`

## Core conversion paths V0 should support

### 1. Clean Growth

`expand/product/brand → more appeal + capacity → units/profit → clean exit score`

Role: baseline honest strategy. Must be viable but not solved.

Counterplay:
- price war can compress margins
- hoarding can raise input cost
- diligence leak mostly fails if clean
- exit window may reward faster or riskier growth more

### 2. Toxic Blitz

`toxic capital → timing move → temporary market share / valuation spike → exit before consequences`

Toxic must buy **timing**, not generic stats.

V0 toxic-enabled moves:
- **Blitz Expand:** pay 8, +4 capacity immediately, +2 risk, +1 stress, +1 regulatory heat.
- **Subsidized Dump:** choose dump + spend 4 cash to count demand appeal as discount/standard while selling at dump price; hurts public trust and rivals' margins.
- **Fake Traction:** pay 3, +reported_units this turn for exit valuation/reporting, +2 risk; if leaked/audited, converts to brand/risk penalty.

Failure mode: if exit window is not near, debt service and diligence should eat you.

### 3. Patent Sleeper

`early cash sacrifice → delayed moat → premium pricing + defensibility → late exit multiple`

V0 support:
- normal patent: pay 5, moat +1 after 2 turns
- accelerated moat: pay 8, moat +1 next turn, +1 risk (IP mess)
- moat should increase premium viability and final score multiplier, not just demand appeal

Counterplay:
- survive early weakness
- leak can reveal dirty accelerated moat
- price war can starve cash before moat matures

### 4. Hoarder / Supply Shark

`hoard inputs → supply crunch / inventory safety → rivals pay more or fail capacity → sell/convert inventory`

Inventory must be more than final-score clutter.

V0 support:
- hoard increases input cost / supply-crunch meter
- inventory avoids input cost during crunch
- optional **Sell Inputs:** sell 2 inventory at current input cost + markup, -public trust if gouging
- over-hoarding adds regulatory heat/risk

Counterplay:
- hedge supply
- lobby/enforcement
- punish hoarder through diligence leak if risk high

### 5. Regulator / Diligence Shark

`observe dirt → leak/lobby → reveal or punish risky leaders → cleaner exit`

V0 support:
- **Diligence Leak(target):** if target risk+stress+toxic band is high, reveal risk band and reduce brand/exit score; if target clean, attacker loses brand/risk.
- **Lobby:** reduce regulatory heat or aim enforcement toward high-risk players.

Important: leak is not a generic attack. It is a truth weapon.

### 6. Lean Operator

`stabilize/hedge → survive shocks → win when others overextend`

V0 support:
- hedge should bind to chosen category, not random
- stabilize should reduce stress and maybe improve cash discipline
- lean needs endgame bonus for no/default low-risk company, otherwise boring but still loses

## Exit Window as the main story engine

The game is called The Exit Window. V0 should make that literal.

Instead of fixed score only after 12 turns, add an **Exit Window meter**:
- capital heat + public trust + demand boom raises exit opportunity
- rate shocks, regulatory enforcement, demand backlash close it
- when open, players may take action `exit_prepare` or `exit_now`
- exiting early locks score but stops future upside
- dirty players can cash out before consequences if timing is right

Simpler V0 alternative:
- fixed 12 turns, but turns 9–12 are "exit diligence" with events more likely and fake traction/leaks matter more.

I prefer the actual window meter. It creates the title fantasy.

## Minimal V0 action list after this pass

Base:
- expand
- product
- brand
- patent
- hire
- stabilize
- hedge(category)
- clean_capital
- toxic_capital

Dirty/timing:
- blitz_expand
- subsidized_dump
- fake_traction
- accelerated_moat
- hoard
- sell_inputs
- diligence_leak
- lobby
- exit_prepare / exit_now if window meter exists

## Design verdict

The interesting game is not “startups with many stats.”

The interesting game is:

> Can you buy timing with liabilities, shape the market around you, and survive the exit diligence story you created?

If every action does not feed that sentence, cut it.
