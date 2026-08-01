"""Notebook hücre 3: CSV'den çalışan takvim simülasyonu."""

from __future__ import annotations

from datetime import datetime, timedelta

import numpy as np
import pandas as pd


WORK_START_HOUR = 9
WORK_END_HOUR = 17


def expand_task_row(row: pd.Series) -> pd.DataFrame:
    assigned_to = row["Assigned To"]
    start_date = row["Start Date"].normalize()
    end_date = row["End Date"].normalize()
    hours_spent = row["Hours Spent"]

    if (
        pd.isna(assigned_to)
        or pd.isna(start_date)
        or pd.isna(end_date)
        or hours_spent == 0
    ):
        return pd.DataFrame()

    if end_date < start_date:
        start_date, end_date = end_date, start_date

    all_days = pd.date_range(start=start_date, end=end_date, freq="D")
    weekdays = all_days[all_days.weekday < 5]
    duration_weekdays = len(weekdays)
    if duration_weekdays == 0:
        return pd.DataFrame()

    hours_per_day = hours_spent / duration_weekdays
    return pd.DataFrame(
        {
            "Assigned To": assigned_to,
            "Date": weekdays,
            "Hours_Allocated_Daily": hours_per_day,
        }
    )


def build_employee_calendars(
    df: pd.DataFrame,
    random_seed: int = 42,
) -> dict[str, list[dict[str, datetime]]]:
    """CSV görev verisinden çalışan başına dolu zaman dilimleri üretir."""
    rng = np.random.default_rng(random_seed)
    simulation_df = df.copy()
    simulation_df["Start Date"] = pd.to_datetime(
        simulation_df["Start Date"], format="%d/%m/%Y", errors="coerce"
    )
    simulation_df["End Date"] = pd.to_datetime(
        simulation_df["End Date"], format="%d/%m/%Y", errors="coerce"
    )

    expanded = simulation_df.apply(expand_task_row, axis=1)
    daily_allocations = pd.concat(expanded.tolist(), ignore_index=True)
    employee_daily_total_hours = (
        daily_allocations.groupby(["Assigned To", "Date"])["Hours_Allocated_Daily"]
        .sum()
        .reset_index()
    )

    employee_calendars: dict[str, list[dict[str, datetime]]] = {}
    for employee in simulation_df["Assigned To"].dropna().unique():
        employee_calendars[str(employee)] = []

    for _, row in employee_daily_total_hours.iterrows():
        assigned_to = str(row["Assigned To"])
        date = row["Date"]
        total_hours_for_day = float(row["Hours_Allocated_Daily"])

        work_day_start = datetime(date.year, date.month, date.day, WORK_START_HOUR, 0, 0)
        work_day_end = datetime(date.year, date.month, date.day, WORK_END_HOUR, 0, 0)

        occupied_minutes = total_hours_for_day * 60
        total_work_minutes = (work_day_end - work_day_start).total_seconds() / 60

        if occupied_minutes <= 0:
            continue

        if occupied_minutes >= total_work_minutes:
            occupied_start = work_day_start
            occupied_end = work_day_end
        else:
            available_start_minutes = total_work_minutes - occupied_minutes
            random_offset = (
                int(rng.integers(0, int(available_start_minutes) + 1))
                if available_start_minutes > 0
                else 0
            )
            occupied_start = work_day_start + timedelta(minutes=random_offset)
            occupied_end = occupied_start + timedelta(minutes=occupied_minutes)
            occupied_end = min(occupied_end, work_day_end)

        if occupied_end > occupied_start:
            employee_calendars[assigned_to].append(
                {"start": occupied_start, "end": occupied_end}
            )

    for employee, slots in employee_calendars.items():
        employee_calendars[employee] = sorted(slots, key=lambda slot: slot["start"])

    return employee_calendars
