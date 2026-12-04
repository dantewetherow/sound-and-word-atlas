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

TREES = {"skribh": ("scribe", "script")}        # family slug: its twin bases, in the order drawn (clusters' keys)
OPEN = {"skribh": ["de-"]}
# why the family has two bases, with the source the family page already cites for it
TWINS_NOTE = {"skribh": "The two bases are two forms of one Latin verb: <i>scr&imacr;bere</i>, to write (Watkins 2011), and its past form "
                        "<i>scr&imacr;ptus</i>, written (Allen and Greenough, &sect;15.6)."}                      # the limbs shown first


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


def model(R, words):
    """words: roots.cluster_words(R). Returns the tree's data: twins, and every word with its parent, the affixes on
    the line to it, and its limb (the prefix nearest the base on the first word of its chain)."""
    twins = TREES[R["slug"]]
    heads = {c["key"]: c.get("head", "") for c in R["clusters"]}
    spells = {c["key"]: set(c["spells"]) for c in R["clusters"]}
    nodes = []
    for t in twins:
        fam = []
        for c, w, parts, mean, bold in words:
            if c["key"] != t or not parts: continue
            ks = [_key(p) for p in parts]
            b = next((i for i, k in enumerate(ks) if k in spells[t]), None)
            if b is None: continue
            fam.append({"w": w, "pre": ks[:b], "suf": ks[b + 1:], "sum": " + ".join(p.strip("-") for p in parts)})
        by = {(tuple(f["pre"]), tuple(f["suf"])): f for f in fam}
        for f in fam:
            if not f["pre"] and not f["suf"]: continue                       # the base itself: the twin's own node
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
                par, i, j = "@" + t, len(f["pre"]), 0
            f["par"] = par
            pre_, suf_ = [_show(p) for p in f["pre"][:i]], [_show(p) for p in f["suf"][j:]]
            f["add"] = " ".join(pre_) + (" \u2026 " if pre_ and suf_ else "") + " ".join(suf_)
        for f in fam:
            if "par" not in f: continue
            top = f
            while not top["par"].startswith("@"): top = next(x for x in fam if x["w"] == top["par"])
            limb = top["pre"][-1] if top["pre"] else ""
            nodes.append({"w": f["w"], "p": f["par"], "a": f["add"], "t": t, "l": limb, "s": f["sum"]})
    limbs = sorted({n["l"] for n in nodes if n["l"]})
    return {"root": R["root"], "gloss": R.get("gloss", ""), "twins": [{"k": t, "h": heads.get(t, "")} for t in twins],
            "nodes": nodes, "limbs": limbs, "open": OPEN.get(R["slug"], limbs[:1])}


def section(R, words):
    if R["slug"] not in TREES: return ""
    M = model(R, words)
    a, b = (t["k"] for t in M["twins"])
    data = json.dumps(M, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f"""<section class="about wtree-sec" aria-labelledby="tree-h"><div class="wrap">
<h2 id="tree-h">The word tree</h2>
<p class="sub t-only">The root is at the bottom, with a branch to each of its two bases, <b>{html.escape(a)}</b> and <b>{html.escape(b)}</b>. Each word grows from the word it is built on, and the part that makes it is written on the line. Choose a prefix to grow its limb on both bases. Tap a word for its word sum.</p>
<div class="wtree" role="group" aria-label="{html.escape(R["root"])}: the word tree">
<div class="wt-bar"><span class="wt-limbs" role="group" aria-label="Limbs to show"></span><button type="button" class="wt-fit" aria-pressed="false">Fit to the screen</button></div>
<div class="wt-box"><svg class="wt-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The word tree"></svg></div>
<p class="wt-sum" aria-live="polite">Tap a word for its word sum.</p>
<script type="application/json" class="wt-data">{data}</script>
</div>
<p class="sub t-only">The tree is Dante Wetherow&rsquo;s whiteboard drawing. Where no word stands between two words, the line carries both parts: there is no <i>descript</i>, so <i>description</i> grows from <i>script</i> with de- and -ion. {TWINS_NOTE.get(R["slug"], "")}</p>
{JS}
</div></section>
"""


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
      const size = (id, n) => { const ks = kids[id] || []; const s = ks.reduce((t, k) => t + size(k.w, k), 0); return span[id] = Math.max(n ? own(n) : width(id.slice(1), FB, 500) + 60, s); };
      const place = (id, x0, d) => { const ks = kids[id] || []; D[id] = d; let x = x0 + (span[id] - ks.reduce((t, k) => t + span[k.w], 0)) / 2;
        ks.forEach(k => { place(k.w, x, d + 1); x += span[k.w]; });
        X[id] = ks.length ? (X[ks[0].w] + X[ks[ks.length - 1].w]) / 2 : x0 + span[id] / 2; };
      let x = 20; const TW = 70;
      M.twins.forEach(t => { size('@' + t.k, null); place('@' + t.k, x, 1); x += span['@' + t.k] + TW; });
      const W = x - TW + 20, deep = Math.max(1, ...Object.values(D)), H = (deep + 1) * ROW + 70;
      const Y = d => H - 52 - d * ROW;
      const rx = (X['@' + M.twins[0].k] + X['@' + M.twins[M.twins.length - 1].k]) / 2;
      svg.innerHTML = ''; svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.dataset.w = W; fit();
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
      gN.appendChild(mk('text', { x: rx, y: Y(0) + 8, class: 'wt-root' }, M.root));
      if (M.gloss) gN.appendChild(mk('text', { x: rx, y: Y(0) + 30, class: 'wt-gl' }, M.gloss));
      M.twins.forEach(t => { const id = '@' + t.k, hot = chain.has(id);
        edge(rx, Y(0) - 18, X[id], Y(1) + 38, '', hot);
        gN.appendChild(mk('text', { x: X[id], y: Y(1) + 8, class: 'wt-base' }, t.k));
        if (t.h) gN.appendChild(mk('text', { x: X[id], y: Y(1) + 26, class: 'wt-gl' }, t.h)); });
      vis.forEach(n => { const hot = chain.has(n.w), pb = n.p[0] === '@';
        edge(X[n.p], Y(D[n.p]) - (pb ? 22 : 16), X[n.w], Y(D[n.w]) + 12, lab(n), hot);
        const t = mk('text', { x: X[n.w], y: Y(D[n.w]), class: 'wt-word' + (hot ? ' hot' : ''), tabindex: 0, role: 'button' }, n.w); t.dataset.w = n.w; gN.appendChild(t); });
      const sum = el.querySelector('.wt-sum'), pn = M.nodes.find(q => q.w === picked);
      sum.innerHTML = pn ? '<b>' + pn.s.replace(/[<&]/g, '') + '</b> &rarr; <i>' + pn.w + '</i> &middot; <a href="../walk.html?w=' + encodeURIComponent(pn.w) + '">walk it</a>'
        : (vis.length ? 'Tap a word for its word sum.' : 'Choose a prefix to grow its limb.');
    }
    const fitB = el.querySelector('.wt-fit');
    function fit() { const f = fitB.getAttribute('aria-pressed') === 'true'; svg.style.width = f ? '100%' : svg.dataset.w + 'px'; svg.style.maxWidth = f ? svg.dataset.w + 'px' : 'none'; }
    fitB.addEventListener('click', () => { fitB.setAttribute('aria-pressed', fitB.getAttribute('aria-pressed') !== 'true'); fit(); });
    const pick = e => { const t = e.target.closest('.wt-word'); if (!t) return; picked = picked === t.dataset.w ? null : t.dataset.w; draw(); };
    svg.addEventListener('click', pick);
    svg.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(e); } });
    mark(); (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(draw); draw();
  });
})();</script>"""

CSS = """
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
