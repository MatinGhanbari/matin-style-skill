# Frontend

- Never hand-edit or hand-commit generated build output (minified `.min.js`, bundles, `dist`); only the build step produces it. Why: hand-made output drifts from the source and breaks the next build.
- When a design exists (for example Figma), match it exactly and keep it responsive. Ask before changing a shared component, and change it without breaking its other usages. Why: the design is the spec, and shared components are used in places the task does not show.
