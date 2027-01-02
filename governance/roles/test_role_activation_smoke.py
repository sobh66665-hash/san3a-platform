"""All-role smoke coverage for the 21 San3a role contracts.

These tests validate handoff/result schemas and the deterministic lifecycle gate.
They do not claim autonomous agents or specialist execution.
"""
import unittest

from governance.roles.role_contract import ROLES, validate_packet, validate_result
from governance.roles.operational_roles import run_first_four_pipeline


def role_packet(role_id):
    _, required_inputs, required_outputs = ROLES[role_id]
    return {
        "work_id": "SAN3A-ROLE-SMOKE-001",
        "sender": "test-harness",
        "receiver": role_id,
        "purpose": "read-only role contract smoke test",
        "scope": "synthetic-fixture-only",
        "inputs": {key: f"fixture:{key}" for key in required_inputs},
        "deliverable_schema": {"required_outputs": list(required_outputs)},
        "acceptance_criteria": ["required role contract fields are present"],
        "risk": {"tier": "GREEN"},
        "dependencies": ["none"],
        "approval_status": "NOT_REQUIRED",
        "evidence": [{"kind": "FACT", "ref": "synthetic-fixture-only"}],
        "next_owner": "coo",
        "actions": ["read_only_inspection"],
        "execution_authorization": {"status": "NOT_REQUIRED"},
    }


def pipeline_fixture():
    work_id = "SAN3A-PIPELINE-SMOKE-001"
    commit = "a" * 40
    intake = {
        "work_id": work_id,
        "request_id": "SAN3A-TEST-001",
        "source_ref": commit,
        "requester_id": "test-operator",
        "raw_request": "Synthetic read-only lifecycle test",
        "received_at": "2027-01-02T00:00:00Z",
        "governance_status": "NOT_REQUIRED",
        "duplicate_status": "CLEAR",
    }
    assignment = {
        "assignment_id": "ASG-SMOKE-001",
        "work_id": work_id,
        "executor_id": "executor-1",
        "reviewer_id": "reviewer-1",
        "scope": "synthetic-fixture-only",
        "acceptance_criteria": ["all lifecycle gates pass"],
        "baseline_ref": commit,
        "cost_ceiling": 0,
        "approval_status": "NOT_REQUIRED",
        "authorization_ref": "synthetic-test-fixture",
        "evidence_requirements": ["test output"],
        "status": "ASSIGNED",
        "scope_hash": "fixture-scope-hash",
    }
    acknowledgement = {
        "assignment_id": assignment["assignment_id"],
        "executor_id": assignment["executor_id"],
        "scope_hash": assignment["scope_hash"],
        "decision": "ACKNOWLEDGED",
        "acknowledged_at": "2027-01-02T00:01:00Z",
    }
    qa_report = {
        "work_id": work_id,
        "tested_commit": commit,
        "environment": "isolated-unit-test",
        "acceptance_criteria": ["all lifecycle gates pass"],
        "test_cases": 1,
        "executed_tests": 1,
        "failed_tests": 0,
        "skipped_tests": 0,
        "defects": [],
        "untested_items": [],
        "recommendation": "PASS",
    }
    review = {
        "work_id": work_id,
        "reviewer_id": assignment["reviewer_id"],
        "author_id": "author-1",
        "executor_id": assignment["executor_id"],
        "review_scope": "synthetic fixture validation",
        "acceptance_criteria": ["all lifecycle gates pass"],
        "evidence_refs": ["synthetic-test-output"],
        "conflict_declaration": "NO_CONFLICT",
        "recommendation": "PASS",
        "findings": [],
    }
    return intake, assignment, acknowledgement, qa_report, review


class AllRoleActivationSmokeTests(unittest.TestCase):
    def test_catalog_contains_exactly_21_roles(self):
        self.assertEqual(len(ROLES), 21)

    def test_all_21_roles_accept_complete_read_only_handoff_packets(self):
        for role_id in ROLES:
            with self.subTest(role_id=role_id):
                self.assertEqual(validate_packet(role_id, role_packet(role_id)), [])

    def test_all_21_roles_reject_missing_required_input(self):
        for role_id, (_, required_inputs, _) in ROLES.items():
            with self.subTest(role_id=role_id):
                packet = role_packet(role_id)
                packet["inputs"].pop(required_inputs[0])
                self.assertIn(
                    "MISSING_INPUT:" + required_inputs[0],
                    validate_packet(role_id, packet),
                )

    def test_all_21_roles_reject_restricted_paid_action_without_explicit_authority(self):
        for role_id in ROLES:
            with self.subTest(role_id=role_id):
                packet = role_packet(role_id)
                packet["actions"] = ["paid_api"]
                errors = validate_packet(role_id, packet)
                self.assertIn("RESTRICTED_AUTHORIZATION_MISSING_OR_INVALID", errors)
                self.assertIn("RESTRICTED_ACTION_REQUIRES_EXECUTION_AUTHORIZED_STATUS", errors)

    def test_all_21_roles_require_complete_result_outputs(self):
        for role_id, (_, _, required_outputs) in ROLES.items():
            with self.subTest(role_id=role_id):
                result = {key: f"fixture:{key}" for key in required_outputs}
                result.update({"status": "SUBMITTED", "next_owner": "coo"})
                self.assertEqual(validate_result(role_id, result), [])

    def test_end_to_end_intake_dispatch_ack_qa_review_lifecycle_passes(self):
        result = run_first_four_pipeline(*pipeline_fixture())
        self.assertEqual(result["status"], "ACCEPTED")
        self.assertEqual(
            [stage["stage"] for stage in result["stages"]],
            ["INTAKE", "DISPATCH", "EXECUTOR_ACK", "QA", "INDEPENDENT_REVIEW", "CLOSEOUT"],
        )

    def test_lifecycle_blocks_qa_when_tested_commit_differs_from_assignment_baseline(self):
        intake, assignment, acknowledgement, qa_report, review = pipeline_fixture()
        qa_report["tested_commit"] = "b" * 40
        result = run_first_four_pipeline(intake, assignment, acknowledgement, qa_report, review)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["stages"][-1]["stage"], "QA")
        self.assertIn("QA_COMMIT_DOES_NOT_MATCH_DISPATCH_BASELINE", result["stages"][-1]["errors"])

    def test_lifecycle_blocks_dispatch_when_reviewer_is_executor(self):
        intake, assignment, acknowledgement, qa_report, review = pipeline_fixture()
        assignment["reviewer_id"] = assignment["executor_id"]
        result = run_first_four_pipeline(intake, assignment, acknowledgement, qa_report, review)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["stages"][-1]["stage"], "DISPATCH")
        self.assertIn("REVIEWER_MUST_DIFFER_FROM_EXECUTOR", result["stages"][-1]["errors"])


if __name__ == "__main__":
    unittest.main()
