#!/usr/bin/env python3
"""Report vendored skills whose upstream repository has moved past the vendored commit.

Reads every skills/matin-style/vendor/*/UPSTREAM.md, finds the source repository and the
vendored commit (or version tag), and compares it with the upstream default-branch HEAD
through the GitHub API. Uses GITHUB_TOKEN when set. It only reports; it never changes files.

Exit codes: 0 = all current, 1 = some skills are behind, 2 = at least one check failed.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent.parent
vendor = root / "skills" / "matin-style" / "vendor"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")


class ApiError(Exception):
    pass


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "matin-style-upstream-check",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        if e.code in (403, 429) and e.headers.get("X-RateLimit-Remaining") == "0":
            raise ApiError("GitHub API rate limit reached")
        raise ApiError(f"GitHub API {e.code} for {path}")
    except urllib.error.URLError as e:
        raise ApiError(f"network error: {e.reason}")


def parse(text):
    repo = re.search(r"https://github\.com/([\w.-]+/[\w.-]+?)(?:\.git)?(?=[\s/)\]]|$)", text)
    commit = None
    m = re.search(r"^-\s*Commit:\s*\[?([0-9a-f]{7,64})", text, re.M)
    if m:
        commit = m[1]
    version = None
    m = re.search(r"^-\s*Version:\s*v?([\d][\w.-]*)", text, re.M)
    if m:
        version = m[1]
    local = bool(re.search(r"no external upstream", text, re.I))
    return (repo[1] if repo else None), commit, version, local


def head_of(repo):
    info = api(f"/repos/{repo}")
    branch = info["default_branch"]
    head = api(f"/repos/{repo}/commits/{branch}")["sha"]
    return branch, head


def check_commit(repo, commit):
    branch, head = head_of(repo)
    if head.startswith(commit) or commit.startswith(head):
        return None
    cmp = api(f"/repos/{repo}/compare/{commit}...{head}")
    if cmp.get("ahead_by", 0) == 0:
        return None  # upstream has nothing newer than the vendored commit
    return {
        "vendored": commit[:7],
        "upstream": head[:7],
        "detail": f"{cmp['ahead_by']} commit(s) behind {branch}",
        "compare": f"https://github.com/{repo}/compare/{commit}...{head}",
    }


def check_version(repo, version):
    tags = api(f"/repos/{repo}/tags?per_page=100")
    names = [t["name"] for t in tags if re.fullmatch(r"v?\d+(\.\d+)*", t["name"])]
    if not names:
        branch, head = head_of(repo)
        return None

    def key(n):
        return tuple(int(x) for x in n.lstrip("v").split("."))

    latest = max(names, key=key)
    if key(latest) <= key(version):
        return None
    return {
        "vendored": "v" + version,
        "upstream": latest,
        "detail": f"newer tag {latest}",
        "compare": f"https://github.com/{repo}/compare/v{version}...{latest}",
    }


def main():
    behind, failed, skipped, current = [], [], [], []
    for d in sorted(p for p in vendor.iterdir() if p.is_dir()):
        up = d / "UPSTREAM.md"
        if not up.is_file():
            failed.append((d.name, "missing UPSTREAM.md"))
            continue
        repo, commit, version, local = parse(up.read_text(encoding="utf-8"))
        if local:
            skipped.append((d.name, "own skill, no external upstream"))
            continue
        if not repo:
            skipped.append((d.name, "no GitHub repository in UPSTREAM.md"))
            continue
        try:
            if commit:
                result = check_commit(repo, commit)
            elif version:
                result = check_version(repo, version)
            else:
                failed.append((d.name, "no commit or version in UPSTREAM.md"))
                continue
        except ApiError as e:
            failed.append((d.name, str(e)))
            continue
        if result:
            behind.append((d.name, repo, result))
        else:
            current.append(d.name)

    lines = []
    if behind:
        lines.append("| Skill | Upstream | Vendored | Upstream now | Compare |")
        lines.append("|---|---|---|---|---|")
        for name, repo, r in behind:
            lines.append(f"| {name} | [{repo}](https://github.com/{repo}) | {r['vendored']} | {r['upstream']} | [{r['detail']}]({r['compare']}) |")
    report = "\n".join(lines)
    print(f"current: {len(current)}, behind: {len(behind)}, skipped: {len(skipped)}, failed: {len(failed)}")
    for name, repo, r in behind:
        print(f"  behind: {name} ({repo}) {r['vendored']} -> {r['upstream']}, {r['detail']}")
    for name, why in skipped:
        print(f"  skipped: {name}: {why}")
    for name, why in failed:
        print(f"  failed: {name}: {why}")

    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        body = report
        if skipped:
            body += "\n\nSkipped: " + ", ".join(f"{n} ({w})" for n, w in skipped)
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"behind={len(behind)}\nfailed={len(failed)}\n")
            f.write("report<<UPSTREAM_REPORT\n" + body + "\nUPSTREAM_REPORT\n")
    if failed:
        return 2
    return 1 if behind else 0


if __name__ == "__main__":
    sys.exit(main())

