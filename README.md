<p align="center">
  <img src="https://matinghanbari.github.io/favicon.png" alt="matin-style logo" width="120">
</p>

# Matin Style

> "Do it matin style." · [فارسی](README.fa.md)

[![Check](https://github.com/MatinGhanbari/matin-style-skill/actions/workflows/check.yml/badge.svg)](https://github.com/MatinGhanbari/matin-style-skill/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

matin-style is an [Agent Skill](https://agentskills.io) that gives a coding agent 286 engineering rules across 6 areas and 39 vendored third-party skills. The agent starts from a small router and loads only the files a task needs, so the rest stays out of its context.

## Install

Paste [this prompt](INSTALL_PROMPT.md) into your coding agent and let it install the skill itself, or run:

```bash
npx skills add MatinGhanbari/matin-style-skill
```

Per-agent commands (Claude Code, Cursor, Codex), Windows, updating and uninstalling: see [INSTALL.md](INSTALL.md).

## Why this

- **Loads only what the task needs.** [SKILL.md](skills/matin-style/SKILL.md) routes to the core rules, then to the matching area index and topic files. Vendored skills open only when the task calls for one.
- **Checked by CI.** Every push runs [`scripts/check.py`](scripts/check.py), which checks links, reachability of every reference file, the 100-line limit on matin-style's own files, and that every vendored skill has a license and an `UPSTREAM.md`. It also runs [routing tests](scripts/check_routing.py) that follow sample tasks from `SKILL.md` to the files they should load.
- **Pinned and licensed.** Each vendored skill keeps its upstream license and records its source commit or version in `UPSTREAM.md`. See [SKILLS.md](SKILLS.md).
- **Watched for updates.** A monthly [Upstream workflow](.github/workflows/upstream.yml) compares each vendored skill with its upstream repository and reports the ones that are behind.
- **MIT licensed.** Vendored skills keep their own licenses; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Before and after

The same agent built the same prompt, "Build a pricing page for a SaaS product with three plans.", twice: first without matin-style, then after reading `SKILL.md` and following its routes.

<table>
  <tr>
    <th>Without matin-style</th>
    <th>With matin-style</th>
  </tr>
  <tr>
    <td><img src="docs/demo/before.png" alt="Pricing page built without matin-style" width="480"></td>
    <td><img src="docs/demo/after.png" alt="Pricing page built with matin-style" width="480"></td>
  </tr>
</table>

This is one prompt and one run, not a benchmark. [docs/demo/prompt.md](docs/demo/prompt.md) describes how both pages were made and links to their HTML.

## What's inside

| Domain | Covers |
|---|---|
| [Core](skills/matin-style/references/core/index.md) | Communication, Git, testing, security, workflow |
| [Frontend](skills/matin-style/references/frontend/index.md) | UI, components, accessibility; [design](skills/matin-style/references/frontend/design.md), [performance](skills/matin-style/references/frontend/performance.md), [polish](skills/matin-style/references/frontend/polish.md) |
| [Backend](skills/matin-style/references/backend/index.md) | Services, logging, config; [APIs](skills/matin-style/references/backend/api.md), [databases](skills/matin-style/references/backend/database.md), [.NET](skills/matin-style/references/backend/dotnet.md) |
| [Mobile](skills/matin-style/references/mobile/index.md) | Native and cross-platform apps |
| [DevOps](skills/matin-style/references/devops/index.md) | CI/CD, deploys, containers, infrastructure |
| [Presentation](skills/matin-style/references/presentation/index.md) | Slides, PDF reveal decks, architecture diagrams |

### Third-party skills

39 skills are copied into `vendor/`, and the Remotion skills are linked but not copied. The full table, with upstream repositories, pinned commits and licenses, is in [SKILLS.md](SKILLS.md).

| Area | Count | Skills |
|---|---|---|
| Design and UI | 7 | frontend-design, taste-skill, design-dna, genjutsu, glisse, make-interfaces-feel-better, threejs-skills |
| Motion | 2 | motion-design, gsap-skills |
| Frontend frameworks | 1 | vercel-react-best-practices |
| Video | 3 | hyperframes, cinetic, brag (plus Remotion, linked only) |
| Backend and architecture | 4 | improve-codebase-architecture, codebase-design, domain-modeling, mcp-builder |
| Testing and security | 3 | tdd, strix, rea |
| Writing and content | 4 | no-ai-tells, persian-writing, humanizer, caveman |
| Marketing and SEO | 4 | claude-seo, marketingskills, claude-ads, social-media-skills |
| Documents | 4 | docx, pdf, pptx, xlsx |
| Workflow and meta | 7 | grill-me, superpowers, ponytail, find-skills, agent-browser, retro, writing-for-agents |

## Use

- "Build this page, matin style."
- "Add to matin style: ..."

## Make it yours

Fork it, rename the folder and the `name` field in `SKILL.md`, and replace the files in `references/`.
To add a rule, follow [adding-rules.md](skills/matin-style/references/meta/adding-rules.md) and run `python scripts/check.py`.

## License

[MIT](LICENSE). Vendored skills keep their own licenses; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
