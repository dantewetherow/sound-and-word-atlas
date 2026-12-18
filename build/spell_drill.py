"""Spelling drill (1 December 2026): spelling-drill.html, beside the Word drill.

Dante asked for the Word drill turned round: the learner hears the word and a sentence, doesn't see the word, and
spells it. The voice is the browser's own (speechSynthesis), to try the drill before any recording is made; his own
voice can replace it later, a file a word. The words and sentences are the spelling lists' own (lists.LISTS, the lists
that belong to a step), so the drill grows as lists are written.

Two ways in. Spell: the chosen steps' words, typed and checked, or written on paper and rated with the Word drill's
three buttons; a miss comes back after about three cards and a near miss after about eight. Find a starting step: from
step 1 up, two words a step and a third if one is missed; it stops at the first step where two are missed. The end
screen is made to show a teacher: what was spelled, what was typed for each miss, and the step to start at. The finder
is ours and untested: it gives a place to start, not a score.

Nothing is saved but the settings (this browser) and the last result (this tab, until it is closed). No names."""
import html, json, re


def data():
    import lists
    out = {}
    for L in lists.LISTS:
        if L.get("group") != "step": continue
        try: n = int(L["n"])
        except Exception: continue
        items = []
        for row in L["words"]:
            w, s = row[0], row[-1]
            s = html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()
            if not s or not re.fullmatch(r"[A-Za-z'’]+", w): continue
            items.append([w, s])
        if items: out[n] = {"n": n, "t": html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"^Step \d+: ", "", L["title"]))), "u": f"lists/{L['slug']}.html", "w": items}
    return [out[n] for n in sorted(out)]


def write(door_page, X):
    D = data()
    chips = "".join(f'<button type="button" class="wd-chip" id="step-{d["n"]}" data-n="{d["n"]}" aria-pressed="false">'
                    f'<b>{d["n"]}</b><span>{html.escape(d["t"])}</span></button>' for d in D)
    seg = lambda key, label, opts: (f'<div class="wd-opt"><span class="wd-lab" aria-hidden="true">{label}</span><div class="seg" role="radiogroup" aria-label="{label}">' + "".join(
        f'<button type="button" role="radio" aria-checked="false" data-{key}="{v}">{t}</button>' for v, t in opts) + "</div></div>")
    inner = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="progressions.html">Steps</a> &middot; Spelling drill</p>
<h1>Spelling drill</h1>
<p class="lead">Hear a word and a sentence, then spell the word. The words are each step&rsquo;s spelling list.</p>
</div></section>
<section class="about wd sd" aria-labelledby="sd-h"><div class="wrap">
<p class="sd-novoice" hidden>This browser has no voice to read the words aloud. Try the drill in Chrome, Edge or Safari.</p>
<h2 id="sd-h">Steps</h2>
<div class="wd-quick" role="group" aria-label="Choose steps"><button type="button" data-pick="1-4">Steps 1 to 4</button><button type="button" data-pick="1-12">1 to 12</button><button type="button" data-pick="13-15">13 to 15</button><button type="button" data-pick="16-27">16 to 27</button><button type="button" data-pick="28-38">28 to 38</button><button type="button" data-pick="39-47">39 to 47</button><button type="button" data-pick="none">Clear</button></div>
<div class="wd-chips" role="group" aria-label="Steps in the drill">{chips}</div>
<div class="tm-set wd-set" role="group" aria-label="Drill settings">
  {seg("answer", "Answer", [("type", "Typed and checked"), ("paper", "On paper")])}
  {seg("order", "Order", [("in", "Easiest first"), ("mix", "Shuffled")])}
  {seg("speed", "Voice", [("0.8", "Slow"), ("1", "Usual speed")])}
</div>
<div class="wd-go-row"><button type="button" class="tm-go sd-go">Spell</button><button type="button" class="tm-go sd-find">Find a starting step</button><button type="button" class="sd-test">Test the voice</button><span class="wd-n" aria-live="polite"></span></div>
<div class="wd-tab sd-last" hidden></div>
<p class="sub t-only"><b>Spell</b> runs the chosen steps&rsquo; words. The drill says the word, a sentence, and the word again, and never shows it first. With <i>Typed and checked</i> the learner types the word and the drill checks it. With <i>On paper</i> the learner writes, the word is shown, and you rate it: Again, Nearly or Got it. A miss comes back after about three cards.</p>
<p class="sub t-only"><b>Find a starting step</b> begins at step 1 with two words a step, and a third if one is missed. It stops at the first step where two are missed. The end screen is for the learner to show you: every word, what was typed for each miss, and the step to start at. Copy that step into <a href="tracker.html">the tracker</a>.</p>
<p class="sub t-only">The finder is ours and hasn&rsquo;t been tested with learners. It gives a place to start, not a score. The voice is the browser&rsquo;s own, so it differs from one device to the next, and it says some words oddly. Nothing is saved but the settings, and the last result in this tab until the tab is closed. The drill takes no names.</p>
</div></section>
<div class="tm-drill wd-drill sd-drill" hidden role="dialog" aria-modal="true" aria-label="Spelling drill" tabindex="-1">
  <div class="tm-dbar"><span class="tm-count" aria-live="polite"></span><span class="wd-step"></span><span class="tm-clock"></span><button type="button" class="tm-close" aria-label="Stop the drill">&times;</button></div>
  <div class="tm-prog"><i></i></div>
  <div class="tm-card sd-card">
    <button type="button" class="sd-hear">Hear it again</button>
    <form class="sd-form" autocomplete="off"><label class="sr" for="sd-in">Spell the word</label><input id="sd-in" class="sd-in" type="text" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" inputmode="text"><button type="submit" class="tm-go sd-check">Check</button></form>
    <button type="button" class="tm-go sd-show" hidden>Show the word</button>
    <div class="sd-out" aria-live="polite"></div>
    <button type="button" class="tm-go sd-next" hidden>Next</button>
  </div>
  <div class="wd-rate sd-rate" hidden role="group" aria-label="How well was it spelled?"><button type="button" data-rate="r" class="wd-r">Again <kbd>1</kbd></button><button type="button" data-rate="y" class="wd-y">Nearly <kbd>2</kbd></button><button type="button" data-rate="g" class="wd-g">Got it <kbd>3</kbd></button></div>
  <div class="tm-end sd-end" hidden><div class="sd-result"></div><p><button type="button" class="tm-again sd-print">Print</button> <button type="button" class="tm-done">Done</button></p></div>
</div>
<script type="application/json" class="sd-data">{json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>
{JS}"""
    door_page("spelling-drill", "Spelling drill · Sounds and Words, Assembled",
              "Hear a word and a sentence, then spell it: each step's spelling list as a drill, typed and checked or written on paper, with a finder for the step to start at.", inner)


JS = r"""<script>(() => {
  const page = document.querySelector('.sd'); if (!page) return;
  const D = JSON.parse(document.querySelector('.sd-data').textContent);
  const esc = x => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const get = (k, d) => { try { return localStorage.getItem('sdrill:' + k) || d; } catch (e) { return d; } };
  const put = (k, v) => { try { localStorage.setItem('sdrill:' + k, v); } catch (e) {} };
  const opt = { answer: get('answer', 'type'), order: get('order', 'in'), speed: get('speed', '0.8') };
  const chips = [...page.querySelectorAll('.wd-chip')], n = page.querySelector('.wd-n');
  const chosen = () => chips.filter(c => c.getAttribute('aria-pressed') === 'true').map(c => +c.dataset.n);
  const count = () => { const k = D.filter(d => chosen().includes(d.n)).reduce((a, d) => a + d.w.length, 0); n.textContent = chosen().length ? k + ' words' : 'Choose a step.'; };
  const pick = ns => { chips.forEach(c => c.setAttribute('aria-pressed', ns.includes(+c.dataset.n))); put('steps', ns.join(',')); count(); };
  page.querySelectorAll('.wd-set .seg').forEach(seg => {
    const bs = [...seg.querySelectorAll('button')], key = Object.keys(bs[0].dataset)[0];
    const mark = () => bs.forEach(b => b.setAttribute('aria-checked', b.dataset[key] === opt[key])); mark();
    bs.forEach(b => b.addEventListener('click', () => { opt[key] = b.dataset[key]; put(key, opt[key]); mark(); }));
  });
  page.addEventListener('click', e => {
    const c = e.target.closest('.wd-chip'); if (c) { c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') !== 'true'); put('steps', chosen().join(',')); count(); }
    const q = e.target.closest('[data-pick]'); if (q) { const v = q.dataset.pick; pick(v === 'none' ? [] : D.map(d => d.n).filter(x => x >= +v.split('-')[0] && x <= +v.split('-')[1])); }
  });
  const h = (location.hash.match(/^#step-(\d+)$/) || [])[1];
  pick(h ? [+h] : get('steps', '1,2,3,4').split(',').filter(Boolean).map(Number).filter(x => D.some(d => d.n === x)));

  // the voice: the browser's own, Canadian English where the device has it
  const synth = window.speechSynthesis; let voice = null;
  const choose = () => { const vs = synth ? synth.getVoices() : []; voice = vs.find(v => /en[-_]CA/i.test(v.lang)) || vs.find(v => /en[-_]US/i.test(v.lang)) || vs.find(v => /^en/i.test(v.lang)) || null; };
  if (synth) { choose(); if (synth.addEventListener) synth.addEventListener('voiceschanged', choose); } else page.querySelector('.sd-novoice').hidden = false;
  const say = (text, rate) => { if (!synth) return; const u = new SpeechSynthesisUtterance(text); u.lang = voice ? voice.lang : 'en-CA'; if (voice) u.voice = voice; u.rate = rate; synth.speak(u); };
  const hear = it => { if (!synth) return; synth.cancel(); const r = +opt.speed; say(it.w, r * 0.9); say(it.s, r); say(it.w, r * 0.9); };
  page.querySelector('.sd-test').addEventListener('click', () => hear({ w: 'ship', s: 'The ship is in the bay.' }));

  const dr = document.querySelector('.sd-drill'), cnt = dr.querySelector('.tm-count'), stepl = dr.querySelector('.wd-step'), clock = dr.querySelector('.tm-clock'),
        bar = dr.querySelector('.tm-prog i'), end = dr.querySelector('.sd-end'), card = dr.querySelector('.sd-card'), inp = dr.querySelector('.sd-in'),
        form = dr.querySelector('.sd-form'), out = dr.querySelector('.sd-out'), nextB = dr.querySelector('.sd-next'), showB = dr.querySelector('.sd-show'), rateB = dr.querySelector('.sd-rate');
  const css = document.querySelector('link[rel="stylesheet"][href*="site.css"]'), up = css ? css.getAttribute('href').replace(/site\.css.*$/, '') : '';
  const wid = w => 'w-' + w.toLowerCase().replace(/[’']/g, '_').replace(/[^a-z0-9_]+/g, '-').replace(/^-|-$/g, '');
  async function drawn(w) { try { const r = await (await fetch(up + 'walk/' + wid(w) + '.json')).json(), f = r.forms && r.forms[0];
      if (f) return `<svg viewBox="0 0 ${f.W} ${f.H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(w)}, marked">${f.svg}</svg>`; } catch (e) {}
    return '<span class="sd-plain">' + esc(w) + '</span>'; }
  const lev = (a, b) => { const m = [...Array(a.length + 1)].map((_, i) => [i]); for (let j = 1; j <= b.length; j++) m[0][j] = j;
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) m[i][j] = Math.min(m[i - 1][j] + 1, m[i][j - 1] + 1, m[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); return m[a.length][b.length]; };
  const norm = x => x.trim().toLowerCase().replace(/[’`]/g, "'");
  const mmss = ms => { const s = Math.round(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  let deck = [], i = 0, log = [], finder = null, t0 = 0, tick = null, waiting = false;
  function card_() {
    const it = deck[i]; waiting = false;
    cnt.textContent = finder ? 'Word ' + (log.length + 1) : (i + 1) + ' of ' + deck.length; bar.style.width = finder ? (it.n / D[D.length - 1].n * 100) + '%' : ((i + 1) / deck.length * 100) + '%';
    stepl.textContent = finder ? 'Finding a starting step' : 'Step ' + it.n + ': ' + it.t;
    out.innerHTML = ''; nextB.hidden = true; rateB.hidden = true; inp.value = '';
    const typed = finder || opt.answer === 'type'; form.hidden = !typed; showB.hidden = typed; inp.disabled = false;
    hear(it); if (typed) inp.focus({ preventScroll: true });
  }
  async function reveal(it, typed, r) {
    const pic = await drawn(it.w);
    out.innerHTML = (typed === null ? '' : r === 'g' ? '<p class="sd-ok">Yes.</p>' : '<p class="sd-no">You wrote <b>' + esc(typed || '(nothing)') + '</b>. The word is:</p>') + '<div class="sd-word">' + pic + '</div><p class="sd-sent">' + esc(it.s) + '</p>';
  }
  function record(it, typed, r) {
    log.push({ n: it.n, t: it.t, w: it.w, typed, r });
    if (!finder && r !== 'g') deck.splice(Math.min(deck.length, i + (r === 'r' ? 4 : 9)), 0, it);
  }
  form.addEventListener('submit', async e => { e.preventDefault(); if (waiting || !end.hidden) return; const it = deck[i], typed = norm(inp.value); if (!typed) { hear(it); return; }
    const d = lev(typed, norm(it.w)), r = d === 0 ? 'g' : d === 1 ? 'y' : 'r';
    waiting = true; inp.disabled = true; record(it, typed, r); await reveal(it, typed, r); nextB.hidden = false; nextB.focus(); });
  showB.addEventListener('click', async () => { showB.hidden = true; await reveal(deck[i], null, null); rateB.hidden = false; });
  rateB.addEventListener('click', e => { const b = e.target.closest('[data-rate]'); if (!b) return; record(deck[i], null, b.dataset.rate); advance(); });
  nextB.addEventListener('click', advance);
  dr.querySelector('.sd-hear').addEventListener('click', () => { hear(deck[i]); if (!form.hidden && !inp.disabled) inp.focus({ preventScroll: true }); });
  function advance() {
    if (finder) {
      // two words a step, a third if one is missed; two misses at a step stops the finder there
      const st = finder.cur, got = log.filter(l => l.n === st.n), ok = got.filter(l => l.r === 'g').length, bad = got.length - ok;
      if (bad >= 2) return finish(st.n);
      if (ok >= 2) { const k = D.indexOf(st) + 1; if (k >= D.length) return finish(null); finder.cur = D[k]; deck = [word(D[k], 0)]; i = 0; return card_(); }
      deck = [word(st, got.length)]; i = 0; return card_();
    }
    if (i + 1 >= deck.length) return finish();
    i++; card_();
  }
  const word = (d, k) => ({ n: d.n, t: d.t, w: d.w[k % d.w.length][0], s: d.w[k % d.w.length][1] });
  function finish(startAt) {
    clearInterval(tick); if (synth) synth.cancel();
    const good = log.filter(l => l.r === 'g').length, by = {};
    log.forEach(l => (by[l.n] = by[l.n] || { t: l.t, rows: [] }).rows.push(l));
    const when = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
    let h = '<h2>' + (finder ? 'Finding a starting step' : 'Spelling drill') + '</h2><p class="sd-when">' + when + ' &middot; ' + mmss(Date.now() - t0) + '</p>';
    if (finder) h += '<p class="sd-big">' + (startAt ? 'Start spelling at <b>step ' + startAt + '</b>: ' + esc(by[startAt].t) + '.' : 'Every step&rsquo;s words were spelled. No starting step was found below the end of the path.') + '</p>';
    h += '<p>' + good + ' of ' + log.length + ' spelled' + (log.some(l => l.r === 'y') ? ', ' + log.filter(l => l.r === 'y').length + ' nearly' : '') + '.</p><table class="sd-table"><tbody>';
    Object.keys(by).sort((a, b) => a - b).forEach(k => { h += '<tr><th>Step ' + k + '</th><td>' + by[k].rows.map(l => '<span class="wd-' + l.r + '">' + esc(l.w) + (l.r !== 'g' && l.typed ? ' <i>(' + esc(l.typed) + ')</i>' : '') + '</span>').join(' ') + '</td></tr>'; });
    h += '</tbody></table><p class="sd-note">Green: spelled. Yellow: one letter out. Red: missed, with what was written in brackets.</p>';
    end.querySelector('.sd-result').innerHTML = h; card.hidden = true; rateB.hidden = true; dr.classList.add('ended'); end.hidden = false;
    try { sessionStorage.setItem('sdrill:last', h); } catch (e) {} last();
  }
  function last() { let h = ''; try { h = sessionStorage.getItem('sdrill:last') || ''; } catch (e) {} const box = page.querySelector('.sd-last'); box.hidden = !h; box.innerHTML = h ? '<p class="wd-tsum">The last result in this tab:</p>' + h : ''; }
  function open_() { i = 0; log = []; dr.classList.remove('ended'); end.hidden = true; card.hidden = false; dr.hidden = false; document.body.classList.add('tm-on');
    t0 = Date.now(); clearInterval(tick); tick = setInterval(() => { clock.textContent = mmss(Date.now() - t0); }, 250); clock.textContent = '0:00'; card_(); }
  function start() { const ns = chosen(); deck = []; D.filter(d => ns.includes(d.n)).forEach(d => d.w.forEach((_, k) => deck.push(word(d, k)))); if (!deck.length) return;
    if (opt.order === 'mix') shuffle(deck); finder = null; open_(); }
  function find() { finder = { cur: D[0] }; deck = [word(D[0], 0)]; open_(); }
  function stop() { clearInterval(tick); if (synth) synth.cancel(); dr.hidden = true; document.body.classList.remove('tm-on'); }
  page.querySelector('.sd-go').addEventListener('click', start);
  page.querySelector('.sd-find').addEventListener('click', find);
  dr.querySelector('.tm-close').addEventListener('click', stop);
  dr.querySelector('.tm-done').addEventListener('click', stop);
  dr.querySelector('.sd-print').addEventListener('click', () => window.print());
  document.addEventListener('keydown', e => { if (dr.hidden) return; if (e.key === 'Escape') { e.preventDefault(); stop(); }
    else if (!rateB.hidden && ['1', '2', '3'].includes(e.key)) { e.preventDefault(); record(deck[i], null, 'ryg'[+e.key - 1]); advance(); } });
  last();
})();</script>"""

CSS = """
/* spelling drill (1 December 2026) */
.sd-novoice { border: 1px solid var(--verb); border-radius: 10px; padding: 8px 12px; }
.sd-drill [hidden], .sd [hidden] { display: none !important; }
.sd-drill.ended { overflow: auto; }
.sd-test { font: inherit; font-size: 0.9rem; border: 1px solid var(--line); border-radius: 999px; padding: 6px 14px; background: var(--card); color: var(--ink); cursor: pointer; }
.sd-card { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px; padding: 16px; }
.sd-hear { font: inherit; font-size: clamp(1.1rem, 2.4vw, 1.6rem); border: 2px solid var(--ink); border-radius: 999px; padding: 12px 28px; background: var(--card); color: var(--ink); cursor: pointer; }
.sd-form { display: flex; gap: 10px; flex-wrap: wrap; justify-content: center; }
.sd-in { font: inherit; font-size: clamp(1.6rem, 4vw, 2.6rem); width: min(16em, 80vw); padding: 8px 14px; border: 2px solid var(--line); border-radius: 12px; background: var(--paper); color: var(--ink); text-align: center; }
.sd-in:focus { outline: 3px solid var(--modal); outline-offset: 2px; }
.sd-out { text-align: center; min-height: 2em; }
.sd-word svg { height: clamp(90px, 18vh, 170px); width: auto; max-width: 90vw; }
.sd-plain { font-size: clamp(2rem, 6vw, 4rem); }
.sd-ok { color: #2e7d4f; font-weight: 600; font-size: 1.3rem; margin: 0; }
.sd-no { margin: 0; font-size: 1.15rem; } .sd-no b { color: #b3402e; }
.sd-sent { color: var(--soft); margin: 6px 0 0; }
.sd-end { overflow: auto; max-height: 82vh; text-align: left; max-width: 46rem; margin: 0 auto; padding: 0 16px; }
.sd-big { font-size: 1.35rem; }
.sd-table { border-collapse: collapse; width: 100%; margin: 8px 0; } .sd-table th { text-align: left; white-space: nowrap; padding: 4px 12px 4px 0; vertical-align: top; font-weight: 600; } .sd-table td { padding: 4px 0; }
.sd-table span, .sd-last span[class^="wd-"] { display: inline-block; padding: 1px 9px; border-radius: 999px; margin: 2px; color: #fff; }
.sd-table .wd-g, .sd-last .wd-g { background: #2e7d4f; } .sd-table .wd-y, .sd-last .wd-y { background: #b7791f; } .sd-table .wd-r, .sd-last .wd-r { background: #b3402e; }
.sd-note, .sd-when { color: var(--soft); font-size: 0.9rem; }
.sd-last { border: 1px solid var(--line); border-radius: 12px; padding: 10px 14px; margin: 12px 0; } .sd-last h2 { font-size: 1.1rem; margin: 4px 0; }
.wd-tab { border: 1px solid var(--line); border-radius: 12px; padding: 10px 14px; margin: 12px 0; } .wd-tab p { margin: 4px 0; }
.wd-tab button { font: inherit; font-size: 0.9rem; border: 1px solid var(--line); border-radius: 999px; padding: 5px 14px; background: var(--card); color: var(--ink); cursor: pointer; }
@media print { body.tm-on > *:not(.sd-drill) { display: none !important; } .sd-drill { position: static !important; } .sd-drill .tm-dbar, .sd-drill .tm-prog, .sd-end button { display: none !important; } .sd-end { max-height: none; } .sd-table span { color: #000; border: 1px solid #000; background: none !important; } .sd-table .wd-r { font-weight: 700; } }
"""
