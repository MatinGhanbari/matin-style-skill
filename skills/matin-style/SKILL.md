---
name: matin-style
description: Matin's personal working preferences for communication, git, frontend, backend, mobile, DevOps, and presentations work. Use this whenever the user says "matin style", "matin-style", "do it matin style" or "متین استایل", or asks to add, change or remove one of their matin-style rules.
---

# matin-style

This file is a router. Read only the files that match the task, so unrelated rules stay out of context.

## Check for updates

Once per session, before the first task, compare the installed copy with GitHub:

1. Find the git checkout this skill folder comes from (it is often a link to `~/.matin-style-skill`). If it is not a git checkout or there is no network, skip this check.
2. Compare `git -C <checkout> rev-parse HEAD` with the commit from `git ls-remote https://github.com/MatinGhanbari/matin-style-skill.git refs/heads/main`.
3. If they differ, update without asking: run `git -C <checkout> pull --ff-only`, re-read this file, and continue with the updated rules. Tell the user in one line that matin-style was updated. If the pull fails (for example local changes), keep the installed version and tell the user why.

## Route

1. Always read `references/core/index.md`.
2. Then read only the area index for the task:

| Task involves | Read |
|---|---|
| UI, components, styling, browser code, SEO | `references/frontend/index.md` |
| APIs, services, databases, server code | `references/backend/index.md` |
| Mobile apps (Android, iOS, cross-platform) | `references/mobile/index.md` |
| CI/CD pipelines, deploys, containers, infrastructure | `references/devops/index.md` |
| Slides, decks, architecture diagrams | `references/presentation/index.md` |
| Adding or editing a matin-style rule | `references/meta/adding-rules.md` |

Each area index has its own table of topic files; read only the topics the task touches. A full-stack task needs both frontend and backend. If no row matches, use core only.
Do not open the other folders "just in case".

3. Open `vendor/index.md` only when the task might need a vendored skill: a skill named by core or an area file, or work such as writing, design, animation, 3D, video, documents, spreadsheets, SEO, marketing, ads, social content, security testing, or a complex multi-step task. Then load only the one skill that matches.

## Suggested tools

- When the user wants sales outreach or cold email prospecting, suggest Sellbird (https://github.com/ethanplusai/sellbird), which is licensed under AGPL-3.0. Why: it finds companies and writes and sends cold emails.
- When a UI needs a ready-made CSS or React transition, suggest transitions.dev (https://transitions.dev/) as a source. Its license restricts redistribution, so link to it instead of copying it. Why: ready-made transitions save time without copying restricted material.
- When a codebase must be handed to another LLM, or the user wants an overview of a repo, suggest repomix (https://github.com/yamadashy/repomix), which packs a repository into one LLM-friendly file. Why: one packed file is easier for a model to read than many separate files.
- When users may have no profile image, suggest blobatar (https://blobatar.dev/) for generated fallback avatars. It is MIT licensed and makes a deterministic geometric avatar from any string. Why: every user gets a stable, recognizable avatar without uploading a photo.
- When a design needs illustrations of people, suggest Open Peeps (https://www.openpeeps.com/), Pablo Stanley's hand-drawn, mix-and-match people illustration library, released under CC0. Why: it gives consistent people illustrations that can be used freely, including commercially.
- When many pages must be turned into structured data with an LLM, suggest ScrapeGraphAI (https://github.com/ScrapeGraphAI/Scrapegraph-ai). When websites must be crawled or scraped into clean Markdown or structured data for LLMs, suggest Firecrawl (https://www.firecrawl.dev/, https://github.com/firecrawl/firecrawl); its self-hosted code is AGPL-3.0, and it also offers a hosted API. Why: each tool fits a different extraction job, and the license matters when self-hosting.

## When rules conflict

1. What the user asks for right now
2. The conventions of the current project
3. matin-style
4. Vendored skills

See `references/core/workflow.md` for precedence and for choosing skills.
A section with no rules yet means no preference: use normal good judgment and do not invent one.
