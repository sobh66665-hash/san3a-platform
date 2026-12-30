# Independent Review Requirements

Independent review is a control, not a label.

## Minimum conditions
1. The reviewer is a distinct human identity from the requester and executor.
2. The reviewer identity is authenticated by the platform; a name or login string supplied in a JSON packet is insufficient.
3. The reviewer has access to the exact candidate commit, scope, acceptance criteria, tests, logs and risk evidence.
4. The reviewer did not author or execute the change being reviewed.
5. The reviewer records findings, evidence, limitations and an explicit decision.
6. The decision is bound to the exact commit SHA; a later commit invalidates the prior review unless the reviewer confirms the delta.

## Not independent
- A second account owned or controlled by the same person.
- A self-review, author approval or executor sign-off.
- A simulated council, role-played opinion or unconnected agent persona.
- A CI check, automated test, code-owner label or passing status check by itself.

## Review outcomes
- **APPROVE:** The reviewer found the exact change acceptable within the approved scope.
- **REQUEST_CHANGES:** Specific evidence-backed defects remain.
- **BLOCKED:** The reviewer could not complete review because required evidence or access is missing.
- **NOT_AVAILABLE:** No eligible independent reviewer or review channel is available.

Never claim independent approval when the reviewer channel or identity cannot be verified.
