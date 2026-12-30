import os
import subprocess
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / ".github" / "scripts" / "enforce-secret-scan-success.sh"


def run_guard(guard_test_outcome=None, change_scan_outcome=None):
    env = os.environ.copy()
    env.pop("GUARD_TEST_OUTCOME", None)
    env.pop("CHANGE_SCAN_OUTCOME", None)
    if guard_test_outcome is not None:
        env["GUARD_TEST_OUTCOME"] = guard_test_outcome
    if change_scan_outcome is not None:
        env["CHANGE_SCAN_OUTCOME"] = change_scan_outcome
    return subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True)


class SecretScanEnforcementTests(unittest.TestCase):
    def test_both_success_outcomes_pass(self):
        result = run_guard("success", "success")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)

    def test_failed_guard_tests_fail_closed(self):
        result = run_guard("failure", "success")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("guard tests did not succeed", result.stdout)

    def test_failed_change_scan_fails_closed(self):
        result = run_guard("success", "failure")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("secret scan did not succeed", result.stdout)

    def test_missing_outcomes_fail_closed(self):
        result = run_guard()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("outcome: missing", result.stdout)


if __name__ == "__main__":
    unittest.main()
