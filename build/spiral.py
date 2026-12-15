"""The legomorphic spiral (15 December 2026): spiral.html, a draft landing page, unlisted until Dante rules on it.

Dante asked for a spiral on the Fibonacci sequence that sets out the major movements of the model, starting with
sounds in the middle and working outward, each one leading to the place on the site that provides it. The seven
movements and their order are our first reading of his model, drawn from the nine chapters of the path and the
All pages groups: sounds, letters, marks, steps, words, parts, families. He has not yet confirmed them.

Scale buttons at the side zoom the drawing to the first k squares (Dante, the same day: "the landing page scales
with some buttons on the side that pick the scale"), so Sounds can fill the view as Families does.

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
    # Three further turns for teachers (Dante, 15 December 2026: lessons, trainings and articles can be built in at
    # higher scales, and the largest square at one scale becomes the centre of the next). What goes in each is our
    # first guess at his meaning.
    ("Lessons", "Each lesson as a row, with what to teach beside it.", "tools.html",
     [("Lesson matrix", "tools.html"), ("Word studies", "studies.html"), ("To print and present", "instructions.html")]),
    ("Training", "Presentations for staff, and how the path meets other programs.", "presentations.html",
     [("Teacher presentations", "presentations.html"), ("Programs and word lists", "connections.html"), ("UFLI Foundations", "ufli.html")]),
    ("Articles", "The reasons behind the site, with their sources.", "explanations.html",
     [("Reasons and sources", "explanations.html"), ("Invented spelling", "invented-spelling.html"), ("How it fits together", "system.html")]),
]
FIB = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
LEARN = 7                                                     # the first seven are the model; the page opens at this scale


def tiling(wide=True):
    """Squares as (x, y, side) in units, the bounding box, and the box around the first k squares for each k.
    Each new square goes on the next side of what is there."""
    order = ["up", "left", "down", "right"] if wide else ["left", "down", "right", "up"]
    sq, boxes = [(0, 0, 1)], [(0, 0, 1, 1)]
    x0, y0, x1, y1 = 0, 0, 1, 1
    for i, s in enumerate(FIB[1:]):
        d = order[i % 4]
        if d == "up": q = (x0, y0 - s, s)
        elif d == "left": q = (x0 - s, y0, s)
        elif d == "down": q = (x0, y1, s)
        else: q = (x1, y0, s)
        sq.append(q)
        x0, y0, x1, y1 = min(x0, q[0]), min(y0, q[1]), max(x1, q[0] + s), max(y1, q[1] + s)
        boxes.append((x0, y0, x1, y1))
    ox, oy = x0, y0
    return ([(x - ox, y - oy, s) for x, y, s in sq], x1 - x0, y1 - y0,
            [(a - ox, b - oy, c - ox, d - oy) for a, b, c, d in boxes])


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
    """Every square is drawn the same way at its own size, so zooming in on a small one shows what a large one shows."""
    sq, W, H, boxes = tiling(wide)
    U = 60                                                   # px per unit in the drawing's own coordinates
    m = 0.04                                                 # margin round a zoomed view, as a share of its longer side
    views = []
    for a, b, c, d in boxes:
        g = m * max(c - a, d - b) * U
        views.append(f"{a * U - g:.1f} {b * U - g:.1f} {(c - a) * U + 2 * g:.1f} {(d - b) * U + 2 * g:.1f}")
    out = [f'<svg class="sp-svg {"sp-wide" if wide else "sp-tall"}" viewBox="{views[-1]}" data-views="{"|".join(views)}" role="img" '
           f'aria-label="A spiral of ten squares, from Sounds in the middle out to Families, then three more for teachers">']
    for i, ((x, y, s), (name, line, href, more)) in enumerate(zip(sq, MOVES)):
        X, Y, S = x * U, y * U, s * U
        f = lambda k: f"{S * k:.2f}"
        out.append(f'<g class="sp-g sp-{i + 1}"><a href="{up}{href}" class="sp-sq"><title>{name}: {html.unescape(line)}</title>'
                   f'<rect x="{X}" y="{Y}" width="{S}" height="{S}" rx="{f(0.02)}" vector-effect="non-scaling-stroke"/>'
                   f'<text class="sp-k" x="{X + S * 0.07:.2f}" y="{Y + S * 0.13:.2f}" font-size="{f(0.06)}">{i + 1}</text>'
                   f'<text class="sp-n" x="{X + S * 0.07:.2f}" y="{Y + S * 0.31:.2f}" font-size="{f(0.15)}">{name}</text></a>')
        yy = Y + S * 0.43
        for label, h2 in more:
            out.append(f'<a href="{up}{h2}" class="sp-more"><text x="{X + S * 0.07:.2f}" y="{yy:.2f}" font-size="{f(0.062)}">{label} &rarr;</text></a>')
            yy += S * 0.105
        out.append("</g>")
    out.append(f'<path class="sp-arc" d="{arcs(sq)}" transform="scale({U})" vector-effect="non-scaling-stroke"/>')
    out.append("</svg>")
    return "".join(out)


CSS = """<style>
.sp-stage { display: grid; grid-template-columns: 9.5em minmax(0, 1fr); gap: 18px; margin: 22px 0 8px; align-items: start; }
.sp-scale { display: grid; gap: 6px; position: sticky; top: 12px; }
.sp-scale b { font-size: 0.78rem; letter-spacing: 0.08em; text-transform: uppercase; color: var(--soft); font-weight: 500; margin-bottom: 2px; }
.sp-scale button { font: inherit; text-align: left; padding: 8px 12px; border-radius: 10px; border: 1px solid var(--line); background: var(--card); color: var(--ink); cursor: pointer; display: flex; gap: 8px; }
.sp-scale button i { font-style: normal; color: var(--soft); min-width: 1em; }
.sp-scale button[aria-pressed="true"] { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.sp-scale button[aria-pressed="true"] i { color: var(--paper); }
.sp-fig { margin: 0; border: 1px solid var(--line); border-radius: 12px; background: color-mix(in srgb, var(--card) 45%, var(--paper)); overflow: hidden; }
.sp-svg { width: 100%; height: min(72vh, 660px); display: block; }
.sp-tall { display: none; }
@media (max-width: 700px) {
  .sp-stage { grid-template-columns: minmax(0, 1fr); }
  .sp-scale { position: static; grid-template-columns: repeat(4, minmax(0, 1fr)); } .sp-scale .sp-t { margin-top: 2px; }
  .sp-scale b { grid-column: 1 / -1; } .sp-scale button { padding: 7px 8px; font-size: 0.85rem; gap: 5px; }
  .sp-wide { display: none; } .sp-tall { display: block; height: min(70vh, 560px); }
}
.sp-sq rect { fill: var(--card); stroke: var(--line); stroke-width: 2; transition: fill 0.15s; }
.sp-1 rect, .sp-2 rect { fill: color-mix(in srgb, var(--verb) 22%, var(--card)); }
.sp-3 rect { fill: color-mix(in srgb, var(--verb) 12%, var(--card)); }
.sp-4 rect { fill: color-mix(in srgb, var(--subject) 13%, var(--card)); }
.sp-5 rect { fill: color-mix(in srgb, var(--subject) 7%, var(--card)); }
.sp-6 rect { fill: color-mix(in srgb, var(--modal) 9%, var(--card)); }
.sp-7 rect { fill: color-mix(in srgb, var(--modal) 4%, var(--card)); }
.sp-8 rect { fill: color-mix(in srgb, var(--ink) 5%, var(--card)); }
.sp-9 rect { fill: color-mix(in srgb, var(--ink) 3%, var(--card)); }
.sp-10 rect { fill: var(--card); }
.sp-scale .sp-t { margin-top: 8px; }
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

# The scale buttons zoom the drawing to the first k squares. Without the script the whole spiral shows and the
# buttons stay hidden. The last scale chosen is kept for the visit only.
JS = """<script>(() => {
  const bar = document.querySelector('.sp-scale'); if (!bar) return;
  const svgs = [...document.querySelectorAll('.sp-svg')], btns = [...bar.querySelectorAll('button')];
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cur = new Map();
  const go = (k, jump) => {
    btns.forEach(b => b.setAttribute('aria-pressed', String(+b.dataset.k === k)));
    try { sessionStorage.setItem('spiral-scale', k); } catch (e) {}
    svgs.forEach(s => {
      const to = s.dataset.views.split('|')[k - 1].split(' ').map(Number);
      const from = (s.getAttribute('viewBox') || '').split(' ').map(Number);
      cancelAnimationFrame(cur.get(s));
      if (jump || still || from.length !== 4) { s.setAttribute('viewBox', to.join(' ')); return; }
      const t0 = performance.now(), ms = 550;
      const step = now => {
        let t = Math.min(1, (now - t0) / ms); t = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
        // sizes move on a log scale so the zoom feels even from the smallest square to the largest
        const w = Math.exp(Math.log(from[2]) + (Math.log(to[2]) - Math.log(from[2])) * t), r = (w - from[2]) / ((to[2] - from[2]) || 1);
        const u = to[2] === from[2] ? t : r;
        s.setAttribute('viewBox', from.map((v, i) => (v + (to[i] - v) * u).toFixed(2)).join(' '));
        if (t < 1) cur.set(s, requestAnimationFrame(step));
      };
      cur.set(s, requestAnimationFrame(step));
    });
  };
  btns.forEach(b => b.addEventListener('click', () => go(+b.dataset.k)));
  bar.hidden = false;
  let k = +bar.dataset.open; try { k = +sessionStorage.getItem('spiral-scale') || k; } catch (e) {}
  go(Math.min(Math.max(k, 1), btns.length), true);
})();</script>"""


def write(OUT, door_page, X):
    items = "".join(
        f'<li><span class="k">{i}</span><b><a href="{href}">{name}</a></b><span>{line}</span>'
        f'<span class="m">{"".join(f"<a href={chr(34)}{h2}{chr(34)}>{label}</a>" for label, h2 in more)}</span></li>'
        for i, (name, line, href, more) in enumerate(MOVES, 1))
    btn = lambda i, name: f'<button type="button" data-k="{i}" aria-pressed="{"true" if i == LEARN else "false"}"><i>{i}</i>{name}</button>'
    scale = ("".join(btn(i, m[0]) for i, m in enumerate(MOVES[:LEARN], 1)) + '<b class="sp-t">For teachers</b>'
             + "".join(btn(i, m[0]) for i, m in enumerate(MOVES[LEARN:], LEARN + 1)))
    body = f"""{CSS}<section class="hero"><div class="wrap">
<h1>The legomorphic spiral</h1>
<p class="lead">Start in the middle with sounds and work outward. Each square is one part of the site, and each is built on the ones inside it. Pick a scale to zoom in or out, then choose a square to go there.</p>
<div class="sp-stage"><div class="sp-scale" role="group" aria-label="Scale: how far out the picture shows" data-open="{LEARN}" hidden><b>Scale</b>{scale}</div>
<figure class="sp-fig">{svg(True)}{svg(False)}</figure></div>
<p class="sub t-only">The squares grow as the Fibonacci numbers do: each side is the sum of the two before it. Every square is drawn the same way at its own size, so each scale shows the same kind of picture. The sizes draw the order. They make no claim about how much there is to learn at each turn.</p>
<p class="sub t-only">The first seven squares are the model. Three more lie outside them for teachers: lessons, training and articles. At each scale the largest square is the way in, and at the next scale it sits nearer the middle.</p>
</div></section>

<section class="about" id="turns"><div class="wrap">
<h2>The turns, from the middle out</h2>
<ol class="sp-list">{items}</ol>
<p class="sub t-only">A learner does not have to finish one turn to look at the next. A teacher can read a family&rsquo;s word flow aloud long before the learner can spell its words.</p>
</div></section>{JS}"""
    door_page("spiral", "The legomorphic spiral · Sounds and Words, Assembled",
              "A map of the site as a spiral: sounds in the middle, then letters, marks, steps, words, parts and families.", body)
