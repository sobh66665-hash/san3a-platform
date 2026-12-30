# Workflow Guard Tests

This directory is reserved for deterministic tests of repository workflow guards. A new project copy must add tests for its actual workflows before enabling them.

Minimum test categories:
- Event and actor allow/deny boundaries.
- Token permission and write-action boundaries.
- Approval/authorization gates fail closed when missing, malformed or stale.
- Duplicate/replay behavior and concurrency assumptions.
- Pagination/API errors and maximum bounds where applicable.
- Project identity and cross-project isolation.
- External side effects are not performed in tests unless a dedicated sandbox is approved.

Record the exact workflow file, candidate commit, test command, output, and untested runtime assumptions. A unit test of a helper is not a live integration or end-to-end test.
