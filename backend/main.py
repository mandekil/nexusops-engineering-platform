from fastapi import FastAPI, HTTPException
from backend.incident_schema import IncidentCreate, IncidentStatusUpdate

app = FastAPI()
incidents = []
next_incident_id = 1001


@app.get("/health")
def health_check():
    return {"status" : "healthy"}

@app.post("/incidents", status_code=201)
def create_incident(incident_data: IncidentCreate):
    global next_incident_id

    incident = incident_data.model_dump()
    incident["id"] = next_incident_id
    incidents.append(incident)
    next_incident_id += 1

    return incident

@app.get("/incidents")
def get_incidents():
    return incidents

@app.get("/incidents/{incident_id}")
def get_incident(incident_id: int):
    for incident in incidents:
        if incident_id == incident["id"]:
            return incident

    raise HTTPException(
        status_code = 404,
        detail = "Incident not found"
    )

@app.patch("/incidents/{incident_id}")
def update_status_incident(incident_id : int, incident_status : IncidentStatusUpdate):
    for incident in incidents:
        if incident_id == incident["id"]:
            incident["status"] = incident_status.status
            return incident

    raise HTTPException(
        status_code = 404,
        detail = "Incident not found"
    )

@app.delete("/incidents/{incident_id}")
def delete_incident(incident_id : int):
    for incident in incidents:
        if incident["id"] == incident_id:
            incidents.remove(incident)
            return {"message" : "Incident deleted successfully"}

    raise HTTPException(
        status_code = 404,
        detail = "Incident not found"
    )