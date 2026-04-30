# The Exit Window V1 Balance Report

Games: 500
Seed: 42
Players per game: 6, rotating through 8 bot archetypes.

## Win rate by bot

- clean_growth: 188/374 appearances = 50.3%; avg score 114.7; avg exit turn 6.25; default rate 0.0%
- toxic_blitz: 97/374 appearances = 25.9%; avg score 97.2; avg exit turn 4.00; default rate 0.0%
- patent_sleeper: 153/375 appearances = 40.8%; avg score 108.7; avg exit turn 7.00; default rate 0.0%
- hoarder_supply_shark: 0/376 appearances = 0.0%; avg score 67.1; avg exit turn 8.00; default rate 0.0%
- regulator_diligence_shark: 0/376 appearances = 0.0%; avg score 65.1; avg exit turn 6.67; default rate 42.8%
- lean_operator: 62/376 appearances = 16.5%; avg score 79.5; avg exit turn 6.34; default rate 16.8%
- price_war_griefer: 0/375 appearances = 0.0%; avg score -42.4; avg exit turn 9.00; default rate 66.9%
- exit_timer: 0/374 appearances = 0.0%; avg score 85.7; avg exit turn 4.00; default rate 16.8%

## Event frequencies

- demand_backlash: 1479
- regulatory_enforcement: 375
- rate_shock: 341
- demand_boom: 249

## Action frequencies

- clean_growth (3057): brand:624, clean_capital:124, exit_now:249, exit_prepare:374, expand:375, hire:189, product:1122
- toxic_blitz (1496): blitz_expand:374, exit_now:374, fake_traction:374, toxic_capital:374
- patent_sleeper (3565): accelerated_moat:375, brand:188, clean_capital:63, exit_now:187, hire:689, patent:375, product:1688
- hoarder_supply_shark (4012): brand:180, clean_capital:90, exit_now:125, exit_prepare:500, hoard:2641, sell_inputs:476
- regulator_diligence_shark (3515): brand:503, clean_capital:196, diligence_leak:627, exit_now:187, exit_prepare:375, lobby:875, product:752
- lean_operator (3453): clean_capital:63, exit_now:187, exit_prepare:313, hedge:1573, product:1254, stabilize:63
- price_war_griefer (4128): brand:340, exit_now:249, exit_prepare:496, fake_traction:249, stabilize:1166, subsidized_dump:1000, toxic_capital:628
- exit_timer (2504): brand:1190, clean_capital:252, exit_now:248, exit_prepare:62, fake_traction:248, product:504

## Opening actions

- hoarder_supply_shark: hoard (376)
- regulator_diligence_shark: product (376)
- lean_operator: product (376)
- patent_sleeper: patent (375)
- price_war_griefer: subsidized_dump (375)
- clean_growth: product (374)
- toxic_blitz: toxic_capital (374)
- exit_timer: brand (374)

## Exit window states by turn

- turn 1: closed:375, opening:125
- turn 2: closed:126, opening:374
- turn 3: closed:126, open:374
- turn 4: closed:126, open:374
- turn 5: closed:126, closing:125, open:249
- turn 6: closed:126, closing:125, frothy:63, open:186
- turn 7: closed:251, frothy:125, open:124
- turn 8: closed:251, frothy:249
- turn 9: closed:251, frothy:124
- turn 10: closed:251
- turn 11: closed:251
- turn 12: closed:251

## Toxic debt and risk distributions

- clean_growth: toxic debt avg 0.0, p90 0.0; risk avg 0.0, p90 0.0
- toxic_blitz: toxic debt avg 10.0, p90 10.0; risk avg 5.2, p90 5.7
- patent_sleeper: toxic debt avg 0.3, p90 0.0; risk avg 1.0, p90 1.0
- hoarder_supply_shark: toxic debt avg 0.0, p90 0.0; risk avg 3.2, p90 4.1
- regulator_diligence_shark: toxic debt avg 3.5, p90 9.8; risk avg 0.4, p90 1.4
- lean_operator: toxic debt avg 3.6, p90 13.0; risk avg 0.2, p90 0.5
- price_war_griefer: toxic debt avg 17.2, p90 37.4; risk avg 3.1, p90 6.2
- exit_timer: toxic debt avg 1.5, p90 5.9; risk avg 0.7, p90 1.0

## Suspected dominant strategies

- clean_growth: 50.3% win rate, balance smell.
- patent_sleeper: 40.8% win rate, balance smell.
- toxic_blitz: 25.9% win rate, viable.

## Dead actions underused by bots

- None under the 2%-of-games threshold.

## Read

- This is a dumb-bot smoke test, not solved balance.
- The useful question is whether each archetype has a conversion path the engine can express.
- Any bot above 35% of appearances deserves suspicion before celebration.
