"""AI Planner API şemaları."""

from datetime import date, datetime

from pydantic import BaseModel, Field, field_validator


class PlannerRecommendRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    participants: list[str] = Field(..., min_length=1)
    duration_minutes: int = Field(default=30, ge=15, le=240)
    start_date: date
    end_date: date
    top_k: int = Field(default=3, ge=1, le=10)

    @field_validator("participants")
    @classmethod
    def normalize_participants(cls, value: list[str]) -> list[str]:
        cleaned = [name.strip() for name in value if name and name.strip()]
        if not cleaned:
            raise ValueError("En az bir katılımcı adı gerekli.")
        return cleaned

    @field_validator("end_date")
    @classmethod
    def end_after_start(cls, end_date: date, info) -> date:
        start_date = info.data.get("start_date")
        if start_date and end_date < start_date:
            raise ValueError("end_date, start_date'den önce olamaz.")
        return end_date


class SlotRecommendation(BaseModel):
    start: datetime
    end: datetime
    participation_score: float = Field(..., ge=0, le=100)
    penalty_score: float = Field(..., ge=0)
    occupancy_level: float = Field(..., ge=0, le=1)
    rank: int = Field(..., ge=1)


class PlannerRecommendResponse(BaseModel):
    title: str
    participants: list[str]
    duration_minutes: int
    mapped_employees: dict[str, str]
    meeting_time_display: str
    best_recommendation: SlotRecommendation
    recommendations: list[SlotRecommendation]
    invitation_message: str
    constraints_summary: str
