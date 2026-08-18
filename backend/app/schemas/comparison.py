from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class ComparisonCreate(BaseModel):
    upload_id: str = Field(..., description='Upload session identifier')
    persona_id: str = Field(..., description='Persona identifier')


class ComparisonRunResponse(BaseModel):
    comparison_run_id: str
    status: str


class ComparisonMatch(BaseModel):
    reference_track_id: str
    title: str
    similarity_score: float
    tier: str
    key_distance: Optional[float] = None
    tempo_distance: Optional[float] = None
    timbre_distance: Optional[float] = None


class ComparisonResultsResponse(BaseModel):
    comparison_run_id: str
    results: List[ComparisonMatch]


class ComparisonStatusResponse(BaseModel):
    comparison_run_id: str
    status: str
    similarity_tiers: int = 5
