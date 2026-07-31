"""Frontend / özel isimler ile CSV çalışan isimlerini eşleştiren katman."""

from __future__ import annotations

import re
import unicodedata


# mockData.js takım üyeleri -> CSV Assigned To
DEFAULT_FRONTEND_TO_CSV: dict[str, str] = {
    "ezgi": "Alice",
    "ahmet": "Bob",
    "ayşe": "Charlie",
    "ayse": "Charlie",
    "mehmet": "David",
}

# Rol bazlı yedek eşleştirme (AI Planner'da rol alanı var)
ROLE_TO_CSV: dict[str, str] = {
    "frontend": "Alice",
    "backend": "Bob",
    "ui/ux": "Charlie",
    "uiux": "Charlie",
    "ai": "David",
    "ml": "David",
    "developer": "Grace",
    "üye": "Frank",
    "uye": "Frank",
}


def _normalize_key(value: str) -> str:
    text = value.strip().lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"\s+", " ", text)
    return text


class NameMapper:
    """Esnek isim eşleştirme: sabit sözlük, rol, benzerlik ve round-robin."""

    def __init__(
        self,
        csv_employees: list[str],
        frontend_map: dict[str, str] | None = None,
    ) -> None:
        self._csv_employees = sorted(set(csv_employees))
        if not self._csv_employees:
            raise ValueError("CSV'den çalışan listesi boş.")

        self._frontend_map = {
            _normalize_key(k): v
            for k, v in (frontend_map or DEFAULT_FRONTEND_TO_CSV).items()
        }
        self._used_csv: set[str] = set()
        self._round_robin_index = 0

    def map_participant(
        self,
        display_name: str,
        role: str | None = None,
    ) -> str:
        key = _normalize_key(display_name)

        if key in self._frontend_map:
            mapped = self._frontend_map[key]
            if mapped in self._csv_employees:
                self._used_csv.add(mapped)
                return mapped

        if role:
            role_key = _normalize_key(role)
            if role_key in ROLE_TO_CSV:
                mapped = ROLE_TO_CSV[role_key]
                if mapped in self._csv_employees and mapped not in self._used_csv:
                    self._used_csv.add(mapped)
                    return mapped

        for csv_name in self._csv_employees:
            if _normalize_key(csv_name) == key:
                self._used_csv.add(csv_name)
                return csv_name

        fuzzy = self._fuzzy_match(key)
        if fuzzy:
            self._used_csv.add(fuzzy)
            return fuzzy

        assigned = self._next_available_csv()
        self._used_csv.add(assigned)
        return assigned

    def map_many(
        self,
        participants: list[str],
        roles: dict[str, str] | None = None,
    ) -> dict[str, str]:
        roles = roles or {}
        mapping: dict[str, str] = {}
        for name in participants:
            mapping[name] = self.map_participant(name, roles.get(name))
        return mapping

    def _fuzzy_match(self, normalized_name: str) -> str | None:
        for csv_name in self._csv_employees:
            csv_key = _normalize_key(csv_name)
            if csv_key.startswith(normalized_name) or normalized_name.startswith(csv_key):
                if csv_name not in self._used_csv:
                    return csv_name
        return None

    def _next_available_csv(self) -> str:
        for _ in range(len(self._csv_employees)):
            candidate = self._csv_employees[self._round_robin_index % len(self._csv_employees)]
            self._round_robin_index += 1
            if candidate not in self._used_csv:
                return candidate
        return self._csv_employees[self._round_robin_index % len(self._csv_employees)]
