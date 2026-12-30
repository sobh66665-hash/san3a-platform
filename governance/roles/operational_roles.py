"""Operational validation gates for the first four workflow roles.

These are deterministic local contracts, not a durable queue, GitHub API runtime,
independent human identity provider, or application-level QA service.
"""
from __future__ import annotations
import re

ACTIVE_ASSIGNMENT_STATES = {"ASSIGNED", "ACKNOWLEDGED", "IN_PROGRESS", "SUBMITTED", "UNDER_REVIEW"}
DISPATCH_AUTHORIZATION_STATES = {"EXECUTION_AUTHORIZED", "NOT_REQUIRED"}


def is_immutable_commit_sha(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-fA-F]{40}", value) is not None


def validate_assignment(assignment, active_assignments=()):
    errors = []
    if not isinstance(assignment, dict):
        return ["ASSIGNMENT_MUST_BE_OBJECT"]
    required = ("assignment_id", "work_id", "executor_id", "reviewer_id", "scope",
                "acceptance_criteria", "baseline_ref", "cost_ceiling", "approval_status",
                "authorization_ref", "evidence_requirements", "status", "scope_hash")
    errors.extend("MISSING_ASSIGNMENT:" + k for k in required if assignment.get(k) in (None, "", [], {}))
    if assignment.get("approval_status") not in DISPATCH_AUTHORIZATION_STATES:
        errors.append("ASSIGNMENT_NOT_AUTHORIZED_FOR_DISPATCH")
    if assignment.get("executor_id") and assignment.get("reviewer_id") == assignment.get("executor_id"):
        errors.append("REVIEWER_MUST_DIFFER_FROM_EXECUTOR")
    if assignment.get("cost_ceiling") == "UNAVAILABLE":
        errors.append("COST_CEILING_UNAVAILABLE_BLOCKS_DISPATCH")
    if assignment.get("baseline_ref") in (None, "", "mutable", "latest"):
        errors.append("IMMUTABLE_BASELINE_REQUIRED")
    elif not is_immutable_commit_sha(assignment.get("baseline_ref")):
        errors.append("IMMUTABLE_COMMIT_SHA_REQUIRED")
    if not isinstance(active_assignments, (list, tuple)):
        errors.append("ACTIVE_ASSIGNMENTS_MUST_BE_LIST")
        active_assignments = ()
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
    if not isinstance(report.get("acceptance_criteria"), list) or not report.get("acceptance_criteria"):
        errors.append("QA_ACCEPTANCE_CRITERIA_REQUIRED")
    if not isinstance(report.get("test_cases"), int) or isinstance(report.get("test_cases"), bool) or report.get("test_cases", 0) < 1:
        errors.append("AT_LEAST_ONE_TEST_CASE_REQUIRED")
    if report.get("tested_commit") in ("", "latest", "working-tree"):
        errors.append("FIXED_TESTED_VERSION_REQUIRED")
    elif not is_immutable_commit_sha(report.get("tested_commit")):
        errors.append("TESTED_COMMIT_SHA_REQUIRED")
    for key in ("test_cases", "executed_tests", "failed_tests", "skipped_tests"):
        value = report.get(key)
        if value is not None and (not isinstance(value, int) or isinstance(value, bool) or value < 0):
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


def validate_intake_packet(packet):
    if not isinstance(packet, dict):
        return ["INTAKE_PACKET_MUST_BE_OBJECT"]
    required = ("work_id", "request_id", "source_ref", "requester_id", "raw_request",
                "received_at", "governance_status", "duplicate_status")
    errors = ["MISSING_INTAKE:" + key for key in required
              if packet.get(key) in (None, "", [], {})]
    if packet.get("source_ref") in ("unknown", "mutable", "latest"):
        errors.append("IMMUTABLE_SOURCE_REFERENCE_REQUIRED")
    if packet.get("governance_status") not in {"PASS", "NOT_REQUIRED"}:
        errors.append("GOVERNANCE_GATE_NOT_PASSED")
    if packet.get("duplicate_status") != "CLEAR":
        errors.append("DUPLICATE_CHECK_NOT_CLEAR")
    return errors


def run_first_four_pipeline(intake, assignment, acknowledgement, qa_report, review,
                             active_assignments=()):
    """Run a deterministic, side-effect-free end-to-end contract simulation."""
    stages = []

    def stop(stage, errors):
        stages.append({"stage": stage, "status": "BLOCKED", "errors": errors})
        return {"status": "BLOCKED", "stages": stages}

    intake_errors = validate_intake_packet(intake)
    if intake_errors:
        return stop("INTAKE", intake_errors)
    stages.append({"stage": "INTAKE", "status": "ACCEPTED", "errors": []})

    if not isinstance(assignment, dict):
        return stop("DISPATCH", ["ASSIGNMENT_MUST_BE_OBJECT"])
    if assignment.get("work_id") != intake.get("work_id"):
        return stop("DISPATCH", ["WORK_ID_MISMATCH_INTAKE_ASSIGNMENT"])
    dispatch_errors = validate_assignment(assignment, active_assignments)
    if dispatch_errors:
        return stop("DISPATCH", dispatch_errors)
    stages.append({"stage": "DISPATCH", "status": "ASSIGNED", "errors": []})

    ack_errors = validate_executor_acknowledgement(assignment, acknowledgement)
    if ack_errors:
        return stop("EXECUTOR_ACK", ack_errors)
    stages.append({"stage": "EXECUTOR_ACK", "status": "ACKNOWLEDGED", "errors": []})

    if not isinstance(qa_report, dict):
        return stop("QA", ["QA_REPORT_MUST_BE_OBJECT"])
    if qa_report.get("work_id") != intake.get("work_id"):
        return stop("QA", ["WORK_ID_MISMATCH_INTAKE_QA"])
    if qa_report.get("tested_commit") != assignment.get("baseline_ref"):
        return stop("QA", ["QA_COMMIT_DOES_NOT_MATCH_DISPATCH_BASELINE"])
    qa_errors = validate_qa_report(qa_report)
    if qa_errors:
        return stop("QA", qa_errors)
    if qa_report.get("recommendation") != "PASS":
        return stop("QA", ["QA_DID_NOT_PASS"])
    stages.append({"stage": "QA", "status": "PASS", "errors": []})

    if not isinstance(review, dict):
        return stop("INDEPENDENT_REVIEW", ["REVIEW_MUST_BE_OBJECT"])
    if review.get("work_id") != intake.get("work_id"):
        return stop("INDEPENDENT_REVIEW", ["WORK_ID_MISMATCH_INTAKE_REVIEW"])
    if review.get("reviewer_id") != assignment.get("reviewer_id"):
        return stop("INDEPENDENT_REVIEW", ["REVIEWER_DOES_NOT_MATCH_DISPATCH_ASSIGNMENT"])
    if review.get("executor_id") != assignment.get("executor_id"):
        return stop("INDEPENDENT_REVIEW", ["EXECUTOR_DOES_NOT_MATCH_DISPATCH_ASSIGNMENT"])
    review_errors = validate_independent_review(review)
    if review_errors:
        return stop("INDEPENDENT_REVIEW", review_errors)
    if review.get("recommendation") != "PASS":
        return stop("INDEPENDENT_REVIEW", ["INDEPENDENT_REVIEW_DID_NOT_PASS"])
    stages.append({"stage": "INDEPENDENT_REVIEW", "status": "PASS", "errors": []})
    stages.append({"stage": "CLOSEOUT", "status": "ACCEPTED", "errors": []})
    return {"status": "ACCEPTED", "stages": stages}
