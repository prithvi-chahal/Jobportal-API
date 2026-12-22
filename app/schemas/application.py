from pydantic import BaseModel, ConfigDict
from datetime import datetime


class ApplicationResponse(BaseModel):

    id: int
    job_id: int
    job_role: str
    candidate_id: int
    status: str
    applied_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ApplicationStatusUpdate(BaseModel):

    status: str