# Workflow

- Run optional skills or special workflows only when the user names them explicitly. Why: the user decides when a heavier workflow is worth it.
- When the user sends a link to a skill or tool, open it, give a short summary of what it does, and ask before installing. Why: the user wants to know what gets installed before it runs.
- Make the smallest correct change that solves the task; no unrelated refactors, renames or reformatting unless the user asks. Why: small focused diffs are easier to review and safer to ship.
- Code comments explain only why (a reason or constraint the code does not show), never what. Do not commit commented-out code or TODOs without an owner. Why: comments that repeat the code go stale and mislead.
- Do not add a new package or library without asking. Solve it first with what the project already uses; if a new one is really needed, name it, say why, and ask. Why: every dependency adds maintenance, security and build-size cost.
