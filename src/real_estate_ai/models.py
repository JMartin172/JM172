from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class LeadIntent(str, Enum):
    BUY = "buy"
    SELL = "sell"
    BUY_AND_SELL = "buy_and_sell"
    INVEST = "invest"


@dataclass(slots=True)
class CustomerProfile:
    full_name: str
    email: str
    phone: str
    city: str
    intent: LeadIntent
    budget: Optional[int] = None
    timeline_months: Optional[int] = None
    bedrooms: Optional[int] = None
    has_home_to_sell: bool = False
    notes: str = ""


@dataclass(slots=True)
class Lead:
    customer: CustomerProfile
    source: str
    urgency_score: int = 0
    qualification_score: int = 0
    estimated_value: int = 0
    tags: List[str] = field(default_factory=list)


@dataclass(slots=True)
class AgentProfile:
    agent_id: str
    name: str
    markets: List[str]
    specialties: List[LeadIntent]
    max_budget_supported: Optional[int]
    rating: float
    next_available_slots: List[str]
