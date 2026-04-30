# Agent Feedback

Initial blind-state check: before API JSON was provided, all role agents refused to invent a move or asked for state/legal actions. That is a good sign: agents treated legal actions as source of truth.

## Clean Growth

Understood actions: yes. Cost, legality, requirements, public/private summaries, risk warnings, targets, and categories were enough to play without rules docs.

Strategy felt clear: build real fundamentals with `product`/`expand`, avoid toxic shortcuts, prepare with `term_sheet`, and exit when the window was good enough.

Useful fields: `exit_window_state`, `exit_window_score`, `exit_window_trend`, `warning`, `queued_event`, `cash`, `quality`, `capacity`, `last_reported_units`, `risk_band`, `debt_band`, `prepared_exit`, and rival `buyer_process`.

Confusing or missing: hedge category mapping was inferred, not explicit. Posture effects were too vague.

Unavailable actions: reasons were clear, especially `exit_now`, `term_sheet`, `sell_inputs`, and `diligence_leak`.

## Toxic Blitz

Understood actions: yes. The metadata supported a clear toxic plan without source access.

Strategy felt clear: take `toxic_capital` early, lock `term_sheet`, use `fake_traction` only if stranded, and `exit_now` before diligence/scandal/rates catch up.

Useful fields: `exit_window_state`, `exit_window_score`, `exit_window_trend`, `investor_appetite`, `capital_heat`, `buyer_diligence`, `scandal_pressure`, `warning`, `queued_event`, `cash`, `toxic_debt`, `prepared_exit`, `term_sheet_turns`, `risk`, `fake_exposure`, and `diligence_hits`.

Confusing or missing: exact posture impact was opaque. `term_sheet_turns` expiry timing could be clearer. `hedge` needs a schema example for categories.

Unavailable actions: clear.

## Exit Timer

Understood actions: yes. `roadshow -> term_sheet -> exit_now` was easy to infer from the API.

Strategy felt clear: forecast/read the window, prepare when opening, exit when open and before queued shocks.

Useful fields: `exit_window_state`, `exit_window_score`, `exit_window_trend`, `exit_forecast`, `prepared_exit`, `term_sheet_turns`, `warning`, `queued_event`, cash, and rival `buyer_process`.

Confusing or missing: the API did not make it obvious whether waiting one more turn after `open` was worth the risk. Premium posture felt plausible but not transparent.

Unavailable actions: clear.

## Hoarder

Understood actions: yes. The `sell_inputs` requirements and illegal reason made the supply loop legible.

Strategy felt clear: hoard to create supply pressure, sell when input prices made it profitable, hoard again into demand, then pivot to `term_sheet` and `exit_now`.

Useful fields: `inventory`, `cash`, `input_cost`, `supply_pressure`, `warning`, `queued_event`, `exit_window_state`, `exit_window_trend`, `prepared_exit`, `term_sheet_turns`, rival `buyer_process`, and `exited`.

Confusing or missing: exact `sell_inputs` payout, posture effects, term-sheet boost/duration, and hoarding regulatory risk were fuzzy.

Unavailable actions: clear. The agent wanted a “sell more/all inputs” option before exit.

## Regulator/Diligence

Understood actions: yes. Targets, requirements, and risk warnings were enough to choose a leak only once toxic looked dirty.

Strategy felt clear: raise clean capital, prepare exit, watch public dirt, leak against the risky buyer-process rival, then exit cleanly.

Useful fields: `legal_actions.reason`, `targets`, rival `buyer_process`, `prepared_exit`, `risk_band`, `debt_band`, `visible_scandals`, `reported_growth_signal`, own `cash`, `term_sheet_turns`, `opponents_exposed`, and world window fields.

Confusing or missing: diligence leak odds/effect were vague. The role wanted sharper regulator-flavored actions such as formal investigation or blocking an exit.

Unavailable actions: clear.

## V4 Addendum

V4 should reduce agent confusion around exit timing. Agents can now see buyer-process stage, remaining turns, expected haircut, posture effects, hedge category, and compact history orders directly in JSON. The remaining weak spot for future playtests is not legibility; it is whether price-war/dumping has enough payoff for a human or agent to choose it outside a gimmick line.

## V4.1 Addendum

Agents now get explicit lifecycle signals: build phase, buyer-process phase, exit-window phase, earliest legal turns, timing blocks, and raw versus effective market scores. That should make longform play more legible. Watch for one new confusion point in live play: agents may over-roadshow or over-stabilize if they do not understand that waiting still risks missed-window penalties.

## V5 Addendum

Agents should now treat exits as a portfolio problem: bank offers, protect them from clawbacks, and decide whether a final-phase close beats the ledger. The useful fields are `offer_preview`, private exact `offers`, `current_clawback`, `phase_name`, `quarter`, and public `best_offer_band`.

Potential confusion: `exit_now` no longer always means “I am done.” Agents must read `offer_preview.would_end_player_turns`.

## V5.1 Addendum

Agents should stop reading `stabilize` as a free safe default. Private `operational_drift` and public drift bands now say when a company is going stale.

Price-war agents should track `disruption_score` privately and look for a bankable offer after disruption spikes. Exit-timer agents should track `process_quality`, because roadshow and term-sheet work now improve offer conversion instead of only nudging the macro window.
