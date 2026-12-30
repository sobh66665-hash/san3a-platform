# Shared Data Classification

Apply the project's approved data policy; these generic labels are a starting point and do not replace legal or contractual requirements.

| Class | Meaning | Minimum handling |
|---|---|---|
| PUBLIC | Approved for unrestricted public disclosure. | Review for accuracy and third-party rights before release. |
| INTERNAL | Non-public operational information intended for authorized team use. | Limit access to project members; avoid public issues and repositories unless explicitly approved. |
| CONFIDENTIAL | Business, customer, employee, financial or commercial information whose disclosure could cause material harm. | Need-to-know access, approved storage, minimized copies, controlled logs and defined retention. |
| RESTRICTED | Credentials, authentication secrets, highly sensitive personal data, identity documents, payment records or other high-impact data defined by the project owner. | Do not place in Git, chat, issue comments, screenshots or general logs; use approved secret/data stores with strict access and retention controls. |

## Required record for a data flow
- Data owner and purpose.
- Data class and fields collected.
- Source, destination and environment.
- Authorized roles and least-privilege access.
- Retention/deletion period and method.
- Logging/redaction requirements.
- External processors and transfer approvals, if any.
- Test-data strategy and evidence.

If classification or authority is unknown, stop the data movement and ask the designated owner through the approved escalation path. Do not downgrade a class for convenience.
