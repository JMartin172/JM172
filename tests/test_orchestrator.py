from real_estate_ai.connectors import CRMConnector, CalendarConnector, DialerConnector
from real_estate_ai.conversation import ConversationEngine
from real_estate_ai.lead_scoring import LeadScorer
from real_estate_ai.models import AgentProfile, CustomerProfile, Lead, LeadIntent
from real_estate_ai.orchestrator import RealEstateAIAgent
from real_estate_ai.routing import AgentRouter


def test_process_lead_end_to_end():
    ai_agent = RealEstateAIAgent(
        crm=CRMConnector(records={}),
        calendar=CalendarConnector(),
        dialer=DialerConnector(outbound_queue=[]),
        scorer=LeadScorer(),
        router=AgentRouter(),
        conversation=ConversationEngine(),
    )

    lead = Lead(
        customer=CustomerProfile(
            full_name="Jane Buyer",
            email="jane@example.com",
            phone="+15551234567",
            city="Austin",
            intent=LeadIntent.BUY,
            budget=600000,
            timeline_months=2,
            bedrooms=3,
            has_home_to_sell=False,
        ),
        source="website",
    )

    agents = [
        AgentProfile(
            agent_id="a-1",
            name="Alex Prime",
            markets=["Austin"],
            specialties=[LeadIntent.BUY],
            max_budget_supported=900000,
            rating=4.9,
            next_available_slots=["2026-02-20T11:00:00"],
        ),
        AgentProfile(
            agent_id="a-2",
            name="Taylor Starter",
            markets=["Austin"],
            specialties=[LeadIntent.BUY],
            max_budget_supported=500000,
            rating=4.5,
            next_available_slots=["2026-02-19T10:00:00"],
        ),
    ]

    result = ai_agent.process_lead(lead, agents)

    assert result["lead_id"].startswith("lead-")
    assert result["agent"] == "Alex Prime"
    assert "Scheduled" in result["appointment"]
    assert "CALL +15551234567" in result["dialer_job"]
    assert "buyer" in result["tags"]


def test_social_lead_question_flow():
    ai_agent = RealEstateAIAgent(
        crm=CRMConnector(records={}),
        calendar=CalendarConnector(),
        dialer=DialerConnector(outbound_queue=[]),
        scorer=LeadScorer(),
        router=AgentRouter(),
        conversation=ConversationEngine(),
    )

    questions = ai_agent.qualification_questions("instagram")

    assert any("specific listing" in q for q in questions)
    assert len(questions) == 5
