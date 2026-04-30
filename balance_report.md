# The Exit Window V5 64-Turn Offer Ledger Balance Report

Games: 200
Seed: 999
Players per game: 6, sampled from 8 bot archetypes by deterministic seed.
Average game length: 63.80 turns.
Median game length: 64.00 turns.
Games reaching turn 64: 180/200 (90.0%).
Average first banked offer turn: 28.71.
Median first banked offer turn: 26.00.
Average first final exit turn: 59.68.
Median first final exit turn: 59.00.
Average final exit turn: 63.15.
Banked offers per game: 5.11.
Average offer clawback: 35.33.
Games with a banked offer before turn 40: 111/200 (55.5%).
Best banked offer beats current score in 301 player-results.
Roadshow share of actions: 7.7%.
Stabilize share of actions: 39.2%.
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

- clean_growth: 61/147 appearances = 41.5%; avg score 223.7; avg exit turn 61.25; default rate 62.6%
- toxic_blitz: 18/148 appearances = 12.2%; avg score 114.1; avg exit turn 60.16; default rate 69.6%
- patent_sleeper: 13/150 appearances = 8.7%; avg score -105.0; avg exit turn 63.15; default rate 44.7%
- hoarder_supply_shark: 61/156 appearances = 39.1%; avg score -212.6; avg exit turn 62.57; default rate 63.5%
- regulator_diligence_shark: 37/147 appearances = 25.2%; avg score -187.7; avg exit turn 60.37; default rate 72.1%
- lean_operator: 10/146 appearances = 6.8%; avg score 13.8; avg exit turn 61.19; default rate 45.9%
- price_war_griefer: 0/146 appearances = 0.0%; avg score -304.7; avg exit turn 59.62; default rate 74.7%
- exit_timer: 0/160 appearances = 0.0%; avg score -114.4; avg exit turn 61.33; default rate 57.5%

## Red flags

- clean_growth clears 35% win-rate smell line at 41.5%.
- hoarder_supply_shark clears 35% win-rate smell line at 39.1%.
- price_war_griefer is below the 5% floor at 0.0%; treat as underpowered unless intentional.
- exit_timer is below the 5% floor at 0.0%; treat as underpowered unless intentional.
- stabilize is 39.2% of all actions.
- price_war_griefer has 0% win rate.

## Event frequencies

- rate_shock: 581 (35.1%)
- regulatory_enforcement: 519 (31.3%)
- demand_backlash: 354 (21.4%)
- demand_boom: 126 (7.6%)
- supply_crunch: 77 (4.6%)

## First timing distributions

- first term_sheet by game: turn 12:7, turn 13:7, turn 14:15, turn 15:8, turn 16:10, turn 17:15, turn 18:7, turn 26:32, turn 27:10
- first exit_now by game: turn 21:7, turn 22:7, turn 23:15, turn 25:10, turn 26:23, turn 27:7, turn 35:32, turn 36:10

## Offer ledger by bot

- clean_growth: banked offers 129, final exits 55
- toxic_blitz: banked offers 130, final exits 43
- patent_sleeper: banked offers 189, final exits 60
- hoarder_supply_shark: banked offers 88, final exits 21
- regulator_diligence_shark: banked offers 94, final exits 41
- lean_operator: banked offers 143, final exits 58
- price_war_griefer: banked offers 114, final exits 47
- exit_timer: banked offers 135, final exits 60

## Action frequencies

- clean_growth (9257): brand:938, clean_capital:362, exit_now:141, expand:364, hire:1173, product:2160, roadshow:704, stabilize:3254, term_sheet:161
- toxic_blitz (9307): blitz_expand:296, brand:816, exit_now:137, fake_traction:92, product:1337, roadshow:740, rollup_acquisition:148, stabilize:5394, term_sheet:199, toxic_capital:148
- patent_sleeper (9549): accelerated_moat:76, brand:679, clean_capital:339, exit_now:208, expand:7, hire:1475, patent:375, product:2969, roadshow:743, stabilize:2409, term_sheet:269
- hoarder_supply_shark (9954): brand:2440, clean_capital:479, exit_now:88, expand:66, hire:388, hoard:837, roadshow:780, sell_inputs:1498, stabilize:3229, term_sheet:149
- regulator_diligence_shark (9259): brand:1669, diligence_leak:94, exit_now:106, hedge:67, hire:147, lobby:1245, roadshow:561, stabilize:5247, term_sheet:123
- lean_operator (9181): brand:2088, clean_capital:295, exit_now:155, hedge:54, product:2864, roadshow:685, stabilize:2827, term_sheet:213
- price_war_griefer (9138): brand:1103, exit_now:119, product:272, roadshow:845, stabilize:5559, subsidized_dump:1002, term_sheet:129, toxic_capital:109
- exit_timer (10080): brand:853, clean_capital:402, exit_now:154, exit_prepare:2218, fake_traction:342, hire:274, product:3052, roadshow:800, stabilize:1777, term_sheet:208

## Actions by turn

- turn 1: product:453, hoard:156, patent:150, toxic_capital:148, hire:147, subsidized_dump:146
- turn 2: product:449, sell_inputs:156, blitz_expand:148, brand:147, hire:147, subsidized_dump:146, accelerated_moat:7
- turn 3: product:387, hoard:156, blitz_expand:148, hire:147, subsidized_dump:146, brand:105, accelerated_moat:69, lobby:42
- turn 4: product:485, sell_inputs:156, rollup_acquisition:148, subsidized_dump:146, lobby:126, clean_capital:111, brand:21, patent:7
- turn 5: product:530, brand:167, sell_inputs:156, stabilize:111, subsidized_dump:73, toxic_capital:73, clean_capital:73, lobby:17
- turn 6: product:398, stabilize:254, sell_inputs:156, brand:114, clean_capital:102, patent:57, subsidized_dump:37, toxic_capital:36
- turn 7: product:431, clean_capital:182, stabilize:180, hoard:138, brand:133, subsidized_dump:77, lobby:47, patent:12
- turn 8: product:545, stabilize:290, sell_inputs:138, brand:95, clean_capital:77, subsidized_dump:37, patent:18
- turn 9: roadshow:341, stabilize:301, product:289, clean_capital:166, brand:44, subsidized_dump:37, lobby:22
- turn 10: product:342, roadshow:323, stabilize:298, clean_capital:120, brand:44, subsidized_dump:37, lobby:36
- turn 11: product:443, roadshow:358, stabilize:232, brand:57, clean_capital:53, subsidized_dump:37, lobby:12, patent:8
- turn 12: product:340, stabilize:296, roadshow:273, clean_capital:139, subsidized_dump:45, term_sheet:42, brand:34, hire:21
- turn 13: product:367, stabilize:297, roadshow:297, clean_capital:62, brand:48, hire:42, term_sheet:42, subsidized_dump:38
- turn 14: roadshow:527, stabilize:310, clean_capital:138, term_sheet:90, product:71, brand:42, lobby:14, hoard:8
- turn 15: roadshow:390, stabilize:383, brand:129, hoard:106, product:67, term_sheet:48, clean_capital:47, lobby:19
- turn 16: stabilize:401, roadshow:200, brand:154, product:133, sell_inputs:106, clean_capital:99, term_sheet:60, hire:28
- turn 17: stabilize:418, brand:176, product:133, roadshow:124, sell_inputs:106, term_sheet:90, clean_capital:63, hire:61
- turn 18: stabilize:435, roadshow:241, brand:228, product:129, clean_capital:86, lobby:41, hoard:28, term_sheet:7
- turn 19: stabilize:464, roadshow:201, brand:177, product:162, clean_capital:47, hoard:42, lobby:41, sell_inputs:28
- turn 20: stabilize:498, brand:206, product:171, roadshow:118, sell_inputs:70, hire:58, lobby:41, clean_capital:24
- turn 21: stabilize:432, brand:198, product:157, roadshow:134, hire:94, sell_inputs:49, exit_now:42, lobby:34
- turn 22: stabilize:517, brand:209, product:202, roadshow:129, exit_now:42, clean_capital:28, lobby:22, hoard:22
- turn 23: stabilize:540, product:148, brand:137, exit_now:127, roadshow:70, clean_capital:70, lobby:22, sell_inputs:22
- turn 24: stabilize:449, product:264, brand:159, roadshow:95, hire:73, clean_capital:49, sell_inputs:43, lobby:22
- turn 25: stabilize:512, product:238, brand:122, exit_now:85, roadshow:60, hire:58, clean_capital:38, sell_inputs:31
- turn 26: stabilize:503, product:144, exit_now:138, brand:125, term_sheet:123, exit_prepare:85, fake_traction:29, clean_capital:29
- turn 27: stabilize:517, product:250, brand:231, exit_prepare:85, fake_traction:42, expand:19, sell_inputs:18, term_sheet:17
- turn 28: stabilize:483, product:278, brand:216, exit_prepare:75, expand:44, hire:29, lobby:19, sell_inputs:18
- turn 29: stabilize:519, product:254, brand:192, fake_traction:62, exit_prepare:52, hire:48, expand:44, sell_inputs:10
- turn 30: stabilize:561, product:248, brand:205, exit_prepare:92, expand:37, fake_traction:35, hire:10, sell_inputs:7
- turn 31: stabilize:563, product:267, brand:192, exit_prepare:92, term_sheet:42, expand:37, sell_inputs:7
- turn 32: stabilize:514, product:205, brand:198, term_sheet:92, exit_prepare:71, hire:43, fake_traction:36, expand:20
- turn 33: stabilize:522, brand:238, product:214, hire:80, exit_prepare:68, fake_traction:42, expand:15, lobby:14
- turn 34: stabilize:543, brand:253, product:208, term_sheet:91, exit_prepare:72, lobby:14, fake_traction:12, sell_inputs:7
- turn 35: stabilize:524, brand:179, term_sheet:130, exit_now:123, product:102, exit_prepare:75, lobby:29, fake_traction:17
- turn 36: stabilize:548, product:230, brand:184, exit_prepare:84, lobby:41, hoard:32, hire:30, exit_now:17
- turn 37: stabilize:495, product:234, brand:202, exit_prepare:84, hire:72, lobby:41, sell_inputs:32, hedge:29
- turn 38: stabilize:624, product:237, brand:136, roadshow:114, lobby:41, sell_inputs:32, expand:11, hire:5
- turn 39: stabilize:669, product:226, brand:162, roadshow:85, lobby:41, expand:11, clean_capital:6
- turn 40: stabilize:601, product:228, brand:191, hire:75, roadshow:51, lobby:34, expand:11, hedge:9
- turn 41: stabilize:492, brand:191, product:158, hire:154, roadshow:133, lobby:27, expand:21, hoard:10
- turn 42: stabilize:586, brand:211, product:132, roadshow:130, hire:62, lobby:27, hedge:15, expand:10
- turn 43: stabilize:599, brand:177, product:175, roadshow:107, hire:71, exit_now:42, lobby:12, sell_inputs:10
- turn 44: stabilize:585, brand:198, product:197, roadshow:91, hire:47, exit_now:30, patent:20, hoard:18
- turn 45: stabilize:556, product:181, brand:174, roadshow:158, hire:72, patent:27, sell_inputs:18, exit_prepare:7
- turn 46: stabilize:557, roadshow:190, brand:184, product:178, hire:47, patent:19, sell_inputs:18, exit_prepare:7
- turn 47: stabilize:557, roadshow:228, product:154, brand:134, hire:73, hoard:40, exit_prepare:7, clean_capital:7
- turn 48: stabilize:565, brand:209, roadshow:155, product:117, hire:107, sell_inputs:40, exit_prepare:7
- turn 49: stabilize:477, brand:266, roadshow:194, product:108, hire:100, sell_inputs:40, hedge:8, exit_prepare:7
- turn 50: stabilize:603, brand:293, product:134, roadshow:63, hire:58, term_sheet:42, exit_prepare:7
- turn 51: stabilize:614, brand:197, term_sheet:120, product:104, roadshow:82, hire:55, exit_prepare:14, expand:7
- turn 52: stabilize:560, brand:217, term_sheet:122, roadshow:101, product:78, hire:66, exit_prepare:27, lobby:24
- turn 53: stabilize:552, brand:263, hire:140, product:67, exit_prepare:49, roadshow:42, lobby:36, term_sheet:30
- turn 54: stabilize:643, brand:238, hire:95, product:71, exit_prepare:42, lobby:41, exit_now:36, expand:30
- turn 55: stabilize:615, brand:211, hire:113, term_sheet:66, product:52, exit_prepare:49, lobby:41, roadshow:28
- turn 56: stabilize:620, brand:222, hire:162, exit_prepare:60, product:44, lobby:41, fake_traction:24, expand:16
- turn 57: stabilize:579, brand:280, hire:168, exit_prepare:60, lobby:34, fake_traction:24, expand:23, product:15
- turn 58: stabilize:534, brand:180, exit_prepare:152, hire:125, term_sheet:117, diligence_leak:29, fake_traction:22, lobby:12
- turn 59: stabilize:597, brand:241, exit_prepare:145, hire:103, exit_now:45, diligence_leak:24, fake_traction:13, lobby:10
- turn 60: stabilize:632, brand:148, exit_prepare:133, hire:98, exit_now:83, lobby:15, diligence_leak:12, hedge:7
- turn 61: stabilize:580, brand:149, exit_prepare:118, exit_now:108, hire:90, product:5, diligence_leak:5
- turn 62: stabilize:667, exit_prepare:118, brand:82, hire:38, exit_now:20, term_sheet:10, expand:7, product:5
- turn 63: stabilize:578, brand:140, exit_prepare:111, term_sheet:36, exit_now:32, hire:25, product:5
- turn 64: stabilize:544, brand:131, exit_prepare:100, exit_now:80, hire:35, term_sheet:5

## Quarter action counts

- quarter 1: product:3678, stabilize:835, subsidized_dump:808, brand:782, sell_inputs:762, clean_capital:545, hoard:450, hire:441
- quarter 2: roadshow:2709, stabilize:2518, product:2052, clean_capital:824, brand:552, term_sheet:282, subsidized_dump:194, lobby:129
- quarter 3: stabilize:3753, brand:1490, product:1366, roadshow:1112, clean_capital:400, hire:332, sell_inputs:325, lobby:252
- quarter 4: stabilize:4172, product:1884, brand:1481, exit_prepare:559, term_sheet:274, exit_now:249, expand:233, fake_traction:221
- quarter 5: stabilize:4526, product:1679, brand:1545, exit_prepare:383, hire:276, lobby:255, roadshow:250, term_sheet:236
- quarter 6: stabilize:4497, brand:1478, product:1292, roadshow:1192, hire:633, sell_inputs:96, patent:83, exit_now:72
- quarter 7: stabilize:4684, brand:1907, hire:789, product:658, roadshow:511, term_sheet:380, exit_prepare:255, lobby:190
- quarter 8: stabilize:4711, brand:1351, exit_prepare:937, hire:682, exit_now:375, term_sheet:168, diligence_leak:77, lobby:71

## Quarter event counts

- quarter 1: rate_shock:225, regulatory_enforcement:62
- quarter 2: rate_shock:114, regulatory_enforcement:65, demand_boom:27, demand_backlash:19
- quarter 3: demand_backlash:93, supply_crunch:77, regulatory_enforcement:53, demand_boom:21, rate_shock:7
- quarter 4: regulatory_enforcement:108, demand_backlash:103, rate_shock:91, demand_boom:50
- quarter 5: rate_shock:98, demand_backlash:87, regulatory_enforcement:44, demand_boom:11
- quarter 6: regulatory_enforcement:64, demand_backlash:25, rate_shock:18, demand_boom:12
- quarter 7: regulatory_enforcement:60, demand_backlash:20, rate_shock:14, demand_boom:5
- quarter 8: regulatory_enforcement:63, rate_shock:14, demand_backlash:7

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
- turn 11: closed:193, opening:7
- turn 12: closed:186, opening:14
- turn 13: closed:171, open:14, opening:15
- turn 14: closed:163, open:24, opening:13
- turn 15: closed:153, open:24, opening:23
- turn 16: closed:138, closing:8, open:24, opening:30
- turn 17: closed:131, open:24, opening:45
- turn 18: closed:131, open:39, opening:30
- turn 19: closed:131, open:39, opening:30
- turn 20: closed:131, open:47, opening:22
- turn 21: closed:131, closing:7, open:62
- turn 22: closed:131, open:69
- turn 23: closed:131, closing:13, open:56
- turn 24: closed:131, closing:8, open:61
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
- turn 37: closed:184, closing:16
- turn 38: closed:195, opening:5
- turn 39: closed:195, opening:5
- turn 40: closed:188, opening:12
- turn 41: closed:188, opening:12
- turn 42: closed:188, open:12
- turn 43: closed:188, open:12
- turn 44: closed:188, frothy:12
- turn 45: closed:188, frothy:12
- turn 46: closed:188, frothy:12
- turn 47: closed:188, frothy:5, open:7
- turn 48: closed:188, frothy:5, open:7
- turn 49: closed:181, frothy:12, opening:7
- turn 50: closed:161, frothy:12, open:10, opening:17
- turn 51: closed:146, frothy:12, open:27, opening:15
- turn 52: closed:146, frothy:15, open:39
- turn 53: closed:146, frothy:39, open:15
- turn 54: closed:135, frothy:44, open:10, opening:11
- turn 55: closed:135, frothy:54, opening:11
- turn 56: closed:135, frothy:54, opening:11
- turn 57: frothy:54, open:146
- turn 58: frothy:54, open:146
- turn 59: frothy:54, open:146
- turn 60: frothy:54, open:146
- turn 61: frothy:54, open:146
- turn 62: frothy:55, open:135
- turn 63: frothy:55, open:135
- turn 64: frothy:45, open:135

## Market state by turn

- turn 1: sentiment 5.4, appetite 5.6, trust 5.6, scandal 0.3, rates 3.0, diligence 4.0, supply 1.2
- turn 2: sentiment 5.8, appetite 4.7, trust 5.6, scandal 0.7, rates 3.8, diligence 3.9, supply 1.1
- turn 3: sentiment 6.2, appetite 4.6, trust 5.7, scandal 1.2, rates 3.8, diligence 3.9, supply 2.4
- turn 4: sentiment 6.7, appetite 5.3, trust 5.7, scandal 1.6, rates 3.8, diligence 3.9, supply 2.2
- turn 5: sentiment 6.9, appetite 5.5, trust 5.8, scandal 1.9, rates 3.9, diligence 3.9, supply 2.1
- turn 6: sentiment 7.1, appetite 5.5, trust 5.9, scandal 2.1, rates 4.1, diligence 4.0, supply 2.0
- turn 7: sentiment 7.1, appetite 5.6, trust 6.1, scandal 2.4, rates 4.1, diligence 3.9, supply 3.1
- turn 8: sentiment 7.1, appetite 5.4, trust 6.3, scandal 2.6, rates 4.4, diligence 4.5, supply 2.9
- turn 9: sentiment 7.7, appetite 5.7, trust 6.5, scandal 2.7, rates 4.4, diligence 4.7, supply 2.8
- turn 10: sentiment 8.1, appetite 5.5, trust 6.2, scandal 2.8, rates 4.8, diligence 5.0, supply 2.7
- turn 11: sentiment 8.6, appetite 5.6, trust 6.4, scandal 2.9, rates 4.9, diligence 5.3, supply 2.6
- turn 12: sentiment 8.8, appetite 5.7, trust 6.4, scandal 3.1, rates 5.0, diligence 5.6, supply 2.4
- turn 13: sentiment 9.1, appetite 5.6, trust 6.3, scandal 3.2, rates 5.1, diligence 6.0, supply 2.3
- turn 14: sentiment 9.6, appetite 6.0, trust 6.4, scandal 3.4, rates 5.2, diligence 6.5, supply 2.3
- turn 15: sentiment 9.7, appetite 6.1, trust 6.3, scandal 3.7, rates 5.3, diligence 6.9, supply 3.1
- turn 16: sentiment 9.7, appetite 6.2, trust 6.3, scandal 4.0, rates 5.3, diligence 7.8, supply 2.9
- turn 17: sentiment 9.6, appetite 6.0, trust 5.8, scandal 4.3, rates 5.4, diligence 8.1, supply 2.8
- turn 18: sentiment 9.6, appetite 6.0, trust 5.5, scandal 4.6, rates 5.4, diligence 8.5, supply 2.9
- turn 19: sentiment 9.6, appetite 6.0, trust 5.4, scandal 4.9, rates 5.4, diligence 8.7, supply 3.0
- turn 20: sentiment 9.5, appetite 5.8, trust 5.2, scandal 5.4, rates 5.5, diligence 8.8, supply 2.8
- turn 21: sentiment 9.4, appetite 5.6, trust 5.1, scandal 5.7, rates 5.5, diligence 8.8, supply 2.6
- turn 22: sentiment 9.4, appetite 5.6, trust 5.0, scandal 6.1, rates 5.6, diligence 9.0, supply 2.7
- turn 23: sentiment 9.2, appetite 5.5, trust 4.7, scandal 6.5, rates 5.6, diligence 9.0, supply 2.7
- turn 24: sentiment 9.1, appetite 5.6, trust 4.6, scandal 6.9, rates 5.6, diligence 9.2, supply 2.7
- turn 25: sentiment 9.1, appetite 5.4, trust 4.4, scandal 7.3, rates 5.6, diligence 9.3, supply 2.7
- turn 26: sentiment 8.9, appetite 5.4, trust 4.3, scandal 7.5, rates 5.6, diligence 9.4, supply 2.7
- turn 27: sentiment 8.8, appetite 5.5, trust 4.2, scandal 7.8, rates 5.8, diligence 9.5, supply 2.6
- turn 28: sentiment 8.9, appetite 5.2, trust 4.0, scandal 8.0, rates 6.0, diligence 9.5, supply 2.5
- turn 29: sentiment 9.0, appetite 5.2, trust 4.0, scandal 8.1, rates 6.0, diligence 9.6, supply 2.4
- turn 30: sentiment 8.9, appetite 5.0, trust 4.0, scandal 8.3, rates 6.0, diligence 9.6, supply 2.3
- turn 31: sentiment 8.7, appetite 4.8, trust 3.9, scandal 8.5, rates 6.0, diligence 9.7, supply 2.1
- turn 32: sentiment 8.8, appetite 4.8, trust 3.9, scandal 8.6, rates 6.0, diligence 9.9, supply 2.0
- turn 33: sentiment 8.7, appetite 4.7, trust 3.9, scandal 8.8, rates 6.0, diligence 9.9, supply 2.0
- turn 34: sentiment 8.6, appetite 4.4, trust 3.8, scandal 9.0, rates 6.3, diligence 9.9, supply 1.8
- turn 35: sentiment 8.3, appetite 4.1, trust 3.8, scandal 9.1, rates 6.4, diligence 9.9, supply 1.7
- turn 36: sentiment 8.0, appetite 4.1, trust 3.7, scandal 9.2, rates 6.4, diligence 9.9, supply 1.9
- turn 37: sentiment 7.7, appetite 3.9, trust 3.7, scandal 9.2, rates 6.4, diligence 9.8, supply 1.7
- turn 38: sentiment 7.5, appetite 3.7, trust 3.7, scandal 9.3, rates 6.4, diligence 9.8, supply 1.6
- turn 39: sentiment 7.2, appetite 3.7, trust 3.7, scandal 9.3, rates 6.4, diligence 9.8, supply 1.5
- turn 40: sentiment 7.0, appetite 3.5, trust 3.7, scandal 9.4, rates 6.4, diligence 9.8, supply 1.4
- turn 41: sentiment 6.8, appetite 3.4, trust 3.8, scandal 9.3, rates 6.4, diligence 9.7, supply 1.3
- turn 42: sentiment 6.6, appetite 3.3, trust 3.9, scandal 9.2, rates 6.4, diligence 9.7, supply 1.2
- turn 43: sentiment 6.5, appetite 3.2, trust 4.0, scandal 9.1, rates 6.4, diligence 9.6, supply 1.1
- turn 44: sentiment 6.3, appetite 3.1, trust 4.1, scandal 9.1, rates 6.4, diligence 9.6, supply 1.1
- turn 45: sentiment 6.2, appetite 3.1, trust 4.0, scandal 9.1, rates 6.3, diligence 9.6, supply 1.0
- turn 46: sentiment 6.1, appetite 3.1, trust 4.0, scandal 9.1, rates 6.3, diligence 9.6, supply 0.9
- turn 47: sentiment 6.0, appetite 3.1, trust 4.1, scandal 9.0, rates 6.3, diligence 9.6, supply 1.1
- turn 48: sentiment 5.8, appetite 3.1, trust 4.0, scandal 9.0, rates 6.3, diligence 9.7, supply 1.0
- turn 49: sentiment 5.6, appetite 3.1, trust 4.6, scandal 8.8, rates 6.3, diligence 9.6, supply 0.9
- turn 50: sentiment 5.4, appetite 3.1, trust 5.0, scandal 8.5, rates 6.2, diligence 9.4, supply 0.8
- turn 51: sentiment 5.2, appetite 3.1, trust 4.9, scandal 8.3, rates 6.2, diligence 9.3, supply 0.7
- turn 52: sentiment 5.1, appetite 3.0, trust 5.1, scandal 8.1, rates 6.2, diligence 9.1, supply 0.7
- turn 53: sentiment 5.0, appetite 2.9, trust 5.5, scandal 7.9, rates 6.2, diligence 8.8, supply 0.6
- turn 54: sentiment 4.8, appetite 2.9, trust 5.8, scandal 7.6, rates 6.2, diligence 8.5, supply 0.6
- turn 55: sentiment 4.6, appetite 2.8, trust 6.2, scandal 7.5, rates 6.2, diligence 8.2, supply 0.5
- turn 56: sentiment 4.5, appetite 2.9, trust 6.0, scandal 7.3, rates 6.1, diligence 8.0, supply 0.5
- turn 57: sentiment 4.3, appetite 2.8, trust 6.4, scandal 7.1, rates 6.1, diligence 7.6, supply 0.4
- turn 58: sentiment 4.2, appetite 2.8, trust 6.7, scandal 7.4, rates 6.1, diligence 7.3, supply 0.4
- turn 59: sentiment 4.0, appetite 2.8, trust 7.2, scandal 7.6, rates 6.1, diligence 7.1, supply 0.3
- turn 60: sentiment 3.8, appetite 2.7, trust 7.6, scandal 7.6, rates 6.1, diligence 6.8, supply 0.3
- turn 61: sentiment 3.7, appetite 2.7, trust 8.1, scandal 7.6, rates 6.1, diligence 6.4, supply 0.2
- turn 62: sentiment 3.1, appetite 2.4, trust 8.1, scandal 7.8, rates 6.1, diligence 6.5, supply 0.2
- turn 63: sentiment 3.0, appetite 2.4, trust 8.4, scandal 7.7, rates 6.0, diligence 6.3, supply 0.1
- turn 64: sentiment 2.6, appetite 2.0, trust 8.7, scandal 7.7, rates 6.1, diligence 6.8, supply 0.1

## Toxic debt and risk distributions

- clean_growth: toxic debt avg 75.9, p90 129.1; risk avg 2.0, p90 4.0
- toxic_blitz: toxic debt avg 78.7, p90 145.9; risk avg 4.1, p90 7.7
- patent_sleeper: toxic debt avg 61.1, p90 143.6; risk avg 6.1, p90 10.5
- hoarder_supply_shark: toxic debt avg 77.8, p90 138.0; risk avg 3.5, p90 6.0
- regulator_diligence_shark: toxic debt avg 83.1, p90 140.9; risk avg 3.1, p90 5.2
- lean_operator: toxic debt avg 57.2, p90 151.6; risk avg 1.5, p90 3.5
- price_war_griefer: toxic debt avg 92.1, p90 137.0; risk avg 2.1, p90 3.5
- exit_timer: toxic debt avg 67.9, p90 136.7; risk avg 6.0, p90 9.2

## Suspected dominant strategies

- clean_growth: 41.5% win rate, balance smell.
- hoarder_supply_shark: 39.1% win rate, balance smell.
- regulator_diligence_shark: 25.2% win rate, viable.

## Why players lost

- clean_growth: default:86
- toxic_blitz: default:103, outscored:8, penalties:19
- patent_sleeper: default:54, penalties:83
- hoarder_supply_shark: default:66, outscored:29
- regulator_diligence_shark: default:69, outscored:41
- lean_operator: default:57, outscored:79
- price_war_griefer: default:109, outscored:37
- exit_timer: default:92, outscored:68

## Rough action ROI

- accelerated_moat: avg final score after use 2.4; uses 76
- blitz_expand: avg final score after use 114.1; uses 296
- brand: avg final score after use 145.7; uses 10586
- clean_capital: avg final score after use -342.6; uses 1877
- diligence_leak: avg final score after use 537.0; uses 94
- exit_now: avg final score after use 577.8; uses 1108
- exit_prepare: avg final score after use -254.4; uses 2218
- expand: avg final score after use 1286.2; uses 437
- fake_traction: avg final score after use 316.6; uses 434
- hedge: avg final score after use -164.9; uses 121
- hire: avg final score after use -5.5; uses 3457
- hoard: avg final score after use -180.6; uses 837
- lobby: avg final score after use 316.4; uses 1245
- patent: avg final score after use 32.2; uses 375
- product: avg final score after use 342.8; uses 12654
- roadshow: avg final score after use -79.6; uses 5858
- rollup_acquisition: avg final score after use 114.1; uses 148
- sell_inputs: avg final score after use -184.3; uses 1498
- stabilize: avg final score after use -424.6; uses 29696
- subsidized_dump: avg final score after use -121.6; uses 1002
- term_sheet: avg final score after use 545.8; uses 1451
- toxic_capital: avg final score after use -153.9; uses 257

## Dead actions underused by bots

- None under the 2%-of-games threshold.

## Read

- This is a dumb-bot smoke test, not solved balance.
- The useful question is whether each archetype has a conversion path the engine can express.
- Any bot above 35% of appearances deserves suspicion before celebration.
