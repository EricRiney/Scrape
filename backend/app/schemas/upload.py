from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class UploadCreate(BaseModel):
    persona_id: str = Field(..., description='Persona identifier to compare against')
    analysis_mode: str = Field(default='madlib_similarity')


class UploadResponse(BaseModel):
    upload_id: str
    status: str
    message: str


class UploadStatusResponse(BaseModel):
    upload_id: str
    status: str
    file_name: Optional[str] = None
    created_at: Optional[datetime] = None


class UploadDeleteResponse(BaseModel):
    upload_id: str
    status: str
