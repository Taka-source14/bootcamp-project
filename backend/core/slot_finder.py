"""Notebook hücre 5: Ortak boş saat bulma."""

from __future__ import annotations

from datetime import date, datetime, timedelta


def find_common_available_slots(
    calendars: dict[str, list[dict[str, datetime]]],
    start_time: datetime,
    end_time: datetime,
    duration_minutes: int = 30,
) -> list[dict[str, datetime]]:
    all_occupied_slots: list[dict[str, datetime]] = []
    for slots in calendars.values():
        all_occupied_slots.extend(slots)

    all_occupied_slots.sort(key=lambda slot: slot["start"])

    merged_occupied_slots: list[dict[str, datetime]] = []
    if all_occupied_slots:
        current_merge = all_occupied_slots[0].copy()
        for slot in all_occupied_slots[1:]:
            if slot["start"] <= current_merge["end"] + timedelta(minutes=1):
                current_merge["end"] = max(current_merge["end"], slot["end"])
            else:
                merged_occupied_slots.append(current_merge)
                current_merge = slot.copy()
        merged_occupied_slots.append(current_merge)

    common_available_slots: list[dict[str, datetime]] = []
    current_check_time = start_time

    if not merged_occupied_slots:
        if (end_time - start_time).total_seconds() / 60 >= duration_minutes:
            common_available_slots.append({"start": start_time, "end": end_time})
        return common_available_slots

    if current_check_time < merged_occupied_slots[0]["start"]:
        gap_minutes = (
            merged_occupied_slots[0]["start"] - current_check_time
        ).total_seconds() / 60
        if gap_minutes >= duration_minutes:
            common_available_slots.append(
                {
                    "start": current_check_time,
                    "end": merged_occupied_slots[0]["start"],
                }
            )
    current_check_time = max(current_check_time, merged_occupied_slots[0]["end"])

    for occupied_slot in merged_occupied_slots[1:]:
        if current_check_time < occupied_slot["start"]:
            gap_minutes = (
                occupied_slot["start"] - current_check_time
            ).total_seconds() / 60
            if gap_minutes >= duration_minutes:
                common_available_slots.append(
                    {"start": current_check_time, "end": occupied_slot["start"]}
                )
        current_check_time = max(current_check_time, occupied_slot["end"])

    if current_check_time < end_time:
        gap_minutes = (end_time - current_check_time).total_seconds() / 60
        if gap_minutes >= duration_minutes:
            common_available_slots.append(
                {"start": current_check_time, "end": end_time}
            )

    return common_available_slots


def filter_daily_calendars(
    employee_calendars: dict[str, list[dict[str, datetime]]],
    target_date: date,
) -> dict[str, list[dict[str, datetime]]]:
    filtered: dict[str, list[dict[str, datetime]]] = {}
    for employee, slots in employee_calendars.items():
        filtered[employee] = [
            slot
            for slot in slots
            if slot["start"].date() == target_date or slot["end"].date() == target_date
        ]
    return filtered


def iter_meeting_candidates_in_gap(
    gap: dict[str, datetime],
    duration_minutes: int,
    step_minutes: int = 15,
) -> list[dict[str, datetime]]:
    candidates: list[dict[str, datetime]] = []
    latest_start = gap["end"] - timedelta(minutes=duration_minutes)
    current = gap["start"]
    while current <= latest_start:
        candidates.append(
            {
                "start": current,
                "end": current + timedelta(minutes=duration_minutes),
            }
        )
        current += timedelta(minutes=step_minutes)
    return candidates


def collect_candidate_slots(
    employee_calendars: dict[str, list[dict[str, datetime]]],
    start_date: date,
    end_date: date,
    duration_minutes: int,
    step_minutes: int = 15,
) -> list[dict[str, datetime]]:
    """Tarih aralığında seçili çalışanlar için ortak toplantı adayları."""
    candidates: list[dict[str, datetime]] = []
    current_date = start_date

    while current_date <= end_date:
        if current_date.weekday() < 5:
            day_start = datetime(
                current_date.year, current_date.month, current_date.day, 9, 0, 0
            )
            day_end = datetime(
                current_date.year, current_date.month, current_date.day, 17, 0, 0
            )
            daily_calendars = filter_daily_calendars(employee_calendars, current_date)
            gaps = find_common_available_slots(
                daily_calendars, day_start, day_end, duration_minutes
            )
            for gap in gaps:
                candidates.extend(
                    iter_meeting_candidates_in_gap(gap, duration_minutes, step_minutes)
                )
        current_date += timedelta(days=1)

    return candidates
