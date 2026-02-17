from __future__ import annotations

from typing import Iterable

from .models import AgentProfile, Lead


class AgentRouter:
    """Matches leads to the most suitable real estate agent."""

    def select_best_agent(self, lead: Lead, agents: Iterable[AgentProfile]) -> AgentProfile:
        customer = lead.customer
        matching_agents = []
        for agent in agents:
            if customer.city not in agent.markets:
                continue
            if customer.intent not in agent.specialties:
                continue
            if agent.max_budget_supported is not None and customer.budget is not None:
                if customer.budget > agent.max_budget_supported:
                    continue
            matching_agents.append(agent)

        if not matching_agents:
            raise ValueError("No suitable agents found for this lead")

        return sorted(matching_agents, key=lambda agent: agent.rating, reverse=True)[0]
