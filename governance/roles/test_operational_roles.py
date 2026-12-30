import unittest
from governance.roles.operational_roles import (
    validate_assignment, validate_executor_acknowledgement,
    validate_independent_review, validate_qa_report,
)


class DispatcherTests(unittest.TestCase):
    def assignment(self):
        return {
            "assignment_id": "A-1", "work_id": "W-1", "executor_id": "exec-1",
            "reviewer_id": "review-1", "scope": "docs only", "scope_key": "docs/readme",
            "acceptance_criteria": ["tests pass"], "baseline_ref": "abc123",
            "cost_ceiling": 0, "approval_status": "EXECUTION_AUTHORIZED",
            "authorization_ref": "decision-1", "evidence_requirements": ["commit", "tests"],
            "status": "ASSIGNED", "scope_hash": "sha256:abc",
        }

    def test_valid_assignment(self):
        self.assertEqual(validate_assignment(self.assignment()), [])

    def test_planning_only_cannot_dispatch(self):
        item = self.assignment()
        item["approval_status"] = "APPROVED_FOR_PLANNING"
        self.assertIn("ASSIGNMENT_NOT_AUTHORIZED_FOR_DISPATCH", validate_assignment(item))

    def test_reviewer_must_be_distinct(self):
        item = self.assignment()
        item["reviewer_id"] = item["executor_id"]
        self.assertIn("REVIEWER_MUST_DIFFER_FROM_EXECUTOR", validate_assignment(item))

    def test_cost_unknown_and_mutable_baseline_fail_closed(self):
        item = self.assignment()
        item["cost_ceiling"] = "UNAVAILABLE"
        item["baseline_ref"] = "latest"
        errors = validate_assignment(item)
        self.assertIn("COST_CEILING_UNAVAILABLE_BLOCKS_DISPATCH", errors)
        self.assertIn("IMMUTABLE_BASELINE_REQUIRED", errors)

    def test_overlapping_active_assignment_is_blocked(self):
        prior = {**self.assignment(), "assignment_id": "A-old"}
        errors = validate_assignment(self.assignment(), [prior])
        self.assertIn("ACTIVE_ASSIGNMENT_OVERLAP:A-old", errors)

    def test_closed_assignment_does_not_block_new_work(self):
        prior = {**self.assignment(), "assignment_id": "A-old", "status": "CLOSED"}
        self.assertEqual(validate_assignment(self.assignment(), [prior]), [])

    def test_acknowledgement_must_match_assignment_executor_and_scope(self):
        item = self.assignment()
        ack = {"assignment_id": "A-1", "executor_id": "exec-1", "scope_hash": "sha256:abc",
               "decision": "ACKNOWLEDGED", "acknowledged_at": "2026-12-30T10:00:00Z"}
        self.assertEqual(validate_executor_acknowledgement(item, ack), [])
        self.assertIn("ACK_EXECUTOR_MISMATCH", validate_executor_acknowledgement(
            item, {**ack, "executor_id": "other"}))
        self.assertIn("ACK_SCOPE_BASELINE_MISMATCH", validate_executor_acknowledgement(
            item, {**ack, "scope_hash": "changed"}))


class IndependentReviewerTests(unittest.TestCase):
    def review(self):
        return {"work_id": "W-1", "reviewer_id": "reviewer", "author_id": "author",
                "executor_id": "executor", "review_scope": "diff and tests",
                "acceptance_criteria": ["all tests pass"], "evidence_refs": ["commit:abc"],
                "conflict_declaration": "NO_CONFLICT", "findings": [],
                "recommendation": "PASS"}

    def test_independent_evidence_review_passes(self):
        self.assertEqual(validate_independent_review(self.review()), [])

    def test_author_or_executor_cannot_review(self):
        item = self.review()
        item["reviewer_id"] = "executor"
        self.assertIn("REVIEWER_NOT_INDEPENDENT", validate_independent_review(item))

    def test_conflict_must_be_declared_clear(self):
        item = self.review()
        item["conflict_declaration"] = "HAS_CONFLICT"
        self.assertIn("CONFLICT_MUST_BE_RESOLVED_OR_REVIEWER_RECUSED",
                      validate_independent_review(item))

    def test_pass_requires_evidence(self):
        item = self.review()
        item["evidence_refs"] = []
        self.assertIn("PASS_REQUIRES_EVIDENCE", validate_independent_review(item))


class QAManagerTests(unittest.TestCase):
    def report(self):
        return {"work_id": "W-1", "tested_commit": "abc123", "environment": "CI",
                "acceptance_criteria": ["all tests pass"], "test_cases": 3,
                "executed_tests": 3, "failed_tests": 0, "skipped_tests": 0,
                "defects": [], "untested_items": [], "recommendation": "PASS"}

    def test_complete_qa_report_passes(self):
        self.assertEqual(validate_qa_report(self.report()), [])

    def test_skipped_test_cannot_be_reported_as_pass(self):
        item = self.report()
        item.update({"executed_tests": 2, "skipped_tests": 1})
        self.assertIn("PASS_PROHIBITED_WITH_FAILURES_OR_SKIPS", validate_qa_report(item))

    def test_open_defect_cannot_be_reported_as_pass(self):
        item = self.report()
        item["defects"] = ["BUG-1"]
        self.assertIn("PASS_PROHIBITED_WITH_OPEN_DEFECTS", validate_qa_report(item))

    def test_wrong_tested_version_rejected(self):
        item = self.report()
        item["tested_commit"] = "latest"
        self.assertIn("FIXED_TESTED_VERSION_REQUIRED", validate_qa_report(item))

    def test_test_counts_must_reconcile(self):
        item = self.report()
        item["executed_tests"] = 2
        self.assertIn("TEST_COUNTS_DO_NOT_RECONCILE", validate_qa_report(item))


if __name__ == "__main__":
    unittest.main(verbosity=2)
