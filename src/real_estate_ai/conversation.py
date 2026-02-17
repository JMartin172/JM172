from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(slots=True)
class QualificationQuestion:
    key: str
    text: str


class ConversationEngine:
    """Produces dynamic qualification questions for lead capture chatbots/voice bots."""

    BASE_QUESTIONS = (
        QualificationQuestion("intent", "Are you planning to buy, sell, or both?"),
        QualificationQuestion("city", "What city or neighborhood are you focused on?"),
        QualificationQuestion("timeline", "How soon are you looking to make a move?"),
        QualificationQuestion("budget", "What is your target budget or listing price range?"),
    )

    def build_question_flow(self, lead_source: str) -> Iterable[QualificationQuestion]:
        yield from self.BASE_QUESTIONS
        if lead_source.lower() in {"facebook", "instagram", "tiktok"}:
            yield QualificationQuestion(
                "social-context",
                "Did any specific listing or content catch your attention?",
            )
