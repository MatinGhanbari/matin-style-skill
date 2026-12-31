# Presentations and slides

Applies to slides, decks, and architecture diagrams on slides.

- Keep each slide sparse: only a few points per slide so the audience stays focused, and split content across more slides instead of crowding one. Why: a crowded slide competes for attention; one idea per view is easier to follow.
- When the deliverable is a PDF, reveal points one at a time across consecutive pages that keep the same logical slide number, and split content into small steps even if the total page count grows. Dim items already shown (including their icons or logos) to gray and keep only the new point in full contrast. Why: it works like an animated deck and keeps the audience on the current point.
- Embed or package the slide's font so the exported PDF uses exactly the same font, and check the rendered PDF for substituted or light/thin weights. Why: a missing font gets swapped and changes weights and line breaks.
- Never draw every component as a plain square box. For each part of an architecture diagram (database, message queue, cluster, service, storage, and so on), find the standard symbol or official logo used for that concept or tool in common architectures and use that instead. Why: recognizable symbols read faster and look like a real architecture diagram.
  Example: a cylinder for a database, official logos for tools such as Kafka, Redis, or Kubernetes.
