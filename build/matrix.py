"""Word matrices (24 November 2026): Melvyn Ramsden's word matrix (Real Spelling), as Pete Bowers brought it into
classrooms in structured word inquiry, built from the word sums the site already has.

One matrix per base spelling: tect, sign, duce and duct are each their own, because a matrix is built around one base
(a family whose base changes its spelling, like *deuk- or *leg-, shows that by having several). Its boxes hold only
parts that some word on the site carries in that place, counted outward from the base: the prefix next to the base,
the one before that; the suffix next to the base, the one after that.

A matrix offers paths that aren't words (over + de + tect). That is how Ramsden meant it: a learner builds a path and
checks it. So the builder says which paths are words in this family, and asks the learner to test the rest. It never
shows a joined spelling it hasn't been given, since the joins (e drop, y to i, doubling) are the lesson to work out.

Used on each family page (a Word sums / Matrix switch) and on the Parts page (a Matrix button on a root or base)."""
import html, json


def _key(p):
    return p.replace("(", "").replace(")", "").split(">")[0].split("+")[0]


_DICT = None
INFL = ("-s", "-es", "-ed", "-ing")

# Checked 30 November 2026, when Dante found knowed in the know matrix. The CMU Pronouncing Dictionary lists dialect,
# slang and rare forms beside standard ones, so a spelling being in it isn't enough.
# Verbs whose past is not -ed: no regular -ed form is offered for them (knew and known, not knowed).
IRREGULAR = {"know", "be", "do", "go", "see", "give", "get", "take", "make", "write", "ride", "read", "say", "keep",
             "eat", "sing", "forget", "beget", "mistake", "wind", "undo", "redo", "rewrite", "think", "bring", "buy",
             "catch", "teach", "find", "hold", "stand", "speak", "break", "choose", "drive", "fly", "grow", "throw"}
# Spellings the CMU list has that aren't standard written English, or are slang, archaic or rare as a plural or verb.
NOT_STANDARD = {"knowed", "beens", "dones", "moded", "informations", "todays", "somewheres", "aways", "prisoned",
                "duked", "duking", "illegals", "legals", "informals", "actives",
               "scientifics", "artisticals"}


def _known(w):
    global _DICT
    if _DICT is None:
        import cmudict
        _DICT = set(cmudict.words())
    return w in _DICT


def forms(w, parts):
    """A word's inflected forms (24 November 2026): -s or -es, -ed, -ing, with the joins written into the sum: the e
    drops (pro + duc(e) + ing), y turns to i (sign + i + fy>i + es), or the last consonant doubles. Only spellings
    the CMU Pronouncing Dictionary lists are kept, so a noun gets its plural and a verb its -ed and -ing."""
    import re
    if parts[-1] in INFL or not re.fullmatch(r"[a-z]+", w): return []
    last, head, out = parts[-1], parts[:-1], []
    drop = lambda p: p[:-1] + "(e)" if p.endswith("e") else p
    cy = re.search(r"[^aeiou]y$", w)
    if re.search(r"(s|x|z|ch|sh)$", w): out.append((w + "es", parts + ["-es"]))
    elif cy: out.append((w[:-1] + "ies", head + [last + ">i", "-es"]))
    else: out.append((w + "s", parts + ["-s"]))
    if w.endswith("e"):
        out += [(w + "d", head + [drop(last), "-ed"]), (w[:-1] + "ing", head + [drop(last), "-ing"])]
    elif cy:
        out += [(w[:-1] + "ied", head + [last + ">i", "-ed"]), (w + "ing", parts + ["-ing"])]
    else:
        out += [(w + "ed", parts + ["-ed"]), (w + "ing", parts + ["-ing"])]
        if re.search(r"[^aeiou][aeiou][bdgklmnprt]$", w):
            out += [(w + w[-1] + "ed", head + [last + "+" + w[-1], "-ed"]), (w + w[-1] + "ing", head + [last + "+" + w[-1], "-ing"])]
    return [(f, ps) for f, ps in out if _known(f) and f not in NOT_STANDARD
            and not (ps[-1] == "-ed" and _key(ps[-2]) in IRREGULAR)]


def analyse(base, sums):
    """The matrix's boxes and its words: ({position: {part: {words}}}, {"pre|base|suf": word}). Positions count out
    from the base: -1 is the prefix next to it, 1 the suffix next to it. Each word brings its inflected forms."""
    cols, words = {}, {}
    have = {w for w, _ in sums}
    extra = [f for w, ps in sums for f in forms(w, list(ps)) if f[0] not in have]
    seen = set()
    sums = list(sums) + [f for f in extra if not (f[0] in seen or seen.add(f[0]))]
    for w, parts in sums:
        ks = [_key(p) for p in parts]
        try: i = next(n for n, k in enumerate(ks) if k.strip("-") == base)
        except StopIteration: continue
        pre, suf = ks[:i], ks[i + 1:]
        if not pre and not suf: words[base] = w; continue
        for d, k in enumerate(reversed(pre), 1): cols.setdefault(-d, {}).setdefault(k, set()).add(w)
        for d, k in enumerate(suf, 1): cols.setdefault(d, {}).setdefault(k, set()).add(w)
        words["|".join(pre + [base] + suf)] = w
    return cols, words


MIN_CARDS = 3          # a matrix with this many words or more gets its own set of morpheme cards


def card_sets():
    """Every family matrix worth a set of morpheme cards: [(base, family, family label, cluster key, sums)], one per
    base spelling, the same list the family pages and the cards page both read."""
    import roots
    out, seen = [], set()
    for R in roots.ROOTS:
        if not R.get("clusters"): continue
        words = roots.cluster_words(R)
        for c in R["clusters"]:
            for sp in c["spells"]:
                if sp in seen: continue
                # every cluster of the family that has this spelling: sign silent and sign said make one set of cards
                sums = [(w, p) for c2, w, p, m, b in words if sp in c2["spells"] and p]
                if len(analyse(sp, sums)[1]) >= MIN_CARDS:
                    seen.add(sp); out.append((sp, R["slug"], R["label"], c["key"], sums))
    return out


_SETS = None


def cards_href(base, up=""):
    global _SETS
    if _SETS is None: _SETS = {b for b, *_ in card_sets()}
    return f"{up}tents/{base}.html" if base in _SETS else None


def build(base, sums, label=None, up=""):
    """base: the part's key ('tect'); sums: [(word, [part, ...])], parts as the sums write them ('pro-', 'tect',
    '-ion', '-at(e)'). Returns the matrix's html, or '' if no word adds anything to the base. up: the path to the
    site's root, for the link to this matrix's morpheme cards."""
    cols, words = analyse(base, sums)
    if not words: return ""
    order = lambda col: sorted(col, key=lambda k: (-len(col[k]), k))
    def box(pos):
        col = cols[pos]
        ps = "".join(f'<button type="button" class="mp" data-pos="{pos}" data-p="{html.escape(k)}">{html.escape(k.strip("-"))}</button>' for k in order(col))
        return f'<div class="mcol" data-pos="{pos}">{ps}</div>'
    pre = "".join(box(p) for p in sorted(p for p in cols if p < 0))
    suf = "".join(box(p) for p in sorted(p for p in cols if p > 0))
    chips = "".join(f'<button type="button" class="mw" data-path="{html.escape(k)}">{html.escape(w)}</button>'
                    for k, w in sorted(words.items(), key=lambda kv: (kv[0].count("|"), kv[1])))
    data = json.dumps(words, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (f'<div class="mtx" data-base="{html.escape(base)}" role="group" aria-label="{html.escape(label or base)}: the word matrix">'
            '<button type="button" class="mfull" aria-pressed="false">Full screen</button>'
            '<div class="masm" aria-live="polite"><div class="walk-stage masm-stage" role="img" aria-label="The word being built, marked" title="Tap to build it again"></div><p class="masm-cap"></p></div>'
            f'<div class="mgrid">{pre}<div class="mcol mbase"><span>{html.escape(base)}</span></div>{suf}</div>'
            f'<p class="mpath" aria-live="polite">Tap the parts to build a path, left to right. Any box can be skipped.</p>'
            f'<div class="mlist"><span>Words in it:</span> {chips}</div>'
            + (f'<p class="mcards"><a href="{cards_href(base, up)}">Morpheme cards for this matrix</a>, to print and stand up.</p>' if cards_href(base) else "")
            + f'<script type="application/json" class="mdata">{data}</script></div>')


CSS = """
/* word matrices (24 November 2026): Ramsden's matrix, built from the site's word sums */
.mtx { margin: 14px 0 18px; }
.mgrid { display: flex; align-items: center; flex-wrap: wrap; gap: 0; }
.mcol { display: grid; gap: 2px; padding: 8px 10px; border: 2px solid var(--ink); background: var(--card); margin-left: -2px; }
.mcol:first-child { margin-left: 0; }
.mbase { padding: 14px 20px; border-width: 3px; font-family: var(--display, serif); font-size: 1.9rem; color: var(--verb); z-index: 1; }
.mp { font: inherit; font-size: 1rem; line-height: 1.25; text-align: left; border: 0; border-radius: 6px; padding: 2px 8px; background: transparent; color: var(--ink); cursor: pointer; }
.mp:hover { background: var(--line); }
.mp.on { background: var(--ink); color: var(--paper); }
.mpath { margin: 10px 0 4px; min-height: 1.5em; color: var(--soft); }
.mpath b { color: var(--ink); font-weight: 600; }
.mpath .yes { color: var(--subject); font-weight: 600; }
.mpath .test { color: var(--verb); }
.mlist { display: flex; flex-wrap: wrap; gap: 4px 6px; align-items: baseline; font-size: 0.9rem; color: var(--soft); margin: 0; }
.mlist .mw { font: inherit; font-style: italic; border: 1px solid var(--line); border-radius: 999px; padding: 1px 10px; background: transparent; color: var(--ink); cursor: pointer; }
.mlist .mw.on { border-color: var(--ink); }
.mx-switch { display: inline-flex; gap: 2px; padding: 2px; border: 1px solid var(--line); border-radius: 999px; margin: 0 0 12px; }
.mx-switch button { font: inherit; font-size: 0.85rem; border: 0; border-radius: 999px; padding: 5px 14px; background: transparent; color: var(--soft); cursor: pointer; }
.mx-switch button[aria-checked="true"] { background: var(--ink); color: var(--paper); }
.cx.mtxview .cgroup, .cx.mtxview .pcard { display: none; }
.cx:not(.mtxview) .mtx { display: none; }
.ppart .mtx[hidden] { display: none; }
.mcards { margin: 8px 0 0; font-size: 0.9rem; }
.mfull { font: inherit; font-size: 0.85rem; border: 1px solid var(--line); border-radius: 999px; padding: 4px 12px; background: var(--card); color: var(--ink); cursor: pointer; margin: 0 0 10px; }
.mtx.mfs { position: fixed; inset: 0; z-index: 200; margin: 0; background: var(--paper); overflow: auto; padding: 3vh 4vw; display: grid; align-content: center; justify-items: center; gap: 2vh; }
.mtx.mfs .mfull { position: fixed; top: 14px; right: 16px; font-size: 1rem; padding: 8px 16px; }
.mtx.mfs .mcol { padding: 1.2vh 1.4vw; border-width: 3px; margin-left: -3px; }
.mtx.mfs .mp { font-size: clamp(1.3rem, 2.8vw, 2.8rem); padding: 0.2vh 0.8vw; }
.mtx.mfs .mbase { font-size: clamp(2.8rem, 6.5vw, 6.5rem); padding: 2vh 2.4vw; border-width: 5px; }
.mtx.mfs .mpath { font-size: clamp(1.1rem, 2.2vw, 2.1rem); text-align: center; }
.mtx.mfs .mlist { font-size: clamp(0.95rem, 1.6vw, 1.5rem); justify-content: center; max-width: 92vw; }
.mtx.mfs .mcards { display: none; }
body.mfs-on { overflow: hidden; }
/* the assembly (29 November 2026): on the full screen, the word being built is drawn above the matrix, a join at a time */
.masm { display: none; }
.mtx.mfs .masm { display: grid; justify-items: center; gap: 0.6vh; width: 100%; }
.mtx.mfs .masm-stage { margin: 0; padding: 0; border: 0; background: transparent; height: 30vh; width: 100%; }
.mtx.mfs .masm-stage svg { width: auto; max-width: 92vw; height: 100%; max-height: 30vh; }
.mtx.mfs .masm-stage .plainp { font-family: Lexend, system-ui, sans-serif; font-size: clamp(2rem, 6vw, 5rem); color: var(--ink); display: flex; align-items: center; gap: 0.35em; }
.mtx.mfs .masm-stage .plainp i { width: 0; height: 1.3em; border-left: 3px dashed var(--modal); }
.mtx.mfs .masm-cap { margin: 0; min-height: 1.5em; font-size: clamp(1rem, 1.8vw, 1.6rem); color: var(--soft); text-align: center; }
.mtx.mfs .masm-cap i { font-family: var(--display, serif); color: var(--ink); }
.mx-open { font: inherit; font-size: 0.85rem; border: 1px solid var(--line); border-radius: 999px; padding: 4px 12px; background: var(--card); color: var(--ink); cursor: pointer; margin: 4px 0; }
"""

JS = """<script>(() => {
  const join = ps => ps.map(p => p.replace(/^-|-$/g, '')).join(' + ');
  function state(m) {
    const base = m.dataset.base, sel = [...m.querySelectorAll('.mp.on')].map(b => [+b.dataset.pos, b.dataset.p]);
    const pre = sel.filter(s => s[0] < 0).sort((a, b) => a[0] - b[0]).map(s => s[1]);
    const suf = sel.filter(s => s[0] > 0).sort((a, b) => a[0] - b[0]).map(s => s[1]);
    return pre.concat([base], suf);
  }
  // The assembly, on the full screen (29 November 2026): the word being built, drawn above the matrix. A word of the
  // family plays its own build from the Word walk's drawings: the first part marked, each join with what it changes,
  // then the whole word with every mark and its seams. A path that isn't in the family shows its parts with seams.
  const css = document.querySelector('link[rel="stylesheet"][href*="site.css"]'), up = css ? css.getAttribute('href').replace(/site\\.css.*$/, '') : '', wcache = {};
  const wid = w => 'w-' + w.toLowerCase().replace(/[\u2019']/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const svgOf = d => `<svg viewBox="0 0 ${d.W} ${d.H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${d.svg}</svg>`;
  async function assemble(m, path, w) {
    const st = m.querySelector('.masm-stage'), cap = m.querySelector('.masm-cap'); if (!st) return;
    const run = (m._run = (m._run || 0) + 1), live = () => m._run === run, wait = ms => new Promise(r => setTimeout(r, ms));
    const plain = () => { st.innerHTML = '<span class="plainp">' + path.map(p => '<span>' + p.replace(/^-|-$/g, '').replace(/[<&]/g, '') + '</span>').join('<i></i>') + '</span>'; cap.innerHTML = ''; };
    const whole = (f, ms) => { st.innerHTML = svgOf(f); st.querySelectorAll('line.nz4').forEach(l => { l.setAttribute('pathLength', '1'); l.classList.add('dr'); });
      st.getBoundingClientRect(); requestAnimationFrame(() => st.querySelectorAll('[class*="nz"]').forEach(el => { if (el.classList.contains('tip')) el.style.transitionDelay = '.8s'; el.classList.add('on'); })); return wait(ms); };
    st.onclick = () => assemble(m, path, w);
    if (!w) { plain(); return; }
    let rec = wcache[w];
    if (rec === undefined) { try { const r = await fetch(up + 'walk/' + wid(w) + '.json'); rec = wcache[w] = r.ok ? await r.json() : null; } catch (e) { rec = wcache[w] = null; } }
    if (!live()) return;
    const f = rec && rec.forms && rec.forms[0]; if (!f) { plain(); return; }
    for (const b of (f.build || [])) {
      if (b.kind === 'walk') { cap.innerHTML = 'Start with <i>' + b.w + '</i>.'; await whole(b, 1500); }
      else { st.innerHTML = svgOf(b); cap.innerHTML = b.kind === 'join' ? b.cap : '<i>' + b.w + '</i>';
        await wait(b.kind === 'word' ? 1400 : /class="j[mpn]/.test(b.svg) ? 5600 : /jsh/.test(b.svg) ? 4300 : 3200); }
      if (!live()) return;
    }
    cap.innerHTML = '<i>' + rec.w + '</i>' + (f.sumtxt ? ': ' + f.sumtxt : '');
    whole(f, 0);
  }
  function say(m) {
    const words = JSON.parse(m.querySelector('.mdata').textContent), path = state(m), out = m.querySelector('.mpath');
    m.querySelectorAll('.mw').forEach(b => b.classList.toggle('on', b.dataset.path === path.join('|')));
    if (path.length === 1) { assemble(m, path, words[path[0]] || null); out.textContent = 'Tap the parts to build a path, left to right. Any box can be skipped.'; return; }
    const w = words[path.join('|')];
    assemble(m, path, w);
    out.innerHTML = '<b>' + join(path) + '</b> ' + (w ? '&rarr; <span class="yes">' + w + '</span>: a word in this family.'
      : '<span class="test">is not in this family. Is it a word? Say it, use it in a sentence, check a dictionary.</span>');
  }
  document.addEventListener('click', e => {
    const p = e.target.closest('.mtx .mp'), w = e.target.closest('.mtx .mw');
    if (p) { const m = p.closest('.mtx'), on = !p.classList.contains('on');
      m.querySelectorAll(`.mp[data-pos="${p.dataset.pos}"]`).forEach(b => b.classList.remove('on')); p.classList.toggle('on', on); say(m); }
    if (w) { const m = w.closest('.mtx'), path = w.dataset.path.split('|'), base = m.dataset.base, i = path.indexOf(base);
      m.querySelectorAll('.mp').forEach(b => b.classList.remove('on'));
      path.forEach((k, n) => { if (n === i) return; const pos = n < i ? n - i : n - i;
        const b = m.querySelector(`.mp[data-pos="${pos}"][data-p="${CSS.escape(k)}"]`); if (b) b.classList.add('on'); });
      say(m); }
    const o = e.target.closest('.mx-open'); if (o) { const m = o.nextElementSibling; m.hidden = !m.hidden;
      o.textContent = m.hidden ? 'Show the matrix' : 'Hide the matrix'; }
  });
  // full screen for the board (24 November 2026): the matrix fills the window, and the browser's own full screen
  // where it allows one (an iPad does, an iPhone doesn't); Escape or the button again comes back
  const fsEl = () => document.fullscreenElement || document.webkitFullscreenElement;
  function board(m, on) {
    m.classList.toggle('mfs', on); document.body.classList.toggle('mfs-on', on); if (on) say(m);
    const b = m.querySelector('.mfull'); b.textContent = on ? 'Exit full screen' : 'Full screen'; b.setAttribute('aria-pressed', on);
    try {
      if (on && !fsEl()) (m.requestFullscreen || m.webkitRequestFullscreen || (() => {})).call(m);
      if (!on && fsEl()) (document.exitFullscreen || document.webkitExitFullscreen).call(document);
    } catch (e) {}
  }
  document.addEventListener('click', e => { const b = e.target.closest('.mtx .mfull'); if (b) { const m = b.closest('.mtx'); board(m, !m.classList.contains('mfs')); } });
  document.addEventListener('keydown', e => { const m = document.querySelector('.mtx.mfs'); if (m && e.key === 'Escape') board(m, false); });
  const left = () => { const m = document.querySelector('.mtx.mfs'); if (m && !fsEl()) board(m, false); };
  document.addEventListener('fullscreenchange', left); document.addEventListener('webkitfullscreenchange', left);
  // the family pages' switch: word sums or matrices, remembered in this browser
  document.querySelectorAll('.mx-switch').forEach(sw => {
    const cx = sw.closest('.cx'), bs = [...sw.querySelectorAll('button')];
    const set = v => { cx.classList.toggle('mtxview', v === 'matrix'); bs.forEach(b => b.setAttribute('aria-checked', b.dataset.v === v));
      try { localStorage.setItem('familyview', v); } catch (e) {} };
    bs.forEach(b => b.addEventListener('click', () => set(b.dataset.v)));
    let v = 'matrix'; try { v = localStorage.getItem('familyview') || 'matrix'; } catch (e) {}   // the matrix first (28 November 2026)
    set(v);
  });
})();</script>"""
