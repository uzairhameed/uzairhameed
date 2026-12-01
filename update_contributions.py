#!/usr/bin/env python3
"""Refresh the GitHub profile: stats cards (SVG), recent PRs, CONTRIBUTIONS.md.

Needs the GitHub CLI (`gh`) with GH_TOKEN set. PR numbers count only pull
requests opened by GH_USER on repositories that GH_USER does not own.

Usage:
    python3 update_contributions.py               # real run (GitHub Actions)
    python3 update_contributions.py --demo DIR    # write sample cards to DIR
"""
import argparse
import json
import os
import re
import subprocess
from collections import defaultdict
from datetime import datetime, timedelta, timezone

USER = os.environ.get("GH_USER", "uzairhameed")
RECENT_COUNT = 2
QUERY = f"author:{USER} type:pr -user:{USER}"
ASSETS = "assets"

THEMES = {
    "dark": {
        "bg": "#0d1117", "border": "#30363d", "title": "#58a6ff",
        "label": "#8b949e", "num": "#f0f6fc",
        "blue": "#58a6ff", "green": "#3fb950", "yellow": "#d29922",
        "purple": "#a371f7", "teal": "#39c5cf",
    },
    "light": {
        "bg": "#ffffff", "border": "#d0d7de", "title": "#0969da",
        "label": "#57606a", "num": "#1f2328",
        "blue": "#0969da", "green": "#1a7f37", "yellow": "#9a6700",
        "purple": "#8250df", "teal": "#0a7ea4",
    },
}


# ---------- data ----------

def fetch_all_prs():
    out = subprocess.run(
        ["gh", "api", "--paginate", "-X", "GET", "search/issues",
         "-f", f"q={QUERY}", "-f", "per_page=100", "--jq", ".items[]"],
        check=True, capture_output=True, text=True,
    ).stdout
    return [json.loads(line) for line in out.splitlines() if line.strip()]


def fetch_commits_12m():
    now = datetime.now(timezone.utc)
    start = now - timedelta(days=365)
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    query = (
        "query($login:String!,$from:DateTime!,$to:DateTime!){"
        "user(login:$login){contributionsCollection(from:$from,to:$to)"
        "{totalCommitContributions}}}"
    )
    out = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}",
         "-f", f"login={USER}",
         "-f", f"from={start.strftime(fmt)}", "-f", f"to={now.strftime(fmt)}"],
        check=True, capture_output=True, text=True,
    ).stdout
    data = json.loads(out)["data"]["user"]["contributionsCollection"]
    return data["totalCommitContributions"]


def parse(item):
    repo = item["repository_url"].split("repos/")[1]
    merged_at = (item.get("pull_request") or {}).get("merged_at")
    if merged_at:
        state = "merged"
    elif item["state"] == "open":
        state = "open"
    else:
        state = "closed"
    return {
        "repo": repo,
        "number": item["number"],
        "title": item["title"].replace("|", "\\|"),
        "url": item["html_url"],
        "state": state,
        "merged_at": merged_at,
        "created_at": item["created_at"],
    }


def date(ts):
    return ts[:10] if ts else ""


# ---------- stats card ----------

def make_svg(theme, stats, updated):
    t = THEMES[theme]
    w, h = 830, 200
    pad = 32
    tiles = [
        ("Total PRs", stats["total"], t["blue"]),
        ("Merged", stats["merged"], t["green"]),
        ("Open", stats["open"], t["yellow"]),
        ("Commits (12 mo)", stats["commits"], t["purple"]),
        ("Repos contributed", stats["repos"], t["teal"]),
    ]
    tw = (w - 2 * pad) / len(tiles)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="GitHub activity stats">',
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" '
        f'fill="{t["bg"]}" stroke="{t["border"]}"/>',
        '<g font-family="\'Segoe UI\', Ubuntu, \'Helvetica Neue\', Arial, sans-serif">',
        f'<text x="{pad}" y="44" font-size="20" font-weight="600" '
        f'fill="{t["title"]}">GitHub Activity</text>',
        f'<text x="{pad}" y="64" font-size="12" fill="{t["label"]}">'
        f"Pull requests are to repositories I don't own</text>",
    ]
    for i, (label, value, color) in enumerate(tiles):
        cx = pad + tw * (i + 0.5)
        if i:
            x = pad + tw * i
            parts.append(
                f'<line x1="{x:.1f}" y1="88" x2="{x:.1f}" y2="160" '
                f'stroke="{t["border"]}"/>'
            )
        parts += [
            f'<text x="{cx:.1f}" y="124" font-size="42" font-weight="700" '
            f'text-anchor="middle" fill="{t["num"]}">{value:,}</text>',
            f'<text x="{cx:.1f}" y="148" font-size="13" text-anchor="middle" '
            f'fill="{t["label"]}">{label}</text>',
            f'<rect x="{cx - 14:.1f}" y="160" width="28" height="3" rx="1.5" '
            f'fill="{color}"/>',
        ]
    parts += [
        f'<text x="{w - pad}" y="{h - 14}" font-size="11" text-anchor="end" '
        f'fill="{t["label"]}">Updated {updated}</text>',
        "</g>",
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


def write_cards(out_dir, stats):
    os.makedirs(out_dir, exist_ok=True)
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    for theme in THEMES:
        path = os.path.join(out_dir, f"stats-{theme}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(make_svg(theme, stats, updated))


# ---------- README / CONTRIBUTIONS.md ----------

def replace_block(text, name, body):
    pattern = re.compile(
        rf"(<!--{name}_START-->)(.*?)(<!--{name}_END-->)", re.DOTALL
    )
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(3)}", text)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", metavar="DIR",
                        help="write sample cards to DIR and exit (no API calls)")
    args = parser.parse_args()

    if args.demo:
        write_cards(args.demo, {"total": 9, "merged": 4, "open": 4,
                                "commits": 312, "repos": 7})
        print(f"sample cards written to {args.demo}")
        return

    prs = [parse(i) for i in fetch_all_prs()]
    merged = sorted((p for p in prs if p["state"] == "merged"),
                    key=lambda p: p["merged_at"], reverse=True)
    opened = sorted((p for p in prs if p["state"] == "open"),
                    key=lambda p: p["created_at"], reverse=True)

    stats = {
        "total": len(prs),
        "merged": len(merged),
        "open": len(opened),
        "commits": fetch_commits_12m(),
        "repos": len({p["repo"] for p in prs}),
    }
    write_cards(ASSETS, stats)

    rows = ["| Project | Pull request | Merged |", "|---|---|---|"]
    for p in merged[:RECENT_COUNT]:
        rows.append(
            f"| [{p['repo']}](https://github.com/{p['repo']}) "
            f"| [#{p['number']} {p['title']}]({p['url']}) "
            f"| {date(p['merged_at'])} |"
        )
    if len(rows) == 2:
        rows.append("| | No merged pull requests yet | |")

    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
    readme = replace_block(readme, "RECENT_PRS", "\n".join(rows))
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)

    by_repo = defaultdict(list)
    for p in merged:
        by_repo[p["repo"]].append(p)

    lines = [
        "# Merged pull requests",
        "",
        f"{len(merged)} merged · {len(opened)} open · {len(prs)} total, "
        "across repositories I don't own.",
        "",
        "[← Back to profile](https://github.com/" + USER + ")",
        "",
    ]
    for repo in sorted(by_repo, key=lambda r: -len(by_repo[r])):
        lines.append(f"## [{repo}](https://github.com/{repo})")
        lines.append("")
        for p in by_repo[repo]:
            lines.append(
                f"- [#{p['number']}]({p['url']}) {p['title']} "
                f"(merged {date(p['merged_at'])})"
            )
        lines.append("")
    if opened:
        lines += ["## Open pull requests", ""]
        for p in opened:
            lines.append(
                f"- [{p['repo']}#{p['number']}]({p['url']}) {p['title']} "
                f"(opened {date(p['created_at'])})"
            )
        lines.append("")
    lines.append("_Generated automatically. Do not edit by hand._")

    with open("CONTRIBUTIONS.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"total={stats['total']} merged={stats['merged']} "
          f"open={stats['open']} commits={stats['commits']} repos={stats['repos']}")


if __name__ == "__main__":
    main()
