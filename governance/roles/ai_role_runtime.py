"""Model-backed, analysis-only runner for the 21 San3a role contracts.

This module never executes tools, changes GitHub state, approves work, or performs
external actions. It produces a structured specialist submission for review.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

from governance.roles.role_contract import ROLES, validate_packet, validate_result

DEFAULT_MODEL = "gemini-2.5-flash"
API_ROOT = "https://generativelanguage.googleapis.com/v1beta/models/"


class RuntimeErrorSafe(Exception):
    """An error safe to report without exposing credentials."""


def _extract_json(text: str) -> dict:
    text = (text or "").strip()
    if text.startswith("```"):
        text = re.sub(r"^\`\`\`(?:json)?\s*", "", text, flags=re.I)
        text = re.sub(r"\s*\`\`\`$", "", text)
    try:
        value = json.loads(text)
    except json.JSONDecodeError as exc:
        raise RuntimeErrorSafe("MODEL_OUTPUT_NOT_VALID_JSON") from exc
    if not isinstance(value, dict):
        raise RuntimeErrorSafe("MODEL_OUTPUT_MUST_BE_JSON_OBJECT")
    return value


def _request_model(model: str, api_key: str, prompt: str, timeout: int = 75) -> tuple[dict, dict]:
    if not re.fullmatch(r"[A-Za-z0-9._-]{1,100}", model):
        raise RuntimeErrorSafe("INVALID_MODEL_IDENTIFIER")
    url = API_ROOT + model + ":generateContent"
    payload = {
        "system_instruction": {
            "parts": [{"text": (
                "You are a specialist role in the San3a operating system. "
                "Analyze only the supplied packet. Do not claim to have executed tools, "
                "changed files, contacted people, run tests, verified external facts, "
                "or obtained approvals unless the packet itself contains verifiable evidence. "
                "Distinguish FACT, INFERENCE, ASSUMPTION, and UNKNOWN. "
                "Do not make reserved founder decisions; provide options and recommendation only. "
                "Do not authorize restricted actions. Return only a JSON object matching the requested schema."
            )}]
        },
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.2,
            "responseMimeType": "application/json",
        },
    }
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        # Never include request headers, URL query strings, or credentials in the error.
        raise RuntimeErrorSafe("MODEL_PROVIDER_HTTP_ERROR_" + str(exc.code)) from None
    except (urllib.error.URLError, TimeoutError, OSError):
        raise RuntimeErrorSafe("MODEL_PROVIDER_UNAVAILABLE_OR_TIMEOUT") from None
    try:
        envelope = json.loads(raw)
        parts = envelope["candidates"][0]["content"]["parts"]
        answer = "".join(part.get("text", "") for part in parts)
    except (ValueError, KeyError, IndexError, TypeError):
        raise RuntimeErrorSafe("MODEL_PROVIDER_RESPONSE_MALFORMED") from None
    usage = envelope.get("usageMetadata", {})
    return _extract_json(answer), usage if isinstance(usage, dict) else {}


def run_role(role_id: str, packet: dict, api_key: str, model: str = DEFAULT_MODEL) -> dict:
    if role_id not in ROLES:
        raise RuntimeErrorSafe("UNKNOWN_ROLE")
    errors = validate_packet(role_id, packet)
    if errors:
        raise RuntimeErrorSafe("PACKET_REJECTED: " + ",".join(errors))

    procedure_id, required_inputs, required_outputs = ROLES[role_id]
    prompt = {
        "task": "Perform the unique procedure owned by this role and submit a reviewable result.",
        "role_id": role_id,
        "procedure_id": procedure_id,
        "required_input_fields": required_inputs,
        "required_output_fields": required_outputs,
        "required_response_shape": {
            "all_role_output_fields": "include every required output field",
            "evidence_refs": "list only references explicitly present in the input packet; use [] if none",
            "facts": "list statements classified as FACT, INFERENCE, ASSUMPTION, or UNKNOWN",
            "limitations": "list missing evidence, unavailable capabilities, and unverified items",
            "recommendation": "role recommendation only; never an approval or authorization",
        },
        "handoff_packet": packet,
    }
    result, usage = _request_model(model, api_key, json.dumps(prompt, ensure_ascii=False))
    result.update({
        "status": "SUBMITTED",
        "next_owner": packet["next_owner"],
        "evidence_refs": result.get("evidence_refs", []),
        "actual_cost": "UNAVAILABLE",
        "runtime_identity": "gemini-api:" + model,
        "submitted_at_utc": datetime.now(timezone.utc).isoformat(),
        "execution_boundary": "AI analysis only; no tools, repository writes, external actions, approvals, or acceptance.",
    })
    validation_errors = validate_result(role_id, result)
    if validation_errors:
        raise RuntimeErrorSafe("MODEL_RESULT_REJECTED: " + ",".join(validation_errors))
    return {
        "role_id": role_id,
        "procedure_id": procedure_id,
        "work_id": packet["work_id"],
        "status": "SUBMITTED_FOR_REVIEW",
        "model": model,
        "usage_metadata": usage,
        "actual_cost": "UNAVAILABLE",
        "result": result,
        "validation": "PASS",
        "acceptance": "NOT_ACCEPTED_REQUIRES_DISTINCT_REVIEWER",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", required=True, choices=sorted(ROLES))
    parser.add_argument("--packet-json", default=os.environ.get("PACKET_JSON", ""))
    parser.add_argument("--model", default=os.environ.get("GEMINI_MODEL", DEFAULT_MODEL))
    args = parser.parse_args()
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if not api_key:
        print(json.dumps({"status": "BLOCKED", "reason": "GEMINI_API_KEY_SECRET_MISSING"}))
        return 2
    try:
        packet = json.loads(args.packet_json)
        if not isinstance(packet, dict):
            raise RuntimeErrorSafe("PACKET_MUST_BE_JSON_OBJECT")
        output = run_role(args.role, packet, api_key, args.model)
    except json.JSONDecodeError:
        print(json.dumps({"status": "BLOCKED", "reason": "PACKET_JSON_INVALID"}))
        return 2
    except RuntimeErrorSafe as exc:
        print(json.dumps({"status": "BLOCKED", "reason": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
