# The Exit Window V4.1 Longform Balance Report

Games: 400
Seed: 999
Players per game: 6, sampled from 8 bot archetypes by deterministic seed.
Average game length: 15.82 turns.
Median game length: 16.00 turns.
Average first exit turn: 14.26.
Median first exit turn: 14.00.
Average final exit turn: 14.52.
Roadshow share of actions: 4.8%.
Exits before turn 8: 0.
Games ending before turn 12: 0.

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

- clean_growth: 149/289 appearances = 51.6%; avg score 48.8; avg exit turn 14.31; default rate 0.0%
- toxic_blitz: 20/305 appearances = 6.6%; avg score -73.1; avg exit turn 15.00; default rate 0.0%
- patent_sleeper: 9/291 appearances = 3.1%; avg score 9.9; avg exit turn 14.12; default rate 0.0%
- hoarder_supply_shark: 0/310 appearances = 0.0%; avg score -67.1; avg exit turn 14.00; default rate 0.0%
- regulator_diligence_shark: 143/302 appearances = 47.4%; avg score 39.0; avg exit turn 14.32; default rate 0.0%
- lean_operator: 44/298 appearances = 14.8%; avg score 36.0; avg exit turn 14.12; default rate 0.0%
- price_war_griefer: 0/297 appearances = 0.0%; avg score -37.7; avg exit turn 14.35; default rate 0.0%
- exit_timer: 35/308 appearances = 11.4%; avg score 29.3; avg exit turn 14.26; default rate 5.2%

## Red flags

- clean_growth clears 35% win-rate smell line at 51.6%.
- regulator_diligence_shark clears 35% win-rate smell line at 47.4%.
- patent_sleeper is below the 5% floor at 3.1%; treat as underpowered unless intentional.
- hoarder_supply_shark is below the 5% floor at 0.0%; treat as underpowered unless intentional.
- price_war_griefer is below the 5% floor at 0.0%; treat as underpowered unless intentional.
- rate_shock dominates event mix at 48.6%.
- rollup_acquisition used 0 times by bots.

## Event frequencies

- rate_shock: 1068 (48.6%)
- regulatory_enforcement: 590 (26.9%)
- demand_backlash: 404 (18.4%)
- demand_boom: 135 (6.1%)

## First timing distributions

- first term_sheet by game: turn 8:13, turn 9:37, turn 10:35, turn 11:17, turn 12:34, turn 13:17
- first exit_now by game: turn 13:13, turn 14:37, turn 15:35

## Action frequencies

- clean_growth (4506): brand:676, exit_now:70, hire:289, product:289, stabilize:3053, term_sheet:129
- toxic_blitz (4860): blitz_expand:610, brand:552, exit_now:61, fake_traction:68, product:578, stabilize:2583, term_sheet:103, toxic_capital:305
- patent_sleeper (4521): accelerated_moat:119, brand:713, clean_capital:577, exit_now:72, hire:1121, patent:291, product:1455, stabilize:33, term_sheet:140
- hoarder_supply_shark (4938): brand:1372, clean_capital:514, exit_now:11, expand:52, hoard:1000, sell_inputs:1926, term_sheet:63
- regulator_diligence_shark (4704): brand:1458, diligence_leak:429, exit_now:76, hedge:161, hire:302, lobby:855, stabilize:1322, term_sheet:101
- lean_operator (4633): clean_capital:570, exit_now:72, hedge:262, hire:298, product:1490, stabilize:1810, term_sheet:131
- price_war_griefer (4648): brand:325, exit_now:63, product:116, roadshow:338, stabilize:2207, subsidized_dump:1485, term_sheet:114
- exit_timer (4780): brand:711, clean_capital:299, exit_now:85, exit_prepare:357, product:1540, roadshow:1465, stabilize:34, term_sheet:137, toxic_capital:152

## Actions by turn

- turn 1: product:895, hoard:310, toxic_capital:305, hire:302, subsidized_dump:297, patent:291
- turn 2: product:606, brand:582, sell_inputs:310, blitz_expand:305, subsidized_dump:297, hire:289, accelerated_moat:11
- turn 3: brand:779, product:319, hoard:310, blitz_expand:305, hire:298, subsidized_dump:297, lobby:92
- turn 4: product:571, brand:477, sell_inputs:310, subsidized_dump:297, stabilize:289, lobby:267, clean_capital:143, hedge:46
- turn 5: product:646, stabilize:571, sell_inputs:310, subsidized_dump:297, brand:169, diligence_leak:156, toxic_capital:152, clean_capital:99
- turn 6: stabilize:836, product:544, sell_inputs:310, clean_capital:203, roadshow:156, hedge:150, brand:126, diligence_leak:64
- turn 7: stabilize:785, brand:521, product:506, roadshow:387, diligence_leak:92, clean_capital:51, hedge:32, lobby:26
- turn 8: stabilize:828, product:488, brand:452, roadshow:361, clean_capital:138, term_sheet:78, lobby:28, hoard:16
- turn 9: stabilize:1018, product:379, roadshow:309, brand:272, term_sheet:211, clean_capital:169, sell_inputs:16, exit_prepare:13
- turn 10: stabilize:817, product:309, brand:302, roadshow:236, term_sheet:221, clean_capital:157, hoard:103, hire:87
- turn 11: stabilize:901, brand:462, roadshow:271, hire:214, lobby:107, sell_inputs:103, term_sheet:102, clean_capital:99
- turn 12: stabilize:955, brand:380, hire:198, term_sheet:186, sell_inputs:138, clean_capital:115, lobby:92, exit_prepare:85
- turn 13: stabilize:986, brand:465, hire:173, clean_capital:115, term_sheet:94, exit_prepare:90, sell_inputs:82, lobby:79
- turn 14: stabilize:1070, brand:273, clean_capital:234, hire:195, exit_now:185, hoard:91, sell_inputs:75, exit_prepare:70
- turn 15: stabilize:960, brand:330, exit_now:221, hire:189, clean_capital:144, sell_inputs:119, hoard:46, lobby:44
- turn 16: stabilize:1026, clean_capital:293, brand:217, sell_inputs:137, hire:54, hedge:47, expand:34, exit_now:26

## Opening actions

- hoarder_supply_shark: hoard (310)
- exit_timer: product (308)
- toxic_blitz: toxic_capital (305)
- regulator_diligence_shark: hire (302)
- lean_operator: product (298)
- price_war_griefer: subsidized_dump (297)
- patent_sleeper: patent (291)
- clean_growth: product (289)

## Exit window states by turn

- turn 1: closed:400
- turn 2: closed:400
- turn 3: closed:400
- turn 4: closed:400
- turn 5: closed:400
- turn 6: closed:400
- turn 7: closed:387, opening:13
- turn 8: closed:350, open:13, opening:37
- turn 9: closed:315, open:24, opening:61
- turn 10: closed:298, open:85, opening:17
- turn 11: closed:281, open:85, opening:34
- turn 12: closed:264, frothy:13, open:72, opening:51
- turn 13: closed:264, open:118, opening:18
- turn 14: closed:264, open:114, opening:9
- turn 15: closed:264, closing:24, frothy:11, open:88
- turn 16: closed:264, closing:52, open:40

## Market state by turn

- turn 1: sentiment 5.4, appetite 5.5, trust 5.4, scandal 0.3, rates 3.0, diligence 4.0, supply 1.2
- turn 2: sentiment 5.9, appetite 4.7, trust 5.2, scandal 0.7, rates 3.8, diligence 3.9, supply 1.1
- turn 3: sentiment 6.5, appetite 4.6, trust 5.0, scandal 1.1, rates 3.8, diligence 3.8, supply 2.3
- turn 4: sentiment 6.7, appetite 4.5, trust 4.8, scandal 1.2, rates 3.8, diligence 3.8, supply 2.2
- turn 5: sentiment 6.9, appetite 4.7, trust 4.5, scandal 2.2, rates 3.9, diligence 4.1, supply 2.1
- turn 6: sentiment 7.1, appetite 4.7, trust 4.4, scandal 2.6, rates 4.0, diligence 4.7, supply 2.0
- turn 7: sentiment 7.9, appetite 5.0, trust 4.3, scandal 3.3, rates 4.2, diligence 5.1, supply 1.8
- turn 8: sentiment 8.2, appetite 5.2, trust 4.2, scandal 3.5, rates 4.2, diligence 5.3, supply 1.8
- turn 9: sentiment 8.5, appetite 5.4, trust 4.1, scandal 3.6, rates 4.5, diligence 5.6, supply 1.7
- turn 10: sentiment 8.7, appetite 5.5, trust 4.1, scandal 3.7, rates 4.5, diligence 6.0, supply 2.0
- turn 11: sentiment 8.6, appetite 5.4, trust 3.7, scandal 3.8, rates 4.8, diligence 6.2, supply 2.0
- turn 12: sentiment 8.5, appetite 5.2, trust 3.6, scandal 3.9, rates 5.1, diligence 6.5, supply 2.1
- turn 13: sentiment 8.3, appetite 4.9, trust 3.4, scandal 4.1, rates 5.3, diligence 6.7, supply 2.1
- turn 14: sentiment 7.9, appetite 4.7, trust 3.1, scandal 4.8, rates 5.4, diligence 7.0, supply 2.5
- turn 15: sentiment 7.7, appetite 4.3, trust 2.9, scandal 5.1, rates 5.8, diligence 7.3, supply 2.5
- turn 16: sentiment 7.4, appetite 4.0, trust 2.4, scandal 5.6, rates 6.3, diligence 7.8, supply 2.7

## Toxic debt and risk distributions

- clean_growth: toxic debt avg 0.0, p90 0.0; risk avg 0.0, p90 0.0
- toxic_blitz: toxic debt avg 11.6, p90 27.0; risk avg 5.9, p90 7.2
- patent_sleeper: toxic debt avg 0.7, p90 3.0; risk avg 3.7, p90 6.0
- hoarder_supply_shark: toxic debt avg 1.4, p90 5.0; risk avg 1.6, p90 2.3
- regulator_diligence_shark: toxic debt avg 5.0, p90 19.0; risk avg 0.6, p90 1.5
- lean_operator: toxic debt avg 0.7, p90 4.0; risk avg 0.0, p90 0.0
- price_war_griefer: toxic debt avg 20.4, p90 44.0; risk avg 1.8, p90 2.5
- exit_timer: toxic debt avg 5.1, p90 14.3; risk avg 0.6, p90 1.5

## Suspected dominant strategies

- clean_growth: 51.6% win rate, balance smell.
- regulator_diligence_shark: 47.4% win rate, balance smell.
- lean_operator: 14.8% win rate, viable.

## Why players lost

- clean_growth: missed_window:120, outscored:20
- toxic_blitz: low_valuation:9, missed_window:17, penalties:259
- patent_sleeper: low_valuation:26, missed_window:34, outscored:88, penalties:134
- hoarder_supply_shark: low_valuation:35, missed_window:99, outscored:11, penalties:165
- regulator_diligence_shark: low_valuation:9, missed_window:16, outscored:92, penalties:42
- lean_operator: low_valuation:26, missed_window:67, outscored:73, penalties:88
- price_war_griefer: low_valuation:51, missed_window:18, outscored:63, penalties:165
- exit_timer: default:16, low_valuation:35, missed_window:69, outscored:85, penalties:68

## Rough action ROI

- accelerated_moat: avg final score after use -43.8; uses 119
- blitz_expand: avg final score after use -73.1; uses 610
- brand: avg final score after use 13.7; uses 5807
- clean_capital: avg final score after use -61.4; uses 1960
- diligence_leak: avg final score after use 11.7; uses 429
- exit_now: avg final score after use 157.3; uses 510
- exit_prepare: avg final score after use 144.2; uses 357
- expand: avg final score after use -36.7; uses 52
- fake_traction: avg final score after use -1.8; uses 68
- hedge: avg final score after use -27.7; uses 423
- hire: avg final score after use 23.7; uses 2010
- hoard: avg final score after use -72.7; uses 1000
- lobby: avg final score after use 62.1; uses 855
- patent: avg final score after use 9.9; uses 291
- product: avg final score after use 25.0; uses 5468
- roadshow: avg final score after use 27.3; uses 1803
- rollup_acquisition: no uses
- sell_inputs: avg final score after use -71.2; uses 1926
- stabilize: avg final score after use -31.4; uses 11042
- subsidized_dump: avg final score after use -37.7; uses 1485
- term_sheet: avg final score after use 94.0; uses 918
- toxic_capital: avg final score after use -60.9; uses 457

## Dead actions underused by bots

- rollup_acquisition: 0 uses

## Read

- This is a dumb-bot smoke test, not solved balance.
- The useful question is whether each archetype has a conversion path the engine can express.
- Any bot above 35% of appearances deserves suspicion before celebration.
