# Integration categories and manual-import fallback

## Purpose and current boundary

This document maps possible integration categories for Finn Loop Projects and a
lower-risk manual-import path for early pilots. It is a planning artifact, not an
implementation commitment.

There are currently **no external integrations or production data flows**. A
provider may only move from this map into discovery after the privacy, permission,
consent, retention, deletion, and data-residency decisions relevant to that
provider have been documented and approved.

The manual-import path is deliberately limited to early pilots. It is not a
background sync, a substitute for an approved production integration, or
permission to retain uploaded source files indefinitely.

## Integration map

The examples below describe categories, not selected vendors. Provider selection
must include a separate privacy and security assessment.

### 1. Enrolment and centre management

**What it could provide**

- Active centre, room, child, guardian, and educator relationships.
- Enrolment status and effective dates, so access and reporting can follow the
  current centre relationship.
- Stable source identifiers for matching records without relying on names.

**Risks introduced**

- Children's and guardians' identity and contact data are highly sensitive, and
  over-broad imports can expose family or health details Finn does not need.
- Stale enrolment status could grant access after a child or staff member leaves.
- Record matching by name or date of birth can merge the wrong people.
- The source system may contain custody, medical, billing, or subsidy information
  outside Finn's purpose.

**Prerequisites before a real integration**

- **Privacy:** document the purpose, lawful handling basis, data locations,
  retention/deletion rules, subprocessors, and breach process for child and
  guardian data; complete a privacy impact assessment.
- **Permission:** define centre-scoped service access and field-level allowlists;
  test that a user or credential cannot read another centre, inactive enrolments,
  or disallowed fields.
- **Consent/notice:** confirm what guardian and staff notice or consent is required,
  who records it, how withdrawal is propagated, and how non-consenting records are
  excluded.
- **Data minimisation:** start with source ID, centre/room association, display name
  only if necessary, role/status, and effective dates. Exclude date of birth,
  addresses, custody notes, medical data, billing, and subsidy data unless a later
  approved use case proves each field necessary.

### 2. Rostering and HR

**What it could provide**

- Staff identity, role, centre assignment, employment status, and rostered shift.
- Timely joiner, mover, and leaver signals for access reviews.
- Coverage information needed to interpret operational activity.

**Risks introduced**

- HR sources contain salary, performance, leave, health, tax, and bank details that
  must never be imported for a rostering use case.
- Rosters reveal work patterns and can enable employee surveillance or unsafe
  inferences.
- Delayed leaver updates can preserve access; incorrect role mappings can elevate
  privileges.

**Prerequisites before a real integration**

- **Privacy:** document the workforce-data purpose, employee notice, retention,
  data residency, monitoring boundaries, and process for access/correction
  requests.
- **Permission:** map source roles to least-privilege Finn roles; scope credentials
  by organisation and centre; require prompt deprovisioning and auditable override
  handling.
- **Consent/notice:** confirm the applicable employee notice, consultation, or
  consent requirement; do not repurpose roster data for performance monitoring
  without a separately approved basis and notice.
- **Data minimisation:** allowlist staff source ID, work display name, work contact
  only if required, centre, role, employment status, and shift start/end. Exclude
  payroll, compensation, tax, bank, leave reason, health, disciplinary, performance,
  and private contact data.

### 3. Document storage

**What it could provide**

- References to approved policies, procedures, templates, and evidence documents.
- Document version, owner, classification, and review/expiry metadata.
- Read access to a specific document when the user's Finn and source permissions
  both allow it.

**Risks introduced**

- Recursive folder access can ingest unrelated documents or special-category data.
- Copying files creates duplicate retention, deletion, legal-hold, and versioning
  obligations.
- Share links and inherited permissions can bypass centre or role boundaries.
- File contents can carry malware, secrets, personal data, or misleading stale
  versions.

**Prerequisites before a real integration**

- **Privacy:** classify allowed document types and prohibited content; decide
  whether Finn stores a reference, metadata, or a copy; document retention,
  deletion, residency, malware handling, and legal-hold responsibilities.
- **Permission:** preserve source access checks at read time or define an approved,
  least-privilege replacement; restrict access to explicitly selected locations;
  audit grants, revocations, downloads, and permission drift.
- **Consent/notice:** obtain document-owner/organisation authorisation and confirm
  whether affected people must be notified or consent before personal documents
  are copied or processed.
- **Data minimisation:** prefer stable references plus title, version,
  classification, owner, and review dates. Do not index or copy full content until
  the use case requires it and its content class is approved.

### 4. Incident records

**What it could provide**

- A reference and status for an incident already managed in its system of record.
- Category, centre, occurrence date, owner, and follow-up due date for authorised
  reporting or workflow prompts.
- Aggregated trends after appropriate de-identification.

**Risks introduced**

- Incident narratives can contain children's health information, allegations,
  witness details, safeguarding data, and mandatory-reporting material.
- Incorrect matching, disclosure, alteration, or premature notification can cause
  serious harm and regulatory consequences.
- Duplicating the record can break evidentiary integrity, correction, retention,
  and reporting workflows.

**Prerequisites before a real integration**

- **Privacy:** complete a dedicated privacy and safeguarding assessment; define the
  system of record, permitted purposes, data classification, residency, retention,
  correction, deletion exceptions, breach escalation, and mandatory-reporting
  boundaries.
- **Permission:** require explicit need-to-know roles, centre and incident scope,
  strong authentication, immutable access auditing, and deny-by-default handling
  for narratives and attachments.
- **Consent/notice:** obtain organisational/legal advice on when consent or notice
  applies and when safeguarding or legal duties limit either; never infer that
  general product consent covers incident processing.
- **Data minimisation:** begin with an opaque source reference, centre, broad
  approved category, status, and dates. Keep names, narratives, health details,
  witness data, allegations, attachments, and reportable-event content in the
  source system unless each field has explicit approval.

### 5. Reporting exports

**What it could provide**

- Approved aggregate counts, compliance measures, completion status, and trend
  data for centre or organisation reporting.
- A portable output for reconciliation with an authorised reporting process.
- Point-in-time snapshots with a defined reporting period and provenance.

**Risks introduced**

- Small groups and detailed dimensions can re-identify children, families, or
  employees even when names are removed.
- Spreadsheet exports are easily copied, emailed, modified, or retained outside
  normal controls.
- Differing definitions or stale extracts can produce misleading decisions.

**Prerequisites before a real integration**

- **Privacy:** approve every metric and dimension, re-identification thresholds,
  retention, export destination, and onward-sharing rules; document provenance and
  correction handling.
- **Permission:** restrict generation and download by organisation, centre, purpose,
  and role; log exports; prevent formula injection; ensure recipients are
  authorised for every included row and dimension.
- **Consent/notice:** confirm that existing notices or consents cover the reporting
  purpose and recipient; obtain separate approval for secondary research,
  benchmarking, or cross-organisation comparisons.
- **Data minimisation:** prefer aggregates, coarse time periods, suppressed small
  cells, and the fewest necessary dimensions. Exclude direct identifiers and
  free-text fields by default.

### 6. Communication tools

**What it could provide**

- Delivery of an approved notification or a link back to Finn.
- Delivery status and an auditable message reference.
- An explicitly selected channel or audience for time-sensitive operational
  communication.

**Risks introduced**

- Messages can disclose child, family, staff, incident, or centre information to
  the wrong channel, recipient, guest, or forwarded conversation.
- Membership and delivery state may be stale, while provider retention and search
  can make a brief disclosure long-lived.
- Importing message history expands scope into private conversations and unrelated
  personal data.

**Prerequisites before a real integration**

- **Privacy:** approve message classifications, provider retention/residency,
  recipient handling, notification logs, and breach response; prohibit sensitive
  content classes from channels that cannot protect them.
- **Permission:** verify sender authority and current recipient/channel membership
  immediately before delivery; scope credentials narrowly; separate organisations
  and centres; audit sends and failures.
- **Consent/notice:** record staff/guardian channel preferences and required
  communications notices; honour opt-outs where allowed and distinguish optional
  messages from legally or operationally required notices.
- **Data minimisation:** send a generic prompt and authenticated link where
  possible. Avoid names and sensitive details in subjects, previews, channel
  messages, and provider metadata. Do not ingest message history for notification
  delivery.

## Cross-integration approval gate

Every proposed provider must pass all of the following before any API, SDK,
webhook, sync job, database mapping, or production data flow is designed:

1. Name an accountable business owner, the user outcome, the source of truth, and
   why manual or aggregate data is insufficient.
2. Inventory and classify every requested field. Approve an allowlist and explicitly
   document excluded fields.
3. Complete privacy, security, safeguarding, vendor/subprocessor, residency,
   retention/deletion, and breach-response reviews appropriate to the data.
4. Establish the lawful handling basis and the exact consent/notice lifecycle,
   including withdrawal or changed preferences.
5. Define source and Finn roles, tenant/centre scope, credential ownership,
   least-privilege access, deny cases, deprovisioning, and audit evidence.
6. Define record matching, conflict ownership, freshness, correction, deletion,
   failure, retry, reconciliation, and safe disablement behavior.
7. Test with synthetic data first, then separately approve any use of pilot or
   production data and verify end-to-end deletion.

Passing this gate permits detailed design; it does not by itself approve deployment.

## Manual import fallback for early pilots

### Recommended options

Use the least sensitive option that can answer the pilot question:

1. **Aggregate CSV:** centre-level counts or measures by reporting period. This is
   preferred when individual records are not needed.
2. **De-identified record CSV:** random pilot IDs with only the attributes needed
   for the test. Keep any re-identification key outside Finn under the pilot
   customer's control.
3. **Allowlisted operational CSV:** identifiable source IDs and minimal operational
   fields, only when the pilot outcome cannot be tested otherwise.
4. **Manual reference entry:** an authorised user records an opaque source record
   ID, status, and due date while sensitive detail remains in the source system.

Incident narratives, document contents, communication history, HR confidential
data, and unrestricted source-system exports are not eligible for pilot import.

### Candidate CSV shapes

These are intentionally small starting points. A pilot must remove unused columns
rather than populating them with blanks.

| Pilot question | Minimal candidate columns | Explicitly excluded |
| --- | --- | --- |
| Centre/room participation | `centre_pilot_id`, `room_pilot_id`, `record_pilot_id`, `role`, `active_from`, `active_to` | Birth dates, addresses, guardian contacts, medical/custody/billing data |
| Staff coverage | `centre_pilot_id`, `staff_pilot_id`, `role`, `shift_start`, `shift_end` | Payroll, leave reasons, health, performance, private contacts |
| Document review status | `document_pilot_id`, `centre_pilot_id`, `classification`, `version`, `review_due`, `status` | File content, share links, personal documents |
| Incident follow-up | `incident_pilot_id`, `centre_pilot_id`, `approved_category`, `occurred_on`, `status`, `follow_up_due` | Names, narratives, health details, allegations, witnesses, attachments |
| Aggregate reporting | `centre_pilot_id`, `period_start`, `period_end`, `metric`, `value` | Direct identifiers, free text, small-cell breakdowns |

Communication delivery is not a CSV import use case. During a pilot, an authorised
person should send separately approved communications through the existing system
of record; Finn may provide copy for them to review and paste manually only if it
contains no sensitive details.

### Pilot import controls

- A named pilot owner documents the question, approved participants, columns,
  purpose, handling basis, consent/notice status, retention end date, and deletion
  owner before accepting a file.
- Provide a versioned template and data dictionary. Reject unknown columns, duplicate
  headers, invalid encodings, unexpected categories, malformed dates, formulas, and
  rows outside the approved centre and pilot period.
- Use synthetic sample data for template testing. Transfer a real file only through
  an approved access-controlled channel; never through ordinary email or chat.
- Show a dry-run summary and row-level errors before an authorised user confirms a
  one-time import. Do not silently coerce, enrich, or partially accept invalid rows.
- Record who supplied, reviewed, approved, and imported the file, its checksum and
  template version, counts accepted/rejected, and deletion due date. Logs must not
  reproduce sensitive row content.
- Encrypt the file in transit and at rest, restrict it to named pilot operators, and
  delete the source file after validation/import or sooner if it is rejected.
- Reconcile imported counts with the supplier. Corrections use an explicit,
  auditable replacement or deletion process; repeated uploads must not create
  duplicates.
- At the agreed pilot end, export any approved results, delete row-level pilot data
  and temporary files, verify deletion, revoke access, and retain only the minimal
  audit evidence required by policy.

### Limits and exit criteria

Manual import remains a pilot-only fallback while volume is low, uploads are
infrequent, one accountable operator can review every file, and delayed data does
not create safety or access-control risk. It must not be used to simulate real-time
roster/enrolment revocation, mandatory incident workflows, or automated messaging.

Before continuing beyond the pilot, choose one of three explicit outcomes:

- stop and delete the pilot data because the outcome was not validated;
- retain a deliberately manual, low-volume process with a documented owner, review
  date, and approved operational controls; or
- return to the cross-integration approval gate and design a real integration.

Increasing upload frequency, adding unrestricted columns, retaining files "for the
next run," or scripting transfers are integration design signals and require a new
review. They are not acceptable shortcuts around the approval gate.
