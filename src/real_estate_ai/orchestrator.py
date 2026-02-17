from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .connectors import CRMConnector, CalendarConnector, DialerConnector
from .conversation import ConversationEngine
from .lead_scoring import LeadScorer
from .models import AgentProfile, Lead
from .routing import AgentRouter


@dataclass(slots=True)
class RealEstateAIAgent:
    crm: CRMConnector
    calendar: CalendarConnector
    dialer: DialerConnector
    scorer: LeadScorer
    router: AgentRouter
    conversation: ConversationEngine

    def process_lead(self, lead: Lead, agents: Iterable[AgentProfile]) -> dict:
        scored = self.scorer.score(lead)
        lead_id = self.crm.upsert_lead(scored)
        selected_agent = self.router.select_best_agent(scored, agents)
        appointment = self.calendar.schedule(selected_agent, lead_id)

        follow_up_reason = (
            f"Lead score={scored.qualification_score}, urgency={scored.urgency_score}, "
            f"appointment={appointment}"
        )
        call_payload = self.dialer.enqueue_follow_up(scored.customer.phone, follow_up_reason)

        return {
            "lead_id": lead_id,
            "agent": selected_agent.name,
            "appointment": appointment,
            "dialer_job": call_payload,
            "tags": sorted(set(scored.tags)),
        }

    def qualification_questions(self, lead_source: str) -> list[str]:
        return [question.text for question in self.conversation.build_question_flow(lead_source)]
