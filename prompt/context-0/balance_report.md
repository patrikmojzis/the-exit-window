# The Exit Window V0 crude balance probe

Games: 500

## Win rates

- toxic_blitz: 0 / 500 = 0.0%; avg score -195.0; default rate 100.0%; avg toxic debt 32.0
- clean_growth: 500 / 500 = 100.0%; avg score 53.0; default rate 0.0%; avg toxic debt 0.0
- lean_operator: 0 / 500 = 0.0%; avg score -67.7; default rate 0.0%; avg toxic debt 30.0
- patent_sleeper: 0 / 500 = 0.0%; avg score -74.3; default rate 100.0%; avg toxic debt 27.0
- hoarder: 0 / 500 = 0.0%; avg score -97.3; default rate 100.0%; avg toxic debt 10.0
- regulator: 0 / 500 = 0.0%; avg score -75.7; default rate 100.0%; avg toxic debt 22.0

## Event frequencies

- demand_backlash: 2500
- rate_shock: 1000
- demand_boom: 500

## Action frequencies by bot

- toxic_blitz (6000): capital_toxic:1000, expand:1000, brand:4000
- clean_growth (6000): expand:1000, product:1500, brand:3500
- lean_operator (6000): brand:1000, product:1000, hedge:500, stabilize:3500
- patent_sleeper (6000): patent:2000, product:500, stabilize:3500
- hoarder (6000): hoard:2000, expand:1000, capital_clean:3000
- regulator (6000): brand:500, leak:1000, lobby:1500, stabilize:3000

## Opening actions

- toxic_blitz: capital_toxic (500)
- clean_growth: expand (500)
- lean_operator: brand (500)
- patent_sleeper: patent (500)
- hoarder: hoard (500)
- regulator: brand (500)

## Immediate interpretation

- This is a toy probe, not proof. It intentionally lacks negotiation and many subtleties.
- If one bot wins >35–40% in a 6-bot table, treat it as a balance smell.
- Compare toxic_blitz, hoarder, and patent_sleeper first; those are most likely to expose degenerate tempo, market-pressure, or delayed-payoff problems.
