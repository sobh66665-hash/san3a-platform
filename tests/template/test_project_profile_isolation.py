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
CORE = ROOT / "governance" / "core"

PROFILES = {
    "loqta": PROJECTS / "LOQTA_MAIN_PROFILE.md",
    "san3a": PROJECTS / "SAN3A_PROJECT_PROFILE.md",
    "cfo": PROJECTS / "CFO_INSIGHTS_WEBSITE_PROFILE.md",
}
EXPECTED_BRANDS = {
    "loqta": "Loqta Main",
    "san3a": "San3a",
    "cfo": "CFO Insights Website",
}
REQUIRED_HEADING_PREFIXES = (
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

    def test_each_profile_has_its_own_identity_and_is_draft(self):
        for name, content in self.contents.items():
            with self.subTest(profile=name):
                self.assertIn(f"# {EXPECTED_BRANDS[name]} — Project Overlay", content)
                self.assertRegex(content, r"(?im)^\*\*Status:\*\* Draft")

    def test_each_profile_has_required_governance_sections(self):
        for name, content in self.contents.items():
            headings = tuple(
                line.strip() for line in content.splitlines()
                if line.startswith("## ")
            )
            with self.subTest(profile=name):
                for prefix in REQUIRED_HEADING_PREFIXES:
                    self.assertTrue(
                        any(h.startswith(prefix) for h in headings),
                        f"Missing heading beginning with {prefix!r}",
                    )

    def test_product_specific_content_stays_in_its_overlay(self):
        loqta = self.contents["loqta"].casefold()
        san3a = self.contents["san3a"].casefold()
        cfo = self.contents["cfo"].casefold()
        for term in ("hourly cleaning", "childcare", "elderly care", "patient care"):
            self.assertNotIn(term, loqta)
            self.assertNotIn(term, san3a)
            self.assertNotIn(term, cfo)
        for term in ("surplus-food", "food trucks", "restaurant offers"):
            self.assertNotIn(term, san3a)
            self.assertNotIn(term, cfo)

    def test_shared_core_contains_no_project_brand_names(self):
        files = tuple(CORE.glob("*.md"))
        self.assertTrue(files, "No shared-core documents found")
        for path in files:
            content = path.read_text(encoding="utf-8").casefold()
            with self.subTest(file=path.name):
                for term in ("loqta", "san3a", "cfo insights"):
                    self.assertNotIn(term, content)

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
