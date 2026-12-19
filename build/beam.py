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
        claim=["The dog can run."], n=["The dog cannot run.", "The dog can’t run."], i=["Can the dog run?"],
        c=["The dog can run and the man can too.", "Can the dog run? Yes, it can."], e=["The dog *can* run."])),
    dict(actor="The man", op="will", rest="run", neg=("will not", "won’t"), lines=dict(
        claim=["The man will run."], n=["The man will not run.", "The man won’t run."], i=["Will the man run?"],
        c=["The man will run and the dog will too.", "Will the man run? Yes, he will."], e=["The man *will* run."])),
    dict(actor="The dog", op="is", rest="running", neg=("is not", "isn’t"), lines=dict(
        claim=["The dog is running."], n=["The dog is not running.", "The dog isn’t running."], i=["Is the dog running?"],
        c=["The dog is running and the man is too.", "Is the dog running? Yes, it is."], e=["The dog *is* running."])),
    dict(actor="The man", op="has", rest="run", neg=("has not", "hasn’t"), lines=dict(
        claim=["The man has run."], n=["The man has not run.", "The man hasn’t run."], i=["Has the man run?"],
        c=["The man has run and the dog has too.", "Has the man run? Yes, he has."], e=["The man *has* run."])),
    dict(actor="The dog", op="should", rest="run", neg=("should not", "shouldn’t"), lines=dict(
        claim=["The dog should run."], n=["The dog should not run.", "The dog shouldn’t run."], i=["Should the dog run?"],
        c=["The dog should run and the man should too.", "Should the dog run? Yes, it should."], e=["The dog *should* run."])),
    dict(actor="The dog and the man", op="are", rest="happy", neg=("are not", "aren’t"), lines=dict(
        claim=["The dog and the man are happy."], n=["The dog and the man are not happy.", "The dog and the man aren’t happy."], i=["Are the dog and the man happy?"],
        c=["The dog and the man are happy, and we are too.", "Are they happy? Yes, they are."], e=["The dog and the man *are* happy."])),
    dict(actor="The dog", op="", rest="ran", do=("did", "run"), neg=("did not", "didn’t"), lines=dict(
        claim=["The dog ran."], n=["The dog did not run.", "The dog didn’t run."], i=["Did the dog run?"],
        c=["The dog ran and the man did too.", "Did the dog run? Yes, it did."], e=["The dog *did* run."])),
    dict(actor="The man", op="", rest="runs", do=("does", "run"), neg=("does not", "doesn’t"), lines=dict(
        claim=["The man runs."], n=["The man does not run.", "The man doesn’t run."], i=["Does the man run?"],
        c=["The man runs and the dog does too.", "Does the man run? Yes, he does."], e=["The man *does* run."])),
]
STATES = [("claim", "Claim", "", "The sentence as it stands."),
          ("n", "Not", "N", "Not goes right after the word on the beam, and the two can be squeezed into one."),
          ("i", "Ask", "I", "The word on the beam swaps sides with the actor, and the beam tips."),
          ("c", "Stand in", "C", "The word on the beam stands in for the rest, so the rest need not be said again."),
          ("e", "Stress", "E", "The word on the beam is said loudest, to say that it really is so.")]


def check():
    bad = []
    for m in MODELS:
        op = m["op"] or m["do"][0]
        for k, _, _, _ in STATES:
            for s in m["lines"][k]:
                low = s.lower().replace("*", "")
                if k != "claim" and op not in low and m["neg"][0] not in low and m["neg"][1] not in low: bad.append(f"{m['lines']['claim'][0]} / {k}: the operator {op} is missing from '{s}'")
                if not s.rstrip("*")[-1] in ".?": bad.append(f"no full stop or question mark: {s}")
    return bad


def write(door_page, X):
    bad = check()
    assert not bad, "the beam: " + "; ".join(bad)
    em = lambda s: html.escape(s).replace("*", "<b>", 1).replace("*", "</b>", 1)
    rows = "".join(f'<tr><th scope="row">{i + 1}</th>' + "".join("<td>" + "<br>".join(em(s) for s in m["lines"][k]) + "</td>" for k, _, _, _ in STATES) + "</tr>" for i, m in enumerate(MODELS))
    chips = "".join(f'<button type="button" class="wd-chip" data-m="{i}" aria-pressed="false"><b>{i + 1}</b><span>{html.escape(m["lines"]["claim"][0])}</span></button>' for i, m in enumerate(MODELS))
    btns = "".join(f'<button type="button" role="radio" aria-checked="false" data-st="{k}" title="{html.escape(d)}">{html.escape(name)}</button>' for k, name, _, d in STATES)
    what = "".join(f"<li><i>{html.escape(name)}</i>{' (' + letter + ')' if letter else ''}. {html.escape(d)}</li>" for _, name, letter, d in STATES)
    inner = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="constructions.html">Sentences</a> &middot; The beam</p>
<h1>The beam</h1>
<p class="lead">A small word sits on the beam beside the actor. It can do four things that other words can&rsquo;t.</p>
</div></section>
<section class="about bm" aria-labelledby="bm-h"><div class="wrap">
<h2 id="bm-h">Pick a sentence, then try the four</h2>
<div class="wd-chips" role="group" aria-label="Model sentences">{chips}</div>
<div class="bm-board" data-tip="c" aria-live="polite">
  <div class="bm-row"><div class="bm-pan bm-left"></div><div class="bm-mid"></div><div class="bm-pan bm-right"></div></div>
  <div class="bm-beam"></div>
  <div class="bm-rest"></div>
  <div class="bm-lines"></div>
  <p class="bm-note"></p>
</div>
<div class="bm-set"><div class="seg" role="radiogroup" aria-label="What the word on the beam does">{btns}</div></div>
</div></section>
<section class="about t-only" aria-labelledby="bm-about"><div class="wrap">
<h2 id="bm-about">What the beam shows</h2>
<p class="sub">The actor stands on the point of the beam. The word on the beam is a helper such as <i>can</i>, <i>will</i>, <i>is</i> or <i>has</i>. The action sits below. Each button shows one thing the helper can do.</p>
<ul class="bm-list">{what}</ul>
<p class="sub">Linguists call these four the NICE properties, from the first letters of negation, inversion, code and emphasis. They are how a helping verb is told from an ordinary verb (<a href="https://www.ucl.ac.uk/internet-grammar/verbs/xverb5.htm">University College London, Internet Grammar of English</a>). An ordinary verb can do none of them: we don&rsquo;t say <i>Ran the dog?</i></p>
<p class="sub">The last two sentences have no helper. As claims their beam is empty. For each of the four, <i>did</i> or <i>does</i> comes onto the beam to do the job. The action then goes back to its plain form: <i>The dog ran</i>, <i>Did the dog run?</i></p>
<p class="sub">The picture comes from the gymnasium, which built sentences from a step&rsquo;s words and is off the pages for now. This page keeps the beam and holds it to {len(MODELS)} sentences. Every line is written out by hand, so nothing is put together as you tap. The lines are ours.</p>
<h3 id="bm-all">Every line on this page</h3>
<div class="tablewrap"><table class="tm-tbl sd-tbl"><thead><tr><th scope="col">&nbsp;</th>{"".join(f'<th scope="col">{html.escape(name)}</th>' for _, name, _, _ in STATES)}</tr></thead><tbody>{rows}</tbody></table></div>
<p class="sub">The same sentences are grown a step at a time, with each word decoded first, in <a href="sentence-drill.html">the dog and the man</a>.</p>
</div></section>
<script type="application/json" class="bm-data">{json.dumps({"m": MODELS, "s": [[k, d] for k, _, _, d in STATES]}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>
{JS}"""
    door_page("beam", "The beam · Sounds and Words, Assembled", "A helping word on a beam, and the four things it can do: take not, ask, stand in, and carry the stress.", inner)
    print(f"wrote beam.html | {len(MODELS)} model sentences, {sum(len(v) for m in MODELS for v in m['lines'].values())} lines, all written by hand")


JS = """<script>(() => {
  const D = JSON.parse(document.querySelector('.bm-data').textContent), box = document.querySelector('.bm-board'), page = document.querySelector('.bm');
  const $ = s => box.querySelector(s), esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]);
  const em = s => esc(s).replace('*', '<b>').replace('*', '</b>');
  const chips = [...page.querySelectorAll('.wd-chip')], btns = [...page.querySelectorAll('[data-st]')];
  let mi = 0, st = 'claim';
  const word = (w, cls) => '<span class="bm-w' + (cls ? ' ' + cls : '') + '">' + esc(w) + '</span>';
  function draw() {
    const m = D.m[mi], came = !m.op && st !== 'claim', op = m.op || (came ? m.do[0] : ''), rest = came ? m.do[1] : m.rest;
    const onBeam = !op ? '<span class="bm-w bm-none" aria-label="no helper">&nbsp;</span>'
      : st === 'n' ? word(op, came ? 'bm-new' : '') + word('not', 'bm-not') + '<span class="bm-sq">' + esc(m.neg[1]) + '</span>'
      : word(op, (came ? 'bm-new' : '') + (st === 'e' ? ' bm-loud' : ''));
    box.dataset.tip = st === 'i' ? 'q' : 'c';
    $('.bm-left').innerHTML = st === 'i' ? onBeam : ''; $('.bm-right').innerHTML = st === 'i' ? '' : onBeam;
    $('.bm-mid').innerHTML = word(m.actor, 'bm-actor');
    $('.bm-rest').innerHTML = word(rest, st === 'c' ? 'bm-gone' : '');
    $('.bm-lines').innerHTML = m.lines[st].map(s => '<p>' + em(s) + '</p>').join('');
    $('.bm-note').textContent = (D.s.find(x => x[0] === st) || [])[1] + (came ? ' This sentence had no helper, so ' + m.do[0] + ' comes in, and the action goes back to ' + m.do[1] + '.' : '');
    chips.forEach((c, k) => c.setAttribute('aria-pressed', k === mi)); btns.forEach(b => b.setAttribute('aria-checked', b.dataset.st === st));
  }
  chips.forEach((c, k) => c.addEventListener('click', () => { mi = k; st = 'claim'; draw(); }));
  btns.forEach(b => b.addEventListener('click', () => { st = b.dataset.st; draw(); }));
  document.addEventListener('keydown', e => {
    if (e.target.closest('input, textarea, select')) return;
    const k = '12345'.indexOf(e.key);
    if (k >= 0) { st = D.s[k][0]; draw(); }
    else if (e.key === 'ArrowRight') { mi = (mi + 1) % D.m.length; st = 'claim'; draw(); }
    else if (e.key === 'ArrowLeft') { mi = (mi + D.m.length - 1) % D.m.length; st = 'claim'; draw(); }
  });
  draw();
})();</script>"""

# These styles are also in build/site.css (the pages read that file); kept here beside the page they belong to.
CSS = """
/* the beam (19 December 2026): the gymnasium's picture, held to a few model sentences */
.bm .wd-chips { grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); }
.bm-board { margin: 26px auto 10px; max-width: 900px; display: grid; justify-items: center; gap: 0; }
.bm-row { display: grid; grid-template-columns: 1fr auto 1fr; align-items: end; gap: 14px; width: min(100%, 760px); min-height: 4.2rem; }
.bm-pan { display: flex; gap: 10px; align-items: baseline; flex-wrap: wrap; }
.bm-left { justify-content: flex-end; } .bm-right { justify-content: flex-start; }
.bm-w { font-family: var(--body); font-size: clamp(1.5rem, 4.4vw, 2.6rem); line-height: 1.15; color: var(--ink); }
.bm-actor { color: var(--subject); font-weight: 600; text-align: center; }
.bm-pan .bm-w { padding: 2px 12px; border-radius: 10px; background: var(--line); }
.bm-pan .bm-new { outline: 3px solid var(--modal); }
.bm-pan .bm-not { background: none; padding: 2px 0; color: var(--verb); }
.bm-pan .bm-loud { font-weight: 700; font-size: clamp(1.9rem, 5.6vw, 3.3rem); box-shadow: 0 5px 0 var(--verb); }
.bm-pan .bm-none { min-width: 3.2em; background: none; border: 2px dashed var(--line); }
.bm-sq { align-self: center; font-size: clamp(1rem, 2.6vw, 1.4rem); color: var(--soft); border-left: 2px solid var(--line); padding-left: 10px; }
.bm-beam { width: min(100%, 760px); height: 0; border-top: 4px solid var(--modal); position: relative; margin: 6px 0 40px; transition: transform .5s cubic-bezier(.2,.7,.2,1); }
.bm-beam::after { content: ""; position: absolute; left: 50%; top: 0; transform: translateX(-50%); border: 17px solid transparent; border-top: 26px solid var(--subject); border-bottom: 0; }
.bm-board[data-tip="q"] .bm-beam { transform: rotate(-2.5deg); }
.bm-board[data-tip="c"] .bm-beam { transform: rotate(2.5deg); }
.bm-rest { min-height: 3rem; }
.bm-rest .bm-gone { color: var(--soft); text-decoration: line-through; text-decoration-thickness: 2px; opacity: .55; }
.bm-lines { margin-top: 14px; text-align: center; }
.bm-lines p { margin: 6px 0; font-family: var(--body); font-size: clamp(1.4rem, 3.8vw, 2.3rem); line-height: 1.25; color: var(--ink); text-wrap: balance; }
.bm-lines b { font-weight: 700; box-shadow: 0 4px 0 var(--verb); }
.bm-note { margin: 14px auto 0; max-width: 46rem; text-align: center; color: var(--soft); min-height: 3em; }
.bm-set { display: flex; justify-content: center; margin: 8px 0 4px; }
.bm-set .seg { display: flex; flex-wrap: wrap; justify-content: center; gap: 6px; border: 1px solid var(--line); border-radius: 14px; padding: 6px; }
.bm-set .seg button { font: inherit; font-weight: 600; border: 0; border-radius: 10px; padding: 10px 18px; background: none; color: var(--ink); cursor: pointer; }
.bm-set .seg button[aria-checked="true"] { background: var(--ink); color: var(--paper); }
.bm-list { margin: 0 0 14px; padding-left: 1.2em; } .bm-list li { margin: 4px 0; }
@media (prefers-reduced-motion: reduce) { .bm-beam { transition: none; } }
"""
