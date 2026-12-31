# Frontend

Read this file for any frontend task, then only the topic files the task needs.

| Task involves | Read |
|---|---|
| Visual design, styling, animation, icons, themes, component libraries | `design.md` |
| Page speed, assets, loading, large lists | `performance.md` |
| Final UI polish: surfaces, truncation, icons, interaction feedback, loading details, motion details | `polish.md` |
| SEO audits and SEO work (technical SEO, Core Web Vitals, schema, GEO, local, ecommerce, hreflang) | `../../vendor/claude-seo/skills/seo/SKILL.md` |
| A vendored skill for design, animation, 3D, glass, video, or UI polish | `../../vendor/index.md` |

## All frontends

- Never hand-edit or hand-commit generated build output (minified `.min.js`, bundles, `dist`); only the build step produces it. Why: hand-made output drifts from the source and breaks the next build.
- When a design exists (for example Figma), match it exactly and keep it responsive. Ask before changing a shared component, and change it without breaking its other usages. Why: the design is the spec, and shared components are used in places the task does not show.
- Build right-to-left UI (for example Persian, Arabic, Hebrew) as RTL and use CSS logical properties (`margin-inline-start`, `padding-inline-end`, `inset-inline-start`) instead of `left`/`right`. Why: layouts then work in RTL without separate overrides.
- Manage `z-index` with one central scale of CSS variables (for example `--z-header`, `--z-modal`). Never use arbitrary numbers like `9999`. Why: a single scale keeps stacking order predictable.
- Send server-side redirects with a relative `Location` (for example `/new-path`), and keep legacy URLs in one central redirect map that returns `301`. Why: absolute redirects can leak internal host names behind a proxy.
- Give every data-loading view separate loading, empty, and error states. Show the empty state only when the request succeeded and returned no items. Why: a failed request shown as "no items" hides outages.
- Show money amounts with the locale's thousands separators, and while the user types an amount, show it in words in the UI language with the currency below the field. Why: large numbers are easy to mistype by a digit.
- Make every interactive element reachable by keyboard with a visible focus style, give every form field a label, and give every meaningful image an `alt` text. Why: keyboard and screen-reader users can use the site, and search engines understand the content better.
- Give every public page a unique `title`, a `meta description`, a `canonical` link, and structured data (JSON-LD) where it fits. Why: search engines and AI answers can find, understand, and cite the page.
- Include the public content and SEO essentials in the initial HTML of public pages, and choose interactive rendering based on what each page or section needs. Why: search engines read the first HTML response, and pages carry only the interactivity they need.
- Write CSS mobile-first: base styles for small screens, then `min-width` media queries for larger ones. Why: mobile stays the default path and layouts scale up cleanly.
- Acknowledge every user action within about 100 ms with a pressed or pending state, and disable a form's submit button and show progress while its request is in flight. Why: users who see no response click again, and double clicks must not send duplicate submissions.
- Wrap independent parts of the UI in error boundaries with a small fallback. Why: one failing part must not blank the whole page.
- With optimistic UI updates, roll the UI back to its previous state and tell the user when the request fails. Why: the screen must never show a change the server rejected.
- Keep the user's form input when a submission fails. Why: users must not retype everything because of one error.
- Keep filters, tabs, search, and paging state in the URL. Why: views can be shared and bookmarked, and the back button works.
- Show clear success or error feedback (for example a toast) for every user action. Why: users always know whether their action worked.
- Give every input the right `type`, `inputmode`, and `autocomplete` (for example `tel`, `email`, `numeric`). Why: mobile users get the right keyboard and browsers can autofill.
- Warn the user before they leave a page with unsaved changes. Why: work is not lost by an accidental click or close.
- Use semantic HTML elements (`button`, `a`, `nav`, `main`, `label`), never a clickable `div`. Why: keyboards, screen readers, and search engines understand the page for free.
- Show dates in the user's locale and calendar (for example the Solar Hijri calendar for Persian), while storing them in a standard format. Why: users read dates in the calendar they actually use.
- In every React project, whether designing or reviewing, evaluate the layered `App`, `Pages`, `Widgets`, `Features`, `Entities`, and `Shared` structure as one folder-layout option, and give a reasoned opinion on how well it fits the project's size, complexity, and current structure. Why: the right layering depends on the project, and this option is worth weighing before choosing a layout.
- Give every public page Open Graph and social meta tags with a preview image. Why: shared links show a proper title, description, and image.
- Never remove the focus ring; restyle it if needed, using `:focus-visible`. Why: keyboard users must always see where they are.
- Never let anything cause horizontal scrolling on any screen size. Why: sideways scroll on mobile feels broken.
- Size full-screen sections with `svh` (or `dvh`), not `vh`. Why: `vh` is cut off by mobile browser toolbars.
- Hide UI the user has no permission to use (menu items, buttons, pages, fields) instead of showing it disabled, and always enforce the same permissions on the server. Why: users see only what they can actually do, and hiding is never the only protection.
