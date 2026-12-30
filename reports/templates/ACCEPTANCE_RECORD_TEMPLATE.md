# Acceptance Evidence Record

- **Work item / ID:** [ID]
- **Project / repository:** [Owner/repository]
- **Requirement source:** [Approved decision/spec and version]
- **Owner / executor:** [Verified identity and role]
- **Reviewer:** [Distinct reviewer identity, or NOT_AVAILABLE]
- **Candidate commit:** [40-character SHA]
- **Environment / build:** [Exact environment and build]
- **Test data classification:** [Synthetic / anonymized / approved non-production / other]

## Scope and preconditions
- In scope: [Specific behavior]
- Out of scope: [Explicit exclusions]
- Preconditions: [Required state, permissions and configuration]

## Test cases
| Case | Steps / input | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|
| [Positive] | [Steps] | [Expected] | [Observed] | PASS / FAIL / NOT_RUN / BLOCKED / UNAVAILABLE | [Link] |
| [Negative] | [Steps] | [Expected] | [Observed] | PASS / FAIL / NOT_RUN | [Link] |
| [Boundary] | [Steps] | [Expected] | [Observed] | PASS / FAIL / NOT_RUN | [Link] |
| [Recovery] | [Steps] | [Expected] | [Observed] | PASS / FAIL / NOT_RUN | [Link] |

## Review and decision
- Reviewer independence verified: YES / NO / NOT_AVAILABLE
- Open defects: [List]
- Residual risks: [List]
- Acceptance decision: ACCEPT / REJECT / CONDITIONAL / NOT_DECIDED
- Decision owner and evidence: [Identity / source]

A green CI check proves only the checks executed by that workflow. It does not prove live integration, authorization, privacy, concurrency, or user-journey behavior unless those exact cases were run and evidenced.
