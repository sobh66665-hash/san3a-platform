"""Deterministic role-contract validation for San3a; no agent runtime or side effects."""
from __future__ import annotations
import argparse
import json
import sys
from datetime import datetime, timezone

ROLES = {
"founder": ("STRATEGY_DECISION", ["decision_request","evidence","options","impact","risk","recommendation"], ["decision","scope","conditions","effective_at","review_at"]),
"coo": ("OPERATIONAL_TRIAGE", ["request_id","scope","acceptance_criteria","risk","dependencies","cost","evidence","authority"], ["disposition","owner","reviewer","planning_authorization","reason","next_owner"]),
"san3a_agent": ("WORK_PACKAGE_COORDINATION", ["request_id","coo_disposition","approved_scope","governance_version","domain_reports"], ["work_packages","dependency_map","consolidated_status","coo_report"]),
"intake_controller": ("REQUEST_REGISTRATION", ["original_request","requester","source","affected_component"], ["request_id","original_text","scope_in","scope_out","acceptance_criteria","risk_flags","cost_status","duplicate_result","intake_status"]),
"task_dispatcher": ("EXECUTOR_ASSIGNMENT", ["work_id","coo_disposition","execution_authorization","scope","acceptance_criteria","cost_ceiling","dependencies","eligible_executor"], ["assignment_id","executor","reviewer","start_condition","due_condition","evidence_requirements","assignment_status"]),
"domain_manager": ("DOMAIN_QUALITY_REVIEW", ["work_id","domain","approved_scope","specialist_results","acceptance_criteria"], ["domain_review","findings","risks","dependencies","domain_report"]),
"product_manager": ("PRODUCT_REQUIREMENTS", ["validated_problem","user_segment","business_rules","evidence","constraints"], ["requirement_id","user_story","priority_rationale","scope_exclusions","acceptance_criteria","outcome_metric"]),
"journey_manager": ("JOURNEY_EVIDENCE_REVIEW", ["actor","user_goal","journey_steps","observed_evidence","expected_outcome"], ["journey_map","friction_findings","reproduction_steps","expected_actual","recommendations"]),
"ux_ui_manager": ("INTERFACE_INSPECTION", ["screen_or_route","device_viewport","browser","journey_reference","inspection_scope"], ["ui_findings","interaction_states","rtl_result","accessibility_findings","evidence_refs"]),
"engineering_manager": ("TECHNICAL_CHANGE_DESIGN", ["requirement_id","architecture_evidence","approved_scope","dependencies","authorization"], ["technical_plan","affected_files","test_plan","rollback_notes","change_evidence"]),
"qa_manager": ("QUALITY_VERIFICATION", ["work_id","version_or_commit","acceptance_criteria","test_environment","change_summary"], ["test_cases","executed_tests","pass_fail","defects","untested_items","recommendation"]),
"security_manager": ("SECURITY_CONTROL_REVIEW", ["work_id","assets","trust_boundaries","roles_and_permissions","change_or_architecture_evidence"], ["security_findings","severity","evidence","remediation","retest_result"]),
"db_sre_manager": ("DATA_RELIABILITY_REVIEW", ["work_id","data_store_evidence","hosting_dependencies","inspection_scope"], ["architecture_map","integrity_findings","backup_recovery_status","observability_gaps","evidence"]),
"operations_manager": ("SERVICE_CASE_HANDLING", ["case_id","actor","impact","timestamps","approved_policy","case_evidence"], ["classification","severity","owner","response_path","case_status","closure_evidence"]),
"growth_manager": ("MARKET_RESEARCH", ["research_question","segment","geography","date_range","source_constraints"], ["dated_sources","verified_facts","estimates","hypotheses","experiment_brief","limitations"]),
"analytics_manager": ("METRIC_ANALYSIS", ["business_question","data_source","population","reporting_period","metric_definition"], ["formula","data_quality","observed_values","limitations","reproducible_analysis"]),
"risk_manager": ("RISK_CONTROL_ASSESSMENT", ["objective","risk_event","cause","impact","likelihood","control_evidence","jurisdiction"], ["risk_record","control_gaps","owner","treatment","residual_risk","escalation"]),
"commercial_legal_liaison": ("COMMERCIAL_RULE_TRANSLATION", ["jurisdiction","approved_decisions","product_flow","terms_version"], ["decision_register","requirements","conflicts","legal_questions","approval_gaps"]),
"executor": ("SCOPED_DELIVERY", ["assignment_id","work_id","approved_scope","authorization","acceptance_criteria","cost_boundary"], ["deliverable_ref","actions_performed","tests_performed","evidence_refs","actual_cost","limitations","submission_status"]),
"results_monitor": ("DELIVERY_COMPLETENESS_CHECK", ["assignment_baseline","deliverable_package","evidence_refs","test_results","actual_cost"], ["completeness_result","missing_items","scope_match","status","closure_recommendation"]),
"independent_reviewer": ("INDEPENDENT_EVIDENCE_REVIEW", ["work_id","review_scope","acceptance_criteria","raw_evidence","conflict_declaration"], ["independence_result","findings","evidence_refs","acceptance_impact","recommendation"]),
}
PROCEDURE_OWNER = {
"REQUEST_REGISTRATION":"intake_controller","OPERATIONAL_TRIAGE":"coo","WORK_PACKAGE_COORDINATION":"san3a_agent",
"EXECUTOR_ASSIGNMENT":"task_dispatcher","DOMAIN_QUALITY_REVIEW":"domain_manager","PRODUCT_REQUIREMENTS":"product_manager",
"JOURNEY_EVIDENCE_REVIEW":"journey_manager","INTERFACE_INSPECTION":"ux_ui_manager","TECHNICAL_CHANGE_DESIGN":"engineering_manager",
"QUALITY_VERIFICATION":"qa_manager","SECURITY_CONTROL_REVIEW":"security_manager","DATA_RELIABILITY_REVIEW":"db_sre_manager",
"SERVICE_CASE_HANDLING":"operations_manager","MARKET_RESEARCH":"growth_manager","METRIC_ANALYSIS":"analytics_manager",
"RISK_CONTROL_ASSESSMENT":"risk_manager","COMMERCIAL_RULE_TRANSLATION":"commercial_legal_liaison","SCOPED_DELIVERY":"executor",
"DELIVERY_COMPLETENESS_CHECK":"results_monitor","INDEPENDENT_EVIDENCE_REVIEW":"independent_reviewer","STRATEGY_DECISION":"founder",
}
RESTRICTED = {"production_write","database_schema_change","migration","auth_rls_change","secret_change","permission_change","deployment","paid_api","lovable_credit","financial_transaction","external_legal_commitment"}
ALLOWED_ACTIONS = {"read_only_inspection","documentation_change","test_execution","local_code_change","github_branch_commit","github_pr_comment"}
APPROVAL_STATES = {"RECEIVED","APPROVED_FOR_PLANNING","EXECUTION_AUTHORIZED","NOT_REQUIRED","BLOCKED","REJECTED"}
RESULT_STATES = {"RECEIVED","VALIDATING","READY","IN_PROGRESS","BLOCKED","SUBMITTED","UNDER_REVIEW","RETURNED_FOR_CORRECTION","ACCEPTED","COMPLETED","CLOSED","REJECTED","UNAVAILABLE"}

def _nonempty(value):
    return value is not None and value != "" and value != [] and value != {}

def check_restricted_actions(actions, authorization, work_id=None, scope=None, now=None):
    actions = set(actions or [])
    errors = []
    unknown = actions - ALLOWED_ACTIONS - RESTRICTED
    errors.extend("UNKNOWN_ACTION_CLASS:" + x for x in sorted(unknown))
    auth = authorization if isinstance(authorization, dict) else {}
    restricted = actions & RESTRICTED
    if restricted:
        if auth.get("status") != "AUTHORIZED" or auth.get("authorized") is not True:
            errors.append("RESTRICTED_AUTHORIZATION_MISSING_OR_INVALID")
        if work_id and auth.get("work_id") != work_id:
            errors.append("AUTHORIZATION_WORK_ID_MISMATCH")
        if scope and auth.get("scope") != scope:
            errors.append("AUTHORIZATION_SCOPE_MISMATCH")
        if not restricted.issubset(set(auth.get("actions", []))):
            errors.append("AUTHORIZATION_ACTION_MISMATCH")
        expiry = auth.get("expires_at")
        try:
            expires = datetime.fromisoformat(expiry.replace("Z", "+00:00"))
            current = now or datetime.now(timezone.utc)
            if expires.tzinfo is None or expires <= current:
                errors.append("AUTHORIZATION_EXPIRED_OR_INVALID")
        except (AttributeError, TypeError, ValueError):
            errors.append("AUTHORIZATION_EXPIRY_MISSING_OR_INVALID")
    return errors

def validate_packet(role_id, packet):
    if role_id not in ROLES:
        return ["UNKNOWN_ROLE"]
    if not isinstance(packet, dict):
        return ["PACKET_MUST_BE_OBJECT"]
    errors = []
    _, required_in, _ = ROLES[role_id]
    required_common = ("work_id","sender","receiver","purpose","inputs","deliverable_schema","acceptance_criteria","risk","dependencies","approval_status","evidence","next_owner","actions","execution_authorization")
    for key in required_common:
        if key not in packet or not _nonempty(packet[key]):
            errors.append("MISSING_HANDOFF:" + key)
    if packet.get("receiver") != role_id:
        errors.append("RECEIVER_MISMATCH")
    if not isinstance(packet.get("inputs"), dict):
        errors.append("INPUTS_MUST_BE_OBJECT")
    else:
        for key in required_in:
            if not _nonempty(packet["inputs"].get(key)):
                errors.append("MISSING_INPUT:" + key)
    if packet.get("approval_status") not in APPROVAL_STATES:
        errors.append("INVALID_APPROVAL_STATUS")
    actions = packet.get("actions")
    if not isinstance(actions, list) or any(not isinstance(x, str) for x in actions):
        errors.append("ACTIONS_MUST_BE_STRING_LIST")
    else:
        errors.extend(check_restricted_actions(actions, packet.get("execution_authorization"), packet.get("work_id"), packet.get("scope")))
        if actions and not (set(actions) & RESTRICTED) and packet.get("approval_status") in {"BLOCKED","REJECTED"}:
            errors.append("ACTION_CONFLICTS_WITH_APPROVAL_STATUS")
        if set(actions) & RESTRICTED and packet.get("approval_status") != "EXECUTION_AUTHORIZED":
            errors.append("RESTRICTED_ACTION_REQUIRES_EXECUTION_AUTHORIZED_STATUS")
    return errors

def validate_result(role_id, result):
    if role_id not in ROLES:
        return ["UNKNOWN_ROLE"]
    if not isinstance(result, dict):
        return ["RESULT_MUST_BE_OBJECT"]
    required = ROLES[role_id][2]
    errors = ["MISSING_OUTPUT:" + k for k in required if not _nonempty(result.get(k))]
    status = result.get("status")
    if status not in RESULT_STATES:
        errors.append("INVALID_RESULT_STATUS")
    if not _nonempty(result.get("next_owner")):
        errors.append("MISSING_NEXT_OWNER")
    if status in {"SUBMITTED","UNDER_REVIEW"} and result.get("accepted") is True:
        errors.append("SUBMISSION_IS_NOT_ACCEPTANCE")
    if status == "ACCEPTED":
        if result.get("reviewer_authorized") is not True or not _nonempty(result.get("accepted_by")):
            errors.append("ACCEPTANCE_REQUIRES_AUTHORIZED_REVIEWER")
        if result.get("accepted_by") == result.get("executor_id"):
            errors.append("EXECUTOR_CANNOT_ACCEPT_OWN_RESULT")
    if status == "COMPLETED" and not _nonempty(result.get("evidence_refs")):
        errors.append("COMPLETION_REQUIRES_EVIDENCE")
    if result.get("self_accepted") is True:
        errors.append("SELF_ACCEPTANCE_PROHIBITED")
    return errors

def build_receipt(role_id, packet, errors):
    procedure = ROLES[role_id][0] if role_id in ROLES else "UNKNOWN"
    return {"role_id":role_id,"procedure_id":procedure,"work_id":packet.get("work_id") if isinstance(packet,dict) else None,
            "status":"CONTRACT_VALID" if not errors else "REJECTED_MISSING_OR_INVALID_INPUT","errors":errors,
            "timestamp_utc":datetime.now(timezone.utc).isoformat(),
            "execution_boundary":"Contract validation only; no external side effects or professional task execution."}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--role",required=True,choices=sorted(ROLES))
    parser.add_argument("--packet",required=True,help="JSON file containing a role handoff packet")
    args=parser.parse_args()
    with open(args.packet,encoding="utf-8") as f: packet=json.load(f)
    errors=validate_packet(args.role,packet)
    print(json.dumps(build_receipt(args.role,packet,errors),ensure_ascii=False,indent=2))
    return 1 if errors else 0
if __name__=="__main__": sys.exit(main())
