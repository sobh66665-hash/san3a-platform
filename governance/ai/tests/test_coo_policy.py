import unittest
from governance.ai.coo_policy import classify_action, validate_decision_record, chained_event, verify_chain

class FounderByExceptionPolicyTests(unittest.TestCase):
    def test_autonomous_read_only(self):
        self.assertEqual(classify_action("read_only_inspection").disposition, "AUTONOMOUS")

    def test_delegated_low_risk_code_requires_controls(self):
        d = classify_action("low_risk_internal_code_change")
        self.assertEqual((d.level, d.disposition), ("B", "DELEGATED_COO"))
        self.assertIn("required_checks_pass", d.required_controls)

    def test_coo_handles_internal_conflict(self):
        self.assertEqual(classify_action("cross_agent_conflict").disposition, "COO_DECISION")

    def test_unknown_defaults_to_coo_not_founder(self):
        d = classify_action("unclassified_action")
        self.assertEqual(d.disposition, "COO_REVIEW_REQUIRED")
        self.assertEqual(d.level, "C")

    def test_production_and_spend_are_founder_reserved(self):
        for action in ("production_data_mutation", "new_spend", "auth_change", "lovable_credit_use"):
            with self.subTest(action=action):
                self.assertEqual(classify_action(action).disposition, "FOUNDER_RESERVED")

    def test_generic_restricted_request_is_founder_reserved_without_false_subtype(self):
        d = classify_action("founder_reserved_action")
        self.assertEqual((d.level, d.disposition), ("D", "FOUNDER_RESERVED"))
        self.assertIn("exact restricted subtype", d.reason)

    def test_record_requires_evidence_and_identity(self):
        ok, missing = validate_decision_record({"request_id":"R-1"})
        self.assertFalse(ok)
        self.assertIn("evidence", missing)
        self.assertIn("decision_maker", missing)

    def test_hash_chain_detects_tampering(self):
        first = chained_event("GENESIS", {"request_id":"R-1","decision":"ALLOW"})
        second = chained_event(first["event_hash"], {"request_id":"R-1","decision":"HOLD"})
        self.assertTrue(verify_chain([first, second]))
        altered = dict(second)
        altered["payload_json"] = altered["payload_json"].replace("HOLD", "ALLOW")
        self.assertFalse(verify_chain([first, altered]))

if __name__ == "__main__":
    unittest.main()
