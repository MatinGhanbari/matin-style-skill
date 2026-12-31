# Performance

- Always keep performance in mind, and add small, smooth micro-animations in the spirit of iOS so the app feels good to use. Why: fast pages with subtle motion feel polished.
- Build animations and UI behavior with CSS wherever possible; use JavaScript only when CSS cannot do it. Why: CSS is faster, lighter, and runs off the main thread.
- Give every image explicit `width` and `height` (or `aspect-ratio`), serve modern formats (AVIF or WebP), and lazy-load images below the fold. Hold the height of a region before its content fills it, so late content never moves a button or link under the cursor. Why: the layout does not shift while loading, users do not click the wrong thing, and pages load faster.
- Load web fonts with `font-display: swap`, preload the main font files, and serve subsets with only the glyphs needed. Why: text shows immediately and font downloads stay small.
- Debounce search and typeahead inputs, and cancel stale requests (for example with `AbortController`). Why: fewer requests, and old responses never overwrite newer results.
- Throttle scroll and resize handlers. Why: these events fire very often, and running them every time makes the page sluggish.
- Use event delegation (one listener on a common parent) for many similar elements. Why: fewer listeners use less memory and also handle newly added elements.
- Code-split routes and lazy-load heavy components. Why: the first page loads only what it needs.
- Virtualize very long lists so only the visible rows are rendered. Why: thousands of DOM nodes make scrolling and typing slow.
- Prefetch likely next pages or data on hover or when links come into view. Why: navigation feels instant.
