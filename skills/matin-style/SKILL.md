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
2. Then read only what the task needs:

| Task involves | Read |
|---|---|
| UI, components, styling, browser code | `references/frontend/index.md` |
| APIs, services, databases, server code | `references/backend/index.md` |
| Mobile apps (Android, iOS, cross-platform) | `references/mobile/index.md` |
| CI/CD pipelines, deploys, containers, infrastructure | `references/devops/index.md` |
| Slides, decks, architecture diagrams | `references/presentation/index.md` |
| Adding or editing a matin-style rule | `references/meta/adding-rules.md` |

Each area `index.md` has its own table of topic files; read only the topics the task touches. A full-stack task needs both frontend and backend. If no row matches, use core only.
Do not open the other folders "just in case".

## Vendored skills

Text copies of public skills live in `vendor/`, each with its upstream LICENSE and an UPSTREAM file naming the source commit. Heavy assets were not copied; fetch them from upstream if needed.

| Use for | Read |
|---|---|
| Complex, multi-step tasks: interview to settle the plan | `vendor/grill-me/skills/productivity/grill-me/SKILL.md` (delegates to `grilling`) |
| Complex, multi-step tasks, when complexity is high | `vendor/superpowers/skills/using-superpowers/SKILL.md` |
| Writing or changing any code |  `vendor/ponytail/skills/ponytail/SKILL.md` |
| Writing or editing text, slides, or commit messages | `vendor/no-ai-tells/SKILL.md` |
| Written Persian deliverables (not chat replies) | `vendor/persian-writing/SKILL.md` |
| Asking about TDD before new code; test-first when the user agrees | `vendor/tdd/SKILL.md` |
| Improving an existing codebase | `vendor/improve-codebase-architecture/SKILL.md` |
| Specialized tasks: finding a specialist skill, after the user agrees | `vendor/find-skills/SKILL.md` |
| Browser work, after the user agrees | `vendor/agent-browser/SKILL.md` |
| Reverse engineering | `vendor/rea/SKILL.md` |
| All frontend work | `vendor/frontend-design/SKILL.md` |
| React or Next.js code | `vendor/vercel-react-best-practices/SKILL.md` |
| Short promotional videos | `vendor/brag/skills/brag/SKILL.md` |
| Product films, feature demos, and explainer videos | `vendor/cinetic/skills/cinetic-studio/SKILL.md` |
| Security testing or pentesting the user's own app, API, or code (suggest Strix first) | `vendor/strix/skills/<matching-skill>/SKILL.md` |
| Frontend work with no design provided | `vendor/taste-skill/skills/taste-skill/SKILL.md` |
| 3D web: three.js, React Three Fiber, WebGL or WebGPU scenes | `vendor/threejs-skills/README.md` to pick topics, then only the matching `vendor/threejs-skills/skills/threejs-<topic>/SKILL.md` |
| Glass UI: glassmorphism, frosted glass, or Liquid Glass | `vendor/glisse/skills/glisse/SKILL.md` |
| SEO audits and SEO work (technical SEO, Core Web Vitals, schema, GEO, local, ecommerce, hreflang) | `vendor/claude-seo/skills/seo/SKILL.md` (hub), then only the matching `vendor/claude-seo/skills/seo-<topic>/SKILL.md` |
| Before writing any animation, transition, or micro-interaction | `vendor/motion-design/skills/motion-design/SKILL.md` |
| Animation that needs timelines, scroll-driven effects, or complex sequences CSS cannot do | `vendor/gsap-skills/skills/gsap-core/SKILL.md`, then only the matching `vendor/gsap-skills/skills/gsap-<topic>/SKILL.md` |
| The user gives reference sites, images, or screenshots to match | `vendor/design-dna/SKILL.md` |
| Building a whole site from scratch or a full redesign, after the user agrees | `vendor/genjutsu/skills/bunshin/SKILL.md` |

Where a vendored skill conflicts with matin-style, matin-style wins. For example: ask one question at a time, never push or deploy without OK, and never rebase or force push.

## Suggested tools

- When the user wants sales outreach or cold email prospecting, suggest Sellbird (https://github.com/ethanplusai/sellbird), which is licensed under AGPL-3.0. Why: it finds companies and writes and sends cold emails.

## When rules conflict

1. What the user asks for right now
2. The conventions of the current project
3. matin-style

A section with no rules yet means no preference: use normal good judgment and do not invent one.
