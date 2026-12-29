from pathlib import Path
import re
import unittest

WORKFLOW = Path(".github/workflows/daily-repository-activity.yml").read_text(encoding="utf-8")

class PublicIssueWorkflowGuardTests(unittest.TestCase):
    def setUp(self):
        match = re.search(
            r"lifecycle-and-operations:\s*\n\s*name:.*?\n\s*if:\s*>-\s*\n(?P<expr>(?:\s+.*\n)+)",
            WORKFLOW,
        )
        self.assertIsNotNone(match, "The privileged lifecycle job must have an explicit event guard.")
        self.expr = " ".join(line.strip() for line in match.group("expr").splitlines())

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

    def test_condition_is_job_level_and_write_scope_is_not_expanded(self):
        self.assertIn("issues: write", WORKFLOW)
        self.assertNotIn("contents: write", WORKFLOW)
        self.assertNotIn("pull-requests: write", WORKFLOW)

if __name__ == "__main__":
    unittest.main(verbosity=2)
