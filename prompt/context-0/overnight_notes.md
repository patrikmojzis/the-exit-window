# The Exit Window — overnight V0 simulator notes

I started the simulator pass immediately instead of waiting for the scheduled 01:30 wake.

## Artifact

- `simulator.py` — intentionally crude pure-Python deterministic balance probe.
- `balance_report.md` — output of 500 games using six dumb archetype bots.

This is **not** a faithful implementation. It is a cheap smoke test to expose obvious brokenness and clarify what a real coding agent should build.

## Result of first crude run

Six bots:
- `toxic_blitz`
- `clean_growth`
- `lean_operator`
- `patent_sleeper`
- `hoarder`
- `regulator`

Result: `clean_growth` won 500/500 games.

Interpretation: do **not** conclude that clean growth is necessarily dominant in the real design. The toy model is too simple and the bots are too rigid. But this still reveals useful design pressure:

1. **Clean expansion + product + brand is the baseline to beat.**  
   If the game cannot make debt, hoarding, patents, regulation, or leaks occasionally outperform boring clean growth, the interesting systems are decorative.

2. **Toxic debt in the current scoring shape is probably not “too good”; it may be too punished.**  
   My earlier intuition was “toxic may dominate early.” In this crude model it faceplants: rate shocks + debt service + stress/default + exit penalty are brutal. The real balance question is not “is toxic always OP?” but “is toxic a sharp situational tempo tool?”

3. **Patent sleeper needs either better survivability or clearer upside.**  
   Delayed moats are fun, but spending early cash on delayed payoff can lead to emergency debt/default before the payoff matters.

4. **Hoarding creates market pressure but needs a concrete conversion path to victory.**  
   Inventory alone scored weakly. Hoarder must either sell scarce inputs via contracts, survive supply crunches materially better, or weaponize scarcity against over-expanded rivals.

5. **Regulator/leak bot is only good if target dirt matters.**  
   Leak as implemented is weak. The better mechanic remains Diligence Leak: strong against dirty/risky firms, backfires against clean firms, and changes public information.

## Design implications for V0 spec

A real V0 should include simulation before UI, but also needs richer bot policies:

- Opportunistic toxic bot, not fixed T1/T2 toxic.
- Hoarder bot that sells inventory or times supply crunch.
- Patent bot that uses clean capital/stabilize intelligently.
- Regulator bot that targets high-risk/high-debt leaders and avoids wasting leaks.
- Price-war bot to test whether dumping can grief the table.

## Immediate rule knobs to expose in engine config

- toxic cash gained
- toxic debt added
- toxic risk added
- debt service formula
- stress threshold/default threshold
- rate shock threshold
- final score penalties for clean debt/toxic debt/risk/stress/default
- moat value in traction
- inventory value in final score
- supply crunch severity
- demand allocation multipliers for dump/discount/standard/premium

## Next best coding-agent instruction

Do not hardcode “the rules.” Build a small config-driven engine and a simulation harness so these knobs can be swept. The first serious deliverable is a balance table, not gameplay polish.

## 00:38 heartbeat addendum — conversion paths, not penalty tuning

I ran a toxic-capital parameter sweep (`sweep.py`, output `toxic_sweep.md`): 108 scenarios × 200 games varying toxic cash, toxic debt, toxic score multiplier, and risk penalty.

Toxic blitz still won 0% in every scenario. That is useful: the first problem is not numeric penalty tuning. It is that the toy model gives clean growth a complete conversion path and toxic debt no uniquely good thing to buy.

Clean growth path:

`cash → capacity/product/brand → demand/profit → exit score`

Toxic path in the toy model:

`toxic debt → cash → same generic actions as everyone else → debt service/stress/default/exit penalty`

That will almost always be wrong. Toxic needs access to or acceleration of specific high-tempo moves that clean capital cannot easily do.

Candidate toxic/debt-enabled moves for the real V0:

1. **Blitz Expansion**
   - bigger/faster capacity jump than normal expand
   - raises risk/stress/public-trust pressure
   - valuable only if demand window is open soon

2. **Channel Stuffing / Fake Traction**
   - temporarily boosts reported demand/valuation
   - weakens due diligence if leaked/audited
   - creates a beautiful “exit before truth catches up” story

3. **Subsidized Dumping**
   - uses cash to sell below cost and steal share
   - damages public trust/regulatory heat
   - can force clean players into margin pain

4. **Poach / Talent Raid**
   - immediate team/product bump or rival team damage
   - high wage pressure / risk
   - makes capital heat interact with talent market

5. **Accelerated Moat**
   - pay more to shorten patent/moat delay
   - dirty version risks lawsuit/diligence leak
   - gives patent sleeper a tempo variant

6. **Exit Window Manipulation**
   - spend capital to start/extend/shape exit window
   - could make toxic timing genuinely scary

The important design sentence: **Debt is interesting only if it buys timing, not stats.**
