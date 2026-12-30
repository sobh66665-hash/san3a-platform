import unittest
from datetime import datetime, timezone, timedelta
from governance.roles.role_contract import (
    ROLES, PROCEDURE_OWNER, validate_packet, validate_result,
    check_restricted_actions, RESTRICTED
)

class RoleContractTests(unittest.TestCase):
    def packet(self, role):
        _, required, _ = ROLES[role]
        return {
            "work_id":"W-TEST","sender":"test_sender","receiver":role,"purpose":"contract test",
            "inputs":{key:"fixture-value" for key in required},
            "deliverable_schema":"role-specific","acceptance_criteria":"all required fields",
            "risk":"low","dependencies":"none","approval_status":"NOT_REQUIRED",
            "evidence":"synthetic-fixture","next_owner":"test_receiver","scope":"local test scope",
            "actions":["read_only_inspection"],"execution_authorization":{"status":"NOT_REQUIRED","authorized":False}
        }

    def test_all_21_roles_have_unique_procedure_owners(self):
        self.assertEqual(len(ROLES),21)
        self.assertEqual(len(PROCEDURE_OWNER),21)
        self.assertEqual(set(PROCEDURE_OWNER.values()),set(ROLES))
        for role,(procedure,_,_) in ROLES.items():
            self.assertEqual(PROCEDURE_OWNER[procedure],role)

    def test_every_role_accepts_complete_synthetic_packet(self):
        for role in ROLES:
            with self.subTest(role=role):
                self.assertEqual(validate_packet(role,self.packet(role)),[])

    def test_missing_role_input_rejected(self):
        packet=self.packet("intake_controller")
        del packet["inputs"]["source"]
        self.assertIn("MISSING_INPUT:source",validate_packet("intake_controller",packet))

    def test_receiver_mismatch_rejected(self):
        packet=self.packet("intake_controller")
        packet["receiver"]="executor"
        self.assertIn("RECEIVER_MISMATCH",validate_packet("intake_controller",packet))

    def test_invalid_approval_status_rejected(self):
        packet=self.packet("coo")
        packet["approval_status"]="whatever"
        self.assertIn("INVALID_APPROVAL_STATUS",validate_packet("coo",packet))

    def test_every_restricted_action_fails_closed_without_authorization(self):
        for action in RESTRICTED:
            with self.subTest(action=action):
                errors=check_restricted_actions([action],{},work_id="W1",scope="S1")
                self.assertIn("RESTRICTED_AUTHORIZATION_MISSING_OR_INVALID",errors)

    def test_restricted_action_requires_matching_unexpired_scoped_authorization(self):
        action="database_schema_change"
        auth={"status":"AUTHORIZED","authorized":True,"work_id":"W1","scope":"S1",
              "actions":[action],"expires_at":(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat()}
        self.assertEqual(check_restricted_actions([action],auth,"W1","S1"),[])
        self.assertIn("AUTHORIZATION_SCOPE_MISMATCH",check_restricted_actions([action],auth,"W1","S2"))
        expired={**auth,"expires_at":"2000-01-01T00:00:00+00:00"}
        self.assertIn("AUTHORIZATION_EXPIRED_OR_INVALID",check_restricted_actions([action],expired,"W1","S1"))

    def test_unknown_action_rejected(self):
        self.assertEqual(check_restricted_actions(["unknown_magic"],{}),["UNKNOWN_ACTION_CLASS:unknown_magic"])

    def test_restricted_packet_requires_execution_status(self):
        packet=self.packet("executor")
        packet["actions"]=["deployment"]
        packet["approval_status"]="APPROVED_FOR_PLANNING"
        self.assertIn("RESTRICTED_ACTION_REQUIRES_EXECUTION_AUTHORIZED_STATUS",validate_packet("executor",packet))

    def test_result_requires_next_owner_and_valid_status(self):
        result={key:"ok" for key in ROLES["executor"][2]}
        result["status"]="SUBMITTED"
        self.assertIn("MISSING_NEXT_OWNER",validate_result("executor",result))
        self.assertIn("INVALID_RESULT_STATUS",validate_result("executor",{**result,"status":"MAGIC"}))

    def test_submission_cannot_be_accepted(self):
        result={key:"ok" for key in ROLES["executor"][2]}
        result.update({"status":"SUBMITTED","next_owner":"qa_manager","accepted":True})
        self.assertIn("SUBMISSION_IS_NOT_ACCEPTANCE",validate_result("executor",result))

    def test_acceptance_requires_independent_authorized_reviewer(self):
        result={key:"ok" for key in ROLES["executor"][2]}
        result.update({"status":"ACCEPTED","next_owner":"coo","accepted_by":"executor-1","executor_id":"executor-1","reviewer_authorized":True})
        self.assertIn("EXECUTOR_CANNOT_ACCEPT_OWN_RESULT",validate_result("executor",result))
        result.update({"accepted_by":"reviewer-2","executor_id":"executor-1","reviewer_authorized":False})
        self.assertIn("ACCEPTANCE_REQUIRES_AUTHORIZED_REVIEWER",validate_result("executor",result))

    def test_completion_requires_evidence(self):
        result={key:"ok" for key in ROLES["qa_manager"][2]}
        result.update({"status":"COMPLETED","next_owner":"results_monitor"})
        self.assertIn("COMPLETION_REQUIRES_EVIDENCE",validate_result("qa_manager",result))

    def test_completion_status_is_allowed_and_requires_evidence(self):
        result={key:"ok" for key in ROLES["qa_manager"][2]}
        result.update({"status":"COMPLETED","next_owner":"results_monitor"})
        self.assertNotIn("INVALID_RESULT_STATUS",validate_result("qa_manager",result))
        self.assertIn("COMPLETION_REQUIRES_EVIDENCE",validate_result("qa_manager",result))
        result["evidence_refs"]=["test-log://qa-run"]
        self.assertEqual(validate_result("qa_manager",result),[])

    def test_self_acceptance_rejected(self):
        result={key:"ok" for key in ROLES["executor"][2]}
        result.update({"status":"SUBMITTED","next_owner":"qa_manager","self_accepted":True})
        self.assertIn("SELF_ACCEPTANCE_PROHIBITED",validate_result("executor",result))

if __name__=="__main__":
    unittest.main()
