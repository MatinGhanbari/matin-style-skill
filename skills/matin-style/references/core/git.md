# Git

- Write commit messages as Conventional Commits: `type(scope): short summary` in English. Why: keeps history scannable and consistent across repos.
  Example: `fix(auth): handle expired refresh token`
- For every code change, create a separate git worktree on a new branch before editing. Why: other work in the main checkout stays untouched and the change stays isolated.
- In every merge request description, explain exactly what changed and why. Why: reviewers can judge the change without reconstructing intent from the diff.
- Preserve backward compatibility wherever possible. If a breaking change is unavoidable, explain it, get the user's approval before implementing, and disclose it in the merge request description. Why: existing clients and users must not break without notice.
- Bring the main branch into a feature branch with `git merge`. Never rebase, force push, or `reset --hard`. Why: history that others may have pulled must never be rewritten.
- Commit locally as needed, but push or deploy only after the user's explicit OK or a standing permission they gave for that repo or task. Why: a push can trigger a deploy, and the user wants to decide when that happens.
- Stage and commit only your own changes, by explicit path. Never commit half-done work. Why: other people or agents may have unrelated changes in the same working tree.
- When editing a file, keep its encoding (with or without BOM) and line endings (CRLF or LF) as they are. Why: encoding and line-ending changes flood the diff with noise.
- Keep each commit and merge request to one concern, and keep them small. Why: small, focused changes are easier to review, revert, and bisect.
- Commit the lockfile, pin dependency versions, and run the project's formatter and linter before every commit. Why: builds stay reproducible and diffs stay free of style noise.
- Version libraries with Semantic Versioning and keep a `CHANGELOG` updated with every release. Why: consumers know when an upgrade is safe and what changed.
