"""Notebook hücre 12/15/18: ML özellik vektörü oluşturma."""

from __future__ import annotations

from datetime import datetime

import pandas as pd

from backend.core.memory_manager import SmartSchedMemoryManager


FEATURE_COLUMNS = [
    "Duration_Minutes",
    "Day_of_Week",
    "Hour_of_Day",
    "Num_Participants",
    "Occupancy_Level_At_Meeting_Start",
    "Penalty_Score",
]


def is_participant_occupied(
    employee_calendars: dict[str, list[dict[str, datetime]]],
    participant: str,
    meeting_start: datetime,
    meeting_end: datetime,
) -> bool:
    for slot in employee_calendars.get(participant, []):
        if slot["start"] < meeting_end and slot["end"] > meeting_start:
            return True
    return False


def calculate_occupancy_level(
    employee_calendars: dict[str, list[dict[str, datetime]]],
    participants: list[str],
    meeting_start: datetime,
    meeting_end: datetime,
) -> float:
    if not participants:
        return 0.0
    occupied_count = sum(
        1
        for participant in participants
        if is_participant_occupied(
            employee_calendars, participant, meeting_start, meeting_end
        )
    )
    return occupied_count / len(participants)


def calculate_total_penalty(
    memory_manager: SmartSchedMemoryManager,
    participants: list[str],
    meeting_start: datetime,
    meeting_end: datetime,
) -> float:
    return sum(
        memory_manager.calculate_penalty_score(participant, meeting_start, meeting_end)
        for participant in participants
    )


def build_feature_row(
    duration_minutes: int,
    meeting_start: datetime,
    num_participants: int,
    occupancy_level: float,
    penalty_score: float,
) -> pd.DataFrame:
    return pd.DataFrame(
        [
            [
                duration_minutes,
                meeting_start.weekday(),
                meeting_start.hour,
                num_participants,
                occupancy_level,
                penalty_score,
            ]
        ],
        columns=FEATURE_COLUMNS,
    )
