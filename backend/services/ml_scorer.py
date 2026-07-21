"""predict_proba ile katılım skoru hesaplama."""

from __future__ import annotations

from datetime import datetime

import pandas as pd

from backend.core.feature_builder import (
    build_feature_row,
    calculate_occupancy_level,
    calculate_total_penalty,
)
from backend.core.memory_manager import SmartSchedMemoryManager
from backend.services.artifact_loader import ArtifactBundle


class MLScorer:
    def __init__(self, artifacts: ArtifactBundle) -> None:
        self._artifacts = artifacts

    def score_slot(
        self,
        employee_calendars: dict[str, list[dict[str, datetime]]],
        memory_manager: SmartSchedMemoryManager,
        participants: list[str],
        meeting_start: datetime,
        meeting_end: datetime,
        duration_minutes: int,
    ) -> tuple[float, float, float]:
        occupancy_level = calculate_occupancy_level(
            employee_calendars, participants, meeting_start, meeting_end
        )
        penalty_score = calculate_total_penalty(
            memory_manager, participants, meeting_start, meeting_end
        )

        feature_row = build_feature_row(
            duration_minutes=duration_minutes,
            meeting_start=meeting_start,
            num_participants=len(participants),
            occupancy_level=occupancy_level,
            penalty_score=penalty_score,
        )
        processed = self._artifacts.preprocessor.transform(feature_row)
        probability = float(self._artifacts.model.predict_proba(processed)[0, 1])
        participation_score = round(probability * 100, 2)
        return participation_score, penalty_score, occupancy_level
