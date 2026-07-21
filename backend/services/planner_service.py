"""AI Planner öneri zinciri: takvim -> ML -> LLM."""

from __future__ import annotations

import logging
from datetime import datetime

import pandas as pd

from backend.config import CSV_PATH, MEMORY_DB_PATH, settings
from backend.core.calendar_simulator import build_employee_calendars
from backend.core.memory_manager import SmartSchedMemoryManager, seed_default_constraints
from backend.core.name_mapping import NameMapper
from backend.core.slot_finder import collect_candidate_slots
from backend.schemas.planner import PlannerRecommendRequest, PlannerRecommendResponse, SlotRecommendation
from backend.services.artifact_loader import ArtifactBundle
from backend.services.llm_bridge import LLMInvitationService
from backend.services.ml_scorer import MLScorer

logger = logging.getLogger(__name__)

MONTHS_TR = [
    "",
    "Ocak",
    "Şubat",
    "Mart",
    "Nisan",
    "Mayıs",
    "Haziran",
    "Temmuz",
    "Ağustos",
    "Eylül",
    "Ekim",
    "Kasım",
    "Aralık",
]
DAYS_TR = [
    "Pazartesi",
    "Salı",
    "Çarşamba",
    "Perşembe",
    "Cuma",
    "Cumartesi",
    "Pazar",
]


def format_meeting_time_tr(value: datetime) -> str:
    return (
        f"{value.day} {MONTHS_TR[value.month]} {value.year} "
        f"{DAYS_TR[value.weekday()]} {value.strftime('%H:%M')}"
    )


class PlannerService:
    def __init__(
        self,
        artifacts: ArtifactBundle,
        llm_service: LLMInvitationService | None = None,
    ) -> None:
        self._artifacts = artifacts
        self._ml_scorer = MLScorer(artifacts)
        self._llm_service = llm_service or LLMInvitationService()
        self._df = pd.read_csv(CSV_PATH)
        self._all_calendars = build_employee_calendars(
            self._df, random_seed=settings.calendar_random_seed
        )
        self._csv_employees = sorted(self._all_calendars.keys())
        seed_default_constraints(str(MEMORY_DB_PATH))

    def recommend(self, request: PlannerRecommendRequest) -> PlannerRecommendResponse:
        name_mapper = NameMapper(self._csv_employees)
        mapped_employees = name_mapper.map_many(request.participants)

        csv_participants = list(dict.fromkeys(mapped_employees.values()))
        participant_calendars = {
            employee: self._all_calendars.get(employee, [])
            for employee in csv_participants
        }

        candidates = collect_candidate_slots(
            employee_calendars=participant_calendars,
            start_date=request.start_date,
            end_date=request.end_date,
            duration_minutes=request.duration_minutes,
            step_minutes=settings.slot_candidate_step_minutes,
        )

        if not candidates:
            raise ValueError(
                "Seçilen tarih aralığında tüm katılımcıların uygun olduğu bir zaman bulunamadı."
            )

        if len(candidates) > settings.max_candidate_slots_to_score:
            step = max(1, len(candidates) // settings.max_candidate_slots_to_score)
            candidates = candidates[::step][: settings.max_candidate_slots_to_score]
            logger.info(
                "Aday slot sayısı %d ile sınırlandı (performans).",
                len(candidates),
            )

        memory_manager = SmartSchedMemoryManager(str(MEMORY_DB_PATH))
        scored_slots: list[SlotRecommendation] = []

        try:
            for candidate in candidates:
                participation_score, penalty_score, occupancy_level = self._ml_scorer.score_slot(
                    employee_calendars=participant_calendars,
                    memory_manager=memory_manager,
                    participants=csv_participants,
                    meeting_start=candidate["start"],
                    meeting_end=candidate["end"],
                    duration_minutes=request.duration_minutes,
                )
                scored_slots.append(
                    SlotRecommendation(
                        start=candidate["start"],
                        end=candidate["end"],
                        participation_score=participation_score,
                        penalty_score=round(penalty_score, 2),
                        occupancy_level=round(occupancy_level, 4),
                        rank=1,
                    )
                )

            constraints_summary = memory_manager.build_meeting_context(csv_participants)
        finally:
            memory_manager.close()

        scored_slots.sort(
            key=lambda slot: (-slot.participation_score, slot.penalty_score, slot.start)
        )

        top_k = min(request.top_k, settings.max_recommendations, len(scored_slots))
        recommendations: list[SlotRecommendation] = []
        for index, slot in enumerate(scored_slots[:top_k], start=1):
            recommendations.append(slot.model_copy(update={"rank": index}))

        best = recommendations[0]

        invitation_message = self._llm_service.generate_invitation(
            meeting_title=request.title,
            meeting_time=format_meeting_time_tr(best.start),
            attendees=request.participants,
            participation_score=best.participation_score,
            constraints=constraints_summary,
        )

        return PlannerRecommendResponse(
            title=request.title,
            participants=request.participants,
            duration_minutes=request.duration_minutes,
            mapped_employees=mapped_employees,
            meeting_time_display=format_meeting_time_tr(best.start),
            best_recommendation=best,
            recommendations=recommendations,
            invitation_message=invitation_message,
            constraints_summary=constraints_summary,
        )
