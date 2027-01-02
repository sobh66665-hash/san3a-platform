"""Unit tests for the analysis-only AI role runner; no network calls or API charges."""
import json
import unittest
from unittest.mock import patch

from governance.roles.role_contract import ROLES
from governance.roles.ai_role_runtime import RuntimeErrorSafe, _extract_json, run_role


def packet_for(role_id):
    _, required_inputs, _ = ROLES[role_id]
    return {
        "work_id": "SAN3A-AI-TEST-001",
        "sender": "coo-test",
        "receiver": role_id,
        "purpose": "Synthetic AI runtime unit test",
        "scope": "synthetic-only",
        "inputs": {key: "fixture:" + key for key in required_inputs},
        "deliverable_schema": {"required_outputs": list(ROLES[role_id][2])},
        "acceptance_criteria": ["required fields returned"],
        "risk": {"tier": "GREEN"},
        "dependencies": ["none"],
        "approval_status": "NOT_REQUIRED",
        "evidence": [{"kind": "FACT", "ref": "fixture-only"}],
        "next_owner": "coo",
        "actions": ["read_only_inspection"],
        "execution_authorization": {"status": "NOT_REQUIRED"},
    }


class AiRoleRuntimeTests(unittest.TestCase):
    def test_json_extraction(self):
        self.assertEqual(_extract_json('{"ok": true}'), {"ok": True})
        self.assertEqual(_extract_json('```json\n{"ok": true}\n```'), {"ok": True})

    def test_invalid_json_is_rejected(self):
        with self.assertRaisesRegex(RuntimeErrorSafe, "MODEL_OUTPUT_NOT_VALID_JSON"):
            _extract_json("not json")

    def test_all_21_role_contracts_are_accepted_as_inputs(self):
        for role_id in ROLES:
            with self.subTest(role_id=role_id):
                from governance.roles.role_contract import validate_packet
                self.assertEqual(validate_packet(role_id, packet_for(role_id)), [])

    @patch("governance.roles.ai_role_runtime._request_model")
    def test_role_submission_is_not_acceptance(self, request_model):
        role_id = "journey_manager"
        _, _, outputs = ROLES[role_id]
        model_result = {key: "fixture:" + key for key in outputs}
        model_result.update({"evidence_refs": [], "facts": [], "limitations": ["No live evidence supplied"]})
        request_model.return_value = (model_result, {"promptTokenCount": 10, "candidatesTokenCount": 20})
        result = run_role(role_id, packet_for(role_id), "test-key")
        self.assertEqual(result["status"], "SUBMITTED_FOR_REVIEW")
        self.assertEqual(result["acceptance"], "NOT_ACCEPTED_REQUIRES_DISTINCT_REVIEWER")
        self.assertEqual(result["actual_cost"], "UNAVAILABLE")
        self.assertEqual(result["result"]["status"], "SUBMITTED")

    @patch("governance.roles.ai_role_runtime._request_model")
    def test_founder_agent_cannot_self_approve_decision(self, request_model):
        role_id = "founder"
        _, _, outputs = ROLES[role_id]
        model_result = {key: "fixture:" + key for key in outputs}
        model_result.update({"evidence_refs": [], "facts": [], "limitations": []})
        request_model.return_value = (model_result, {})
        result = run_role(role_id, packet_for(role_id), "test-key")
        self.assertEqual(result["result"]["status"], "SUBMITTED")
        self.assertEqual(result["acceptance"], "NOT_ACCEPTED_REQUIRES_DISTINCT_REVIEWER")


if __name__ == "__main__":
    unittest.main()
