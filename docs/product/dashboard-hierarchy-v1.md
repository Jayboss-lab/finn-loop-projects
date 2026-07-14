# Halo V1 dashboard hierarchy by user type

**Status:** Product hypothesis for discovery  
**Issue:** HALO-21  
**Scope:** Information hierarchy only; this is not a final interaction design or a permissions model.

## Decision

Halo V1 is an exception-led operational dashboard. It should answer **“What matters now?”** with three to five ordered signals, then let a user move from a signal to the centre, room, person, or action that needs attention.

The first screen is not a configurable collection of widgets. Ranking is based on:

1. immediate child-safety or supervision risk;
2. regulatory or compliance exposure;
3. time sensitivity and overdue work;
4. operational or financial impact; and
5. deterioration from the user's relevant baseline.

Each signal must show its scope, severity, age or deadline, owner (when there is one), and a clear next action. Counts without context or a route to action do not qualify as V1 signals.

## Role hierarchy

The order below is the default reading order. “Must see” belongs on the first screen in V1. Nice-to-have items may be reached through a detail view or reconsidered after discovery; they must not compete with the ordered priorities.

### CEO / Approved Provider

**Question answered:** Where is the organisation exposed, and where is intervention needed?

| Order | Must-see signal | What it communicates / enables |
| --- | --- | --- |
| 1 | Centres requiring intervention | A ranked exception list combining critical risk, worsening conditions, and unresolved work; opens the relevant centre. |
| 2 | Material risk and compliance exposure | Serious incidents, escalations, repeated compliance drift, and the accountable owner/status across the provider. |
| 3 | Operational consistency and trend | Direction of travel by centre against its own baseline, highlighting persistent outliers rather than a league table. |
| 4 | Financial exposure | Occupancy pressure and material staffing pressure expressed as exposure requiring a decision, not a general finance report. |
| 5 | Multi-site patterns | Repeated or correlated issues that suggest a provider-wide problem rather than an isolated centre event. |

**Nice to have / defer:** full P&L and revenue analytics, broad KPI scorecards, benchmarking for its own sake, configurable chart packs, low-severity task lists, room-level detail on the landing screen, and long-range forecasting.

### Area Manager / Operations Manager

**Question answered:** Which centres need my attention today, and where do I need to step in?

| Order | Must-see signal | What it communicates / enables |
| --- | --- | --- |
| 1 | Centres needing attention today | A severity- and time-ranked worklist with the reason, local owner, and recommended intervention. |
| 2 | Unresolved incidents, escalations, and overdue actions | Items beyond their response or completion window, including parent escalations and unowned actions. |
| 3 | Staffing and ratio pressure | Current or forecast same-day coverage/ratio risk, including centres with no credible recovery plan. |
| 4 | Compliance drift | Documentation gaps, repeated misses, and worsening compliance indicators that have not yet become critical incidents. |
| 5 | Occupancy pressure and material trend changes | Near-term occupancy movement or an unusual operational change that needs area-level support. |

**Nice to have / defer:** portfolio-wide financial modelling, detailed room schedules, individual educator productivity, static centre rankings, generic activity feeds, and charts that repeat the attention list without adding a decision.

### Centre Director / Nominated Supervisor

**Question answered:** What is broken, overdue, or likely to become a problem at my centre today?

| Order | Must-see signal | What it communicates / enables |
| --- | --- | --- |
| 1 | Today's operational priority queue | Critical and time-bound work across the centre, ordered by safety, deadline, and impact. |
| 2 | Live and forecast staffing/ratio position | Current room coverage plus likely breaches or supervision pressure later in the day. |
| 3 | Incidents and escalations requiring response | Unresolved incidents, child safety/health concerns, and parent escalations with status and next action. |
| 4 | Overdue or missing work, by owner | Who has not completed required actions or documentation, how late it is, and the escalation path. |
| 5 | Occupancy movement and emerging same-day pressure | Attendance/occupancy changes that alter staffing, room allocation, or the day's operating plan. |

**Nice to have / defer:** historical business-intelligence packs, broad provider comparisons, staff performance scoring, long-term occupancy forecasting, custom widgets, and exhaustive task/activity streams.

### Room Leader / educator-facing view

**Question answered:** What must this room do or know now to remain safe and on track?

| Order | Must-see signal | What it communicates / enables |
| --- | --- | --- |
| 1 | Immediate child safety and health flags | Only current, authorised, action-relevant alerts for children in the room, with the required response. |
| 2 | Ratio and supervision position | Current position, upcoming pressure, and the immediate escalation or coverage action. |
| 3 | Time-critical room priorities | A short ordered list of tasks due now or during the current shift, not a centre-wide backlog. |
| 4 | Missing documentation or handovers | Room-relevant gaps that block safe care, compliance, or the next shift, with owner and deadline. |
| 5 | Room incidents and escalations | Open items that require the room leader's action, acknowledgement, or escalation. |

**Nice to have / defer:** centre/provider trends, financial data, occupancy analytics beyond room implications, other rooms' task lists, staff comparisons, non-actionable announcements, and configurable widgets.

## Shared signals and role-specific lenses

Halo should reuse a small set of operational signal types rather than inventing unrelated metrics for every role. The role changes the scope, aggregation, wording, and available action—not the underlying meaning.

| Shared signal | CEO / Provider lens | Area Manager lens | Centre Director lens | Room Leader lens |
| --- | --- | --- | --- | --- |
| Safety, incidents, escalations | Material/repeated exposure | Unresolved items across centres | Centre response queue | Room actions and acknowledgement |
| Staffing, ratios, supervision | Systemic exposure and outliers | Centres needing coverage help | Live and later-today coverage | Current room position and prompt |
| Actions and documentation | Material accountability pattern | Overdue/unowned across centres | Named owner and centre deadline | Only room-relevant work |
| Compliance | Trend and provider exposure | Drift and repeated misses | Concrete gaps to resolve | Required action in this room |
| Occupancy | Financial exposure and multi-site movement | Centres with near-term pressure | Today's operating-plan impact | Only changes affecting room setup |
| Trend | Provider and centre direction | Meaningful centre changes | Local emerging pattern | Not a landing-page signal in V1 |

Role-specific emphasis is intentional:

- CEO / Provider: aggregation, exposure, consistency, and cross-site patterns.
- Area Manager: triage, intervention, escalation, and movement across a portfolio.
- Centre Director: same-day orchestration, accountability, and anticipation.
- Room Leader: immediate safety, supervision, and a minimal actionable queue.

An urgent event should roll upward without being duplicated as unrelated alerts. For example, a forecast room ratio problem appears as a room prompt, a centre staffing exception, an area intervention item only if local recovery is insufficient, and provider exposure only if it is material or systemic.

## V1 visibility rules

### Visible in V1

- One ordered attention queue appropriate to the role.
- Safety/incident/escalation state relevant to the user's scope.
- Current and same-day forecast staffing/ratio pressure.
- Overdue or missing operational/compliance actions, with owner where appropriate.
- Occupancy pressure only when it changes an operational or financial decision.
- Trend only when it shows material deterioration, an outlier, or a repeated pattern.
- Simple scope and time context: now, later today, overdue, and recent direction.

### Deferred

- User-configurable dashboards and widget libraries.
- Dense KPI grids and duplicated charts/counts.
- Full finance, workforce, performance-management, or BI reporting.
- Long-range forecasts and speculative recommendations.
- Cross-centre detail for room-facing users.
- Social/activity feeds, announcements, and low-priority task inventories.
- Production role variants, permissions, authentication, persistence, integrations, and real childcare data.

“Deferred” means excluded from V1 hierarchy, not rejected permanently. A deferred element should return only when discovery identifies a recurring decision it improves.

## Current prototype assessment

At the time of this decision, this repository contains only a minimal `GET /hello` FastAPI scaffold. It contains no Halo dashboard screens, components, fixtures, screenshots, design links, or roadmap documents. Therefore there are no current dashboard UI elements that can honestly be classified as aligned or conflicting.

The scaffold is neutral: it neither supports nor contradicts the hierarchy, and HALO-21 does not authorise building UI. When a prototype is available, assess every element using this audit:

| Aligns when the element… | Creates noise when the element… |
| --- | --- |
| maps to an ordered must-see signal above; | exists only because data is available; |
| makes severity, timing, scope, and ownership clear; | gives an unranked number or chart with no decision attached; |
| leads to a concrete action or useful detail; | duplicates another signal in a different visual form; |
| progressively discloses detail appropriate to the role; | exposes irrelevant centre, room, financial, or staff detail; |
| surfaces meaningful change or exceptions; | gives equal visual weight to routine and urgent information. |

This is an explicit evidence gap for prototype review, not approval of an unseen interface.

## Recommendations for the next prototype iteration

1. Use a shared signal model and four role presets; do not build four unrelated dashboard systems.
2. Make the attention queue the dominant element for operational roles, and the intervention/exposure view dominant for the provider role.
3. Cap the first screen at five signal groups and use progressive disclosure for evidence and history.
4. Show why an item is ranked, when it changed, who owns it, and what can be done next.
5. Prototype escalation roll-up so the same underlying issue gains scope only when local handling is insufficient or the pattern becomes material.
6. Use clearly labelled synthetic scenarios. Do not imply live ratios, compliance status, or childcare records.
7. Run the prototype audit above once the relevant artifact is linked, then record each existing element as keep, change, move to detail, or remove.

## Discovery and workflow follow-through

This hierarchy is a set of hypotheses to test during Phase 2 Structured Discovery, not a final role definition. For each role, use realistic same-day scenarios and ask:

- What decision would you make from this signal?
- What makes it urgent, and what could safely wait?
- What evidence do you need before acting?
- When should an issue remain local, and when should it escalate upward?
- Which alert would you ignore, and why?
- What sensitive information should not appear at this level?

Capture the user's actual language, thresholds, review cadence, and top recurring decisions. Validate whether “Area Manager” and “Operations Manager,” and “Room Leader” and “Educator,” truly share a hierarchy or need distinct variants later.

For Phase 3 Workflow Mapping, map each validated signal through:

`trigger → detection → triage → owner → action → escalation → resolution → evidence`

Priority workflows to map first are incident/escalation response, staffing/ratio recovery, overdue compliance action, occupancy-driven operating changes, and cross-site escalation. Each workflow must define who can act, what “resolved” means, how stale items are handled, and when the signal rolls up or disappears.

## Success check

The hierarchy passes the product test when a representative user can identify their most important current issue and next action without scanning unrelated widgets. During discovery, test this through scenario-based comprehension rather than asking whether participants “like the dashboard.”
