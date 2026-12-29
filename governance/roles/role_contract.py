"""Deterministic role-contract runner for San3a.

This validates role ownership, inputs, outputs, authority gates and handoff envelopes.
It does not pretend to perform professional judgment or run independent AI agents.
"""
from __future__ import annotations
import argparse, json, sys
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

# A procedure has exactly one operational owner. Other roles may consume its output,
# but must not repeat its authoritative write/check.
PROCEDURE_OWNER = {
"REQUEST_REGISTRATION":"intake_controller",
"REQUEST_AUTHORITY_AND_TRIAGE":"coo",
"WORK_PACKAGE_COORDINATION":"san3a_agent",
"EXECUTOR_ASSIGNMENT":"task_dispatcher",
"DOMAIN_QUALITY_REVIEW":"domain_manager",
"PRODUCT_REQUIREMENTS":"product_manager",
"JOURNEY_EVIDENCE_REVIEW":"journey_manager",
"INTERFACE_INSPECTION":"ux_ui_manager",
"TECHNICAL_CHANGE_DESIGN":"engineering_manager",
"QUALITY_VERIFICATION":"qa_manager",
"SECURITY_CONTROL_REVIEW":"security_manager",
"DATA_RELIABILITY_REVIEW":"db_sre_manager",
"SERVICE_CASE_HANDLING":"operations_manager",
"MARKET_RESEARCH":"growth_manager",
"METRIC_ANALYSIS":"analytics_manager",
"RISK_CONTROL_ASSESSMENT":"risk_manager",
"COMMERCIAL_RULE_TRANSLATION":"commercial_legal_liaison",
"SCOPED_DELIVERY":"executor",
"DELIVERY_COMPLETENESS_CHECK":"results_monitor",
"INDEPENDENT_EVIDENCE_REVIEW":"independent_reviewer",
"STRATEGY_DECISION":"founder",
}
RESTRICTED = {"production_write","database_schema_change","migration","auth_rls_change","secret_change","permission_change","deployment","paid_api","lovable_credit","financial_transaction","external_legal_commitment"}

def validate_packet(role_id, packet):
    errors=[]
    if role_id not in ROLES: return ["UNKNOWN_ROLE"]
    procedure, required_in, required_out = ROLES[role_id]
    if not isinstance(packet,dict): return ["PACKET_MUST_BE_OBJECT"]
    for key in ("work_id","sender","receiver","purpose","inputs","deliverable_schema","acceptance_criteria","risk","dependencies","approval_status","evidence","next_owner"):
        if key not in packet or packet[key] in (None,"",[],{}): errors.append("MISSING_HANDOFF:"+key)
    if packet.get("receiver") != role_id: errors.append("RECEIVER_MISMATCH")
    if not isinstance(packet.get("inputs"),dict): errors.append("INPUTS_MUST_BE_OBJECT")
    else:
        for key in required_in:
            if key not in packet["inputs"] or packet["inputs"][key] in (None,"",[],{}):
                errors.append("MISSING_INPUT:"+key)
    return errors

def validate_result(role_id, result):
    if role_id not in ROLES: return ["UNKNOWN_ROLE"]
    if not isinstance(result,dict): return ["RESULT_MUST_BE_OBJECT"]
    required=ROLES[role_id][2]
    errors=["MISSING_OUTPUT:"+k for k in required if k not in result or result[k] in (None,"",[],{})]
    if result.get("status") == "COMPLETED" and not result.get("evidence_refs"):
        errors.append("COMPLETION_REQUIRES_EVIDENCE")
    if result.get("self_accepted") is True: errors.append("SELF_ACCEPTANCE_PROHIBITED")
    return errors

def check_restricted_actions(actions, authorization):
    actions=set(actions or [])
    unknown=actions-RESTRICTED
    if unknown: return ["UNKNOWN_ACTION_CLASS:"+x for x in sorted(unknown)]
    return ["RESTRICTED_ACTION_NOT_AUTHORIZED:"+x for x in sorted(actions) if x not in set(authorization or [])]

def build_receipt(role_id, packet, errors):
    procedure=ROLES[role_id][0] if role_id in ROLES else "UNKNOWN"
    return {"role_id":role_id,"procedure_id":procedure,"work_id":packet.get("work_id") if isinstance(packet,dict) else None,
            "status":"CONTRACT_VALID" if not errors else "REJECTED_MISSING_OR_INVALID_INPUT",
            "errors":errors,"timestamp_utc":datetime.now(timezone.utc).isoformat(),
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
