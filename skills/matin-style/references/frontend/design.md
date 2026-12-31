# Design and motion

- When no design file or Figma is provided, always build the UI with taste-skill. Keep the RTL and other frontend rules here on top of it. Why: without a design, it avoids generic-looking UI.
- After building or updating a design, always review the UI with the web-design-guidelines skill. Why: catches accessibility, focus, layout, and UX issues before handoff.
- For new, modern designs, consider using a morphing drawer, reveal navigation, and morphing drop-down where they fit. Why: gives navigation and overlays smooth, polished transitions instead of abrupt show/hide states.
- Apply anticipation, overlapping action, and spatial continuity in UI motion and transitions. Why: keeps interactions natural, readable, and connected across state changes.
- For a polished, high-end feel, use theme switching animation, skeleton loading, live feedback on inputs, section stacking, and hold-to-confirm on important buttons. Why: makes interactions feel deliberate and helps prevent accidental critical actions.
- Use Lucide for icons (when the project uses Kashi, use Kashi icons from `@kashi-ui/icons` instead), and always use morphicons to animate transitions between icons, whichever icon set is used (for example menu to close). Both are pre-approved dependencies. Why: one consistent icon set, and icon state changes feel smooth.
  Example: `<MorphIcon icon={open ? X : Menu} />`
- For a premium feel, build these by default: an animated theme switch (light and dark fade or reveal instead of an instant swap), skeleton loading shaped like the real content, live feedback on inputs as the user types, section stacking on long pages (each section slides over the previous one with sticky positioning while scrolling), and hold-to-confirm with visible progress on important or destructive buttons. Why: these details make the site feel polished and prevent accidental actions.
- Where parallax scrolling would clearly improve a page, suggest it and ask the user before adding it. Why: parallax suits only some pages and the user decides when it fits.
- In a Persian project where the user has not chosen a component library, use Kashi (https://github.com/Sepantapouya/Kashi): `@kashi-ui/react` with `@kashi-ui/css` for React, or `@kashi-ui/elements` for Vue, Svelte, and plain HTML. It is a pre-approved dependency. Why: it is RTL-first and ships Persian-specific pieces such as the Jalali calendar and national ID and IBAN validation.
- For all frontend work, use frontend-design (`vendor/frontend-design`); for React or Next.js code, also follow vercel-react-best-practices (`vendor/vercel-react-best-practices`). Why: they give strong defaults for design quality and React performance.
- On desktop, make parts of the site interactive wherever it fits (for example hover states and cursor-aware effects). Why: interaction makes the site feel alive and pleasant to use.
- Respect `prefers-reduced-motion`: when the user has reduced motion turned on, shorten or turn off animations and parallax. Why: motion can cause discomfort, and the user's system setting comes first.
- Follow the system light or dark theme by default (`prefers-color-scheme`), and persist the user's own choice once they pick one. Why: the site matches the user's setting without asking, and their choice sticks.
- Keep text color contrast at WCAG AA or better (4.5:1 for normal text, 3:1 for large text). Why: text stays readable for everyone, in every theme.
- Align elements to as few shared edges as possible. Why: fewer alignment lines look calmer and more intentional.
- Keep animations and video at 24 fps or more. Why: lower frame rates look choppy.
- Derive all grays and shades from one hue. Why: neutrals that share a hue look cohesive instead of muddy.
- Keep button labels on one line; never let them wrap. Why: wrapped buttons look broken.
- Use eased gradients (several color stops along an easing curve) instead of plain two-stop gradients. Why: removes hard edges and banding.
- Use a monospace font with a slashed zero for code. Why: `0` and `O` are never confused.
- When overlapping elements fade, fade the group (opacity on the parent), not each element. Why: overlaps do not show through each other mid-fade.
- Make highlighted and important items clearly stand out from the rest. Why: emphasis that barely differs is not emphasis.
- Use the project's design system tokens (color, spacing, type, radius, shadow) instead of ad-hoc values. Why: the UI stays consistent and easy to change.
- Avoid thin font weights at small sizes. Why: thin small text is hard to read, especially on low-density screens.
- Express urgency in words, not only with red. Why: color alone is missed by color-blind users and is ambiguous.
- On colored backgrounds, tint shadows with that background's hue instead of using gray. Why: gray shadows look dirty on color.
- Hang quotation marks outside the text edge (`hanging-punctuation` or a negative indent). Why: the text block keeps a clean edge.
