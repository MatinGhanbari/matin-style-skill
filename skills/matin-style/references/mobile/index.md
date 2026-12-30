# Mobile apps

Applies to native and cross-platform mobile apps. For UI rules shared with the web, also read `../frontend/index.md`.

- Handle offline and poor networks: show cached data where possible, retry or queue actions, and tell the user clearly when they are offline. Why: mobile connections drop often, and the app must not freeze or lose work.
- Respect safe areas (notch, status bar, home indicator, rounded corners) so no content or control is hidden. Why: layouts must work on every device shape.
- Never do heavy work (network, disk, parsing, image processing) on the main thread. Why: the UI stays smooth and the app is not killed as unresponsive.
