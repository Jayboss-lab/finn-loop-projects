"""Application entry point and sample incident review workflow."""

from enum import StrEnum

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Halo sample incident workflow")

RECORDKEEPING_NOTICE = (
    "Halo assists with operational follow-up only. It does not replace the "
    "centre's legally required incident records."
)


class IncidentStatus(StrEnum):
    """Review states available to a sample incident."""

    DRAFT = "Draft"
    NEEDS_REVIEW = "Needs review"
    MISSING_PARENT_SIGNATURE = "Missing parent signature"
    READY_TO_FILE = "Ready to file"
    CLOSED = "Closed"


class SignatureStatus(StrEnum):
    """Parent signature state used for operational follow-up."""

    NOT_REQUESTED = "Not requested"
    MISSING = "Missing"
    RECEIVED = "Received"


class IncidentRow(BaseModel):
    """The fields needed to display an incident in a list."""

    id: str
    child_name: str
    occurred_at: str
    incident_type: str
    status: IncidentStatus
    parent_signature: SignatureStatus
    follow_up_required: bool


class IncidentDetail(IncidentRow):
    """Clearly fictional incident data for the sample detail view."""

    room: str
    location: str
    summary: str
    immediate_action: str
    educator: str
    parent_notified_at: str | None
    sample_record: bool = True
    recordkeeping_notice: str = RECORDKEEPING_NOTICE


class IncidentSummary(BaseModel):
    """Aggregate review signals for dashboard and report views."""

    total_incidents: int
    missing_parent_signatures: int
    follow_up_required: int
    status_counts: dict[IncidentStatus, int]
    recordkeeping_notice: str = RECORDKEEPING_NOTICE


# These records are intentionally fictional and live only in process memory.
_INCIDENTS = (
    IncidentDetail(
        id="sample-inc-001",
        child_name="Sam Sample",
        occurred_at="2026-07-08T09:20:00+10:00",
        incident_type="Minor graze",
        status=IncidentStatus.DRAFT,
        parent_signature=SignatureStatus.NOT_REQUESTED,
        follow_up_required=True,
        room="Sample Koala Room",
        location="Sample outdoor play area",
        summary="Sample: Sam grazed a knee while stepping off a low balance beam.",
        immediate_action="Sample: The area was cleaned and a cold pack was offered.",
        educator="Taylor Example",
        parent_notified_at=None,
    ),
    IncidentDetail(
        id="sample-inc-002",
        child_name="Ari Example",
        occurred_at="2026-07-09T11:05:00+10:00",
        incident_type="Bump",
        status=IncidentStatus.NEEDS_REVIEW,
        parent_signature=SignatureStatus.NOT_REQUESTED,
        follow_up_required=True,
        room="Sample Wombat Room",
        location="Sample reading corner",
        summary="Sample: Ari bumped an elbow while reaching for a picture book.",
        immediate_action="Sample: An educator checked movement and comfort.",
        educator="Morgan Sample",
        parent_notified_at="2026-07-09T11:30:00+10:00",
    ),
    IncidentDetail(
        id="sample-inc-003",
        child_name="Casey Sample",
        occurred_at="2026-07-10T14:15:00+10:00",
        incident_type="Minor scratch",
        status=IncidentStatus.MISSING_PARENT_SIGNATURE,
        parent_signature=SignatureStatus.MISSING,
        follow_up_required=True,
        room="Sample Possum Room",
        location="Sample garden area",
        summary="Sample: Casey received a small scratch from a garden branch.",
        immediate_action="Sample: The scratch was cleaned and monitored.",
        educator="Jamie Example",
        parent_notified_at="2026-07-10T14:40:00+10:00",
    ),
    IncidentDetail(
        id="sample-inc-004",
        child_name="Riley Example",
        occurred_at="2026-07-11T10:10:00+10:00",
        incident_type="Trip",
        status=IncidentStatus.READY_TO_FILE,
        parent_signature=SignatureStatus.RECEIVED,
        follow_up_required=False,
        room="Sample Koala Room",
        location="Sample block area",
        summary="Sample: Riley tripped beside the block mat without visible injury.",
        immediate_action="Sample: An educator completed a comfort check.",
        educator="Taylor Example",
        parent_notified_at="2026-07-11T10:35:00+10:00",
    ),
    IncidentDetail(
        id="sample-inc-005",
        child_name="Jordan Sample",
        occurred_at="2026-07-12T15:25:00+10:00",
        incident_type="Pinched finger",
        status=IncidentStatus.CLOSED,
        parent_signature=SignatureStatus.RECEIVED,
        follow_up_required=False,
        room="Sample Wombat Room",
        location="Sample home corner",
        summary="Sample: Jordan briefly pinched a finger in a toy cupboard door.",
        immediate_action="Sample: A cold pack was offered and comfort restored.",
        educator="Morgan Sample",
        parent_notified_at="2026-07-12T15:45:00+10:00",
    ),
)


@app.get("/hello")
def hello() -> dict[str, str]:
    """Return a Hello World greeting."""
    return {"message": "Hello World"}


@app.get("/incidents", response_model=list[IncidentRow])
def list_incidents() -> list[IncidentRow]:
    """Return fictional incident rows across every review state."""
    return [IncidentRow(**incident.model_dump()) for incident in _INCIDENTS]


@app.get("/incidents/{incident_id}", response_model=IncidentDetail)
def get_incident(incident_id: str) -> IncidentDetail:
    """Return one fictional incident detail record."""
    incident = next((item for item in _INCIDENTS if item.id == incident_id), None)
    if incident is None:
        raise HTTPException(status_code=404, detail="Sample incident not found")
    return incident


def _incident_summary() -> IncidentSummary:
    status_counts = {
        status: sum(incident.status == status for incident in _INCIDENTS)
        for status in IncidentStatus
    }
    return IncidentSummary(
        total_incidents=len(_INCIDENTS),
        missing_parent_signatures=sum(
            incident.parent_signature == SignatureStatus.MISSING
            for incident in _INCIDENTS
        ),
        follow_up_required=sum(incident.follow_up_required for incident in _INCIDENTS),
        status_counts=status_counts,
    )


@app.get("/dashboard/incident-summary", response_model=IncidentSummary)
def dashboard_incident_summary() -> IncidentSummary:
    """Return incident follow-up signals for the dashboard."""
    return _incident_summary()


@app.get("/reports/incident-summary", response_model=IncidentSummary)
def report_incident_summary() -> IncidentSummary:
    """Return incident follow-up signals for report summaries."""
    return _incident_summary()
