# Frontend

- Never hand-edit or hand-commit generated build output (minified `.min.js`, bundles, `dist`); only the build step produces it. Why: hand-made output drifts from the source and breaks the next build.
- When a design exists (for example Figma), match it exactly and keep it responsive. Ask before changing a shared component, and change it without breaking its other usages. Why: the design is the spec, and shared components are used in places the task does not show.
- Build Persian UI as RTL and use CSS logical properties (`margin-inline-start`, `padding-inline-end`, `inset-inline-start`) instead of `left`/`right`. Why: layouts then work in RTL without separate overrides.
- Manage `z-index` with one central scale of CSS variables (for example `--z-header`, `--z-modal`). Never use arbitrary numbers like `9999`. Why: a single scale keeps stacking order predictable.
- Send server-side redirects with a relative `Location` (for example `/panel/price`), and keep legacy URLs in one central redirect map that returns `301`. Why: absolute redirects can leak internal host names behind a proxy.
- Give every data-loading view separate loading, empty, and error states. Show the empty state only when the request succeeded and returned no items. Why: a failed request shown as "no items" hides outages.
- In Persian UI, show amounts with thousands separators, and while the user types an amount, show it in Persian words with the currency (for example Toman) below the field. Why: large numbers are easy to mistype by a digit.
