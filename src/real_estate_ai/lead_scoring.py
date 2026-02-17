from __future__ import annotations

from .models import Lead, LeadIntent


class LeadScorer:
    """Simple rule-based lead scoring that can later be replaced by ML."""

    def score(self, lead: Lead) -> Lead:
        customer = lead.customer
        urgency = 0
        quality = 0
        estimated_value = customer.budget or 350_000

        if customer.timeline_months is not None:
            urgency += max(0, 30 - customer.timeline_months * 5)
            if customer.timeline_months <= 3:
                lead.tags.append("hot")
            elif customer.timeline_months <= 6:
                lead.tags.append("warm")
            else:
                lead.tags.append("nurture")

        if customer.intent in {LeadIntent.SELL, LeadIntent.BUY_AND_SELL}:
            quality += 20
            lead.tags.append("seller")
        if customer.intent in {LeadIntent.BUY, LeadIntent.BUY_AND_SELL}:
            quality += 15
            lead.tags.append("buyer")
        if customer.intent is LeadIntent.INVEST:
            quality += 25
            lead.tags.append("investor")

        if customer.budget is not None:
            quality += min(25, customer.budget // 40_000)
        if customer.has_home_to_sell:
            quality += 15
        if customer.bedrooms and customer.bedrooms >= 3:
            quality += 5

        lead.urgency_score = min(100, urgency)
        lead.qualification_score = min(100, quality)
        lead.estimated_value = estimated_value
        return lead
