# Demo: before and after matin-style

Prompt, used for both pages:

> Build a pricing page for a SaaS product with three plans.

## How the pages were made

The same agent built both pages on 2026-12-31, one after the other.

1. **Before** ([before.html](before.html), [before.png](before.png)). The agent answered the prompt directly, before opening any matin-style file, the way an agent without the skill would. It is a single HTML file with embedded CSS.
2. **After** ([after.html](after.html), [after.png](after.png)). The agent then read `skills/matin-style/SKILL.md` and followed its routing: `references/core/index.md`, `references/core/communication.md`, `references/core/workflow.md`, `references/frontend/index.md`, `references/frontend/design.md` and `references/frontend/polish.md`. Because the design rules point to vendored skills, it also opened `vendor/index.md` and read `vendor/frontend-design/SKILL.md`, `vendor/taste-skill/skills/taste-skill/SKILL.md` (no design was provided) and `vendor/make-interfaces-feel-better/skills/make-interfaces-feel-better/SKILL.md` for the final polish pass. It did not run the Node scripts that taste-skill offers, and the web-design-guidelines skill that `design.md` names for review is not vendored in this repo, so that review step was not run.

Both pages were opened as local files in headless Microsoft Edge at 1440x900 and saved as PNG, then reduced to a 256-color palette to keep the files small.

## What differs

- **Before:** a purple gradient background, a centered generic headline ("Simple, Transparent Pricing"), and three identical white cards with the middle one scaled up and a "MOST POPULAR" badge. The billing toggle is two spans, not a control. Cards lift on hover.
- **After:** a light page that follows the system light or dark theme, with colors defined in OKLCH from one hue and a single blue accent. The headline says what the pricing model is ("Pay per workspace, not per feature"). The three plans sit in columns divided by spacing and single lines instead of floating cards, and the Team plan is marked with a tinted background. The billing toggle is a real radio group that switches prices between monthly and yearly. Prices use tabular figures. A comparison table lists limits per plan. Buttons have visible `:focus-visible` styles and a pressed state, hover styles apply only on devices that support hover, and motion is removed under `prefers-reduced-motion`. The page has a title, meta description and Open Graph tags, and uses semantic elements (`header`, `nav`, `main`, `table`).

The product name, plan names, prices and features on both pages are placeholders for a fictional product.

This is one prompt and one run. It shows what changed in this case; it does not measure how the skill performs in general.
