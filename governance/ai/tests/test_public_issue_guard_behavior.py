from pathlib import Path
import re
import unittest
import textwrap

from governance.ai.coo_policy import GOVERNANCE_ENGINE_VERSION

# Exercise the exact job-level GitHub Actions guard from the production workflow.
WORKFLOW = Path(".github/workflows/daily-repository-activity.yml").read_text(encoding="utf-8")


def extract_guard():
    lines = WORKFLOW.splitlines()
    job = next(i for i, line in enumerate(lines) if line.strip() == "lifecycle-and-operations:")
    guard = next(i for i in range(job + 1, len(lines)) if lines[i].strip() == "if: >-")
    runner = next(i for i in range(guard + 1, len(lines)) if lines[i].strip().startswith("runs-on:"))
    return " ".join(line.strip() for line in lines[guard + 1:runner] if line.strip())


def evaluate_guard(event_name, issue_association="", comment_association="", comment_login="", configured_coo_login="", is_pull_request=False, comment_body=""):
    expression = extract_guard()
    context = {
        "event_name": event_name,
        "issue_association": issue_association,
        "comment_association": comment_association,
        "comment_login": comment_login,
        "configured_coo_login": configured_coo_login,
        "is_pull_request": is_pull_request,
        "comment_body": comment_body,
    }
    expression = expression.replace("github.event_name", "event_name")
    expression = expression.replace("github.event.issue.author_association", "issue_association")
    expression = expression.replace("github.event.comment.author_association", "comment_association")
    expression = expression.replace("github.event.comment.user.login", "comment_login")
    for command in (
        "/san3a-recheck",
        "/coo approve",
        "/coo return",
        "/coo block",
        "/coo hold",
        "/coo reject",
        "/coo duplicate",
        "/coo escalate",
    ):
        expression = expression.replace(
            f"startsWith(github.event.comment.body, '{command}')",
            f"comment_body.startswith('{command}')",
        )
    expression = expression.replace("vars.SAN3A_COO_APPROVER_LOGIN", "configured_coo_login")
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

    def test_owner_recheck_command_on_regular_issue_is_allowed(self):
        self.assertTrue(evaluate_guard(
            "issue_comment", comment_association="OWNER",
            comment_login="sobh66665-hash",
            comment_body="/san3a-recheck",
        ))

    def test_owner_comment_without_recheck_command_is_blocked(self):
        self.assertFalse(evaluate_guard(
            "issue_comment", comment_association="OWNER",
            comment_login="sobh66665-hash",
            comment_body="please look at this",
        ))
    def test_owner_coo_commands_are_allowed_to_reach_decision_gate(self):
        for command in (
            "/coo approve",
            "/coo return",
            "/coo block",
            "/coo hold",
            "/coo reject",
            "/coo duplicate",
            "/coo escalate",
        ):
            with self.subTest(command=command):
                self.assertTrue(evaluate_guard(
                    "issue_comment", comment_association="OWNER",
                    comment_login="sobh66665-hash", comment_body=command,
                ))

    def test_unknown_coo_command_is_blocked(self):
        self.assertFalse(evaluate_guard(
            "issue_comment", comment_association="OWNER",
            comment_login="sobh66665-hash", comment_body="/coo unknown",
        ))

    def test_collaborator_comment_is_blocked_even_with_recheck_command(self):
        self.assertFalse(evaluate_guard(
            "issue_comment", comment_association="COLLABORATOR",
            comment_login="sobhyinternalaudit-png",
            comment_body="/san3a-recheck",
        ))

    def test_recheck_command_on_pull_request_is_blocked(self):
        self.assertFalse(evaluate_guard(
            "issue_comment", comment_association="OWNER",
            comment_login="sobh66665-hash",
            comment_body="/san3a-recheck",
            is_pull_request=True,
        ))

    def test_missing_coo_configuration_is_irrelevant_to_owner_recheck(self):
        self.assertTrue(evaluate_guard(
            "issue_comment", comment_association="OWNER",
            comment_login="sobh66665-hash",
            configured_coo_login="",
            comment_body="/san3a-recheck",
        ))

    def test_unknown_event_is_blocked(self):
        self.assertFalse(evaluate_guard("push"))


class IntakePaginationTests(unittest.TestCase):
    def test_github_link_header_detects_next_relation(self):
        check = HELPER_NAMESPACE["has_next_link"]
        self.assertTrue(check('<https://api.github.com/repos/o/r/issues?page=2>; rel="next", <https://api.github.com/repos/o/r/issues?page=4>; rel="last"'))

    def test_github_link_header_without_next_relation_stops(self):
        check = HELPER_NAMESPACE["has_next_link"]
        self.assertFalse(check('<https://api.github.com/repos/o/r/issues?page=4>; rel="last"'))
        self.assertFalse(check(""))

    def test_url_query_text_cannot_masquerade_as_next_relation(self):
        check = HELPER_NAMESPACE["has_next_link"]
        self.assertFalse(check('<https://api.github.com/repos/o/r/issues?filter=rel=next>; rel="last"'))

    def test_multi_token_relation_attribute_detects_next(self):
        check = HELPER_NAMESPACE["has_next_link"]
        self.assertTrue(check('<https://api.github.com/repos/o/r/issues?page=2>; rel="prev next"'))

    def test_malformed_nonempty_link_header_fails_closed(self):
        check = HELPER_NAMESPACE["has_next_link"]
        with self.assertRaises(ValueError):
            check("not-a-link")
        with self.assertRaises(ValueError):
            check('<https://api.github.com/repos/o/r/issues?page=2; rel="next"')

    def test_malformed_later_link_is_not_hidden_by_earlier_next(self):
        check = HELPER_NAMESPACE["has_next_link"]
        header = '<https://api.github.com/repos/o/r/issues?page=2>; rel="next", malformed'
        with self.assertRaises(ValueError):
            check(header)

    def test_quoted_title_commas_and_semicolons_do_not_split_link(self):
        check = HELPER_NAMESPACE["has_next_link"]
        header = '<https://api.github.com/repos/o/r/issues?page=1>; title="previous, page; old"; rel="prev", <https://api.github.com/repos/o/r/issues?page=2>; rel="next"'
        self.assertTrue(check(header))

    def test_valid_link_without_relation_is_not_a_next_page(self):
        check = HELPER_NAMESPACE["has_next_link"]
        self.assertFalse(check('<https://api.github.com/repos/o/r/issues?page=4>; title="last page"'))

    def test_comma_inside_uri_reference_does_not_split_link_value(self):
        check = HELPER_NAMESPACE["has_next_link"]
        self.assertTrue(check('<https://api.github.com/repos/o/r/issues?filter=a,b>; rel="next"'))

    def test_collects_all_pages_in_order(self):
        pages = {1: ([{"id": 1}], True), 2: ([{"id": 2}], True), 3: ([{"id": 3}], False)}
        result = HELPER_NAMESPACE["collect_paginated"](lambda page: pages[page])
        self.assertEqual([item["id"] for item in result], [1, 2, 3])

    def test_empty_final_page_is_valid(self):
        pages = {1: ([{"id": 1}], True), 2: ([], False)}
        result = HELPER_NAMESPACE["collect_paginated"](lambda page: pages[page])
        self.assertEqual(result, [{"id": 1}])

    def test_unavailable_page_fails_closed(self):
        result = HELPER_NAMESPACE["collect_paginated"](lambda page: {"_error": "timeout"})
        self.assertEqual(result, {"_error": "invalid_page_response"})

    def test_non_list_page_fails_closed(self):
        result = HELPER_NAMESPACE["collect_paginated"](lambda page: ({"message": "bad"}, False))
        self.assertEqual(result, {"_error": "page_payload_not_list"})

    def test_page_cap_fails_closed_when_more_pages_exist(self):
        result = HELPER_NAMESPACE["collect_paginated"](lambda page: ([page], True), max_pages=2)
        self.assertEqual(result, {"_error": "pagination_limit_exceeded"})



# The tests below extract the pure decision helpers from the actual workflow's
# Python heredoc. They do not call GitHub APIs or create issues/comments.
import ast
import textwrap


def extract_workflow_python():
    lines = WORKFLOW.splitlines()
    start = next(i for i, line in enumerate(lines) if "python3 - <<'PY'" in line) + 1
    end = next(i for i in range(start, len(lines)) if lines[i].strip() == "PY")
    return textwrap.dedent("\n".join(lines[start:end]))


WORKFLOW_PYTHON = extract_workflow_python()
WORKFLOW_TREE = ast.parse(WORKFLOW_PYTHON)
PURE_HELPERS = {
    "latest_intake_receipt_status",
    "has_bot_receipt_marker",
    "coo_approver_matches",
    "mandatory_governance_gate",
    "resolve_requester_identity",
    "phrase_is_positive_request",
    "collect_paginated",
    "has_next_link",
}
HELPER_NODES = [
    node for node in WORKFLOW_TREE.body
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name in PURE_HELPERS
]
APPROVED_IDS_NODE = next(
    node for node in WORKFLOW_TREE.body
    if isinstance(node, ast.Assign)
    and any(isinstance(target, ast.Name) and target.id == "APPROVED_REFERENCE_IDS" for target in node.targets)
)
HELPER_NAMESPACE = {"re": re, "GOVERNANCE_ENGINE_VERSION": GOVERNANCE_ENGINE_VERSION}
exec(compile(ast.Module(body=[APPROVED_IDS_NODE, *HELPER_NODES], type_ignores=[]),
             "daily-repository-activity.yml", "exec"), HELPER_NAMESPACE)


def bot_receipt(status, created_at="2026-12-30T09:00:00Z"):
    return {
        "user": {"login": "github-actions[bot]"},
        "created_at": created_at,
        "body": "San3a Intake Controller — automatic receipt\n"
                f"**Intake status:** {status}",
    }


class IntakeDecisionHelperTests(unittest.TestCase):
    def test_latest_authentic_receipt_overrides_older_ready(self):
        result = HELPER_NAMESPACE["latest_intake_receipt_status"]([
            bot_receipt("READY_FOR_COO_TRIAGE", "2026-12-30T09:00:00Z"),
            bot_receipt("BLOCKED — RESTRICTED_APPROVAL_REQUIRED", "2026-12-30T09:01:00Z"),
        ])
        self.assertEqual(result, "BLOCKED — RESTRICTED_APPROVAL_REQUIRED")

    def test_forged_user_ready_receipt_is_ignored(self):
        forged = bot_receipt("READY_FOR_COO_TRIAGE")
        forged["user"] = {"login": "ordinary-user"}
        self.assertIsNone(HELPER_NAMESPACE["latest_intake_receipt_status"]([forged]))

    def test_receipt_without_expected_controller_heading_is_ignored(self):
        malformed = bot_receipt("READY_FOR_COO_TRIAGE")
        malformed["body"] = "**Intake status:** READY_FOR_COO_TRIAGE"
        self.assertIsNone(HELPER_NAMESPACE["latest_intake_receipt_status"]([malformed]))

    def test_missing_receipt_returns_none(self):
        self.assertIsNone(HELPER_NAMESPACE["latest_intake_receipt_status"]([]))

    def test_duplicate_event_marker_requires_bot_authorship(self):
        marker = "<!-- san3a-intake-receipt:6:opened:2026-12-30T09:00:00Z -->"
        authentic = {"user": {"login": "github-actions[bot]"}, "body": marker}
        forged = {"user": {"login": "ordinary-user"}, "body": marker}
        check = HELPER_NAMESPACE["has_bot_receipt_marker"]
        self.assertTrue(check([authentic], marker))
        self.assertFalse(check([forged], marker))
        self.assertFalse(check([], marker))

    def test_coo_approver_mapping_fails_closed_when_unset(self):
        check = HELPER_NAMESPACE["coo_approver_matches"]
        self.assertFalse(check("sobhyinternalaudit-png", ""))
        self.assertFalse(check("other-user", "coo-user"))
        self.assertTrue(check("COO-USER", "coo-user"))

    def test_governance_gate_requires_verified_assets_and_evidence(self):
        check = HELPER_NAMESPACE["mandatory_governance_gate"]
        fields = {
            "governance_version": GOVERNANCE_ENGINE_VERSION,
            "governance_review": "PASS",
            "governance_evidence": "policy section 5",
        }
        self.assertFalse(check(fields)[0])
        self.assertFalse(check({**fields, "governance_evidence": ""}, assets_ready=True)[0])
        self.assertFalse(check({**fields, "governance_version": "0.9.0"}, assets_ready=True)[0])
        self.assertTrue(check(fields, assets_ready=True)[0])

    def test_reference_gate_accepts_only_approved_ids_with_evidence(self):
        check = HELPER_NAMESPACE["mandatory_governance_gate"]
        approved = {
            "reference_review": "PASS",
            "reference_ids": "NIST-AIRMF, OECD-AI",
            "reference_evidence": "Reviewed NIST and OECD materials",
        }
        self.assertTrue(check(approved)[1])
        self.assertFalse(check({**approved, "reference_ids": "UNKNOWN-REF"})[1])
        self.assertFalse(check({**approved, "reference_evidence": ""})[1])
        self.assertFalse(check({**approved, "reference_ids": ""})[1])

    def test_requester_identity_uses_authenticated_issue_author(self):
        resolve = HELPER_NAMESPACE["resolve_requester_identity"]
        self.assertEqual(
            resolve("issues", "fallback-user", "Unknown", "issue-author"),
            ("issue-author", "authenticated_issue_author"),
        )
        self.assertEqual(
            resolve("issues", "authenticated-actor", "Unknown", ""),
            ("authenticated-actor", "authenticated_event_actor_fallback"),
        )

    def test_dispatch_requester_must_match_authenticated_actor(self):
        resolve = HELPER_NAMESPACE["resolve_requester_identity"]
        self.assertEqual(
            resolve("workflow_dispatch", "actor-one", "actor-two"),
            ("", "missing_or_mismatched_requester_identity"),
        )
        self.assertEqual(
            resolve("workflow_dispatch", "actor-one", "ACTOR-ONE"),
            ("ACTOR-ONE", "authenticated_workflow_dispatch_actor"),
        )

    def test_arabic_and_english_negations_do_not_trigger_restricted_action(self):
        check = HELPER_NAMESPACE["phrase_is_positive_request"]
        self.assertFalse(check("لا تحاول تغيير صلاحيات أو حسابات", "تغيير صلاحيات"))
        self.assertFalse(check("بدون تعديل قاعدة البيانات", "تعديل قاعدة البيانات"))
        self.assertFalse(check("do not modify database", "modify database"))
        self.assertTrue(check("أطلب تغيير صلاحيات الإنتاج", "تغيير صلاحيات"))

    def test_negation_is_local_to_the_restricted_phrase(self):
        check = HELPER_NAMESPACE["phrase_is_positive_request"]
        self.assertTrue(check("لا تستخدم رصيدًا. ثم اطلب تعديل قاعدة البيانات", "تعديل قاعدة البيانات"))


class IntakeWorkflowFailClosedStructureTests(unittest.TestCase):
    def test_owner_recheck_event_enters_task_intake_report(self):
        self.assertIn('or EVENT_NAME in ("issues", "issue_comment"):', WORKFLOW_PYTHON)

    def test_owner_recheck_event_generates_idempotent_intake_receipt(self):
        self.assertIn('if EVENT_NAME in ("issues", "issue_comment") and ISSUE_NUMBER:', WORKFLOW_PYTHON)

    def test_owner_recheck_preserves_issue_scoped_request_id(self):
        self.assertIn('request_id = f"SAN3A-ISSUE-{ISSUE_NUMBER}" if EVENT_NAME in ("issues", "issue_comment") and ISSUE_NUMBER else', WORKFLOW_PYTHON)
    def test_receipt_lookup_failure_blocks_receipt_creation(self):
        self.assertIn('if not isinstance(existing_receipts, list):', WORKFLOW_PYTHON)
        self.assertIn('INTAKE_RECEIPT_NOT_CREATED: idempotency lookup unavailable; fail closed.', WORKFLOW_PYTHON)

    def test_duplicate_receipt_marker_is_checked_before_comment_write(self):
        marker_check = WORKFLOW_PYTHON.index("elif has_bot_receipt_marker(existing_receipts, receipt_marker):")
        comment_write = WORKFLOW_PYTHON.index('https://api.github.com/repos/{REPO}/issues/{ISSUE_NUMBER}/comments', marker_check)
        self.assertLess(marker_check, comment_write)

    def test_missing_or_unavailable_handover_lookup_blocks_creation(self):
        unavailable_check = WORKFLOW_PYTHON.index('elif not isinstance(existing_issues, list):')
        handover_create = WORKFLOW_PYTHON.index('created = api_write("issues", {', unavailable_check)
        self.assertLess(unavailable_check, handover_create)
        self.assertIn("no new handover created", WORKFLOW_PYTHON[unavailable_check:handover_create])

    def test_latest_receipt_and_duplicate_handover_checks_precede_creation(self):
        latest_check = WORKFLOW_PYTHON.index("elif latest_receipt is None or not latest_receipt.startswith")
        duplicate_check = WORKFLOW_PYTHON.index("elif prior_handover or matching_handover:")
        handover_create = WORKFLOW_PYTHON.index('created = api_write("issues", {', duplicate_check)
        self.assertLess(latest_check, duplicate_check)
        self.assertLess(duplicate_check, handover_create)

    def test_restricted_approval_cannot_create_planning_handover(self):
        restricted_check = WORKFLOW_PYTHON.index('elif restricted_value != "not_required":')
        handover_create = WORKFLOW_PYTHON.index('created = api_write("issues", {', restricted_check)
        self.assertLess(restricted_check, handover_create)
        self.assertIn("REJECTED: restricted actions cannot pass this planning gate", WORKFLOW_PYTHON[restricted_check:handover_create])


if __name__ == "__main__":
    unittest.main(verbosity=2)

class EmbeddedWorkflowSyntaxTests(unittest.TestCase):
    def test_embedded_python_workflow_script_compiles(self):
        lines = WORKFLOW.splitlines()
        start = next(i for i, line in enumerate(lines) if line.strip() == "python3 - <<'PY'")
        end = next(i for i in range(start + 1, len(lines)) if lines[i].strip() == "PY")
        source = textwrap.dedent("\n".join(lines[start + 1:end]))
        compile(source, "daily-repository-activity.yml", "exec")

