"""Application entry point and fictional ECEC operational examples."""

from datetime import date
from enum import StrEnum

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Halo sample operations dashboard")

OPERATIONAL_SUPPORT_NOTICE = (
    "Halo provides operational support using fictional sample data. It is not "
    "legal or regulatory advice, and centres remain responsible for confirming "
    "their obligations."
)
SAMPLE_AS_OF_DATE = date(2026, 7, 15)


class Status(StrEnum):
    """Display-only states used by the fictional records."""

    OVERDUE = "Overdue"
    DUE_TODAY = "Due today"
    DUE_SOON = "Due soon"
    NEEDS_REVIEW = "Needs review"
    IN_PROGRESS = "In progress"
    RENEWAL_BOOKED = "Renewal booked"
    UPCOMING = "Upcoming"
    COMPLETE = "Complete"


class EvidenceState(StrEnum):
    """Simple evidence signals for operational follow-up."""

    MISSING = "Missing"
    REQUESTED = "Requested"
    PARTIAL = "Partial"
    DRAFT = "Draft"
    ATTACHED = "Attached"
    COMPLETE = "Complete"


class EscalationLevel(StrEnum):
    """Sample escalation labels, not calculated compliance decisions."""

    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    NONE = "None"


class OperationalRecord(BaseModel):
    """Fields shared by the sample task and expiry lists."""

    id: str
    title: str
    owner: str
    status: Status
    evidence_state: EvidenceState
    escalation_level: EscalationLevel
    next_action: str
    sample_record: bool = True


class Task(OperationalRecord):
    """A fictional centre task with a due date."""

    due_date: date


class Expiry(OperationalRecord):
    """A fictional staff credential or training expiry."""

    expiry_date: date


class DashboardAction(OperationalRecord):
    """A task or expiry normalised for the priority dashboard."""

    action_date: date
    date_type: str


class ComplianceDashboard(BaseModel):
    """Operational overview of the fixed sample records."""

    as_of_date: date
    needs_action_count: int
    critical_count: int
    high_count: int
    actions: list[DashboardAction]
    operational_support_notice: str = OPERATIONAL_SUPPORT_NOTICE


# All names, dates, centre activities, and evidence states below are fictional.
_EXPIRIES = (
    Expiry(
        id="sample-expiry-wwcc-001",
        title="Working with Children Check (WWCC)",
        owner="Priya Example",
        expiry_date=date(2026, 7, 14),
        status=Status.OVERDUE,
        evidence_state=EvidenceState.MISSING,
        escalation_level=EscalationLevel.CRITICAL,
        next_action="Sample: confirm renewal progress and update the staff record.",
    ),
    Expiry(
        id="sample-expiry-first-aid-002",
        title="First aid qualification",
        owner="Jordan Sample",
        expiry_date=date(2026, 7, 18),
        status=Status.DUE_SOON,
        evidence_state=EvidenceState.REQUESTED,
        escalation_level=EscalationLevel.HIGH,
        next_action="Sample: obtain the updated certificate after booked training.",
    ),
    Expiry(
        id="sample-expiry-cpr-003",
        title="CPR training",
        owner="Morgan Example",
        expiry_date=date(2026, 7, 16),
        status=Status.DUE_SOON,
        evidence_state=EvidenceState.ATTACHED,
        escalation_level=EscalationLevel.HIGH,
        next_action="Sample: review the attached renewal evidence.",
    ),
    Expiry(
        id="sample-expiry-anaphylaxis-004",
        title="Anaphylaxis management training",
        owner="Casey Sample",
        expiry_date=date(2026, 8, 3),
        status=Status.RENEWAL_BOOKED,
        evidence_state=EvidenceState.ATTACHED,
        escalation_level=EscalationLevel.MEDIUM,
        next_action="Sample: retain the booking confirmation until training is complete.",
    ),
)

_TASKS = (
    Task(
        id="sample-task-fire-drill-001",
        title="Fire drill record",
        owner="Alex Example",
        due_date=date(2026, 7, 15),
        status=Status.DUE_TODAY,
        evidence_state=EvidenceState.DRAFT,
        escalation_level=EscalationLevel.HIGH,
        next_action="Sample: finish attendance notes and attach the drill record.",
    ),
    Task(
        id="sample-task-medication-log-002",
        title="Medication log review",
        owner="Taylor Sample",
        due_date=date(2026, 7, 14),
        status=Status.NEEDS_REVIEW,
        evidence_state=EvidenceState.PARTIAL,
        escalation_level=EscalationLevel.CRITICAL,
        next_action="Sample: review the incomplete entry with the room lead.",
    ),
    Task(
        id="sample-task-sleep-check-003",
        title="Sleep check spot review",
        owner="Jamie Example",
        due_date=date(2026, 7, 15),
        status=Status.IN_PROGRESS,
        evidence_state=EvidenceState.PARTIAL,
        escalation_level=EscalationLevel.HIGH,
        next_action="Sample: complete the remaining room check entries.",
    ),
    Task(
        id="sample-task-sunscreen-policy-004",
        title="Sunscreen policy acknowledgement",
        owner="Riley Sample",
        due_date=date(2026, 7, 22),
        status=Status.UPCOMING,
        evidence_state=EvidenceState.REQUESTED,
        escalation_level=EscalationLevel.MEDIUM,
        next_action="Sample: collect the outstanding staff acknowledgement.",
    ),
    Task(
        id="sample-task-emergency-follow-up-005",
        title="Emergency drill follow-up",
        owner="Avery Example",
        due_date=date(2026, 7, 16),
        status=Status.DUE_SOON,
        evidence_state=EvidenceState.MISSING,
        escalation_level=EscalationLevel.HIGH,
        next_action="Sample: assign the blocked-exit action and add completion evidence.",
    ),
)

_ACTIONABLE_STATUSES = {
    Status.OVERDUE,
    Status.DUE_TODAY,
    Status.DUE_SOON,
    Status.NEEDS_REVIEW,
    Status.IN_PROGRESS,
}
_ESCALATION_ORDER = {
    EscalationLevel.CRITICAL: 0,
    EscalationLevel.HIGH: 1,
    EscalationLevel.MEDIUM: 2,
    EscalationLevel.NONE: 3,
}


@app.get("/hello")
def hello() -> dict[str, str]:
    """Return a Hello World greeting."""
    return {"message": "Hello World"}


@app.get("/tasks", response_model=list[Task])
def list_tasks() -> list[Task]:
    """Return fictional Australian ECEC operational tasks."""
    return list(_TASKS)


@app.get("/expiries", response_model=list[Expiry])
def list_expiries() -> list[Expiry]:
    """Return fictional staff credential and training expiries."""
    return list(_EXPIRIES)


def _dashboard_actions() -> list[DashboardAction]:
    """Combine and order sample records for a presentation-layer dashboard."""
    actions = [
        DashboardAction(
            **task.model_dump(exclude={"due_date"}),
            action_date=task.due_date,
            date_type="Due date",
        )
        for task in _TASKS
        if task.status in _ACTIONABLE_STATUSES
    ]
    actions.extend(
        DashboardAction(
            **expiry.model_dump(exclude={"expiry_date"}),
            action_date=expiry.expiry_date,
            date_type="Expiry date",
        )
        for expiry in _EXPIRIES
        if expiry.status in _ACTIONABLE_STATUSES
    )
    return sorted(
        actions,
        key=lambda item: (_ESCALATION_ORDER[item.escalation_level], item.action_date),
    )


@app.get("/dashboard/compliance", response_model=ComplianceDashboard)
def compliance_dashboard() -> ComplianceDashboard:
    """Surface the fixed sample items that need operational action first."""
    actions = _dashboard_actions()
    return ComplianceDashboard(
        as_of_date=SAMPLE_AS_OF_DATE,
        needs_action_count=len(actions),
        critical_count=sum(
            action.escalation_level == EscalationLevel.CRITICAL for action in actions
        ),
        high_count=sum(
            action.escalation_level == EscalationLevel.HIGH for action in actions
        ),
        actions=actions,
    )
