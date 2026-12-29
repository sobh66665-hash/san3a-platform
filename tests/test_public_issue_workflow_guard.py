from pathlib import Path
import unittest

WORKFLOW = Path(".github/workflows/daily-repository-activity.yml").read_text(encoding="utf-8")

class PublicIssueWorkflowGuardTests(unittest.TestCase):
    def setUp(self):
        lines = WORKFLOW.splitlines()
        job_index = next((i for i, line in enumerate(lines) if line.strip() == "lifecycle-and-operations:"), None)
        self.assertIsNotNone(job_index, "Privileged lifecycle job must exist.")
        guard_index = next((i for i in range(job_index + 1, len(lines)) if lines[i].strip() == "if: >-"), None)
        runs_index = next((i for i in range(job_index + 1, len(lines)) if lines[i].strip().startswith("runs-on:")), None)
        self.assertIsNotNone(guard_index, "Privileged lifecycle job must have an explicit event guard.")
        self.assertIsNotNone(runs_index, "Privileged lifecycle job must define a runner.")
        self.assertLess(guard_index, runs_index, "Event guard must be evaluated at job level before runner allocation.")
        self.expr = " ".join(line.strip() for line in lines[guard_index + 1:runs_index] if line.strip() and not line.strip().startswith("#"))

    def test_only_owner_issues_can_start_privileged_job(self):
        self.assertIn("github.event_name == 'issues'", self.expr)
        self.assertIn("github.event.issue.author_association == 'OWNER'", self.expr)

    def test_only_owner_non_pr_comments_can_start_privileged_job(self):
        self.assertIn("github.event_name == 'issue_comment'", self.expr)
        self.assertIn("github.event.comment.author_association == 'OWNER'", self.expr)
        self.assertIn("github.event.issue.pull_request == null", self.expr)

    def test_scheduled_and_manual_runs_remain_available(self):
        self.assertIn("github.event_name == 'schedule'", self.expr)
        self.assertIn("github.event_name == 'workflow_dispatch'", self.expr)

    def test_write_permissions_are_not_expanded(self):
        self.assertIn("issues: write", WORKFLOW)
        self.assertNotIn("contents: write", WORKFLOW)
        self.assertNotIn("pull-requests: write", WORKFLOW)

if __name__ == "__main__":
    unittest.main(verbosity=2)
