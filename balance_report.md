# The Exit Window V2 Balance Report

Games: 500
Seed: 42
Players per game: 6, sampled from 8 bot archetypes by deterministic seed.

## Win rate by bot

- clean_growth: 114/387 appearances = 29.5%; avg score 127.7; avg exit turn 8.40; default rate 3.1%
- toxic_blitz: 152/354 appearances = 42.9%; avg score 128.5; avg exit turn 4.11; default rate 3.4%
- patent_sleeper: 38/374 appearances = 10.2%; avg score 115.2; avg exit turn 8.72; default rate 3.2%
- hoarder_supply_shark: 13/378 appearances = 3.4%; avg score 92.3; avg exit turn 9.83; default rate 0.0%
- regulator_diligence_shark: 17/362 appearances = 4.7%; avg score 102.6; avg exit turn 8.23; default rate 3.3%
- lean_operator: 23/393 appearances = 5.9%; avg score 125.8; avg exit turn 4.38; default rate 0.0%
- price_war_griefer: 125/367 appearances = 34.1%; avg score 72.8; avg exit turn 5.09; default rate 34.6%
- exit_timer: 18/385 appearances = 4.7%; avg score 117.4; avg exit turn 3.37; default rate 0.0%

## Event frequencies

- demand_boom: 3909
- demand_backlash: 138
- rate_shock: 127
- regulatory_enforcement: 25

## Action frequencies

- clean_growth (3303): brand:326, clean_capital:36, exit_now:375, exit_prepare:1381, expand:24, product:1161
- toxic_blitz (1548): blitz_expand:48, exit_now:342, exit_prepare:354, rollup_acquisition:354, stabilize:60, toxic_capital:390
- patent_sleeper (3301): accelerated_moat:374, brand:99, clean_capital:130, exit_now:362, exit_prepare:623, patent:374, product:1339
- hoarder_supply_shark (3758): brand:82, exit_now:366, exit_prepare:1770, hoard:1516, sell_inputs:24
- regulator_diligence_shark (3052): clean_capital:36, diligence_leak:398, exit_now:350, exit_prepare:1258, lobby:241, product:500, roadshow:269
- lean_operator (1721): exit_now:393, exit_prepare:393, hedge:18, roadshow:917
- price_war_griefer (1951): brand:12, exit_now:355, exit_prepare:470, fake_traction:367, stabilize:72, subsidized_dump:675
- exit_timer (1296): exit_now:385, exit_prepare:19, fake_traction:385, roadshow:507

## Actions by turn

- turn 1: roadshow:778, product:749, hoard:378, patent:374, subsidized_dump:367, toxic_capital:354
- turn 2: roadshow:721, product:525, fake_traction:498, hoard:378, accelerated_moat:374, rollup_acquisition:354, subsidized_dump:132, hedge:18
- turn 3: exit_prepare:779, product:761, hoard:378, fake_traction:254, exit_now:244, diligence_leak:236, roadshow:193, lobby:82
- turn 4: exit_now:901, exit_prepare:432, product:374, hoard:332, brand:330, subsidized_dump:139, diligence_leak:138, lobby:109
- turn 5: exit_prepare:1001, exit_now:420, product:263, clean_capital:82, brand:41, diligence_leak:12, hoard:12, stabilize:12
- turn 6: exit_prepare:971, product:292, brand:94, exit_now:30, stabilize:24, lobby:12, clean_capital:12
- turn 7: exit_prepare:1212, exit_now:121, clean_capital:12, brand:12, subsidized_dump:12, product:12, expand:12, stabilize:12
- turn 8: exit_prepare:1067, exit_now:145, clean_capital:24, lobby:12, brand:12, stabilize:12, toxic_capital:12
- turn 9: exit_prepare:806, exit_now:261, clean_capital:12, hoard:12, brand:12, product:12, expand:12, stabilize:12
- turn 10: exit_now:806, stabilize:24, clean_capital:24, lobby:12, sell_inputs:12
- turn 11: clean_capital:24, stabilize:24, hoard:19, product:12, lobby:7, brand:3
- turn 12: brand:15, diligence_leak:12, sell_inputs:12, stabilize:12, clean_capital:12, toxic_capital:12, hoard:7, lobby:7

## Opening actions

- lean_operator: roadshow (393)
- clean_growth: product (387)
- exit_timer: roadshow (385)
- hoarder_supply_shark: hoard (378)
- patent_sleeper: patent (374)
- price_war_griefer: subsidized_dump (367)
- regulator_diligence_shark: product (362)
- toxic_blitz: toxic_capital (354)

## Exit window states by turn

- turn 1: closed:158, opening:342
- turn 2: open:305, opening:195
- turn 3: frothy:412, open:88
- turn 4: closing:12, frothy:468, open:20
- turn 5: closed:12, frothy:475, open:13
- turn 6: closed:12, frothy:467
- turn 7: closed:12, frothy:460, open:7
- turn 8: closed:12, frothy:460, open:7
- turn 9: closed:12, closing:7, frothy:354
- turn 10: closed:19, frothy:332
- turn 11: closed:19
- turn 12: closed:19

## Market state by turn

- turn 1: sentiment 6.4, appetite 6.1, trust 5.2, scandal 0.4, rates 3.0, diligence 3.9, supply 1.1
- turn 2: sentiment 9.3, appetite 8.4, trust 5.2, scandal 1.2, rates 3.2, diligence 3.8, supply 2.2
- turn 3: sentiment 9.9, appetite 9.3, trust 5.5, scandal 2.0, rates 3.2, diligence 3.7, supply 3.3
- turn 4: sentiment 10.0, appetite 9.6, trust 5.7, scandal 2.9, rates 3.2, diligence 3.7, supply 4.3
- turn 5: sentiment 9.9, appetite 9.7, trust 5.8, scandal 3.1, rates 3.3, diligence 3.7, supply 4.2
- turn 6: sentiment 9.9, appetite 9.7, trust 6.2, scandal 3.2, rates 3.3, diligence 3.6, supply 4.2
- turn 7: sentiment 9.9, appetite 9.8, trust 6.5, scandal 3.2, rates 3.4, diligence 3.6, supply 4.1
- turn 8: sentiment 9.8, appetite 9.8, trust 6.8, scandal 3.2, rates 3.4, diligence 3.5, supply 4.0
- turn 9: sentiment 9.7, appetite 9.7, trust 6.9, scandal 3.4, rates 3.5, diligence 3.5, supply 4.9
- turn 10: sentiment 9.6, appetite 9.5, trust 7.2, scandal 3.3, rates 3.7, diligence 3.4, supply 4.8
- turn 11: sentiment 1.0, appetite 3.5, trust 0.0, scandal 7.5, rates 4.4, diligence 6.1, supply 6.7
- turn 12: sentiment 0.5, appetite 3.1, trust 0.0, scandal 8.3, rates 4.5, diligence 6.4, supply 7.1

## Toxic debt and risk distributions

- clean_growth: toxic debt avg 0.3, p90 0.0; risk avg 0.0, p90 0.0
- toxic_blitz: toxic debt avg 14.8, p90 14.0; risk avg 2.6, p90 5.6
- patent_sleeper: toxic debt avg 1.4, p90 6.0; risk avg 2.2, p90 3.0
- hoarder_supply_shark: toxic debt avg 0.0, p90 0.0; risk avg 1.8, p90 1.8
- regulator_diligence_shark: toxic debt avg 0.3, p90 0.0; risk avg 0.9, p90 1.2
- lean_operator: toxic debt avg 0.0, p90 0.0; risk avg 0.0, p90 0.0
- price_war_griefer: toxic debt avg 6.1, p90 15.4; risk avg 2.1, p90 3.7
- exit_timer: toxic debt avg 0.0, p90 0.0; risk avg 1.0, p90 1.0

## Suspected dominant strategies

- toxic_blitz: 42.9% win rate, balance smell.
- price_war_griefer: 34.1% win rate, viable.
- clean_growth: 29.5% win rate, viable.

## Why players lost

- clean_growth: default:12, missed_window:3, outscored:258
- toxic_blitz: default:12, outscored:20, penalties:170
- patent_sleeper: default:12, outscored:242, penalties:82
- hoarder_supply_shark: missed_window:7, outscored:358
- regulator_diligence_shark: default:12, missed_window:7, outscored:326
- lean_operator: outscored:370
- price_war_griefer: default:127, outscored:103, penalties:12
- exit_timer: outscored:367

## Rough action ROI

- accelerated_moat: avg final score after use 115.2; uses 374
- blitz_expand: avg final score after use 15.3; uses 48
- brand: avg final score after use 89.5; uses 519
- clean_capital: avg final score after use 25.2; uses 202
- diligence_leak: avg final score after use 92.3; uses 398
- exit_now: avg final score after use 114.1; uses 2928
- exit_prepare: avg final score after use 100.1; uses 6268
- expand: avg final score after use 11.4; uses 24
- fake_traction: avg final score after use 95.6; uses 752
- hedge: avg final score after use 121.1; uses 18
- hire: no uses
- hoard: avg final score after use 90.7; uses 1516
- lobby: avg final score after use 69.9; uses 241
- patent: avg final score after use 115.2; uses 374
- product: avg final score after use 118.8; uses 3000
- roadshow: avg final score after use 119.5; uses 1693
- rollup_acquisition: avg final score after use 128.5; uses 354
- sell_inputs: avg final score after use 43.7; uses 24
- stabilize: avg final score after use -136.8; uses 132
- subsidized_dump: avg final score after use 26.8; uses 675
- toxic_capital: avg final score after use 102.6; uses 390

## Dead actions underused by bots

- hire: 0 uses

## Read

- This is a dumb-bot smoke test, not solved balance.
- The useful question is whether each archetype has a conversion path the engine can express.
- Any bot above 35% of appearances deserves suspicion before celebration.
