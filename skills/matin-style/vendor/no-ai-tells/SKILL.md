---
name: no-ai-tells
description: Always use when writing or editing text (Persian or English), creating or reviewing slides/presentations, or writing git commit messages. Removes AI-generated tells across vocabulary, structure, punctuation, slide design, charts, file exports, and commit metadata so every deliverable reads and looks naturally human. For Persian text, invoke the persian-writing skill.
example-prompt: Write a short project update and prepare a commit message without any AI-generated style, clichés, or co-author trailers.
---

# No AI Tells

Deliver text, slides, and git commits that read, look, and behave like thoughtful human work. People spot machine output through repeated patterns across structure, tone, layout, and metadata, not a single buzzword. Removing those patterns matters because generic phrasing, template layouts, and automated commit trailers erode trust and hide the real substance of the work.

## Core Workflow

1. **Identify the surface** (prose, Persian text, slides/presentations, git commit, or a mix).
2. **Load the matching reference** before drafting or finalizing:
   - Text (English or Persian): read [references/text-tells.md](references/text-tells.md).
   - Slides and presentations: read [references/slide-tells.md](references/slide-tells.md).
   - Git commits and PR/MR descriptions: read [references/commit-hygiene.md](references/commit-hygiene.md).
3. **For any Persian text**, invoke and follow the `persian-writing` skill first. If `persian-writing` is not installed or its path cannot be read in the current environment, say so briefly and still apply the Persian checks in `references/text-tells.md`.
4. **Draft directly from real facts and intent.** Do not invent statistics, quotes, citations, or placeholder impact statements to sound polished.
5. **Run the final check below** before delivering. Rewrite anything that triggers two or more tells in the same paragraph, slide, or commit.

## Text Rules (Quick Gate)

- **Prefer plain, concrete claims** over inflated significance ("pivotal moment", "game-changer", "نقش بسزایی دارد").
- **Use simple linking verbs** ("is", "are", "has", "است", "دارد") instead of promotional substitutes ("serves as", "boasts", "به‌عنوان ... عمل می‌کند").
- **Vary sentence length and rhythm.** Mix short, direct sentences with longer explanatory ones when the idea calls for it.
- **Drop formulaic templates:** avoid default rule-of-three padding, "not just X, it's Y" contrasts, bold inline-header bullet dumps when prose works better, and tidy optimistic wrap-ups.
- **Avoid cliché vocabulary and filler transitions** listed in `references/text-tells.md` (both English and Persian).
- **Skip decorative emojis** (🚀, ✨, 💡) in headings and bullets unless the user explicitly wants them.
- **Keep punctuation natural.** Do not pepper text with em dashes (`—`) or mechanically identical punctuation across every sentence.

## Slide Rules (Quick Gate)

- **Vary slide rhythm and layout.** Do not repeat rounded 3-column icon cards across consecutive slides; mix a single-stat slide, clean comparison table, diagram, or short text slide.
- **Avoid the default AI palette** (purple-to-blue neon gradients, glowing blobs, floating 3D shapes) unless the brand explicitly uses them.
- **Build clear visual hierarchy.** Make one focal point obvious per slide; keep body text readable when projected (avoid tiny 9 to 12 pt defaults).
- **Cut literal cliché icons** (shield, clock, lightbulb, robot, upward arrow) and redundant subtitles that only restate the headline.
- **Verify every number and chart.** No decorative curves with vague axes like "Value vs. Time" and no unverified "ghost statistics."
- **Deliver clean, editable files.** Keep text and shapes editable (not flattened raster images) and place repeating backgrounds in the Slide Master.

## Commit Rules (Quick Gate)

- **Leave zero AI attribution** in commit messages, trailers, or branch names. Never add `Co-Authored-By:` lines for AI tools/agents, "Generated with ...", session URLs, or model names.
- **Match the repository's existing commit style** (inspect recent `git log -n 10 --oneline` when available).
- **Write concise, matter-of-fact messages** that state what changed and why, in plain words. Avoid exaggerated verbs ("seamlessly", "robustly", "comprehensively"), markdown bullet essays inside short commits, or emojis unless the repo uses them.

## Final Verification Checklist

Before finishing, confirm:

- [ ] No fabricated metrics, citations, or vague attribution clauses ("highlighting the importance of...").
- [ ] No cliché buzzword clusters, negative parallelisms, or repeated 3-item symmetry.
- [ ] For Persian output, `persian-writing` was checked/used and prose sounds natural rather than rigidly translated or overly bureaucratic.
- [ ] For slides, layouts vary, hierarchy is clear, text is editable and legible, and every chart/number is backed by real data.
- [ ] For commits, no AI co-author trailers, generator footers, emojis, or robotic phrasing appear in `git log -1`.
