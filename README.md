<p align="center">
  <img src="https://matinghanbari.github.io/favicon.png" alt="matin-style logo" width="120">
</p>

# Matin Style

> "Do it matin style."

[![Check](https://github.com/MatinGhanbari/matin-style-skill/actions/workflows/check.yml/badge.svg)](https://github.com/MatinGhanbari/matin-style-skill/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

My personal engineering preferences as an [Agent Skill](https://agentskills.io), so I stop explaining them to every AI.
The agent reads a small router and loads only the rules relevant to the task.

## Install

The easiest way: paste [this prompt](INSTALL_PROMPT.md) into your coding agent and let it install the skill itself.

Or with one command:

```bash
npx skills add MatinGhanbari/matin-style-skill
```

Per-agent commands (Claude Code, Cursor, Codex), Windows, updating and uninstalling: see [INSTALL.md](INSTALL.md).

## Use

- "Build this page, matin style."
- "Add to matin style: ..."

The agent always reads the core rules, then only the frontend, backend, DevOps, or presentation rules the task needs. Routes to vendored skills live in [vendor/index.md](skills/matin-style/vendor/index.md), which is opened only when a task might need one.

## What's inside

| Domain | Covers |
|---|---|
| [Core](skills/matin-style/references/core/index.md) | Communication, Git, testing, security, workflow |
| [Frontend](skills/matin-style/references/frontend/index.md) | UI, components, accessibility; [design](skills/matin-style/references/frontend/design.md), [performance](skills/matin-style/references/frontend/performance.md), [polish](skills/matin-style/references/frontend/polish.md) |
| [Backend](skills/matin-style/references/backend/index.md) | Services, logging, config; [APIs](skills/matin-style/references/backend/api.md), [databases](skills/matin-style/references/backend/database.md), [.NET](skills/matin-style/references/backend/dotnet.md) |
| [Mobile](skills/matin-style/references/mobile/index.md) | Native and cross-platform apps |
| [DevOps](skills/matin-style/references/devops/index.md) | CI/CD, deploys, containers, infrastructure |
| [Presentation](skills/matin-style/references/presentation/index.md) | Slides, PDF reveal decks, architecture diagrams |

## Third-party skills

Each folder in `vendor/` contains the upstream text, its license, and an `UPSTREAM.md` file recording the source commit and any files that were not copied.

| Skill | Upstream | Pinned commit | License | Used for |
|---|---|---|---|---|
| grill-me | [mattpocock/skills](https://github.com/mattpocock/skills) | [558baad](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | [MIT](skills/matin-style/vendor/grill-me/LICENSE) | Interviewing the user to settle the plan before a complex, multi-step task |
| superpowers | [obra/superpowers](https://github.com/obra/superpowers) | [522986d](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | [MIT](skills/matin-style/vendor/superpowers/LICENSE) | Complex, multi-step tasks that the agent judges highly complex |
| ponytail | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | [c018488](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) | [MIT](skills/matin-style/vendor/ponytail/LICENSE) | Writing clean, minimal code on every coding task |
| persian-writing | [ali2000hos/persian-writing](https://github.com/ali2000hos/persian-writing) | v2.1.1 | [MIT](skills/matin-style/vendor/persian-writing/LICENSE) | Written Persian deliverables |
| tdd | [mattpocock/skills](https://github.com/mattpocock/skills) | [558baad](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | [MIT](skills/matin-style/vendor/tdd/LICENSE) | Test-first development, when the user agrees |
| improve-codebase-architecture | [mattpocock/skills](https://github.com/mattpocock/skills) | [558baad](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | [MIT](skills/matin-style/vendor/improve-codebase-architecture/LICENSE) | Improving an existing codebase |
| codebase-design | [mattpocock/skills](https://github.com/mattpocock/skills) | [558baad](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | [MIT](skills/matin-style/vendor/codebase-design/LICENSE) | Needed by tdd and improve-codebase-architecture |
| domain-modeling | [mattpocock/skills](https://github.com/mattpocock/skills) | [558baad](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | [MIT](skills/matin-style/vendor/domain-modeling/LICENSE) | Needed by improve-codebase-architecture |
| find-skills | [vercel-labs/skills](https://github.com/vercel-labs/skills) | [d39719a](https://github.com/vercel-labs/skills/tree/d39719a60cc463f507bec94c362b15b2bdd08a4e) | [MIT](skills/matin-style/vendor/find-skills/LICENSE) | Finding specialist skills, when the user agrees |
| agent-browser | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | [e8d8cd2](https://github.com/vercel-labs/agent-browser/tree/e8d8cd2531f4b945c2d442b23cdadad7f80d3b80) | [Apache-2.0](skills/matin-style/vendor/agent-browser/LICENSE) | Browser automation, when the user agrees |
| frontend-design | [anthropics/skills](https://github.com/anthropics/skills) | [719bc4d](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) | [Apache-2.0](skills/matin-style/vendor/frontend-design/LICENSE) | All frontend work |
| vercel-react-best-practices | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | [18e8440](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97) | [MIT](skills/matin-style/vendor/vercel-react-best-practices/LICENSE) | React and Next.js code |
| rea | [morluto/rea](https://github.com/morluto/rea) | [ec47190](https://github.com/morluto/rea/tree/ec47190da03da0f7022cb23c2f8bcf3c95c120a9) | [MIT](skills/matin-style/vendor/rea/LICENSE) | Reverse engineering (needs the REA tool) |
| brag | [latent-spaces/brag](https://github.com/latent-spaces/brag) | [51a7c5a](https://github.com/latent-spaces/brag/tree/51a7c5adb8d8dbd766882b12aa35dd167dfa358f) | [MIT](skills/matin-style/vendor/brag/LICENSE) | Short promotional videos |
| taste-skill | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | [033b4aa](https://github.com/Leonxlnx/taste-skill/tree/033b4aa63209158a6a8dd90c8a20bc2e782efbca) | [MIT](skills/matin-style/vendor/taste-skill/LICENSE) | Frontend work when no design is provided |
| threejs-skills | [cloudai-x/threejs-skills](https://github.com/cloudai-x/threejs-skills) | [9dd1234](https://github.com/cloudai-x/threejs-skills/tree/9dd1234d3a3bbc23be6d0d46bce63c2962b940c6) | [MIT](skills/matin-style/vendor/threejs-skills/LICENSE) | 3D web with three.js and React Three Fiber |
| gsap-skills | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | [aed9cfd](https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760) | [MIT](skills/matin-style/vendor/gsap-skills/LICENSE) | Timeline, scroll-driven, and complex animation |
| design-dna | [zanwei/design-dna](https://github.com/zanwei/design-dna) | [593e39b](https://github.com/zanwei/design-dna/tree/593e39bc9e3652734653bd75544a333d7d43615e) | [MIT](skills/matin-style/vendor/design-dna/LICENSE) | Matching reference sites, images, or screenshots |
| motion-design | [lottiefiles/motion-design-skill](https://github.com/lottiefiles/motion-design-skill) | [d77a9fc](https://github.com/lottiefiles/motion-design-skill/tree/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb) | [MIT](skills/matin-style/vendor/motion-design/LICENSE) | Timing, easing, and choreography for all motion |
| genjutsu | [athevon/genjutsu](https://github.com/athevon/genjutsu) | [f42b9ab](https://github.com/athevon/genjutsu/tree/f42b9ab8bfe094df825a4c2d11def049ee9cd8a6) | [MIT](skills/matin-style/vendor/genjutsu/LICENSE) | Whole-site builds and full redesigns, after asking |
| cinetic | [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | [07e41b2](https://github.com/Leonxlnx/cinetic/tree/07e41b240ad41e3831732b2257e491882b6c4ef3) | [MIT](skills/matin-style/vendor/cinetic/LICENSE) | Product films, feature demos, explainers |
| strix | [usestrix/strix](https://github.com/usestrix/strix) | [0477eb6](https://github.com/usestrix/strix/tree/0477eb6ddb73f99919953f5784063da18a910fef) | [Apache-2.0](skills/matin-style/vendor/strix/LICENSE) | Security testing (needs the Strix CLI) |
| glisse | [0kzh/glisse](https://github.com/0kzh/glisse) | [d0626ab](https://github.com/0kzh/glisse/tree/d0626ab113fadefb6929ab5d9c21221aa0aa6540) | [MIT](skills/matin-style/vendor/glisse/LICENSE) | Glass and Liquid Glass UI |
| claude-seo | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | [63e1a59](https://github.com/AgriciDaniel/claude-seo/tree/63e1a5905c709e2149f0143d6c29b67892baa140) | [MIT](skills/matin-style/vendor/claude-seo/LICENSE) | SEO audits and SEO work |
| make-interfaces-feel-better | [jakubkrehel/make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) | [120bddc](https://github.com/jakubkrehel/make-interfaces-feel-better/tree/120bddc4ccd092115d1d1db3df43f89b5b274f2c) | [MIT](skills/matin-style/vendor/make-interfaces-feel-better/LICENSE) | Final UI polish reviews |
| docx | [anthropics/skills](https://github.com/anthropics/skills) | [719bc4d](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) | [Apache-2.0](skills/matin-style/vendor/docx/LICENSE) | Word documents (.docx, .dotx) |
| pdf | [anthropics/skills](https://github.com/anthropics/skills) | [719bc4d](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) | [Apache-2.0](skills/matin-style/vendor/pdf/LICENSE) | PDF files |
| pptx | [anthropics/skills](https://github.com/anthropics/skills) | [719bc4d](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) | [Apache-2.0](skills/matin-style/vendor/pptx/LICENSE) | PowerPoint files (.pptx) |
| xlsx | [anthropics/skills](https://github.com/anthropics/skills) | [719bc4d](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) | [Apache-2.0](skills/matin-style/vendor/xlsx/LICENSE) | Excel spreadsheets (.xlsx) |
| mcp-builder | [anthropics/skills](https://github.com/anthropics/skills) | [719bc4d](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) | [Apache-2.0](skills/matin-style/vendor/mcp-builder/LICENSE) | Building MCP servers |
| marketingskills | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | [47035bb](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234) | [MIT](skills/matin-style/vendor/marketingskills/LICENSE) | Copywriting, CRO, ads, launches, social marketing, onboarding, pricing |
| claude-ads | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | [c2b4bd3](https://github.com/AgriciDaniel/claude-ads/tree/c2b4bd3f2194a4d8de8b9f015d9806b0cb71f9e8) | [MIT](skills/matin-style/vendor/claude-ads/LICENSE) | Paid ads audits and analysis |
| social-media-skills | [charlie947/social-media-skills](https://github.com/charlie947/social-media-skills) | [069809d](https://github.com/charlie947/social-media-skills/tree/069809d9f43c5062218085a76e01a68ca1803536) | [MIT](skills/matin-style/vendor/social-media-skills/LICENSE) | Social media content and strategy |
| humanizer | [blader/humanizer](https://github.com/blader/humanizer) | [4440bf2](https://github.com/blader/humanizer/tree/4440bf266fc1958ed52729e830c0c9139f6dbfc3) | [MIT](skills/matin-style/vendor/humanizer/LICENSE) | Humanizing an existing English draft, only when asked |
| caveman | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | [95227c7](https://github.com/JuliusBrussee/caveman/tree/95227c7c981aa64e97c2398cb3d704e2612fe4b7) | [Apache-2.0](skills/matin-style/vendor/caveman/LICENSE) | Terse, token-saving output, only when explicitly asked |
| hyperframes | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | [55c9292](https://github.com/heygen-com/hyperframes/tree/55c9292a833dfe36bfc8c906b252c5450185b479) | [Apache-2.0](skills/matin-style/vendor/hyperframes/LICENSE) | Video editing and HTML-based video compositions |
| retro | [mattpocock/skills](https://github.com/mattpocock/skills) | [558baad](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | [MIT](skills/matin-style/vendor/retro/LICENSE) | Retrospective at the end of a task, only when the user agrees |
| writing-for-agents | [mattpocock/skills](https://github.com/mattpocock/skills) | [558baad](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | [MIT](skills/matin-style/vendor/writing-for-agents/LICENSE) | Needed by retro |
| [no-ai-tells](skills/matin-style/vendor/no-ai-tells/SKILL.md) | [MatinGhanbari/no-ai-tells-skill](https://github.com/MatinGhanbari/no-ai-tells-skill) | v1.0.0 | [MIT](skills/matin-style/vendor/no-ai-tells/LICENSE) | Removing AI tells from text, slides, and commits |

[Remotion skills](https://github.com/remotion-dev/skills) are linked, not copied, because their [license](https://www.remotion.dev/docs/license/pricing) is restrictive.

Heavy assets such as images, fonts, videos, and audio were not copied; get them from the upstream repository if needed.

## Make it yours

Fork it, rename the folder and the `name` field in `SKILL.md`, and replace the files in `references/`.
To add a rule, follow [adding-rules.md](skills/matin-style/references/meta/adding-rules.md) and run `python scripts/check.py`. A monthly [Upstream workflow](.github/workflows/upstream.yml) reports vendored skills that are behind their upstream repository.

## License

[MIT](LICENSE). Vendored skills keep their own licenses; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
