from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional, List

from app.engine.projection_engine import (
    simulate_retirement,
    confidence_score,
    future_life_category
)

from app.engine.snapshot_engine import generate_snapshot

router = APIRouter()


class TimelinePoint(BaseModel):
    age: int
    salary: float


class ProjectionInput(BaseModel):
    current_age: int
    retirement_age: int
    current_salary: float
    monthly_contribution: float
    career_mode: str
    custom_timeline: Optional[List[TimelinePoint]] = None


@router.post("/projection")
async def get_projection(data: ProjectionInput):

    corpus = simulate_retirement(
        age=data.current_age,
        retirement_age=data.retirement_age,
        current_salary=data.current_salary,
        monthly_contribution=data.monthly_contribution,
        career_mode=data.career_mode,
        custom_timeline=[t.dict() for t in data.custom_timeline] if data.custom_timeline else None
    )

    confidence = confidence_score(
        corpus=corpus,
        monthly_contribution=data.monthly_contribution,
        current_salary=data.current_salary,
        age=data.current_age,
        retirement_age=data.retirement_age,
        career_mode=data.career_mode,
    )
    future = future_life_category(corpus)

    snapshot = generate_snapshot(
        future_life=future,
        corpus=corpus,
        confidence=confidence
    )

    return {
        "projected_corpus": corpus,
        "confidence_score": confidence,
        "future_life": future,
        "snapshot_image": snapshot["snapshot_image"],
        "snapshot_message": snapshot["snapshot_message"],
        "lifestyle_score": snapshot["lifestyle_score"]
    }