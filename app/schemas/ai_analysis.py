from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Literal
class AIAnalysisResponse(BaseModel):
    sentiment: str
    category: str
    priority: str
    issue_summary: str
    suggested_response: str


class AIAnalysisOut(AIAnalysisResponse):
    id: int
    feedback_id: int
    final_priority: str | None
    priority_updated_by: int | None
    final_response: str | None
    approved_by: int | None
    approved_at: datetime | None
    response_sent_at: datetime | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AIAnalysisReviewUpdate(BaseModel):
    final_response: str = Field(min_length=1)

class AIAnalysisPriorityUpdate(BaseModel):
    final_priority: Literal["Critical", "High", "Normal"]