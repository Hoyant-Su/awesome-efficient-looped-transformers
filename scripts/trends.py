"""Draw the "Trends in the collection" charts as static SVG.

Called by build.py. One SVG per colour theme, three panels each:
papers by month, papers by topic, and
recurring terms in paper titles. No third-party dependencies.
"""
import re
from collections import Counter
from html import escape

THEMES = {
    "light": {"panel": "#f6f8fa", "ink": "#191919", "muted": "#666666",
              "bar": "#708DB4", "partial": "#BCC9DC", "track": "#e3e6ea", "line": "#2F4A73"},
    "dark": {"panel": "#161b22", "ink": "#efefef", "muted": "#9c9c9c",
             "bar": "#708DB4", "partial": "#3E4F68", "track": "#2a3038", "line": "#C9D7EA"},
}
W = 840          # drawing width
PAD = 24         # panel inner padding
GAP = 20         # space between panels
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

# Words that say "this is a looped-model paper" or carry no topic.
STOP = set("""a an and are as at be before beyond by can do does for from how in into is it its more
not of on one or over than that the their them there to under up via what when where which why with
without your you we all any each every only towards toward using use new
loop loops looped looping transformer transformers model models language lm lms llm llms
recurrent recursive recursion recurrence depth deep learning neural network networks
efficient efficiency fast faster better large small tiny study empirical analysis approach
method framework simple law laws learned learn towards beyond""".split())
MERGE = {"caches": "cache", "caching": "cache", "kv-cache": "kv cache", "tokens": "token",
         "experts": "expert", "mixture-of-experts": "moe", "quantizing": "quantization",
         "scale": "scaling", "scalable": "scaling", "computation": "compute", "computational": "compute", "decoder": "decoding", "decoders": "decoding",
         "speculating": "speculative", "self-speculative": "speculative", "exits": "exit",
         "halting": "halt", "laws": "law", "trained": "training", "train": "training",
         "pretrained": "pretraining", "pre-trained": "pretraining", "retrofitted": "retrofitting",
         "adaptively": "adaptive", "parallelizing": "parallel", "parallelized": "parallel",
         "diffusion": "diffusion", "serving": "serving", "compressing": "compression"}


def title_terms(title):
    """Distinct content words of a title, lightly normalised."""
    text = title.lower().replace("key-value", "kv").replace("kv cache", "kv-cache")
    words = re.findall(r"[a-z][a-z\-]*[a-z]|[a-z]", text)
    out = set()
    for w in words:
        w = MERGE.get(w, w)
        if len(w) > 2 and w not in STOP:
            out.add(w)
    return out


def month_add(ym, n):
    y, m = int(ym[:4]), int(ym[5:7]) + n
    y, m = y + (m - 1) // 12, (m - 1) % 12 + 1
    return f"{y:04d}-{m:02d}"


class Panel:
    """Collects SVG fragments for one panel and tracks its height."""

    def __init__(self, theme, title, subtitle):
        self.t = theme
        self.parts = [f'<text x="{PAD}" y="34" font-size="20" fill="{theme["ink"]}">{escape(title)}</text>']
        if subtitle:
            self.parts.append(f'<text x="{PAD}" y="56" font-size="13" fill="{theme["muted"]}">'
                              f'{escape(subtitle)}</text>')
        self.y = 76 if subtitle else 58

    def text(self, x, y, s, size=14, fill=None, anchor="start"):
        fill = fill or self.t["ink"]
        self.parts.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" '
                          f'text-anchor="{anchor}">{escape(str(s))}</text>')

    def rect(self, x, y, w, h, fill, r=4):
        self.parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" '
                          f'rx="{r}" fill="{fill}"/>')

    def svg(self, top):
        h = self.y + PAD - 8
        body = "\n".join(self.parts)
        return (f'<g transform="translate(0,{top})">\n'
                f'<rect width="{W}" height="{h}" rx="6" fill="{self.t["panel"]}"/>\n{body}\n</g>'), h


def hbar_panel(theme, title, subtitle, rows, total, label_w=400):
    """rows: (label, count). Bars share one scale; value and share printed at right."""
    p = Panel(theme, title, subtitle)
    x0, x1 = PAD + label_w, W - PAD - 110
    top = max(c for _, c in rows)
    for label, count in rows:
        p.text(PAD, p.y + 13, label, 15)
        p.rect(x0, p.y, x1 - x0, 14, theme["track"])
        p.rect(x0, p.y, (x1 - x0) * count / top, 14, theme["bar"])
        p.text(W - PAD, p.y + 13, f"{count} ({100 * count / total:.1f}%)", 15, anchor="end")
        p.y += 34
    p.y -= 12
    return p


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def nice_step(top, lines=4):
    """Smallest 1/2/5 x 10^k step that covers `top` in at most `lines` steps."""
    step = 1
    while True:
        for mult in (1, 2, 5):
            if step * mult * lines >= top:
                return step * mult
        step *= 10


def month_name(ym):
    return f"{MONTHS[int(ym[5:7]) - 1]} {ym[:4]}"


def month_panel(theme, papers, latest):
    months = [month_add(latest[:7], -i) for i in range(11, -1, -1)]
    counts = Counter(q["date"][:7] for q in papers)
    p = Panel(theme, "Papers in this list by month", "")

    # Legend: bar swatch, line sample, and the partial-month note at the right.
    ly = p.y + 2
    p.rect(PAD, ly - 10, 22, 11, theme["bar"], r=2)
    p.text(PAD + 30, ly, "Monthly count", 12, theme["muted"])
    lx = PAD + 138
    p.parts.append(f'<line x1="{lx}" y1="{ly - 4.5}" x2="{lx + 22}" y2="{ly - 4.5}" '
                   f'stroke="{theme["line"]}" stroke-width="3.5" stroke-linecap="round"/>')
    p.text(lx + 30, ly, "3-month trailing average", 12, theme["muted"])
    p.rect(W - PAD - 134, ly - 10, 22, 11, theme["partial"], r=2)
    p.text(W - PAD, ly, f"{month_name(months[-1])} is partial", 12, theme["muted"], anchor="end")

    # Plot area with a labelled y axis.
    left, right = PAD + 34, W - PAD
    plot_top, height = p.y + 26, 150
    base = plot_top + height
    step = nice_step(max(counts[m] for m in months) or 1)
    top = step * 4
    for k in range(5):
        y = base - height * k / 4
        p.parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" '
                       f'stroke="{theme["track"]}" stroke-width="1"/>')
        p.text(left - 8, y + 4, step * k, 11, theme["muted"], anchor="end")

    slot = (right - left) / len(months)

    def centre(i):
        return left + slot * (i + 0.5)

    for i, m in enumerate(months):
        n = counts[m]
        h = height * n / top
        fill = theme["partial"] if m == latest[:7] else theme["bar"]
        if n:
            p.rect(centre(i) - 19, base - h, 38, h, fill, r=3)
            if h > 3:   # square the bottom so the bar sits on the baseline
                p.rect(centre(i) - 19, base - 3, 38, 3, fill, r=0)
        p.text(centre(i), base + 18, MONTHS[int(m[5:7]) - 1], 12, theme["muted"], anchor="middle")
        p.parts.append(f'<text x="{centre(i):.1f}" y="{base + 37:.1f}" font-size="14" font-weight="600" '
                       f'fill="{theme["ink"]}" text-anchor="middle">{n}</text>')

    # Trailing three-month average over complete months only.
    pts = []
    for i, m in enumerate(months[:-1]):
        avg = sum(counts[month_add(m, -k)] for k in range(3)) / 3
        pts.append((centre(i), base - height * avg / top))
    path = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    p.parts.append(f'<polyline points="{path}" fill="none" stroke="{theme["line"]}" stroke-width="3.5" '
                   f'stroke-linejoin="round" stroke-linecap="round"/>')
    ex, ey = pts[-1]
    p.parts.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="6" fill="{theme["line"]}" '
                   f'stroke="{theme["panel"]}" stroke-width="2"/>')

    p.y = base + 46
    return p


def terms_panel(theme, papers, latest):
    # Three periods: before this year, this year up to the last full quarter,
    # and the last full quarter extended through the current, partial month.
    end = month_add(latest[:7], -1)
    year = end[:4]
    windows = [("0000-00", f"{int(year) - 1}-12", f"Up to {int(year) - 1}"),
               (f"{year}-01", month_add(end, -3), None),
               (month_add(end, -2), latest[:7], None)]
    p = Panel(theme, "Recurring terms in paper titles",
              "Share of titles in each period that contain the term · the latest month is partial")
    col = (W - 2 * PAD) / 3
    rows = 8
    for i, (lo, hi, name) in enumerate(windows):
        group = [q for q in papers if lo <= q["date"][:7] <= hi]
        x = PAD + col * i
        p.text(x, p.y + 12, name or f"{lo} to {hi}", 15)
        p.text(x, p.y + 30, f"{len(group)} papers", 12, theme["muted"])
        freq = Counter(t for q in group for t in title_terms(q["title"]))
        ranked = sorted((kv for kv in freq.items() if kv[1] >= 3), key=lambda kv: (-kv[1], kv[0]))[:rows]
        top = ranked[0][1] if ranked else 1
        for j, (term, n) in enumerate(ranked):
            y = p.y + 62 + 30 * j
            size = 14 + 7 * n / top
            p.text(x, y, {"moe": "MoE", "kv cache": "KV cache"}.get(term, term), round(size, 1), theme["ink"])
            p.text(x + col - 36, y, f"{100 * n / len(group):.0f}%", 13, theme["muted"], anchor="end")
    p.y += 62 + 30 * (rows - 1) + 14
    return p


def render(papers, categories, theme_name):
    theme = THEMES[theme_name]
    latest = max(q["date"] for q in papers)
    by_cat = Counter(q["category"] for q in papers)
    panels = [
        month_panel(theme, papers, latest),
        hbar_panel(theme, "Papers by topic",
                   f"{len(papers)} papers · each paper is counted once, under its main contribution",
                   [(heading.split(":")[0], by_cat[key]) for key, heading, _ in categories], len(papers)),
        terms_panel(theme, papers, latest),
    ]
    out, y = [], 0
    for panel in panels:
        g, h = panel.svg(y)
        out.append(g)
        y += h + GAP
    height = y - GAP
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" '
            f'height="{height}" font-family="{FONT}" role="img" '
            f'aria-label="Trends in the collection: papers by month, papers by topic, '
            f'and recurring title terms">\n' + "\n".join(out) + "\n</svg>\n")
