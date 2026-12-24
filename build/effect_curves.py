"""Bell curves for effect sizes (24 December 2026).

Dante: "Can you take the review and illustrate effect sizes on a bell curve with digging in the sand and other
non-treatment conditions on the illustrations? Put them throughout the article, as needed. ... Put an example of one
of the strongest effect sizes in broad educational practice on the illustrations."

Each row of a figure is one comparison. The grey curve is the comparison group, labelled with what that group was
doing: no teaching on the subject ("dug in the sand", Dante's phrase of 23 December), the school's usual teaching,
another taught programme, or comparison groups of several kinds. The coloured curve is the taught group, moved by the
effect size. A dashed line on every row marks tutoring at 0.29, the pooled result of randomized trials of tutoring in
Nickow, Oreopoulos and Quan 2023, known to us from its abstract. The "ahead of N in 100" figures are the normal curve's
area below the effect size, and are our arithmetic.

The curves are drawn as if both groups had the same spread and a normal shape. That is the assumption behind the
effect size itself, and real scores do not always fit it.
"""
import math

BENCH = 0.29
KIND = {"sand": "dug in the sand", "usual": "usual teaching", "other": "another programme", "mixed": "mixed comparisons"}
W, H, PADX, BASE, TOP = 360, 96, 8, 70, 14
LO, HI = -3.0, 4.6


def ahead(d):
    return round(50 * (1 + math.erf(d / math.sqrt(2))))


def _x(v):
    return PADX + (v - LO) / (HI - LO) * (W - 2 * PADX)


def _curve(mu):
    pts = []
    for i in range(0, 121):
        v = mu - 3 + 6 * i / 120
        if v < LO or v > HI:
            continue
        y = BASE - (BASE - TOP) * math.exp(-0.5 * (v - mu) ** 2)
        pts.append(f"{_x(v):.1f},{y:.1f}")
    x0 = max(LO, mu - 3)
    x1 = min(HI, mu + 3)
    return f"M{_x(x0):.1f},{BASE} L" + " L".join(pts) + f" L{_x(x1):.1f},{BASE} Z"


def _svg(d, kind, bench):
    left = d < 0
    s = [f'<svg class="ec-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Two bell curves. The taught group is {abs(d):.2f} standard deviations {"below" if left else "above"} the comparison group.">']
    s.append(f'<line class="ec-axis" x1="{PADX}" y1="{BASE}" x2="{W - PADX}" y2="{BASE}"/>')
    s.append(f'<path class="ec-c" d="{_curve(0)}"/>')
    s.append(f'<path class="ec-t" d="{_curve(d)}"/>')
    s.append(f'<line class="ec-cm" x1="{_x(0):.1f}" y1="{TOP}" x2="{_x(0):.1f}" y2="{BASE + 4}"/>')
    s.append(f'<line class="ec-tm" x1="{_x(d):.1f}" y1="{TOP}" x2="{_x(d):.1f}" y2="{BASE + 4}"/>')
    if bench:
        s.append(f'<line class="ec-b" x1="{_x(BENCH):.1f}" y1="4" x2="{_x(BENCH):.1f}" y2="{BASE}"/>')
        s.append(f'<text class="ec-bl" x="{_x(HI) - 2:.1f}" y="11" text-anchor="end">dashed line: tutoring, {BENCH}</text>')
    ca, ta = ("start", "end") if left else ("end", "start")
    off = 3 if not left else -3
    s.append(f'<text class="ec-cl" x="{_x(0) - off:.1f}" y="{BASE + 16}" text-anchor="{ca}">{KIND[kind]}</text>')
    s.append(f'<text class="ec-tl" x="{_x(d) + off:.1f}" y="{BASE + 16}" text-anchor="{ta}">taught</text>')
    s.append("</svg>")
    return "".join(s)


def figure(rows, caption="", bench=True):
    """rows: (d, kind, text). text is the HTML sentence beside the number: what was taught, against what, and the source."""
    out = ['<figure class="ec">']
    for d, kind, text in rows:
        sign = "&minus;" if d < 0 else ""
        n = ahead(d)
        out.append(f'<div class="ec-row"><p class="ec-p"><span class="ec-d">{sign}{abs(d):.2f}</span> {text} '
                   f'The average taught learner is ahead of {n} in 100 of the comparison group.</p>{_svg(d, kind, bench)}</div>')
    if caption:
        out.append(f"<figcaption>{caption}</figcaption>")
    out.append("</figure>")
    return "".join(out)


KEY = ("The grey curve is the comparison group, and the words under it say what that group was doing. The coloured curve is the taught group. "
       "The dashed line is tutoring at 0.29, from randomized trials (Nickow and others 2023).")

CSS = """
/* Bell curves for effect sizes (24 December 2026) */
.ec { margin: 1.2em 0 1.4em; padding: 12px 14px 10px; border: 1px solid var(--line); border-radius: 10px; background: var(--card); }
.ec-row { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 360px); gap: 6px 18px; align-items: center; padding: 6px 0; }
.ec-row + .ec-row { border-top: 1px solid var(--line); }
.ec-p { margin: 0; font-size: 0.95rem; }
.ec-d { font-family: var(--display); font-size: 1.35rem; color: var(--modal); margin-right: 4px; }
.ec-svg { width: 100%; height: auto; display: block; }
.ec-axis { stroke: var(--soft); stroke-width: 1; }
.ec-c { fill: var(--line); stroke: var(--soft); stroke-width: 1; }
.ec-t { fill: var(--modal); fill-opacity: 0.18; stroke: var(--modal); stroke-width: 1.6; }
.ec-cm { stroke: var(--soft); stroke-width: 1; }
.ec-tm { stroke: var(--modal); stroke-width: 1.6; }
.ec-b { stroke: var(--subject); stroke-width: 1.2; stroke-dasharray: 3 3; }
.ec-bl { fill: var(--subject); font-size: 9.5px; font-family: var(--body); }
.ec-cl { fill: var(--soft); font-size: 10.5px; font-family: var(--body); }
.ec-tl { fill: var(--modal); font-size: 10.5px; font-family: var(--body); }
.ec figcaption { font-size: 0.85rem; color: var(--soft); margin-top: 6px; padding-top: 8px; border-top: 1px solid var(--line); }
@media (max-width: 700px) { .ec-row { grid-template-columns: minmax(0, 1fr); } }
"""
