#!/usr/bin/env python3
"""Check that every reference file is reachable and every link resolves."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
skill = root / "skills" / "matin-style"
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
vendor_index = vendor / "index.md"


def rel(p):
    try:
        return p.resolve().relative_to(root).as_posix()
    except ValueError:
        return str(p)


def links_in(page):
    """Relative markdown links and backticked repo paths in a matin-style file."""
    text = page.read_text(encoding="utf-8")
    found = []
    for m in re.finditer(r"\]\(([^)\s]+)\)", text):
        found.append(m[1])
    for m in re.finditer(r"`([^`\n]+)`", text):
        found.append(m[1])
    out = []
    for link in found:
        link = link.split("#", 1)[0].strip()
        if not link or re.match(r"^[a-z][a-z0-9+.-]*:", link) or link.startswith("#"):
            continue
        if "<" in link or ">" in link or " " in link:
            continue  # placeholders such as <checkout>
        if link.startswith("/"):
            continue  # URL paths such as /new-path
        rooted = link.startswith(("references/", "vendor/", "skills/", "./", "../"))
        if not (rooted or (link.endswith(".md") and "/" not in link and link != "index.md")):
            continue  # package paths such as motion/react, or a generic "index.md"
        if not re.fullmatch(r"[\w./-]+", link):
            continue
        out.append(link)
    return out


def resolve(page, link):
    if link.startswith(("references/", "vendor/")):
        return (skill / link).resolve()
    if link.startswith("skills/"):
        return (root / link).resolve()
    cand = (page.parent / link).resolve()
    if cand.exists():
        return cand
    alt = (skill / link).resolve()
    return alt if alt.exists() else cand


def is_vendored(p):
    p = p.resolve()
    return vendor in p.parents and not (p.resolve().parent == vendor and p.suffix == ".md")


seen, queue = set(), [skill / "SKILL.md"]
while queue:
    page = queue.pop()
    for link in links_in(page):
        if link == "SKILL.md":
            continue
        target = resolve(page, link)
        if not target.exists():
            errors.append(f"{rel(page)}: broken link {link}")
            continue
        if target.is_file() and target not in seen:
            seen.add(target)
            # Vendored upstream skills keep their own links; check only that the entry file exists.
            if not is_vendored(target):
                queue.append(target)
        elif target.is_dir():
            entry = target / "SKILL.md"
            if entry.is_file() and entry not in seen:
                seen.add(entry)
                if not is_vendored(entry):
                    queue.append(entry)

for f in (skill / "references").rglob("*.md"):
    if f.resolve() not in seen:
        errors.append(f"not linked from anywhere: {rel(f)}")
if vendor_index.resolve() not in seen:
    errors.append("vendor/index.md is not linked from SKILL.md")

# Line limit: matin-style's own markdown files stay at about 100 lines.
LIMIT = 100
vendor_indexes = [vendor_index] + sorted(q for q in vendor.glob("*.md") if q != vendor_index)
own_md = [skill / "SKILL.md"] + vendor_indexes + sorted((skill / "references").rglob("*.md"))
for f in own_md:
    if f.is_file():
        n = len(f.read_text(encoding="utf-8").splitlines())
        if n > LIMIT:
            errors.append(f"{rel(f)}: {n} lines, limit is {LIMIT}")

# Every vendored skill has a license and an UPSTREAM.md.
vendor_dirs = sorted(d for d in vendor.iterdir() if d.is_dir())
for d in vendor_dirs:
    if not (d / "UPSTREAM.md").is_file():
        errors.append(f"{rel(d)}: missing UPSTREAM.md")
    if not any((d / n).is_file() for n in ("LICENSE", "LICENSE.txt", "LICENSE.md")):
        errors.append(f"{rel(d)}: missing LICENSE")

# vendor/index.md lists every vendored skill, and every row points to an existing path.
rows = {}
if vendor_index.is_file():
    for line in [l for q in vendor_indexes for l in q.read_text(encoding="utf-8").splitlines()]:
        m = re.match(r"\|\s*([\w.-]+)\s*\|.*\|\s*`([^`]+)`\s*\|\s*$", line)
        if m and m[1] != "Skill":
            rows[m[1]] = m[2]
    names = {d.name for d in vendor_dirs}
    for name in sorted(names - set(rows)):
        errors.append(f"vendor/index.md: no row for vendor/{name}")
    for name, path in sorted(rows.items()):
        if name not in names:
            errors.append(f"vendor/index.md: row {name} is not a vendor folder")
        if not (skill / path).exists():
            errors.append(f"vendor/index.md: row {name} points to missing {path}")
        elif not path.startswith(f"vendor/{name}/") and path.rstrip("/") != f"vendor/{name}":
            errors.append(f"vendor/index.md: row {name} points outside vendor/{name}: {path}")

# No BOM and no CRLF in non-vendored files.
for f in root.rglob("*"):
    if not f.is_file() or ".git" in f.relative_to(root).parts:
        continue
    if is_vendored(f):
        continue
    data = f.read_bytes()
    if b"\x00" in data:
        continue  # binary file such as a PNG
    if data.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{rel(f)}: has a UTF-8 BOM")
    if b"\r\n" in data:
        errors.append(f"{rel(f)}: has CRLF line endings")

# THIRD_PARTY_NOTICES.md mentions every vendored skill.
notices = root / "THIRD_PARTY_NOTICES.md"
if not notices.is_file():
    errors.append("THIRD_PARTY_NOTICES.md is missing")
else:
    text = notices.read_text(encoding="utf-8")
    for d in vendor_dirs:
        if d.name not in text:
            errors.append(f"THIRD_PARTY_NOTICES.md: does not mention {d.name}")

print("\n".join(errors) or "OK")
routing = root / "scripts" / "check_routing.py"
code = 1 if errors else 0
if routing.is_file():
    import subprocess
    code = subprocess.call([sys.executable, str(routing)]) or code
sys.exit(code)

