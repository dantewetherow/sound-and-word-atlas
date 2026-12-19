"""The beam (beam.html), 19 December 2026 (Dante): "We built the beam before with the NICE features. It presented
problems but I want to bring it back as a demonstration of the NICE features. It could be a very limited demonstration
page with select model sentences. We could give it its own page."

The beam is the picture from the gymnasium (gym.py, 17 November 2026; off the site since 27 November): the actor sits
on the fulcrum and the operator, a small helping word, sits on the beam. Here it is held to a few model sentences about
the dog and the man, and every line a learner sees is written out by hand below, so nothing is put together by the
page. Each sentence can be shown five ways: as a claim, and with each of the four things an operator can do. Linguists
call these the NICE properties: Negation, Inversion, Code and Emphasis (read at UCL's Internet Grammar of English,
https://www.ucl.ac.uk/internet-grammar/verbs/xverb5.htm, which does not say who named them).

A sentence with no operator (The dog ran) shows an empty beam as a claim, and did or does comes onto the beam for each
of the four, with the action going back to its plain form."""
import html, json

# actor, operator ("" where the claim has none), the rest, and for each of the four what the learner reads.
# not: (the operator with not, squeezed); ask: the question; code: (the operator standing in, a short answer);
# for a sentence with no operator, do = (the operator that comes in, the plain action).
MODELS = [
    dict(actor="The dog", op="can", rest="run", neg=("cannot", "can’t"), lines=dict(
        claim=["The dog can run."], n=["The dog cannot run.", "The dog can’t run."], i=["Can the dog run?"], qn=["Can the dog not run?", "Can’t the dog run?"],
        c=["The dog can run and the man can too.", "Can the dog run? Yes, it can."], e=["The dog *can* run."])),
    dict(actor="The man", op="will", rest="run", neg=("will not", "won’t"), lines=dict(
        claim=["The man will run."], n=["The man will not run.", "The man won’t run."], i=["Will the man run?"], qn=["Will the man not run?", "Won’t the man run?"],
        c=["The man will run and the dog will too.", "Will the man run? Yes, he will."], e=["The man *will* run."])),
    dict(actor="The dog", op="is", rest="running", neg=("is not", "isn’t"), lines=dict(
        claim=["The dog is running."], n=["The dog is not running.", "The dog isn’t running."], i=["Is the dog running?"], qn=["Is the dog not running?", "Isn’t the dog running?"],
        c=["The dog is running and the man is too.", "Is the dog running? Yes, it is."], e=["The dog *is* running."])),
    dict(actor="The man", op="has", rest="run", neg=("has not", "hasn’t"), lines=dict(
        claim=["The man has run."], n=["The man has not run.", "The man hasn’t run."], i=["Has the man run?"], qn=["Has the man not run?", "Hasn’t the man run?"],
        c=["The man has run and the dog has too.", "Has the man run? Yes, he has."], e=["The man *has* run."])),
    dict(actor="The dog", op="should", rest="run", neg=("should not", "shouldn’t"), lines=dict(
        claim=["The dog should run."], n=["The dog should not run.", "The dog shouldn’t run."], i=["Should the dog run?"], qn=["Should the dog not run?", "Shouldn’t the dog run?"],
        c=["The dog should run and the man should too.", "Should the dog run? Yes, it should."], e=["The dog *should* run."])),
    dict(actor="The dog and the man", op="are", rest="happy", neg=("are not", "aren’t"), lines=dict(
        claim=["The dog and the man are happy."], n=["The dog and the man are not happy.", "The dog and the man aren’t happy."], i=["Are the dog and the man happy?"], qn=["Are the dog and the man not happy?", "Aren’t the dog and the man happy?"],
        c=["The dog and the man are happy, and we are too.", "Are they happy? Yes, they are."], e=["The dog and the man *are* happy."])),
    dict(actor="The dog", op="", rest="ran", do=("did", "run"), neg=("did not", "didn’t"), lines=dict(
        claim=["The dog ran."], n=["The dog did not run.", "The dog didn’t run."], i=["Did the dog run?"], qn=["Did the dog not run?", "Didn’t the dog run?"],
        c=["The dog ran and the man did too.", "Did the dog run? Yes, it did."], e=["The dog *did* run."])),
    dict(actor="The man", op="", rest="runs", do=("does", "run"), neg=("does not", "doesn’t"), lines=dict(
        claim=["The man runs."], n=["The man does not run.", "The man doesn’t run."], i=["Does the man run?"], qn=["Does the man not run?", "Doesn’t the man run?"],
        c=["The man runs and the dog does too.", "Does the man run? Yes, he does."], e=["The man *does* run."])),
]
# 19 December 2026, Dante: "have a button that adds the contraction and shows that the contraction travels back and
# forth around the subject. It orbits the subject once those two words are bonded, once not is built into it." So not
# and the squeeze are two switches of their own, and they work with Claim and with Ask. Unsqueezed, not stays behind
# when the helper goes round (Can the dog not run?). Squeezed, it goes with the helper (Can't the dog run?).
# He also asked for a bigger picture and a full screen for showing it to a class.
STATES = [("claim", "Claim", "", "The sentence as it stands."),
          ("i", "Ask", "I", "The word on the beam goes round the actor to the front, and the beam tips."),
          ("c", "Stand in", "C", "The word on the beam stands in for the rest, so the rest need not be said again."),
          ("e", "Stress", "E", "The word on the beam is said loudest, to say that it really is so.")]
NOTES = {"n": "Not goes right after the word on the beam.",
         "ns": "The word on the beam and not are squeezed into one word.",
         "in": "The word on the beam goes round the actor. Not stays where it was.",
         "ins": "Once not is squeezed in, it goes round the actor with the word on the beam."}
COLS = [("claim", "Claim"), ("n", "Not"), ("i", "Ask"), ("qn", "Ask with not"), ("c", "Stand in"), ("e", "Stress")]


def check():
    bad = []
    for m in MODELS:
        op = m["op"] or m["do"][0]
        for k, _ in COLS:
            for s in m["lines"][k]:
                low = s.lower().replace("*", "")
                if k != "claim" and op not in low and m["neg"][0] not in low and m["neg"][1] not in low: bad.append(f"{m['lines']['claim'][0]} / {k}: the operator {op} is missing from '{s}'")
                if not s.rstrip("*")[-1] in ".?": bad.append(f"no full stop or question mark: {s}")
    return bad


def write(door_page, X):
    bad = check()
    assert not bad, "the beam: " + "; ".join(bad)
    em = lambda s: html.escape(s).replace("*", "<b>", 1).replace("*", "</b>", 1)
    rows = "".join(f'<tr><th scope="row">{i + 1}</th>' + "".join("<td>" + "<br>".join(em(s) for s in m["lines"][k]) + "</td>" for k, _ in COLS) + "</tr>" for i, m in enumerate(MODELS))
    chips = "".join(f'<button type="button" class="wd-chip" data-m="{i}" aria-pressed="false"><b>{i + 1}</b><span>{html.escape(m["lines"]["claim"][0])}</span></button>' for i, m in enumerate(MODELS))
    btns = "".join(f'<button type="button" role="radio" aria-checked="false" data-st="{k}" title="{html.escape(d)}">{html.escape(name)}</button>' for k, name, _, d in STATES)
    what = '<li><i>Not</i> (N). Not goes right after the word on the beam. <i>Squeeze</i> makes the two into one word.</li>' + "".join(f"<li><i>{html.escape(name)}</i>{' (' + letter + ')' if letter else ''}. {html.escape(d)}</li>" for _, name, letter, d in STATES)
    inner = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="constructions.html">Sentences</a> &middot; The beam</p>
<h1>The beam</h1>
<p class="lead">A small word sits on the beam beside the actor. It can do four things that other words can&rsquo;t.</p>
</div></section>
<section class="about bm" aria-labelledby="bm-h"><div class="wrap">
<h2 id="bm-h">Pick a sentence, then try the buttons</h2>
<div class="wd-chips" role="group" aria-label="Model sentences">{chips}</div>
<div class="bm-stage">
<div class="bm-bar"><button type="button" class="bm-prev" aria-label="The sentence before">&lsaquo;</button><button type="button" class="bm-next" aria-label="The next sentence">&rsaquo;</button><button type="button" class="bm-fs" aria-pressed="false">Full screen</button></div>
<div class="bm-board" data-tip="c" aria-live="polite">
  <div class="bm-row"><div class="bm-pan bm-left"></div><div class="bm-mid"></div><div class="bm-pan bm-right"></div></div>
  <div class="bm-beam"></div>
  <div class="bm-rest"></div>
  <div class="bm-lines"></div>
  <p class="bm-note"></p>
</div>
<div class="bm-set"><div class="seg" role="radiogroup" aria-label="What the word on the beam does">{btns}</div>
<div class="seg" role="group" aria-label="Not and its squeezed form"><button type="button" class="bm-tg" data-tg="not" aria-pressed="false">Not</button><button type="button" class="bm-tg" data-tg="sq" aria-pressed="false">Squeeze</button></div></div>
</div>
</div></section>
<section class="about t-only" aria-labelledby="bm-about"><div class="wrap">
<h2 id="bm-about">What the beam shows</h2>
<p class="sub">The actor stands on the point of the beam. The word on the beam is a helper such as <i>can</i>, <i>will</i>, <i>is</i> or <i>has</i>. The action sits below. Each button shows one thing the helper can do.</p>
<p class="sub"><i>Not</i> and <i>Squeeze</i> work with <i>Claim</i> and with <i>Ask</i>. Ask a question with <i>not</i> and the helper goes round the actor alone: <i>Can the dog not run?</i> Squeeze the two first and <i>not</i> goes round with it: <i>Can&rsquo;t the dog run?</i> <i>Full screen</i> fills the screen with the picture for showing to a class.</p>
<ul class="bm-list">{what}</ul>
<p class="sub">Linguists call these four the NICE properties, from the first letters of negation, inversion, code and emphasis. They are how a helping verb is told from an ordinary verb (<a href="https://www.ucl.ac.uk/internet-grammar/verbs/xverb5.htm">University College London, Internet Grammar of English</a>). An ordinary verb can do none of them: we don&rsquo;t say <i>Ran the dog?</i></p>
<p class="sub">The last two sentences have no helper. As claims their beam is empty. For each of the four, <i>did</i> or <i>does</i> comes onto the beam to do the job. The action then goes back to its plain form: <i>The dog ran</i>, <i>Did the dog run?</i></p>
<p class="sub">The picture comes from the gymnasium, which built sentences from a step&rsquo;s words and is off the pages for now. This page keeps the beam and holds it to {len(MODELS)} sentences. Every line is written out by hand, so nothing is put together as you tap. The lines are ours.</p>
<h3 id="bm-all">Every line on this page</h3>
<div class="tablewrap"><table class="tm-tbl sd-tbl"><thead><tr><th scope="col">&nbsp;</th>{"".join(f'<th scope="col">{html.escape(name)}</th>' for _, name in COLS)}</tr></thead><tbody>{rows}</tbody></table></div>
<p class="sub">The same sentences are grown a step at a time, with each word decoded first, in <a href="sentence-drill.html">a dog and his man</a>.</p>
</div></section>
<script type="application/json" class="bm-data">{json.dumps({"m": MODELS, "s": [[k, d] for k, _, _, d in STATES], "n": NOTES}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>
{JS}"""
    door_page("beam", "The beam · Sounds and Words, Assembled", "A helping word on a beam, and the four things it can do: take not, ask, stand in, and carry the stress.", inner)
    print(f"wrote beam.html | {len(MODELS)} model sentences, {sum(len(v) for m in MODELS for v in m['lines'].values())} lines, all written by hand")


JS = """<script>(() => {
  const D = JSON.parse(document.querySelector('.bm-data').textContent), box = document.querySelector('.bm-board'), page = document.querySelector('.bm'), stage = page.querySelector('.bm-stage');
  const $ = s => box.querySelector(s), esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]);
  const em = s => esc(s).replace('*', '<b>').replace('*', '</b>');
  const chips = [...page.querySelectorAll('.wd-chip')], btns = [...page.querySelectorAll('[data-st]')], tg = k => page.querySelector('[data-tg="' + k + '"]'), fs = page.querySelector('.bm-fs');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let mi = 0, st = 'claim', not = false, sq = false;
  const word = (w, cls, key) => '<span class="bm-w' + (cls ? ' ' + cls : '') + '"' + (key ? ' data-k="' + key + '"' : '') + '>' + esc(w) + '</span>';
  const where = () => { const o = {}; box.querySelectorAll('[data-k]').forEach(e => { o[e.dataset.k] = e.getBoundingClientRect(); }); return o; };
  function draw(move) {
    const was = move ? where() : {};
    const m = D.m[mi], neg = not && (st === 'claim' || st === 'i'), bond = neg && sq;
    const came = !m.op && (st !== 'claim' || neg), op = m.op || (came ? m.do[0] : ''), rest = came ? m.do[1] : m.rest;
    const opChip = !op ? '<span class="bm-w bm-none" aria-label="no helper">&nbsp;</span>'
      : word(bond ? m.neg[1] : op, (came ? 'bm-new' : '') + (bond ? ' bm-bond' : '') + (st === 'e' ? ' bm-loud' : ''), 'op');
    const notChip = neg && !bond ? word('not', 'bm-not', 'not') : '';
    box.dataset.tip = st === 'i' ? 'q' : 'c';
    $('.bm-left').innerHTML = st === 'i' ? opChip : ''; $('.bm-right').innerHTML = st === 'i' ? notChip : opChip + notChip;
    $('.bm-mid').innerHTML = word(m.actor, 'bm-actor');
    $('.bm-rest').innerHTML = word(rest, st === 'c' ? 'bm-gone' : '');
    const lines = !neg ? m.lines[st] : [m.lines[st === 'i' ? 'qn' : 'n'][sq ? 1 : 0]];
    $('.bm-lines').innerHTML = lines.map(s => '<p>' + em(s) + '</p>').join('');
    $('.bm-note').textContent = (neg ? D.n[(st === 'i' ? 'in' : 'n') + (sq ? 's' : '')] : (D.s.find(x => x[0] === st) || [])[1]) + (came ? ' This sentence had no helper, so ' + m.do[0] + ' comes in, and the action goes back to ' + m.do[1] + '.' : '');
    chips.forEach((c, k) => c.setAttribute('aria-pressed', k === mi)); btns.forEach(b => b.setAttribute('aria-checked', b.dataset.st === st));
    tg('not').setAttribute('aria-pressed', neg); tg('sq').setAttribute('aria-pressed', bond); tg('sq').disabled = !neg;
    if (still) return;
    box.querySelectorAll('[data-k]').forEach(e => {            // a word that changed sides goes over the actor to get there
      const a = was[e.dataset.k]; if (!a || !e.animate) return;
      const b = e.getBoundingClientRect(), dx = a.left + a.width / 2 - b.left - b.width / 2, dy = a.top - b.top;
      if (Math.abs(dx) < 2 && Math.abs(dy) < 2) return;
      const lift = Math.abs(dx) > 60 ? -Math.max(70, b.height * 1.5) : 0;
      e.animate([{ transform: 'translate(' + dx + 'px,' + dy + 'px)' }, { transform: 'translate(' + dx / 2 + 'px,' + (dy / 2 + lift) + 'px)' }, { transform: 'none' }], { duration: lift ? 750 : 300, easing: 'ease-in-out' });
    });
  }
  const pick = k => { mi = (k + D.m.length) % D.m.length; st = 'claim'; not = sq = false; draw(false); };
  const set = s => { st = s; draw(true); };
  const flip = k => {
    if (k === 'not') { if (st !== 'claim' && st !== 'i') st = 'claim'; not = !not; if (!not) sq = false; }
    else { if (!not || (st !== 'claim' && st !== 'i')) return; sq = !sq; }
    draw(true);
  };
  const full = () => {
    if (document.fullscreenElement) return document.exitFullscreen();
    if (stage.requestFullscreen) return stage.requestFullscreen().catch(() => { stage.classList.toggle('bm-on'); tell(); });
    stage.classList.toggle('bm-on'); tell();
  };
  const tell = () => { const on = document.fullscreenElement === stage || stage.classList.contains('bm-on'); fs.setAttribute('aria-pressed', on); fs.textContent = on ? 'Leave full screen' : 'Full screen'; };
  document.addEventListener('fullscreenchange', tell);
  chips.forEach((c, k) => c.addEventListener('click', () => pick(k)));
  btns.forEach(b => b.addEventListener('click', () => set(b.dataset.st)));
  ['not', 'sq'].forEach(k => tg(k).addEventListener('click', () => flip(k)));
  page.querySelector('.bm-prev').addEventListener('click', () => pick(mi - 1)); page.querySelector('.bm-next').addEventListener('click', () => pick(mi + 1));
  fs.addEventListener('click', full);
  document.addEventListener('keydown', e => {
    if (e.target.closest('input, textarea, select') || e.metaKey || e.ctrlKey || e.altKey) return;
    const k = '1234'.indexOf(e.key), c = e.key.toLowerCase();
    if (k >= 0) set(D.s[k][0]);
    else if (c === 'n') flip('not'); else if (c === 's') flip('sq'); else if (c === 'f') full();
    else if (e.key === 'Escape' && stage.classList.contains('bm-on')) { stage.classList.remove('bm-on'); tell(); }
    else if (e.key === 'ArrowRight') pick(mi + 1); else if (e.key === 'ArrowLeft') pick(mi - 1);
  });
  draw(false);
})();</script>"""

# These styles are also in build/site.css (the pages read that file); kept here beside the page they belong to.
CSS = """
/* the beam (19 December 2026): the gymnasium's picture, held to a few model sentences */
.bm .wd-chips { grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); }
.bm-stage { margin-top: 18px; background: var(--paper); }
.bm-bar { display: flex; justify-content: flex-end; gap: 8px; }
.bm-bar button { font: inherit; font-weight: 600; border: 1px solid var(--line); border-radius: 10px; padding: 6px 14px; background: none; color: var(--ink); cursor: pointer; }
.bm-prev, .bm-next { display: none; font-size: 1.3rem; line-height: 1; }
.bm-board { margin: 10px auto 10px; max-width: 1080px; display: grid; justify-items: center; gap: 0; }
.bm-row { display: grid; grid-template-columns: minmax(3.4em, 1fr) minmax(0, auto) minmax(3.4em, 1fr); align-items: end; gap: 14px; width: min(100%, 940px); min-height: 5rem; }
.bm-pan { display: flex; gap: 10px; align-items: baseline; flex-wrap: wrap; }
.bm-left { justify-content: flex-end; } .bm-right { justify-content: flex-start; }
.bm-w { display: inline-block; font-family: var(--body); font-size: clamp(1.5rem, 5.4vw, 3.6rem); line-height: 1.15; color: var(--ink); }
.bm-actor { color: var(--subject); font-weight: 600; text-align: center; }
.bm-pan .bm-w { padding: 2px 12px; border-radius: 10px; background: var(--line); }
.bm-pan .bm-new { outline: 3px solid var(--modal); }
.bm-pan .bm-not { background: none; padding: 2px 0; color: var(--verb); }
.bm-pan .bm-bond { box-shadow: inset 0 -5px 0 var(--verb); }
.bm-pan .bm-loud { font-weight: 700; font-size: clamp(1.9rem, 6.6vw, 4.4rem); box-shadow: 0 5px 0 var(--verb); }
.bm-pan .bm-none { min-width: 3.2em; background: none; border: 2px dashed var(--line); }
.bm-beam { width: min(100%, 940px); height: 0; border-top: 5px solid var(--modal); position: relative; margin: 6px 0 46px; transition: transform .5s cubic-bezier(.2,.7,.2,1); }
.bm-beam::after { content: ""; position: absolute; left: 50%; top: 0; transform: translateX(-50%); border: 20px solid transparent; border-top: 30px solid var(--subject); border-bottom: 0; }
.bm-board[data-tip="q"] .bm-beam { transform: rotate(-2.5deg); }
.bm-board[data-tip="c"] .bm-beam { transform: rotate(2.5deg); }
.bm-rest { min-height: 3.6rem; }
.bm-rest .bm-gone { color: var(--soft); text-decoration: line-through; text-decoration-thickness: 2px; opacity: .55; }
.bm-lines { margin-top: 14px; text-align: center; min-height: 2.8em; }
.bm-lines p { margin: 6px 0; font-family: var(--body); font-size: clamp(1.4rem, 4.2vw, 2.8rem); line-height: 1.25; color: var(--ink); text-wrap: balance; }
.bm-lines b { font-weight: 700; box-shadow: 0 4px 0 var(--verb); }
.bm-note { margin: 14px auto 0; max-width: 46rem; text-align: center; color: var(--soft); min-height: 3em; }
.bm-set { display: flex; flex-wrap: wrap; justify-content: center; align-items: flex-start; gap: 10px; margin: 8px 0 4px; }
.bm-set .seg { flex: 0 1 auto; display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 6px; border: 1px solid var(--line); border-radius: 14px; padding: 6px; }
.bm-set .seg button { font: inherit; font-weight: 600; border: 0; border-radius: 10px; padding: 10px 18px; background: none; color: var(--ink); cursor: pointer; }
.bm-set .seg button[aria-checked="true"], .bm-set .seg button[aria-pressed="true"] { background: var(--ink); color: var(--paper); }
.bm-set .seg button:disabled { opacity: .4; cursor: default; }
.bm-list { margin: 0 0 14px; padding-left: 1.2em; } .bm-list li { margin: 4px 0; }
/* full screen, for showing to a class: the real thing where the browser has it, a fixed layer where it has not */
.bm-stage:fullscreen, .bm-stage.bm-on { display: flex; flex-direction: column; justify-content: center; padding: 18px 24px; overflow: auto; }
.bm-stage.bm-on { position: fixed; inset: 0; z-index: 90; margin: 0; }
.bm-stage:fullscreen .bm-bar, .bm-stage.bm-on .bm-bar { position: absolute; top: 14px; right: 18px; }
.bm-stage:fullscreen .bm-prev, .bm-stage:fullscreen .bm-next, .bm-stage.bm-on .bm-prev, .bm-stage.bm-on .bm-next { display: inline-block; }
.bm-stage:fullscreen .bm-board, .bm-stage.bm-on .bm-board { max-width: none; width: 100%; }
.bm-stage:fullscreen .bm-row, .bm-stage:fullscreen .bm-beam, .bm-stage.bm-on .bm-row, .bm-stage.bm-on .bm-beam { width: min(100%, 1500px); }
.bm-stage:fullscreen .bm-w, .bm-stage.bm-on .bm-w { font-size: clamp(1.6rem, 6.4vw, 6rem); }
.bm-stage:fullscreen .bm-loud, .bm-stage.bm-on .bm-loud { font-size: clamp(2rem, 7.6vw, 7.2rem); }
.bm-stage:fullscreen .bm-lines p, .bm-stage.bm-on .bm-lines p { font-size: clamp(1.5rem, 5vw, 4.6rem); }
.bm-stage:fullscreen .bm-note, .bm-stage.bm-on .bm-note { font-size: 1.3rem; }
@media (prefers-reduced-motion: reduce) { .bm-beam { transition: none; } }
"""
