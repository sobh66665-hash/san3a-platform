# Shared Evidence and Task States

Use these labels consistently. A state describes evidence, not optimism.

## Work status
- **COMPLETED:** The requested outcome was performed and the stated acceptance checks passed with attached evidence.
- **ATTEMPTED:** Work was started but did not reach the requested outcome.
- **PROPOSED:** A recommendation or draft exists; no implementation is claimed.
- **BLOCKED:** Work cannot proceed because a named dependency, approval, permission, cost or safety condition is unmet.
- **NOT_RUN:** A required check or action was not executed.
- **UNAVAILABLE:** The needed tool, data, environment or source could not be accessed.
- **REJECTED:** The request was explicitly declined or found outside approved scope.

## Evidence labels
- **FACT:** Directly supported by a cited source, observable result or test output.
- **ASSUMPTION:** A working premise not yet verified.
- **HYPOTHESIS:** A testable explanation that may be false.
- **RECOMMENDATION:** A suggested next action, not an approval.
- **DECISION:** An explicit choice by the authorized decision-maker with source and date.

## Measurement labels
- **ACTUAL:** Measured or observed result with source and timestamp.
- **TARGET:** Approved desired value; not yet achieved.
- **ESTIMATE:** Approximation with method and assumptions.
- **UNAVAILABLE:** No reliable value or measurement source.

## Test results
- **PASS:** The exact test was run on the stated commit/environment and met its expected result.
- **FAIL:** The exact test was run and did not meet its expected result.
- **NOT_RUN:** The test was not executed.
- **BLOCKED:** The test could not be executed because a required condition was unmet.
- **UNAVAILABLE:** The required test capability or environment could not be accessed.

Do not upgrade NOT_RUN, BLOCKED, UNAVAILABLE or a source-level observation to PASS without new evidence.
