# The Exit Window V5.1 Agency and Conversion Balance Report

Games: 200
Seed: 999
Players per game: 6, sampled from 8 bot archetypes by deterministic seed.
Average game length: 64.00 turns.
Median game length: 64.00 turns.
Games reaching turn 64: 200/200 (100.0%).
Average first banked offer turn: 29.21.
Median first banked offer turn: 27.00.
Average first final exit turn: 60.89.
Median first final exit turn: 61.00.
Average final exit turn: 61.23.
Banked offers per game: 6.15.
Average offer clawback: 131.65.
Games with a banked offer before turn 40: 200/200 (100.0%).
Best banked offer beats current score in 374 player-results.
Roadshow share of actions: 8.2%.
Stabilize share of actions: 10.8%.
Final exits before final phase: 0.
Games ending before final phase: 0.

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

- clean_growth: 13/147 appearances = 8.8%; avg score 21.7; avg exit turn 61.20; default rate 57.8%
- toxic_blitz: 52/148 appearances = 35.1%; avg score -18.0; avg exit turn 64.00; default rate 64.9%
- patent_sleeper: 7/150 appearances = 4.7%; avg score 44.5; avg exit turn 60.50; default rate 10.0%
- hoarder_supply_shark: 12/156 appearances = 7.7%; avg score -219.1; avg exit turn 61.85; default rate 41.7%
- regulator_diligence_shark: 7/147 appearances = 4.8%; avg score -231.8; avg exit turn 60.71; default rate 67.3%
- lean_operator: 49/146 appearances = 33.6%; avg score 213.9; avg exit turn 61.19; default rate 15.1%
- price_war_griefer: 7/146 appearances = 4.8%; avg score -157.6; avg exit turn 64.00; default rate 74.7%
- exit_timer: 53/160 appearances = 33.1%; avg score 142.7; avg exit turn 61.18; default rate 15.0%

## Red flags

- toxic_blitz clears 35% win-rate smell line at 35.1%.
- toxic_blitz stabilize share is high at 37.6%.
- price_war_griefer stabilize share is high at 38.0%.
- price_war_griefer average operational drift is high at 20.8.
- price_war_griefer default rate is above 70% at 74.7%.
- patent_sleeper has high avg score (44.5) but low win rate (4.7%).

## Event frequencies

- rate_shock: 585 (37.1%)
- regulatory_enforcement: 504 (32.0%)
- demand_backlash: 302 (19.2%)
- demand_boom: 163 (10.3%)
- supply_crunch: 23 (1.5%)

## First timing distributions

- first term_sheet by game: turn 12:7, turn 13:43, turn 14:17, turn 15:28, turn 18:15, turn 26:70, turn 27:20
- first exit_now by game: turn 21:7, turn 22:25, turn 23:29, turn 24:7, turn 25:10, turn 26:17, turn 27:15, turn 35:70, turn 36:20

## Offer ledger by bot

- clean_growth: banked offers 142, final exits 40, avg clawback 105.1
- toxic_blitz: banked offers 106, final exits 3, avg clawback 25.7
- patent_sleeper: banked offers 206, final exits 10, avg clawback 120.6
- hoarder_supply_shark: banked offers 169, final exits 13, avg clawback 165.5
- regulator_diligence_shark: banked offers 149, final exits 48, avg clawback 221.0
- lean_operator: banked offers 180, final exits 43, avg clawback 12.2
- price_war_griefer: banked offers 121, final exits 3, avg clawback 424.5
- exit_timer: banked offers 157, final exits 45, avg clawback 31.7

## Agency metrics by bot

- clean_growth: stabilize share 3.8%; avg drift 0.8; avg/max disruption 0.0/0.0; avg/max process quality 5.0/6.0; inventory cap hits 0
- toxic_blitz: stabilize share 37.6%; avg drift 18.3; avg/max disruption 0.0/0.0; avg/max process quality 5.5/6.0; inventory cap hits 0
- patent_sleeper: stabilize share 3.8%; avg drift 2.4; avg/max disruption 0.0/0.0; avg/max process quality 5.9/6.0; inventory cap hits 0
- hoarder_supply_shark: stabilize share 0.5%; avg drift 0.0; avg/max disruption 0.0/0.0; avg/max process quality 6.0/6.0; inventory cap hits 0
- regulator_diligence_shark: stabilize share 3.0%; avg drift 0.0; avg/max disruption 0.0/0.0; avg/max process quality 4.8/6.0; inventory cap hits 0
- lean_operator: stabilize share 0.5%; avg drift 0.0; avg/max disruption 0.0/0.0; avg/max process quality 5.8/6.0; inventory cap hits 0
- price_war_griefer: stabilize share 38.0%; avg drift 20.8; avg/max disruption 48.2/100.8; avg/max process quality 6.0/6.0; inventory cap hits 0
- exit_timer: stabilize share 0.0%; avg drift 0.0; avg/max disruption 0.0/0.0; avg/max process quality 5.9/6.0; inventory cap hits 0

## Action frequencies

- clean_growth (9296): brand:5323, clean_capital:222, exit_now:142, exit_prepare:40, expand:190, hire:184, product:1952, roadshow:603, stabilize:349, term_sheet:291
- toxic_blitz (9472): blitz_expand:296, brand:2830, clean_capital:25, exit_now:128, product:1367, roadshow:740, rollup_acquisition:148, stabilize:3563, term_sheet:227, toxic_capital:148
- patent_sleeper (9565): accelerated_moat:32, brand:320, clean_capital:198, exit_now:223, expand:32, hire:2315, patent:568, product:4350, roadshow:722, stabilize:367, term_sheet:438
- hoarder_supply_shark (9956): brand:4111, clean_capital:285, exit_now:169, hoard:914, lobby:1671, roadshow:773, sell_inputs:1676, stabilize:52, term_sheet:305
- regulator_diligence_shark (9250): brand:5441, clean_capital:235, diligence_leak:181, exit_now:171, hedge:129, hire:147, lobby:1852, roadshow:599, stabilize:282, term_sheet:213
- lean_operator (9223): brand:3566, clean_capital:126, exit_now:202, hedge:202, product:4036, roadshow:702, stabilize:50, term_sheet:339
- price_war_griefer (9344): brand:1311, exit_now:136, product:222, roadshow:1193, stabilize:3551, subsidized_dump:2485, term_sheet:213, toxic_capital:233
- exit_timer (10113): brand:2078, clean_capital:26, exit_now:179, exit_prepare:1697, fake_traction:339, product:4525, roadshow:911, term_sheet:358

## Actions by turn

- turn 1: product:453, hoard:156, patent:150, toxic_capital:148, hire:147, subsidized_dump:146
- turn 2: product:449, sell_inputs:156, blitz_expand:148, brand:147, hire:147, subsidized_dump:146, accelerated_moat:7
- turn 3: product:534, hoard:156, blitz_expand:148, subsidized_dump:146, brand:105, patent:69, lobby:42
- turn 4: product:596, sell_inputs:156, rollup_acquisition:148, subsidized_dump:146, lobby:126, brand:21, patent:7
- turn 5: product:492, brand:284, sell_inputs:156, subsidized_dump:104, clean_capital:93, toxic_capital:42, lobby:29
- turn 6: product:553, brand:283, sell_inputs:156, subsidized_dump:79, toxic_capital:67, patent:32, lobby:30
- turn 7: product:640, brand:236, subsidized_dump:146, stabilize:111, lobby:67
- turn 8: product:567, brand:238, stabilize:111, subsidized_dump:104, clean_capital:78, hoard:47, toxic_capital:42, lobby:13
- turn 9: product:547, roadshow:240, stabilize:111, brand:86, toxic_capital:59, sell_inputs:47, clean_capital:42, accelerated_moat:25
- turn 10: product:425, roadshow:361, brand:200, stabilize:111, patent:62, clean_capital:23, lobby:10, toxic_capital:8
- turn 11: roadshow:438, product:405, brand:290, stabilize:67
- turn 12: roadshow:458, product:354, brand:264, patent:49, stabilize:40, term_sheet:35
- turn 13: roadshow:379, product:304, term_sheet:225, brand:198, exit_prepare:40, stabilize:40, lobby:7, subsidized_dump:7
- turn 14: roadshow:658, term_sheet:142, brand:93, hoard:86, clean_capital:80, subsidized_dump:62, lobby:47, product:32
- turn 15: roadshow:506, brand:215, term_sheet:161, subsidized_dump:104, lobby:69, sell_inputs:65, product:39, hedge:15
- turn 16: roadshow:425, brand:343, subsidized_dump:89, product:82, sell_inputs:65, lobby:63, stabilize:57, clean_capital:43
- turn 17: roadshow:430, brand:363, product:96, lobby:93, stabilize:71, subsidized_dump:60, hoard:47, clean_capital:14
- turn 18: roadshow:357, brand:290, stabilize:129, product:113, lobby:85, term_sheet:75, subsidized_dump:60, sell_inputs:54
- turn 19: brand:391, product:326, stabilize:121, roadshow:100, lobby:95, subsidized_dump:60, sell_inputs:53, hoard:30
- turn 20: brand:435, product:330, stabilize:121, lobby:106, subsidized_dump:60, roadshow:42, sell_inputs:36, hedge:27
- turn 21: brand:413, product:352, stabilize:177, lobby:81, sell_inputs:53, subsidized_dump:53, exit_now:35, clean_capital:23
- turn 22: brand:373, product:336, stabilize:161, exit_now:135, clean_capital:61, lobby:43, sell_inputs:36, subsidized_dump:36
- turn 23: product:346, brand:332, exit_now:184, stabilize:125, subsidized_dump:61, hoard:50, lobby:28, sell_inputs:25
- turn 24: brand:325, product:314, stabilize:152, exit_now:145, subsidized_dump:75, sell_inputs:62, hoard:38, lobby:30
- turn 25: product:319, brand:315, stabilize:155, sell_inputs:78, exit_now:60, subsidized_dump:60, clean_capital:55, diligence_leak:51
- turn 26: brand:262, product:213, term_sheet:186, stabilize:113, subsidized_dump:78, exit_now:73, clean_capital:58, expand:58
- turn 27: brand:389, product:258, stabilize:142, exit_now:75, term_sheet:69, subsidized_dump:66, exit_prepare:63, sell_inputs:45
- turn 28: brand:446, product:293, stabilize:169, exit_prepare:63, fake_traction:44, subsidized_dump:37, lobby:33, hoard:33
- turn 29: brand:407, product:324, stabilize:202, exit_prepare:63, sell_inputs:50, subsidized_dump:37, hedge:24, lobby:22
- turn 30: brand:386, product:325, stabilize:180, exit_prepare:53, sell_inputs:43, subsidized_dump:43, term_sheet:35, fake_traction:33
- turn 31: brand:444, product:317, stabilize:129, subsidized_dump:70, fake_traction:54, exit_prepare:38, lobby:35, sell_inputs:27
- turn 32: brand:405, product:266, term_sheet:148, stabilize:145, clean_capital:62, exit_prepare:57, subsidized_dump:48, lobby:27
- turn 33: brand:407, product:266, term_sheet:187, stabilize:178, subsidized_dump:43, exit_prepare:37, sell_inputs:26, lobby:25
- turn 34: brand:420, product:284, stabilize:161, lobby:86, subsidized_dump:68, term_sheet:61, hedge:58, exit_prepare:47
- turn 35: brand:406, product:211, exit_now:186, stabilize:104, subsidized_dump:83, lobby:63, term_sheet:55, exit_prepare:30
- turn 36: brand:431, product:263, stabilize:152, term_sheet:75, exit_now:69, subsidized_dump:58, lobby:41, exit_prepare:31
- turn 37: brand:457, product:268, stabilize:224, lobby:62, subsidized_dump:50, hire:42, exit_prepare:24, term_sheet:24
- turn 38: brand:523, product:313, stabilize:198, lobby:54, hire:53, roadshow:28, sell_inputs:17, clean_capital:7
- turn 39: brand:527, product:280, stabilize:181, hire:56, lobby:54, roadshow:33, hoard:25, clean_capital:23
- turn 40: brand:548, product:284, stabilize:203, lobby:63, hire:57, sell_inputs:25, clean_capital:11, roadshow:6
- turn 41: brand:512, product:285, stabilize:225, lobby:51, roadshow:41, hire:38, sell_inputs:25, hoard:17
- turn 42: brand:529, product:280, stabilize:158, hire:74, lobby:41, clean_capital:34, patent:29, roadshow:25
- turn 43: brand:528, product:239, hire:121, stabilize:119, lobby:71, roadshow:67, sell_inputs:24, clean_capital:20
- turn 44: brand:586, product:199, hire:101, stabilize:91, lobby:73, roadshow:64, clean_capital:40, patent:39
- turn 45: brand:484, product:187, roadshow:172, stabilize:127, lobby:91, hire:78, patent:33, hoard:15
- turn 46: brand:413, roadshow:233, product:158, stabilize:134, lobby:78, hire:75, term_sheet:35, patent:29
- turn 47: brand:462, roadshow:212, product:155, stabilize:142, hire:108, lobby:55, hoard:29, sell_inputs:15
- turn 48: brand:472, roadshow:213, stabilize:157, product:133, hire:104, lobby:85, sell_inputs:29, exit_prepare:7
- turn 49: brand:478, roadshow:275, stabilize:178, product:113, lobby:90, sell_inputs:29, hire:17, hedge:13
- turn 50: brand:518, roadshow:218, stabilize:134, lobby:101, hire:97, product:94, exit_now:14, hedge:10
- turn 51: brand:542, product:173, stabilize:127, hire:109, lobby:92, roadshow:81, term_sheet:60, clean_capital:9
- turn 52: brand:447, term_sheet:204, stabilize:153, product:103, hire:100, lobby:90, roadshow:76, exit_prepare:17
- turn 53: brand:585, stabilize:136, lobby:130, hire:129, product:115, exit_prepare:46, clean_capital:35, roadshow:24
- turn 54: brand:616, stabilize:143, hire:141, lobby:139, product:83, exit_prepare:46, roadshow:14, clean_capital:9
- turn 55: brand:510, stabilize:147, lobby:131, exit_now:125, hire:114, product:89, exit_prepare:39, term_sheet:27
- turn 56: brand:552, product:139, stabilize:138, lobby:137, hire:135, exit_prepare:52, roadshow:25, clean_capital:15
- turn 57: brand:534, stabilize:159, lobby:139, product:124, hire:108, term_sheet:52, exit_prepare:52, roadshow:28
- turn 58: brand:368, term_sheet:324, stabilize:165, product:135, exit_prepare:78, lobby:57, hire:42, clean_capital:16
- turn 59: brand:545, exit_prepare:160, stabilize:143, product:125, hire:122, lobby:56, term_sheet:29, hedge:13
- turn 60: brand:545, stabilize:186, exit_prepare:150, product:108, hire:101, exit_now:51, lobby:45, hedge:6
- turn 61: brand:516, stabilize:196, exit_now:114, exit_prepare:107, hire:93, product:79, lobby:25, term_sheet:12
- turn 62: brand:524, stabilize:244, exit_prepare:118, hire:74, product:68
- turn 63: brand:540, stabilize:223, exit_prepare:121, product:72, expand:32, hire:31, term_sheet:9
- turn 64: brand:476, stabilize:235, term_sheet:125, exit_prepare:108, exit_now:33, product:27, lobby:20, hedge:4

## Quarter action counts

- quarter 1: product:4284, brand:1314, subsidized_dump:1017, sell_inputs:624, hoard:359, lobby:307, toxic_capital:299, blitz_expand:296
- quarter 2: roadshow:3465, product:2188, brand:1689, term_sheet:563, stabilize:439, subsidized_dump:262, lobby:215, clean_capital:195
- quarter 3: brand:2922, product:2213, stabilize:1057, roadshow:929, lobby:561, exit_now:499, subsidized_dump:465, sell_inputs:326
- quarter 4: brand:3054, product:2315, stabilize:1235, term_sheet:456, subsidized_dump:439, exit_prepare:392, sell_inputs:303, clean_capital:248
- quarter 5: brand:3719, product:2169, stabilize:1401, lobby:448, term_sheet:402, subsidized_dump:302, exit_now:255, hire:240
- quarter 6: brand:3986, product:1636, stabilize:1153, roadshow:1027, hire:699, lobby:545, patent:140, sell_inputs:132
- quarter 7: brand:4248, stabilize:1156, lobby:910, product:909, hire:842, roadshow:727, term_sheet:295, exit_prepare:221
- quarter 8: brand:4048, stabilize:1551, exit_prepare:894, product:738, hire:571, term_sheet:551, lobby:342, exit_now:205

## Quarter event counts

- quarter 1: rate_shock:180, regulatory_enforcement:59
- quarter 2: demand_boom:84, rate_shock:77, regulatory_enforcement:36
- quarter 3: demand_backlash:53, regulatory_enforcement:53, rate_shock:26, supply_crunch:23, demand_boom:20
- quarter 4: regulatory_enforcement:171, demand_backlash:106, demand_boom:59, rate_shock:56
- quarter 5: demand_backlash:89, regulatory_enforcement:84, rate_shock:78
- quarter 6: rate_shock:85, regulatory_enforcement:33, demand_backlash:25
- quarter 7: rate_shock:42, regulatory_enforcement:29, demand_backlash:29
- quarter 8: rate_shock:41, regulatory_enforcement:39

## Opening actions

- exit_timer: product (160)
- hoarder_supply_shark: hoard (156)
- patent_sleeper: patent (150)
- toxic_blitz: toxic_capital (148)
- regulator_diligence_shark: hire (147)
- clean_growth: product (147)
- price_war_griefer: subsidized_dump (146)
- lean_operator: product (146)

## Exit window states by turn

- turn 1: closed:200
- turn 2: closed:200
- turn 3: closed:200
- turn 4: closed:200
- turn 5: closed:200
- turn 6: closed:200
- turn 7: closed:200
- turn 8: closed:200
- turn 9: closed:200
- turn 10: closed:200
- turn 11: closed:193, open:7
- turn 12: closed:150, open:7, opening:43
- turn 13: closed:133, open:20, opening:47
- turn 14: closed:105, open:50, opening:45
- turn 15: closed:111, open:89
- turn 16: closed:111, closing:6, open:83
- turn 17: closed:96, closing:6, open:83, opening:15
- turn 18: closed:117, closing:5, open:78
- turn 19: closed:122, open:78
- turn 20: closed:122, closing:3, open:75
- turn 21: closed:122, closing:12, open:66
- turn 22: closed:122, closing:22, open:56
- turn 23: closed:122, closing:10, open:68
- turn 24: closed:122, open:78
- turn 25: open:200
- turn 26: open:200
- turn 27: open:200
- turn 28: open:200
- turn 29: open:200
- turn 30: open:200
- turn 31: open:200
- turn 32: open:200
- turn 33: open:200
- turn 34: open:200
- turn 35: open:200
- turn 36: open:200
- turn 37: closed:189, closing:11
- turn 38: closed:200
- turn 39: closed:200
- turn 40: closed:200
- turn 41: closed:200
- turn 42: closed:200
- turn 43: closed:200
- turn 44: closed:193, opening:7
- turn 45: closed:193, open:7
- turn 46: closed:193, open:7
- turn 47: closed:193, open:7
- turn 48: closed:193, open:7
- turn 49: closed:193, frothy:7
- turn 50: closed:183, frothy:7, opening:10
- turn 51: closed:149, frothy:7, open:10, opening:34
- turn 52: closed:149, frothy:7, open:44
- turn 53: closed:149, frothy:10, open:41
- turn 54: closed:143, frothy:51, opening:6
- turn 55: closed:143, frothy:51, opening:6
- turn 56: closed:130, frothy:51, opening:19
- turn 57: frothy:51, open:149
- turn 58: frothy:51, open:149
- turn 59: frothy:51, open:149
- turn 60: frothy:51, open:149
- turn 61: frothy:51, open:149
- turn 62: frothy:51, open:149
- turn 63: frothy:51, open:149
- turn 64: frothy:51, open:149

## Market state by turn

- turn 1: sentiment 5.4, appetite 5.6, trust 5.6, scandal 0.3, rates 3.0, diligence 4.0, supply 1.2
- turn 2: sentiment 5.8, appetite 4.7, trust 5.6, scandal 0.7, rates 3.8, diligence 3.9, supply 1.1
- turn 3: sentiment 6.2, appetite 4.6, trust 5.8, scandal 1.1, rates 3.8, diligence 3.9, supply 2.4
- turn 4: sentiment 6.7, appetite 5.1, trust 5.9, scandal 1.7, rates 3.8, diligence 3.8, supply 2.2
- turn 5: sentiment 7.0, appetite 5.3, trust 6.0, scandal 1.9, rates 3.8, diligence 3.8, supply 2.1
- turn 6: sentiment 7.3, appetite 5.4, trust 6.1, scandal 2.2, rates 4.0, diligence 3.8, supply 2.0
- turn 7: sentiment 7.6, appetite 5.2, trust 6.4, scandal 2.3, rates 4.1, diligence 3.8, supply 1.9
- turn 8: sentiment 7.8, appetite 5.3, trust 6.7, scandal 2.4, rates 4.1, diligence 4.2, supply 2.1
- turn 9: sentiment 8.3, appetite 5.6, trust 7.0, scandal 2.6, rates 4.2, diligence 4.4, supply 2.0
- turn 10: sentiment 8.9, appetite 5.6, trust 7.4, scandal 2.7, rates 4.5, diligence 4.6, supply 1.9
- turn 11: sentiment 9.4, appetite 5.7, trust 7.7, scandal 2.8, rates 4.6, diligence 4.9, supply 1.8
- turn 12: sentiment 9.6, appetite 5.9, trust 8.0, scandal 2.9, rates 4.6, diligence 5.3, supply 1.6
- turn 13: sentiment 9.7, appetite 6.0, trust 8.0, scandal 3.0, rates 4.6, diligence 5.9, supply 1.5
- turn 14: sentiment 10.0, appetite 6.5, trust 8.0, scandal 3.2, rates 4.7, diligence 6.4, supply 2.1
- turn 15: sentiment 10.0, appetite 6.8, trust 7.9, scandal 3.4, rates 4.7, diligence 7.0, supply 2.0
- turn 16: sentiment 10.0, appetite 7.1, trust 7.8, scandal 3.8, rates 4.7, diligence 7.7, supply 2.0
- turn 17: sentiment 10.0, appetite 7.2, trust 7.7, scandal 4.1, rates 4.8, diligence 8.0, supply 2.2
- turn 18: sentiment 10.0, appetite 7.3, trust 7.6, scandal 4.4, rates 4.8, diligence 8.3, supply 2.2
- turn 19: sentiment 9.9, appetite 7.3, trust 7.6, scandal 4.6, rates 4.8, diligence 8.4, supply 2.3
- turn 20: sentiment 9.9, appetite 7.2, trust 7.7, scandal 4.8, rates 4.9, diligence 8.5, supply 2.4
- turn 21: sentiment 9.7, appetite 6.9, trust 7.7, scandal 5.1, rates 4.9, diligence 8.5, supply 2.3
- turn 22: sentiment 9.6, appetite 7.0, trust 7.5, scandal 5.4, rates 4.9, diligence 8.5, supply 2.3
- turn 23: sentiment 9.6, appetite 7.2, trust 7.5, scandal 6.0, rates 5.0, diligence 8.6, supply 2.6
- turn 24: sentiment 9.6, appetite 7.6, trust 7.2, scandal 6.5, rates 5.0, diligence 8.8, supply 2.8
- turn 25: sentiment 9.6, appetite 7.8, trust 6.8, scandal 7.6, rates 5.1, diligence 9.2, supply 2.8
- turn 26: sentiment 9.5, appetite 8.0, trust 6.4, scandal 8.3, rates 5.1, diligence 9.5, supply 2.8
- turn 27: sentiment 9.6, appetite 7.9, trust 6.2, scandal 8.6, rates 5.3, diligence 9.6, supply 2.7
- turn 28: sentiment 9.7, appetite 8.1, trust 6.2, scandal 8.9, rates 5.3, diligence 9.6, supply 2.8
- turn 29: sentiment 9.6, appetite 7.9, trust 6.2, scandal 9.1, rates 5.4, diligence 9.7, supply 2.8
- turn 30: sentiment 9.7, appetite 7.8, trust 6.0, scandal 9.3, rates 5.4, diligence 9.7, supply 2.8
- turn 31: sentiment 9.7, appetite 7.9, trust 5.9, scandal 9.4, rates 5.4, diligence 9.8, supply 2.9
- turn 32: sentiment 9.7, appetite 7.8, trust 5.8, scandal 9.5, rates 5.4, diligence 9.8, supply 2.8
- turn 33: sentiment 9.6, appetite 7.6, trust 5.6, scandal 9.6, rates 5.4, diligence 9.8, supply 2.8
- turn 34: sentiment 9.4, appetite 7.2, trust 5.2, scandal 9.6, rates 5.5, diligence 9.8, supply 2.6
- turn 35: sentiment 9.2, appetite 6.8, trust 5.1, scandal 9.7, rates 5.7, diligence 9.8, supply 2.5
- turn 36: sentiment 9.2, appetite 6.7, trust 5.0, scandal 9.8, rates 5.8, diligence 9.8, supply 2.5
- turn 37: sentiment 9.2, appetite 6.5, trust 5.0, scandal 9.8, rates 5.8, diligence 9.8, supply 2.4
- turn 38: sentiment 9.1, appetite 6.3, trust 5.0, scandal 9.9, rates 5.8, diligence 9.8, supply 2.3
- turn 39: sentiment 9.0, appetite 6.1, trust 5.1, scandal 9.9, rates 5.8, diligence 9.8, supply 2.4
- turn 40: sentiment 8.9, appetite 5.9, trust 5.0, scandal 9.9, rates 5.8, diligence 9.9, supply 2.2
- turn 41: sentiment 8.8, appetite 5.7, trust 5.1, scandal 9.8, rates 5.8, diligence 9.8, supply 2.3
- turn 42: sentiment 8.6, appetite 5.5, trust 5.3, scandal 9.8, rates 5.9, diligence 9.8, supply 2.2
- turn 43: sentiment 8.6, appetite 5.3, trust 5.5, scandal 9.8, rates 5.9, diligence 9.7, supply 2.1
- turn 44: sentiment 8.6, appetite 5.2, trust 5.9, scandal 9.7, rates 5.9, diligence 9.7, supply 2.0
- turn 45: sentiment 8.6, appetite 5.1, trust 6.2, scandal 9.7, rates 6.0, diligence 9.7, supply 2.0
- turn 46: sentiment 8.6, appetite 5.1, trust 6.5, scandal 9.7, rates 6.0, diligence 9.7, supply 1.8
- turn 47: sentiment 8.7, appetite 5.0, trust 6.6, scandal 9.6, rates 6.0, diligence 9.8, supply 2.0
- turn 48: sentiment 8.7, appetite 4.9, trust 6.4, scandal 9.6, rates 6.0, diligence 9.9, supply 1.8
- turn 49: sentiment 8.8, appetite 4.9, trust 6.9, scandal 9.4, rates 6.0, diligence 9.6, supply 1.7
- turn 50: sentiment 8.9, appetite 4.8, trust 7.3, scandal 9.2, rates 6.0, diligence 9.2, supply 1.6
- turn 51: sentiment 8.9, appetite 4.6, trust 7.5, scandal 9.0, rates 5.9, diligence 8.9, supply 1.5
- turn 52: sentiment 8.8, appetite 4.5, trust 7.9, scandal 8.8, rates 6.0, diligence 8.7, supply 1.4
- turn 53: sentiment 8.8, appetite 4.3, trust 8.1, scandal 8.6, rates 5.9, diligence 8.3, supply 1.3
- turn 54: sentiment 8.8, appetite 4.2, trust 8.3, scandal 8.5, rates 5.9, diligence 7.8, supply 1.1
- turn 55: sentiment 8.7, appetite 4.0, trust 8.7, scandal 8.3, rates 5.9, diligence 7.3, supply 1.0
- turn 56: sentiment 8.8, appetite 3.9, trust 8.6, scandal 8.1, rates 5.8, diligence 7.6, supply 0.9
- turn 57: sentiment 8.7, appetite 3.8, trust 8.8, scandal 7.9, rates 5.8, diligence 7.0, supply 0.8
- turn 58: sentiment 8.7, appetite 3.7, trust 8.8, scandal 7.6, rates 5.8, diligence 6.8, supply 0.8
- turn 59: sentiment 8.6, appetite 3.5, trust 8.9, scandal 7.3, rates 5.8, diligence 6.3, supply 0.7
- turn 60: sentiment 8.6, appetite 3.4, trust 9.0, scandal 7.0, rates 5.8, diligence 5.8, supply 0.6
- turn 61: sentiment 8.6, appetite 3.3, trust 9.2, scandal 6.9, rates 5.8, diligence 5.5, supply 0.5
- turn 62: sentiment 8.6, appetite 3.1, trust 9.3, scandal 6.8, rates 5.7, diligence 5.3, supply 0.4
- turn 63: sentiment 8.6, appetite 3.0, trust 9.3, scandal 6.8, rates 5.7, diligence 5.1, supply 0.3
- turn 64: sentiment 8.6, appetite 2.9, trust 9.3, scandal 6.7, rates 5.7, diligence 5.6, supply 0.2

## Toxic debt and risk distributions

- clean_growth: toxic debt avg 90.0, p90 211.9; risk avg 6.1, p90 15.0
- toxic_blitz: toxic debt avg 109.2, p90 207.5; risk avg 9.5, p90 14.0
- patent_sleeper: toxic debt avg 20.0, p90 70.0; risk avg 5.1, p90 7.2
- hoarder_supply_shark: toxic debt avg 71.0, p90 210.6; risk avg 9.8, p90 17.8
- regulator_diligence_shark: toxic debt avg 132.2, p90 242.7; risk avg 8.7, p90 14.0
- lean_operator: toxic debt avg 27.2, p90 184.0; risk avg 1.8, p90 8.5
- price_war_griefer: toxic debt avg 155.6, p90 239.2; risk avg 9.5, p90 14.8
- exit_timer: toxic debt avg 29.7, p90 220.3; risk avg 4.0, p90 11.0

## Suspected dominant strategies

- toxic_blitz: 35.1% win rate, balance smell.
- lean_operator: 33.6% win rate, viable.
- exit_timer: 33.1% win rate, viable.

## Why players lost

- clean_growth: default:85, outscored:49
- toxic_blitz: default:96
- patent_sleeper: default:15, penalties:128
- hoarder_supply_shark: default:59, low_valuation:43, outscored:21, penalties:21
- regulator_diligence_shark: default:92, outscored:41, penalties:7
- lean_operator: default:6, outscored:78, penalties:13
- price_war_griefer: default:109, penalties:30
- exit_timer: default:24, outscored:83

## Rough action ROI

- accelerated_moat: avg final score after use 28.5; uses 32
- blitz_expand: avg final score after use -18.0; uses 296
- brand: avg final score after use -96.7; uses 24980
- clean_capital: avg final score after use -295.1; uses 1117
- diligence_leak: avg final score after use 150.9; uses 181
- exit_now: avg final score after use 390.7; uses 1350
- exit_prepare: avg final score after use 61.1; uses 1737
- expand: avg final score after use 366.9; uses 222
- fake_traction: avg final score after use 251.8; uses 339
- hedge: avg final score after use -84.8; uses 331
- hire: avg final score after use 41.7; uses 2646
- hoard: avg final score after use -203.4; uses 914
- lobby: avg final score after use 30.8; uses 3523
- patent: avg final score after use 45.5; uses 568
- product: avg final score after use 243.8; uses 16452
- roadshow: avg final score after use -21.6; uses 6243
- rollup_acquisition: avg final score after use -18.0; uses 148
- sell_inputs: avg final score after use -214.8; uses 1676
- stabilize: avg final score after use -615.7; uses 8214
- subsidized_dump: avg final score after use 223.6; uses 2485
- term_sheet: avg final score after use 321.7; uses 2384
- toxic_capital: avg final score after use -408.3; uses 381

## Dead actions underused by bots

- None under the 2%-of-games threshold.

## Read

- This is a dumb-bot smoke test, not solved balance.
- The useful question is whether each archetype has a conversion path the engine can express.
- Any bot above 35% of appearances deserves suspicion before celebration.
