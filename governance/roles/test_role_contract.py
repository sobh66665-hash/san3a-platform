import unittest
from governance.roles.role_contract import ROLES, PROCEDURE_OWNER, validate_packet, validate_result, check_restricted_actions

class RoleContractTests(unittest.TestCase):
    def test_all_21_roles_have_unique_procedure_owners(self):
        self.assertEqual(len(ROLES), 21)
        self.assertEqual(len(PROCEDURE_OWNER), 21)
        self.assertEqual(set(PROCEDURE_OWNER.values()), set(ROLES))
        for role, (procedure, _, _) in ROLES.items():
            self.assertEqual(PROCEDURE_OWNER[procedure], role)


    def test_every_role_accepts_complete_role_specific_packet(self):
        common = {"work_id":"W-TEST","sender":"test_sender","purpose":"contract test",
                  "deliverable_schema":"role-specific","acceptance_criteria":"all required fields",
                  "risk":"low","dependencies":"none","approval_status":"authorized_for_test",
                  "evidence":"synthetic-fixture","next_owner":"test_receiver"}
        for role, (_, required_inputs, required_outputs) in ROLES.items():
            packet = {**common, "receiver":role,
                      "inputs":{key:"fixture-value" for key in required_inputs}}
            with self.subTest(role=role):
                self.assertEqual(validate_packet(role,packet),[])
                self.assertTrue(all(validate_result(role,{key:"fixture-value" for key in required_outputs}) == []))

    def test_handoff_requires_all_common_fields_and_role_inputs(self):
        packet={"work_id":"W-1","sender":"coo","receiver":"intake_controller","purpose":"register",
                "inputs":{"original_request":"test","requester":"founder","source":"github","affected_component":"repo"},
                "deliverable_schema":"intake","acceptance_criteria":"complete","risk":"low",
                "dependencies":"none","approval_status":"received","evidence":"issue","next_owner":"san3a_agent"}
        self.assertEqual(validate_packet("intake_controller",packet),[])
        del packet["inputs"]["source"]
        self.assertIn("MISSING_INPUT:source",validate_packet("intake_controller",packet))

    def test_receiver_mismatch_rejected(self):
        packet={"work_id":"W-1","sender":"x","receiver":"executor","purpose":"x","inputs":{},
                "deliverable_schema":"x","acceptance_criteria":"x","risk":"x","dependencies":"x",
                "approval_status":"x","evidence":"x","next_owner":"x"}
        self.assertIn("RECEIVER_MISMATCH",validate_packet("intake_controller",packet))

    def test_result_requires_role_specific_outputs(self):
        self.assertIn("MISSING_OUTPUT:deliverable_ref",validate_result("executor",{}))

    def test_self_acceptance_rejected(self):
        self.assertIn("SELF_ACCEPTANCE_PROHIBITED",validate_result("executor",{"self_accepted":True}))

    def test_restricted_action_fails_closed(self):
        self.assertTrue(check_restricted_actions(["database_schema_change"],[]))
        self.assertEqual(check_restricted_actions(["read_only_inspection"],[]),["UNKNOWN_ACTION_CLASS:read_only_inspection"])

if __name__ == "__main__": unittest.main()
