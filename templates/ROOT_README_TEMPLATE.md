# [Project Name]

[One-paragraph description of the product and this repository's responsibility boundary.]

## Repository purpose

- **Project:** [Project name]
- **Owner:** [Accountable owner / team]
- **Repository:** [owner/repository]
- **Default branch:** [Branch]
- **Project profile:** [Link to PROJECT_PROFILE.md]
- **Current status:** [Verified status with date/source]

State clearly whether this repository contains application source, shared governance controls, infrastructure, documentation or another responsibility. Do not imply that a governance repository is the complete application source.

## Scope

- In scope: [Approved responsibilities and systems.]
- Out of scope: [Explicit exclusions.]
- Environments: [Local / test / staging / production, as approved.]
- Source of truth: [Approved project documents and decision references.]

## Repository structure

[Describe the actual folders and what belongs in each. Remove entries that do not exist.]

- `.github/` — repository workflows and issue templates.
- `governance/` — shared controls, role definitions and reference records.
- `projects/` — this repository's project-specific profile.
- `reports/` — evidence-backed execution, acceptance and incident reports.
- `tests/` — automated tests and workflow guards.
- `templates/` — copy-ready README and issue-form examples; review before activation.
- `src/` — [Application source, if this repository actually contains it.]

## Setup and development

[Document prerequisites and approved setup commands. Never include real secrets.]

1. [Clone/access instructions.]
2. [Install dependencies.]
3. [Configure local test environment using an approved secret store or local ignored environment file.]
4. [Run tests and checks.]

## Verification

Record test results against the exact commit and environment. Distinguish unit/helper tests from integration, end-to-end and production verification. Use the shared evidence-state definitions.

## Security and data handling

- Never commit credentials, `.env` values, service-role keys, customer data, identity documents or production exports.
- Follow the project's approved data classification and least-privilege access model.
- Report vulnerabilities through the repository's approved private reporting route.
- Do not place private workspace URLs, identifiers or restricted internal procedures in public files or discussions.

## Change control

- Use short-lived feature branches and pull requests.
- Include scope, acceptance criteria, test evidence and residual risks.
- Obtain the required independent review for sensitive changes.
- Do not change protected branches or perform external side effects without the applicable authorization.

## Reporting

Use the templates in `reports/templates/` for daily execution, acceptance evidence, incidents and work-item intake. A template is not evidence that work occurred; completed reports must cite the exact artifact, commit and test result.

## Ownership and maintenance

- **Maintainer:** [Verified role/team]
- **Escalation:** [Approved route]
- **Last reviewed:** [Date and source]
- **Next review trigger:** [Date/event]

Replace all bracketed placeholders and verify every linked path before using this file as the repository's root README.