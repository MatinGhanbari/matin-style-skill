# Vendored skills

Text copies of public skills live in `vendor/`, each with its upstream LICENSE and an UPSTREAM file naming the source commit. Heavy assets were not copied; fetch them from upstream if needed.
Open this file only when `SKILL.md` says the task might need a vendored skill, and load only the skill that matches. Paths are relative to the skill folder.

## Defaults

Load the fewest skills needed, by default one per concern. When skills overlap, start with the default:

- Writing and AI tells: no-ai-tells. Use humanizer only when the user asks to humanize an existing English draft.
- UI design: matin-style frontend rules first, then frontend-design. Use taste-skill when no design file or Figma is provided, design-dna when the user gives reference sites, images, or screenshots, and genjutsu only for a whole-site build or full redesign, after the user agrees (ui-ux-pro-max is reached through genjutsu).
- Motion: motion-design before any animation, transition, or micro-interaction. Then pick the tool in this order: CSS, the View Transitions API for page transitions, Motion for React or Vue when CSS is not enough, and GSAP for timelines, scroll-driven effects, or complex sequences.
- Final UI polish review: make-interfaces-feel-better, with `references/frontend/polish.md`.
- SEO: claude-seo. Marketing: marketingskills. Paid ads audits: claude-ads. Social media content: social-media-skills.
- Code: ponytail when writing or changing code.

## Design and UI

| Skill | Use for | Path |
|---|---|---|
| frontend-design | All frontend work | `vendor/frontend-design/SKILL.md` |
| taste-skill | Frontend work with no design provided | `vendor/taste-skill/skills/taste-skill/SKILL.md` |
| design-dna | The user gives reference sites, images, or screenshots to match | `vendor/design-dna/SKILL.md` |
| genjutsu | Building a whole site from scratch or a full redesign, after the user agrees | `vendor/genjutsu/skills/bunshin/SKILL.md` |
| glisse | Glass UI: glassmorphism, frosted glass, or Liquid Glass | `vendor/glisse/skills/glisse/SKILL.md` |
| make-interfaces-feel-better | Final UI polish reviews (details that make an interface feel better) | `vendor/make-interfaces-feel-better/skills/make-interfaces-feel-better/SKILL.md` |
| threejs-skills | 3D web: three.js, React Three Fiber, WebGL or WebGPU scenes; read the README to pick topics, then only the matching skill | `vendor/threejs-skills/README.md` |
| brag | Short promotional videos | `vendor/brag/skills/brag/SKILL.md` |
| cinetic | Product films, feature demos, and explainer videos | `vendor/cinetic/skills/cinetic-studio/SKILL.md` |

## Motion

| Skill | Use for | Path |
|---|---|---|
| motion-design | Before writing any animation, transition, or micro-interaction | `vendor/motion-design/skills/motion-design/SKILL.md` |
| gsap-skills | Animation that needs timelines, scroll-driven effects, or complex sequences CSS cannot do; start with gsap-core, then only the matching topic | `vendor/gsap-skills/skills/gsap-core/SKILL.md` |

## Frontend frameworks

| Skill | Use for | Path |
|---|---|---|
| vercel-react-best-practices | React or Next.js code | `vendor/vercel-react-best-practices/SKILL.md` |

## Backend and architecture

| Skill | Use for | Path |
|---|---|---|
| improve-codebase-architecture | Improving an existing codebase | `vendor/improve-codebase-architecture/SKILL.md` |
| codebase-design | Supporting skill needed by tdd and improve-codebase-architecture; not loaded on its own | `vendor/codebase-design/SKILL.md` |
| domain-modeling | Supporting skill needed by improve-codebase-architecture; not loaded on its own | `vendor/domain-modeling/SKILL.md` |
| mcp-builder | Building an MCP server | `vendor/mcp-builder/skills/mcp-builder/SKILL.md` |

## Testing and security

| Skill | Use for | Path |
|---|---|---|
| tdd | Asking about TDD before new code; test-first when the user agrees | `vendor/tdd/SKILL.md` |
| strix | Security testing or pentesting the user's own app, API, or code (suggest Strix first); then only the matching skill in this folder | `vendor/strix/skills/` |
| rea | Reverse engineering, when the user asks | `vendor/rea/SKILL.md` |

## Writing and content

| Skill | Use for | Path |
|---|---|---|
| no-ai-tells | Writing or editing text, slides, or commit messages | `vendor/no-ai-tells/SKILL.md` |
| persian-writing | Written Persian deliverables (not chat replies) | `vendor/persian-writing/SKILL.md` |
| humanizer | Humanizing an existing English draft, only when the user asks (no-ai-tells stays the default) | `vendor/humanizer/skills/humanizer/SKILL.md` |
| caveman | Terse, token-saving output, only when the user explicitly asks; never by default | `vendor/caveman/skills/caveman/SKILL.md` |

## Marketing and SEO

| Skill | Use for | Path |
|---|---|---|
| claude-seo | SEO audits and SEO work (technical SEO, Core Web Vitals, schema, GEO, local, ecommerce, hreflang); start with the hub, then only the matching topic | `vendor/claude-seo/skills/seo/SKILL.md` |
| marketingskills | Marketing copywriting, CRO for pages and forms, paid ad campaigns and ad creative, launches, social media marketing plans, onboarding, pricing; open only the matching skill in this folder | `vendor/marketingskills/skills/` |
| claude-ads | Paid ads audits and analysis; start with the hub, then only the matching topic | `vendor/claude-ads/plugins/paid-ads/skills/ads/SKILL.md` |
| social-media-skills | Social media content and strategy; open only the matching skill in this folder | `vendor/social-media-skills/skills/` |

## Documents

| Skill | Use for | Path |
|---|---|---|
| docx | Word documents (.docx, .dotx) | `vendor/docx/skills/docx/SKILL.md` |
| pdf | PDF files | `vendor/pdf/skills/pdf/SKILL.md` |
| pptx | PowerPoint files (.pptx) | `vendor/pptx/skills/pptx/SKILL.md` |
| xlsx | Excel spreadsheets (.xlsx) | `vendor/xlsx/skills/xlsx/SKILL.md` |

## Workflow and meta

| Skill | Use for | Path |
|---|---|---|
| grill-me | Complex, multi-step tasks: interview to settle the plan (delegates to grilling) | `vendor/grill-me/skills/productivity/grill-me/SKILL.md` |
| superpowers | Complex, multi-step tasks, when complexity is high | `vendor/superpowers/skills/using-superpowers/SKILL.md` |
| ponytail | Writing or changing any code | `vendor/ponytail/skills/ponytail/SKILL.md` |
| find-skills | Specialized tasks: finding a specialist skill, after the user agrees | `vendor/find-skills/SKILL.md` |
| agent-browser | Browser work, after the user agrees | `vendor/agent-browser/SKILL.md` |
