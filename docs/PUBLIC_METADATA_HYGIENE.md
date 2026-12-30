# Public Metadata Hygiene

Status: proposed repository-template guidance; apply before creating any separate repository copy.

## Commit author and committer email
- Configure GitHub's email privacy setting to keep the account email private. The repository owner reported completing this setting for the relevant committing accounts on 2026-12-30; verify each account separately where multiple accounts are used.
- Use the account's GitHub-provided `<ID+USERNAME>@users.noreply.github.com` address for both Git author and committer identity.
- Set `user.email` in every local or automated Git environment that creates commits.
- Verify a new test/work commit's author and committer fields through the GitHub commit page or API. The owner's setting change is reported but remains unverified until a new commit shows the noreply address in both fields.
- Do not assume changing the profile setting retroactively removes email addresses from existing commits.

## Existing public history
- Previously published commit metadata remains in Git history, forks, caches and clones.
- This repository has three distinct author/committer email values in the 76 default-branch commit records inspected on 2026-12-30. The values are intentionally not reproduced in this document. Enabling privacy now does not rewrite these historical records.
- No history rewrite was performed. Rewriting published history can disrupt collaborators, signatures, references and open pull requests; it requires a separately approved migration plan and coordinated force-push.

## Public discussions and internal references
- Do not place private workspace URLs, page identifiers, customer data, personal contact details, credentials or internal-only operating procedures in public issue/PR descriptions or comments.
- Private Notion page/database URLs and workspace identifiers found in the PR #7 description and two changed files were redacted from the current description and all four changed files on 2026-12-30. Accessible discussion comments for PRs #7/#8/#9/#10/#11/#12/#13/#15 and all 33 comments across the 15 current issue/PR records were checked for Notion URLs, collection references and UUID-shaped identifiers without matches. PR #10's one review submission was also checked.
- A bounded static scan of all 42 files changed across PRs #7/#8/#11/#15 (4 + 6 + 5 + 27 files respectively) found no private Notion URLs, UUID-shaped workspace identifiers, email addresses, private-key headers, GitHub-token patterns or AWS access-key patterns. PR #9's 10 changed files and four accessible comments were separately scanned with no such matches. All 15 current issue/PR records and 33 accessible comments were scanned for email, GitHub-token, AWS-key, private-key, Notion-URL and UUID patterns with no matches. This does not cover unchanged files, deleted comments, every workflow log/artifact, forks, caches or full Git history.
- Important: the earlier public commits that introduced the private references remain reachable in Git history; no history rewrite or force-push was performed. Current-file redaction is not historical removal. This targeted remediation is not proof that all comments, historical artifacts or other repository surfaces are clear.
- Use redacted source descriptions and keep canonical private links in the access-controlled source of truth.
- Before publishing a template copy, review repository files, commit metadata, issues, PR descriptions/comments, release notes, workflow logs and linked artifacts. Secret scanning alone is not a privacy/disclosure review.

## Verification checklist
- [x] Owner reports GitHub email privacy setting enabled for the relevant committing accounts (2026-12-30); account-by-account verification is pending.
- [ ] Git and automation author/committer email set to the account's GitHub noreply address.
- [ ] A new commit confirms noreply author and committer metadata.
- [ ] Public issue/PR descriptions and comments contain no private workspace URLs or internal identifiers.
- [ ] Existing history exposure has been assessed; any history rewrite has explicit approval and a coordinated recovery plan.

- Current CFO/Loqta review text was revised to avoid embedding internal app commit identifiers. Earlier PR-branch commits may still contain prior draft text; no history rewrite was performed.
