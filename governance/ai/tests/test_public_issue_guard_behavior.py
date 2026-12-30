from pathlib import Path
import re
import unittest

# Exercise the exact job-level GitHub Actions guard from the production workflow.
WORKFLOW = Path(".github/workflows/daily-repository-activity.yml").read_text(encoding="utf-8")


def extract_guard():
    lines = WORKFLOW.splitlines()
    job = next(i for i, line in enumerate(lines) if line.strip() == "lifecycle-and-operations:")
    guard = next(i for i in range(job + 1, len(lines)) if lines[i].strip() == "if: >-")
    runner = next(i for i in range(guard + 1, len(lines)) if lines[i].strip().startswith("runs-on:"))
    return " ".join(line.strip() for line in lines[guard + 1:runner] if line.strip())


def evaluate_guard(event_name, issue_association="", comment_association="", is_pull_request=False):
    expression = extract_guard()
    context = {
        "event_name": event_name,
        "issue_association": issue_association,
        "comment_association": comment_association,
        "is_pull_request": is_pull_request,
    }
    expression = expression.replace("github.event_name", "event_name")
    expression = expression.replace("github.event.issue.author_association", "issue_association")
    expression = expression.replace("github.event.comment.author_association", "comment_association")
    expression = expression.replace("github.event.issue.pull_request", "is_pull_request")
    expression = expression.replace("||", " or ").replace("&&", " and ")
    expression = re.sub(r"\bnull\b", "False", expression)
    # No builtins are exposed; the expression is read from this repository's workflow.
    return bool(eval(expression, {"__builtins__": {}}, context))


class PublicIssueGuardBehaviorTests(unittest.TestCase):
    def test_schedule_is_allowed(self):
        self.assertTrue(evaluate_guard("schedule"))

    def test_manual_dispatch_is_allowed(self):
        self.assertTrue(evaluate_guard("workflow_dispatch"))

    def test_owner_issue_is_allowed(self):
        self.assertTrue(evaluate_guard("issues", issue_association="OWNER"))

    def test_non_owner_issue_is_blocked(self):
        self.assertFalse(evaluate_guard("issues", issue_association="MEMBER"))

    def test_owner_comment_on_regular_issue_is_allowed(self):
        self.assertTrue(evaluate_guard("issue_comment", comment_association="OWNER"))

    def test_non_owner_comment_is_blocked(self):
        self.assertFalse(evaluate_guard("issue_comment", comment_association="MEMBER"))

    def test_owner_comment_on_pull_request_is_blocked(self):
        self.assertFalse(evaluate_guard("issue_comment", comment_association="OWNER", is_pull_request=True))

    def test_unknown_event_is_blocked(self):
        self.assertFalse(evaluate_guard("push"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
