from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from .models import AgentProfile, Lead


@dataclass(slots=True)
class CRMConnector:
    """In-memory CRM connector. Replace with HubSpot/Salesforce integration."""

    records: Dict[str, Lead]

    def upsert_lead(self, lead: Lead) -> str:
        lead_id = f"lead-{len(self.records) + 1}"
        self.records[lead_id] = lead
        return lead_id


@dataclass(slots=True)
class CalendarConnector:
    """Simple availability scheduler."""

    def schedule(self, agent: AgentProfile, lead_id: str) -> str:
        if not agent.next_available_slots:
            raise ValueError(f"No availability found for agent {agent.name}")
        selected_slot = agent.next_available_slots.pop(0)
        return f"Scheduled {lead_id} with {agent.name} at {selected_slot}"


@dataclass(slots=True)
class DialerConnector:
    """Represents outbound call queue integration."""

    outbound_queue: List[str]

    def enqueue_follow_up(self, phone: str, reason: str) -> str:
        payload = f"CALL {phone} :: {reason}"
        self.outbound_queue.append(payload)
        return payload
