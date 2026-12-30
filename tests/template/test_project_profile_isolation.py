"""Deterministic checks for project-overlay separation in the reusable template.

Run from the repository root:
    python -m unittest discover -s tests/template -v

These checks validate documentation boundaries only. They do not prove runtime
authorization, project configuration, or application behavior.
"""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]
PROJECTS = ROOT / "projects"

PROFILES = {
    "loqta": PROJECTS / "LOQTA_MAIN_PROFILE.md",
    "san3a": PROJECTS / "SAN3A_PROJECT_PROFILE.md",
    "cfo": PROJECTS / "CFO_INSIGHTS_WEBSITE_PROFILE.md",
}
BRAND_TERMS = {
    "loqta": ("san3a", "cfo insights"),
    "san3a": ("loqta", "cfo insights"),
    "cfo": ("loqta", "san3a"),
}
REQUIRED_SECTIONS = (
    "## Purpose",
    "## Core user journeys",
    "## Project-specific controls",
    "## Evidence and acceptance",
    "## Overlay boundary",
)


class ProjectProfileIsolationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contents = {
            name: path.read_text(encoding="utf-8")
            for name, path in PROFILES.items()
        }

    def test_exactly_three_named_project_profiles_exist(self):
        self.assertEqual(set(PROFILES), {"loqta", "san3a", "cfo"})
        for path in PROFILES.values():
            self.assertTrue(path.is_file(), f"Missing project profile: {path}")

    def test_each_profile_is_explicitly_draft(self):
        for name, content in self.contents.items():
            with self.subTest(profile=name):
                self.assertRegex(content, r"(?im)^\*\*Status:\*\* Draft")

    def test_each_profile_has_required_governance_sections(self):
        for name, content in self.contents.items():
            with self.subTest(profile=name):
                for heading in REQUIRED_SECTIONS:
                    self.assertIn(heading, content)

    def test_profiles_do_not_import_other_product_names(self):
        for name, content in self.contents.items():
            normalized = content.casefold()
            with self.subTest(profile=name):
                for term in BRAND_TERMS[name]:
                    self.assertNotIn(term, normalized)

    def test_profiles_state_the_shared_core_boundary(self):
        for name, content in self.contents.items():
            with self.subTest(profile=name):
                self.assertRegex(
                    content,
                    r"(?i)shared governance core must remain product-neutral",
                )

    def test_profiles_do_not_contain_common_secret_patterns(self):
        patterns = (
            r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
            r"\bgh[pousr]_[A-Za-z0-9]{20,}\b",
            r"\bAKIA[0-9A-Z]{16}\b",
        )
        for name, content in self.contents.items():
            with self.subTest(profile=name):
                for pattern in patterns:
                    self.assertIsNone(re.search(pattern, content), pattern)


if __name__ == "__main__":
    unittest.main()
