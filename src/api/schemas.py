# src\api\schemas.py
from pydantic import BaseModel

class EnrollRequest(BaseModel):
    user_id: str
    video_path: str

class IdentifyRequest(BaseModel):
    video_path: str

class IdentifyResponse(BaseModel):
    identified: bool
    user_id: str | None
    score: float
    time_sec: float

class HealthResponse(BaseModel):
    status: str
    version: str