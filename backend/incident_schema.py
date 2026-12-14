from pydantic import BaseModel
from typing import Literal

IncidentStatus = Literal["Open", "Investigating", "Resolved"]
IncidentSeverity = Literal["Low", "Medium", "High", "Critical"]

class IncidentCreate(BaseModel):
    name: str
    severity: IncidentSeverity
    status: IncidentStatus
    assigned_to: int | None = None

class IncidentStatusUpdate(BaseModel):
    status: IncidentStatus