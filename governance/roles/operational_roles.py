"""Operational validation gates for the first four workflow roles.

These are deterministic local contracts, not a durable queue, GitHub API runtime,
independent human identity provider, or application-level QA service.
"""
from __future__ import annotations

ACTIVE_ASSIGNMENT_STATES = {"ASSIGNED", "ACKNOWLEDGED", "IN_PROGRESS", "SUBMITTED", "UNDER_REVIEW"}
DISPATCH_AUTHORIZATION_STATES = {"EXECUTION_AUTHORIZED", "NOT_REQUIRED"}


def validate_assignment(assignment, active_assignments=()):
    errors = []
    if not isinstance(assignment, dict):
        return ["ASSIGNMENT_MUST_BE_OBJECT"]
    required = ("assignment_id", "work_id", "executor_id", "reviewer_id", "scope",
                "acceptance_criteria", "baseline_ref", "cost_ceiling", "approval_status",
                "authorization_ref", "evidence_requirements", "status")
    errors.extend("MISSING_ASSIGNMENT:" + k for k in required if assignment.get(k) in (None, "", [], {}))
    if assignment.get("approval_status") not in DISPATCH_AUTHORIZATION_STATES:
        errors.append("ASSIGNMENT_NOT_AUTHORIZED_FOR_DISPATCH")
    if assignment.get("executor_id") and assignment.get("reviewer_id") == assignment.get("executor_id"):
        errors.append("REVIEWER_MUST_DIFFER_FROM_EXECUTOR")
    if assignment.get("cost_ceiling") == "UNAVAILABLE":
        errors.append("COST_CEILING_UNAVAILABLE_BLOCKS_DISPATCH")
    if assignment.get("baseline_ref") in (None, "", "mutable", "latest"):
        errors.append("IMMUTABLE_BASELINE_REQUIRED")
    for prior in active_assignments or ():
        if not isinstance(prior, dict) or prior.get("status") not in ACTIVE_ASSIGNMENT_STATES:
            continue
        same_executor = prior.get("executor_id") == assignment.get("executor_id")
        same_scope = prior.get("scope_key") == assignment.get("scope_key") and bool(assignment.get("scope_key"))
        same_work = prior.get("work_id") == assignment.get("work_id")
        if same_executor and (same_scope or same_work):
            errors.append("ACTIVE_ASSIGNMENT_OVERLAP:" + str(prior.get("assignment_id", "UNKNOWN")))
    return errors


def validate_executor_acknowledgement(assignment, acknowledgement):
    errors = []
    if not isinstance(assignment, dict) or not isinstance(acknowledgement, dict):
        return ["ACKNOWLEDGEMENT_AND_ASSIGNMENT_MUST_BE_OBJECTS"]
    if acknowledgement.get("assignment_id") != assignment.get("assignment_id"):
        errors.append("ACK_ASSIGNMENT_ID_MISMATCH")
    if acknowledgement.get("executor_id") != assignment.get("executor_id"):
        errors.append("ACK_EXECUTOR_MISMATCH")
    if acknowledgement.get("scope_hash") != assignment.get("scope_hash"):
        errors.append("ACK_SCOPE_BASELINE_MISMATCH")
    if acknowledgement.get("decision") not in {"ACKNOWLEDGED", "RETURNED_FOR_CORRECTION", "DECLINED"}:
        errors.append("INVALID_ACK_DECISION")
    if acknowledgement.get("decision") == "ACKNOWLEDGED" and not acknowledgement.get("acknowledged_at"):
        errors.append("ACK_TIMESTAMP_REQUIRED")
    return errors


def validate_independent_review(review):
    if not isinstance(review, dict):
        return ["REVIEW_MUST_BE_OBJECT"]
    required = ("work_id", "reviewer_id", "author_id", "executor_id", "review_scope",
                "acceptance_criteria", "evidence_refs", "conflict_declaration",
                "recommendation")
    errors = ["MISSING_REVIEW:" + k for k in required if review.get(k) in (None, "", [], {})]
    if not isinstance(review.get("findings"), list):
        errors.append("REVIEW_FINDINGS_MUST_BE_LIST")
    reviewer = review.get("reviewer_id")
    if reviewer and reviewer in {review.get("author_id"), review.get("executor_id")}:
        errors.append("REVIEWER_NOT_INDEPENDENT")
    if review.get("conflict_declaration") != "NO_CONFLICT":
        errors.append("CONFLICT_MUST_BE_RESOLVED_OR_REVIEWER_RECUSED")
    if review.get("recommendation") not in {"PASS", "FAIL", "PARTIAL", "RETURN_FOR_CORRECTION"}:
        errors.append("INVALID_REVIEW_RECOMMENDATION")
    if review.get("recommendation") == "PASS" and not review.get("evidence_refs"):
        errors.append("PASS_REQUIRES_EVIDENCE")
    return errors


def validate_qa_report(report):
    if not isinstance(report, dict):
        return ["QA_REPORT_MUST_BE_OBJECT"]
    required = ("work_id", "tested_commit", "environment", "acceptance_criteria",
                "test_cases", "executed_tests", "failed_tests", "skipped_tests",
                "defects", "untested_items", "recommendation")
    errors = ["MISSING_QA:" + k for k in required if report.get(k) is None]
    if report.get("tested_commit") in ("", "latest", "working-tree"):
        errors.append("FIXED_TESTED_VERSION_REQUIRED")
    for key in ("test_cases", "executed_tests", "failed_tests", "skipped_tests"):
        value = report.get(key)
        if value is not None and (not isinstance(value, int) or value < 0):
            errors.append("INVALID_COUNT:" + key)
    if all(isinstance(report.get(k), int) for k in ("test_cases", "executed_tests", "failed_tests", "skipped_tests")):
        if report["executed_tests"] + report["skipped_tests"] != report["test_cases"]:
            errors.append("TEST_COUNTS_DO_NOT_RECONCILE")
        if report["failed_tests"] > report["executed_tests"]:
            errors.append("FAILED_COUNT_EXCEEDS_EXECUTED")
    if report.get("recommendation") == "PASS":
        if report.get("failed_tests") != 0 or report.get("skipped_tests") != 0:
            errors.append("PASS_PROHIBITED_WITH_FAILURES_OR_SKIPS")
        if report.get("untested_items"):
            errors.append("PASS_PROHIBITED_WITH_UNTESTED_ITEMS")
        if report.get("defects"):
            errors.append("PASS_PROHIBITED_WITH_OPEN_DEFECTS")
    if report.get("recommendation") not in {"PASS", "FAIL", "PARTIAL"}:
        errors.append("INVALID_QA_RECOMMENDATION")
    return errors
