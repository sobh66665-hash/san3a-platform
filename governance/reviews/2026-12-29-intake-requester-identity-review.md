# San3a Intake Review — Requester Identity vs Business-Role Verification

**Date:** 2026-12-29  
**Review type:** Documentation-only static review and test design  
**Repository:** `sobh66665-hash/san3a-platform`  
**Branch reviewed:** `fix/intake-receipt-integrity-2026-12-29`  
**Related change:** Draft PR #8 — Harden San3a intake controls and require governance/reference reviews  
**Disposition:** Finding recorded; no workflow code changed; not approved for merge.

## 1. Scope and safety

This review inspected the existing intake workflow and role-routing documentation only. It did not execute an issue intake, dispatch an agent, alter application code, change database/Auth/RLS, use Lovable credits, call paid services, access or change secrets, deploy, or merge a pull request.

The repository's role-routing procedure describes GitHub Issue intake as the approved request channel and explicitly distinguishes documented roles from active autonomous agent runtimes. The current workflow is GitHub Actions automation, not an autonomous AI-agent runtime.

## 2. Corrected finding — identity and role were coupled, not missing

A deeper line-by-line review found that the previous version already assigned `TASK_REQUESTED_BY = ACTOR` for issue events, and assigned an owner-associated requester label. Therefore, the earlier statement that an owner-authored issue necessarily remained `Unknown` was inaccurate and is withdrawn.

The actual design defect was semantic coupling: `requester_known` required both a non-empty identity and `REQUESTER_ROLE != "Other"`. This conflated authenticated requester identity with a claimed business role. The event guard also limits this write-capable workflow to repository-owner issue events, but an OWNER association is not proof of a business role or delegated authority.

**Corrected impact:** The workflow did not express the required independent controls clearly. An authenticated requester should be eligible for COO triage while business role/authority remains explicitly `UNVERIFIED`; missing or mismatched requester identity should remain in source verification. COO approval and all execution/restricted-action gates remain separate.

## 3. Required semantic separation

The correction must distinguish three different facts:

- **Authenticated account identity:** the GitHub account that created the issue; can be populated from the event payload.
- **Claimed/requester display identity:** a label for the person who submitted the request; can default to the authenticated issue creator when omitted.
- **Verified business role and delegated authority:** must remain `UNVERIFIED` unless an approved business-role mapping or request-scoped authority evidence verifies it.

A GitHub `OWNER` association is not, by itself, proof of a business role or delegated COO authority. Correcting requester identity must not weaken the separate COO approval gate or create planning/execution authority.

## 4. Proposed bounded remediation — pending code change and review

On the existing PR #8 branch only:

1. For an `issues` event, if the requester display field is blank or `Unknown`, populate it from the authenticated issue creator login.
2. Do not infer or upgrade the requester's business role from the GitHub author association.
3. Define requester identity completeness independently from business-role verification.
4. Permit an authenticated request with an unverified business role to reach **COO triage only**, while preserving the explicit role-verification requirement before planning approval.
5. Keep manual dispatch with no identifiable requester in clarification/source-verification state.
6. Keep issue-comment decision commands bound to the authenticated comment author and the configured COO approver identity; do not replace the original issue requester with a later commenter.
7. Preserve the current public-repository event guard and all restricted-action gates.

The workflow correction is now implemented on this branch in commit `43dd15c7726f88430cea3bbf074d8178f925c5d4`. It resolves issue requester identity from the authenticated issue author (with actor fallback), requires manual-dispatch requester identity to match the authenticated actor, and keeps business-role verification explicitly UNVERIFIED. It does not grant planning or execution authority.

## 5. Required regression tests

| Test | Input / scenario | Expected result |
|---|---|---|
| RQ-01 | Owner-authored issue; requester field omitted | Requester identity populated from issue creator; business role remains unverified |
| RQ-02 | Owner-authored issue; requester field explicitly supplied | Supplied requester label preserved; role remains separately evaluated |
| RQ-03 | Manual dispatch; requester omitted | No invented requester; clarification/source-verification remains |
| RQ-04 | Issue comment by a different account | Original requester remains the issue creator; commenter is used only as decision actor |
| RQ-05 | GitHub OWNER association without approved business-role mapping | Must not count as verified business role or COO authority |
| RQ-06 | Authenticated requester, role unverified, ordinary unrestricted request | May reach COO triage only; cannot approve planning |
| RQ-07 | Restricted action requested | Existing restricted-action gate remains blocking |
| RQ-08 | Non-owner public issue/comment event | Existing job-level event guard prevents the write-capable intake job from running |

## 6. Acceptance evidence required

- Source diff showing requester identity fallback only for issue creation events.
- Tests RQ-01 through RQ-08 passing on the exact PR head.
- CI logs tied to the exact tested commit SHA.
- Negative evidence that OWNER association alone does not satisfy business-role verification.
- Negative evidence that intake/triage does not authorize planning, execution, paid services, Lovable credits, production, database, Auth/RLS, secrets, or deployment.
- Independent review of the workflow diff and event/permission boundaries.

## 7. Current disposition

- Earlier static finding (“issue creator identity was not copied”): **WITHDRAWN AS INACCURATE** after deeper review.
- Corrected finding (identity/role semantic coupling): **CONFIRMED**.
- Workflow correction: **IMPLEMENTED** in commit `43dd15c7726f88430cea3bbf074d8178f925c5d4`.
- Regression self-tests: **ADDED TO THE WORKFLOW, NOT YET EXECUTED ON THIS COMMIT**.
- GitHub Actions run for this commit: **NO PUSH RUN RETURNED** by the available run lookup.
- End-to-end issue-event intake: **NOT VERIFIED**; no test issue was created.
- Autonomous San3a Agent handoff: **NOT IMPLEMENTED / NOT VERIFIED**.
- Merge authorization: **NOT GRANTED**; PR #8 remains a draft pending independent review and test evidence.
