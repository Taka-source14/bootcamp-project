"""Notebook eğitim hattını çalıştırarak artifacts/ dosyalarını üretir."""

from __future__ import annotations

import random
from datetime import datetime, timedelta
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from backend.config import (
    ARTIFACTS_DIR,
    CSV_PATH,
    MEMORY_DB_PATH,
    MODEL_PATH,
    PREPROCESSOR_PATH,
    settings,
)
from backend.core.calendar_simulator import build_employee_calendars
from backend.core.memory_manager import SmartSchedMemoryManager, seed_default_constraints


FEATURE_COLUMNS = [
    "Duration_Minutes",
    "Day_of_Week",
    "Hour_of_Day",
    "Num_Participants",
    "Occupancy_Level_At_Meeting_Start",
    "Penalty_Score",
]


def _load_csv() -> pd.DataFrame:
    return pd.read_csv(CSV_PATH)


def _generate_synthetic_meetings(
    df: pd.DataFrame,
    employee_calendars: dict,
    memory_manager: SmartSchedMemoryManager,
    count: int,
    seed: int,
) -> pd.DataFrame:
    random.seed(seed)
    np.random.seed(seed)

    available_employees = list(employee_calendars.keys())
    df = df.copy()
    df["Start Date"] = pd.to_datetime(df["Start Date"], format="%d/%m/%Y", errors="coerce")
    df["End Date"] = pd.to_datetime(df["End Date"], format="%d/%m/%Y", errors="coerce")

    earliest_start = df["Start Date"].min()
    latest_end = df["End Date"].max()
    synthetic_rows: list[dict] = []

    for index in range(count):
        duration_minutes = random.choice([30, 60, 90, 120])
        num_participants = random.randint(2, min(5, len(available_employees)))
        selected_participants = random.sample(available_employees, num_participants)

        random_days = max((latest_end - earliest_start).days, 1)
        random_date = earliest_start + timedelta(days=random.randint(0, random_days))
        while random_date.weekday() >= 5:
            random_date += timedelta(days=1)

        start_hour = random.randint(9, 16)
        start_minute = random.choice([0, 15, 30, 45])
        start_time = random_date.replace(
            hour=start_hour, minute=start_minute, second=0, microsecond=0
        )
        end_time = start_time + timedelta(minutes=duration_minutes)
        work_day_end = start_time.replace(hour=17, minute=0, second=0, microsecond=0)
        if end_time > work_day_end:
            end_time = work_day_end
            duration_minutes = int((end_time - start_time).total_seconds() / 60)
            if duration_minutes <= 0:
                continue

        occupied_count = 0
        for participant in selected_participants:
            for slot in employee_calendars.get(participant, []):
                if slot["start"] < end_time and slot["end"] > start_time:
                    occupied_count += 1
                    break
        occupancy_level = occupied_count / num_participants

        penalty_score = sum(
            memory_manager.calculate_penalty_score(participant, start_time, end_time)
            for participant in selected_participants
        )

        normalized_penalty = np.log1p(penalty_score)
        success_score = (1 - occupancy_level) * 100 - (normalized_penalty * 5)
        success_score = max(0, min(100, success_score + random.uniform(-15, 15)))

        synthetic_rows.append(
            {
                "Duration_Minutes": duration_minutes,
                "Day_of_Week": start_time.weekday(),
                "Hour_of_Day": start_time.hour,
                "Num_Participants": num_participants,
                "Occupancy_Level_At_Meeting_Start": occupancy_level,
                "Penalty_Score": penalty_score,
                "Success_Rate": success_score,
            }
        )

    return pd.DataFrame(synthetic_rows)


def build_and_save_artifacts() -> None:
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    seed_default_constraints(str(MEMORY_DB_PATH))

    df = _load_csv()
    employee_calendars = build_employee_calendars(df, random_seed=settings.calendar_random_seed)
    memory_manager = SmartSchedMemoryManager(str(MEMORY_DB_PATH))

    synthetic_df = _generate_synthetic_meetings(
        df=df,
        employee_calendars=employee_calendars,
        memory_manager=memory_manager,
        count=settings.synthetic_meetings_count,
        seed=settings.calendar_random_seed,
    )
    memory_manager.close()

    synthetic_df["Katılım_Gerçekleşti_Mi"] = (
        synthetic_df["Success_Rate"] >= settings.success_threshold
    ).astype(int)

    x_data = synthetic_df[FEATURE_COLUMNS].copy()
    y_data = synthetic_df["Katılım_Gerçekleşti_Mi"]

    categorical_features = ["Day_of_Week"]
    numerical_features = [
        "Duration_Minutes",
        "Hour_of_Day",
        "Num_Participants",
        "Occupancy_Level_At_Meeting_Start",
        "Penalty_Score",
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numerical_features),
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ]
    )

    x_train, _, y_train, _ = train_test_split(
        x_data, y_data, test_size=0.2, random_state=42, stratify=y_data
    )
    x_train_processed = preprocessor.fit_transform(x_train)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(x_train_processed, y_train)

    joblib.dump(model, MODEL_PATH)
    joblib.dump(preprocessor, PREPROCESSOR_PATH)
    print(f"Model kaydedildi: {MODEL_PATH}")
    print(f"Preprocessor kaydedildi: {PREPROCESSOR_PATH}")


if __name__ == "__main__":
    import sys

    root = Path(__file__).resolve().parents[2]
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))

    build_and_save_artifacts()
