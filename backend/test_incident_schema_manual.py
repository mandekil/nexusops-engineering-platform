from incident_schema import IncidentCreate
from pydantic import ValidationError

try:
    incident_1 = IncidentCreate(
        name="Suspicious Login",
        severity="High",
        status="Open",
        assigned_to=1
    )
    print("Test A passed", incident_1.name)

except ValidationError as error:
    print("Test A passed: Invalid input rejected")
    print(error)

try:
    incident_2 = IncidentCreate(
        name="Unauthorized Access",
        severity="Critical"
    )
    print("Test B passed", incident_2.name)
except ValidationError as error:
    print("Test B passed: Invalid input rejected")
    print(error)

try:
    incident_3 = IncidentCreate(
        name=12345,
        severity="Medium",
        status="Open"
    )
    print("Test C passed", incident_3.name)
except ValidationError as error:
    print("Test C passed: Invalid input rejected")
    print(error)