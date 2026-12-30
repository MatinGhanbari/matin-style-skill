#!/usr/bin/env python3
"""Check that every reference file is reachable and every link resolves."""
import re
import sys
from pathlib import Path

skill = Path(__file__).resolve().parent.parent / "skills" / "matin-style"
errors = []

head = re.match(r"---\n(.*?)\n---\n", (skill / "SKILL.md").read_text(encoding="utf-8"), re.S)
if not head:
    errors.append("SKILL.md: missing frontmatter")
else:
    fields = dict(l.split(": ", 1) for l in head[1].splitlines() if ": " in l)
    if fields.get("name") != skill.name:
        errors.append("name must match the folder name")
    if not 0 < len(fields.get("description", "")) <= 1024:
        errors.append("description must be 1-1024 characters")

vendor = (skill / "vendor").resolve()
seen, queue = set(), [skill / "SKILL.md"]
while queue:
    page = queue.pop()
    for link in re.findall(r"`([\w./-]+\.md)`", page.read_text(encoding="utf-8")):
        if link in ("SKILL.md", "index.md"):
            continue
        base = skill if link.startswith("references/") else page.parent
        target = (base / link).resolve()
        if not target.is_file():
            errors.append(f"{page.relative_to(skill)}: broken link {link}")
        elif target not in seen:
            seen.add(target)
            # Vendored upstream skills keep their own links; check only that the entry file exists.
            if vendor not in target.parents:
                queue.append(target)

for f in (skill / "references").rglob("*.md"):
    if f.resolve() not in seen:
        errors.append(f"not linked from anywhere: {f.relative_to(skill)}")

print("\n".join(errors) or "OK")
sys.exit(1 if errors else 0)
