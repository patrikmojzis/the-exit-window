"""JSON-friendly models for The Exit Window."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


PRICE_POSTURES = ("dump", "discount", "standard", "premium")
HEDGE_CATEGORIES = ("capital", "supply", "regulation", "talent", "demand")

BASE_ACTIONS = (
    "expand",
    "product",
    "brand",
    "patent",
    "hire",
    "stabilize",
    "hedge",
    "clean_capital",
    "toxic_capital",
    "roadshow",
    "term_sheet",
)

DIRTY_ACTIONS = (
    "blitz_expand",
    "subsidized_dump",
    "fake_traction",
    "accelerated_moat",
    "hoard",
    "sell_inputs",
    "diligence_leak",
    "lobby",
    "rollup_acquisition",
    "exit_prepare",
    "exit_now",
)

VALID_ACTIONS = BASE_ACTIONS + DIRTY_ACTIONS


@dataclass(frozen=True)
class ActionOption:
    action: str
    display_name: str = ""
    cost: str = "none"
    requirements: tuple[str, ...] = ()
    public_effect_summary: str = ""
    private_effect_summary: str = ""
    risk_warning: str = ""
    postures: tuple[str, ...] = PRICE_POSTURES
    categories: tuple[str, ...] = ()
    targets: tuple[str, ...] = ()
    emergency: bool = False
    legal: bool = True
    reason: str = "legal"
    stage: str | None = None
    turns_remaining: int | None = None
    expected_haircut: float | None = None
    posture_effects: dict[str, dict[str, object]] = field(default_factory=dict)
    earliest_legal_turn: int | None = None
    blocked_by_timing: bool = False
    raw_exit_window_score: float | None = None
    effective_exit_window_score: float | None = None
    market_maturity: float | None = None
    expected_game_phase: str | None = None
    offer_preview: dict[str, object] = field(default_factory=dict)
    quarter: int | None = None
    turn_in_quarter: int | None = None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["action_id"] = self.action
        data["requires"] = self.requirements
        return data


@dataclass(frozen=True)
class Order:
    player_id: str
    action: str
    posture: str = "standard"
    category: str | None = None
    target_id: str | None = None

    @classmethod
    def from_obj(cls, obj: "Order | dict[str, Any]") -> "Order":
        if isinstance(obj, Order):
            return obj
        return cls(
            player_id=str(obj["player_id"]),
            action=str(obj["action"]),
            posture=str(obj.get("posture", "standard")),
            category=obj.get("category"),
            target_id=obj.get("target_id"),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ExitOffer:
    offer_id: str
    turn: int
    raw_score: float
    locked_score: float
    lock_ratio: float
    window_state: str
    buyer_diligence_at_offer: float
    risk_at_offer: float
    stress_at_offer: float
    clean_debt_at_offer: float
    toxic_debt_at_offer: float
    default_count_at_offer: int
    scandal_pressure_at_offer: float
    fake_exposure_at_offer: float = 0.0
    extra_clawback: float = 0.0
    diligence_leak_hits: int = 0
    static_dirty_clawback_last: float = 0.0
    delta_clawback_last: float = 0.0
    protection_reduction_last: float = 0.0
    clawback: float = 0.0
    final_value: float = 0.0


@dataclass
class PlayerState:
    player_id: str
    cash: float = 14.0
    clean_debt: float = 0.0
    toxic_debt: float = 0.0
    capacity: int = 4
    quality: int = 1
    brand: int = 1
    team: int = 2
    moat: int = 0
    influence: int = 1
    inventory: int = 1
    stress: float = 0.0
    risk: float = 0.0
    default_count: int = 0
    exited: bool = False
    exit_score: float | None = None
    exit_turn: int | None = None
    prepared_exit: bool = False
    buyer_process_stage: str = "none"
    buyer_process_turns_remaining: int = 0
    buyer_process_entered_turn: int | None = None
    buyer_process_expires_turn: int | None = None
    exit_haircut_last: float | None = None
    exit_readiness_last: float | None = None
    pending_moats: list[int] = field(default_factory=list)
    hedges: set[str] = field(default_factory=set)
    fake_exposure: float = 0.0
    diligence_hits: int = 0
    opponents_exposed: int = 0
    exit_forecast: str | None = None
    term_sheet_turns: int = 0
    roadshow_count: int = 0
    last_roadshow_turn: int | None = None
    offers: list[ExitOffer] = field(default_factory=list)
    best_offer_score: float | None = None
    best_offer_turn: int | None = None
    offer_cooldown_turns: int = 0
    post_offer_distraction_turns: int = 0
    product_progress: int = 0
    brand_progress: int = 0
    team_progress: int = 0
    last_brand_action_turn: int | None = None
    last_stabilize_turn: int | None = None
    consecutive_stabilizes: int = 0
    last_major_action: str | None = None
    final_exited: bool = False
    operational_drift: float = 0.0
    disruption_score: float = 0.0
    process_quality: int = 0
    diligence_credit: float = 0.0
    opening_action: str | None = None
    last_real_units: int = 0
    last_reported_units: float = 0.0
    last_profit: float = 0.0
    total_real_units: int = 0
    total_reported_units: float = 0.0
    units_history: list[int] = field(default_factory=list)
    reported_history: list[float] = field(default_factory=list)
    profit_history: list[float] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["hedges"] = sorted(self.hedges)
        return data


@dataclass
class WorldState:
    turn: int = 0
    quarter: int = 1
    turn_in_quarter: int = 0
    phase_name: str = "seed"
    demand_base: float = 0.0
    input_cost: float = 1.0
    wage_level: float = 1.0
    capital_heat: float = 4.0
    regulatory_heat: float = 1.0
    public_trust: float = 5.4
    market_sentiment: float = 5.0
    investor_appetite: float = 5.0
    scandal_pressure: float = 0.0
    rate_environment: float = 3.0
    buyer_diligence: float = 4.0
    supply_pressure: float = 0.0
    exit_window_score: float = 3.2
    exit_window_trend: float = 0.0
    queued_event: str | None = None
    event_history: list[str] = field(default_factory=list)
    exit_window_open_since_turn: int | None = None
    exit_window_open_turns: int = 0
    effective_exit_window_score: float | None = None
    market_maturity: float = 0.0
    events_this_quarter: int = 0
    quarter_history: list[dict[str, object]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class TurnReport:
    turn: int
    resolved_event: str | None
    queued_warning: str | None
    public: dict[str, Any]
    private: dict[str, dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
