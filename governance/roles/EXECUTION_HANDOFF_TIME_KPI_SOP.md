# San3a — Execution, Handover, Time Control & KPI SOP

**Status:** Proposed operational control baseline; becomes active only after PR review/merge and actual use is evidenced.
**Scope:** The 21-role governance and delivery model for the technician / contractor service marketplace. This SOP governs work packets and tests; it does not imply 21 autonomous agents exist.
**Owner:** Project COO / delegated role owner. **Independent acceptance:** a reviewer distinct from the executor where the risk or acceptance plan requires it.

## 1. Work item and timebox

Every assignment must have a unique Work ID and parent request, project, role, accountable executor, sender, named receiver, reviewer, scope-in/out, dependencies, authority state, risk, cost boundary, acceptance criteria, and next owner.

Before work starts, record:
- estimated effort in minutes and the rationale;
- planned start and finish as timezone-aware ISO-8601 timestamps;
- a hard timebox / stop-and-reassess point;
- due date, priority and dependencies.

Record actual start, finish and effort. If the timebox is reached, stop only the affected task, preserve work/evidence, report variance and blocker, and request re-sequencing. Do not silently extend estimates or let a secondary task displace a critical journey.

## 2. Mandatory handover

The sender remains accountable until the receiver acknowledges. Every handover includes:
1. Work ID / parent ID; sender and receiver roles.
2. Current status and completed vs attempted vs proposed work.
3. Deliverables, commit/file links and immutable evidence.
4. Tests performed, results, environment/version and limitations.
5. Decisions, authority state, risks, blockers and dependencies.
6. Estimated vs actual time, due date and variance.
7. KPI observations with source, period and data-quality grade.
8. Next action, named owner and deadline.

Receiver response must be **ACKNOWLEDGED** or **RETURNED** with exact missing fields. Submission is not acceptance; no implicit acceptance; no self-approval.

## 3. Standard lifecycle

`RECEIVED → VALIDATING → READY → IN_PROGRESS → SUBMITTED → UNDER_REVIEW → ACCEPTED → CLOSED`

Exceptions: `BLOCKED`, `RETURNED_FOR_CORRECTION`, `REJECTED`, `UNAVAILABLE`. Preserve all failed attempts. A completed status without actual effort, evidence, accepted handover and required KPI disposition is invalid.

## 4. Common KPI dictionary

| KPI | Formula | Data source / cadence |
|---|---|---|
| On-time accepted delivery | accepted deliverables on/before due date ÷ deliverables due | Work register; daily/weekly |
| First-pass acceptance | deliverables accepted without material rework ÷ deliverables reviewed | Review log; weekly |
| Evidence completeness | required evidence items present ÷ required evidence items | Handover packet; each handoff |
| Handover acknowledgement latency | receiver acknowledgement time − handoff sent time | Handover timestamps; weekly median |
| Rework rate | returned deliverables requiring correction ÷ deliverables reviewed | Review register; weekly |
| Timebox variance | actual minutes − estimated minutes | Time log; each task |
| Blocker age | now − blocker opened time | Blocker register; daily |
| Cost per accepted deliverable | evidenced direct cost ÷ accepted deliverables | Cost ledger; monthly; UNAVAILABLE if costs absent |

Every KPI must state numerator, denominator, population, period, exclusions, source, owner, target rationale, sample size and data-quality grade. Establish a baseline before setting numeric targets. Never substitute missing data with zero or infer causation from correlation.

## 5. Project-specific outcome KPIs

- Request-to-provider acceptance time = accepted timestamp − valid request timestamp; report median and P90.
- Match completion rate = requests resulting in verified completed service ÷ eligible requests.
- Provider response rate = requests with provider response ÷ requests delivered to eligible providers.
- Complaint recurrence = repeated issue cases ÷ resolved cases in cohort/window.
- Provider/customer retention = repeat completed service / repeat booking within defined cohort and window.
- Acquisition CAC by customer/provider/contractor segment only from evidenced attributable costs and verified new paying customers.

Outcome KPIs are not reported until their authoritative event/data source is connected and validated. Until then mark **NOT_INSTRUMENTED** or **UNAVAILABLE**, not zero.

## 6. Role-specific professional references

- PMI PMBOK Guide 8th Edition: https://www.pmi.org/standards/pmbok
- ISO 9001:2026 official publication information: https://committee.iso.org/sites/tc176/home/news/content-left-area/news-and-updates/news.html
- ISO 31000:2018 and revision status: https://www.iso.org/standard/31000 and https://www.iso.org/standard/88574.html
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- OWASP ASVS 5.0.0: https://asvs.owasp.org/
- Jurisdiction-specific official consumer, commercial, labor/contractor, privacy, identity verification and payment rules; verify the exact regulator and law for the market before relying on it.

Record exact title, publisher, edition/version, jurisdiction, official URL, section/clause actually consulted, checked-at timestamp, reviewer, applicability and impact. Weekly review official publisher/regulator pages; statuses: UPDATED, NO_NEW_UPDATE_FOUND, POSSIBLE_UPDATE_REQUIRES_REVIEW, UNAVAILABLE_TO_VERIFY, SUPERSEDED_OR_WITHDRAWN, NOT_CHECKED. A search result snippet is not currency evidence. Legal applicability must be confirmed by qualified counsel; this SOP is not a legal opinion.

## 7. Acceptance and stop rules

- No deliverable is accepted without linked artifact and reproducible evidence.
- The executor cannot be their own reviewer.
- No external outreach, paid spend, customer-data export, billing action, production mutation or legal/commercial commitment is authorized by this SOP.
- Preserve existing project boundaries and approvals.
- Report actual work only; separate facts, inferences, assumptions and unknowns.
- Daily reports: completed, attempted, blocked, proposed; time planned/actual; handovers pending; KPI values and evidence; next owner and deadline.
