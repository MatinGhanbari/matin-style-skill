# UI polish

Final polish details for interfaces that already work. For a full polish review, also use make-interfaces-feel-better (`../../vendor/make-interfaces-feel-better/skills/make-interfaces-feel-better/SKILL.md`). Keep the pressed state at about 0.97 from `design.md`.

## Surfaces

- Use borders for structure and state, and layered shadows for elevation; in dark mode, add a faint white ring when the shadow disappears. Why: each edge has one job, and elevation stays visible on dark surfaces.
- Give photos that blend into the background a subtle inset 1px outline (10% black, or white in dark mode), and keep a real border for forced-colors mode. Why: the photo keeps a visible edge, including when shadows and outlines are overridden.
- Never draw double dividers where two bordered elements meet. Why: doubled lines look heavier than the rest of the UI.

## Text and truncation

- Let long URLs and other unbroken strings wrap with `overflow-wrap: anywhere`. Why: a long URL must not push the layout wider than the screen.
- For truncation inside a flex row, give the text item `min-width: 0` and keep row actions from shrinking. Why: without it the text refuses to shrink and pushes the actions out.
- Make the full value of truncated text available without relying on hover (for example by expanding it, or on focus and tap). Why: touch and keyboard users cannot hover.
- Never insert manual line breaks to control wrapping. Why: they break at other widths, font sizes, and languages.

## Stable layout

- Reserve space for the widest label or number a control can show. Why: neighbors do not shift when the value changes.

## Icons

- Match an icon's stroke weight to the weight of the text beside it, size inline icons at 1–1.25em, and color them with `currentColor`. Why: icons look like part of the text instead of pasted on.
- Use outline icons by default and filled icons for the selected state. Why: selection is visible without relying on color alone.
- In RTL, mirror directional icons (arrows, back, forward), but not logos, checkmarks, clocks, or media controls. Why: direction follows reading order, while the others keep their meaning.
- Label icon-only controls, and hide decorative icons from assistive technology with `aria-hidden`. Why: screen-reader users hear what a control does and skip decoration.

## Interaction

- Apply hover styles only under `@media (hover: hover)`; reveal hover-only actions on focus too, and keep them available on touch. Why: touch devices otherwise leave a stuck hover, and hidden actions stay unreachable.
- Suppress the tap highlight only when a custom pressed state replaces it. Why: users still need feedback that a tap registered.
- Give disabled controls no press effect. Why: a control that reacts looks usable.
- Make decorative overlays `pointer-events: none` and `aria-hidden`. Why: they must not block clicks or be announced.
- Delay the first tooltip, then show neighboring tooltips instantly while the user moves between them. Why: accidental hovers do not flash tooltips, and scanning a toolbar stays quick.

## Feedback and loading

- Delay spinners for fast requests. Why: a spinner that flashes for a moment feels slower than no spinner.
- Show a Copy success state only after the clipboard write succeeds. Why: the user must not be told a copy worked when it failed.
- Keep the old results visible while data refreshes. Why: the view does not go blank during an update.
- Hide skeleton placeholders from assistive technology with `aria-hidden`. Why: placeholder shapes are not content.
- For long operations, show determinate progress (a percent, a step such as "3 of 5", or time left) instead of an indeterminate "Loading...". Why: users can tell whether to wait.
- Load partially: show the page shell first, then fill each region as it is ready. Why: users see structure and can start reading sooner.
- Give every spinner an ending: a timeout, an error message, a retry, and a way out. Why: a request that never finishes must not leave the user stuck.

## Motion details

- Make frequent actions instant. Why: repeated animation slows down the actions people use most.
- Make exits faster than entrances. Why: leaving content should get out of the way quickly.
- Use springs or transitions for changes that can be reversed, and keyframes for one-off animations. Why: springs and transitions retarget smoothly midway, while keyframes restart.
- Scale dialogs in from 0.98. Why: a small scale reads as the dialog appearing, without a jump.
- Make closed panels `inert`. Why: keyboard focus cannot land on hidden content.
- Under reduced motion, keep a static cue (such as a color or opacity change) instead of removing all feedback. Why: the state change is still visible without movement.
- Limit staggered entrances on long lists and on lists the user sees often. Why: long or repeated staggers make people wait.
- Never use `transition: all`; animate `transform` and `opacity`, and set `will-change` only temporarily. Why: `all` animates unintended properties, and permanent layer hints cost memory.
