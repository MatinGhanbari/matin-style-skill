# Workflow

- Run optional skills or special workflows only when the user names them explicitly, except the vendored skills that `SKILL.md` routes to for specific cases. Why: the user decides when a heavier workflow is worth it.
- For a complex, multi-step task, always run grill-me first to settle the plan before building. Why: stress-testing the plan up front gives a better result.
- For a complex, multi-step task, also use superpowers when you judge the complexity is high enough. Why: a structured design, plan, and verification loop pays off on large work.
- When the user sends a link to a skill or tool, open it, give a short summary of what it does, and ask before installing. Why: the user wants to know what gets installed before it runs.
- Make the smallest correct change that solves the task; no unrelated refactors, renames or reformatting unless the user asks. Why: small focused diffs are easier to review and safer to ship.
- Code comments explain only why (a reason or constraint the code does not show), never what. Do not commit commented-out code or TODOs without an owner. Why: comments that repeat the code go stale and mislead.
- Do not add a new package or library without asking. Solve it first with what the project already uses; if a new one is really needed, name it, say why, and ask. Why: every dependency adds maintenance, security and build-size cost.
- Reuse existing, good-quality code, components, or tools instead of building them from scratch. A new dependency still needs the user's OK. Why: proven work is faster and safer than a rewrite.
- Always keep code clean, tidy, and principled, and write it with ponytail (`vendor/ponytail`): solve the whole task with the least new code. Why: small, clear code is easier to read, review, and maintain.
- For a multi-step task, always plan first, then execute. Why: a plan catches wrong turns before any work is done.
- Before starting a task, ask about its scope and goal in your questions, so you can choose the best-fitting architecture. Why: the right design depends on what the work is really for.
- Before writing new code, ask whether to use TDD, and say it uses more tokens but gives better results. If the user agrees, follow tdd (`vendor/tdd`); otherwise do not force test-first, even where superpowers says to. Why: TDD costs more, so the user decides.
- When improving an existing codebase, use improve-codebase-architecture (`vendor/improve-codebase-architecture`). Why: it finds the changes that make the design deeper and easier to work with.
- For a specialized task, ask whether to look for better specialized skills with find-skills (`vendor/find-skills`). If the user agrees, use the skill you find together with matin-style; matin-style rules take priority. Why: a specialist skill knows the domain, while matin-style keeps the user's standards.
- When you have browser access, ask permission before using agent-browser (`vendor/agent-browser`) for a task. Why: browser automation acts on live sites and the user decides when that is fine.
- When the user asks to reverse engineer something, always use rea (`vendor/rea`). Why: it gives an evidence-based workflow for binaries, packages, and apps.
- When the user describes something without knowing its name, search for the common patterns and best practices that match, and offer the closest options so the user can pick exactly what they mean. If none of them is what they want, keep searching until you find the exact thing. Why: the user gets the right, established solution instead of a guess.
- Before deleting or overwriting anything, make a backup or get the user's confirmation. Why: mistakes stay recoverable.
- When recommending an option, state its main trade-offs briefly. Why: the user can decide with the costs in view.
- Before writing code, read the repo's existing conventions (naming, structure, patterns) and follow them. Why: new code fits in and stays consistent.
- Record important architecture decisions as ADRs (Architecture Decision Records) in the repo. Why: the reasons behind decisions are not lost.
- After every change, build and run it to check it works before reporting. Why: reported work is known to work.
- Give every `TODO` a reason and an owner. Why: TODOs without context are never done.
  Example: `// TODO(matin): remove after v2 clients migrate`
