"""The legomorphic spiral (15 December 2026): spiral.html, a draft landing page, unlisted until Dante rules on it.

Dante asked for a spiral on the Fibonacci sequence that sets out the major movements of the model, starting with
sounds in the middle and working outward, each one leading to the place on the site that provides it. His rulings
the same day:

  * the movements are the linguistic levels (phone, phoneme, morpheme, word, sentence, meaning), not the parts of
    the site. The first draft used the parts of the site (sounds, letters, marks, steps, words, parts, families);
  * scale buttons at the side zoom the drawing, and the side bar may come to replace the top bar;
  * lessons, trainings and articles can be built in at higher scales, the largest square at one scale becoming
    the centre of the next;
  * each level may break into seven blocks of its own, shown when the level is chosen;
  * (16 December) the spiral itself stays stable and the blocks zoom: the same seven squares at every scale, with
    the blocks of the chosen scale filling them, "so that we show that the ratio is stable".

Two things here are ours and not yet his. Grapheme is drawn as the third square so that the spelling pages have a
place; on the How it fits together page, and in his own account, spelling is a system beside the levels and not a
level. And only Phoneme has its seven blocks so far, as a test with real pages; the seven are our guess.

The squares are sides 1, 1, 2, 3, 5, 8, 13 and on, laid as the usual Fibonacci tiling: wide on a wide screen, tall on
a narrow one. A quarter circle in each square joins up as the spiral. Every square is drawn the same way at its own
size, and a level's seven blocks are the same tiling again inside its square. The sizes draw the order and claim
nothing about how much there is to learn at each turn; the page says so."""
import html

# A node is a scale: seven blocks that fill the seven squares. A block is (name, line, page, more places, node it
# opens or None). The spiral and its squares never move; choosing a block that opens a node swaps what fills them.
NODES = {
    "model": ("The model", "The levels of language, from a speech sound out to meaning.", "site", [
        ("Phone", "A speech sound, as the mouth makes it.", "contrasts.html",
         [("Voice on, voice off", "contrasts.html#voice"), ("Stop or flow", "contrasts.html#stop"), ("Where in the mouth", "contrasts.html#where")], None),
        ("Phoneme", "A sound that tells one word from another.", "vowels.html", [], "phoneme"),
        ("Grapheme", "The letter or letters that spell a sound.", "letters.html",
         [("The alphabet", "letters.html"), ("Letter teams", "teams.html"), ("The marks", "notations.html"), ("The steps", "tools.html")], None),
        ("Morpheme", "A part of a word that carries meaning.", "parts.html",
         [("Parts dictionary", "parts.html"), ("Word flows", "parts.html#flows"), ("Parts in the lessons", "parts-lessons.html")], None),
        ("Word", "A whole word: walk through it, read it, spell it.", "walk.html",
         [("Word walk", "walk.html"), ("Spelling lists", "lists/index.html"), ("Word drill", "word-drill.html"),
          ("Spelling drill", "spelling-drill.html"), ("Word trees", "trees.html")], None),
        ("Sentence", "Words in order, saying something.", "constructions.html",
         [("Build a sentence", "constructions.html#build"), ("From a claim to a question", "constructions.html#flip")], None),
        ("Meaning", "What the words are about.", "derivations.html",
         [("Families by meaning", "derivations.html"), ("Word studies", "studies.html"), ("Collections", "explorations.html")], None),
    ]),
    # One level opened into its own seven, as a test with real pages. The seven are our guess.
    "phoneme": ("Phoneme", "A sound that tells one word from another.", "model", [
        ("Short and long", "The first contrast: a vowel&rsquo;s short sound and its name.", "vowels.html", [], None),
        ("Every vowel sound", "All the vowel sounds, one letter at a time.", "vowels.html#sounds", [], None),
        ("Voice on, voice off", "Pairs such as p and b.", "contrasts.html#voice", [], None),
        ("Stop or flow", "Sounds that stop and sounds that keep going.", "contrasts.html#stop", [], None),
        ("Where in the mouth", "Lips, teeth, ridge, and the back of the mouth.", "contrasts.html#where", [], None),
        ("One sound changes the word", "Contrasts such as pin and tin.", "word-drill.html", [("Word drill", "word-drill.html")], None),
        ("Sounds in beats", "How sounds group into syllables.", "syllables.html", [("Syllables and seams", "syllables.html")], None),
    ]),
    # The scale outside the model, for teachers: the model is its middle square. What fills the rest is our guess.
    "site": ("For teachers", "The model in the middle, with what a teacher needs around it.", None, [
        ("The model", "The levels of language, from a speech sound out to meaning.", "spiral.html", [], "model"),
        ("Lessons", "Each lesson as a row.", "tools.html", [("Lesson matrix", "tools.html"), ("All the steps", "progressions.html")], None),
        ("Training", "Presentations for staff.", "presentations.html", [("Teacher presentations", "presentations.html")], None),
        ("Articles", "The reasons behind the site, with their sources.", "explanations.html",
         [("Reasons and sources", "explanations.html"), ("Invented spelling", "invented-spelling.html"), ("How it fits together", "system.html")], None),
        ("Programs", "How the path meets the programs schools use.", "connections.html",
         [("Programs and word lists", "connections.html"), ("UFLI Foundations", "ufli.html")], None),
        ("Print and present", "Lists, cards and pages for the board.", "instructions.html",
         [("To print and present", "instructions.html"), ("Word studies", "studies.html"), ("Finding a starting step", "placement.html")], None),
        ("About", "Who made this, and whose work it rests on.", "about.html",
         [("About the site", "about.html"), ("Credits", "credits.html"), ("Open calls", "calls.html")], None),
    ]),
}
OPEN = "model"                                                # the scale the page opens at
PREFIX = {"model": "", "phoneme": "2.", "site": ""}          # how a scale numbers its blocks
FIB = [1, 1, 2, 3, 5, 8, 13]
U = 60                                                        # px per unit in the drawing's own coordinates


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


def wrap(name, n=11):
    """A name broken into lines of about n letters, for a block too narrow to hold it on one."""
    lines, cur = [], ""
    for w in name.split():
        if cur and len(cur) + 1 + len(w) > n: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return lines + [cur]


def layer(node, sq, up=""):
    """What fills the seven squares at one scale. Every square is drawn the same way at its own size."""
    title, _, _, kids = NODES[node][0], NODES[node][1], NODES[node][2], NODES[node][3]
    out = [f'<g class="sp-layer" data-node="{node}"{"" if node == OPEN else " hidden"}>']
    for i, ((x, y, s), (name, line, href, more, opens)) in enumerate(zip(sq, kids), 1):
        X, Y, S = x * U, y * U, s * U
        num = f"{PREFIX[node]}{i}" if node != "site" else ""
        lines = wrap(name, 12 if s > 1 else 9)
        fs = S * min(0.15, 0.84 / max(len(l) for l in lines) / 0.56)
        dive = f' data-dive="{opens}"' if opens else ""
        out.append(f'<g class="sp-g sp-{i}"><a href="{up}{href}" class="sp-sq"{dive}><title>{name}: {html.unescape(line)}</title>'
                   f'<rect x="{X}" y="{Y}" width="{S}" height="{S}"/>'
                   + (f'<text class="sp-k" x="{X + S * 0.07:.2f}" y="{Y + S * 0.13:.2f}" font-size="{S * 0.06:.2f}">{num}</text>' if num and s > 1 else "")
                   + "".join(f'<text class="sp-n" x="{X + S * 0.07:.2f}" y="{Y + S * (0.31 if s > 1 else 0.42) + k * fs * 1.12:.2f}" font-size="{fs:.2f}">{l}</text>'
                             for k, l in enumerate(lines)) + "</a>")
        yy = Y + S * 0.31 + (len(lines) - 1) * fs * 1.12 + S * 0.12
        if s > 1:
            if opens:
                out.append(f'<a href="{up}{href}" class="sp-more sp-in" data-dive="{opens}"><text x="{X + S * 0.07:.2f}" y="{yy:.2f}" font-size="{S * 0.062:.2f}">Seven blocks inside &rarr;</text></a>')
                yy += S * 0.105
            for label, h2 in more[: 5 if s > 2 else 2]:
                out.append(f'<a href="{up}{h2}" class="sp-more"><text x="{X + S * 0.07:.2f}" y="{yy:.2f}" font-size="{S * 0.062:.2f}">{label} &rarr;</text></a>')
                yy += S * 0.105
        out.append("</g>")
    out.append("</g>")
    return "".join(out)


def svg(wide, up=""):
    """The frame (seven squares and the spiral) is drawn once and never moves. Each scale is a layer under it."""
    sq, W, H, _ = tiling(len(FIB), wide)
    frame = "".join(f'<rect x="{x * U}" y="{y * U}" width="{s * U}" height="{s * U}" vector-effect="non-scaling-stroke"/>' for x, y, s in sq)
    geo = ";".join(f"{x * U},{y * U},{s * U}" for x, y, s in sq)
    return (f'<svg class="sp-svg {"sp-wide" if wide else "sp-tall"}" viewBox="-3 -3 {W * U + 6} {H * U + 6}" data-w="{W * U}" data-h="{H * U}" data-sq="{geo}" '
            f'role="img" aria-label="A spiral of seven squares. The squares stay where they are and the blocks in them change with the scale.">'
            + "".join(layer(n, sq, up) for n in NODES)
            + f'<g class="sp-frame">{frame}<path class="sp-arc" d="{arcs(sq)}" transform="scale({U})" vector-effect="non-scaling-stroke"/></g></svg>')


CSS = """<style>
.sp-stage { display: grid; grid-template-columns: 13em minmax(0, 1fr); gap: 18px; margin: 22px 0 8px; align-items: start; }
.sp-side { display: grid; gap: 6px; position: sticky; top: 12px; }
.sp-side b { font-size: 0.78rem; letter-spacing: 0.08em; text-transform: uppercase; color: var(--soft); font-weight: 500; margin: 6px 0 2px; }
.sp-side b:first-child { margin-top: 0; }
.sp-side button, .sp-side a.sp-item { font: inherit; text-align: left; padding: 7px 11px; border-radius: 10px; border: 1px solid var(--line); background: var(--card); color: var(--ink); cursor: pointer; display: flex; gap: 8px; text-decoration: none; }
.sp-side i { font-style: normal; color: var(--soft); min-width: 1.6em; }
.sp-side .sp-here { background: var(--ink); color: var(--paper); border-color: var(--ink); cursor: default; }
.sp-side .sp-here i { color: var(--paper); }
.sp-side .sp-dive::after { content: "+"; margin-left: auto; color: var(--soft); }
.sp-side .sp-out::before { content: "\\2190"; color: var(--soft); }
.sp-fig { margin: 0; }
.sp-svg { width: 100%; height: auto; display: block; overflow: hidden; }
.sp-tall { display: none; max-width: 520px; margin: 0 auto; }
@media (max-width: 760px) {
  .sp-stage { grid-template-columns: minmax(0, 1fr); }
  .sp-side { position: static; grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .sp-side b { grid-column: 1 / -1; } .sp-side button, .sp-side a.sp-item { padding: 6px 8px; font-size: 0.86rem; gap: 5px; }
  .sp-wide { display: none; } .sp-tall { display: block; }
}
.sp-layer[hidden] { display: none; }
.sp-sq rect { fill: var(--card); transition: fill 0.15s; }
.sp-1 > .sp-sq rect, .sp-2 > .sp-sq rect { fill: color-mix(in srgb, var(--verb) 22%, var(--card)); }
.sp-3 > .sp-sq rect { fill: color-mix(in srgb, var(--verb) 12%, var(--card)); }
.sp-4 > .sp-sq rect { fill: color-mix(in srgb, var(--subject) 14%, var(--card)); }
.sp-5 > .sp-sq rect { fill: color-mix(in srgb, var(--subject) 7%, var(--card)); }
.sp-6 > .sp-sq rect { fill: color-mix(in srgb, var(--modal) 9%, var(--card)); }
.sp-7 > .sp-sq rect { fill: color-mix(in srgb, var(--modal) 4%, var(--card)); }
.sp-sq:hover rect, .sp-sq:focus-visible rect { fill: color-mix(in srgb, var(--modal) 20%, var(--card)); }
.sp-svg a { text-decoration: none; }
.sp-n { font-family: var(--display); font-weight: 600; fill: var(--ink); }
.sp-k { font-family: var(--body); fill: var(--soft); }
.sp-more text { font-family: var(--body); fill: var(--soft); }
.sp-in text { fill: var(--modal); }
.sp-more:hover text, .sp-more:focus-visible text { fill: var(--modal); text-decoration: underline; }
.sp-frame { pointer-events: none; }
.sp-frame rect { fill: none; stroke: var(--line); stroke-width: 2; }
.sp-arc { fill: none; stroke: var(--verb); stroke-width: 2.5; stroke-linecap: round; opacity: 0.8; }
.sp-list { list-style: none; padding: 0; margin: 18px 0 0; display: grid; gap: 10px; }
.sp-list li { background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; display: grid; grid-template-columns: 2.2em minmax(0, 1fr); gap: 2px 8px; }
.sp-list .k { grid-row: span 3; font-family: var(--display); font-size: 1.5rem; color: var(--soft); }
.sp-list b a { font-family: var(--display); font-size: 1.25rem; color: var(--ink); text-decoration: none; }
.sp-list b a:hover { text-decoration: underline; }
.sp-list span { color: var(--soft); }
.sp-list .m a { margin-right: 14px; display: inline-block; }
</style>"""

# Choosing a block that opens a scale grows that block until it fills the frame, while its seven blocks grow into
# the seven squares from inside it. The frame and the spiral are drawn on top and never move. Zooming out runs the
# same move backwards. Without the script the opening scale shows and the list below does the rest.
JS = """<script>(() => {
  const side = document.querySelector('.sp-side'); if (!side) return;
  const T = JSON.parse(side.dataset.tree), svgs = [...document.querySelectorAll('.sp-svg')];
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let here = side.dataset.open, busy = 0;
  const slotOf = n => T[T[n].parent].kids.findIndex(k => k.opens === n);
  const set = (g, s, x, y, o) => { g.setAttribute('transform', `translate(${x.toFixed(2)} ${y.toFixed(2)}) scale(${s.toFixed(5)})`); g.style.opacity = o; };
  const clear = g => { g.removeAttribute('transform'); g.style.opacity = ''; };
  const hide = (g, off) => off ? g.setAttribute('hidden', '') : g.removeAttribute('hidden');   // an svg group has no hidden property
  const draw = () => {
    const n = T[here], kids = n.kids, pre = n.prefix;
    let h = '<b>Scale</b>';
    if (n.parent) h += `<button type="button" class="sp-out" data-go="${n.parent}">${T[n.parent].title}</button>`;
    h += `<span class="sp-item sp-here" style="padding:7px 11px;border-radius:10px;display:flex;gap:8px">${n.title}</span><b>Its seven blocks</b>`;
    kids.forEach((k, i) => {
      const num = n.numbered ? `<i>${pre}${i + 1}</i>` : '';
      h += k.opens ? `<button type="button" class="sp-dive" data-go="${k.opens}">${num}${k.name}</button>`
                   : `<a class="sp-item" href="${k.href}">${num}${k.name}</a>`;
    });
    side.innerHTML = h;
  };
  const go = (to, jump) => {
    if (to === here || !T[to] || busy) return;
    const inward = T[to].parent === here, outward = T[here].parent === to;
    const from = here; here = to;
    try { sessionStorage.setItem('spiral-node', to); } catch (e) {}
    draw();
    if (jump || still || !(inward || outward)) {
      svgs.forEach(s => s.querySelectorAll('.sp-layer').forEach(g => { hide(g, g.dataset.node !== to); clear(g); })); return;
    }
    const big = inward ? from : to, small = inward ? to : from, j = slotOf(small);
    busy = svgs.length;
    svgs.forEach(s => {
      const W = +s.dataset.w, q = s.dataset.sq.split(';')[j].split(',').map(Number), X = q[0], Y = q[1], k = W / q[2];
      const gb = s.querySelector(`.sp-layer[data-node="${big}"]`), gs = s.querySelector(`.sp-layer[data-node="${small}"]`);
      hide(gb, false); hide(gs, false);
      const t0 = performance.now(), ms = 750;
      const step = now => {
        let t = Math.min(1, (now - t0) / ms); t = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
        const p = inward ? t : 1 - t;                       // 0: the big scale fills the frame; 1: the small one does
        const sc = Math.exp(Math.log(k) * p), u = (sc - 1) / (k - 1);
        set(gb, sc, X * (1 - u) - X * sc, Y * (1 - u) - Y * sc, Math.max(0, 1 - p * 1.6));
        set(gs, sc / k, X * (1 - u), Y * (1 - u), Math.min(1, p * 1.6));
        if (t < 1) requestAnimationFrame(step);
        else { hide(gb, inward); hide(gs, !inward); clear(gb); clear(gs); busy--; }
      };
      requestAnimationFrame(step);
    });
  };
  side.addEventListener('click', e => { const b = e.target.closest('[data-go]'); if (b) go(b.dataset.go); });
  svgs.forEach(s => s.addEventListener('click', e => { const a = e.target.closest('[data-dive]'); if (a) { e.preventDefault(); go(a.dataset.dive); } }));
  side.hidden = false; draw();
  try { const v = sessionStorage.getItem('spiral-node'); if (v && T[v]) go(v, true); } catch (e) {}
})();</script>"""


def write(OUT, door_page, X):
    import json
    tree = {n: {"title": t, "parent": par, "prefix": PREFIX[n], "numbered": n != "site",
                "kids": [{"name": html.unescape(k[0]), "href": k[2], "opens": k[4]} for k in kids]}
            for n, (t, _, par, kids) in NODES.items()}

    def rows(node):
        t, _, _, kids = NODES[node]
        out = []
        for i, (name, line, href, more, opens) in enumerate(kids, 1):
            num = f"{PREFIX[node]}{i}" if node != "site" else "&middot;"
            links = [(f"{PREFIX[opens]}{j} {k[0]}", k[2]) for j, k in enumerate(NODES[opens][3], 1)] if opens and opens != "model" else more
            out.append(f'<li><span class="k">{num}</span><b><a href="{href}">{name}</a></b><span>{line}</span>'
                       f'<span class="m">{"".join(f"<a href={chr(34)}{h2}{chr(34)}>{n}</a>" for n, h2 in links)}</span></li>')
        return "".join(out)
    body = f"""{CSS}<section class="hero"><div class="wrap">
<h1>The legomorphic spiral</h1>
<p class="lead">The spiral stays where it is. Seven blocks fill its seven squares, from a speech sound in the middle out to meaning. Choose a block to go there, or open one to see the seven blocks inside it.</p>
<div class="sp-stage"><div class="sp-side" role="group" aria-label="Scale, and the seven blocks at this scale" data-open="{OPEN}" data-tree="{html.escape(json.dumps(tree))}" hidden></div>
<figure class="sp-fig">{svg(True)}{svg(False)}</figure></div>
<p class="sub t-only">The squares have sides 1, 1, 2, 3, 5, 8 and 13, the Fibonacci numbers, and the same seven squares are used at every scale. The sizes draw the order. They make no claim about how much there is to learn in each block.</p>
<p class="sub t-only">Grapheme is drawn as the third block so that the spelling pages have a place. On the <a href="system.html">How it fits together</a> page, spelling is a system beside the levels and not one of them.</p>
<p class="sub t-only">Phoneme opens into seven blocks of its own, as a test. One scale out, the model is the middle block and the pages for teachers lie around it.</p>
</div></section>

<section class="about" id="turns"><div class="wrap">
<h2>The seven levels, from the middle out</h2>
<ol class="sp-list">{rows("model")}</ol>
<h2>One scale out, for teachers</h2>
<ol class="sp-list">{rows("site")}</ol>
<p class="sub t-only">A learner does not have to finish one block to look at the next. A teacher can read a family&rsquo;s word flow aloud long before the learner can spell its words.</p>
</div></section>{JS}"""
    door_page("spiral", "The legomorphic spiral · Sounds and Words, Assembled",
              "A map of the site as a spiral that stays still: seven blocks at every scale, from a speech sound in the middle out to meaning.", body)
