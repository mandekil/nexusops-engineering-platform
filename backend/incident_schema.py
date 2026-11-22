from pydantic import BaseModel

class IncidentCreate(BaseModel):
    name: str
    severity: str
    status: str
    assigned_to: int | None = None
