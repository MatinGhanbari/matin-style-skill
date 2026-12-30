---
name: matin-style
description: Matin's personal working preferences for communication, git, frontend and backend work. Use this whenever the user says "matin style", "matin-style", "do it matin style" or "متین استایل", or asks to add, change or remove one of their matin-style rules.
---

# matin-style

This file is a router. Read only the files that match the task, so unrelated rules stay out of context.

## Route

1. Always read `references/core/index.md`.
2. Then read only what the task needs:

| Task involves | Read |
|---|---|
| UI, components, styling, browser code | `references/frontend/index.md` |
| APIs, services, databases, server code | `references/backend/index.md` |
| CI/CD pipelines, deploys, containers, infrastructure | `references/devops/index.md` |
| Adding or editing a matin-style rule | `references/meta/adding-rules.md` |

A full-stack task needs both frontend and backend. If no row matches, use core only.
Do not open the other folders "just in case".

## When rules conflict

1. What the user asks for right now
2. The conventions of the current project
3. matin-style

A section with no rules yet means no preference: use normal good judgment and do not invent one.
