"""The legomorphic spiral (15 December 2026): spiral.html, a draft landing page, unlisted until Dante rules on it.

Dante asked for a spiral on the Fibonacci sequence that sets out the major movements of the model, starting with
sounds in the middle and working outward, each one leading to the place on the site that provides it. His rulings
the same day:

  * the movements are the linguistic levels (phone, phoneme, morpheme, word, sentence, meaning), not the parts of
    the site. The first draft used the parts of the site (sounds, letters, marks, steps, words, parts, families);
  * scale buttons at the side zoom the drawing, and the side bar may come to replace the top bar;
  * lessons, trainings and articles can be built in at higher scales, the largest square at one scale becoming
    the centre of the next;
  * each level may break into seven blocks of its own, shown when the level is chosen.

Two things here are ours and not yet his. Grapheme is drawn as the third square so that the spelling pages have a
place; on the How it fits together page, and in his own account, spelling is a system beside the levels and not a
level. And only Phoneme has its seven blocks so far, as a test with real pages; the seven are our guess.

The squares are sides 1, 1, 2, 3, 5, 8, 13 and on, laid as the usual Fibonacci tiling: wide on a wide screen, tall on
a narrow one. A quarter circle in each square joins up as the spiral. Every square is drawn the same way at its own
size, and a level's seven blocks are the same tiling again inside its square. The sizes draw the order and claim
nothing about how much there is to learn at each turn; the page says so."""
import html

# (name, the line under it, the main page, more places, its seven blocks or None)
MOVES = [
    ("Phone", "A speech sound, as the mouth makes it.", "contrasts.html",
     [("Voice on, voice off", "contrasts.html#voice"), ("Stop or flow", "contrasts.html#stop"), ("Where in the mouth", "contrasts.html#where")], None),
    ("Phoneme", "A sound that tells one word from another.", "vowels.html",
     [("Vowels", "vowels.html"), ("Consonant contrasts", "contrasts.html")],
     [("Short and long", "vowels.html"), ("Every vowel sound", "vowels.html#sounds"), ("Voice on, voice off", "contrasts.html#voice"),
      ("Stop or flow", "contrasts.html#stop"), ("Where in the mouth", "contrasts.html#where"),
      ("One sound changes the word", "word-drill.html"), ("Sounds in beats", "syllables.html")]),
    ("Grapheme", "The letter or letters that spell a sound.", "letters.html",
     [("The alphabet", "letters.html"), ("Letter teams", "teams.html"), ("The marks", "notations.html"), ("The steps", "tools.html"), ("Letter drill", "letter-drill.html")], None),
    ("Morpheme", "A part of a word that carries meaning.", "parts.html",
     [("Parts dictionary", "parts.html"), ("Word flows", "parts.html#flows"), ("Parts in the lessons", "parts-lessons.html")], None),
    ("Word", "A whole word: walk through it, read it, spell it.", "walk.html",
     [("Word walk", "walk.html"), ("Spelling lists", "lists/index.html"), ("Word drill", "word-drill.html"),
      ("Spelling drill", "spelling-drill.html"), ("Word trees", "trees.html")], None),
    ("Sentence", "Words in order, saying something.", "constructions.html",
     [("Build a sentence", "constructions.html#build"), ("From a claim to a question", "constructions.html#flip")], None),
    ("Meaning", "What the words are about.", "derivations.html",
     [("Families by meaning", "derivations.html"), ("Word studies", "studies.html"), ("Collections", "explorations.html")], None),
    # Three further turns for teachers. What goes in each is our first guess at his meaning.
    ("Lessons", "Each lesson as a row, with what to teach beside it.", "tools.html",
     [("Lesson matrix", "tools.html"), ("All the steps", "progressions.html"), ("To print and present", "instructions.html")], None),
    ("Training", "Presentations for staff, and how the path meets other programs.", "presentations.html",
     [("Teacher presentations", "presentations.html"), ("Programs and word lists", "connections.html"), ("UFLI Foundations", "ufli.html")], None),
    ("Articles", "The reasons behind the site, with their sources.", "explanations.html",
     [("Reasons and sources", "explanations.html"), ("Invented spelling", "invented-spelling.html"), ("How it fits together", "system.html")], None),
]
FIB = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
LEARN = 7                                                     # the first seven are the model; the page opens at this scale
U = 60                                                        # px per unit in the drawing's own coordinates
MARGIN = 0.04                                                 # round a zoomed view, as a share of its longer side


def tiling(n, wide=True):
    """The first n squares as (x, y, side) in units, the size of the whole, and the box round the first k for each k.
    Each new square goes on the next side of what is there."""
    order = ["up", "left", "down", "right"] if wide else ["left", "down", "right", "up"]
    sq, boxes = [(0, 0, 1)], [(0, 0, 1, 1)]
    x0, y0, x1, y1 = 0, 0, 1, 1
    for i, s in enumerate(FIB[1:n]):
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


def view(a, b, c, d):
    """A viewBox round the box (a, b)-(c, d), given in px, with a margin."""
    g = MARGIN * max(c - a, d - b)
    return f"{a - g:.2f} {b - g:.2f} {c - a + 2 * g:.2f} {d - b + 2 * g:.2f}"


def wrap(name, n=11):
    """A name broken into lines of about n letters, for a block too narrow to hold it on one."""
    lines, cur = [], ""
    for w in name.split():
        if cur and len(cur) + 1 + len(w) > n: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return lines + [cur]


def blocks(X, Y, S, k, subs, up):
    """A level's seven blocks: the same tiling again, laid inside the level's square under its name.
    Returns the drawing and the zoom view for each block."""
    sq, W, H, boxes = tiling(len(subs), True)
    u = S * 0.86 / W                                          # px per unit of the small tiling
    ox, oy = X + S * 0.07, Y + S * 0.40
    out, views = [], []
    for j, ((x, y, s), (name, href)) in enumerate(zip(sq, subs), 1):
        bx, by, bs = ox + x * u, oy + y * u, s * u
        lines = wrap(name)
        fs = bs * min(0.15, 0.80 / max(len(l) for l in lines) / 0.56)
        out.append(f'<g class="sp-b sp-b{j}"><a href="{up}{href}" class="sp-sq"><title>{k}.{j} {name}</title>'
                   f'<rect x="{bx:.2f}" y="{by:.2f}" width="{bs:.2f}" height="{bs:.2f}" rx="{bs * 0.03:.2f}" vector-effect="non-scaling-stroke"/>'
                   f'<text class="sp-k" x="{bx + bs * 0.08:.2f}" y="{by + bs * 0.15:.2f}" font-size="{bs * 0.07:.2f}">{k}.{j}</text>'
                   + "".join(f'<text class="sp-n" x="{bx + bs * 0.08:.2f}" y="{by + bs * 0.33 + i * fs * 1.15:.2f}" font-size="{fs:.2f}">{l}</text>'
                             for i, l in enumerate(lines)) + "</a></g>")
    out.append(f'<path class="sp-arc sp-arc2" d="{arcs(sq)}" transform="translate({ox:.2f} {oy:.2f}) scale({u:.4f})" vector-effect="non-scaling-stroke"/>')
    for a, b, c, d in boxes:
        views.append(view(ox + a * u, oy + b * u, ox + c * u, oy + d * u))
    return "".join(out), views


def svg(wide, up=""):
    """Every square is drawn the same way at its own size, so zooming in on a small one shows what a large one shows."""
    sq, W, H, boxes = tiling(len(MOVES), wide)
    views = [view(a * U, b * U, c * U, d * U) for a, b, c, d in boxes]
    body, sub = [], []
    for i, ((x, y, s), (name, line, href, more, subs)) in enumerate(zip(sq, MOVES), 1):
        X, Y, S = x * U, y * U, s * U
        f = lambda k: f"{S * k:.2f}"
        body.append(f'<g class="sp-g sp-{i}"><a href="{up}{href}" class="sp-sq"><title>{name}: {html.unescape(line)}</title>'
                    f'<rect x="{X}" y="{Y}" width="{S}" height="{S}" rx="{f(0.02)}" vector-effect="non-scaling-stroke"/>'
                    f'<text class="sp-k" x="{X + S * 0.07:.2f}" y="{Y + S * 0.13:.2f}" font-size="{f(0.06)}">{i}</text>'
                    f'<text class="sp-n" x="{X + S * 0.07:.2f}" y="{Y + S * 0.31:.2f}" font-size="{f(0.15)}">{name}</text></a>')
        if subs:
            drawn, vs = blocks(X, Y, S, i, subs, up)
            body.append(drawn)
            sub.append(f"{i}:" + "|".join(vs))
        else:
            yy = Y + S * 0.43
            for label, h2 in more:
                body.append(f'<a href="{up}{h2}" class="sp-more"><text x="{X + S * 0.07:.2f}" y="{yy:.2f}" font-size="{f(0.062)}">{label} &rarr;</text></a>')
                yy += S * 0.105
        body.append("</g>")
    return (f'<svg class="sp-svg {"sp-wide" if wide else "sp-tall"}" viewBox="{views[LEARN - 1]}" data-views="{"|".join(views)}" '
            f'data-sub="{";".join(sub)}" role="img" aria-label="A spiral of squares, from Phone in the middle out to Meaning, then three more for teachers">'
            + "".join(body) + f'<path class="sp-arc" d="{arcs(sq)}" transform="scale({U})" vector-effect="non-scaling-stroke"/></svg>')


CSS = """<style>
.sp-stage { display: grid; grid-template-columns: 11.5em minmax(0, 1fr); gap: 18px; margin: 22px 0 8px; align-items: start; }
.sp-scale { display: grid; gap: 6px; position: sticky; top: 12px; }
.sp-scale b { font-size: 0.78rem; letter-spacing: 0.08em; text-transform: uppercase; color: var(--soft); font-weight: 500; margin-bottom: 2px; }
.sp-scale .sp-t { margin-top: 8px; }
.sp-scale button { font: inherit; text-align: left; padding: 8px 12px; border-radius: 10px; border: 1px solid var(--line); background: var(--card); color: var(--ink); cursor: pointer; display: flex; gap: 8px; }
.sp-scale button i { font-style: normal; color: var(--soft); min-width: 1em; }
.sp-scale button[aria-pressed="true"] { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.sp-scale button[aria-pressed="true"] i { color: var(--paper); }
.sp-subs { display: grid; gap: 4px; margin: 0 0 4px 14px; padding-left: 10px; border-left: 2px solid var(--line); }
.sp-subs[hidden] { display: none; }
.sp-subs button { padding: 5px 9px; font-size: 0.86rem; border-radius: 8px; }
.sp-subs button i { min-width: 1.9em; }
.sp-fig { margin: 0; border: 1px solid var(--line); border-radius: 12px; background: color-mix(in srgb, var(--card) 45%, var(--paper)); overflow: hidden; }
.sp-svg { width: 100%; height: min(72vh, 660px); display: block; }
.sp-tall { display: none; }
@media (max-width: 700px) {
  .sp-stage { grid-template-columns: minmax(0, 1fr); }
  .sp-scale { position: static; grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .sp-scale b, .sp-subs { grid-column: 1 / -1; } .sp-scale .sp-t { margin-top: 2px; }
  .sp-scale button { padding: 7px 8px; font-size: 0.85rem; gap: 5px; }
  .sp-subs { grid-template-columns: repeat(2, minmax(0, 1fr)); margin-left: 0; }
  .sp-wide { display: none; } .sp-tall { display: block; height: min(70vh, 560px); }
}
.sp-sq rect { fill: var(--card); stroke: var(--line); stroke-width: 2; transition: fill 0.15s; }
.sp-1 > .sp-sq rect, .sp-2 > .sp-sq rect { fill: color-mix(in srgb, var(--verb) 20%, var(--card)); }
.sp-3 > .sp-sq rect { fill: color-mix(in srgb, var(--subject) 22%, var(--card)); }
.sp-4 > .sp-sq rect { fill: color-mix(in srgb, var(--modal) 14%, var(--card)); }
.sp-5 > .sp-sq rect { fill: color-mix(in srgb, var(--modal) 9%, var(--card)); }
.sp-6 > .sp-sq rect { fill: color-mix(in srgb, var(--modal) 5%, var(--card)); }
.sp-7 > .sp-sq rect { fill: color-mix(in srgb, var(--modal) 2%, var(--card)); }
.sp-8 > .sp-sq rect { fill: color-mix(in srgb, var(--ink) 5%, var(--card)); }
.sp-9 > .sp-sq rect { fill: color-mix(in srgb, var(--ink) 3%, var(--card)); }
.sp-b .sp-sq rect { fill: color-mix(in srgb, var(--paper) 55%, var(--card)); stroke-width: 1.5; }
.sp-sq:hover rect, .sp-sq:focus-visible rect, .sp-b .sp-sq:hover rect { fill: color-mix(in srgb, var(--modal) 20%, var(--card)); }
.sp-svg a { text-decoration: none; }
.sp-n { font-family: var(--display); font-weight: 600; fill: var(--ink); }
.sp-k { font-family: var(--body); fill: var(--soft); }
.sp-more text { font-family: var(--body); fill: var(--soft); }
.sp-more:hover text, .sp-more:focus-visible text { fill: var(--modal); text-decoration: underline; }
.sp-arc { fill: none; stroke: var(--verb); stroke-width: 2.5; stroke-linecap: round; opacity: 0.75; pointer-events: none; }
.sp-arc2 { stroke-width: 1.5; opacity: 0.55; }
.sp-list { list-style: none; padding: 0; margin: 18px 0 0; display: grid; gap: 10px; }
.sp-list li { background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; display: grid; grid-template-columns: 2.2em minmax(0, 1fr); gap: 2px 8px; }
.sp-list .k { grid-row: span 3; font-family: var(--display); font-size: 1.5rem; color: var(--soft); }
.sp-list b a { font-family: var(--display); font-size: 1.25rem; color: var(--ink); text-decoration: none; }
.sp-list b a:hover { text-decoration: underline; }
.sp-list span { color: var(--soft); }
.sp-list .m a { margin-right: 14px; display: inline-block; }
</style>"""

# A scale button zooms the drawing to the first k squares; a block button zooms to the first j blocks of its level.
# Without the script the picture stays at its opening scale and the buttons stay hidden. The choice is kept for
# the visit only.
JS = """<script>(() => {
  const bar = document.querySelector('.sp-scale'); if (!bar) return;
  const svgs = [...document.querySelectorAll('.sp-svg')], btns = [...bar.querySelectorAll('button')];
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cur = new Map();
  const target = (s, k, j) => {
    if (j) { const m = s.dataset.sub.split(';').map(x => x.split(':')).find(x => +x[0] === k); if (m) return m[1].split('|')[j - 1]; }
    return s.dataset.views.split('|')[k - 1];
  };
  const go = (k, j, jump) => {
    btns.forEach(b => b.setAttribute('aria-pressed', String(+b.dataset.k === k && (+b.dataset.j || 0) === (j || 0))));
    bar.querySelectorAll('.sp-subs').forEach(g => { g.hidden = +g.dataset.k !== k; });
    try { sessionStorage.setItem('spiral-scale', k + '.' + (j || 0)); } catch (e) {}
    svgs.forEach(s => {
      const to = target(s, k, j).split(' ').map(Number);
      const from = (s.getAttribute('viewBox') || '').split(' ').map(Number);
      cancelAnimationFrame(cur.get(s));
      if (jump || still || from.length !== 4) { s.setAttribute('viewBox', to.join(' ')); return; }
      const t0 = performance.now(), ms = 600;
      const step = now => {
        let t = Math.min(1, (now - t0) / ms); t = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
        // sizes move on a log scale so the zoom feels even from the smallest square to the largest
        const w = Math.exp(Math.log(from[2]) + (Math.log(to[2]) - Math.log(from[2])) * t);
        const u = to[2] === from[2] ? t : (w - from[2]) / (to[2] - from[2]);
        s.setAttribute('viewBox', from.map((v, i) => (v + (to[i] - v) * u).toFixed(2)).join(' '));
        if (t < 1) cur.set(s, requestAnimationFrame(step));
      };
      cur.set(s, requestAnimationFrame(step));
    });
  };
  btns.forEach(b => b.addEventListener('click', () => go(+b.dataset.k, +b.dataset.j || 0)));
  bar.hidden = false;
  let k = +bar.dataset.open, j = 0;
  try { const v = (sessionStorage.getItem('spiral-scale') || '').split('.').map(Number); if (v[0]) { k = v[0]; j = v[1] || 0; } } catch (e) {}
  if (!btns.some(b => +b.dataset.k === k && (+b.dataset.j || 0) === j)) { k = +bar.dataset.open; j = 0; }
  go(k, j, true);
})();</script>"""


def write(OUT, door_page, X):
    def btn(i, m):
        name, subs = m[0], m[4]
        b = f'<button type="button" data-k="{i}" aria-pressed="{"true" if i == LEARN else "false"}"><i>{i}</i>{name}</button>'
        if subs:
            b += (f'<div class="sp-subs" data-k="{i}" role="group" aria-label="The seven blocks of {name}" hidden>'
                  + "".join(f'<button type="button" data-k="{i}" data-j="{j}" aria-pressed="false"><i>{i}.{j}</i>{n}</button>' for j, (n, _) in enumerate(subs, 1))
                  + "</div>")
        return b
    scale = ("".join(btn(i, m) for i, m in enumerate(MOVES[:LEARN], 1)) + '<b class="sp-t">For teachers</b>'
             + "".join(btn(i, m) for i, m in enumerate(MOVES[LEARN:], LEARN + 1)))

    def item(i, m):
        name, line, href, more, subs = m
        links = subs if subs else more
        lab = (lambda j, n: f"{i}.{j} {n}") if subs else (lambda j, n: n)
        return (f'<li><span class="k">{i}</span><b><a href="{href}">{name}</a></b><span>{line}</span>'
                f'<span class="m">{"".join(f"<a href={chr(34)}{h2}{chr(34)}>{lab(j, n)}</a>" for j, (n, h2) in enumerate(links, 1))}</span></li>')
    items = "".join(item(i, m) for i, m in enumerate(MOVES, 1))
    body = f"""{CSS}<section class="hero"><div class="wrap">
<h1>The legomorphic spiral</h1>
<p class="lead">Start in the middle with a speech sound and work outward to meaning. Each square is a level of language, and each is built from the ones inside it. Pick a scale to zoom in or out, then choose a square to go there.</p>
<div class="sp-stage"><div class="sp-scale" role="group" aria-label="Scale: how far out the picture shows" data-open="{LEARN}" hidden><b>Scale</b>{scale}</div>
<figure class="sp-fig">{svg(True)}{svg(False)}</figure></div>
<p class="sub t-only">The squares grow as the Fibonacci numbers do: each side is the sum of the two before it. Every square is drawn the same way at its own size, so each scale shows the same kind of picture. The sizes draw the order. They make no claim about how much there is to learn at each turn.</p>
<p class="sub t-only">Grapheme is drawn as the third square so that the spelling pages have a place. On the <a href="system.html">How it fits together</a> page, spelling is a system beside the levels and not one of them.</p>
<p class="sub t-only">Phoneme opens into seven blocks of its own, as a test. The other levels list their pages. Three more squares lie outside the model for teachers: lessons, training and articles.</p>
</div></section>

<section class="about" id="turns"><div class="wrap">
<h2>The turns, from the middle out</h2>
<ol class="sp-list">{items}</ol>
<p class="sub t-only">A learner does not have to finish one turn to look at the next. A teacher can read a family&rsquo;s word flow aloud long before the learner can spell its words.</p>
</div></section>{JS}"""
    door_page("spiral", "The legomorphic spiral · Sounds and Words, Assembled",
              "A map of the site as a spiral of the levels of language: phone in the middle, then phoneme, grapheme, morpheme, word, sentence and meaning.", body)
