from fastapi import FastAPI
from backend.incident_schema import IncidentCreate

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status" : "healthy"}

@app.post("/incidents", status_code=201)
def create_incident(incident : IncidentCreate):
    return incident
