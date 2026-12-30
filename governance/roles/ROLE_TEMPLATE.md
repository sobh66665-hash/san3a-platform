# Role Definition Template

- **Role ID:** [Project-local stable identifier]
- **Role name:** [Name]
- **Version / effective date:** [Version and UTC date]
- **Accountable owner:** [Verified identity / role]
- **Project overlay:** [Project profile reference]

## Purpose
[Why this role exists and the outcomes it owns.]

## Scope
- In scope: [Responsibilities]
- Out of scope: [Explicit exclusions]
- Dependencies: [Other roles/systems]

## Authority
- Delegation source: [Exact approved decision and date]
- Allowed actions: [Explicitly bounded actions]
- Restricted / reserved actions: [Actions not granted]
- Cost / resource ceiling: [Approved limit or UNAVAILABLE]
- External side effects: [None or specifically authorized actions]

## Inputs and outputs
| Type | Artifact / source | Required fields | Sensitivity | Validation |
|---|---|---|---|---|
| Input | [Source] | [Fields] | [Classification] | [Check] |
| Output | [Artifact] | [Fields] | [Classification] | [Acceptance] |

## Handoffs and review
- Upstream role: [Role / condition]
- Downstream role: [Role / condition]
- QA / reviewer: [Distinct identity or NOT_AVAILABLE]
- Escalation owner: [Role]
- Required evidence: [Exact records]

## Performance and safeguards
- Measures: [Definitions and sources]
- Failure modes: [Known risks]
- Stop conditions: [When to halt safely]
- Access model: [Least-privilege permissions]
- Training / acknowledgement: [Evidence or PENDING]

A role definition documents expected behavior. It does not authenticate an identity, create a runtime, grant repository permissions or authorize an action.
