"""Deterministic Founder-by-Exception authority policy for San3a.

This module classifies authority; it does not execute tasks or impersonate an AI COO.
Unknown action types fail to COO review. Founder-reserved actions never auto-pass.
"""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from typing import Any, Mapping

GOVERNANCE_ENGINE_VERSION = "1.1.0"

LEVEL_A = {
    "read_only_inspection", "research", "analysis", "report_generation",
    "free_local_test", "documentation_draft", "task_decomposition",
    "task_assignment", "safe_retry", "reversible_branch_draft",
}
LEVEL_B = {
    "low_risk_internal_code_change", "create_pull_request",
    "routine_issue_update", "reassign_internal_task",
}
LEVEL_C = {
    "internal_process_change", "nonproduction_configuration",
    "cross_agent_conflict", "incident_containment",
}
LEVEL_D = {
    "founder_reserved_action",
    "strategy_change", "scope_change", "portfolio_priority_change",
    "new_spend", "paid_api", "lovable_credit_use", "financial_transaction",
    "production_release", "production_data_mutation", "database_schema_change",
    "migration", "auth_change", "rls_change", "permission_expansion",
    "secret_access_or_disclosure", "irreversible_deletion",
    "legal_commitment", "external_contractual_commitment",
    "sensitive_data_transfer",
}


@dataclass(frozen=True)
class Decision:
    level: str
    disposition: str
    reason: str
    required_controls: tuple[str, ...] = ()


def classify_action(action_type: str, context: Mapping[str, Any] | None = None) -> Decision:
    action = (action_type or "").strip().lower()
    if action in LEVEL_D:
        reason = (
            "The request contains a restricted action; Founder approval is required. "
            "The exact restricted subtype must remain recorded in the intake evidence."
            if action == "founder_reserved_action"
            else "Founder approval is required for this reserved action."
        )
        return Decision("D", "FOUNDER_RESERVED", reason)
    if action in LEVEL_C:
        return Decision(
            "C", "COO_DECISION",
            "COO decides, records rationale and continues unaffected work.",
            ("document_alternatives", "record_impact", "record_rollback_or_containment"),
        )
    if action in LEVEL_B:
        controls = ["stay_within_approved_scope", "record_evidence"]
        if action == "low_risk_internal_code_change":
            controls += ["required_checks_pass", "independent_review_if_required", "reversible_branch"]
        if action == "create_pull_request":
            controls += ["no_production_mutation", "no_reserved_scope"]
        return Decision(
            "B", "DELEGATED_COO",
            "COO may authorize within the standing delegation.", tuple(controls),
        )
    if action in LEVEL_A:
        return Decision(
            "A", "AUTONOMOUS",
            "May proceed without case-by-case Founder approval.",
            ("read_only_or_non_mutating", "no_paid_services", "no_reserved_scope"),
        )
    return Decision(
        "C", "COO_REVIEW_REQUIRED",
        "Unknown or ambiguous action defaults to COO review; it is not Founder escalation by default.",
        ("clarify_action", "assess_scope_risk_cost_and_reversibility"),
    )


def validate_decision_record(record: Mapping[str, Any]) -> tuple[bool, tuple[str, ...]]:
    required = (
        "request_id", "action_type", "authority_level", "disposition",
        "decision_maker", "timestamp_utc", "rationale", "evidence",
    )
    # These fields are identifiers, decisions, timestamps and evidence references;
    # accepting None/False via str(value) would incorrectly treat "None" as present.
    missing = tuple(
        key for key in required
        if not isinstance(record.get(key), str) or not record.get(key, "").strip()
    )
    return (not missing, missing)


def chained_event(previous_hash: str, payload: Mapping[str, Any]) -> dict[str, str]:
    """Create a hash-chain link compatible with the SQLite audit ledger."""
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    # Keep this delimiter identical to audit_ledger._event_hash.
    digest = sha256((previous_hash + "\n" + canonical).encode("utf-8")).hexdigest()
    return {"previous_hash": previous_hash, "event_hash": digest, "payload_json": canonical}


def verify_chain(events: list[Mapping[str, str]]) -> bool:
    previous = "GENESIS"
    for event in events:
        if event.get("previous_hash") != previous:
            return False
        try:
            payload = json.loads(event["payload_json"])
        except (KeyError, TypeError, json.JSONDecodeError):
            return False
        if not isinstance(payload, dict):
            return False
        expected = chained_event(previous, payload)["event_hash"]
        if event.get("event_hash") != expected:
            return False
        previous = expected
    return True


def is_intake_issue(issue: Mapping[str, Any]) -> bool:
    """Accept GitHub Issues only; pull requests also emit issue_comment events."""
    return isinstance(issue, Mapping) and bool(issue.get("number")) and not bool(issue.get("pull_request"))
