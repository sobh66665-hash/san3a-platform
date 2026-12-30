#!/usr/bin/env bash
set -euo pipefail

guard_test_outcome="${GUARD_TEST_OUTCOME:-}"
change_scan_outcome="${CHANGE_SCAN_OUTCOME:-}"

if [[ "$guard_test_outcome" != "success" ]]; then
  echo "Scanner outcome-guard tests did not succeed (outcome: ${guard_test_outcome:-missing})."
  exit 1
fi

if [[ "$change_scan_outcome" != "success" ]]; then
  echo "Triggering-change secret scan did not succeed (outcome: ${change_scan_outcome:-missing})."
  exit 1
fi
