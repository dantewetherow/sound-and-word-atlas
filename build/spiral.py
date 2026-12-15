"""The legomorphic spiral (15 December 2026): spiral.html, a draft landing page, unlisted until Dante rules on it.

Dante asked for a spiral on the Fibonacci sequence that sets out the major movements of the model, starting with
sounds in the middle and working outward, each one leading to the place on the site that provides it. The seven
movements and their order are our first reading of his model, drawn from the nine chapters of the path and the
All pages groups: sounds, letters, marks, steps, words, parts, families. He has not yet confirmed them.

The squares are sides 1, 1, 2, 3, 5, 8, 13, laid as the usual Fibonacci tiling: wide (21 by 13) on a wide screen and
tall (13 by 21) on a narrow one. A quarter circle in each square joins up as the spiral. The sizes draw the order and
claim nothing about how much there is to learn at each turn; the page says so."""
import html

# (name, the line under it, the main page, more places)
MOVES = [
    ("Sounds", "Say each sound and feel how the mouth makes it.", "vowels.html",
     [("Vowels", "vowels.html"), ("Consonant contrasts", "contrasts.html")]),
    ("Letters", "The alphabet: each letter&rsquo;s name and its sounds.", "letters.html",
     [("The alphabet", "letters.html"), ("Letter drill", "letter-drill.html"), ("Letter teams", "teams.html")]),
    ("Marks", "Marks drawn on a word show what each letter is doing.", "notations.html",
     [("The marks", "notations.html"), ("How it fits together", "system.html")]),
    ("Steps", "47 lessons in order, one spelling at a time.", "tools.html",
     [("Lesson matrix", "tools.html"), ("All the steps", "progressions.html"), ("Finding a starting step", "placement.html")]),
    ("Words", "Walk through a word, then read it and spell it.", "walk.html",
     [("Word walk", "walk.html"), ("Spelling lists", "lists/index.html"), ("Word drill", "word-drill.html"),
      ("Spelling drill", "spelling-drill.html"), ("Collections", "explorations.html")]),
    ("Parts", "Prefixes, suffixes and bases, and the sums that join them.", "parts.html",
     [("Parts dictionary", "parts.html"), ("Word flows", "parts.html#flows"), ("Word studies", "studies.html")]),
    ("Families", "Words that share a root, with their history.", "derivations.html",
     [("Word families", "derivations.html"), ("Word trees", "trees.html"), ("Word flows", "parts.html#flows")]),
]
FIB = [1, 1, 2, 3, 5, 8, 13]


def tiling(wide=True):
    """Squares as (x, y, side) in units, and the bounding box. Each new square goes on the next side of what is there."""
    order = ["up", "left", "down", "right"] if wide else ["left", "down", "right", "up"]
    sq = [(0, 0, 1)]
    x0, y0, x1, y1 = 0, 0, 1, 1
    for i, s in enumerate(FIB[1:]):
        d = order[i % 4]
        if d == "up": q = (x0, y0 - s, s)
        elif d == "left": q = (x0 - s, y0, s)
        elif d == "down": q = (x0, y1, s)
        else: q = (x1, y0, s)
        sq.append(q)
        x0, y0, x1, y1 = min(x0, q[0]), min(y0, q[1]), max(x1, q[0] + s), max(y1, q[1] + s)
    return [(x - x0, y - y0, s) for x, y, s in sq], x1 - x0, y1 - y0


def arcs(sq):
    """One quarter circle per square, joined end to end, as SVG path data in units."""
    corners = lambda q: [(q[0], q[1]), (q[0] + q[2], q[1]), (q[0] + q[2], q[1] + q[2]), (q[0], q[1] + q[2])]
    cx = sum(q[0] + q[2] / 2 for q in sq[:2]) / 2
    cy = sum(q[1] + q[2] / 2 for q in sq[:2]) / 2
    for start in corners(sq[0]):
        p, d, ok = start, f"M{start[0]} {start[1]}", True
        for q in sq:
            cs = corners(q)
            if p not in cs: ok = False; break
            e = cs[(cs.index(p) + 2) % 4]
            c = min([(p[0], e[1]), (e[0], p[1])], key=lambda c: (c[0] - cx) ** 2 + (c[1] - cy) ** 2)
            cross = (p[0] - c[0]) * (e[1] - c[1]) - (p[1] - c[1]) * (e[0] - c[0])
            d += f" A{q[2]} {q[2]} 0 0 {1 if cross > 0 else 0} {e[0]} {e[1]}"
            p = e
        if ok: return d
    return ""


def svg(wide, up=""):
    sq, W, H = tiling(wide)
    U = 60                                                   # px per unit in the drawing's own coordinates
    out = [f'<svg class="sp-svg {"sp-wide" if wide else "sp-tall"}" viewBox="-2 -2 {W * U + 4} {H * U + 4}" role="img" '
           f'aria-label="A spiral of seven squares, from Sounds in the middle out to Families">']
    for i, ((x, y, s), (name, line, href, more)) in enumerate(zip(sq, MOVES)):
        X, Y, S = x * U, y * U, s * U
        out.append(f'<a href="{up}{href}" class="sp-sq sp-{i + 1}"><title>{name}: {html.unescape(line)}</title>'
                   f'<rect x="{X}" y="{Y}" width="{S}" height="{S}" rx="6"/>')
        if s == 1:
            out.append(f'<text class="sp-n" x="{X + S / 2}" y="{Y + S / 2 + 2}" text-anchor="middle" dominant-baseline="middle" font-size="13">{name}</text></a>')
            continue
        fs = {2: 22, 3: 28, 5: 38, 8: 50, 13: 64}[s]
        out.append(f'<text class="sp-k" x="{X + 14}" y="{Y + 12 + fs * 0.42}" font-size="{max(11, fs * 0.36):.0f}">{i + 1}</text>')
        out.append(f'<text class="sp-n" x="{X + 14}" y="{Y + 16 + fs * 1.5}" font-size="{fs}">{name}</text></a>')
        if s >= 3:
            ls = {3: 12, 5: 17, 8: 21, 13: 25}[s]
            yy = Y + 16 + fs * 1.5 + ls * 1.9
            for label, h2 in more[: {3: 2, 5: 5, 8: 3, 13: 3}[s]]:
                out.append(f'<a href="{up}{h2}" class="sp-more"><text x="{X + 14}" y="{yy:.0f}" font-size="{ls}">{label} &rarr;</text></a>')
                yy += ls * 1.75
    out.append(f'<path class="sp-arc" d="{arcs(sq)}" transform="scale({U})" vector-effect="non-scaling-stroke"/>')
    out.append("</svg>")
    return "".join(out)


CSS = """<style>
.sp-fig { margin: 22px 0 8px; }
.sp-svg { width: 100%; height: auto; display: block; }
.sp-tall { display: none; max-width: 520px; margin: 0 auto; }
@media (max-width: 700px) { .sp-wide { display: none; } .sp-tall { display: block; } }
.sp-sq rect { fill: var(--card); stroke: var(--line); stroke-width: 2; transition: fill 0.15s; }
.sp-1 rect, .sp-2 rect { fill: color-mix(in srgb, var(--verb) 22%, var(--card)); }
.sp-3 rect { fill: color-mix(in srgb, var(--verb) 12%, var(--card)); }
.sp-4 rect { fill: color-mix(in srgb, var(--subject) 13%, var(--card)); }
.sp-5 rect { fill: color-mix(in srgb, var(--subject) 7%, var(--card)); }
.sp-6 rect { fill: color-mix(in srgb, var(--modal) 9%, var(--card)); }
.sp-7 rect { fill: color-mix(in srgb, var(--modal) 4%, var(--card)); }
.sp-sq:hover rect, .sp-sq:focus-visible rect { fill: color-mix(in srgb, var(--modal) 20%, var(--card)); }
.sp-svg a { text-decoration: none; }
.sp-n { font-family: var(--display); font-weight: 600; fill: var(--ink); }
.sp-k { font-family: var(--body); fill: var(--soft); }
.sp-more text { font-family: var(--body); fill: var(--soft); }
.sp-more:hover text, .sp-more:focus-visible text { fill: var(--modal); text-decoration: underline; }
.sp-arc { fill: none; stroke: var(--verb); stroke-width: 2.5; stroke-linecap: round; opacity: 0.75; pointer-events: none; }
.sp-list { list-style: none; padding: 0; margin: 18px 0 0; display: grid; gap: 10px; }
.sp-list li { background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; display: grid; grid-template-columns: 2.2em minmax(0, 1fr); gap: 2px 8px; }
.sp-list .k { grid-row: span 3; font-family: var(--display); font-size: 1.5rem; color: var(--soft); }
.sp-list b a { font-family: var(--display); font-size: 1.25rem; color: var(--ink); text-decoration: none; }
.sp-list b a:hover { text-decoration: underline; }
.sp-list span { color: var(--soft); }
.sp-list .m a { margin-right: 14px; display: inline-block; }
</style>"""


def write(OUT, door_page, X):
    items = "".join(
        f'<li><span class="k">{i}</span><b><a href="{href}">{name}</a></b><span>{line}</span>'
        f'<span class="m">{"".join(f"<a href={chr(34)}{h2}{chr(34)}>{label}</a>" for label, h2 in more)}</span></li>'
        for i, (name, line, href, more) in enumerate(MOVES, 1))
    body = f"""{CSS}<section class="hero"><div class="wrap">
<h1>The legomorphic spiral</h1>
<p class="lead">Start in the middle with sounds and work outward. Each square is one part of the site, and each is built on the ones inside it. Choose a square to go there.</p>
<figure class="sp-fig">{svg(True)}{svg(False)}</figure>
<p class="sub t-only">The squares grow as the Fibonacci numbers do: each side is the sum of the two before it. The sizes draw the order. They make no claim about how much there is to learn at each turn.</p>
</div></section>

<section class="about" id="turns"><div class="wrap">
<h2>The seven turns, from the middle out</h2>
<ol class="sp-list">{items}</ol>
<p class="sub t-only">A learner does not have to finish one turn to look at the next. A teacher can read a family&rsquo;s word flow aloud long before the learner can spell its words.</p>
</div></section>"""
    door_page("spiral", "The legomorphic spiral · Sounds and Words, Assembled",
              "A map of the site as a spiral: sounds in the middle, then letters, marks, steps, words, parts and families.", body)
