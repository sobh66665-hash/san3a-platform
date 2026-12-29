# San3a — Reference Verification & Weekly Assessment SOP

**Status:** DRAFT_FOR_FOUNDER_REVIEW  
**Version:** 0.1  
**Accountable owner:** COO  
**Independent assurance:** Independent Reviewer

## 1. Purpose
Verify that roles understand and apply professional references and that weekly assessments are fair, difficult, role-relevant and evidence-based.

## 2. Weekly procedure
1. **Freeze source baseline:** Record reference register version, source editions/status, role procedure version and exam form version. Unverified/unavailable sources are excluded or supplied explicitly.
2. **Build role-specific forms:** Common governance core plus distinct specialist case. Keep answer key separate from candidate form.
3. **Independent item check:** Confirm one defensible answer where keyed, correct source/version/location, complete facts, realistic difficulty, role relevance, authority boundaries and valid rubric.
4. **Administer:** Record role, assessment ID, form version, UTC timestamps and exceptions. Do not claim an AI agent completed an exam without identity and submission evidence.
5. **Score:** Use the 100-point standard. Explain material deductions. Critical failure needs exact evidence and independent confirmation.
6. **Verify comprehension:** Confirm correct source/edition; relevant section; accurate paraphrase; distinction between source, professional guidance and San3a policy; and correct application including limits.
7. **Review and publish:** Independent Reviewer checks all critical failures/disputes and at least 20% of completed assessments weekly (minimum 2 where available; if fewer than 2, review all). Reviewer reports directly to COO.
8. **Remediate:** Assign targeted learning, supervised practice and new-form resit. Preserve original attempt and score.
9. **Report:** COO reports completion, role scores, first-attempt pass rate, critical failures, repeated gaps, remediation and data limitations.

## 3. Reference-use spot check
For each sampled material decision:
- Open the cited official source and confirm edition/status.
- Verify precise section/clause/page.
- Compare paraphrase with the source.
- Test whether the application follows from the source.
- Identify local policy or professional judgment presented as a source requirement.
- Record VERIFIED, PARTIAL, UNVERIFIED or INCORRECT.
- Create corrective action for material error.

Citation-only is E1, not comprehension. E3 requires accurate interpretation, application and independent verification.

## 4. Separation of duties
- Candidate cannot author, administer, score or approve own exam.
- Assessor cannot be sole reviewer of a critical failure.
- Independent Reviewer reports directly to COO and is independent of the reviewed work.
- COO exam must be administered/scored by an authorized independent assessor and independently reviewed; COO cannot self-score.
- Founder exam, if conducted, must also be administered by a separately appointed assessor and not self-scored.

## 5. Exceptions
Technical outage, leave, source unavailability or identity issue is recorded with reason and new due date, not a pass. If an item is defective, remove it from every affected candidate's denominator consistently and document the recalculation.

## 6. Records and retention
Retain versioned forms, answer keys, submissions, score sheets, reviewer notes, remediation and resit links. Restrict answer-key and assessment-record access. Define retention/access rules before live operation and avoid unnecessary sensitive personal data.

## 7. Capability limitation
This SOP is documented procedure only. It does not establish a live scheduler, exam platform, independent agent identities, automated grading or persistent agent memory. Until implemented and tested, weekly assessment is manual and evidence-based. A successful GitHub workflow is not proof of professional comprehension.

## 8. Founder presentation and approval every Friday

The weekly exam must use progressive practical cases and both multiple-choice and essay/open-response questions, as specified in the assessment standard.

Every Friday, COO compiles and presents the complete results package to the Founder. It must show role-by-role completion status, individual scores and component breakdowns, candidate answers/submission links, assessor rationale, reference verification, Independent Reviewer findings, critical-failure evidence, remediation and resit plan, and all unavailable items or process deviations.

The Founder records an explicit decision:
- APPROVED — result and follow-up accepted.
- RETURNED_FOR_REVIEW — evidence or scoring clarification required.
- REJECTED — result/process not accepted; reason and corrective action recorded.
- DEFERRED — decision postponed with owner and due date.

Until recorded, status remains PENDING_FOUNDER_APPROVAL. Silence is not approval. A protective pause for an immediate risk may be applied under existing authority, but no permanent role consequence is inferred solely from a pending exam result.

The COO preserves the submitted package and the Founder's decision as linked, versioned evidence. A weekly report must never claim approval without the corresponding decision record.


## 9. Mandatory weekly reference-currency scan
The COO/reference custodian performs and records a weekly scan for every active source pack, including sources with no changes. This is a check of source currency, not a claim that every reference has changed.

For each source, check the official publisher/standards-body/regulator page and any official updates, errata, amendment, revision, withdrawal or release notice. Record the exact page/feed, URL, UTC check timestamp, reviewer, current edition/version, last-known edition/version, evidence and outcome.

Use only these outcomes:
- UPDATED — official new version/change confirmed; record old/new version, release/effective date and impact.
- NO_NEW_UPDATE_FOUND — official relevant page/feed was checked and no newer applicable update was identified. State the page checked and date; where useful state that the publisher has not issued a new edition/notice since the previous check.
- POSSIBLE_UPDATE_REQUIRES_REVIEW — notice/version exists but authenticity or applicability remains unresolved.
- UNAVAILABLE_TO_VERIFY — access blocked, source broken, paywall prevents relevant verification, or publisher information is ambiguous; specify the reason and owner/date for retry.
- SUPERSEDED_OR_WITHDRAWN — publisher confirms replacement/withdrawal; identify replacement and impact.
- NOT_CHECKED — no evidence of a completed check. This is an exception, never equivalent to NO_NEW_UPDATE_FOUND.

A Friday report must show one row per active reference and a roll-up of all six outcomes. It must explicitly disclose unverified or unchecked sources and why. Do not infer that nothing changed from an unchanged URL, a search-engine snippet, an old cached copy or absence of a notice in an unreviewed feed. Do not claim full-text currency for paywalled standards when only the public catalogue page was accessible.

For each verified change, create an impact record covering affected roles, role procedures, exam blueprint/questions/answer keys, training, controls and policy. A new professional standard does not automatically amend San3a policy; changes follow the existing approval path. If applicability is unclear, set UNDER_REVIEW and do not test a disputed interpretation as settled fact.

### Weekly reference scan record
- scan_id / reporting_week:
- source_id / exact_title:
- publisher / official_page_or_feed:
- edition_version_last_confirmed:
- edition_version_newly_found:
- checked_at_utc:
- checked_by:
- outcome: UPDATED / NO_NEW_UPDATE_FOUND / POSSIBLE_UPDATE_REQUIRES_REVIEW / UNAVAILABLE_TO_VERIFY / SUPERSEDED_OR_WITHDRAWN / NOT_CHECKED
- evidence_url_or_capture_reference:
- reason_if_no_update_or_unavailable:
- impact_assessment:
- owner_and_due_date:
- independent_check_if_material:

The Independent Reviewer samples the weekly scan, checks source identity/version and challenges unsupported NO_NEW_UPDATE_FOUND claims. Friday's Founder package includes the full register status and scan evidence. If no update was found, report that plainly; it is not a deficiency when the check is evidenced.
