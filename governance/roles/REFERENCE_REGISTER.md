# San3a — Controlled Professional Reference Register

**Status:** DRAFT_FOR_FOUNDER_REVIEW  
**Version:** 0.1  
**Custodian:** COO; each Domain Manager owns domain-specific references  
**Review:** Weekly change scan; formal review quarterly  
**Applies to:** All 21 documented roles

## Purpose and control rules
This register identifies professional sources informing San3a role procedures and assessments.

- Prefer primary publishers, standards bodies, regulators and official product documentation.
- Record exact title, publisher, edition/version, publication/update date, official URL, access date, mapped topics/roles and reviewer.
- A listed link does not prove an agent opened, read, understood or applied it.
- Do not claim certification, formal compliance or licensed access merely because a framework is listed.
- Respect copyright and licensing; do not reproduce restricted standards in assessment banks.
- If edition, URL or current status cannot be verified, mark UNVERIFIED and exclude unsupported claims from testing.
- New editions do not automatically change San3a policy. COO assesses impact; authorized owner approves changes.

## Cross-functional core references
| ID | Reference | Official source | Main application |
|---|---|---|---|
| REF-GOV-01 | ISACA COBIT 2019 Framework | https://www.isaca.org/resources/cobit | Governance/management distinction, risk, resources, performance |
| REF-PM-01 | PMI PMBOK Guide, Eighth Edition (2025) | https://www.pmi.org/standards/pmbok | Scope, schedule, finance, stakeholders, resources, risk, value |
| REF-QMS-01 | ISO 9001:2026 — Quality management systems | https://www.iso.org/standard/9001 | Process ownership, documented information, performance, improvement |
| REF-RISK-01 | ISO 31000:2018 — Risk management guidelines | https://www.iso.org/standard/31000 | Risk identification, analysis, evaluation, treatment, monitoring |
| REF-CTRL-01 | COSO Internal Control Integrated Framework / Monitoring guidance | https://www.coso.org/guidance-on-ic | Control environment, activities, information and monitoring |
| REF-SVC-01 | PeopleCert ITIL 4 Continual Improvement | https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil-4-practitioner-continual-improvement-3871 | Service improvement, measurement and learning |

These are the references already identified in the COO framework. Verify edition/status and official page details at each formal review. Their inclusion does not imply San3a certification or compliance.

## Mandatory role-specific source packs
| Role family | Required source categories |
|---|---|
| Founder / COO / San3a Agent | Governance, portfolio/project management, internal control, risk, performance |
| Intake Controller / Dispatcher / Results Monitor | Workflow, requirements traceability, service operations, evidence and control design |
| Product Manager | Product discovery, strategy, requirements, outcomes and analytics |
| Customer Journey & Service Design | Service design, CX research, journey mapping and service blueprints |
| UX/UI Design | WCAG, platform human-interface guidance, responsive design, Arabic/RTL usability |
| Engineering / Executor | Secure SDLC, language/framework official docs, code review, testing, architecture |
| QA Manager | ISTQB materials where applicable, risk-based testing, test design and defect lifecycle |
| Security & Privacy | OWASP primary guidance, NIST CSF/SSDF, applicable privacy laws and regulator guidance |
| DB/SRE | Database vendor docs, SRE, backup/recovery, availability, observability, access control |
| Operations & Support | Service management, complaint handling, incident/problem management |
| Growth & Market Research | Research ethics, survey design, experimentation, acquisition/retention |
| Data & Product Analytics | Statistical methods, data quality, metric definitions, privacy-preserving analytics |
| Risk, Controls & Compliance | COSO, ISO 31000, applicable laws/regulations and control testing |
| Commercial & Legal Liaison | Applicable Egyptian/Saudi laws and official regulator guidance by jurisdiction |

Each role-specific source must be added with exact title/version, publisher, official URL, verification date and mapping before claiming complete professional-reference coverage. Do not invent sources to fill gaps.

## Lifecycle statuses
PROPOSED; VERIFIED_CURRENT; UNDER_REVIEW; SUPERSEDED; WITHDRAWN; UNAVAILABLE.

## Required register fields
Reference ID; exact title; publisher; edition/version; publication/update date; official URL; last verified UTC; status; topics; mapped roles; mapped SOP/KPI; licensing note; reviewer; change impact; approval reference.

## Maintenance and evidence boundary
Weekly, the custodian records publisher notices, broken links and possible changes. Quarterly, each Domain Manager confirms relevance and detects superseded sources. A material change triggers an impact assessment and versioned proposal. The register proves only that a source was recorded and checked to the extent documented; it does not prove comprehension.

## Weekly currency-control procedure (mandatory)
Every active reference is checked once each week against its official publisher, standards body, regulator or product-documentation source. The custodian records a dated evidence row even when nothing new has been issued. Quarterly formal review remains in place; it does not replace the weekly scan.

The weekly report uses exactly one status per source:
- UPDATED — a new edition, amendment, erratum, notice or withdrawal was confirmed from an official source.
- NO_NEW_UPDATE_FOUND — the relevant official page/feed was checked and no newer applicable material was identified.
- POSSIBLE_UPDATE_REQUIRES_REVIEW — a candidate change exists but is not yet verified or its applicability is unclear.
- UNAVAILABLE_TO_VERIFY — access, paywall, broken link or ambiguous publisher information prevents adequate verification.
- SUPERSEDED_OR_WITHDRAWN — official publisher confirms the source was replaced or withdrawn.
- NOT_CHECKED — no check evidence exists; this is an exception, not a no-change result.

For each weekly check capture source ID, exact title, edition/version, official page/feed URL, UTC check timestamp, checker, outcome, evidence, reason when no update/unavailable, and impact/action owner. A statement that the publisher issued no new edition/notice is permitted only when supported by the official page/feed checked. Do not use search snippets or cached pages as sole proof. Paywalled full text cannot be described as fully verified when only catalogue metadata was available.

Any change is assessed for affected roles, procedures, exam cases/answer keys, training, controls and San3a policy. New external guidance does not automatically change internal policy. Use UNDER_REVIEW until an authorized impact decision is made. The Friday COO report must show every active source, including NO_NEW_UPDATE_FOUND rows and all NOT_CHECKED/UNAVAILABLE exceptions.

### Weekly reference scan log template
| Week (UTC) | Reference ID | Version last confirmed | Version/change found | Official page/feed checked | Checked at (UTC) | Outcome | Reason/evidence | Impact owner/status |
|---|---|---|---|---|---|---|---|---|
| YYYY-WW | REF-XXX | | | | | | | |

No row may be marked NO_NEW_UPDATE_FOUND without a verifiable official-page check for that week.
