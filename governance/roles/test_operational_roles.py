import json
from pathlib import Path
import unittest
from governance.roles.operational_roles import (
    validate_assignment, validate_executor_acknowledgement,
    validate_independent_review, validate_qa_report,
    validate_intake_packet, run_first_four_pipeline,
)


class DispatcherTests(unittest.TestCase):
    def assignment(self):
        return {
            "assignment_id": "A-1", "work_id": "W-1", "executor_id": "exec-1",
            "reviewer_id": "review-1", "scope": "docs only", "scope_key": "docs/readme",
            "acceptance_criteria": ["tests pass"], "baseline_ref": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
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



    def test_mutable_branch_name_is_not_an_immutable_baseline(self):
        item = self.assignment()
        item["baseline_ref"] = "main"
        self.assertIn("IMMUTABLE_COMMIT_SHA_REQUIRED", validate_assignment(item))

    def test_assignment_requires_scope_hash_and_valid_active_registry(self):
        item = self.assignment()
        item.pop("scope_hash")
        errors = validate_assignment(item, "not-a-registry")
        self.assertIn("MISSING_ASSIGNMENT:scope_hash", errors)
        self.assertIn("ACTIVE_ASSIGNMENTS_MUST_BE_LIST", errors)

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
        return {"work_id": "W-1", "tested_commit": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "environment": "CI",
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



    def test_non_sha_tested_version_rejected(self):
        item = self.report()
        item["tested_commit"] = "feature-branch"
        self.assertIn("TESTED_COMMIT_SHA_REQUIRED", validate_qa_report(item))

    def test_zero_tests_cannot_produce_qa_pass(self):
        item = self.report()
        item.update({"test_cases": 0, "executed_tests": 0})
        self.assertIn("AT_LEAST_ONE_TEST_CASE_REQUIRED", validate_qa_report(item))

    def test_empty_acceptance_criteria_rejected(self):
        item = self.report()
        item["acceptance_criteria"] = []
        self.assertIn("QA_ACCEPTANCE_CRITERIA_REQUIRED", validate_qa_report(item))

    def test_test_counts_must_reconcile(self):
        item = self.report()
        item["executed_tests"] = 2
        self.assertIn("TEST_COUNTS_DO_NOT_RECONCILE", validate_qa_report(item))


class IntegratedFirstFourPipelineTests(unittest.TestCase):
    def packet(self):
        return {"work_id": "W-100", "request_id": "R-100", "source_ref": "issue:100",
                "requester_id": "founder", "raw_request": "Review a documentation change",
                "received_at": "2026-12-30T09:00:00Z", "governance_status": "PASS",
                "duplicate_status": "CLEAR"}

    def assignment(self):
        return {"assignment_id": "A-100", "work_id": "W-100", "executor_id": "executor-1",
                "reviewer_id": "reviewer-1", "scope": "documentation only",
                "scope_key": "docs/readme", "acceptance_criteria": ["CI passes"],
                "baseline_ref": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "cost_ceiling": 0,
                "approval_status": "EXECUTION_AUTHORIZED", "authorization_ref": "decision-100",
                "evidence_requirements": ["commit", "CI"], "status": "ASSIGNED",
                "scope_hash": "sha256:100"}

    def acknowledgement(self):
        return {"assignment_id": "A-100", "executor_id": "executor-1",
                "scope_hash": "sha256:100", "decision": "ACKNOWLEDGED",
                "acknowledged_at": "2026-12-30T09:05:00Z"}

    def qa(self):
        return {"work_id": "W-100", "tested_commit": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "environment": "CI",
                "acceptance_criteria": ["CI passes"], "test_cases": 4,
                "executed_tests": 4, "failed_tests": 0, "skipped_tests": 0,
                "defects": [], "untested_items": [], "recommendation": "PASS"}

    def review(self):
        return {"work_id": "W-100", "reviewer_id": "reviewer-1", "author_id": "author-1",
                "executor_id": "executor-1", "review_scope": "diff and CI",
                "acceptance_criteria": ["CI passes"], "evidence_refs": ["commit:abc123", "run:42"],
                "conflict_declaration": "NO_CONFLICT", "findings": [], "recommendation": "PASS"}

    def pipeline(self):
        return run_first_four_pipeline(self.packet(), self.assignment(),
                                      self.acknowledgement(), self.qa(), self.review())


    def test_published_synthetic_json_fixture_passes(self):
        fixture_path = Path(__file__).parent / "examples" / "first_four_pipeline_pass.json"
        with fixture_path.open(encoding="utf-8") as handle:
            packet = json.load(handle)
        result = run_first_four_pipeline(
            packet.get("intake"), packet.get("assignment"), packet.get("acknowledgement"),
            packet.get("qa_report"), packet.get("review"), packet.get("active_assignments", []))
        self.assertEqual(result["status"], "ACCEPTED")

    def test_complete_four_role_lifecycle_accepts(self):
        result = self.pipeline()
        self.assertEqual(result["status"], "ACCEPTED")
        self.assertEqual([x["stage"] for x in result["stages"]],
                         ["INTAKE", "DISPATCH", "EXECUTOR_ACK", "QA",
                          "INDEPENDENT_REVIEW", "CLOSEOUT"])

    def test_intake_duplicate_blocks_before_dispatch(self):
        packet = self.packet()
        packet["duplicate_status"] = "POSSIBLE_DUPLICATE"
        result = run_first_four_pipeline(packet, self.assignment(), self.acknowledgement(),
                                         self.qa(), self.review())
        self.assertEqual(result["stages"][-1]["stage"], "INTAKE")
        self.assertEqual(result["status"], "BLOCKED")

    def test_planning_only_blocks_dispatch(self):
        assignment = self.assignment()
        assignment["approval_status"] = "APPROVED_FOR_PLANNING"
        result = run_first_four_pipeline(self.packet(), assignment, self.acknowledgement(),
                                         self.qa(), self.review())
        self.assertEqual(result["stages"][-1]["stage"], "DISPATCH")
        self.assertIn("ASSIGNMENT_NOT_AUTHORIZED_FOR_DISPATCH",
                      result["stages"][-1]["errors"])

    def test_wrong_executor_acknowledgement_blocks_before_qa(self):
        ack = {**self.acknowledgement(), "executor_id": "someone-else"}
        result = run_first_four_pipeline(self.packet(), self.assignment(), ack,
                                         self.qa(), self.review())
        self.assertEqual(result["stages"][-1]["stage"], "EXECUTOR_ACK")

    def test_qa_commit_must_match_assigned_baseline(self):
        qa = {**self.qa(), "tested_commit": "different-commit"}
        result = run_first_four_pipeline(self.packet(), self.assignment(), self.acknowledgement(),
                                         qa, self.review())
        self.assertEqual(result["stages"][-1]["stage"], "QA")
        self.assertIn("QA_COMMIT_DOES_NOT_MATCH_DISPATCH_BASELINE",
                      result["stages"][-1]["errors"])

    def test_qa_failure_prevents_independent_acceptance(self):
        qa = {**self.qa(), "failed_tests": 1, "recommendation": "FAIL"}
        result = run_first_four_pipeline(self.packet(), self.assignment(), self.acknowledgement(),
                                         qa, self.review())
        self.assertEqual(result["stages"][-1]["stage"], "QA")
        self.assertNotIn("INDEPENDENT_REVIEW", [x["stage"] for x in result["stages"]])

    def test_reviewer_must_match_dispatch_assignment(self):
        review = {**self.review(), "reviewer_id": "different-reviewer"}
        result = run_first_four_pipeline(self.packet(), self.assignment(), self.acknowledgement(),
                                         self.qa(), review)
        self.assertEqual(result["stages"][-1]["stage"], "INDEPENDENT_REVIEW")

    def test_self_review_blocks_closeout(self):
        review = {**self.review(), "author_id": "reviewer-1"}
        result = run_first_four_pipeline(self.packet(), self.assignment(), self.acknowledgement(),
                                         self.qa(), review)
        self.assertEqual(result["stages"][-1]["stage"], "INDEPENDENT_REVIEW")
        self.assertIn("REVIEWER_NOT_INDEPENDENT", result["stages"][-1]["errors"])


    def test_malformed_assignment_fails_closed_without_exception(self):
        result = run_first_four_pipeline(self.packet(), None, self.acknowledgement(),
                                         self.qa(), self.review())
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["stages"][-1]["errors"], ["ASSIGNMENT_MUST_BE_OBJECT"])

    def test_malformed_qa_report_fails_closed_without_exception(self):
        result = run_first_four_pipeline(self.packet(), self.assignment(), self.acknowledgement(),
                                         None, self.review())
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["stages"][-1]["errors"], ["QA_REPORT_MUST_BE_OBJECT"])

    def test_malformed_review_fails_closed_without_exception(self):
        result = run_first_four_pipeline(self.packet(), self.assignment(), self.acknowledgement(),
                                         self.qa(), None)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["stages"][-1]["errors"], ["REVIEW_MUST_BE_OBJECT"])

    def test_active_overlap_blocks_dispatch(self):
        active = {**self.assignment(), "assignment_id": "A-prior"}
        result = run_first_four_pipeline(self.packet(), self.assignment(), self.acknowledgement(),
                                         self.qa(), self.review(), [active])
        self.assertEqual(result["stages"][-1]["stage"], "DISPATCH")
        self.assertTrue(any(x.startswith("ACTIVE_ASSIGNMENT_OVERLAP")
                            for x in result["stages"][-1]["errors"]))



if __name__ == "__main__":
    unittest.main(verbosity=2)
