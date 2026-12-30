# Frontend

- Never hand-edit or hand-commit generated build output (minified `.min.js`, bundles, `dist`); only the build step produces it. Why: hand-made output drifts from the source and breaks the next build.
- When a design exists (for example Figma), match it exactly and keep it responsive. Ask before changing a shared component, and change it without breaking its other usages. Why: the design is the spec, and shared components are used in places the task does not show.
- Build right-to-left UI (for example Persian, Arabic, Hebrew) as RTL and use CSS logical properties (`margin-inline-start`, `padding-inline-end`, `inset-inline-start`) instead of `left`/`right`. Why: layouts then work in RTL without separate overrides.
- Manage `z-index` with one central scale of CSS variables (for example `--z-header`, `--z-modal`). Never use arbitrary numbers like `9999`. Why: a single scale keeps stacking order predictable.
- Send server-side redirects with a relative `Location` (for example `/new-path`), and keep legacy URLs in one central redirect map that returns `301`. Why: absolute redirects can leak internal host names behind a proxy.
- Give every data-loading view separate loading, empty, and error states. Show the empty state only when the request succeeded and returned no items. Why: a failed request shown as "no items" hides outages.
- Show money amounts with the locale's thousands separators, and while the user types an amount, show it in words in the UI language with the currency below the field. Why: large numbers are easy to mistype by a digit.
- Make every interactive element reachable by keyboard with a visible focus style, give every form field a label, and give every meaningful image an `alt` text. Why: keyboard and screen-reader users can use the site, and search engines understand the content better.
- When no design file or Figma is provided, always build the UI with taste-skill. Keep the RTL and other frontend rules here on top of it. Why: without a design, it avoids generic-looking UI.
- After building or updating a design, always review the UI with the web-design-guidelines skill. Why: catches accessibility, focus, layout, and UX issues before handoff.
- For new, modern designs, consider using a morphing drawer, reveal navigation, and morphing drop-down where they fit. Why: gives navigation and overlays smooth, polished transitions instead of abrupt show/hide states.
- Apply anticipation, overlapping action, and spatial continuity in UI motion and transitions. Why: keeps interactions natural, readable, and connected across state changes.
- For a polished, high-end feel, use theme switching animation, skeleton loading, live feedback on inputs, section stacking, and hold-to-confirm on important buttons. Why: makes interactions feel deliberate and helps prevent accidental critical actions.
- Use Lucide for icons, and morphicons to animate transitions between icons (for example menu to close). Both are pre-approved dependencies. Why: one consistent icon set, and icon state changes feel smooth.
  Example: `<MorphIcon icon={open ? X : Menu} />`
- For a premium feel, build these by default: an animated theme switch (light and dark fade or reveal instead of an instant swap), skeleton loading shaped like the real content, live feedback on inputs as the user types, section stacking on long pages (each section slides over the previous one with sticky positioning while scrolling), and hold-to-confirm with visible progress on important or destructive buttons. Why: these details make the site feel polished and prevent accidental actions.
- Where parallax scrolling would clearly improve a page, suggest it and ask the user before adding it. Why: parallax suits only some pages and the user decides when it fits.
