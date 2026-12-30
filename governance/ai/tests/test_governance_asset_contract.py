from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3]
WORKFLOW = ROOT / ".github" / "workflows" / "daily-repository-activity.yml"
CI_WORKFLOW = ROOT / ".github" / "workflows" / "governance-policy-ci.yml"


class GovernanceAssetContractTests(unittest.TestCase):
    def test_workflow_markers_match_current_governance_documents(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        ci_workflow = CI_WORKFLOW.read_text(encoding="utf-8")
        required = {
            "governance/ai/INTAKE_GOVERNANCE_ENGINE.md": (
                "## 1. Purpose and mandatory rule",
                "## 5. Decision gate",
                "## 8. Fail-closed and change control",
            ),
            "governance/ai/REFERENCE_LIBRARY.md": (
                "## Mandatory review rule",
                "NIST-AIRMF",
                "ISO-42001",
                "ISO-23894",
                "OECD-AI",
                "OWASP-LLM",
            ),
            "governance/ai/FOUNDER_BY_EXCEPTION_DELEGATION.md": (
                "## 1. Governing principle",
                "## 3. Mandatory problem-solving duty",
                "## 4. Escalation protocol",
                "## 6. Reporting and accountability",
                "## 9. Runtime truth and rollout",
            ),
        }
        for relative_path, markers in required.items():
            with self.subTest(path=relative_path):
                document = (ROOT / relative_path).read_text(encoding="utf-8")
                for marker in markers:
                    self.assertIn(marker, workflow, f"Daily workflow no longer checks {marker!r}")
                    self.assertIn(marker, ci_workflow, f"CI workflow no longer checks {marker!r}")
                    self.assertIn(marker, document, f"{relative_path} is missing {marker!r}")

    def test_delegation_runtime_section_is_section_nine(self):
        document = (ROOT / "governance/ai/FOUNDER_BY_EXCEPTION_DELEGATION.md").read_text(encoding="utf-8")
        self.assertIn("## 9. Runtime truth and rollout", document)
        self.assertNotIn("## 8. Runtime truth and rollout", document)


if __name__ == "__main__":
    unittest.main()
