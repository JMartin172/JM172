# Real Estate AI Agent (CRM + Lead Generation + Agent Matching)

This project provides a production-oriented starter architecture for an AI real estate assistant that:

1. Connects to a CRM and stores qualified leads.
2. Talks to customers (chatbot/voice style question flow).
3. Scores and qualifies buyer/seller/investor intent.
4. Matches each customer with the right real estate agent.
5. Schedules appointments based on calendar availability.
6. Enqueues outbound follow-up calls to improve conversion.

## Core workflow

```text
Inbound lead -> AI qualification questions -> Lead scoring -> CRM upsert
           -> Agent routing -> Calendar booking -> Outbound dialer follow-up
```

## Why this design works for brokers

- **24/7 qualification:** AI conversation engine keeps collecting high-quality data from web, social, and paid channels.
- **Prioritized pipeline:** lead scores help agents focus on likely-to-move buyers/sellers.
- **Faster handoff:** routing + calendar booking reduce lead response time.
- **Scalable nurturing:** dialer queue can trigger automated phone outreach and reminders.

## Package layout

- `src/real_estate_ai/models.py`: Typed domain models for customers, leads, and agents.
- `src/real_estate_ai/conversation.py`: Dynamic lead qualification questions.
- `src/real_estate_ai/lead_scoring.py`: Rule-based scoring baseline (ML-ready swap point).
- `src/real_estate_ai/routing.py`: Best agent selection logic.
- `src/real_estate_ai/connectors.py`: CRM/calendar/dialer connector stubs.
- `src/real_estate_ai/orchestrator.py`: End-to-end AI orchestration class.

## Quick start

```bash
python -m pip install -e .[dev]
pytest -q
```

## Next steps toward production

1. Replace connectors with real integrations:
   - Salesforce/HubSpot (CRM)
   - Google Calendar/Microsoft 365 (scheduling)
   - Twilio/Aircall/phone dialer API (voice outbound)
2. Replace rule-based lead scoring with a trained model using:
   - CRM conversion history
   - website behavior events
   - ad + social source signals
   - public records/enrichment features
3. Add LLM conversation service with guardrails, opt-in consent, and compliance logging.
4. Add observability dashboards (latency, conversion, appointment show rate).
