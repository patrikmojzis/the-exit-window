"""Config knobs for The Exit Window.

The point of this file is not elegance. It is making balance assumptions easy to
sweep without spelunking through the engine.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class PricePosture:
    price: float
    appeal: float


@dataclass(frozen=True)
class GameConfig:
    min_players: int = 2
    max_players: int = 6
    max_turns: int = 64
    quarter_length: int = 8
    final_phase_start_turn: int = 56

    starting_cash: float = 14.0
    starting_capacity: int = 4
    starting_quality: int = 1
    starting_brand: int = 1
    starting_team: int = 2
    starting_inventory: int = 1
    starting_influence: int = 1

    demand_per_player: float = 5.2
    initial_capital_heat: float = 4.0
    initial_regulatory_heat: float = 1.0
    initial_public_trust: float = 5.4
    initial_market_sentiment: float = 5.0
    initial_investor_appetite: float = 5.0
    initial_rate_environment: float = 3.0
    initial_buyer_diligence: float = 4.0
    initial_input_cost: float = 1.0
    initial_wage_level: float = 1.0
    initial_exit_window_score: float = 3.95

    price_postures: dict[str, PricePosture] = field(
        default_factory=lambda: {
            "dump": PricePosture(price=2.5, appeal=1.85),
            "discount": PricePosture(price=3.0, appeal=1.25),
            "standard": PricePosture(price=4.0, appeal=1.0),
            "premium": PricePosture(price=5.2, appeal=0.72),
        }
    )

    expand_cost: float = 5.5
    expand_capacity_gain: int = 1
    product_cost: float = 2.5
    brand_cost: float = 2.0
    patent_cost: float = 13.0
    patent_delay: int = 8
    standard_patent_risk: float = 1.0
    hire_cost_per_wage: float = 1.4
    stabilize_cash_gain: float = 1.5
    stabilize_repeat_cash_gain: float = 0.0
    stabilize_stress_reduction: float = 1.0
    stabilize_repeat_stress_reduction: float = 0.0
    stabilize_repeat_window: int = 2
    stabilize_risk_reduction: float = 0.25
    operational_drift_score_penalty: float = 5.0
    operational_drift_haircut_drag: float = 0.022
    operational_drift_haircut_drag_cap: float = 0.28
    stabilize_drift_gain: float = 1.0
    non_stabilize_drift_recovery: float = 0.35
    stabilize_brand_decay_threshold: int = 3
    stabilize_brand_decay_amount: int = 1
    stabilize_trust_penalty: float = 0.03
    hedge_cost: float = 1.5

    clean_cash: float = 10.0
    clean_debt: float = 6.0
    clean_debt_service_rate: float = 0.075
    toxic_cash: float = 15.0
    toxic_debt: float = 9.0
    toxic_risk: float = 1.15
    toxic_stress: float = 0.25
    toxic_debt_service_rate: float = 0.08
    roadshow_cost: float = 3.0
    roadshow_sentiment: float = 0.35
    roadshow_appetite_gain: float = 0.15
    roadshow_buyer_diligence_gain: float = 0.10
    roadshow_forecast_bonus: float = 1.0
    term_sheet_cost: float = 4.5
    term_sheet_duration: int = 2
    term_sheet_score_bonus: float = 0.0
    term_sheet_sentiment_gain: float = 0.05
    term_sheet_buyer_diligence_gain: float = 0.25
    term_sheet_min_turn: int = 10
    offer_min_turn: int = 16
    buyer_stage_exclusive_turns: int = 4
    buyer_stage_diligence_turns: int = 4
    buyer_stage_closeable_turns: int = 4
    buyer_process_cooldown_after_offer: int = 8

    blitz_cost: float = 8.0
    blitz_capacity_gain: int = 3
    blitz_risk: float = 2.0
    blitz_stress: float = 1.0
    subsidized_dump_cost: float = 0.4
    subsidized_dump_appeal_bonus: float = 1.8
    subsidized_dump_margin_penalty: float = 0.08
    disruption_decay: float = 0.97
    subsidized_dump_disruption_base: float = 4.0
    subsidized_dump_disruption_market_share: float = 18.0
    subsidized_dump_disruption_rival_units: float = 0.20
    disruption_score_value: float = 9.0
    disruption_offer_lock_bonus_per_point: float = 0.008
    disruption_offer_lock_bonus_cap: float = 0.18
    disruption_haircut_bonus_per_point: float = 0.007
    disruption_haircut_bonus_cap: float = 0.16
    disruption_clawback_reduction_per_point: float = 0.002
    disruption_clawback_reduction_cap: float = 0.10
    disruption_backlash_risk_threshold: float = 120.0
    fake_traction_cost: float = 3.0
    fake_traction_units: float = 44.0
    fake_traction_risk: float = 1.0
    price_war_rival_margin_penalty: float = 0.70
    fake_traction_decay: float = 0.55
    fake_scandal_lag: float = 0.65
    accelerated_moat_cost: float = 12.0
    accelerated_moat_delay: int = 1
    accelerated_moat_risk: float = 4.0
    hoard_units: int = 4
    hoard_risk: float = 0.85
    hoard_supply_pressure: float = 0.42
    sell_inputs_units: int = 2
    sell_inputs_markup: float = 1.45
    diligence_leak_cost: float = 3.5
    diligence_leak_threshold: float = 4.0
    diligence_leak_brand_penalty: int = 3
    diligence_leak_risk_penalty: float = 2.75
    lobby_cost: float = 3.0
    lobby_regulatory_reduction: float = 2.0
    rollup_cost: float = 9.0
    rollup_capacity_gain: int = 4
    rollup_reported_units: float = 28.0
    rollup_risk: float = 0.85
    rollup_toxic_debt: float = 3.0

    event_threshold: float = 8.0
    quarter_event_budget: int = 2
    rate_shock_debt_service_rate: float = 0.08
    supply_crunch_surcharge: float = 1.5
    supply_pressure_input_multiplier: float = 0.20
    supply_pressure_competitor_penalty: float = 0.55
    talent_strike_wage_surcharge: float = 1.0
    regulatory_fine: float = 1.2

    stress_default_threshold: float = 26.0
    debt_default_threshold: float = 260.0
    emergency_financing_buffer: float = 2.0

    exit_opening_min: float = 4.0
    exit_open_min: float = 5.6
    exit_frothy_min: float = 9.0
    allow_emergency_exit: bool = True
    emergency_exit_penalty: float = 0.55
    moat_multiplier: float = 0.025
    fake_reported_discount_per_risk: float = 0.05
    diligence_exit_penalty: float = 14.0
    exit_haircut_floor: float = 0.45
    exit_haircut_ceiling: float = 1.08
    exit_history_full_turns: int = 40
    exit_capacity_utilization_target: float = 0.70
    exit_fundamental_target: float = 7.0
    exit_window_full_turns: int = 8
    exit_closeable_stage_bonus: float = 0.06
    exit_haircut_base: float = 0.38
    exit_haircut_history_weight: float = 0.24
    exit_haircut_traction_weight: float = 0.20
    exit_haircut_fundamental_weight: float = 0.18
    exit_haircut_window_weight: float = 0.10
    exit_now_min_turn: int = 56
    emergency_exit_min_turn: int = 32
    exit_market_maturity_full_turn: int = 48
    exit_market_maturity_drag_per_missing_turn: float = 0.08
    exit_diligence_hit_drag: float = 0.08
    exit_risk_drag: float = 0.025
    exit_stress_drag: float = 0.03
    exit_toxic_debt_drag: float = 0.005
    exit_buyer_diligence_drag: float = 0.02
    exit_diligence_drag_cap: float = 0.35
    diligence_leak_process_bonus: float = 1.5
    diligence_leak_process_delay_turns: int = 1
    mid_window_volatility_drag: float = 0.15
    event_repeat_cooldown_turns: int = 5
    event_repeat_pressure_penalty: float = 8.0
    max_single_event_share_warning: float = 0.40
    target_average_game_length_min: float = 60.0
    target_average_game_length_max: float = 64.0
    target_stabilize_share_max: float = 0.22
    target_top_bot_win_rate_max: float = 0.35
    target_floor_bot_win_rate: float = 0.05
    target_cross_seed_top_win_rate_max: float = 0.40
    target_dead_bot_floor: float = 0.03
    missed_exit_penalty: float = 80.0
    missed_exit_cash_discount: float = 0.60

    max_offers_kept: int = 3
    offer_lock_base: float = 0.68
    offer_lock_maturity_weight: float = 0.22
    offer_lock_frothy_bonus: float = 0.05
    offer_lock_closeable_bonus: float = 0.05
    offer_clawback_risk_delta: float = 14.0
    offer_clawback_debt_delta: float = 1.1
    offer_clawback_default_delta: float = 85.0
    offer_default_hard_haircut: float = 0.25
    offer_clawback_stress_delta: float = 7.0
    offer_clawback_scandal_delta: float = 10.0
    offer_static_risk_clawback: float = 5.0
    offer_static_toxic_debt_clawback: float = 0.65
    offer_static_stress_clawback: float = 3.0
    offer_static_default_clawback: float = 40.0
    offer_static_scandal_clawback: float = 4.0
    offer_static_fake_exposure_clawback: float = 8.0
    offer_static_clawback_cap_ratio: float = 0.45
    offer_lock_risk_drag: float = 0.012
    offer_lock_toxic_debt_drag: float = 0.006
    offer_lock_stress_drag: float = 0.010
    offer_lock_default_drag: float = 0.060
    offer_lock_dirty_drag_cap: float = 0.20
    final_offer_bonus: float = 1.08
    default_score_penalty: float = 35.0
    process_quality_max: int = 6
    roadshow_process_quality_gain: int = 1
    term_sheet_process_quality_gain: int = 1
    process_quality_lock_bonus_per_point: float = 0.005
    process_quality_haircut_bonus_per_point: float = 0.002
    process_quality_decay_on_failed_window: int = 1
    process_quality_static_clawback_reduction_per_point: float = 0.012
    process_quality_static_clawback_reduction_cap: float = 0.06
    moat_clawback_reduction_per_moat: float = 0.065
    moat_clawback_reduction_cap: float = 0.26
    moat_offer_lock_bonus_per_moat: float = 0.020
    moat_score_bonus: float = 13.0
    diligence_leak_offer_clawback: float = 35.0
    diligence_leak_offer_clawback_per_risk: float = 4.0
    diligence_leak_offer_clawback_per_toxic_debt: float = 0.5
    diligence_leak_attacker_credit: float = 14.0
    diligence_credit_score_value: float = 16.0
    diligence_credit_offer_lock_bonus_per_point: float = 0.004
    diligence_credit_offer_lock_bonus_cap: float = 0.12
    hoarder_inventory_offer_value_cap: float = 20.0
    clean_survivor_score_bonus: float = 2.0
    bad_market_survivor_score_bonus: float = 2.0

    quality_cap: int = 12
    brand_cap: int = 12
    team_cap: int = 10
    moat_cap: int = 5
    capacity_cap: int = 30
    early_direct_quality_cap: int = 3
    early_direct_brand_cap: int = 3
    early_direct_team_cap: int = 4
    product_progress_base: int = 1
    brand_progress_base: int = 1
    team_progress_base: int = 1

    quarterly_review_enabled: bool = True
    quarterly_review_stress_from_low_cash: float = 0.5
    quarterly_review_brand_decay: int = 1
    quarterly_review_inactive_brand_turns: int = 8
    quarterly_review_idle_capacity_utilization_threshold: float = 0.35
    quarterly_review_idle_capacity_stress: float = 0.5
    quarterly_review_high_risk_diligence_gain: float = 0.4

    scoring_recent_window: int = 8
