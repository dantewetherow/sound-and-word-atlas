"""Word drill (30 November 2026): word-drill.html, under Steps beside Letter teams.

Dante asked for a drill that starts with the site's easiest words, in their patterns, and goes on into basic
affixation. Reading with a learner that day, the contrasts helped most: me and met, be and bet, the open-syllable
pronouns, read in pattern and repetition, read through, and alternated. So the drill takes each step's words and its
contrasts (route.json and more_words.json, the same lists the step pages draw) and runs them one at a time, or shows
them all at once to read through.

The teacher picks the steps, then: the pattern words, the contrasts, or both; easiest first (the path's order) or
shuffled; a contrast side by side, or one word at a time through the set (me, met, be, bet); marked, plain, or plain
with the marks one tap away, so a learner can read the word unmarked and check it against the marks. The marks come
from each word's walk file. The settings are kept in this browser. Since 1 December 2026 the ratings are kept too, for this tab only
(sessionStorage): closing the tab clears them. No names, and nothing leaves the browser."""
import html, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent


def _words(v):
    return v if isinstance(v, list) else (eval(v) if v else [])


def data():
    route = json.loads((HERE / "data" / "route.json").read_text(encoding="utf-8"))
    more = json.loads((HERE / "data" / "more_words.json").read_text(encoding="utf-8"))
    out = []
    for s in route["steps"]:
        n = int(s["n"])
        m = more.get(str(n), {})
        words = list(dict.fromkeys(_words(s.get("words")) + m.get("words", [])))
        sets = []
        for g in re.findall(r"\*([^*]+)\*", s.get("contrast_md") or ""):
            for part in g.split(","):
                ws = [w.strip() for w in part.split("/") if w.strip()]
                if len(ws) > 1: sets.append(ws)
        for g in m.get("pairs", []):
            if g not in sets: sets.append(g)
        out.append({"n": n, "t": re.sub(r"\*", "", s["title"]), "w": words, "c": sets})
    sentences(out)
    for i, (k, step, t, words, sets) in enumerate(RIMES):
        out.append({"n": 101 + i, "k": k, "from": step, "t": t, "w": words, "c": sets, "q": {}})
    return out


# Rime sets (14 December 2026, Dante): words the steps already teach, regrouped by rime for practice after the step.
# A rime is the vowel of a syllable and what follows it. Only rimes where the consonants after the vowel settle its
# sound are here, since that is where the research found rimes help (Steacy et al. 2016; the review of 13 December).
# Each set: the spelling letter by letter, its step, what the rime does, the words from one beat to longer ones, and
# contrasts that keep the vowel letter and change what follows. Every word has a walk file.
RIMES = [
    ("i-n-d", 16, "i spells its name before n-d", ["find", "kind", "mind", "blind", "grind", "behind", "remind", "unkind", "kindness"],
     [["find", "fin"], ["mind", "mint"], ["kind", "kid"]]),
    ("i-l-d", 16, "i spells its name before l-d", ["child", "wild", "mild"],
     [["child", "chill"], ["wild", "will"], ["mild", "milk"], ["child", "children"]]),
    ("o-l-d", 16, "o spells its name before l-d", ["old", "cold", "gold", "hold", "told", "sold", "bold", "fold", "scold", "older", "unfold"],
     [["cold", "cod"], ["bold", "bond"], ["hold", "held"]]),
    ("o-s-t", 16, "o spells its name before s-t in these words", ["most", "post", "host", "ghost", "almost"],
     [["most", "cost"], ["host", "lost"], ["most", "moss"]]),
    ("e-a-d", 20, "e-a is short before d in these words", ["head", "bread", "dead", "thread", "spread", "instead", "ready"],
     [["bead", "bread"], ["dead", "deal"]]),
    ("o-o-k", 20, "o-o is short before k", ["look", "book", "cook", "hook", "took", "brook"],
     [["book", "boot"], ["cook", "cool"], ["food", "good"]]),
    ("a-l-l", 21, "a before l-l, as in ball", ["all", "ball", "call", "fall", "hall", "tall", "wall", "small"],
     [["bat", "ball"], ["cat", "call"], ["hat", "hall"], ["call", "shall"]]),
    ("a-l-k", 21, "a before l-k, with a silent l", ["talk", "walk"],
     [["tack", "talk"], ["walk", "wall"]]),
]


def sentences(D):
    """A question and its answer for each drill word (4 December 2026, Dante): hand-written in data/drill_sentences.json.
    Each step's words get the pair written for them at that step or the nearest earlier one. Every word in a pair must be
    the drill word, a word of that step or an earlier one, or a helper; a pair is at most twelve words a sentence. What
    breaks that is printed, and the build goes on: the pairs are written in batches."""
    S = json.loads((HERE / "data" / "drill_sentences.json").read_text(encoding="utf-8"))
    helpers, known, last, bad, have, total = set(S["helpers"]), set(), {}, [], 0, 0
    norm = lambda t: [x for x in re.sub(r"[^a-z’' ]", " ", t.lower()).replace("’", "'").split() if x]
    for d in D:
        known |= {w.lower().replace("’", "'") for w in d["w"]} | {w.lower().replace("’", "'") for s in d["c"] for w in s}
        for w, qa in S["steps"].get(str(d["n"]), {}).items():
            last[w] = qa
            if w.lower().replace("’", "'") not in norm(" ".join(qa)): bad.append((d["n"], w, "the word is in neither sentence"))
            for line in qa:
                ws = norm(line)
                if len(ws) > 12: bad.append((d["n"], w, "more than twelve words"))
                out = [x for x in ws if x not in helpers and x not in known]
                if out: bad.append((d["n"], w, "not yet taught: " + ", ".join(out)))

                if re.search(r"\b(in|on) (him|her|me|us|you|them|the (cat|dog|pup|pig|fox|hen|frog|duck|crab|fish|kid|man|men|boy|girl|baby))\b", line.lower()):
                    bad.append((d["n"], w, "in or on a person or an animal"))
        d["q"] = {w: last[w] for w in d["w"] if w in last}
        have += len(d["q"]); total += len(d["w"])
    print(f"word drill | question-and-answer pairs for {have} of {total} word cards | {len(bad)} to look at" + "".join(f"\n  step {n} {w}: {why}" for n, w, why in bad[:40]))


def write(door_page, X):
    D = data()
    chips = "".join(f'<button type="button" class="wd-chip" id="step-{d["n"]}" data-n="{d["n"]}" aria-pressed="false" title="{html.escape(d["t"])}">'
                    f'<b>{d["n"]}</b><span>{html.escape(d["t"])}</span></button>' for d in D if "k" not in d)
    rchips = "".join(f'<button type="button" class="wd-chip" id="rime-{d["k"]}" data-n="{d["n"]}" aria-pressed="false" title="{html.escape(d["t"])}, from step {d["from"]}">'
                     f'<b>{d["k"]}</b><span>{html.escape(", ".join(d["w"][:3]))}</span></button>' for d in D if "k" in d)
    seg = lambda key, label, opts: (f'<div class="wd-opt"><span class="wd-lab" aria-hidden="true">{label}</span><div class="seg" role="radiogroup" aria-label="{label}">' + "".join(
        f'<button type="button" role="radio" aria-checked="false" data-{key}="{v}">{t}</button>' for v, t in opts) + "</div></div>")
    inner = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="progressions.html">Steps</a> &middot; Word drill</p>
<h1>Word drill</h1>
<p class="lead">Each step&rsquo;s words and contrasts, one at a time or all at once. Start with the easiest words and go on into the endings and prefixes.</p>
</div></section>
<section class="about wd" aria-labelledby="wd-h"><div class="wrap">
<h2 id="wd-h">Steps</h2>
<div class="wd-quick" role="group" aria-label="Choose steps"><button type="button" data-pick="1-4">Steps 1 to 4</button><button type="button" data-pick="1-12">1 to 12</button><button type="button" data-pick="13-15">13 to 15: endings</button><button type="button" data-pick="16-27">16 to 27: teams and units</button><button type="button" data-pick="28-32">28 to 32: longer words</button><button type="button" data-pick="39-47">39 to 47: words from parts</button><button type="button" data-pick="all">All</button><button type="button" data-pick="none">None</button></div>
<div class="wd-chips" role="group" aria-label="Steps in the drill">{chips}</div>
<h3 id="rimes" class="wd-rh">Rime sets</h3>
<p class="sub t-only">A rime is the vowel of a syllable and what follows it. These eight sets regroup words from steps 16, 20 and 21 by rime, for practice after the step is taught. In each set, the consonants after the vowel settle its sound: i spells its name before n-d, and e-a is short before d in <i>head</i>.</p>
<div class="wd-chips" role="group" aria-label="Rime sets in the drill">{rchips}</div>
<p class="sub t-only">Each set runs from one-syllable words to longer ones, then to its contrasts. A contrast keeps the vowel letter and changes what follows: <i>find</i> and <i>fin</i>, <i>most</i> and <i>cost</i>. Have the learner spell some of the words as well as read them.</p>
<p class="sub t-only">The expected gain is small. In trials, practice by rime has not beaten teaching each spelling and its sound. It was weaker on spelling new words (<a href="https://doi.org/10.1207/s1532799xssr0904_1">Christensen and Bowey 2005</a>, read as an abstract). Rimes did help older struggling readers on words whose vowel can spell more than one sound (<a href="https://doi.org/10.1080/10888438.2016.1178267">Steacy, Elleman, Lovett and Compton 2016</a>). That is why only such rimes are here.</p>
<div class="tm-set wd-set" role="group" aria-label="Drill settings">
  {seg("what", "Words", [("both", "Words and contrasts"), ("words", "Words"), ("sets", "Contrasts")])}
  {seg("order", "Order", [("in", "Easiest first"), ("mix", "Shuffled")])}
  {seg("pair", "Contrasts", [("side", "Side by side"), ("one", "One at a time")])}
  {seg("marks", "Marks", [("on", "Marked"), ("plain", "Plain"), ("check", "Plain, tap for marks")])}
  {seg("sent", "Sentences", [("off", "Word only"), ("qa", "With a question and answer")])}
  {seg("pace", "Pace", [("0", "By tap"), ("3000", "3 s"), ("5000", "5 s")])}
</div>
<div class="wd-go-row"><button type="button" class="tm-go wd-go">Drill</button><button type="button" class="tm-go wd-all">Read through</button><span class="wd-n" aria-live="polite"></span></div>
<div class="wd-tab" hidden><p class="wd-tsum"></p><div class="wd-tleft wd-left"></div><p><button type="button" class="wd-tgo">Drill the ones still to practise</button> <button type="button" class="wd-tclear">Clear this tab</button></p></div>
<p class="sub t-only">Choose the steps, then <b>Drill</b> for one card at a time, or <b>Read through</b> for all the words at once, step by step. Contrasts change one thing, the step&rsquo;s new thing: me and met, hop and hope, hoping and hopping. <i>One at a time</i> runs through a contrast word by word and shows the whole set under it, so the learner can alternate.</p>
<p class="sub t-only"><i>With a question and answer</i> puts a short question under the word; a tap shows its answer. Each pair uses the word and words from that step or earlier. It can also use a few helpers ({", ".join(json.loads((HERE / "data" / "drill_sentences.json").read_text(encoding="utf-8"))["helpers"]).replace(", i,", ", I,")}). The pairs are written by hand. So far they cover steps 1 to 8, and a word with no pair shows alone.</p>
<p class="sub t-only">Some words were marked by rule, not by hand. The drill says so under the word, and on the read-through they have a dotted line under them.</p>
<p class="sub t-only"><i>Plain, tap for marks</i>: the learner reads the plain word, then a tap shows it marked, to check. Reading unmarked words is the goal, so it helps to move to it once a step&rsquo;s marks are known. <b>Again</b>, <b>Nearly</b> and <b>Got it</b> are the teacher&rsquo;s call on each card (keys 1, 2, 3). A card marked Again comes back after about three cards, Nearly after about eight, and Got it is done. The end lists what is still to practise. A plain tap goes on without a call. Tap, Space or the right arrow goes on; the left arrow goes back; Esc stops.</p>
<p class="sub t-only">The ratings are remembered in this tab until it is closed, so one tab can stay open for one learner or one group. They aren&rsquo;t saved anywhere else, and the drill takes no names. <a href="spelling-drill.html">The spelling drill</a> says each word for the learner to spell.</p>
</div></section>
<div class="tm-drill wd-drill" hidden role="dialog" aria-modal="true" aria-label="Word drill" tabindex="-1">
  <div class="tm-dbar"><span class="tm-count" aria-live="polite"></span><span class="wd-step"></span><button type="button" class="wd-about t-only" data-walk="">About this word</button><span class="tm-clock"></span><button type="button" class="tm-close" aria-label="Stop the drill">&times;</button></div>
  <div class="tm-prog"><i></i></div>
  <div class="tm-card wd-card"></div>
  <div class="wd-rate" role="group" aria-label="How well was it read?"><button type="button" data-rate="r" class="wd-r">Again <kbd>1</kbd></button><button type="button" data-rate="y" class="wd-y">Nearly <kbd>2</kbd></button><button type="button" data-rate="g" class="wd-g">Got it <kbd>3</kbd></button></div>
  <div class="tm-end" hidden><p class="tm-sum"></p><div class="wd-left"></div><button type="button" class="tm-again">Again</button> <button type="button" class="tm-done">Done</button></div>
</div>
<div class="wd-board" hidden role="dialog" aria-modal="true" aria-label="Read through" tabindex="-1">
  <div class="tm-dbar"><span class="wd-btitle">Read through</span><span class="tm-clock"></span><button type="button" class="tm-close" aria-label="Close">&times;</button></div>
  <div class="wd-bbody"></div>
</div>
<script type="application/json" class="wd-data">{json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>
{__import__("popwalk").DIALOG}
{__import__("popwalk").SCRIPT}
{JS}"""
    door_page("word-drill", "Word drill · Sounds and Words, Assembled",
              "Each step's words and contrasts as a drill: easiest first or shuffled, contrasts side by side or one word at a time, marked, plain, or plain with the marks a tap away.", inner)


JS = """<script>(() => {
  const page = document.querySelector('.wd'); if (!page) return;
  const D = JSON.parse(document.querySelector('.wd-data').textContent);
  const chips = [...page.querySelectorAll('.wd-chip')];
  const lab = n => { const d = D.find(x => x.n == n); return d && d.k ? 'The ' + d.k + ' words' : 'Step ' + n; };
  const get = (k, d) => { try { return localStorage.getItem('wdrill:' + k) || d; } catch (e) { return d; } };
  const put = (k, v) => { try { localStorage.setItem('wdrill:' + k, v); } catch (e) {} };
  const opt = { what: get('what', 'both'), order: get('order', 'in'), pair: get('pair', 'side'), marks: get('marks', 'on'), pace: get('pace', '0'), sent: get('sent', 'off') };
  page.querySelectorAll('.wd-set .seg').forEach(seg => {
    const bs = [...seg.querySelectorAll('button')], key = Object.keys(bs[0].dataset)[0];
    const mark = () => bs.forEach(b => b.setAttribute('aria-checked', b.dataset[key] === opt[key])); mark();
    bs.forEach(b => b.addEventListener('click', () => { opt[key] = b.dataset[key]; put(key, opt[key]); mark(); count(); }));
  });
  // steps: from the link (#step-9), else what this browser chose last, else steps 1 to 4
  const pick = ns => { chips.forEach(c => c.setAttribute('aria-pressed', ns.includes(+c.dataset.n))); put('steps', ns.join(',')); count(); };
  const chosen = () => chips.filter(c => c.getAttribute('aria-pressed') === 'true').map(c => +c.dataset.n);
  page.addEventListener('click', e => {
    const c = e.target.closest('.wd-chip'); if (c) { c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') !== 'true'); put('steps', chosen().join(',')); count(); }
    const q = e.target.closest('[data-pick]'); if (q) { const v = q.dataset.pick; const r = (a, b) => D.map(d => d.n).filter(n => n >= a && n <= b);
      pick(v === 'all' ? r(1, 99) : v === 'none' ? [] : r(...v.split('-').map(Number))); }
  });
  // the deck: each step in order, its words then its contrasts (or one of them); a contrast is one card side by side,
  // or one card a word, carrying its set
  function items() {
    const out = [];
    for (const d of D.filter(d => chosen().includes(d.n))) {
      const w = opt.what !== 'sets' ? d.w.map(x => ({ step: d, words: [x] })) : [];
      let c = [];
      if (opt.what !== 'words') for (const s of d.c) {
        if (opt.pair === 'side') c.push({ step: d, words: s, set: true });
        else s.forEach((x, k) => c.push({ step: d, words: [x], of: s, at: k }));
      }
      out.push(...w, ...c);
    }
    if (opt.order === 'mix') {                      // shuffle, but keep a contrast's words together, in their order
      const groups = []; out.forEach(it => { if (it.of && it.at > 0) groups[groups.length - 1].push(it); else groups.push([it]); });
      for (let k = groups.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [groups[k], groups[j]] = [groups[j], groups[k]]; }
      return groups.flat();
    }
    return out;
  }
  const n = page.querySelector('.wd-n');
  function count() { const k = items().length; n.textContent = chosen().length ? k + (k === 1 ? ' card' : ' cards') : 'Choose a step.'; }
  const saved = get('steps', '1,2,3,4').split(',').filter(Boolean).map(Number);
  const hs = (location.hash.match(/^#step-(\\d+)$/) || [])[1];
  pick(hs ? [+hs] : saved);
  // the marks: each word's walk file
  const wid = w => 'w-' + w.toLowerCase().replace(/[\\u2019']/g, '_').replace(/[^a-z0-9_]+/g, '-').replace(/^-|-$/g, '');
  const cache = {};
  // a word's walk file, once; a fetch that fails (a dropped connection on a busy network) is tried again, and isn't
  // remembered as missing, so the word is marked the next time it comes up (1 December 2026: no showed unmarked)
  const get1 = w => fetch('walk/' + wid(w) + '.json').then(r => r.ok ? r.json() : (r.status === 404 ? null : Promise.reject(r.status)));
  const rec = w => cache[w] || (cache[w] = get1(w).catch(() => new Promise(ok => setTimeout(ok, 400)).then(() => get1(w)))
    .catch(() => { delete cache[w]; return null; }));
  const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]);
  const plain = w => '<span class="wd-plain">' + esc(w) + '</span>';
  async function drawn(w) { const r = await rec(w); const f = r && r.forms && r.forms[0];
    return f ? `<svg viewBox="0 0 ${f.W} ${f.H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(w)}, marked${r.auto ? ' by rule' : ''}"${r.auto ? ' class="wd-auto"' : ''}>${f.svg}</svg>` : plain(w); }
  const dr = document.querySelector('.wd-drill'), card = dr.querySelector('.wd-card'), cnt = dr.querySelector('.tm-count'),
        stepl = dr.querySelector('.wd-step'), clock = dr.querySelector('.tm-clock'), bar = dr.querySelector('.tm-prog i'), end = dr.querySelector('.tm-end');
  let deck = [], i = 0, shown = false, ans = false, t0 = 0, tick = null, beat = null, paused = false, gen = 0;
  // the word's question and answer (4 December 2026, Dante): only for a card of one word, when the setting is on
  const qa = it => opt.sent === 'qa' && it.words.length === 1 && !it.of && it.step.q && it.step.q[it.words[0]] || null;
  const inSent = (line, w) => esc(line).replace(new RegExp('(^|[^A-Za-z\\u2019])(' + w + ')(?![A-Za-z\\u2019])', 'gi'), '$1<b>$2</b>');
  const mmss = ms => { const s = Math.round(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  async function draw() {
    const it = deck[i], g = ++gen, marked = opt.marks === 'on' || (opt.marks === 'check' && shown);
    cnt.textContent = (i + 1) + ' of ' + deck.length; bar.style.width = ((i + 1) / deck.length * 100) + '%';
    stepl.textContent = lab(it.step.n) + ': ' + it.step.t;
    const ab = dr.querySelector('.wd-about'), w0 = it.words[it.words.length === 1 ? 0 : 0];      // the pop-up: this word's steps, lists, family and parts
    ab.dataset.walk = 'w-' + w0.toLowerCase().replace(/[’']/g, '_').replace(/[^a-z0-9_]+/g, '-').replace(/^-|-$/g, ''); ab.dataset.w = w0;
    ab.textContent = it.words.length > 1 ? 'About ' + w0 : 'About this word';
    const parts = await Promise.all(it.words.map(w => marked ? drawn(w) : plain(w)));
    if (g !== gen) return;
    let h = '<div class="wd-row' + (it.set ? ' wd-pair' : '') + '">' + parts.map(p => '<div class="wd-w">' + p + '</div>').join('') + '</div>';
    if (it.of) h += '<div class="wd-of">' + it.of.map((x, k) => k === it.at ? '<b>' + esc(x) + '</b>' : esc(x)).join(' <span>/</span> ') + '</div>';
    if (marked && /class="wd-auto"/.test(parts.join(''))) h += '<p class="wd-rule">Marked by rule, not yet checked.</p>';
    const pairQA = qa(it);
    if (pairQA) h += '<div class="wd-qa"><p class="wd-q">' + inSent(pairQA[0], it.words[0]) + '</p><p class="wd-a"' + (ans ? '' : ' aria-hidden="true" style="visibility:hidden"') + '>' + inSent(pairQA[1], it.words[0]) + '</p></div>';
    card.classList.toggle('has-qa', !!pairQA);
    card.innerHTML = h;
    if (!shown) { card.classList.remove('in'); void card.offsetWidth; card.classList.add('in'); }
    const nx = deck[i + 1]; if (nx && opt.marks !== 'plain') nx.words.forEach(rec);       // fetch the next card's marks ahead
  }
  function next() {
    if (!end.hidden) return;
    if (opt.marks === 'check' && !shown) { shown = true; draw(); return; }
    if (qa(deck[i]) && !ans) { ans = true; shown = true; draw(); return; }      // a tap shows the answer before moving on
    if (i + 1 >= deck.length) return finish();
    i++; shown = false; ans = false; draw();
  }
  // the teacher's call on a card (1 December 2026, Dante): red comes back after about three cards, yellow after about
  // eight, green is done. Kept only while the drill is open: no names, nothing saved. A plain tap rates nothing.
  // The ratings are remembered in this tab (1 December 2026, Dante): one tab for one learner or one group, and closing
  // the tab clears them. sessionStorage is per tab and never leaves the browser: no names, nothing sent anywhere.
  let marks = {}, mem = {};
  try { mem = JSON.parse(sessionStorage.getItem('wdrill:marks') || '{}'); } catch (e) { mem = {}; }
  const keep = () => { try { sessionStorage.setItem('wdrill:marks', JSON.stringify(mem)); } catch (e) {} tab(); };
  function tab() {
    const box = page.querySelector('.wd-tab'), all = Object.values(mem), left = all.filter(m => m.r !== 'g'), by = {};
    if (!all.length) { box.hidden = true; return; }
    left.forEach(m => { (by[m.it.step.n] = by[m.it.step.n] || []).push('<span class="wd-' + m.r + '">' + esc(m.it.words.join(' / ')) + '</span>'); });
    box.hidden = false;
    box.querySelector('.wd-tsum').textContent = 'In this tab so far. Got it: ' + all.filter(m => m.r === 'g').length + '. Nearly: ' + all.filter(m => m.r === 'y').length + '. Again: ' + all.filter(m => m.r === 'r').length + '.';
    box.querySelector('.wd-tleft').innerHTML = left.length ? Object.keys(by).sort((a, b) => a - b).map(n => '<p><b>' + lab(n) + '</b> ' + by[n].join(' ') + '</p>').join('') : '';
    box.querySelector('.wd-tgo').hidden = !left.length;
  }
  function rate(r) {
    if (!end.hidden) return;
    const it = deck[i], key = it.step.n + ':' + (it.of ? it.of.join('/') + '#' + it.at : it.words.join('/'));
    marks[key] = { r, it }; mem[key] = { r, it: { step: { n: it.step.n, t: it.step.t }, words: it.words, of: it.of, at: it.at, set: it.set } }; keep();
    if (r !== 'g') deck.splice(Math.min(deck.length, i + (r === 'r' ? 4 : 9)), 0, Object.assign({}, it, { again: true }));
    shown = true; next();
  }
  dr.querySelector('.wd-rate').addEventListener('click', e => { const b = e.target.closest('[data-rate]'); if (b) { e.stopPropagation(); rate(b.dataset.rate); } });
  function back() { if (!end.hidden || i === 0) return; i--; shown = false; ans = false; draw(); }
  function finish() {
    stopBeat(); clearInterval(tick); const ms = Date.now() - t0;
    end.querySelector('.tm-sum').textContent = deck.length + (deck.length === 1 ? ' card' : ' cards') + ' in ' + mmss(ms) + '.';
    const all = Object.values(marks), left = all.filter(m => m.r !== 'g'), by = {};
    if (all.length) end.querySelector('.tm-sum').textContent += ' Got it: ' + all.filter(m => m.r === 'g').length + '. Nearly: ' + all.filter(m => m.r === 'y').length + '. Again: ' + all.filter(m => m.r === 'r').length + '.';
    left.forEach(m => { (by[m.it.step.n] = by[m.it.step.n] || []).push('<span class="wd-' + m.r + '">' + esc(m.it.words.join(' / ')) + '</span>'); });
    end.querySelector('.wd-left').innerHTML = left.length ? '<p>Still to practise:</p>' + Object.keys(by).map(n => '<p><b>' + lab(n) + '</b> ' + by[n].join(' ') + '</p>').join('') : '';
    card.innerHTML = ''; dr.classList.add('ended'); end.hidden = false; end.querySelector('.tm-again').focus();
  }
  const stopBeat = () => { clearInterval(beat); beat = null; };
  function startBeat() { stopBeat(); const p = +opt.pace; if (p) beat = setInterval(() => { if (!paused) next(); }, opt.marks === 'check' ? p / 2 : p); }
  function start(only) {
    deck = Array.isArray(only) ? only : items(); if (!deck.length) return;
    i = 0; shown = false; ans = false; paused = false; marks = {}; dr.classList.remove('ended'); end.hidden = true; dr.hidden = false; document.body.classList.add('tm-on');
    t0 = Date.now(); clearInterval(tick); tick = setInterval(() => { clock.textContent = mmss(Date.now() - t0); }, 250); clock.textContent = '0:00';
    draw(); startBeat(); dr.focus({ preventScroll: true });
  }
  function stop() { stopBeat(); clearInterval(tick); dr.hidden = true; document.body.classList.remove('tm-on'); page.querySelector('.wd-go').focus(); }
  page.querySelector('.wd-go').addEventListener('click', () => start());
  page.querySelector('.wd-tgo').addEventListener('click', () => start(Object.values(mem).filter(m => m.r !== 'g').sort((a, b) => a.it.step.n - b.it.step.n).map(m => m.it)));
  page.querySelector('.wd-tclear').addEventListener('click', () => { mem = {}; keep(); });
  tab();
  dr.querySelector('.tm-close').addEventListener('click', e => { e.stopPropagation(); stop(); });
  dr.querySelector('.tm-done').addEventListener('click', e => { e.stopPropagation(); stop(); });
  dr.querySelector('.tm-again').addEventListener('click', e => { e.stopPropagation(); start(); });
  dr.addEventListener('click', e => { if (e.target.closest('button')) return; if (beat) { paused = !paused; dr.classList.toggle('paused', paused); } else next(); });
  // read through: every chosen word on one board, step by step, the contrasts in rows to read across
  const bd = document.querySelector('.wd-board'), body = bd.querySelector('.wd-bbody');
  async function board() {
    const st = D.filter(d => chosen().includes(d.n)); if (!st.length) return;
    const marked = opt.marks === 'on';
    const cell = async w => '<span class="wd-bw">' + (marked ? await drawn(w) : plain(w)) + '</span>';
    let h = '';
    for (const d of st) {
      h += '<section><h3>' + lab(d.n) + ': ' + esc(d.t) + '</h3>';
      if (opt.what !== 'sets') h += '<div class="wd-bwords">' + (await Promise.all(d.w.map(cell))).join('') + '</div>';
      if (opt.what !== 'words' && d.c.length) h += '<div class="wd-bsets">' + (await Promise.all(d.c.map(async s => '<div class="wd-bset">' + (await Promise.all(s.map(cell))).join('') + '</div>'))).join('') + '</div>';
      h += '</section>';
    }
    body.innerHTML = h; body.classList.toggle('marked', marked); bd.hidden = false; document.body.classList.add('tm-on'); bd.focus({ preventScroll: true }); body.scrollTop = 0;
  }
  const close = () => { bd.hidden = true; document.body.classList.remove('tm-on'); page.querySelector('.wd-all').focus(); };
  page.querySelector('.wd-all').addEventListener('click', board);
  bd.querySelector('.tm-close').addEventListener('click', close);
  document.addEventListener('keydown', e => {
    if (!bd.hidden && e.key === 'Escape') { e.preventDefault(); return close(); }
    if (dr.hidden) return;
    if (e.key === 'Escape') { e.preventDefault(); stop(); }
    else if ([' ', 'ArrowRight', 'Enter', 'PageDown'].includes(e.key) && !e.target.closest('button')) { e.preventDefault(); next(); }
    else if (['ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); back(); }
    else if (['1', '2', '3'].includes(e.key)) { e.preventDefault(); rate('ryg'[+e.key - 1]); }
  });
})();</script>"""

CSS = """
/* word drill (30 November 2026) */
.wd-quick { display: flex; flex-wrap: wrap; gap: 6px; margin: 4px 0 10px; }
.wd-quick button { font: inherit; font-size: 0.85rem; border: 1px solid var(--line); border-radius: 999px; padding: 5px 12px; background: var(--card); color: var(--ink); cursor: pointer; }
.wd-chips { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 6px; }
.wd-rh { margin: 1.4em 0 0.3em; font-size: 1.15rem; }
.wd-chip[id^="rime-"] b { white-space: nowrap; min-width: 3.2em; }
.wd-chip { font: inherit; font-size: 0.8rem; line-height: 1.25; text-align: left; display: flex; gap: 8px; align-items: baseline; border: 1px solid var(--line); border-radius: 10px; padding: 6px 10px; background: var(--card); color: var(--soft); cursor: pointer; min-width: 0; }
.wd-chip b { font-size: 1rem; font-weight: 600; color: var(--ink); min-width: 1.4em; }
.wd-chip span { overflow: hidden; text-overflow: ellipsis; }
.wd-chip[aria-pressed="true"] { background: var(--ink); border-color: var(--ink); color: var(--paper); }
.wd-chip[aria-pressed="true"] b { color: var(--paper); }
.wd-chip:focus-visible, .wd-quick button:focus-visible { outline: 2px solid var(--modal); outline-offset: 2px; }
.wd-go-row { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin: 4px 0 12px; }
.wd-n { color: var(--soft); font-size: 0.9rem; }
.wd-step { color: var(--soft); font-size: 0.95rem; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0; }
.wd-card { gap: 3vh; }
.wd-card.has-qa .wd-w svg { height: min(22vh, 22vw); }
.wd-card.has-qa .wd-plain { font-size: clamp(2.4rem, 9vw, 6rem); }
.wd-qa { text-align: center; }
.wd-qa p { margin: 0.25em auto; max-width: 94vw; font-family: var(--body); font-size: clamp(1.8rem, min(5.4vw, 9.5vh), 5.75rem); line-height: 1.2; color: var(--ink); text-wrap: balance; }
.wd-qa b { font-weight: 700; }
.wd-qa .wd-a { color: var(--soft); }
.wd-row { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 4vw; }
.wd-w svg { display: block; height: min(36vh, 28vw); width: auto; max-width: 90vw; }
.wd-pair .wd-w svg { height: min(30vh, 20vw); max-width: 44vw; }
.wd-plain { font-family: var(--body); font-weight: 400; font-size: clamp(3rem, 14vw, 9rem); line-height: 1.1; color: var(--ink); }
.wd-pair .wd-plain { font-size: clamp(2.4rem, 9vw, 6.5rem); }
.wd-of { font-size: clamp(1.1rem, 2.6vw, 1.8rem); color: var(--soft); }
.wd-of b { color: var(--ink); font-weight: 600; }
.wd-of span { opacity: .5; }
.wd-board { position: fixed; inset: 0; z-index: 100; background: var(--paper); display: grid; grid-template-rows: auto 1fr; outline: none; }
.wd-board[hidden] { display: none; }
.wd-btitle { color: var(--ink); }
.wd-bbody { overflow-y: auto; padding: 8px max(16px, 3vw) 40px; }
.wd-bbody h3 { font-size: 1rem; font-weight: 500; color: var(--soft); margin: 18px 0 8px; }
.wd-bwords, .wd-bsets { display: flex; flex-wrap: wrap; gap: 10px 28px; align-items: center; }
.wd-bsets { margin-top: 14px; gap: 12px 18px; }
.wd-bset { display: inline-flex; gap: 14px; align-items: center; padding: 6px 14px; border: 1px solid var(--line); border-radius: 12px; }
.wd-bw .wd-plain { font-size: clamp(1.8rem, 4.2vw, 3rem); }
.wd-bw svg { display: block; height: clamp(70px, 9vw, 110px); width: auto; }
.wd-rule { font-size: 0.9rem; color: var(--soft); margin: 0; }
.wd-rate { display: flex; justify-content: center; gap: 12px; padding: 0 16px 3vh; }
.wd-drill.ended .wd-rate { display: none; }
.wd-drill { grid-template-rows: auto auto 1fr auto; }
.wd-rate button { font: inherit; font-size: clamp(1rem, 2vw, 1.3rem); font-weight: 500; min-width: 7.5em; padding: 12px 18px; border-radius: 14px; border: 2px solid transparent; cursor: pointer; color: #fff; }
.wd-rate kbd { font: inherit; font-size: 0.75em; opacity: .7; margin-left: 6px; }
.wd-r { background: #b5402f; } .wd-y { background: #b07d12; } .wd-g { background: #3d7a4a; }
.wd-rate button:focus-visible { outline: 3px solid var(--ink); outline-offset: 2px; }
.wd-left { max-width: 60ch; margin: 0 auto; } .wd-left p { margin: 6px 0; }
.wd-left span { display: inline-block; padding: 1px 9px; border-radius: 999px; margin: 2px; color: #fff; }

.wd-bw svg.wd-auto { border-bottom: 2px dotted var(--soft); }
"""
