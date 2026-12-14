#!/usr/bin/env python3
"""Regenerate the paper list in README.md from data/papers.json.

Usage: python3 scripts/build.py          (rewrite README.md)
       python3 scripts/build.py --check  (exit 1 if README.md is stale)

Only the text between the BEGIN/END markers in README.md is replaced.
The trend charts in assets/ are redrawn by scripts/trends.py.
No third-party dependencies.
"""
import json
import re
import sys
from pathlib import Path

import trends

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "papers.json"
README = ROOT / "README.md"
ASSETS = ROOT / "assets"

# (key, heading, one-line description). Order here is the order in the README.
CATEGORIES = [
    ("foundations", "Foundations and Backbone Models",
     "The looped models and halting mechanisms that the efficiency work below builds on or accelerates."),
    ("scaling", "Scaling Laws and Cost Analysis",
     "What a loop costs and what it buys: iso-parameter, iso-depth and iso-FLOP comparisons, scaling laws, and negative results."),
    ("param", "Parameter-Efficient Looped Architectures",
     "Architectures that trade unique parameters for reused computation, including looped MoE and partial or relaxed sharing."),
    ("retrofit", "Retrofitting and Compressing Pretrained Models",
     "Turning a pretrained untied model into a looped one, to shrink it or to give it adjustable depth."),
    ("training", "Efficient Training",
     "Cheaper gradients, shorter schedules and training systems for looped and implicit models."),
    ("adaptive", "Adaptive Depth and Early Exit",
     "Spending fewer loops on easy inputs or tokens: halting, exit gates, token-level routing and elastic depth."),
    ("decoding", "Parallel Loops and Speculative Decoding",
     "Removing the latency of sequential loops: cross-loop parallelism and drafting with shallow passes of the looped model itself."),
    ("kv", "KV Cache and Memory",
     "Stopping the KV cache from growing with the loop count: sharing, compressing or quantizing per-loop keys and values."),
    ("quant", "Quantization, Pruning and Edge Deployment",
     "Compressing a model whose errors feed back into itself, and running looped models on phones and NPUs."),
    ("serving", "Serving Systems",
     "Batching, scheduling and measuring looped models in a serving engine."),
    ("beyond", "Beyond Language: Vision, Diffusion, Speech and Embodied",
     "Efficiency-motivated looped models outside text."),
]
TAG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 \-]*$")
LINK_LABELS = [("github", "GitHub"), ("hf", "Hugging Face")]


def slug(heading):
    return re.sub(r"[^a-z0-9 \-]", "", heading.lower()).replace(" ", "-")


def load():
    papers = json.loads(DATA.read_text(encoding="utf-8"))
    keys = {k for k, _, _ in CATEGORIES}
    seen, errors = set(), []
    for p in papers:
        pid = p.get("id", "?")
        for field in ("id", "title", "date", "category", "tags", "note", "links"):
            if not p.get(field):
                errors.append(f"{pid}: missing {field}")
        if pid in seen:
            errors.append(f"{pid}: duplicate id")
        seen.add(pid)
        if p.get("category") not in keys:
            errors.append(f"{pid}: unknown category {p.get('category')!r}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.get("date", "")):
            errors.append(f"{pid}: date must be YYYY-MM-DD")
        for t in p.get("tags", []):
            if not TAG_RE.match(t):
                errors.append(f"{pid}: bad tag {t!r}")
        links = p.get("links", {})
        if not (links.get("arxiv") or links.get("paper") or links.get("openreview")):
            errors.append(f"{pid}: needs an arxiv, paper or openreview link")
    if errors:
        sys.exit("data/papers.json is invalid:\n  " + "\n  ".join(errors))
    return papers


def entry(p):
    links = p["links"]
    date = p["date"].replace("-", ".")
    if links.get("arxiv"):
        head = f"[arXiv {date}]({links['arxiv']})"
    else:
        head = f"[{p.get('venue') or 'Paper'} {date}]({links.get('paper') or links['openreview']})"
    title = p["title"]
    if p.get("venue") and links.get("arxiv"):
        title += f", *{p['venue']}*"
    refs = [head]
    for key, label in LINK_LABELS:
        if links.get(key):
            refs.append(f"[{label}]({links[key]})")
    star = "🌟" if links.get("github") or links.get("hf") else ""
    return f"- {star}{title} {' '.join(f'[{r}]' for r in refs)}"


def render(papers):
    by_cat = {k: [] for k, _, _ in CATEGORIES}
    for p in sorted(papers, key=lambda p: (p["date"], p["id"]), reverse=True):
        by_cat[p["category"]].append(p)
    latest = max(p["date"] for p in papers)
    with_code = sum(1 for p in papers if p["links"].get("github"))

    out = [f"**{len(papers)} papers** · {with_code} with public code · latest entry {latest}", ""]
    out += ["| Topic | Papers | What it covers |", "|:--|--:|:--|"]
    for key, heading, desc in CATEGORIES:
        out.append(f"| [{heading}](#{slug(heading)}) | {len(by_cat[key])} | {desc} |")
    out.append("")

    must = sorted((p for p in papers if p.get("must_read")), key=lambda p: p["must_read"])
    if must:
        out += ["## 🔥 Must-Read", ""]
        out += [entry(p) for p in must]
        out.append("")
    for key, heading, desc in CATEGORIES:
        out += [f"## {heading}", "", desc, ""]
        out += [entry(p) for p in by_cat[key]]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def main():
    papers = load()
    body = render(papers)
    text = README.read_text(encoding="utf-8")
    pattern = re.compile(r"(<!-- BEGIN:papers -->\n).*?(<!-- END:papers -->)", re.S)
    if not pattern.search(text):
        sys.exit("README.md is missing the BEGIN:papers / END:papers markers")
    new = pattern.sub(lambda m: m.group(1) + body + m.group(2), text)
    charts = {ASSETS / f"trends-{name}.svg": trends.render(papers, CATEGORIES, name) for name in trends.THEMES}
    if "--check" in sys.argv:
        stale = [p.name for p, svg in charts.items() if not p.exists() or p.read_text(encoding="utf-8") != svg]
        if new != text or stale:
            sys.exit("README.md or assets/ is out of date; run python3 scripts/build.py")
        print("README.md is up to date")
        return
    README.write_text(new, encoding="utf-8")
    ASSETS.mkdir(exist_ok=True)
    for path, svg in charts.items():
        path.write_text(svg, encoding="utf-8")
    print("README.md regenerated")


if __name__ == "__main__":
    main()
