# Git

- Write commit messages as Conventional Commits: `type(scope): short summary` in English. Why: keeps history scannable and consistent across repos.
  Example: `fix(pricing): use relative redirect for legacy admin route`
- Bring the main branch into a feature branch with `git merge`. Never rebase, force push, or `reset --hard`. Why: history that others may have pulled must never be rewritten.
