# Security Policy

## Supported scope

Security reports are accepted for the current default branch of this repository. This repository contains governance and automation materials; it is not the San3a production application or its production database.

## Reporting a vulnerability

Please do not disclose suspected vulnerabilities, credentials, personal data, or exploit details in public GitHub Issues or pull requests.

Use GitHub's **Private vulnerability reporting** feature for this repository when it is enabled. If that feature is unavailable, contact the repository owner privately through GitHub before sharing technical details. Do not include live credentials in the initial report.

## Handling exposed credentials

If a credential is suspected to have been committed, treat it as compromised immediately:
1. Revoke or rotate it at the issuing provider.
2. Identify affected services and review relevant access logs.
3. Remove the exposed value from active files and, where appropriate, coordinate history cleanup.
4. Verify that the replacement credential is stored only in an approved secret manager.

Removing a value from the latest file does not invalidate a credential or erase it from Git history.
