from typing import List, Optional

from pydantic import BaseModel


class FeedbackItem(BaseModel):
    category: str
    feature: str
    direction: str
    magnitude: Optional[float] = None
    confidence: Optional[float] = None
    explanation: str
    suggested_change: str


class FeedbackResponse(BaseModel):
    feedback: List[FeedbackItem]
