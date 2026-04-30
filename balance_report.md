# The Exit Window V5.2 Due Diligence Repricing Balance Report

Games: 200
Seed: 999
Players per game: 6, sampled from 8 bot archetypes by deterministic seed.
Average game length: 63.74 turns.
Median game length: 64.00 turns.
Games reaching turn 64: 183/200 (91.5%).
Average first banked offer turn: 27.50.
Median first banked offer turn: 26.00.
Average first final exit turn: 59.89.
Median first final exit turn: 61.00.
Average final exit turn: 61.24.
Banked offers per game: 5.11.
Average offer clawback: 207.52.
Games with a banked offer before turn 40: 150/200 (75.0%).
Best banked offer beats current score in 402 player-results.
Roadshow share of actions: 8.3%.
Stabilize share of actions: 6.2%.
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

- clean_growth: 29/147 appearances = 19.7%; avg score -138.6; avg exit turn 61.30; default rate 65.3%
- toxic_blitz: 27/148 appearances = 18.2%; avg score -129.6; avg exit turn 56.71; default rate 75.0%
- patent_sleeper: 27/150 appearances = 18.0%; avg score -68.3; avg exit turn 59.73; default rate 50.0%
- hoarder_supply_shark: 21/156 appearances = 13.5%; avg score -392.5; avg exit turn 63.00; default rate 62.2%
- regulator_diligence_shark: 35/147 appearances = 23.8%; avg score 32.8; avg exit turn 61.00; default rate 72.1%
- lean_operator: 10/146 appearances = 6.8%; avg score -119.1; avg exit turn 61.28; default rate 52.1%
- price_war_griefer: 36/146 appearances = 24.7%; avg score -58.3; avg exit turn 56.50; default rate 74.7%
- exit_timer: 15/160 appearances = 9.4%; avg score -216.3; avg exit turn 61.27; default rate 61.3%

## Red flags

- toxic_blitz stabilize share is high at 37.9%.
- toxic_blitz default rate is above 70% at 75.0%.
- regulator_diligence_shark default rate is above 70% at 72.1%.
- price_war_griefer default rate is above 70% at 74.7%.

## Event frequencies

- rate_shock: 447 (37.3%)
- regulatory_enforcement: 399 (33.3%)
- demand_backlash: 221 (18.4%)
- demand_boom: 84 (7.0%)
- supply_crunch: 48 (4.0%)

## First timing distributions

- first term_sheet by game: turn 12:7, turn 13:37, turn 14:21, turn 15:17, turn 16:22, turn 17:14, turn 26:11, turn 27:21
- first exit_now by game: turn 21:7, turn 22:3, turn 23:10, turn 25:7, turn 26:91, turn 35:11, turn 36:21

## Offer ledger by bot

- clean_growth: banked offers 116, final exits 44, avg clawback 105.8
- toxic_blitz: banked offers 97, final exits 17, avg clawback 74.2
- patent_sleeper: banked offers 161, final exits 22, avg clawback 115.7
- hoarder_supply_shark: banked offers 116, final exits 10, avg clawback 246.1
- regulator_diligence_shark: banked offers 117, final exits 34, avg clawback 344.3
- lean_operator: banked offers 150, final exits 47, avg clawback 173.9
- price_war_griefer: banked offers 135, final exits 10, avg clawback 425.9
- exit_timer: banked offers 129, final exits 49, avg clawback 165.6

## Agency metrics by bot

- clean_growth: stabilize share 5.3%; avg drift 1.7; avg/max disruption 0.0/0.0; avg/max process quality 3.4/6.0; avg diligence credit 0.0; avg moat 0.0; inventory cap hits 0
- toxic_blitz: stabilize share 37.9%; avg drift 18.3; avg/max disruption 0.0/0.0; avg/max process quality 2.6/6.0; avg diligence credit 0.0; avg moat 0.0; inventory cap hits 0
- patent_sleeper: stabilize share 0.3%; avg drift 0.1; avg/max disruption 0.0/0.0; avg/max process quality 3.6/6.0; avg diligence credit 0.0; avg moat 4.4; inventory cap hits 0
- hoarder_supply_shark: stabilize share 2.9%; avg drift 0.2; avg/max disruption 0.0/0.0; avg/max process quality 1.5/4.0; avg diligence credit 0.0; avg moat 0.0; inventory cap hits 0
- regulator_diligence_shark: stabilize share 0.3%; avg drift 0.0; avg/max disruption 0.0/0.0; avg/max process quality 2.6/6.0; avg diligence credit 19.7; avg moat 0.0; inventory cap hits 0
- lean_operator: stabilize share 1.3%; avg drift 0.0; avg/max disruption 0.0/0.0; avg/max process quality 2.6/6.0; avg diligence credit 0.0; avg moat 0.0; inventory cap hits 0
- price_war_griefer: stabilize share 0.3%; avg drift 0.0; avg/max disruption 40.6/109.4; avg/max process quality 5.2/6.0; avg diligence credit 0.0; avg moat 0.0; inventory cap hits 0
- exit_timer: stabilize share 1.9%; avg drift 0.3; avg/max disruption 0.0/0.0; avg/max process quality 2.9/6.0; avg diligence credit 0.0; avg moat 0.0; inventory cap hits 0

## Offer repricing by bot

- clean_growth: dirty lock drag 0.139; static dirty clawback 7.4; delta clawback 102.1; extra leak clawback 0.0; moat protection 0.00; successful leaks 0; leak-repriced offers 0; locked-to-final spread -10.3
- toxic_blitz: dirty lock drag 0.199; static dirty clawback 28.5; delta clawback 49.3; extra leak clawback 0.0; moat protection 0.00; successful leaks 0; leak-repriced offers 0; locked-to-final spread -0.5
- patent_sleeper: dirty lock drag 0.174; static dirty clawback 17.1; delta clawback 149.4; extra leak clawback 0.0; moat protection 0.24; successful leaks 0; leak-repriced offers 0; locked-to-final spread 40.8
- hoarder_supply_shark: dirty lock drag 0.180; static dirty clawback 3.7; delta clawback 246.7; extra leak clawback 0.0; moat protection 0.00; successful leaks 0; leak-repriced offers 0; locked-to-final spread -33.6
- regulator_diligence_shark: dirty lock drag 0.156; static dirty clawback 15.2; delta clawback 336.8; extra leak clawback 0.0; moat protection 0.00; successful leaks 207; leak-repriced offers 0; locked-to-final spread 72.0
- lean_operator: dirty lock drag 0.136; static dirty clawback 7.1; delta clawback 169.7; extra leak clawback 0.0; moat protection 0.00; successful leaks 0; leak-repriced offers 0; locked-to-final spread 7.1
- price_war_griefer: dirty lock drag 0.184; static dirty clawback 18.9; delta clawback 443.2; extra leak clawback 12.1; moat protection 0.00; successful leaks 0; leak-repriced offers 7; locked-to-final spread 8.1
- exit_timer: dirty lock drag 0.144; static dirty clawback 8.1; delta clawback 160.8; extra leak clawback 0.0; moat protection 0.00; successful leaks 0; leak-repriced offers 0; locked-to-final spread 14.1

## Action frequencies

- clean_growth (9289): brand:4366, clean_capital:402, exit_now:116, exit_prepare:34, expand:102, hire:388, product:2532, roadshow:658, stabilize:490, term_sheet:201
- toxic_blitz (9348): blitz_expand:296, brand:3523, clean_capital:36, exit_now:97, lobby:170, product:452, roadshow:734, rollup_acquisition:148, stabilize:3546, term_sheet:198, toxic_capital:148
- patent_sleeper (9506): accelerated_moat:25, brand:1357, clean_capital:705, exit_now:161, hire:1745, patent:630, product:3825, roadshow:710, stabilize:33, term_sheet:315
- hoarder_supply_shark (9974): brand:4444, clean_capital:555, exit_now:116, hoard:923, lobby:1019, roadshow:780, sell_inputs:1618, stabilize:293, term_sheet:226
- regulator_diligence_shark (9306): brand:5981, clean_capital:366, diligence_leak:242, exit_now:117, hedge:81, hire:147, lobby:1466, roadshow:717, stabilize:24, term_sheet:165
- lean_operator (9216): brand:4262, clean_capital:342, exit_now:150, exit_prepare:37, hedge:187, product:3281, roadshow:603, stabilize:121, term_sheet:233
- price_war_griefer (9269): brand:4735, clean_capital:405, exit_now:135, product:222, roadshow:1249, stabilize:28, subsidized_dump:2115, term_sheet:199, toxic_capital:181
- exit_timer (10106): brand:2769, clean_capital:200, exit_now:129, exit_prepare:2197, fake_traction:186, product:3382, roadshow:867, stabilize:189, term_sheet:187

## Actions by turn

- turn 1: product:453, hoard:156, patent:150, toxic_capital:148, hire:147, subsidized_dump:146
- turn 2: product:449, sell_inputs:156, blitz_expand:148, brand:147, hire:147, subsidized_dump:146, accelerated_moat:7
- turn 3: product:534, hoard:156, blitz_expand:148, subsidized_dump:146, brand:105, patent:69, lobby:42
- turn 4: product:596, sell_inputs:156, rollup_acquisition:148, subsidized_dump:146, lobby:126, brand:21, patent:7
- turn 5: product:492, brand:284, sell_inputs:156, subsidized_dump:146, clean_capital:93, lobby:29
- turn 6: product:553, clean_capital:179, sell_inputs:156, brand:125, stabilize:111, subsidized_dump:37, patent:32, lobby:7
- turn 7: product:640, subsidized_dump:146, hoard:117, stabilize:111, lobby:109, brand:77
- turn 8: product:525, clean_capital:194, brand:145, sell_inputs:117, stabilize:111, hoard:39, subsidized_dump:37, lobby:32
- turn 9: product:479, roadshow:346, brand:150, stabilize:111, clean_capital:77, lobby:29, accelerated_moat:8
- turn 10: product:342, brand:260, roadshow:248, clean_capital:186, stabilize:111, patent:33, lobby:10, accelerated_moat:10
- turn 11: product:366, roadshow:296, brand:228, clean_capital:129, stabilize:111, toxic_capital:70
- turn 12: roadshow:368, product:343, brand:220, stabilize:111, clean_capital:98, patent:32, term_sheet:28
- turn 13: roadshow:363, brand:220, product:204, term_sheet:165, clean_capital:106, exit_prepare:71, stabilize:29, patent:28
- turn 14: roadshow:559, term_sheet:159, clean_capital:147, brand:110, toxic_capital:70, lobby:41, subsidized_dump:37, product:37
- turn 15: roadshow:470, brand:257, clean_capital:89, hoard:84, term_sheet:73, product:66, subsidized_dump:37, diligence_leak:34
- turn 16: brand:339, roadshow:277, stabilize:105, clean_capital:102, sell_inputs:84, term_sheet:79, product:71, diligence_leak:45
- turn 17: brand:428, clean_capital:146, roadshow:113, term_sheet:95, sell_inputs:90, stabilize:77, product:71, hedge:41
- turn 18: brand:482, product:218, roadshow:165, stabilize:96, lobby:47, subsidized_dump:37, hedge:34, exit_prepare:27
- turn 19: brand:522, product:158, roadshow:129, stabilize:115, clean_capital:95, subsidized_dump:65, lobby:59, exit_prepare:21
- turn 20: brand:529, product:215, stabilize:112, roadshow:104, subsidized_dump:65, hoard:61, clean_capital:50, lobby:41
- turn 21: brand:636, product:187, stabilize:121, sell_inputs:61, lobby:47, subsidized_dump:40, exit_now:28, clean_capital:27
- turn 22: brand:633, product:198, stabilize:109, sell_inputs:72, subsidized_dump:52, clean_capital:43, roadshow:39, fake_traction:14
- turn 23: brand:593, product:233, roadshow:101, exit_now:70, subsidized_dump:60, stabilize:51, lobby:27, diligence_leak:24
- turn 24: brand:588, product:258, clean_capital:68, subsidized_dump:52, roadshow:45, lobby:42, stabilize:34, patent:32
- turn 25: brand:582, product:273, stabilize:86, clean_capital:50, subsidized_dump:37, sell_inputs:27, hoard:26, fake_traction:24
- turn 26: exit_now:319, brand:310, term_sheet:186, product:95, exit_prepare:74, clean_capital:68, subsidized_dump:52, stabilize:44
- turn 27: brand:438, product:327, exit_prepare:80, stabilize:70, lobby:62, term_sheet:41, hire:38, subsidized_dump:37
- turn 28: brand:451, product:295, stabilize:97, exit_prepare:85, subsidized_dump:65, lobby:57, sell_inputs:37, fake_traction:28
- turn 29: brand:470, product:327, exit_prepare:61, stabilize:59, lobby:50, subsidized_dump:47, clean_capital:43, fake_traction:37
- turn 30: brand:477, product:355, exit_prepare:95, lobby:51, sell_inputs:49, subsidized_dump:44, stabilize:41, clean_capital:31
- turn 31: brand:479, product:317, lobby:90, exit_prepare:88, stabilize:75, sell_inputs:47, subsidized_dump:34, clean_capital:27
- turn 32: brand:446, product:293, stabilize:96, exit_prepare:81, lobby:66, term_sheet:61, subsidized_dump:52, hire:31
- turn 33: brand:490, product:280, exit_prepare:100, subsidized_dump:79, lobby:75, clean_capital:57, stabilize:54, sell_inputs:31
- turn 34: brand:538, product:285, exit_prepare:98, lobby:73, stabilize:43, clean_capital:41, subsidized_dump:37, sell_inputs:33
- turn 35: brand:429, exit_now:186, term_sheet:182, exit_prepare:108, stabilize:103, product:83, clean_capital:43, subsidized_dump:38
- turn 36: brand:559, product:189, stabilize:112, exit_prepare:98, hire:57, subsidized_dump:47, exit_now:41, clean_capital:33
- turn 37: brand:602, product:216, stabilize:109, exit_prepare:76, subsidized_dump:70, clean_capital:53, hire:37, term_sheet:20
- turn 38: brand:706, product:205, stabilize:121, roadshow:73, hire:32, clean_capital:27, patent:22, hedge:7
- turn 39: brand:715, product:196, stabilize:100, roadshow:79, hire:38, patent:29, lobby:20, hedge:12
- turn 40: brand:757, product:185, stabilize:113, hire:59, roadshow:30, clean_capital:20, lobby:20, patent:10
- turn 41: brand:759, stabilize:113, product:110, roadshow:108, hire:54, lobby:43, clean_capital:13
- turn 42: brand:740, product:144, roadshow:102, hire:98, stabilize:97, hoard:10, clean_capital:6, patent:3
- turn 43: brand:756, product:162, hire:77, roadshow:70, stabilize:69, lobby:28, patent:17, clean_capital:11
- turn 44: brand:602, roadshow:231, product:167, patent:62, stabilize:59, clean_capital:31, lobby:24, sell_inputs:10
- turn 45: brand:634, roadshow:169, product:144, stabilize:77, patent:59, lobby:45, clean_capital:24, hoard:20
- turn 46: brand:540, roadshow:237, product:150, lobby:77, stabilize:60, hire:42, clean_capital:38, sell_inputs:26
- turn 47: brand:649, roadshow:212, product:127, lobby:51, stabilize:50, hire:32, hoard:28, sell_inputs:20
- turn 48: brand:663, roadshow:350, stabilize:52, product:34, lobby:28, sell_inputs:28, clean_capital:15, hire:14
- turn 49: brand:711, roadshow:236, stabilize:86, product:51, lobby:40, hire:32, sell_inputs:31, hoard:8
- turn 50: brand:702, roadshow:239, stabilize:90, hire:68, product:46, lobby:32, clean_capital:12, sell_inputs:11
- turn 51: brand:607, roadshow:176, product:96, stabilize:91, lobby:89, hire:76, term_sheet:42, clean_capital:15
- turn 52: brand:638, term_sheet:222, stabilize:69, roadshow:67, hire:58, product:52, lobby:49, clean_capital:27
- turn 53: brand:717, hire:98, product:79, lobby:73, roadshow:65, stabilize:62, exit_prepare:39, clean_capital:28
- turn 54: brand:694, stabilize:94, lobby:66, hire:65, product:61, roadshow:55, term_sheet:50, clean_capital:42
- turn 55: brand:619, stabilize:96, hire:82, exit_now:81, lobby:77, roadshow:75, clean_capital:57, exit_prepare:49
- turn 56: brand:671, lobby:134, hire:122, stabilize:81, product:70, exit_prepare:49, clean_capital:22, expand:17
- turn 57: brand:757, roadshow:77, product:77, lobby:75, stabilize:54, hire:51, exit_prepare:39, exit_now:29
- turn 58: brand:629, exit_prepare:133, product:86, hire:81, lobby:80, term_sheet:79, clean_capital:32, stabilize:29
- turn 59: brand:695, exit_prepare:154, hire:112, stabilize:57, lobby:49, clean_capital:45, product:37, term_sheet:7
- turn 60: brand:643, exit_prepare:127, hire:108, stabilize:88, product:65, lobby:62, clean_capital:29, exit_now:21
- turn 61: brand:599, exit_now:123, product:95, stabilize:88, exit_prepare:85, hire:85, lobby:40, term_sheet:17
- turn 62: brand:615, exit_prepare:92, product:84, stabilize:83, hire:80, lobby:43, clean_capital:20
- turn 63: brand:630, exit_prepare:105, hire:70, stabilize:63, product:53, exit_now:50, lobby:21, clean_capital:20
- turn 64: brand:619, exit_prepare:94, term_sheet:81, stabilize:57, product:47, clean_capital:32, lobby:19, hire:18

## Quarter action counts

- quarter 1: product:4242, subsidized_dump:950, brand:904, sell_inputs:741, hoard:468, clean_capital:466, lobby:345, stabilize:333
- quarter 2: roadshow:2927, product:1908, brand:1784, clean_capital:934, stabilize:588, term_sheet:504, toxic_capital:169, exit_prepare:119
- quarter 3: brand:4411, product:1538, stabilize:715, roadshow:696, clean_capital:464, subsidized_dump:408, lobby:311, sell_inputs:276
- quarter 4: brand:3653, product:2282, stabilize:568, exit_prepare:564, lobby:409, exit_now:370, subsidized_dump:368, term_sheet:328
- quarter 5: brand:4796, product:1639, stabilize:755, exit_prepare:480, clean_capital:285, subsidized_dump:271, hire:248, term_sheet:247
- quarter 6: brand:5343, roadshow:1479, product:1038, stabilize:577, hire:335, lobby:296, patent:186, clean_capital:158
- quarter 7: brand:5359, roadshow:930, stabilize:669, hire:601, lobby:560, product:503, term_sheet:314, clean_capital:208
- quarter 8: brand:5187, exit_prepare:829, hire:605, product:544, stabilize:519, lobby:389, exit_now:223, clean_capital:203

## Quarter event counts

- quarter 1: rate_shock:170, regulatory_enforcement:40
- quarter 2: regulatory_enforcement:109, demand_boom:45, rate_shock:23, demand_backlash:19
- quarter 3: demand_backlash:107, rate_shock:94, supply_crunch:40, regulatory_enforcement:37
- quarter 4: regulatory_enforcement:93, demand_backlash:64, rate_shock:27, demand_boom:12
- quarter 5: regulatory_enforcement:47, rate_shock:33, demand_backlash:20, demand_boom:10
- quarter 6: rate_shock:43, regulatory_enforcement:26, demand_backlash:6
- quarter 7: regulatory_enforcement:42, rate_shock:17, supply_crunch:8
- quarter 8: rate_shock:40, demand_boom:17, regulatory_enforcement:5, demand_backlash:5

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
- turn 12: closed:156, open:7, opening:37
- turn 13: closed:135, open:14, opening:51
- turn 14: closed:118, closing:7, open:30, opening:45
- turn 15: closed:115, closing:15, open:37, opening:33
- turn 16: closed:116, closing:11, open:44, opening:29
- turn 17: closed:116, closing:5, open:50, opening:29
- turn 18: closed:133, closing:11, open:48, opening:8
- turn 19: closed:144, closing:14, open:42
- turn 20: closed:144, closing:17, open:39
- turn 21: closed:158, open:42
- turn 22: closed:158, closing:15, open:27
- turn 23: closed:166, open:27, opening:7
- turn 24: closed:166, closing:7, open:27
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
- turn 37: closed:190, closing:10
- turn 38: closed:200
- turn 39: closed:200
- turn 40: closed:200
- turn 41: closed:200
- turn 42: closed:200
- turn 43: closed:200
- turn 44: closed:200
- turn 45: closed:200
- turn 46: closed:200
- turn 47: closed:200
- turn 48: closed:200
- turn 49: closed:200
- turn 50: closed:193, opening:7
- turn 51: closed:156, open:3, opening:41
- turn 52: closed:156, open:32, opening:12
- turn 53: closed:146, open:44, opening:10
- turn 54: closed:146, frothy:27, open:17, opening:10
- turn 55: closed:146, frothy:32, open:12, opening:10
- turn 56: closed:146, closing:10, frothy:44
- turn 57: frothy:44, open:156
- turn 58: frothy:44, open:156
- turn 59: frothy:44, open:156
- turn 60: frothy:44, open:156
- turn 61: frothy:44, open:156
- turn 62: frothy:27, open:156
- turn 63: frothy:27, open:156
- turn 64: frothy:27, open:156

## Market state by turn

- turn 1: sentiment 5.4, appetite 5.6, trust 5.6, scandal 0.3, rates 3.0, diligence 4.0, supply 1.2
- turn 2: sentiment 5.8, appetite 4.7, trust 5.6, scandal 0.7, rates 3.8, diligence 3.9, supply 1.1
- turn 3: sentiment 6.2, appetite 4.6, trust 5.8, scandal 1.1, rates 3.8, diligence 3.9, supply 2.4
- turn 4: sentiment 6.7, appetite 5.1, trust 5.9, scandal 1.7, rates 3.8, diligence 3.8, supply 2.2
- turn 5: sentiment 6.9, appetite 5.1, trust 5.9, scandal 1.9, rates 3.8, diligence 3.8, supply 2.1
- turn 6: sentiment 6.9, appetite 5.2, trust 6.1, scandal 2.1, rates 3.9, diligence 3.8, supply 2.0
- turn 7: sentiment 7.1, appetite 5.1, trust 6.4, scandal 2.3, rates 4.0, diligence 3.7, supply 2.9
- turn 8: sentiment 7.1, appetite 5.2, trust 6.5, scandal 2.6, rates 4.0, diligence 4.0, supply 3.1
- turn 9: sentiment 7.8, appetite 5.3, trust 6.9, scandal 2.6, rates 4.2, diligence 4.3, supply 3.0
- turn 10: sentiment 8.2, appetite 5.6, trust 7.1, scandal 2.7, rates 4.2, diligence 4.6, supply 2.8
- turn 11: sentiment 8.8, appetite 6.1, trust 7.4, scandal 2.9, rates 4.2, diligence 4.9, supply 2.7
- turn 12: sentiment 9.2, appetite 6.3, trust 7.2, scandal 3.1, rates 4.3, diligence 5.2, supply 2.6
- turn 13: sentiment 9.6, appetite 6.5, trust 7.2, scandal 3.2, rates 4.3, diligence 5.7, supply 2.5
- turn 14: sentiment 9.9, appetite 7.2, trust 7.1, scandal 3.8, rates 4.4, diligence 6.4, supply 2.3
- turn 15: sentiment 10.0, appetite 7.6, trust 7.0, scandal 4.6, rates 4.5, diligence 7.2, supply 3.0
- turn 16: sentiment 10.0, appetite 7.8, trust 6.8, scandal 5.5, rates 4.5, diligence 8.3, supply 3.0
- turn 17: sentiment 9.9, appetite 7.8, trust 6.3, scandal 6.2, rates 4.6, diligence 8.9, supply 2.9
- turn 18: sentiment 9.9, appetite 7.6, trust 6.1, scandal 6.8, rates 4.8, diligence 9.3, supply 2.8
- turn 19: sentiment 9.9, appetite 7.6, trust 5.9, scandal 7.1, rates 4.9, diligence 9.5, supply 2.7
- turn 20: sentiment 9.9, appetite 7.5, trust 5.8, scandal 7.5, rates 5.0, diligence 9.6, supply 3.1
- turn 21: sentiment 9.9, appetite 7.2, trust 5.7, scandal 7.9, rates 5.1, diligence 9.6, supply 2.9
- turn 22: sentiment 9.9, appetite 7.0, trust 5.2, scandal 8.2, rates 5.2, diligence 9.6, supply 2.8
- turn 23: sentiment 9.8, appetite 6.9, trust 5.1, scandal 8.5, rates 5.2, diligence 9.7, supply 2.7
- turn 24: sentiment 9.8, appetite 6.8, trust 5.1, scandal 8.8, rates 5.3, diligence 9.7, supply 2.8
- turn 25: sentiment 9.8, appetite 6.8, trust 4.8, scandal 9.0, rates 5.4, diligence 9.7, supply 2.9
- turn 26: sentiment 9.6, appetite 6.8, trust 4.6, scandal 9.1, rates 5.4, diligence 9.8, supply 2.7
- turn 27: sentiment 9.8, appetite 7.0, trust 4.4, scandal 9.3, rates 5.5, diligence 9.8, supply 2.7
- turn 28: sentiment 9.8, appetite 7.0, trust 4.0, scandal 9.6, rates 5.5, diligence 9.9, supply 2.7
- turn 29: sentiment 9.7, appetite 7.0, trust 3.8, scandal 9.7, rates 5.5, diligence 9.9, supply 2.9
- turn 30: sentiment 9.7, appetite 6.9, trust 3.7, scandal 9.8, rates 5.5, diligence 10.0, supply 2.9
- turn 31: sentiment 9.7, appetite 6.8, trust 3.5, scandal 9.8, rates 5.6, diligence 10.0, supply 2.8
- turn 32: sentiment 9.6, appetite 6.7, trust 3.4, scandal 9.9, rates 5.6, diligence 10.0, supply 2.9
- turn 33: sentiment 9.5, appetite 6.4, trust 3.3, scandal 9.9, rates 5.7, diligence 10.0, supply 2.8
- turn 34: sentiment 9.4, appetite 6.2, trust 3.2, scandal 9.9, rates 5.7, diligence 10.0, supply 2.8
- turn 35: sentiment 9.3, appetite 6.0, trust 3.0, scandal 10.0, rates 5.7, diligence 10.0, supply 2.6
- turn 36: sentiment 9.5, appetite 6.2, trust 2.9, scandal 10.0, rates 5.7, diligence 10.0, supply 2.5
- turn 37: sentiment 9.5, appetite 6.0, trust 2.9, scandal 10.0, rates 5.7, diligence 10.0, supply 2.4
- turn 38: sentiment 9.5, appetite 5.8, trust 2.9, scandal 10.0, rates 5.7, diligence 10.0, supply 2.3
- turn 39: sentiment 9.5, appetite 5.6, trust 3.0, scandal 10.0, rates 5.7, diligence 10.0, supply 2.1
- turn 40: sentiment 9.5, appetite 5.3, trust 3.1, scandal 10.0, rates 5.7, diligence 10.0, supply 2.0
- turn 41: sentiment 9.5, appetite 5.1, trust 3.4, scandal 10.0, rates 5.7, diligence 10.0, supply 1.9
- turn 42: sentiment 9.5, appetite 4.9, trust 3.7, scandal 10.0, rates 5.7, diligence 10.0, supply 1.9
- turn 43: sentiment 9.5, appetite 4.6, trust 3.8, scandal 9.9, rates 5.7, diligence 10.0, supply 1.7
- turn 44: sentiment 9.6, appetite 4.6, trust 4.1, scandal 9.9, rates 5.7, diligence 10.0, supply 1.7
- turn 45: sentiment 9.6, appetite 4.3, trust 4.0, scandal 9.9, rates 5.8, diligence 10.0, supply 1.7
- turn 46: sentiment 9.6, appetite 4.2, trust 4.1, scandal 9.8, rates 5.8, diligence 10.0, supply 1.6
- turn 47: sentiment 9.6, appetite 4.1, trust 4.2, scandal 9.8, rates 5.8, diligence 10.0, supply 1.7
- turn 48: sentiment 9.7, appetite 4.1, trust 4.2, scandal 9.8, rates 5.8, diligence 10.0, supply 1.6
- turn 49: sentiment 9.8, appetite 4.0, trust 4.8, scandal 9.6, rates 5.7, diligence 9.9, supply 1.6
- turn 50: sentiment 9.8, appetite 4.0, trust 4.8, scandal 9.5, rates 5.7, diligence 9.7, supply 1.4
- turn 51: sentiment 9.8, appetite 3.9, trust 5.2, scandal 9.4, rates 5.7, diligence 9.6, supply 1.3
- turn 52: sentiment 9.7, appetite 3.7, trust 5.4, scandal 9.2, rates 5.7, diligence 9.7, supply 1.3
- turn 53: sentiment 9.7, appetite 3.6, trust 6.0, scandal 9.1, rates 5.7, diligence 9.4, supply 1.3
- turn 54: sentiment 9.7, appetite 3.5, trust 6.0, scandal 9.0, rates 5.7, diligence 9.2, supply 1.2
- turn 55: sentiment 9.7, appetite 3.5, trust 6.0, scandal 8.8, rates 5.7, diligence 8.9, supply 1.1
- turn 56: sentiment 9.7, appetite 3.4, trust 6.1, scandal 8.7, rates 5.7, diligence 9.1, supply 1.1
- turn 57: sentiment 9.7, appetite 3.2, trust 6.4, scandal 8.5, rates 5.7, diligence 8.7, supply 1.1
- turn 58: sentiment 9.7, appetite 3.1, trust 7.2, scandal 8.2, rates 5.6, diligence 8.3, supply 1.0
- turn 59: sentiment 9.7, appetite 3.0, trust 7.8, scandal 8.0, rates 5.6, diligence 7.9, supply 0.9
- turn 60: sentiment 9.7, appetite 2.7, trust 8.0, scandal 7.8, rates 5.7, diligence 7.6, supply 0.8
- turn 61: sentiment 9.7, appetite 2.5, trust 8.2, scandal 7.7, rates 5.7, diligence 7.4, supply 0.8
- turn 62: sentiment 9.6, appetite 2.1, trust 8.3, scandal 8.3, rates 5.9, diligence 7.9, supply 0.8
- turn 63: sentiment 9.6, appetite 2.0, trust 8.6, scandal 8.3, rates 5.8, diligence 7.9, supply 0.7
- turn 64: sentiment 9.6, appetite 1.9, trust 9.3, scandal 8.4, rates 5.9, diligence 8.3, supply 0.6

## Toxic debt and risk distributions

- clean_growth: toxic debt avg 122.9, p90 217.6; risk avg 9.1, p90 17.5
- toxic_blitz: toxic debt avg 145.3, p90 228.8; risk avg 10.8, p90 14.2
- patent_sleeper: toxic debt avg 80.3, p90 242.9; risk avg 9.4, p90 16.0
- hoarder_supply_shark: toxic debt avg 116.2, p90 237.6; risk avg 12.2, p90 18.2
- regulator_diligence_shark: toxic debt avg 161.4, p90 255.9; risk avg 10.5, p90 14.5
- lean_operator: toxic debt avg 104.0, p90 218.3; risk avg 7.3, p90 14.5
- price_war_griefer: toxic debt avg 158.3, p90 238.8; risk avg 15.3, p90 23.3
- exit_timer: toxic debt avg 126.8, p90 234.5; risk avg 10.0, p90 16.0

## Suspected dominant strategies

- price_war_griefer: 24.7% win rate, viable.
- regulator_diligence_shark: 23.8% win rate, viable.
- clean_growth: 19.7% win rate, viable.
- No single bot cleared the 35% smell line in this run.

## Why players lost

- clean_growth: default:84, outscored:34
- toxic_blitz: default:111, penalties:10
- patent_sleeper: default:67, outscored:5, penalties:51
- hoarder_supply_shark: default:82, outscored:10, penalties:43
- regulator_diligence_shark: default:71, outscored:41
- lean_operator: default:66, outscored:47, penalties:23
- price_war_griefer: default:90, penalties:20
- exit_timer: default:90, outscored:39, penalties:16

## Rough action ROI

- accelerated_moat: avg final score after use 207.5; uses 25
- blitz_expand: avg final score after use -129.6; uses 296
- brand: avg final score after use -297.5; uses 31437
- clean_capital: avg final score after use -433.7; uses 3011
- diligence_leak: avg final score after use 916.7; uses 242
- exit_now: avg final score after use 471.7; uses 1021
- exit_prepare: avg final score after use -313.3; uses 2268
- expand: avg final score after use 791.3; uses 102
- fake_traction: avg final score after use -56.2; uses 186
- hedge: avg final score after use -76.9; uses 268
- hire: avg final score after use 114.0; uses 2280
- hoard: avg final score after use -360.4; uses 923
- lobby: avg final score after use 300.3; uses 2655
- patent: avg final score after use 9.9; uses 630
- product: avg final score after use 93.3; uses 13694
- roadshow: avg final score after use -86.9; uses 6318
- rollup_acquisition: avg final score after use -129.6; uses 148
- sell_inputs: avg final score after use -367.2; uses 1618
- stabilize: avg final score after use -747.7; uses 4724
- subsidized_dump: avg final score after use 531.1; uses 2115
- term_sheet: avg final score after use 480.9; uses 1724
- toxic_capital: avg final score after use -402.3; uses 329

## Dead actions underused by bots

- None under the 2%-of-games threshold.

## Read

- This is a dumb-bot smoke test, not solved balance.
- The useful question is whether each archetype has a conversion path the engine can express.
- Any bot above 35% of appearances deserves suspicion before celebration.
