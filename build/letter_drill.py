"""Letter drill (4 December 2026): letter-drill.html, under ABC beside the alphabet.

Dante asked for a drill for the alphabet: the learner sees a letter and says its sound, on a page of its own, with the
order left to the teacher. A card is one letter. The sound asked for is the one the letter most often spells: the short
sound for a vowel, the hard sound for c and g (their soft sounds come at step 10), y as in yes, x as in fox. The order is
A to Z, the order the steps bring the letters in (worked out here from the steps' own words), or shuffled.

A key word can sit one tap away, drawn with its marks from its walk file, so the teacher can check a sound without
saying it for the learner. The key words are ours, and each is a word the path teaches early.

Ratings work as in the word drill: Again, Nearly, Got it, kept for this tab only (sessionStorage). No names, and nothing
leaves the browser."""
import html, io, contextlib, json

KEY = {"a": "at", "b": "bed", "c": "cat", "d": "dog", "e": "end", "f": "fun", "g": "got", "h": "hat", "i": "it",
       "j": "jam", "k": "kit", "l": "leg", "m": "map", "n": "not", "o": "on", "p": "pin", "q": "quit", "r": "red",
       "s": "sun", "t": "top", "u": "up", "v": "van", "w": "wet", "x": "fox", "y": "yes", "z": "zip"}
VOWELS = "aeiou"


def data():
    """Each letter with its key word and the step whose words first use it."""
    import word_drill
    with contextlib.redirect_stdout(io.StringIO()):
        D = word_drill.data()
    first = {}
    for d in D:
        for w in d["w"]:
            for ch in w.lower():
                if ch in KEY and ch not in first: first[ch] = d["n"]
    missing = [ch for ch in KEY if ch not in first]
    if missing: raise SystemExit("letter drill: no step uses " + ", ".join(missing))
    return [{"l": ch, "k": KEY[ch], "n": first[ch], "v": ch in VOWELS} for ch in sorted(KEY)]


def write(door_page, X):
    D = data()
    chips = "".join(f'<button type="button" class="ld-chip{" ld-v" if d["v"] else ""}" data-l="{d["l"]}" aria-pressed="false" '
                    f'aria-label="{d["l"].upper()}">{d["l"].upper()}{d["l"]}</button>' for d in D)
    seg = lambda key, label, opts: (f'<div class="wd-opt"><span class="wd-lab" aria-hidden="true">{label}</span><div class="seg" role="radiogroup" aria-label="{label}">' + "".join(
        f'<button type="button" role="radio" aria-checked="false" data-{key}="{v}">{t}</button>' for v, t in opts) + "</div></div>")
    by_step = {}
    for d in D: by_step.setdefault(d["n"], []).append(d["l"])
    order_list = "".join(f"<li>Step {n}: {', '.join(ls)}</li>" for n, ls in sorted(by_step.items()))
    inner = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="letters.html">The alphabet</a> &middot; Letter drill</p>
<h1>Letter drill</h1>
<p class="lead">One letter at a time. The learner sees the letter and says its sound.</p>
</div></section>
<section class="about wd ld" aria-labelledby="ld-h"><div class="wrap">
<h2 id="ld-h">Letters</h2>
<div class="wd-quick" role="group" aria-label="Choose letters"><button type="button" data-pick="all">All 26</button><button type="button" data-pick="v">Vowels</button><button type="button" data-pick="c">Consonants</button><button type="button" data-pick="none">None</button></div>
<div class="ld-chips" role="group" aria-label="Letters in the drill">{chips}</div>
<div class="tm-set wd-set" role="group" aria-label="Drill settings">
  {seg("case", "Letters", [("lo", "abc"), ("up", "ABC"), ("both", "Aa")])}
  {seg("order", "Order", [("az", "A to Z"), ("path", "As the steps bring them"), ("mix", "Shuffled")])}
  {seg("key", "Key word", [("off", "Letter only"), ("tap", "Tap for a key word")])}
  {seg("pace", "Pace", [("0", "By tap"), ("2000", "2 s"), ("3000", "3 s")])}
</div>
<div class="wd-go-row"><button type="button" class="tm-go ld-go">Drill</button><span class="wd-n" aria-live="polite"></span></div>
<div class="wd-tab" hidden><p class="wd-tsum"></p><div class="wd-tleft wd-left"></div><p><button type="button" class="wd-tgo">Drill the ones still to practise</button> <button type="button" class="wd-tclear">Clear this tab</button></p></div>
<p class="sub t-only">The sound to listen for is the one the letter most often spells. For a vowel that is the short sound. C is as in <i>cat</i>, g as in <i>got</i>, y as in <i>yes</i> and x as in <i>fox</i>. Q is drilled with its key word <i>quit</i>, since u follows it. The long vowel sounds arrive at step 3, and <a href="vowels.html">the vowels page</a> sets short against long.</p>
<p class="sub t-only"><i>As the steps bring them</i> puts the letters in the order the path&rsquo;s words first use them. The card names the step. <i>Tap for a key word</i> shows a word for the letter on the first tap, with its marks. The next tap goes on.</p>
<ul class="sub t-only ld-order">{order_list}</ul>
<p class="sub t-only"><b>Again</b>, <b>Nearly</b> and <b>Got it</b> are the teacher&rsquo;s call on each card (keys 1, 2, 3). A card marked Again comes back after about three cards, Nearly after about eight, and Got it is done. A plain tap goes on without a call. Tap, Space or the right arrow goes on; the left arrow goes back; Esc stops.</p>
<p class="sub t-only">The ratings are remembered in this tab until it is closed. They aren&rsquo;t saved anywhere else, and the drill takes no names. <a href="word-drill.html">The word drill</a> goes on from here with each step&rsquo;s words.</p>
</div></section>
<div class="tm-drill wd-drill ld-drill" hidden role="dialog" aria-modal="true" aria-label="Letter drill" tabindex="-1">
  <div class="tm-dbar"><span class="tm-count" aria-live="polite"></span><span class="wd-step"></span><span class="tm-clock"></span><button type="button" class="tm-close" aria-label="Stop the drill">&times;</button></div>
  <div class="tm-prog"><i></i></div>
  <div class="tm-card wd-card ld-card"></div>
  <div class="wd-rate" role="group" aria-label="How well was it said?"><button type="button" data-rate="r" class="wd-r">Again <kbd>1</kbd></button><button type="button" data-rate="y" class="wd-y">Nearly <kbd>2</kbd></button><button type="button" data-rate="g" class="wd-g">Got it <kbd>3</kbd></button></div>
  <div class="tm-end" hidden><p class="tm-sum"></p><div class="wd-left"></div><button type="button" class="tm-again">Again</button> <button type="button" class="tm-done">Done</button></div>
</div>
<script type="application/json" class="ld-data">{json.dumps(D, separators=(",", ":"))}</script>
{JS}"""
    door_page("letter-drill", "Letter drill · Sounds and Words, Assembled",
              "The alphabet as a drill: see a letter, say its sound. A to Z, in the order the steps bring the letters in, or shuffled, with a key word a tap away.", inner)


JS = """<script>(() => {
  const page = document.querySelector('.ld'); if (!page) return;
  const D = JSON.parse(document.querySelector('.ld-data').textContent);
  const chips = [...page.querySelectorAll('.ld-chip')];
  const get = (k, d) => { try { return localStorage.getItem('ldrill:' + k) || d; } catch (e) { return d; } };
  const put = (k, v) => { try { localStorage.setItem('ldrill:' + k, v); } catch (e) {} };
  const opt = { case: get('case', 'lo'), order: get('order', 'az'), key: get('key', 'off'), pace: get('pace', '0') };
  page.querySelectorAll('.wd-set .seg').forEach(seg => {
    const bs = [...seg.querySelectorAll('button')], key = Object.keys(bs[0].dataset)[0];
    const mark = () => bs.forEach(b => b.setAttribute('aria-checked', b.dataset[key] === opt[key])); mark();
    bs.forEach(b => b.addEventListener('click', () => { opt[key] = b.dataset[key]; put(key, opt[key]); mark(); }));
  });
  const n = page.querySelector('.wd-n');
  const chosen = () => chips.filter(c => c.getAttribute('aria-pressed') === 'true').map(c => c.dataset.l);
  const count = () => { const k = chosen().length; n.textContent = k ? k + (k === 1 ? ' letter' : ' letters') : 'Choose a letter.'; };
  const pick = ls => { chips.forEach(c => c.setAttribute('aria-pressed', ls.includes(c.dataset.l))); put('letters', ls.join('')); count(); };
  page.addEventListener('click', e => {
    const c = e.target.closest('.ld-chip'); if (c) { c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') !== 'true'); put('letters', chosen().join('')); count(); }
    const q = e.target.closest('[data-pick]'); if (q) { const v = q.dataset.pick;
      pick(D.filter(d => v === 'all' || (v === 'v' && d.v) || (v === 'c' && !d.v)).map(d => d.l)); }
  });
  pick(get('letters', D.map(d => d.l).join('')).split(''));
  function items() {
    const out = D.filter(d => chosen().includes(d.l));
    if (opt.order === 'path') out.sort((a, b) => a.n - b.n || (a.l < b.l ? -1 : 1));
    if (opt.order === 'mix') for (let k = out.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [out[k], out[j]] = [out[j], out[k]]; }
    return out;
  }
  // the key word's marks: its walk file, fetched once
  const cache = {};
  const rec = w => cache[w] || (cache[w] = fetch('walk/w-' + w + '.json').then(r => r.ok ? r.json() : null).catch(() => { delete cache[w]; return null; }));
  async function drawn(w) { const r = await rec(w); const f = r && r.forms && r.forms[0];
    return f ? '<svg viewBox="0 0 ' + f.W + ' ' + f.H + '" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + w + ', marked">' + f.svg + '</svg>' : '<span class="wd-plain">' + w + '</span>'; }
  const dr = document.querySelector('.ld-drill'), card = dr.querySelector('.ld-card'), cnt = dr.querySelector('.tm-count'),
        stepl = dr.querySelector('.wd-step'), clock = dr.querySelector('.tm-clock'), bar = dr.querySelector('.tm-prog i'), end = dr.querySelector('.tm-end');
  let deck = [], i = 0, shown = false, t0 = 0, tick = null, beat = null, paused = false, gen = 0;
  const mmss = ms => { const s = Math.round(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const face = l => opt.case === 'up' ? l.toUpperCase() : opt.case === 'both' ? l.toUpperCase() + '<span> </span>' + l : l;
  async function draw() {
    const it = deck[i], g = ++gen;
    cnt.textContent = (i + 1) + ' of ' + deck.length; bar.style.width = ((i + 1) / deck.length * 100) + '%';
    stepl.textContent = 'First used at step ' + it.n;
    let h = '<div class="ld-letter' + (it.v ? ' ld-v' : '') + '">' + face(it.l) + '</div>';
    if (opt.key === 'tap') { const k = await drawn(it.k); if (g !== gen) return;
      h += '<div class="ld-key"' + (shown ? '' : ' aria-hidden="true" style="visibility:hidden"') + '>' + k + '</div>'; }
    card.innerHTML = h;
    if (!shown) { card.classList.remove('in'); void card.offsetWidth; card.classList.add('in'); }
    const nx = deck[i + 1]; if (nx && opt.key === 'tap') rec(nx.k);
  }
  function next() {
    if (!end.hidden) return;
    if (opt.key === 'tap' && !shown) { shown = true; draw(); return; }
    if (i + 1 >= deck.length) return finish();
    i++; shown = false; draw();
  }
  // the teacher's calls, for this tab only: no names, nothing sent anywhere
  let marks = {}, mem = {};
  try { mem = JSON.parse(sessionStorage.getItem('ldrill:marks') || '{}'); } catch (e) { mem = {}; }
  const pill = (l, r) => '<span class="wd-' + r + '">' + l.toUpperCase() + l + '</span>';
  const left = m => Object.keys(m).filter(l => m[l] !== 'g').sort();
  const tally = m => { const v = Object.values(m); return 'Got it: ' + v.filter(r => r === 'g').length + '. Nearly: ' + v.filter(r => r === 'y').length + '. Again: ' + v.filter(r => r === 'r').length + '.'; };
  function tab() {
    const box = page.querySelector('.wd-tab'); if (!Object.keys(mem).length) { box.hidden = true; return; }
    box.hidden = false; box.querySelector('.wd-tsum').textContent = 'In this tab so far. ' + tally(mem);
    box.querySelector('.wd-tleft').innerHTML = left(mem).length ? '<p>' + left(mem).map(l => pill(l, mem[l])).join(' ') + '</p>' : '';
    box.querySelector('.wd-tgo').hidden = !left(mem).length;
  }
  const keep = () => { try { sessionStorage.setItem('ldrill:marks', JSON.stringify(mem)); } catch (e) {} tab(); };
  function rate(r) {
    if (!end.hidden) return;
    const it = deck[i]; marks[it.l] = r; mem[it.l] = r; keep();
    if (r !== 'g') deck.splice(Math.min(deck.length, i + (r === 'r' ? 4 : 9)), 0, it);
    shown = true; next();
  }
  dr.querySelector('.wd-rate').addEventListener('click', e => { const b = e.target.closest('[data-rate]'); if (b) { e.stopPropagation(); rate(b.dataset.rate); } });
  function back() { if (!end.hidden || i === 0) return; i--; shown = false; draw(); }
  const stopBeat = () => { clearInterval(beat); beat = null; };
  function finish() {
    stopBeat(); clearInterval(tick);
    end.querySelector('.tm-sum').textContent = deck.length + (deck.length === 1 ? ' card' : ' cards') + ' in ' + mmss(Date.now() - t0) + '.' + (Object.keys(marks).length ? ' ' + tally(marks) : '');
    end.querySelector('.wd-left').innerHTML = left(marks).length ? '<p>Still to practise:</p><p>' + left(marks).map(l => pill(l, marks[l])).join(' ') + '</p>' : '';
    card.innerHTML = ''; dr.classList.add('ended'); end.hidden = false; end.querySelector('.tm-again').focus();
  }
  function startBeat() { stopBeat(); const p = +opt.pace; if (p) beat = setInterval(() => { if (!paused) next(); }, opt.key === 'tap' ? p / 2 : p); }
  function start(only) {
    deck = Array.isArray(only) ? only : items(); if (!deck.length) return;
    i = 0; shown = false; paused = false; marks = {}; dr.classList.remove('ended', 'paused'); end.hidden = true; dr.hidden = false; document.body.classList.add('tm-on');
    t0 = Date.now(); clearInterval(tick); tick = setInterval(() => { clock.textContent = mmss(Date.now() - t0); }, 250); clock.textContent = '0:00';
    draw(); startBeat(); dr.focus({ preventScroll: true });
  }
  function stop() { stopBeat(); clearInterval(tick); dr.hidden = true; document.body.classList.remove('tm-on'); page.querySelector('.ld-go').focus(); }
  page.querySelector('.ld-go').addEventListener('click', () => start());
  page.querySelector('.wd-tgo').addEventListener('click', () => start(D.filter(d => left(mem).includes(d.l))));
  page.querySelector('.wd-tclear').addEventListener('click', () => { mem = {}; keep(); });
  tab();
  dr.querySelector('.tm-close').addEventListener('click', e => { e.stopPropagation(); stop(); });
  dr.querySelector('.tm-done').addEventListener('click', e => { e.stopPropagation(); stop(); });
  dr.querySelector('.tm-again').addEventListener('click', e => { e.stopPropagation(); start(); });
  dr.addEventListener('click', e => { if (e.target.closest('button')) return; if (beat) { paused = !paused; dr.classList.toggle('paused', paused); } else next(); });
  document.addEventListener('keydown', e => {
    if (dr.hidden) return;
    if (e.key === 'Escape') { e.preventDefault(); stop(); }
    else if ([' ', 'ArrowRight', 'Enter', 'PageDown'].includes(e.key) && !e.target.closest('button')) { e.preventDefault(); next(); }
    else if (['ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); back(); }
    else if (['1', '2', '3'].includes(e.key)) { e.preventDefault(); rate('ryg'[+e.key - 1]); }
  });
})();</script>"""
