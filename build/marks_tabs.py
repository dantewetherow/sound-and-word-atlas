"""Reading the marks, one mark to a screen (23 December 2026).

Dante: "I would like to make the reading the marks page into a series of single page tabbed introduction with
animations and explanations", and then "A brief rationale for each mark would be helpful."

Each mark of the legend (KEY in build_site.py) is one tab. A tab shows the word in plain letters, draws the mark onto
it, and gives three things: a line a learner can read (12 words or fewer), what the mark is (the legend's own text),
and why it is drawn. The reasons in WHY are ours, written for this page, and are unreviewed until Dante checks them.
"All the marks on one page" turns the tabs back into the legend. The ids (mark-...) are the ones the search and the
Definitions page link to; a link with one of them opens its tab.
"""
import html, json, re

# mark name -> (a line for learners, why the mark is drawn)
WHY = {
    "Sound circle": ("One circle for each sound.",
        "English often spells one sound with two or more letters, so a count of letters gives the wrong count of sounds. The circles give the count of sounds: <em>this</em> has four letters and three circles. A learner who touches each circle while the word is spoken has split the word into its sounds, and that is the first thing a speller has to do."),
    "Syllable swoop": ("One swoop for each beat.",
        "A long word is read and spelled one syllable at a time. The swoop shows where each syllable starts and ends, so the learner has a short piece to read and a short piece to spell before the next one."),
    "Short mark": ("The cup means the short sound.",
        "Every vowel letter spells more than one sound. The cup shows the reader which sound this one spells, so they do not have to guess."),
    "Long mark": ("The bar means the vowel spells its name.",
        "The bar marks the other common sound of a vowel letter, the one that matches the letter&rsquo;s name. The cup and the bar are a pair. A learner who sees one of them knows the vowel does not have the other sound."),
    "Bond bar": ("The bar joins letters that work as one.",
        "A learner who reads one letter at a time gives <em>teaching</em> eight sounds. The bar shows which letters to take together: the <em>ea</em>, the <em>ch</em> and the <em>ng</em>. Because the bar is under the letters, the spelling stays whole and readable above it."),
    "R-controlled unit": ("The vowel and the r work together.",
        "A vowel before <em>r</em> spells neither its short sound nor its name: the <em>a</em> of <em>car</em> is not the <em>a</em> of <em>cat</em> or of <em>cake</em>. The red bar shows that the vowel and the <em>r</em> are read as one unit, and the single circle under the bar counts them as one sound."),
    "Block box": ("The box stops the next vowel.",
        "In <em>hopping</em> the second <em>p</em> is there so that the <em>i</em> cannot make the <em>o</em> long, as the <em>i</em> does in <em>hoping</em>. The box shows what the doubled letter is for. A learner who can see that job has a reason for the doubling when they spell, and does not have to hold it as a rule alone."),
    "Cone of silence": ("A ring goes around a silent letter.",
        "The ring shows the reader that the letter is not spoken, and it shows the speller that the letter still has to be written. Where the letter is spoken in a related word, as the <em>g</em> of <em>sign</em> is in <em>signal</em>, that related word is the reason to give the learner."),
    "Schwa": ("A small ə means a weak vowel sound.",
        "In a syllable without stress most vowels are spoken as the same weak sound, so the sound does not tell the speller which letter to write. The ə shows the reader that the vowel does not get its full sound. For the speller it means that the letter has to come from the word&rsquo;s parts or from a related word."),
    "Borrowed sound": ("The small letters show the sound.",
        "Some very common words spell a vowel sound with a letter that usually spells another: the <em>o</em> of <em>do</em>. The small letters over the vowel give the sound. The learner can then read the word, and can see that one letter is unexpected and the rest of the word is regular."),
    "Wave": ("The wave means the sound in soon.",
        "The letters <em>oo</em> spell one sound in <em>soon</em> and another in <em>book</em>, and the sound of <em>soon</em> has many spellings: <em>blue</em>, <em>new</em>, <em>shoe</em>, <em>soup</em>, <em>to</em>. The wave marks that one sound wherever it is spelled, so a learner can tell <em>soon</em> from <em>book</em> and can see that <em>to</em> and <em>too</em> end in the same sound. Dante chose the wave on 23 December 2026."),
    "Vowel vault": ("The arc shows what makes the vowel long.",
        "The <em>e</em> of <em>make</em> spells no sound of its own. Its job is to make the <em>a</em> spell its name, and the arc draws that job from the <em>e</em> back to the <em>a</em>. A learner who can see the job has a reason to write the <em>e</em>."),
    "Nice-nudge": ("The small arc shows what makes c soft.",
        "<em>C</em> and <em>g</em> each spell two sounds, and the letter after them decides which. An <em>e</em>, <em>i</em> or <em>y</em> gives the soft one. The arc runs from that letter back to the <em>c</em> or <em>g</em>, so the learner sees why <em>nice</em> has the sound of <em>s</em> and why the <em>e</em> has to stay when the word is spelled."),
    "Blocked vault": ("The X shows where the vault stops.",
        "In <em>getting</em> the <em>i</em> would make the <em>e</em> long if it could reach it. The half arc and the X show that the doubled <em>t</em> stops it. This is the block box drawn from the vowel&rsquo;s side. It is correct and it crowds the word, so the switch below takes it off every word."),
    "Morpheme seam": ("The dotted line shows where parts join.",
        "<em>Going</em> is <em>go</em> and <em>-ing</em>. The seam shows the join, so the learner reads and spells the word as parts they already know. The spelling changes that happen at a join (a dropped <em>e</em>, a doubled letter, <em>y</em> to <em>i</em>) happen at the seam, and the seam is where to look for them."),
}

CSS = """
/* Reading the marks: one mark to a screen (23 December 2026) */
.mk-tabs { display: none; flex-wrap: wrap; gap: 6px; margin: 6px 0 10px; }
.mk-js .mk-tabs { display: flex; }
.mk-tabs button { font: inherit; font-size: 0.98rem; padding: 7px 13px; min-height: 40px; border: 1px solid var(--line); border-radius: 999px; background: var(--card); color: var(--ink); cursor: pointer; }
.mk-tabs button[aria-selected="true"] { background: var(--ink); color: var(--card); border-color: var(--ink); }
.mk-panels { display: grid; gap: 14px; }
.mk-panel { margin: 0; padding: 16px 20px; background: var(--card); border: 1px solid var(--line); border-radius: 12px; display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 6fr); gap: 10px 28px; align-items: center; }
.mk-js:not(.mk-all) .mk-panel[hidden] { display: none; }
.mk-stage { display: grid; justify-items: center; gap: 10px; }
.mk-stage svg { height: min(30vh, 230px) !important; width: auto !important; max-width: 100%; overflow: visible; }
.mk-replay { display: none; font: inherit; font-size: 0.95rem; padding: 6px 14px; min-height: 40px; border: 1px solid var(--line); border-radius: 999px; background: transparent; color: var(--ink); cursor: pointer; }
.mk-js .mk-replay { display: inline-block; }
.mk-text { display: grid; gap: 8px; align-content: center; }
.mk-text h3 { margin: 0; font-size: 1.5rem; }
.mk-line { margin: 0; font-size: 1.35rem; line-height: 1.3; }
.mk-text h4 { margin: 6px 0 0; font-size: 0.85rem; letter-spacing: 0.04em; text-transform: uppercase; color: var(--soft); font-weight: 500; }
.mk-text p { margin: 0; line-height: 1.5; }
.mk-nav { display: none; align-items: center; gap: 10px; margin-top: 10px; flex-wrap: wrap; }
.mk-js .mk-nav { display: flex; }
.mk-nav button { font: inherit; padding: 9px 18px; min-height: 44px; border: 1px solid var(--line); border-radius: 999px; background: var(--card); color: var(--ink); cursor: pointer; }
.mk-nav .mk-next { background: var(--verb); border-color: var(--verb); color: #fff; font-weight: 600; }
.mk-nav button[disabled] { opacity: 0.4; cursor: default; }
.mk-count { color: var(--soft); }
.mk-allbtn { margin-left: auto; }
.mk-all .mk-tabs, .mk-all .mk-prev, .mk-all .mk-next, .mk-all .mk-count { display: none; }
.mk-stage svg > :not(g) { transition: opacity 0.45s ease, stroke-dashoffset 0.9s ease; }
.mk-stage svg > .mk-wait { opacity: 0; }
html[data-view="student"] .mk-panel { grid-template-columns: 1fr; justify-items: center; text-align: center; }
html[data-view="student"] .mk-stage svg { height: min(42vh, 340px) !important; }
html[data-view="student"] .mk-line { font-size: 2rem; }
main.door-page:has(.mk) .hero { padding-top: 8px; padding-bottom: 4px; }
main.door-page:has(.mk) .hero h1 { margin: 0; font-size: clamp(1.7rem, 3.6vw, 2.3rem); }
main.door-page:has(.mk) .hero .lead, main.door-page:has(.mk) .hero .board { margin: 0; font-size: 0.95rem; }
main.door-page:has(.mk) .marks .wrap { padding-block: 6px 24px; gap: 6px; }
main.door-page:has(.mk) #marks-h { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
main.door-page:has(.mk) .hero .wrap { padding-block: 10px 2px; gap: 2px; }
main.door-page:has(.mk) .hero .lead { display: none; }
.mk { scroll-margin-top: 66px; }
.mk-about { margin-top: 14px; max-width: 70ch; }
@media (min-width: 761px) { .mk-js:not(.mk-all) .mk-panel { min-height: 330px; } }
@media (max-width: 760px) { .mk-panel { grid-template-columns: 1fr; padding: 14px; } .mk-stage svg { height: min(24vh, 170px) !important; } .mk-allbtn { margin-left: 0; } }
@media (prefers-reduced-motion: reduce) { .mk-stage svg > :not(g) { transition: none; } }
"""

JS = """<script>(function(){
  var root = document.querySelector('.mk'); if (!root) return;
  var panels = [].slice.call(root.querySelectorAll('.mk-panel')), tabs = [].slice.call(root.querySelectorAll('.mk-tabs button'));
  var count = root.querySelector('.mk-count'), prev = root.querySelector('.mk-prev'), next = root.querySelector('.mk-next'), allb = root.querySelector('.mk-allbtn');
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches, at = 0, timers = [];
  root.classList.add('mk-js');
  function draw(p) {                      // the letters first, then each line of the mark in turn
    timers.forEach(clearTimeout); timers = [];
    var els = [].slice.call(p.querySelectorAll('.mk-stage svg > :not(g)'));
    if (still) return;
    els.forEach(function (e) {
      e.classList.add('mk-wait');
      var line = e.getTotalLength && !e.getAttribute('stroke-dasharray') && e.getAttribute('fill') === 'none';
      if (line) { var n = e.getTotalLength(); e.style.transition = 'none'; e.style.strokeDasharray = n; e.style.strokeDashoffset = n; e.dataset.mkLine = '1'; }
    });
    p.getBoundingClientRect();
    els.forEach(function (e, i) {
      timers.push(setTimeout(function () {
        e.style.transition = ''; e.classList.remove('mk-wait');
        if (e.dataset.mkLine) { e.style.strokeDashoffset = 0; timers.push(setTimeout(function () { e.style.strokeDasharray = ''; e.style.strokeDashoffset = ''; }, 1000)); }
      }, 600 + i * 450));
    });
  }
  function show(i, quiet) {
    at = Math.max(0, Math.min(panels.length - 1, i));
    panels.forEach(function (p, k) { p.hidden = k !== at; });
    tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === at ? 'true' : 'false'); t.tabIndex = k === at ? 0 : -1; });
    count.textContent = (at + 1) + ' of ' + panels.length;
    prev.disabled = at === 0; next.disabled = at === panels.length - 1;
    if (!root.classList.contains('mk-all')) draw(panels[at]);
    if (!quiet && history.replaceState) history.replaceState(null, '', '#' + panels[at].id);
    if (!quiet && root.querySelector('.mk-nav').getBoundingClientRect().bottom > innerHeight) root.scrollIntoView({block: 'start'});
  }
  tabs.forEach(function (t, k) {
    t.addEventListener('click', function () { show(k); });
    t.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { show(at + (e.key === 'ArrowRight' ? 1 : -1)); tabs[at].focus(); e.preventDefault(); }
    });
  });
  prev.addEventListener('click', function () { show(at - 1); });
  next.addEventListener('click', function () { show(at + 1); });
  root.addEventListener('click', function (e) { var b = e.target.closest('.mk-replay'); if (b) draw(b.closest('.mk-panel')); });
  allb.addEventListener('click', function () {
    var on = root.classList.toggle('mk-all');
    allb.textContent = on ? 'One mark at a time' : 'All the marks on one page';
    if (!on) show(at, true);
  });
  function fromHash() { var k = panels.findIndex(function (p) { return '#' + p.id === location.hash; }); if (k >= 0) show(k, true); return k >= 0; }
  window.addEventListener('hashchange', fromHash);
  if (!fromHash()) show(0, true);
})();</script>"""


def section(X, mark_id):
    """The tabs and their panels, from the legend. X carries KEY (name, what, word, mark) and the drawing tools."""
    LW = X["LW"]
    names = [k[0] for k in X["KEY"]]
    assert set(names) == set(WHY), sorted(set(names) ^ set(WHY))
    tabs, panels = [], []
    for i, (name, what, word, mark) in enumerate(X["KEY"]):
        line, why = WHY[name]
        assert len(re.sub(r"<[^>]+>", "", line).split()) <= 12, line
        pid = mark_id(name)
        svg = LW.svg_one_mark(word, mark, F=34.0, label=f"{word}, with only its {name.lower()} drawn")
        extra = X["bv_switch"] if mark == "bv" else X["ov_switch"] if mark == "schwa" else ""
        tabs.append(f'<button type="button" role="tab" aria-controls="{pid}" aria-selected="{"true" if i == 0 else "false"}">{html.escape(name)}</button>')
        panels.append(f'<figure class="mk-panel mark" id="{pid}" role="tabpanel" aria-label="{html.escape(name)}">'
                      f'<div class="mk-stage"><div class="mw">{svg}</div><button type="button" class="mk-replay">Draw it again</button></div>'
                      f'<div class="mk-text"><h3>{html.escape(name)}</h3><p class="mk-line">{line}</p>'
                      f'<h4 class="t-only">What it is</h4><p class="t-only">{what}.</p>'
                      f'<h4 class="t-only">Why it is drawn</h4><p class="t-only">{why}</p>{extra}</div></figure>')
    return (f'<div class="mk"><div class="mk-tabs" role="tablist" aria-label="The marks">{"".join(tabs)}</div>'
            f'<div class="mk-panels">{"".join(panels)}</div>'
            f'<div class="mk-nav"><button type="button" class="mk-prev">Back</button><button type="button" class="mk-next">Next mark</button>'
            f'<span class="mk-count"></span><button type="button" class="mk-allbtn">All the marks on one page</button></div></div>{JS}')
