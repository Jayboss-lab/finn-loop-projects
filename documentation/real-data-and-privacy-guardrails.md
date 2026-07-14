# Real-data and privacy guardrails

## Status and purpose

This document defines the policy boundary for Halo's possible future use of real
data. It does not approve the collection, import, storage, integration, or use of
any real child, parent, educator, staff, or centre record.

Until the review gates below have been passed, Halo must use synthetic data that
was created for testing and cannot be traced back to a real person or centre.
Removing names from a real record does not make that record synthetic.

This is a boundary document only. It does not specify or implement
authentication, authorization, storage, integrations, databases, retention
jobs, audit logging, or compliance controls.

## Non-negotiable principles

- Collect only data needed for an approved, documented purpose.
- Default to no collection and the least sensitive data that can prove the use
  case.
- Keep centres and their records isolated from one another.
- Give people the least access needed for their role and current task.
- Do not reuse operational data for analytics, product development, model
  training, demonstrations, or support without separate review and approval.
- Do not put real or realistic copies of records in source control, test
  fixtures, screenshots, prompts, logs, tickets, or product demonstrations.
- Treat free text and uploaded documents as potentially containing more
  sensitive information than their label suggests.
- Define retention and secure deletion before collecting data, rather than
  retaining it indefinitely by default.
- A product feature must remain unavailable if its required privacy or security
  control has not been implemented and verified.

## Lifecycle boundaries

| Stage | Permitted data and activity | Explicit boundary | Required decision |
| --- | --- | --- | --- |
| Prototype | Purpose-built synthetic people, centres, events, documents, and activity only. Local or controlled demonstrations are permitted. | No copied, transformed, pseudonymised, de-identified, or otherwise derived real records. No connection to a centre system. | Product owner confirms that all inputs are synthetic. |
| Early pilot | Synthetic data only, including during centre-led walkthroughs and usability sessions. Participants may discuss workflows but must not enter, upload, paste, or screen-share real records into Halo. Feedback must concern the product and must not include identifiable case details. | Participation in a pilot is not consent to process operational records. No real-data import, live integration, parallel operation, or production decision-making. | Product owner records the pilot scope and a privacy owner confirms the synthetic-data boundary. |
| Later real-data pilot | Not approved by this document. A narrowly scoped real-data pilot may be considered only after all pre-pilot gates below are satisfied in writing. | Approval must identify the exact centres, people, fields, purposes, locations, vendors, retention period, and users in scope. Anything not approved remains prohibited. | Accountable business owner, legal/privacy reviewer, security reviewer, and participating centre approve before collection begins. |
| Production | Not approved by this document. Production use may begin only after the production gates below are satisfied and the implemented controls are verified. | Pilot approval does not carry over to production, new data categories, new purposes, new integrations, or new vendors. | Formal legal/privacy, security, operational, and business sign-off is required before go-live. |

No prototype or early pilot output may be used to make a decision about a real
child, parent, educator, staff member, incident, centre, attendance position, or
compliance status.

## Data category boundaries

The entries below describe data Halo may evaluate later; they are not an
approved collection schema.

| Category | What it could include | Prototype and early-pilot rule | Later review focus |
| --- | --- | --- | --- |
| Child records | Names, dates of birth, identifiers, room assignment, needs, care information, observations, or family links | Synthetic only. Do not process data about a real child, including pseudonymised records. | Necessity of every field, heightened protection for children, lawful basis, consent or notice, access, retention, and correction. |
| Parent details | Names, contact details, relationships, communications, preferences, or account identifiers | Synthetic only. Do not solicit identifiable family circumstances in feedback. | Purpose, notice, communication preferences, identity verification, household access boundaries, and deletion. |
| Educator/staff records | Identity, contact or employment details, qualifications, rosters, performance information, notes, or account activity | Synthetic only. Pilot participants' business contact details may be used solely to organise the research session outside Halo under the organisation's existing approved process; they must not be loaded into the product. | Employment/privacy obligations, role scope, monitoring transparency, performance-use restrictions, and retention. |
| Compliance evidence | Checklists, attestations, timestamps, approvals, observations, images, or evidence of regulatory activity | Synthetic only. Nothing produced by Halo is official evidence or proof of compliance. | Evidentiary integrity, provenance, approvals, correction, export, retention, regulator access, and claims made by the product. |
| Incidents | Injury, illness, medication, behaviour, safeguarding, complaints, investigation details, witnesses, or actions taken | Prohibited, even if names are removed. Use wholly invented scenarios only. | Legal privilege, mandatory reporting, health or other sensitive information, strict need-to-know access, notification, preservation, and deletion constraints. |
| Documents | Forms, policies, certificates, images, scans, exports, or attachments | Synthetic files only. Do not upload blank templates obtained from a centre if their metadata, annotations, or structure are confidential. | Malware scanning, metadata, classification, content extraction, download/export, access, storage location, retention, and deletion. |
| Attendance/ratio data | Arrival/departure, bookings, absences, room counts, staff deployment, or calculated ratios | Synthetic only. Do not use Halo to operate a room or determine a live ratio. | Child and staff location inference, accuracy, timeliness, source of truth, correction, outage fallback, and safety consequences. |
| Activity logs | Sign-ins, page or record access, edits, approvals, exports, device/network data, or system events | Generate only logs associated with synthetic data and test users. Do not add behavioural monitoring of real pilot participants beyond a separately approved research process. | Security purpose, proportionality, transparency, privileged access, tamper resistance, monitoring, retention, and data-subject access. |
| Feedback notes | Usability observations, interview notes, survey answers, requests, or support notes | Product feedback is allowed only when participants are instructed not to include names or identifiable real cases. Redact accidental disclosures immediately under an approved handling process and do not copy them into Halo. | Consent/notice, research purpose, separation from operational records, recording/transcription, access, retention, and reuse. |

## Data prohibited in prototypes and early pilots

The following must not be entered, imported, uploaded, pasted, recorded,
generated from, or exposed to Halo during prototypes or early pilots:

- any real child or family record, photograph, audio, video, identifier, contact
  detail, health/care information, observation, or safeguarding information;
- any real incident, complaint, investigation, medication, injury, illness, or
  mandatory-reporting information;
- real educator or staff personnel, qualification, performance, roster, contact,
  payroll, background-check, or account data;
- real centre attendance, sign-in/out, ratio, room, booking, or compliance data;
- real compliance evidence, regulator correspondence, attestations, audit
  results, or official records;
- centre documents, exports, screenshots, credentials, tokens, API payloads, or
  production logs;
- re-keyed, sampled, masked, pseudonymised, de-identified, or anonymised data
  derived from any of the above; and
- free-text feedback that identifies a person or discloses a real sensitive
  event.

If prohibited data is disclosed accidentally, work on that data must stop. It
must not be copied into another system or used to continue the session. The
privacy owner must be notified through an approved organisational process so
that containment, deletion, and any required response can be directed. This
document does not define that process.

## Role-based access expectations

These are policy expectations, not an authorization design or permission
matrix. Exact roles and operations require review before a real-data pilot.

- **Centre administrators:** may manage only their own centre and grant or
  revoke access within it. Administrative status must not provide access to
  other centres.
- **Room leaders and educators:** may access only the children, rooms, tasks,
  attendance, and evidence required for their assigned work. Assignment must
  not imply access to unrelated personnel, incident, or family records.
- **Compliance or quality reviewers:** receive time-bound, read-only access to
  specifically approved evidence where practical. They do not receive broad
  access to all child, family, or staff information by default.
- **Parents or guardians, if a future feature includes them:** may access only
  information about themselves and children for whom their authority has been
  verified, subject to family-safety and legal restrictions.
- **Halo support and engineering:** have no routine access to customer content.
  Exceptional access requires an approved purpose, minimum scope, time limit,
  accountable approval, and an auditable record.
- **Automated services and integrations:** act with a distinct identity and the
  narrowest centre, data, and operation scope needed. They must not inherit a
  human administrator's unrestricted access.

Across all roles, deny-by-default, centre isolation, separation of privileged
duties, prompt revocation, and reviewable access history are expected. Shared
accounts and access based only on possession of a link are not acceptable for
real data. Sensitive incident, health, safeguarding, personnel, export, and
deletion operations require additional restriction and review.

## Review gates

### Before any real-data pilot

All of the following must be completed and recorded in writing:

1. Name accountable product/business, privacy, security, and centre owners.
2. Obtain qualified legal and privacy review for the applicable jurisdictions,
   including the lawful basis, notices, consent where applicable, children's
   data, employment data, and centre obligations.
3. Approve a data inventory and flow map covering exact fields, purposes,
   sources, recipients, storage locations, subprocessors, cross-border flows,
   retention, deletion, exports, backups, logs, and model/analytics use.
4. Complete privacy and security risk assessments and resolve or explicitly
   accept their findings through the organisation's governance process.
5. Approve a role/operation/resource access matrix and verify centre isolation,
   least privilege, identity lifecycle, privileged access, and auditability.
6. Define data-quality ownership, correction, access, deletion, consent
   withdrawal, complaints, incidents, breaches, and pilot-exit procedures.
7. Execute required agreements and centre approvals, and give affected people
   reviewed notices before collection.
8. Verify the implemented controls with appropriate negative tests and a
   documented rollback or shutdown path.

### Before production

In addition to repeating the above review for the production scope:

- legal/privacy reviewers must explicitly approve production use; a prototype
  or pilot decision is insufficient;
- security and operational owners must verify production controls, monitoring,
  incident response, recovery, deletion, vendor management, and support access;
- the business owner must approve the production data inventory, retention
  schedule, user-facing claims, and accountable operating procedures; and
- any new purpose, category, jurisdiction, centre type, integration, vendor,
  analytics use, or automated/model use must return to review before release.

Legal/privacy review is mandatory before production use. Nothing in this
document is legal advice, a compliance certification, or approval to process
real records.

## Dependency gate for HALO-14 and HALO-15

[HALO-14](https://linear.app/jayboss/issue/HALO-14/draft-the-first-production-data-model-for-centres-rooms-staff-tasks)
and [HALO-15](https://linear.app/jayboss/issue/HALO-15/map-likely-integrations-and-first-manual-import-fallback)
are explicitly blocked while HALO-13 is incomplete. Work on a production data
model, integration, or manual import must not begin until this boundary document
has been reviewed and HALO-13 has been marked complete.

Completing HALO-13 removes only that planning dependency. It does not approve a
schema, integration, import, pilot, production system, vendor, or the use of any
real data. HALO-14 and HALO-15 must carry these boundaries forward, and any
implementation remains subject to the applicable pilot and production review
gates above.
