"""Kök dizindeki llm_assistant.py modülüne köprü."""

from __future__ import annotations

import logging
import os
import sys

from backend.config import PROJECT_ROOT, settings

logger = logging.getLogger(__name__)

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def _build_fallback_message(
    meeting_title: str,
    meeting_time: str,
    attendees: list[str],
    participation_score: float,
) -> str:
    attendee_text = ", ".join(attendees)
    return (
        f"Merhaba,\n\n"
        f'"{meeting_title}" toplantısı {meeting_time} için planlanmıştır. '
        f"Katılımcılar: {attendee_text}. "
        f"Tahmini katılım uygunluğu %{participation_score:.0f} olarak öngörülmektedir.\n\n"
        f"Uygunluğunuzu teyit etmenizi rica ederiz.\n\n"
        f"SmartSched"
    )


class LLMInvitationService:
    def __init__(self) -> None:
        self._generator = None
        self._llm_available = bool(settings.google_api_key or os.getenv("GOOGLE_API_KEY"))

    def generate_invitation(
        self,
        meeting_title: str,
        meeting_time: str,
        attendees: list[str],
        participation_score: float,
        constraints: str,
    ) -> str:
        if not self._llm_available:
            logger.warning(
                "GOOGLE_API_KEY tanımlı değil; şablon davet metni kullanılıyor."
            )
            return _build_fallback_message(
                meeting_title, meeting_time, attendees, participation_score
            )

        try:
            if self._generator is None:
                from llm_assistant import MeetingMessageGenerator

                self._generator = MeetingMessageGenerator(
                    model=settings.llm_model,
                    temperature=settings.llm_temperature,
                    api_key=settings.google_api_key,
                )

            return self._generator.generate(
                meeting_title=meeting_title,
                meeting_time=meeting_time,
                attendees=attendees,
                participation_score=participation_score,
                constraints=constraints,
            )
        except Exception:
            logger.exception("LLM davet metni üretilemedi; yedek şablon kullanılıyor.")
            return _build_fallback_message(
                meeting_title, meeting_time, attendees, participation_score
            )
