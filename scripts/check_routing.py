#!/usr/bin/env python3
"""Check that sample tasks route from SKILL.md to the files they should load."""
import json
import re
import sys
from collections import deque
from pathlib import Path

root = Path(__file__).resolve().parent.parent
skill = root / "skills" / "matin-style"
tests = root / "tests" / "routing.json"
errors = []


def links_with_lines(page):
    out = []
    for line in page.read_text(encoding="utf-8").splitlines():
        found = re.findall(r"\]\(([^)\s]+)\)", line) + re.findall(r"`([^`\n]+)`", line)
        for link in found:
            link = link.split("#", 1)[0].strip()
            if not link or link.startswith("/") or re.match(r"^[a-z][a-z0-9+.-]*:", link):
                continue
            if not re.fullmatch(r"[\w./-]+", link):
                continue
            rooted = link.startswith(("references/", "vendor/", "skills/", "./", "../"))
            if not (rooted or (link.endswith(".md") and "/" not in link and link != "index.md")):
                continue
            out.append((link, line))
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


def node_for(target):
    if target.is_dir():
        entry = target / "SKILL.md"
        return entry.resolve() if entry.is_file() else target.resolve()
    return target.resolve()


# Graph: node -> list of (next node, line text). Also remember directory nodes.
edges = {}
start = (skill / "SKILL.md").resolve()
queue = deque([start])
visited = {start}
vendor = (skill / "vendor").resolve()
while queue:
    page = queue.popleft()
    edges.setdefault(page, [])
    if page.is_dir():
        continue
    # Do not follow links inside vendored upstream skills.
    if vendor in page.parents and not (page.parent == vendor and page.suffix == ".md"):
        continue
    for link, line in links_with_lines(page):
        target = resolve(page, link)
        if not target.exists():
            continue
        nxt = node_for(target)
        edges[page].append((nxt, line))
        if target.is_dir():
            edges[page].append((target.resolve(), line))
        for n in (nxt, target.resolve()):
            if n not in visited:
                visited.add(n)
                queue.append(n)


def paths_to(goal):
    """Return lists of edge lines for paths from SKILL.md to goal."""
    goal = goal.resolve()
    found = []
    stack = [(start, [], {start})]
    while stack:
        node, lines, seen = stack.pop()
        if node == goal and lines:
            found.append(lines)
            continue
        for nxt, line in edges.get(node, []):
            if nxt not in seen:
                stack.append((nxt, lines + [line], seen | {nxt}))
    return found


data = json.loads(tests.read_text(encoding="utf-8"))
for case in data["tasks"]:
    keyword = case["keyword"].lower()
    for exp in case["expect"]:
        path = (skill / exp).resolve()
        if not path.exists():
            errors.append(f"{case['task']}: expected file missing: {exp}")
            continue
        goal = node_for(path) if path.is_dir() else path
        routes = paths_to(goal)
        if path.is_dir() and not routes:
            routes = paths_to(path)
        if not routes:
            errors.append(f"{case['task']}: {exp} is not reachable from SKILL.md")
            continue
        # The keyword must be in the route lines leading to the file, or in the file itself
        # when the file is an intermediate index that routes onward.
        own = path.read_text(encoding="utf-8").lower() if path.is_file() else ""
        if not any(keyword in "\n".join(lines).lower() for lines in routes) and keyword not in own:
            errors.append(f"{case['task']}: keyword '{case['keyword']}' not in route text leading to {exp}")

print("\n".join(errors) or f"routing OK ({len(data['tasks'])} tasks)")
sys.exit(1 if errors else 0)

