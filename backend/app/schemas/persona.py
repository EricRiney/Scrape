from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class PersonaSummary(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    active: bool = True


class PersonaDetail(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    track_count: int
    created_at: datetime
