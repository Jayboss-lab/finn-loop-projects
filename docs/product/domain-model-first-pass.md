# Halo first-pass domain model

**Status:** Planning hypothesis for discovery  
**Issue:** HALO-14  
**Scope:** Conceptual model only. This document does not select a database or
authorise schemas, migrations, APIs, authentication, storage, or integrations.

## Purpose and boundaries

This model names the information Halo may need to support exception-led planning
across childcare providers, services, centres, and rooms. It is deliberately
broader than the current prototype so future workflows can be discussed without
turning early assumptions into implementation commitments.

HALO-13 remains the authority for real-data and privacy guardrails. Applied to
this model, its phase boundaries are:

| Phase | Permitted use of the model |
| --- | --- |
| Prototype | Synthetic organisations, services, rooms, people, events, and evidence metadata only. No real childcare, workforce, incident, document, or feedback data. |
| Pilot | Only the minimum approved fields needed to answer a named pilot question. Prefer aggregates or random pilot identifiers. Existing systems remain the source of truth; incident narratives, document contents, sensitive HR data, and unrestricted exports stay out of Halo. A named owner, purpose, access scope, retention end, and verified deletion process are required. |
| Production | No implied approval. Identity, permissions, lawful handling basis, consent/notice, tenancy, residency, retention, deletion, safeguarding, audit, and system-of-record decisions must pass the HALO-13 approval gates before detailed design. |

The names below are domain language, not table names. Identifiers are conceptual
stable references, not a decision about UUIDs, vendor IDs, or key structure.

## Core distinctions

### Organisation, service, centre, and room

- **Organisation** is the accountable approved provider or operating entity.
- **Service** is a regulated or managed service belonging to an organisation.
- **Centre** is a physical operating location. In some businesses the service and
  centre may be the same thing; they remain separate concepts until discovery
  confirms whether that distinction matters.
- **Room** is an operational grouping within a service/centre, with effective
  dates so reorganisations do not rewrite history.

### Operational records and compliance evidence

Operational records describe what is happening or what needs to happen: a shift,
attendance interval, ratio observation, incident case, task, report request, or
piece of feedback. Compliance evidence demonstrates a claim at a point in time:
an approved document version, signed acknowledgement, source-system reference,
submission receipt, or immutable snapshot.

An operational record must not become evidence merely because it exists in Halo.
Evidence is linked explicitly through an **EvidenceItem**, with provenance,
classification, collection time, and retention rules. This separation allows an
operational record to be corrected without silently rewriting the evidence used
for an earlier compliance decision.

## Conceptual relationship map

```text
Organisation
  └─ Service ─ Centre ─ Room
       ├─ StaffAssignment ─ Staff ─ StaffQualification ─ Qualification
       ├─ AttendanceRecord ─ ChildReference
       ├─ StaffingInterval ─ Staff
       ├─ RatioObservation
       ├─ ComplianceTask ─ EvidenceLink ─ EvidenceItem ─ DocumentVersion
       ├─ Incident ─ IncidentAction / EvidenceLink
       ├─ ReportRun ─ ReportDefinition / EvidenceLink
       └─ Feedback

ActivityEvent references an authorised action on any in-scope record.
```

Relationships may be direct or derived in a future design. This map does not
choose joins, aggregates, event sourcing, or storage layout.

## Shared record concepts

Use these concepts where they are relevant rather than forcing every field onto
every record:

| Concept | Meaning |
| --- | --- |
| Identity and scope | Stable record reference plus organisation, service, centre, and room scope as applicable. Historical records retain the scope that applied when they occurred. |
| Ownership | Accountable staff member, team, role, or external system. `unassigned` must be an explicit workflow state when ownership is required. |
| Status | A small lifecycle specific to the record type. Status changes include when, by whom, and an approved reason where required. |
| Time | Effective start/end for relationships; occurred/observed time for facts; due date for expected action; expiry date for time-limited validity; completed/resolved time for outcomes. These meanings are not interchangeable. |
| Audit | Created/updated time and actor, source or import reference, version/revision, and the reason for material corrections. Deletion or redaction actions also leave policy-approved audit evidence. |
| Data handling | Classification, retention/deletion due date, consent/notice state when applicable, and provenance. The exact policy vocabulary is deferred to HALO-13 work. |

All times need an unambiguous instant and the relevant service timezone. Free text
is opt-in per use case because it is difficult to minimise, classify, report, and
delete safely.

## Operational records

### Organisation and operating structure

| Entity | Purpose | Candidate attributes |
| --- | --- | --- |
| Organisation | Accountable provider boundary. | Name/display label, legal or operating reference, status, accountable owner, effective dates, timezone defaults, audit fields. |
| Service | Regulatory or management scope within an organisation. | Organisation, service reference, approved display name, service type, status, responsible owner, effective dates, audit fields. Licence details remain deferred unless required. |
| Centre | Physical operating location. | Organisation/service, centre reference, display name, status, responsible owner, timezone, effective dates, audit fields. Exact address is excluded until a use case requires it. |
| Room | Time-bounded operational grouping. | Service/centre, room reference, display label, operating status, responsible owner, capacity if approved, effective dates, audit fields. |

### People, assignments, and qualifications

| Entity | Purpose | Candidate attributes |
| --- | --- | --- |
| Staff | Minimal workforce identity used for assignment and accountability. | Organisation-scoped staff reference, work display name if needed, role category, employment/engagement status, active dates, audit fields. Payroll, health, performance, disciplinary, and private contact data are excluded. |
| StaffAssignment | A staff member's effective responsibility for a service, centre, or room. | Staff, scope, assignment role, start/end, status, owner/approver, source reference, audit fields. |
| Qualification | Definition of a credential or training requirement. | Code/name, category, issuing or governing body where relevant, validity rules, status, owner, review/due date, audit fields. It does not contain a person's evidence. |
| StaffQualification | Operational claim that a staff member holds or is working toward a qualification. | Staff, qualification, status, issued/verified/due/expiry dates, verifier, restrictions or approved structured conditions, source reference, audit fields. Proof is linked separately as evidence. |
| ChildReference | Minimum reference needed to interpret attendance. | Service/centre-scoped source or random pilot ID, enrolment status, active dates, room association when required, source reference, audit fields. Names, birth dates, addresses, contacts, medical, custody, billing, and subsidy details are excluded by default. |

`ChildReference` is intentionally not a complete child profile. Whether Halo ever
needs identifiable child data is an open privacy and product decision.

### Attendance, staffing, and ratios

| Entity | Purpose | Candidate attributes |
| --- | --- | --- |
| AttendanceRecord | A child's expected or actual attendance interval. | Child reference, service/centre/room, attendance kind (booked/actual), start/end, status, source/as-at time, correction reason, audit fields. Do not infer unexplained absence reasons. |
| StaffingInterval | A staff member's planned or actual coverage interval. | Staff, service/centre/room, interval kind (rostered/actual), start/end, role for ratio purposes if approved, status, source/as-at time, audit fields. It is not a performance record. |
| RatioRuleReference | Reference to the rule used for an assessment, without encoding a final regulatory rules engine. | Jurisdiction/rule-set label, age or service category where approved, effective dates, source/version reference, owner, status, review/expiry dates, audit fields. |
| RatioObservation | Point-in-time assessment of attendance and eligible staffing. | Scope, observed/as-at time, child count, eligible staff count, rule reference, computed or asserted status, margin/exception category, source/provenance, owner when action is needed, audit fields. |

A ratio observation is a time-bound operational signal, not proof of legal
compliance. The inputs, applicable rules, supervision context, and authorised
review determine whether it can support a compliance claim.

### Compliance work

| Entity | Purpose | Candidate attributes |
| --- | --- | --- |
| ComplianceRequirement | Versioned description of an obligation or internal control. | Scope, category, source/reference, title, effective dates, review/expiry date, status, accountable owner, audit fields. Detailed legal interpretation remains outside this first pass. |
| ComplianceTask | Action required to meet or review a requirement. | Requirement, scope, title/type, owner, status, due date, recurrence reference if applicable, completion/resolution time, escalation state, audit fields. |
| TaskAssignment | Optional history when ownership changes or multiple contributors are required. | Task, assignee, assignment role, status, assigned/accepted/completed times, assignment reason, audit fields. |

Completing a task records an operational outcome. Any proof submitted or reviewed
for that completion is an evidence link, not a field or attachment embedded in
the task.

### Incidents and follow-up

| Entity | Purpose | Candidate attributes |
| --- | --- | --- |
| Incident | Minimal operational case and escalation state. | Opaque/source reference, service/centre/room, approved broad category, occurred/reported times, severity, status, owner, follow-up due date, resolved time, mandatory-reporting state if explicitly approved, source/as-at time, audit fields. |
| IncidentAction | A discrete follow-up, review, notification, or escalation. | Incident, action type, owner, status, due/completed times, outcome code, source reference, audit fields. |

Names, allegations, witness details, health information, narratives, attachments,
and reportable-event content remain in the approved incident system of record
unless a later safeguarding and privacy assessment approves each field. Activity
events must not reproduce those details.

### Reports

| Entity | Purpose | Candidate attributes |
| --- | --- | --- |
| ReportDefinition | Meaning and authorised scope of a repeatable report. | Name, purpose, metric/dimension definitions, audience/scope, owner, status, review/expiry date, version, audit fields. |
| ReportRun | A request and result state for one reporting period/as-at time. | Definition/version, period, requested scope, requested by, owner, status, generated/as-at/expiry times, source provenance, suppression rules applied, audit fields. |
| ReportMeasure | Structured aggregate associated with a run when needed. | Report run, metric, approved dimensions, value, unit, quality/suppression state, provenance. No direct identifiers or free text by default. |

A rendered export or signed submission is a separate evidence item. A report run
does not imply durable file storage, and small-cell suppression is required before
dimensions that could re-identify people are approved.

### Feedback

| Entity | Purpose | Candidate attributes |
| --- | --- | --- |
| Feedback | A bounded observation or request from an authorised participant. | Organisation/service/centre scope, channel, broad topic, structured sentiment or category, received time, status, owner, response due/resolved times, optional contact permission/reference, source reference, audit fields. |

Anonymous, pseudonymous, and identified feedback have different correction,
response, retention, and consent implications. Raw comments and reporter identity
are excluded by default; a pilot should prefer coded themes and aggregates.

## Compliance evidence

| Entity | Purpose | Candidate attributes |
| --- | --- | --- |
| EvidenceItem | Metadata and provenance for material supporting a claim. | Evidence type, organisation/scope, classification, source-system reference or approved storage reference, collected/issued time, owner/custodian, status, expiry date, retention/deletion due date, checksum or integrity reference if required, audit fields. |
| EvidenceLink | Explicit relationship between evidence and the requirement, task, qualification, incident, ratio review, or report it supports. | Evidence item, supported record and claim type, relevance period, linked by/at, review status, reviewed by/at, review due date, rejection/withdrawal reason, audit fields. |
| Document | Logical controlled document independent of revisions. | Scope, document type, title if approved, classification, owner/custodian, status, review due date, retention rule reference, audit fields. |
| DocumentVersion | One immutable issued revision. | Document, version label, issued/effective/expiry dates, approval status, approved by/at, source or content reference, integrity reference, superseded time, audit fields. |

The model prefers metadata and references to approved source systems. It does not
decide whether files are copied, linked, or never handled by Halo. Superseding a
document version does not delete historical evidence links; withdrawal,
redaction, legal hold, and deletion follow approved policy and are auditable.

## Activity and audit events

| Entity | Purpose | Candidate attributes |
| --- | --- | --- |
| ActivityEvent | Append-only account of a meaningful domain action. | Event type, occurred/recorded times, actor reference and actor type (person/system), organisation and relevant scope, target type/reference, correlation/source reference, approved structured reason/outcome, sensitivity classification. |

Examples include task assigned, incident escalated, qualification verified,
evidence linked or rejected, report generated, owner changed, record corrected,
and deletion verified. An activity event is neither a general analytics stream nor
compliance evidence by default. It contains references and approved codes, not
snapshots of sensitive record content.

Created/updated fields answer “what is the current record metadata?” Activity
events answer “what meaningful action occurred?” Evidence answers “what supports
the claim?” These responsibilities should remain distinct even if a future
implementation uses shared infrastructure.

## Lifecycle sketches

Exact vocabularies require workflow discovery, but the following are useful
starting points:

| Record | Candidate lifecycle |
| --- | --- |
| Service, centre, room, staff, assignment | planned → active → suspended/inactive → closed |
| Staff qualification | pending → verified → expiring → expired, or rejected/withdrawn |
| Attendance/staffing interval | planned → confirmed → corrected/cancelled |
| Ratio observation | within threshold → at risk → exception → reviewed/resolved, or superseded |
| Compliance task / incident action | open → assigned → in progress → completed/verified, or blocked/cancelled |
| Incident | reported → triaged → responding → resolved → closed, with an independent escalation state if needed |
| Evidence link | submitted → under review → accepted/rejected → withdrawn/superseded |
| Report run | requested → generating → ready/partially suppressed → expired, or failed/cancelled |
| Feedback | received → triaged → action planned/responded → closed, or out of scope |

Status transitions must preserve who changed the state and when. “Overdue” and
“expiring” should normally be derived from status plus due/expiry time rather than
stored as competing lifecycle states.

## Ownership and tenancy invariants

These are product-level invariants to validate, not implementation designs:

1. Every record belongs to exactly one accountable organisation, including shared
   definitions copied or adopted for that organisation.
2. Service, centre, and room scope cannot cross organisation boundaries.
3. Historical assignments and evidence retain their original effective scope.
4. Workflow records that require action have either an accountable owner or an
   explicit unassigned/escalated state.
5. Ownership does not grant access by itself; future permissions must separately
   evaluate organisation, scope, role, purpose, record sensitivity, and time.
6. A source reference identifies provenance but does not make Halo the source of
   truth or authorise retrieval of the source record.
7. Corrections create audit history; they do not rewrite accepted evidence or past
   point-in-time report meaning.

## Open questions

### Product and domain language

- Are “service” and “centre” distinct for every target provider, or should one be
  an optional regulatory/location facet of the other?
- Can a room span centres or change service association, and what history must be
  retained when rooms are renamed or reorganised?
- Which qualification, ratio, compliance, and incident categories are consistent
  enough across Australian jurisdictions to model, and which must remain source
  references?
- Is Halo coordinating incidents or only surfacing opaque incident status and
  follow-up from an existing system of record?
- Which feedback audiences are in scope: staff, families, children, regulators,
  or provider leadership?

### Privacy, safeguarding, and governance

- Does any validated workflow require a child's identity, exact age, health
  context, or attendance timeline, or can source/pilot IDs and aggregates answer
  it?
- What lawful handling basis, notice/consent lifecycle, access boundary, retention,
  deletion exception, residency, and breach process applies to each record class?
- Who may view incident metadata, staff qualification status, feedback, and the
  evidence behind an aggregated signal at each organisational level?
- Which data must remain exclusively in a source system, and are source references
  themselves sensitive?
- What constitutes sufficient evidence, who can accept it, and when must acceptance
  be independently reviewed?
- Which audit events must be retained after the underlying record is deleted, and
  how are those events minimised or de-identified?

### Workflow and reporting

- Is task recurrence a reusable schedule, a generated series, or a source-system
  responsibility?
- How are due and expiry dates calculated across service timezones, grace periods,
  changed rules, and daylight-saving transitions?
- Are ratio observations imported assertions, Halo calculations, authorised manual
  checks, or some combination? Who owns correction and sign-off?
- Which incident and compliance states roll up to area/provider views, and when
  does local resolution remove an escalation?
- Which report definitions, small-cell thresholds, comparison groups, and export
  destinations are approved for each role?
- What does resolution mean for feedback, incidents, and compliance tasks, and is
  independent verification required?

### Deferred architecture decisions

- Final database, schema shape, key format, and tenancy mechanism.
- Event-sourced versus state-based persistence and the physical relationship
  between audit events and record revisions.
- Whether evidence and documents are references, managed copies, or a hybrid, and
  where content scanning, encryption, legal hold, and deletion occur.
- Calculation and rules-engine design for ratios, deadlines, recurrence,
  escalation, and report metrics.
- Identity matching, source precedence, conflict resolution, synchronisation,
  offline behaviour, imports, and integrations.
- Authentication, authorisation, field-level access, export controls, and user-role
  definitions.

None of these questions blocks using synthetic examples to test the language and
relationships. Each must be resolved before its answer is relied on for a pilot or
production design.

## Validation checklist for future discovery

- Walk one realistic scenario per role from signal to operational record, owner,
  action, resolution, and supporting evidence.
- Confirm the minimum fields needed at prototype, pilot, and production phases;
  remove fields that do not change a decision.
- Test corrections, late data, expiry, reassignment, escalation, deletion, and
  source-system disagreement—not only the happy path.
- Ask users to distinguish “work completed” from “evidence accepted” and “report
  generated” from “report submitted.”
- Record every unresolved policy or architecture choice as an open question rather
  than encoding it in mock data or implementation.
