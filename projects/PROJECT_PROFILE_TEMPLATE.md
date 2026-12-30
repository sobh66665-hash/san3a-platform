# Project Profile Template

**Status:** TEMPLATE — replace every bracketed value before use.
**Project name:** [Project name]
**Repository:** [owner/repository]
**Owner:** [Accountable owner]
**Version / effective date:** [Version and UTC date]

## 1. Purpose and users
[Describe the product/service purpose, intended users and the platform's responsibility boundary.]

## 2. Approved scope
- In scope: [Approved capabilities, journeys and environments.]
- Out of scope: [Explicit exclusions.]
- Geographic / organizational scope: [Approved boundary.]
- Current phase: [Discovery / build / verification / operations.]

## 3. User roles and authority
| Role | Purpose | Allowed actions | Restricted actions | Evidence source |
|---|---|---|---|---|
| [Role] | [Purpose] | [Allowed] | [Restricted] | [Approved source] |

Do not treat repository access, account ownership or a role label as proof of business authority. Map each role to a verified identity and approved delegation source.

## 4. Core user journeys
For each journey, record:
- Journey name and user role.
- Entry point and preconditions.
- Expected steps and completion condition.
- Error, empty, loading and recovery states.
- Accessibility, language and responsive requirements.
- Evidence and acceptance criteria.

## 5. Data and privacy
- Data categories: [Public / internal / confidential / restricted.]
- Personal or sensitive data: [Whether present and why necessary.]
- Collection minimization: [Minimum required fields.]
- Access model: [Who may access each category.]
- Storage, retention and deletion: [Approved provider and policy.]
- Logging and evidence restrictions: [What must never appear in logs or artifacts.]

## 6. Systems and integrations
| System / integration | Purpose | Environment | Data exchanged | Credential owner | Approval / status |
|---|---|---|---|---|---|
| [System] | [Purpose] | [Test / production] | [Data] | [Owner] | [Approved / blocked / not configured] |

Never copy secrets, environment variables, live data, service accounts or integration permissions from another repository.

## 7. Risk and operational controls
- Key product, security, privacy, legal and operational risks.
- Mandatory controls and evidence requirements.
- Incident owner and escalation path.
- Backup/recovery expectations where applicable.
- Rollback/containment requirements for material changes.
- Cost ceiling and how actual usage is evidenced.

## 8. Measures and reporting
| Measure | Definition | Source | Cadence | Owner |
|---|---|---|---|---|
| [KPI] | [Formula] | [Instrumented source] | [Cadence] | [Owner] |

Do not report a metric as measured when the source is unavailable or the event is not instrumented.

## 9. Acceptance and evidence
Every task must identify the exact commit/build, environment, test method, result and evidence location. Use the shared work statuses only:
- COMPLETED
- ATTEMPTED
- PROPOSED
- BLOCKED
- NOT_RUN
- UNAVAILABLE
- REJECTED

Use FACT, ASSUMPTION, HYPOTHESIS, RECOMMENDATION and DECISION for evidence classification; do not use UNVERIFIED as a work status.

## 10. Approval and change history
| Date (UTC) | Change | Decision owner | Evidence / decision reference |
|---|---|---|---|
| [Date] | [Change] | [Owner] | [Reference] |

This profile documents project context; it does not itself grant authority or approve restricted actions.
