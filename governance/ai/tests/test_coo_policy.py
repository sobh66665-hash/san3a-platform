import hashlib
import json
import unittest

from governance.ai.coo_policy import (
    classify_action, validate_decision_record, chained_event, verify_chain, is_intake_issue, GOVERNANCE_ENGINE_VERSION,
)


class FounderByExceptionPolicyTests(unittest.TestCase):
    def test_autonomous_read_only(self):
        self.assertEqual(classify_action("read_only_inspection").disposition, "AUTONOMOUS")

    def test_delegated_low_risk_code_requires_controls(self):
        decision = classify_action("low_risk_internal_code_change")
        self.assertEqual((decision.level, decision.disposition), ("B", "DELEGATED_COO"))
        self.assertIn("required_checks_pass", decision.required_controls)

    def test_coo_handles_internal_conflict(self):
        self.assertEqual(classify_action("cross_agent_conflict").disposition, "COO_DECISION")

    def test_unknown_defaults_to_coo_not_founder(self):
        decision = classify_action("unclassified_action")
        self.assertEqual(decision.disposition, "COO_REVIEW_REQUIRED")
        self.assertEqual(decision.level, "C")

    def test_production_and_spend_are_founder_reserved(self):
        for action in ("production_data_mutation", "new_spend", "auth_change", "lovable_credit_use"):
            with self.subTest(action=action):
                self.assertEqual(classify_action(action).disposition, "FOUNDER_RESERVED")

    def test_generic_restricted_request_is_founder_reserved_without_false_subtype(self):
        decision = classify_action("founder_reserved_action")
        self.assertEqual((decision.level, decision.disposition), ("D", "FOUNDER_RESERVED"))
        self.assertIn("exact restricted subtype", decision.reason)

    def test_record_requires_evidence_and_identity(self):
        valid, missing = validate_decision_record({"request_id": "R-1"})
        self.assertFalse(valid)
        self.assertIn("evidence", missing)
        self.assertIn("decision_maker", missing)

    def test_hash_chain_detects_tampering(self):
        first = chained_event("GENESIS", {"request_id": "R-1", "decision": "ALLOW"})
        second = chained_event(first["event_hash"], {"request_id": "R-1", "decision": "HOLD"})
        self.assertTrue(verify_chain([first, second]))
        altered = dict(second)
        altered["payload_json"] = altered["payload_json"].replace("HOLD", "ALLOW")
        self.assertFalse(verify_chain([first, altered]))

    def test_decision_record_rejects_null_and_blank_required_values(self):
        record = {
            "request_id": "R-3", "action_type": "research", "authority_level": "A",
            "disposition": "AUTONOMOUS", "decision_maker": "coo",
            "timestamp_utc": "2026-12-29T13:00:00Z", "rationale": "read-only",
            "evidence": None,
        }
        valid, missing = validate_decision_record(record)
        self.assertFalse(valid)
        self.assertEqual(missing, ("evidence",))
        record["evidence"] = "   "
        valid, missing = validate_decision_record(record)
        self.assertFalse(valid)
        self.assertEqual(missing, ("evidence",))

    def test_governance_engine_version_is_current(self):
        self.assertEqual(GOVERNANCE_ENGINE_VERSION, "1.1.0")

    def test_pull_request_comment_is_not_an_intake_issue(self):
        self.assertFalse(is_intake_issue({"number": 42, "pull_request": {"url": "https://api.github.com/..."} }))
        self.assertTrue(is_intake_issue({"number": 43, "state": "open"}))
        self.assertFalse(is_intake_issue({"state": "open"}))

    def test_hash_encoding_matches_sqlite_ledger_delimiter(self):
        payload = {"request_id": "R-2", "decision": "CONTINUE"}
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        expected = hashlib.sha256(("GENESIS\n" + canonical).encode("utf-8")).hexdigest()
        self.assertEqual(chained_event("GENESIS", payload)["event_hash"], expected)


if __name__ == "__main__":
    unittest.main()
