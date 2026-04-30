# The Exit Window V4 Balance Report

Games: 400
Seed: 999
Players per game: 6, sampled from 8 bot archetypes by deterministic seed.
Average game length: 9.90 turns.

## V3 baseline for comparison

- clean_growth: 29.4%
- price_war_griefer: 22.2%
- patent_sleeper: 21.0%
- regulator_diligence_shark: 16.2%
- toxic_blitz: 13.8%
- exit_timer: 12.3%
- hoarder_supply_shark: 11.0%
- lean_operator: 8.4%

## Win rate by bot

- clean_growth: 24/289 appearances = 8.3%; avg score 79.7; avg exit turn 6.30; default rate 0.0%
- toxic_blitz: 27/305 appearances = 8.9%; avg score 42.8; avg exit turn 6.67; default rate 0.0%
- patent_sleeper: 79/291 appearances = 27.1%; avg score 80.9; avg exit turn 8.95; default rate 0.0%
- hoarder_supply_shark: 67/310 appearances = 21.6%; avg score 65.8; avg exit turn 10.00; default rate 0.0%
- regulator_diligence_shark: 103/302 appearances = 34.1%; avg score 86.3; avg exit turn 7.10; default rate 0.0%
- lean_operator: 17/298 appearances = 5.7%; avg score 83.1; avg exit turn 7.10; default rate 0.0%
- price_war_griefer: 0/297 appearances = 0.0%; avg score 52.0; avg exit turn 7.00; default rate 0.0%
- exit_timer: 83/308 appearances = 26.9%; avg score 83.1; avg exit turn 5.56; default rate 0.0%

## Red flags

- price_war_griefer is below the 5% floor at 0.0%; treat as underpowered unless intentional.
- rate_shock dominates event mix at 50.3%.
- clean_capital used 0 times by bots.
- blitz_expand used 0 times by bots.
- clean_growth exits off-tempo at avg turn 6.30 (expected 6.5-10.5).
- toxic_blitz exits off-tempo at avg turn 6.67 (expected 3.0-5.5).
- exit_timer exits off-tempo at avg turn 5.56 (expected 2.5-5.5).

## Event frequencies

- rate_shock: 747
- demand_boom: 632
- regulatory_enforcement: 95
- demand_backlash: 10

## Action frequencies

- clean_growth (1821): brand:73, exit_now:289, expand:14, hire:289, product:867, term_sheet:289
- toxic_blitz (2348): exit_now:329, fake_traction:289, roadshow:731, rollup_acquisition:305, stabilize:84, term_sheet:305, toxic_capital:305
- patent_sleeper (2689): accelerated_moat:11, brand:894, exit_now:237, exit_prepare:266, patent:291, product:699, term_sheet:291
- hoarder_supply_shark (3100): brand:620, exit_now:155, exit_prepare:685, hoard:696, sell_inputs:634, term_sheet:310
- regulator_diligence_shark (2172): diligence_leak:104, exit_now:302, hire:302, lobby:14, product:628, roadshow:404, stabilize:116, term_sheet:302
- lean_operator (2144): exit_now:298, hedge:183, hire:298, product:596, roadshow:471, term_sheet:298
- price_war_griefer (2121): brand:254, exit_now:283, product:297, roadshow:485, stabilize:222, subsidized_dump:297, term_sheet:283
- exit_timer (1711): exit_now:308, roadshow:1095, term_sheet:308

## Actions by turn

- turn 1: product:587, hoard:310, roadshow:308, toxic_capital:305, hire:302, subsidized_dump:297, patent:291
- turn 2: product:1186, sell_inputs:310, rollup_acquisition:305, brand:280, term_sheet:227, roadshow:81, accelerated_moat:11
- turn 3: term_sheet:661, roadshow:524, product:313, hire:312, hoard:310, brand:280
- turn 4: term_sheet:835, roadshow:651, sell_inputs:310, brand:280, hire:275, product:49
- turn 5: roadshow:979, exit_prepare:562, product:275, brand:203, fake_traction:137, exit_now:137, hedge:48, term_sheet:31
- turn 6: exit_now:554, roadshow:337, term_sheet:322, exit_prepare:310, stabilize:244, fake_traction:152, hedge:125, brand:124
- turn 7: exit_now:1032, product:251, term_sheet:231, roadshow:98, exit_prepare:79, brand:54, stabilize:28, hedge:10
- turn 8: product:280, brand:231, roadshow:98, term_sheet:79, stabilize:38, exit_now:31, expand:14
- turn 9: brand:310, exit_now:292, stabilize:56, product:54, roadshow:38, diligence_leak:10
- turn 10: exit_now:155, product:81, brand:79, hoard:76, roadshow:72, stabilize:56

## Opening actions

- hoarder_supply_shark: hoard (310)
- exit_timer: roadshow (308)
- toxic_blitz: toxic_capital (305)
- regulator_diligence_shark: hire (302)
- lean_operator: product (298)
- price_war_griefer: subsidized_dump (297)
- patent_sleeper: patent (291)
- clean_growth: product (289)

## Exit window states by turn

- turn 1: closed:95, opening:305
- turn 2: closed:14, opening:386
- turn 3: closed:14, closing:10, open:37, opening:339
- turn 4: closed:14, open:186, opening:200
- turn 5: open:324, opening:76
- turn 6: open:400
- turn 7: frothy:135, open:265
- turn 8: closing:70, frothy:81, open:249
- turn 9: closed:32, closing:106, frothy:25, open:237
- turn 10: closed:55, closing:59, frothy:34, open:190, opening:24

## Market state by turn

- turn 1: sentiment 6.1, appetite 5.8, trust 5.3, scandal 0.3, rates 3.0, diligence 4.0, supply 1.2
- turn 2: sentiment 7.2, appetite 5.8, trust 5.5, scandal 1.0, rates 3.8, diligence 4.0, supply 1.1
- turn 3: sentiment 8.8, appetite 6.2, trust 5.6, scandal 1.1, rates 3.8, diligence 4.2, supply 2.3
- turn 4: sentiment 9.8, appetite 6.7, trust 5.6, scandal 1.3, rates 3.9, diligence 4.5, supply 2.2
- turn 5: sentiment 10.0, appetite 7.8, trust 5.7, scandal 1.4, rates 4.2, diligence 4.5, supply 2.1
- turn 6: sentiment 10.0, appetite 8.1, trust 5.6, scandal 2.1, rates 4.5, diligence 4.8, supply 2.0
- turn 7: sentiment 10.0, appetite 7.8, trust 5.7, scandal 2.5, rates 4.8, diligence 5.0, supply 1.8
- turn 8: sentiment 10.0, appetite 7.7, trust 5.8, scandal 2.7, rates 4.9, diligence 5.2, supply 1.7
- turn 9: sentiment 10.0, appetite 7.5, trust 5.8, scandal 2.9, rates 4.9, diligence 5.3, supply 1.6
- turn 10: sentiment 9.9, appetite 7.5, trust 5.6, scandal 3.3, rates 5.0, diligence 5.5, supply 2.0

## Toxic debt and risk distributions

- clean_growth: toxic debt avg 0.0, p90 0.0; risk avg 0.0, p90 0.0
- toxic_blitz: toxic debt avg 11.5, p90 14.0; risk avg 3.3, p90 4.7
- patent_sleeper: toxic debt avg 0.0, p90 0.0; risk avg 2.2, p90 2.0
- hoarder_supply_shark: toxic debt avg 0.0, p90 0.0; risk avg 1.0, p90 1.4
- regulator_diligence_shark: toxic debt avg 0.0, p90 0.0; risk avg 0.2, p90 0.5
- lean_operator: toxic debt avg 0.0, p90 0.0; risk avg 0.0, p90 0.0
- price_war_griefer: toxic debt avg 4.4, p90 10.0; risk avg 0.5, p90 1.1
- exit_timer: toxic debt avg 0.0, p90 0.0; risk avg 0.0, p90 0.0

## Suspected dominant strategies

- regulator_diligence_shark: 34.1% win rate, viable.
- patent_sleeper: 27.1% win rate, viable.
- exit_timer: 26.9% win rate, viable.
- No single bot cleared the 35% smell line in this run.

## Why players lost

- clean_growth: outscored:265
- toxic_blitz: low_valuation:28, missed_window:13, outscored:16, penalties:221
- patent_sleeper: low_valuation:27, missed_window:39, outscored:146
- hoarder_supply_shark: low_valuation:44, missed_window:42, outscored:157
- regulator_diligence_shark: missed_window:10, outscored:189
- lean_operator: missed_window:10, outscored:271
- price_war_griefer: low_valuation:166, outscored:79, penalties:52
- exit_timer: outscored:225

## Rough action ROI

- accelerated_moat: avg final score after use 64.0; uses 11
- blitz_expand: no uses
- brand: avg final score after use 74.8; uses 1841
- clean_capital: no uses
- diligence_leak: avg final score after use 95.3; uses 104
- exit_now: avg final score after use 72.5; uses 2201
- exit_prepare: avg final score after use 70.8; uses 951
- expand: avg final score after use 87.0; uses 14
- fake_traction: avg final score after use 38.5; uses 289
- hedge: avg final score after use 87.2; uses 183
- hire: avg final score after use 83.1; uses 889
- hoard: avg final score after use 62.2; uses 696
- lobby: avg final score after use 74.1; uses 14
- patent: avg final score after use 80.9; uses 291
- product: avg final score after use 78.2; uses 3087
- roadshow: avg final score after use 64.1; uses 3186
- rollup_acquisition: avg final score after use 42.8; uses 305
- sell_inputs: avg final score after use 66.0; uses 634
- stabilize: avg final score after use 25.5; uses 422
- subsidized_dump: avg final score after use 52.0; uses 297
- term_sheet: avg final score after use 71.8; uses 2386
- toxic_capital: avg final score after use 42.8; uses 305

## Dead actions underused by bots

- blitz_expand: 0 uses
- clean_capital: 0 uses

## Read

- This is a dumb-bot smoke test, not solved balance.
- The useful question is whether each archetype has a conversion path the engine can express.
- Any bot above 35% of appearances deserves suspicion before celebration.
