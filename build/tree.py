"""Word trees (4 December 2026): Dante Wetherow's whiteboard drawing of a family with twin bases.

On a whiteboard Dante puts the root at the bottom and sends an arrow up to each of the two bases Latin left English
(scribe and script, duce and duct: the verb's present stem and its past participle stem). Each word then grows from
the word it is built on. The affix that makes it is written on the line, and the line carries on to the new word, which
can send out a line of its own: script, then tran- to transcript, then -ion to transcription. The two bases stand side
by side, so describe and description, prescribe and prescription line up.

A flow or a matrix shows parts and leaves out the words on the way. A tree shows each word as a stop.

A word's parent is the family word that has the most of its affixes, in the same order next to the base. Where no
word stands between (there is no descript), the line carries both affixes: script, de- and -ion, description. Nothing
is drawn that the family's word sums don't hold.

A whole family is crowded, so the tree opens on one prefix and the teacher adds or drops prefixes: each one grows the
same limb on both bases. The drawing is made in the browser from the data built here."""
import html, json

OPEN = {"skribh": ["de-"]}                      # the limbs shown first, where the rule below isn't wanted
# why a family has two bases, with the source its family page already cites for it
TWINS_NOTE = {"weid": "Latin <i>vid&emacr;re</i>, to see, has the past form <i>v&imacr;sus</i>, seen (Pokorny, p. 1125): vide and vis. "
                      "The other bases came by other roads: view through French, wit and wise from Old English, idea and histor from Greek.",
              "skribh": "The two bases are two forms of one Latin verb: <i>scr&imacr;bere</i>, to write (Watkins 2011), and its past form "
                        "<i>scr&imacr;ptus</i>, written (Allen and Greenough, &sect;15.6). There is no <i>descript</i>, so <i>description</i> "
                        "grows from <i>script</i> with de- and -ion.",
              "ster": "The two Latin bases are two forms of one verb: <i>struere</i>, to build, and its past form <i>structus</i>, built "
                      "(Merriam-Webster, <i>structure</i>). <i>destroy</i> came through French as a third spelling."}


# Where history cuts across the spelling (5 December 2026, Dante's "middle way"). The tree branches by spelling. A
# dotted line joins two words that belong together though their spelling puts them on different branches, and a
# word can carry a note. Each entry says who says so, or that the reading is the site's. Only what was checked goes in.
_VN = "<i>{b}</i> is the noun of <i>{a}</i>. The verbs have scribe and the nouns script (Watkins 2011)."
CROSS = {
    "skribh": [(a, b, _VN.format(a=a, b=b)) for a, b in [("describe", "description"), ("prescribe", "prescription"),
                                                          ("inscribe", "inscription"), ("transcribe", "transcription")]]
              + [("subscribe", "subscription", "By meaning <i>subscription</i> is the noun of <i>subscribe</i>, though its spelling puts it on "
                                               "<i>subscript</i>. This pairing is the site&rsquo;s reading.")],
    "ster": [("destroy", "destruction", "One Latin verb, two roads: <i>destroy</i> came through Anglo-French, and <i>destruction</i> from Latin "
                                        "<i>d&emacr;structi&omacr;</i> (Merriam-Webster).")],
}
CROSS["ne"] = [("deny", "negate", "<i>deny</i> is Latin <i>d&emacr;neg&amacr;re</i>, with the neg of <i>negate</i> (Indo-European Lexicon). "
                                   "It reached English worn down to ny.")]
CROSS["weid"] = [("provide", "provision", "<i>provision</i> is the noun of <i>provide</i>. The verb has vide and the noun vis: Latin <i>vid&emacr;re</i>, "
                                          "past form <i>v&imacr;sus</i> (Pokorny, p. 1125)."),
                 ("revise", "review", "One Latin verb twice: <i>revise</i> kept the Latin vis, and <i>review</i> came through French "
                                      "<i>revue</i> (Indo-European Lexicon).")]
NOTES = {
    "skribh": {"scribble": "Taken whole from Medieval Latin <i>scr&imacr;bill&amacr;re</i> (Merriam-Webster). The sum scrib(e) + b + le is the "
                           "site&rsquo;s reading of its spelling."},
    "ster": {"instrument": "Taken from Latin <i>instr&umacr;mentum</i>, from <i>instruere</i>, to arrange (Merriam-Webster). "
                           "The sum in + stru + ment reads its spelling.",
             "construe": "From Late Latin <i>construere</i> (Merriam-Webster)."},
}


def _key(p):
    return p.replace("(", "").replace(")", "").split(">")[0].split("+")[0]


def _show(k):
    """A part as it is written on a line: de-, -ion, tran(s)-, and a joined base as manu +."""
    try:
        import parts as PT
        e = PT.elided(k)
    except Exception:
        e = None
    core = e or k.strip("-")
    return core + "-" if k.endswith("-") else "-" + core if k.startswith("-") else core + " +"


def bases(R, words):
    """The family's bases, in its own order, each as (key, label, gloss, spellings, [(word, parts)]). A cluster is a
    base when it names spellings of at least three letters; a family without clusters (hope, code) has one base."""
    out = []
    if R.get("clusters"):
        for c in R["clusters"]:
            sp = {x for x in c["spells"] if len(x) >= 3 or x == c["key"]}     # ny, no: a short base that names its cluster
            if not sp: continue
            ws = [(w, list(p)) for c2, w, p, m, b in words if c2["key"] == c["key"] and p]
            lab = c["key"] if c["key"] in c["spells"] else c["label"]
            if lab.count(",") > 1: lab = ", ".join(lab.split(", ")[:2]) + "\u2026"      # duke, duch, duit, due: duke, duch...
            out.append((c["key"], lab, c.get("head", ""), sp, ws))
    else:
        sp, ws = set(), []
        for _, _, items in R.get("branches", []):
            for w, parts, base, mean in items:
                if not parts: continue
                sp.add(_key(base))
                b = next((i for i, p in enumerate(parts) if _key(p) == _key(base)), 0)
                ws.append((w, [p if i == b or "-" in p else (p + "-" if i < b else "-" + p) for i, p in enumerate(parts)]))
        if ws: out.append((R["root"], R["root"], R.get("gloss", ""), sp, ws))
    return out


def model(R, words):
    """The tree's data: the bases, and every word with its parent, the parts on the line to it, and its limb (the prefix
    nearest the base on the first word of its chain)."""
    nodes, twins = [], []
    for key, lab, head, spells, ws in bases(R, words):
        fam = []
        for w, parts in ws:
            ks = [_key(p) for p in parts]
            b = next((i for i, k in enumerate(ks) if k in spells), None)
            if b is None: continue
            fam.append({"w": w, "pre": ks[:b], "suf": ks[b + 1:], "sum": " + ".join(p.strip("-") for p in parts)})
        if not fam: continue
        twins.append({"k": key, "b": lab, "h": head})
        by = {(tuple(f["pre"]), tuple(f["suf"])): f for f in fam}
        for f in fam:
            if not f["pre"] and not f["suf"]: continue                       # the base itself: the base's own node
            best = None
            for i in range(len(f["pre"]) + 1):                               # keep the prefixes nearest the base
                for j in range(len(f["suf"]) + 1):                           # and the suffixes nearest the base
                    cand = (tuple(f["pre"][i:]), tuple(f["suf"][:j]))
                    if cand == (tuple(f["pre"]), tuple(f["suf"])) or cand not in by: continue
                    n = len(cand[0]) + len(cand[1])
                    if best is None or n > best[0]: best = (n, cand, i, j)
            if best and best[0] > 0:
                par, i, j = by[best[1]]["w"], best[2], best[3]
            else:
                par, i, j = "@" + key, len(f["pre"]), 0
            f["par"] = par
            pre_, suf_ = [_show(p) for p in f["pre"][:i]], [_show(p) for p in f["suf"][j:]]
            f["add"] = " ".join(pre_) + (" … " if pre_ and suf_ else "") + " ".join(suf_)
        for f in fam:
            if "par" not in f: continue
            top = f
            while not top["par"].startswith("@"): top = next(x for x in fam if x["w"] == top["par"])
            nodes.append({"w": f["w"], "p": f["par"], "a": f["add"], "t": key, "l": top["pre"][-1] if top["pre"] else "", "s": f["sum"]})
    limbs = sorted({n["l"] for n in nodes if n["l"]})
    if R["slug"] in OPEN: op = OPEN[R["slug"]]
    elif len(nodes) <= 24: op = limbs + [""]                                  # a small family opens whole
    else:                                                                     # a big one on its widest prefix, else its bare words
        count = {l: len({n["t"] for n in nodes if n["l"] == l}) * 100 + sum(n["l"] == l for n in nodes) for l in limbs}
        op = [max(limbs, key=lambda l: count[l])] if limbs else [""]
    have = {n["w"] for n in nodes}
    cross = [{"a": a, "b": b, "n": n} for a, b, n in CROSS.get(R["slug"], []) if a in have and b in have]
    notes = {w: n for w, n in NOTES.get(R["slug"], {}).items() if w in have}
    miss = [x for a, b, _ in CROSS.get(R["slug"], []) for x in (a, b) if x not in have] + [w for w in NOTES.get(R["slug"], {}) if w not in have]
    if miss: raise SystemExit(f"tree: {R['slug']} has a crossing or a note for a word not in its tree: {', '.join(miss)}")
    return {"root": R["root"], "gloss": R.get("gloss", ""), "twins": twins, "nodes": nodes, "limbs": limbs, "open": op,
            "cross": cross, "notes": notes}


# what the red marks mean, said beside the tree itself (5 December 2026, Dante), so it shows in full screen too
KEY = ('<p class="wt-key"><svg width="44" height="12" viewBox="0 0 44 12" aria-hidden="true"><path d="M2 9 Q22 -3 42 9" class="wt-cross"/></svg> '
       'A dotted red line joins two words that history or meaning puts together, though spelling sets them on different branches. '
       '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="3.5" class="wt-ring"/></svg> '
       'A ring marks a word with a note on its history. Tap the word for the note.</p>')


def has_tree(R, words):
    return bool(model(R, words)["nodes"])


def block(R, words, page_link=True, up="../"):
    """The tree, its switches and its note, for a family page or the trees page."""
    M = model(R, words)
    if not M["nodes"]: return ""
    names = [t["b"] for t in M["twins"]]
    said = ("its base" if len(names) == 1 and names[0] == R["root"] else
            f"a branch up to its base, <b>{html.escape(names[0])}</b>" if len(names) == 1 else
            f"a branch to each of its {len(names)} bases" if len(names) > 4 else
            "a branch to each of its bases, " + ", ".join(f"<b>{html.escape(n)}</b>" for n in names[:-1]) + f" and <b>{html.escape(names[-1])}</b>")
    data = json.dumps(M, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    more = f' <a href="../trees.html#{R["slug"]}">All the word trees</a>.' if page_link else ""
    return f"""<div class="wtree-in">
<p class="sub t-only">{"The base is at the bottom" if said == "its base" else "The root is at the bottom, with " + said}. Each word grows from the word it is built on, and the part that makes it is written on the line. Choose a prefix to grow its limb{" on every base" if len(names) > 1 else ""}. Tap a word for its word sum.{more}</p>
<div class="wtree" data-up="{up}" role="group" aria-label="{html.escape(html.unescape(R["root"]))}: the word tree">
<div class="wt-bar"><span class="wt-limbs" role="group" aria-label="Limbs to show"></span><span class="wt-zoom" role="group" aria-label="Zoom"><button type="button" class="wt-zout" aria-label="Zoom out">&minus;</button><span class="wt-zo" aria-live="polite">100%</span><button type="button" class="wt-zin" aria-label="Zoom in">+</button></span><button type="button" class="wt-fit" aria-pressed="false">Fit to the screen</button><button type="button" class="wt-fs" aria-pressed="false">Full screen</button></div>
<div class="wt-box"><svg class="wt-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The word tree"></svg></div>
{KEY if M["cross"] or M["notes"] else ""}<p class="wt-sum" aria-live="polite">Tap a word for its word sum.</p>
<script type="application/json" class="wt-data">{data}</script>
</div>
<p class="sub t-only">The tree is Dante Wetherow&rsquo;s whiteboard drawing. It branches by spelling: a word&rsquo;s parent is the word in the family that holds the most of its parts. Where no word stands between two words, the line carries both parts. {TWINS_NOTE.get(R["slug"], "")}</p>
</div>"""


def write(door_page, X):
    """trees.html: every family's word tree on one page, picked by its bases, A to Z (5 December 2026, Dante)."""
    import roots, doors
    fams = []
    for R in roots.ROOTS:
        words = roots.cluster_words(R) if R.get("clusters") else []
        M = model(R, words)
        if not M["nodes"]: continue
        names = [t["b"] for t in M["twins"]]
        fams.append((names[0].lower().lstrip("*"), R, names, len(M["nodes"]), block(R, words, page_link=False, up="")))
    fams.sort(key=lambda f: f[0])
    chips = "".join(f'<a href="#{R["slug"]}" data-s="{R["slug"]}">{html.escape(", ".join(n[:3]))}{"&hellip;" if len(n) > 3 else ""} <i>{html.escape(html.unescape(R["root"]))}</i></a>'
                    for _, R, n, k, b in fams)
    secs = "".join(f"""<section class="tr-one" id="{R['slug']}" data-s="{R['slug']}" hidden aria-labelledby="h-{R['slug']}">
<h2 id="h-{R['slug']}">{html.escape(R["title"])} <span class="sub">from {html.escape(html.unescape(R["root"]))}</span></h2>
<p class="sub"><a href="roots/{R['slug']}.html">The family page</a>: its word sums, word flows, sources and history. {k} words in the tree.</p>
{b}
</section>""" for _, R, n, k, b in fams)
    inner = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="parts.html">Parts</a> &middot; Word trees</p>
<h1>Word trees</h1>
<p class="lead">Each family drawn as a tree. The root is at the bottom, its bases branch from it, and each word grows from the word it is built on.</p>
</div></section>
<section class="about tr-page"><div class="wrap">
<p class="sub t-only">Choose a family by its bases. The trees branch by spelling, so a word sits on the word that holds the most of its parts. The same tree is a view on each family page, beside the word sums and the word flows.</p>
<nav class="tr-pick" aria-label="Families">{chips}</nav>
{secs}
</div></section>
{JS}
<script>(() => {{
  const secs = [...document.querySelectorAll('.tr-one')], chips = [...document.querySelectorAll('.tr-pick a')];
  const show = s => {{ if (!secs.some(x => x.dataset.s === s)) s = secs[0].dataset.s;
    secs.forEach(x => x.hidden = x.dataset.s !== s); chips.forEach(c => c.setAttribute('aria-current', c.dataset.s === s)); }};
  addEventListener('hashchange', () => show(location.hash.slice(1)));
  show(location.hash.slice(1));
}})();</script>"""
    door_page("trees", "Word trees · Sounds and Words, Assembled",
              "Every family as a word tree: the root at the bottom, its bases branching from it, each word growing from the word it is built on.", inner)


JS = r"""<script>(() => {
  document.querySelectorAll('.wtree').forEach(el => {
    const M = JSON.parse(el.querySelector('.wt-data').textContent), svg = el.querySelector('.wt-svg'), box = el.querySelector('.wt-box');
    const NS = 'http://www.w3.org/2000/svg';
    const mk = (n, a, t) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; return e; };
    const on = new Set(M.open); let picked = null;
    // the limb switches: each prefix, the words with no prefix, and all
    const bar = el.querySelector('.wt-limbs');
    const hasBare = M.nodes.some(n => !n.l);
    const keys = M.limbs.concat(hasBare ? [''] : []);
    const btn = (k, label) => { const b = document.createElement('button'); b.type = 'button'; b.dataset.l = k; b.textContent = label; bar.appendChild(b); return b; };
    keys.forEach(k => btn(k, k || 'no prefix')); btn('*', 'All'); btn('!', 'None');
    const mark = () => bar.querySelectorAll('button').forEach(b => { if (b.dataset.l !== '*' && b.dataset.l !== '!') b.setAttribute('aria-pressed', on.has(b.dataset.l)); });
    bar.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const k = b.dataset.l;
      if (k === '*') keys.forEach(x => on.add(x)); else if (k === '!') on.clear(); else on.has(k) ? on.delete(k) : on.add(k);
      picked = null; mark(); draw(); });
    const meas = document.createElement('canvas').getContext('2d');
    const width = (t, px, wt) => { meas.font = (wt || 400) + ' ' + px + 'px Lexend, system-ui, sans-serif'; return meas.measureText(t).width; };
    const FW = 19, FL = 14, FB = 26, ROW = 104, GAP = 26;
    function draw() {
      const vis = M.nodes.filter(n => on.has(n.l)), kids = {};
      vis.forEach(n => { (kids[n.p] = kids[n.p] || []).push(n); });
      const order = (a, b) => (a.l < b.l ? -1 : a.l > b.l ? 1 : 0) || (a.w < b.w ? -1 : 1);
      Object.values(kids).forEach(k => k.sort(order));
      // each node: its own width, then its subtree's; x from the leaves in, y by its depth, counted upward
      const lab = n => n.a;
      const own = n => Math.max(width(n.w, FW), width(lab(n), FL) + 18) + GAP;
      const span = {}, X = {}, D = {};
      const size = (id, n) => { const ks = kids[id] || []; const s = ks.reduce((t, k) => t + size(k.w, k), 0); return span[id] = Math.max(n ? own(n) : width((M.twins.find(t => '@' + t.k === id) || {}).b || id.slice(1), FB, 500) + 60, s); };
      const place = (id, x0, d) => { const ks = kids[id] || []; D[id] = d; let x = x0 + (span[id] - ks.reduce((t, k) => t + span[k.w], 0)) / 2;
        ks.forEach(k => { place(k.w, x, d + 1); x += span[k.w]; });
        X[id] = ks.length ? (X[ks[0].w] + X[ks[ks.length - 1].w]) / 2 : x0 + span[id] / 2; };
      let x = 20; const TW = 70;
      M.twins.forEach(t => { size('@' + t.k, null); place('@' + t.k, x, 1); x += span['@' + t.k] + TW; });
      // a family whose root is its one base (hope, code) draws the base at the foot, with no root below it
      const off = M.twins.length === 1 && M.twins[0].b === M.root ? 1 : 0;
      const W = x - TW + 20, deep = Math.max(1, ...Object.values(D)), H = (deep + 1 - off) * ROW + 70;
      const Y = d => H - 52 - (d - off) * ROW;
      const rx = (X['@' + M.twins[0].k] + X['@' + M.twins[M.twins.length - 1].k]) / 2;
      svg.innerHTML = ''; svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.dataset.w = W; svg.dataset.h = H; fit();
      const defs = mk('defs', {}); const m = mk('marker', { id: 'wt-arrow', viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse' });
      m.appendChild(mk('path', { d: 'M1 1 L9 5 L1 9', fill: 'none', stroke: 'context-stroke', 'stroke-width': 1.6, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' })); defs.appendChild(m); svg.appendChild(defs);
      const gE = mk('g', { class: 'wt-edges' }), gN = mk('g', { class: 'wt-nodes' }); svg.appendChild(gE); svg.appendChild(gN);
      // the chain of the picked word, from the root up
      const chain = new Set(); for (let w = picked; w; ) { chain.add(w); const n = M.nodes.find(q => q.w === w); w = n ? n.p : null; }
      // a line leaves its word at a slant, turns under the new word and rises straight to it; the part sits on the straight stretch
      const edge = (x1, y1, x2, y2, label, hot) => {
        const knee = label ? Math.min(y1 - 6, y2 + 50) : y2;
        gE.appendChild(mk('path', { d: 'M' + x1 + ' ' + y1 + ' L' + x2 + ' ' + knee + (label ? ' L' + x2 + ' ' + y2 : ''), class: 'wt-line' + (hot ? ' hot' : ''), 'marker-end': 'url(#wt-arrow)' }));
        if (!label) return;
        const my = y2 + 30, w = width(label, FL) + 14;
        gE.appendChild(mk('rect', { x: x2 - w / 2, y: my - 12, width: w, height: 24, rx: 12, class: 'wt-pill' + (hot ? ' hot' : '') }));
        gE.appendChild(mk('text', { x: x2, y: my + 5, class: 'wt-aff' + (hot ? ' hot' : '') }, label));
      };
      if (!off) { gN.appendChild(mk('text', { x: rx, y: Y(0) + 8, class: 'wt-root' }, M.root));
        if (M.gloss) gN.appendChild(mk('text', { x: rx, y: Y(0) + 30, class: 'wt-gl' }, M.gloss)); }
      M.twins.forEach(t => { const id = '@' + t.k, hot = chain.has(id);
        if (!off) edge(rx, Y(0) - 18, X[id], Y(1) + 38, '', hot);
        gN.appendChild(mk('text', { x: X[id], y: Y(1) + 8, class: 'wt-base' }, t.b));
        if (t.h) gN.appendChild(mk('text', { x: X[id], y: Y(1) + 26, class: 'wt-gl' }, t.h)); });
      // history across the spelling: a dotted arc between two words on different branches, a ring by a word with a note
      const P = {}; vis.forEach(n => { P[n.w] = n; });
      (M.cross || []).forEach(c => { if (!P[c.a] || !P[c.b]) return;
        const x1 = X[c.a], y1 = Y(D[c.a]) - 20, x2 = X[c.b], y2 = Y(D[c.b]) - 20, hot = picked === c.a || picked === c.b;
        gE.appendChild(mk('path', { d: 'M' + x1 + ' ' + y1 + ' Q' + (x1 + x2) / 2 + ' ' + (Math.min(y1, y2) - 44) + ' ' + x2 + ' ' + y2, class: 'wt-cross' + (hot ? ' hot' : '') })); });
      vis.forEach(n => { if ((M.notes || {})[n.w]) gN.appendChild(mk('circle', { cx: X[n.w] + width(n.w, FW) / 2 + 8, cy: Y(D[n.w]) - 12, r: 3.5, class: 'wt-ring' })); });
      vis.forEach(n => { const hot = chain.has(n.w), pb = n.p[0] === '@';
        edge(X[n.p], Y(D[n.p]) - (pb ? 22 : 16), X[n.w], Y(D[n.w]) + 12, lab(n), hot);
        const t = mk('text', { x: X[n.w], y: Y(D[n.w]), class: 'wt-word' + (hot ? ' hot' : ''), tabindex: 0, role: 'button' }, n.w); t.dataset.w = n.w; gN.appendChild(t); });
      const hist = w => [(M.notes || {})[w]].concat((M.cross || []).filter(c => c.a === w || c.b === w).map(c => c.n)).filter(Boolean).map(t => '<span class="wt-hist">' + t + '</span>').join('');
      const sum = el.querySelector('.wt-sum'), pn = M.nodes.find(q => q.w === picked);
      sum.innerHTML = pn ? '<b>' + pn.s.replace(/[<&]/g, '') + '</b> &rarr; <i>' + pn.w + '</i> &middot; <a href="' + (el.dataset.up == null ? '../' : el.dataset.up) + 'walk.html?w=' + encodeURIComponent(pn.w) + '">walk it</a>' + hist(pn.w)
        : (vis.length ? 'Tap a word for its word sum.' : 'Choose a prefix to grow its limb.');
    }
    const fitB = el.querySelector('.wt-fit');
    // full screen (5 December 2026, Dante): the tree takes the whole screen; Fit then fits it both ways. Esc leaves.
    const fsB = el.querySelector('.wt-fs'), full = () => el.classList.contains('wt-full');
    // zoom (5 December 2026, Dante): the tree is drawn at a scale z and the box scrolls both ways. Fit sets z to
    // what fits; the buttons, ctrl + wheel or a trackpad pinch, and two fingers on a touch screen change it about the
    // point under the pointer; a drag with the mouse moves the tree. Changing the scale by hand turns Fit off.
    let z = 1;
    const zfit = () => { const W = +svg.dataset.w || 1, H = +svg.dataset.h || 1;
      return Math.max(0.15, Math.min(1.6, (box.clientWidth - 14) / W, full() ? (box.clientHeight - 16) / H : (box.clientWidth - 14) / W, full() ? 1.6 : 1)); };
    function apply() { svg.style.width = (+svg.dataset.w * z) + 'px'; svg.style.height = (+svg.dataset.h * z) + 'px'; svg.style.maxWidth = 'none';
      const zo = el.querySelector('.wt-zo'); if (zo) zo.textContent = Math.round(z * 100) + '%'; }
    function fit() { if (fitB.getAttribute('aria-pressed') === 'true') z = zfit(); apply(); }
    function zoomTo(nz, px, py) { nz = Math.max(0.15, Math.min(3, nz)); if (nz === z) return;
      const r = box.getBoundingClientRect(); if (px == null) { px = r.width / 2; py = r.height / 2; } else { px -= r.left; py -= r.top; }
      const cx = (box.scrollLeft + px) / z, cy = (box.scrollTop + py) / z;
      z = nz; fitB.setAttribute('aria-pressed', 'false'); apply();
      box.scrollLeft = cx * z - px; box.scrollTop = cy * z - py; }
    el.querySelector('.wt-zin').addEventListener('click', () => zoomTo(z * 1.25));
    el.querySelector('.wt-zout').addEventListener('click', () => zoomTo(z / 1.25));
    box.addEventListener('wheel', e => { if (!e.ctrlKey && !e.metaKey) return; e.preventDefault(); zoomTo(z * Math.exp(-e.deltaY * 0.01), e.clientX, e.clientY); }, { passive: false });
    // two fingers: the spread between them sets the scale, about the point between them
    let pinch = null; const dist = t => Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY);
    box.addEventListener('touchstart', e => { if (e.touches.length === 2) pinch = { d: dist(e.touches), z }; }, { passive: true });
    box.addEventListener('touchmove', e => { if (e.touches.length !== 2 || !pinch) return; e.preventDefault();
      zoomTo(pinch.z * dist(e.touches) / pinch.d, (e.touches[0].clientX + e.touches[1].clientX) / 2, (e.touches[0].clientY + e.touches[1].clientY) / 2); }, { passive: false });
    box.addEventListener('touchend', e => { if (e.touches.length < 2) pinch = null; }, { passive: true });
    ['gesturestart', 'gesturechange'].forEach(n => box.addEventListener(n, e => e.preventDefault()));       // Safari's own page pinch stays out of the box
    // a mouse drag on the tree moves it; a click on a word still picks it
    let drag = null;
    box.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse' || e.button !== 0) return; drag = { x: e.clientX, y: e.clientY, l: box.scrollLeft, t: box.scrollTop, moved: false }; });
    addEventListener('pointermove', e => { if (!drag) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (!drag.moved && Math.hypot(dx, dy) < 5) return; drag.moved = true; box.classList.add('wt-drag'); box.scrollLeft = drag.l - dx; box.scrollTop = drag.t - dy; });
    addEventListener('pointerup', () => { if (drag && drag.moved) { box.dataset.dragged = '1'; setTimeout(() => { delete box.dataset.dragged; }, 0); } drag = null; box.classList.remove('wt-drag'); });
    function setFull(on) { if (on === full()) return;
      el.classList.toggle('wt-full', on); document.documentElement.classList.toggle('wt-lock', on);
      fsB.setAttribute('aria-pressed', on); fsB.textContent = on ? 'Leave full screen' : 'Full screen';
      if (on) { fitB.dataset.was = fitB.getAttribute('aria-pressed'); fitB.dataset.z = z; fitB.setAttribute('aria-pressed', 'true'); if (el.requestFullscreen) el.requestFullscreen().catch(() => {}); }
      else { fitB.setAttribute('aria-pressed', fitB.dataset.was || 'false'); z = +fitB.dataset.z || 1; if (document.fullscreenElement === el) document.exitFullscreen().catch(() => {}); }
      requestAnimationFrame(fit); setTimeout(fit, 250); }
    fsB.addEventListener('click', () => setFull(!full()));
    // an iPad draws its own close button over the top left corner of a full-screen page: the switches move clear of it
    const ios = /iPad|iPhone|iPod/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
    document.addEventListener('fullscreenchange', () => { el.classList.toggle('wt-sysx', ios && document.fullscreenElement === el);
      if (!document.fullscreenElement && full()) setFull(false); else fit(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && full()) setFull(false); });
    addEventListener('resize', () => fit());
    fitB.addEventListener('click', () => { const on = fitB.getAttribute('aria-pressed') !== 'true'; fitB.setAttribute('aria-pressed', on); if (!on) z = 1; fit(); });
    const pick = e => { const t = e.target.closest('.wt-word'); if (!t || box.dataset.dragged) return; picked = picked === t.dataset.w ? null : t.dataset.w; draw(); };
    svg.addEventListener('click', pick);
    svg.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(e); } });
    mark(); (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(draw); draw();
  });
})();</script>"""

CSS = """
/* the tree as a view of a family page (5 December 2026): Word tree beside Word sums and Flow and matrix */
html:not([data-view="student"]) .cx.treeview .cchips, html:not([data-view="student"]) .cx.treeview .cpanels,
html:not([data-view="student"]) .cx.treeview .mx-note, html:not([data-view="student"]) .cx.treeview .ft-flow { display: none; }
.cx:not(.treeview) .wtree-in, html[data-view="student"] .wtree-in { display: none; }
.wtree-in { margin-top: 6px; }
/* word trees (4 December 2026): Dante's whiteboard drawing, the root at the bottom and a word at each stop */
.wt-bar { display: flex; flex-wrap: wrap; gap: 8px 12px; align-items: center; margin: 10px 0; }
.wt-limbs { display: flex; flex-wrap: wrap; gap: 6px; }
.wt-limbs button, .wt-fit { font: inherit; font-size: 0.88rem; border: 1px solid var(--line); border-radius: 999px; padding: 5px 13px; background: var(--card); color: var(--ink); cursor: pointer; }
.wt-limbs button[aria-pressed="true"], .wt-fit[aria-pressed="true"] { background: var(--ink); border-color: var(--ink); color: var(--paper); }
.wt-limbs button:focus-visible, .wt-fit:focus-visible { outline: 2px solid var(--modal); outline-offset: 2px; }
.wt-fit { margin-left: auto; }
.wt-box { overflow-x: auto; border: 1px solid var(--line); border-radius: 14px; background: var(--card); padding: 6px; }
.wt-svg { display: block; margin: 0 auto; height: auto; font-family: Lexend, system-ui, sans-serif; text-anchor: middle; }
.wt-line { stroke: var(--soft); stroke-width: 1.6; opacity: .7; }
.wt-line.hot { stroke: var(--modal); stroke-width: 2.6; opacity: 1; }
.wt-pill { fill: var(--card); stroke: var(--line); }
.wt-pill.hot { stroke: var(--modal); }
.wt-aff { font-size: 14px; fill: var(--modal); }
.wt-word { font-size: 19px; fill: var(--ink); cursor: pointer; }
.wt-word.hot { font-weight: 600; }
.wt-word:focus-visible { outline: 2px solid var(--modal); outline-offset: 3px; }
.wt-base { font-size: 26px; font-weight: 500; fill: var(--verb); }
.wt-root { font-size: 22px; fill: var(--ink); font-style: italic; }
.wt-gl { font-size: 13px; fill: var(--soft); }
.wt-sum { margin: 10px 0 4px; min-height: 1.5em; color: var(--soft); }
.wt-sum b { color: var(--ink); font-weight: 600; }
"""
