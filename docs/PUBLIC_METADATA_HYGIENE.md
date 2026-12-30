# Public Metadata Hygiene

Status: proposed repository-template guidance; apply before public release of any repository copy.

## Commit author and committer email
- Configure GitHub's email privacy setting to keep the account email private.
- Use the account's GitHub-provided `<ID+USERNAME>@users.noreply.github.com` address for both Git author and committer identity.
- Set `user.email` in every local or automated Git environment that creates commits.
- Verify a test commit's author and committer fields through the GitHub commit page or API before using that environment for project work.
- Do not assume changing the profile setting retroactively removes email addresses from existing commits.

## Existing public history
- Previously published commit metadata remains in Git history, forks, caches and clones.
- This repository has three distinct author/committer email values in the 76 default-branch commit records inspected on 2026-12-30. The values are intentionally not reproduced in this document.
- No history rewrite was performed. Rewriting published history can disrupt collaborators, signatures, references and open pull requests; it requires a separately approved migration plan and coordinated force-push.

## Public discussions and internal references
- Do not place private workspace URLs, page identifiers, customer data, personal contact details, credentials or internal-only operating procedures in public issue/PR descriptions or comments.
- Use redacted source descriptions and keep canonical private links in the access-controlled source of truth.
- Before publishing a template copy, review repository files, commit metadata, issues, PR descriptions/comments, release notes, workflow logs and linked artifacts. Secret scanning alone is not a privacy/disclosure review.

## Verification checklist
- [ ] GitHub email privacy setting enabled for every committing account.
- [ ] Git and automation author/committer email set to the account's GitHub noreply address.
- [ ] A test commit confirms noreply author and committer metadata.
- [ ] Public issue/PR descriptions and comments contain no private workspace URLs or internal identifiers.
- [ ] Existing history exposure has been assessed; any history rewrite has explicit approval and a coordinated recovery plan.
