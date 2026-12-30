# Git

- Write commit messages as Conventional Commits: `type(scope): short summary` in English. Why: keeps history scannable and consistent across repos.
  Example: `fix(pricing): use relative redirect for legacy admin route`
- Bring the main branch into a feature branch with `git merge`. Never rebase, force push, or `reset --hard`. Why: history that others may have pulled must never be rewritten.
- Commit locally as needed, but push or deploy only after the user's explicit OK or a standing permission they gave for that repo or task. Why: a push can trigger a deploy, and the user wants to decide when that happens.
- Stage and commit only your own changes, by explicit path. Never commit half-done work. Why: other people or agents may have unrelated changes in the same working tree.
- When editing a file, keep its encoding (with or without BOM) and line endings (CRLF or LF) as they are. Why: encoding and line-ending changes flood the diff with noise.
