from pydantic import BaseModel
from typing import Optional

class InsightRequest(BaseModel):
    user_id: int
    timeframe_days: int = 30

class InsightResponse(BaseModel):
    summary: str

class SimulationRequest(BaseModel):
    user_id: int
    scenario: str  # e.g. "cut dining by 20%"
