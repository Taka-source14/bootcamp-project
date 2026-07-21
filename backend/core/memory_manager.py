"""Notebook hücre 10/33: SmartSchedMemoryManager ve SQLite hafıza."""

from __future__ import annotations

import os
import re
import sqlite3
from datetime import datetime


DEFAULT_CONSTRAINTS: list[tuple[str, str, str]] = [
    ("Alice", "Perşembe akşamları (18:00-20:00) stajı var", "Zaman Bazlı"),
    ("Alice", "Cuma sabahları (09:00-10:00) proje toplantısı var", "Zaman Bazlı"),
    ("Alice", "Sabahları erken saatlerde daha verimli", "Davranışsal"),
    ("Bob", "Salı ve Perşembe öğleden sonraları (14:00-16:00) dersi var", "Zaman Bazlı"),
    ("Bob", "Öğle yemeği arasına (12:00-13:00) toplantı koymamayı tercih eder", "Tercih"),
    ("Charlie", "Pazartesi sabahları (09:00-11:00) yoğun odaklanma gerektiren işi var", "Zaman Bazlı"),
    ("Charlie", "Cuma günleri erken çıkabilir (16:00 sonrası müsait değil)", "Zaman Bazlı"),
    ("Charlie", "Gürültülü ortamlarda konsantre olamaz", "Davranışsal"),
    ("David", "Hafta içi her gün 17:00 sonrası spor salonunda", "Zaman Bazlı"),
    ("David", "Sabah 09:00 toplantılarını tercih etmez", "Tercih"),
]


def initialize_database(db_file: str) -> None:
    os.makedirs(os.path.dirname(db_file) or ".", exist_ok=True)
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='constraints'"
        )
        if not cursor.fetchone():
            cursor.execute(
                """
                CREATE TABLE constraints (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    constraint_text TEXT NOT NULL,
                    constraint_type TEXT NOT NULL,
                    UNIQUE(user_id, constraint_text, constraint_type)
                )
                """
            )
            conn.commit()
    except sqlite3.DatabaseError:
        if os.path.exists(db_file):
            os.remove(db_file)
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE constraints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                constraint_text TEXT NOT NULL,
                constraint_type TEXT NOT NULL,
                UNIQUE(user_id, constraint_text, constraint_type)
            )
            """
        )
        conn.commit()
    finally:
        if conn is not None:
            conn.close()


def seed_default_constraints(db_file: str) -> None:
    initialize_database(db_file)
    manager = SmartSchedMemoryManager(db_file)
    for user_id, constraint_text, constraint_type in DEFAULT_CONSTRAINTS:
        manager.add_constraint(user_id, constraint_text, constraint_type)
    manager.close()


class SmartSchedMemoryManager:
    """Kullanıcı kısıtlamalarını yönetir ve LLM/ML için bağlam üretir."""

    def __init__(self, db_file: str) -> None:
        self.db_file = db_file
        self.conn: sqlite3.Connection | None = None
        self.cursor: sqlite3.Cursor | None = None
        initialize_database(db_file)
        self._connect()

    def _connect(self) -> None:
        self.conn = sqlite3.connect(self.db_file)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()

    def close(self) -> None:
        if self.conn is not None:
            self.conn.close()
            self.conn = None
            self.cursor = None

    def add_constraint(self, user_id: str, constraint_text: str, constraint_type: str) -> bool:
        if not self.conn or not self.cursor:
            return False
        try:
            self.cursor.execute(
                """
                INSERT INTO constraints (user_id, constraint_text, constraint_type)
                VALUES (?, ?, ?)
                """,
                (user_id, constraint_text, constraint_type),
            )
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def get_user_profile(self, user_id: str) -> list[tuple[str, str]]:
        if not self.conn or not self.cursor:
            return []
        self.cursor.execute(
            "SELECT constraint_text, constraint_type FROM constraints WHERE user_id = ?",
            (user_id,),
        )
        rows = self.cursor.fetchall()
        return [(row["constraint_text"], row["constraint_type"]) for row in rows]

    def _parse_time_constraint(
        self,
        constraint_text: str,
        meeting_start: datetime,
        meeting_end: datetime,
    ) -> float:
        penalty = 0.0
        meeting_day_of_week = meeting_start.weekday()

        time_range_pattern = re.compile(r"(\d{2}:\d{2})-(\d{2}:\d{2})")
        time_ranges = time_range_pattern.findall(constraint_text)

        days_tr = {
            "Pazartesi": 0,
            "Salı": 1,
            "Çarşamba": 2,
            "Perşembe": 3,
            "Cuma": 4,
            "Cumartesi": 5,
            "Pazar": 6,
        }

        applies_to_today = False
        for day_name, day_idx in days_tr.items():
            if day_name in constraint_text and meeting_day_of_week == day_idx:
                applies_to_today = True
                break
        if "Hafta içi her gün" in constraint_text and meeting_day_of_week < 5:
            applies_to_today = True
        if "her gün" in constraint_text and "Hafta içi" not in constraint_text:
            applies_to_today = True

        if applies_to_today and time_ranges:
            for tr_start_str, tr_end_str in time_ranges:
                try:
                    tr_start_hour, tr_start_minute = map(int, tr_start_str.split(":"))
                    tr_end_hour, tr_end_minute = map(int, tr_end_str.split(":"))

                    constraint_start = meeting_start.replace(
                        hour=tr_start_hour,
                        minute=tr_start_minute,
                        second=0,
                        microsecond=0,
                    )
                    constraint_end = meeting_start.replace(
                        hour=tr_end_hour,
                        minute=tr_end_minute,
                        second=0,
                        microsecond=0,
                    )

                    if meeting_start < constraint_end and meeting_end > constraint_start:
                        overlap_start = max(meeting_start, constraint_start)
                        overlap_end = min(meeting_end, constraint_end)
                        overlap_minutes = (overlap_end - overlap_start).total_seconds() / 60
                        penalty += overlap_minutes * 0.5
                        meeting_minutes = (meeting_end - meeting_start).total_seconds() / 60
                        if overlap_minutes >= meeting_minutes / 2:
                            penalty += 5
                except ValueError:
                    continue

        if "Sabah 09:00 toplantılarını tercih etmez" in constraint_text and applies_to_today:
            if meeting_start.hour == 9:
                penalty += 10

        if (
            "Öğle yemeği arasına" in constraint_text
            and "(12:00-13:00)" in constraint_text
            and applies_to_today
        ):
            lunch_start = meeting_start.replace(hour=12, minute=0)
            lunch_end = meeting_start.replace(hour=13, minute=0)
            if meeting_start < lunch_end and meeting_end > lunch_start:
                penalty += 7

        return penalty

    def calculate_penalty_score(
        self,
        attendee_id: str,
        meeting_start_time: datetime,
        meeting_end_time: datetime,
    ) -> float:
        total_penalty = 0.0
        profile = self.get_user_profile(attendee_id)

        for constraint_text, constraint_type in profile:
            if constraint_type in {"Zaman Bazlı", "Tercih"}:
                total_penalty += self._parse_time_constraint(
                    constraint_text, meeting_start_time, meeting_end_time
                )
            elif constraint_type == "Davranışsal":
                if "erken saatlerde daha verimli" in constraint_text.lower():
                    if meeting_start_time.hour >= 14:
                        total_penalty += 2
                elif "konsantre olamaz" in constraint_text.lower():
                    total_penalty += 1

        return total_penalty

    def build_meeting_context(self, attendees_list: list[str]) -> str:
        if not self.conn or not self.cursor or not attendees_list:
            return "Belirtilmemis."

        context_string = "Toplantı katılımcıları için önemli kısıtlamalar ve tercihler:\n\n"
        all_constraints: dict[str, list[str]] = {}

        placeholders = ", ".join("?" * len(attendees_list))
        query = (
            f"SELECT user_id, constraint_text, constraint_type FROM constraints "
            f"WHERE user_id IN ({placeholders})"
        )
        self.cursor.execute(query, attendees_list)
        constraints_data = self.cursor.fetchall()

        for row in constraints_data:
            user_id = row["user_id"]
            constraint_text = row["constraint_text"]
            constraint_type = row["constraint_type"]
            all_constraints.setdefault(user_id, []).append(
                f"- {constraint_text} (Tip: {constraint_type})"
            )

        if not all_constraints:
            return "Hiçbir katılımcı için kayıtlı kısıtlama bulunmamaktadır."

        for user_id, cons_list in all_constraints.items():
            context_string += f"[{user_id}]:\n"
            context_string += "\n".join(cons_list)
            context_string += "\n\n"

        return context_string.strip()

    def __del__(self) -> None:
        self.close()
