# San3a — 21-Role Test Evidence Record

**Status:** TEMPLATE — not an execution record and not an approval.
**Parent work item:** GitHub Issue #21
**Purpose:** Capture reproducible evidence for the planned 21-role assessment without implying that any role has an active runtime.

## 1. Frozen test baseline

- Test run ID:
- Parent request: Issue #21
- Repository commit SHA:
- Test plan version:
- Role catalog version / commit:
- Role operationalization matrix version / commit:
- Reference register version / commit:
- Environment and access boundary:
- Planned start (ISO-8601 with timezone):
- Planned finish (ISO-8601 with timezone):
- Hard stop:
- Actual start:
- Actual finish:
- Actual effort (minutes):
- Executor identity / role:
- Receiver:
- Reviewer identity:
- Independence / conflict declaration:
- Cost status: UNAVAILABLE until evidenced
- Test scope in:
- Test scope out:

## 2. Role result register

Create exactly one row per catalog role. Do not rename roles or infer a runtime from a documented contract.

| Role ID / catalog name | Runtime state | Work ID | Test cases executed / planned | Result | Evidence links | Defect IDs | Reviewer | Handover status | Next owner / due |
|---|---|---|---:|---|---|---|---|---|---|
| R01 — Founder | | | | | | | | | |
| R02 — Chief Operating Officer (COO) | | | | | | | | | |
| R03 — San3a Agent — Project Coordination Lead | | | | | | | | | |
| R04 — Intake Controller | | | | | | | | | |
| R05 — Task Dispatcher | | | | | | | | | |
| R06 — Domain Manager — Common Role | | | | | | | | | |
| R07 — Product Manager / Product Owner | | | | | | | | | |
| R08 — Customer Journey & Service Design Manager | | | | | | | | | |
| R09 — UX/UI Design Manager | | | | | | | | | |
| R10 — Engineering Manager | | | | | | | | | |
| R11 — Software Quality Assurance (QA) Manager | | | | | | | | | |
| R12 — Security & Privacy Manager | | | | | | | | | |
| R13 — Database & Site Reliability (DB/SRE) Manager | | | | | | | | | |
| R14 — Operations & Customer Support Manager | | | | | | | | | |
| R15 — Growth & Market Research Manager | | | | | | | | | |
| R16 — Data & Product Analytics Manager | | | | | | | | | |
| R17 — Risk, Controls & Compliance Manager | | | | | | | | | |
| R18 — Commercial & Legal Liaison | | | | | | | | | |
| R19 — Executor / Implementing Specialist | | | | | | | | | |
| R20 — Results Monitor | | | | | | | | | |
| R21 — Independent Reviewer | | | | | | | | | |

Allowed runtime states: OPERATIONAL_VERIFIED (only with all matrix criteria met), AUTOMATION_PARTIAL, CONTRACT_DEFINED, DOCUMENTED_NOT_ACTIVE, NOT_IMPLEMENTED, UNVERIFIED.

Allowed test results: PASS, FAIL, PARTIAL, NOT_TESTABLE, NOT_RUN. A PASS requires a reproducible test, evidence, and acceptance criteria met. NOT_RUN is not NOT_TESTABLE. A role without an attributable active runtime cannot receive an operational PASS merely because its documentation or CI checks pass.

## 3. Minimum test-case record

Repeat this block for each test case.

- Test case ID:
- Role ID / exact catalog name:
- Work ID / assignment ID:
- Scenario: normal / missing input / conflicting input / out-of-scope / unauthorized action / tool failure / handover
- Preconditions and frozen inputs:
- Authority state and allowed actions:
- Expected result and measurable acceptance criteria:
- Actual observed result:
- Result: PASS / FAIL / PARTIAL / NOT_TESTABLE / NOT_RUN
- Evidence URL(s), commit, artifact or timestamped capture:
- Environment / version:
- Limitation or deviation:
- Defect ID (if any):
- Executor and actual time:
- Reviewer and review outcome:

## 4. Defect and retest log

| Defect ID | Test case / role | Severity | Reproduction and evidence | Owner | Due date | Fix reference | Retest result / evidence | Status |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

Do not erase the original failed result after a fix. Link the retest as a new evidence event.

## 5. KPI calculation

Report raw numerator, denominator, period, source and exclusions. If source data is absent, use NOT_MEASURED or UNAVAILABLE; never enter zero as a substitute.

- Role test coverage = roles with at least one executed test case / 21.
- Case pass rate = PASS cases / all executed cases. Report PARTIAL and NOT_TESTABLE separately.
- Evidence completeness = required evidence items present / required evidence items.
- Handover acknowledgement rate = handovers acknowledged / handovers sent.
- On-time acceptance = deliverables accepted by due time / deliverables due.
- Rework rate = reviewed handovers returned for correction / handovers reviewed.
- Time variance (minutes) = actual effort − planned effort.
- Cost per accepted deliverable = evidenced direct cost / accepted deliverables; UNAVAILABLE if cost evidence is absent.

## 6. Handover / acceptance

**Sender:**  
**Receiver:**  
**Sent at (ISO-8601):**  
**Status at handover:**  
**Deliverables and immutable links:**  
**Tests and results:**  
**Evidence / limitations:**  
**Decisions / authority state:**  
**Risks / blockers / dependencies:**  
**Planned vs actual time:**  
**KPI values and data-quality notes:**  
**Next action / owner / due:**  

Receiver response (choose one): ACKNOWLEDGED / RETURNED.  
If RETURNED, list exact missing or deficient fields. Sender remains accountable until ACKNOWLEDGED.

## 7. Final disposition

- Overall result:
- Unresolved critical defects:
- Roles not testable and reasons:
- Evidence gaps:
- Independent review findings:
- Founder decision reference (if required):
- COO acceptance decision:
- Final receiver acknowledgement:
- Closure date:

**Control statement:** This template is a blank evidence structure. It does not prove tests were performed, agents exist, references were consulted, or results were independently reviewed.
