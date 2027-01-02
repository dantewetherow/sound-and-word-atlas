"""A lesson path on top of a family page: one screen to a stone, with a teacher's script (24 December 2026).

Dante: "let's take the single page tab paths and build the stepping stones through the site and reduce the scroll at
every step. Let's integrate the lessons, the presentations, the families, the spelling tests catalogued in the matrix
and put a careful guide on top that encourages a structured process to take a learner, a group or a class through with
practice, spelling, reading, writing, copying, extending."
His answers the same day: build Flow first; the path sits on top of the long page, which stays as "the whole family on
one page"; four stones (meet and read; take apart and build; spell and copy; write, extend, check); the guide is
written for the teacher.

The order of the stones is ours, taken from two findings on spelling-review.html: teaching that shows, practises
together and hands over did far better than a tool handed over (Gillespie and Graham 2014), and gains sit on the
words taught, so the last stone checks words that were not practised (Petersen-Brown and Kromminga 2024). No study
has tested this path. Every script line and every learner sentence here is ours, written by hand, and is unreviewed
until Dante reads it.

A family gets a path by carrying R["lesson"] in roots.py:
  read    the base words met and read at stone 1
  sums    words taken apart with the teacher at stone 2
  build   (sum, word) pairs learners build alone at stone 2; the word is under a tap
  list    the slug of the family's spelling list (step_lists.py), dictated at stone 3; its check is stone 4
  copy    model sentences to copy at stone 3
  frames  sentence frames for the learner's own sentences at stone 4
  check   (word, sentence) pairs for the check, the same as in checks.py, shown under a tap
"""
import html, re


def _sum(parts):
    return " + ".join(p.strip("-") for p in parts)


def block(R, X, cluster_words):
    L = R["lesson"]
    sums = {w: parts for c, w, parts, *_ in cluster_words(R) if parts}
    for w in L["read"] + L["sums"] + [w for w, _ in L["check"]]:
        assert w in sums, (R["slug"], w)
    for s in L["copy"] + L["frames"]:
        assert len(re.sub(r"<[^>]+>", "", s).split()) <= 12, s
    practised = set(L["read"]) | set(L["sums"]) | {w for _, w in L["build"]}
    assert not practised & {w for w, _ in L["check"]}, "a check word was practised"
    svg = X["svg_of"]
    def drawn(words, size):
        return '<div class="words rrow lp-words">' + "".join(
            f'<figure class="word">{svg(w, size, label=f"{w}, marked")}</figure>' for w in words) + "</div>"
    teach = []                    # what is under each stone for the teacher: its script, and any teacher's link or check
    def script(key, show, together, alone, more=""):
        teach.append(f'<div class="lp-tblock" data-for="lp-{key}"><div class="lp-script"><h4>Show</h4><p>{show}</p><h4>Together</h4><p>{together}</p>'
                     f'<h4>On their own</h4><p>{alone}</p></div>{more}</div>')
        return ""
    name = R["name"]
    lst, chk = f'../lists/{L["list"]}.html', f'../lists/{L["list"]}-check.html'
    guide = f"""<div class="lp-guide">
<h3>A lesson on the {html.escape(name.lower())} family, in four stones</h3>
<p>This path is for a teacher with one learner, a group or a class. Each stone is one screen and one short sitting. The four stones are: meet and read the words; take them apart and build them; spell and copy; then write, extend and check.</p>
<p>Every stone runs the same way. You show first, then the learners work with you, then they work on their own. With one learner, the learner says each answer and you write it where both can see. With a group, each learner takes a word in turn. With a class, learners answer together and then each writes alone.</p>
<p>The last stone is a check on words from the family that were not practised. That check is the test of whether the lesson worked, because a learner who can only spell the practised words has learned a list.</p>
<p>A learner who cannot yet read the base words should work on the <a href="../steps/01.html">steps</a> first. Switch the header to Board to hide these notes on the classroom screen.</p>
</div>"""
    research = """<details class="lp-research"><summary>Research and reasons</summary><div class="lp-guide">
<p>The reasons for this order are on the page <a href="../spelling-review.html">Spelling and morphology: what the reviews found</a>. No study has tested this path, and the order is ours.</p></div></details>"""
    s1 = f"""<h3>Meet and read</h3>
{drawn(L["read"], 62)}
{script("read", "Say that these words all come from one old word that meant to flow. Read each word aloud and run a finger under it. Tap a word to walk through its marks one at a time.",
        "Read the row with the learners, word by word, then out of order as you point.",
        "Each learner reads the row alone. Note any word that is missed and start the next sitting with it.")}"""
    rows = "".join(f'<li><span class="lp-sum">{_sum(sums[w])}</span><span class="lp-arrow" aria-hidden="true">&rarr;</span>{svg(w, 40, label=f"{w}, marked")}</li>' for w in L["sums"])
    alone = "".join(f'<details class="lp-try"><summary>{s}</summary><p>{w}</p></details>' for s, w in L["build"])
    s2 = f"""<h3>Take apart and build</h3>
<ul class="lp-sums">{rows}</ul>
<p class="lp-label">Build these. Tap one to see the word.</p>
<div class="lp-tries">{alone}</div>
{script("build", "Take the first word. Say the whole word, then say which part is the base and which part was added, and write the sum.",
        "For each word that follows, learners say the base and the added part while you write the sum. Ask what the base means and whether its spelling changed.",
        "Learners write the three sums under the list as whole words, then tap to check. The flow for this family, with every word in it, is in the whole family below.")}"""
    copy = "".join(f'<p class="lp-sent">{s}</p>' for s in L["copy"])
    s3 = f"""<h3>Spell and copy</h3>
<p class="lp-label">Copy these.</p>
{copy}
{script("spell", "Open the spelling list on your own screen or print it, so that learners do not see the words. Dictate the first word, say its sentence, and spell it aloud by its parts as you write it.",
        "Dictate each word and its sentence. Learners write the word, then you show it. Where a word is wrong, give the correct spelling and point to one thing in it, such as the two letters that spell one sound.",
        "Learners copy the two sentences on this screen. Copying is for the look of the whole word in a sentence, so they copy from the screen and check letter by letter.",
        f'<p class="lp-links"><a class="btn" href="{lst}">The spelling list, to dictate and print</a></p>')}"""
    frames = "".join(f'<p class="lp-sent">{s}</p>' for s in L["frames"])
    checks = "".join(f"<li><b>{w}</b> {s}</li>" for w, s in L["check"])
    s4 = f"""<h3>Write, extend, check</h3>
<p class="lp-label">Finish these with your own words.</p>
{frames}
{script("check", "Read the first frame aloud and finish it with your own words. Write your sentence where learners can see it.",
        "Learners suggest endings for the second frame. Then ask for other words that could be built on a base from this family, and test each one: is it a word, and what does it mean?",
        "Learners write one sentence of their own for each frame. Then give the check: dictate each word and its sentence, with nothing on the screen. Count the words spelled right and keep the number with your own records.",
        f'<details class="lp-try lp-check"><summary>The check: words that were not practised</summary><ol>{checks}</ol><p><a href="{chk}">The check as a page to print</a></p></details>')}"""
    stones = [("read", "1 Meet and read", s1), ("build", "2 Take apart and build", s2),
              ("spell", "3 Spell and copy", s3), ("check", "4 Write, extend, check", s4)]
    tabs = "".join(f'<button type="button" role="tab" aria-controls="lp-{k}" aria-selected="{"true" if i == 0 else "false"}">{t}</button>' for i, (k, t, _) in enumerate(stones))
    panels = "".join(f'<section class="lp-panel" id="lp-{k}" role="tabpanel" aria-label="{t}">{h}</section>' for k, t, h in stones)
    return (f'<section class="about lp-sec" aria-label="The lesson"><div class="wrap"><div class="lp"><div class="lp-tabs" role="tablist" aria-label="The lesson, stone by stone">{tabs}</div>'
            f'<div class="lp-panels">{panels}</div>'
            f'<div class="lp-nav"><button type="button" class="lp-prev">Back</button><button type="button" class="lp-next">Next</button>'
            f'<span class="lp-count"></span><button type="button" class="lp-allbtn" aria-expanded="false" aria-controls="lp-whole">The whole family on one page</button></div></div></div></section>'
            f'<section class="about lp-teach t-only" id="lp-guide" aria-label="For the teacher"><div class="wrap"><p class="lp-for">For the teacher: how to teach this stone</p>{"".join(teach)}{guide}{research}</div></section>')



def strip(guide, stones, label, guide_tools="", research=""):
    """A path over a page that is one tool (the alphabet board): stones, each a learner line and a script, and a guide.
    stones: (key, tab, title, learner line, show, together, on their own, extra html, tools). The tools are sections of
    the page marked data-lp-tool="name"; a stone names the ones it uses, and only those show under it (27 December 2026,
    Dante: "shift the alphabet page into a series of stones so the vowel scale and the lmnop pileup are illustrated on
    separate pages"). A stone that names none leaves every tool hidden. Without scripts the whole page shows.

    The top of a stone is for the learner and what is under its tool is for the teacher (27 December 2026, Dante: "Can we
    have the guide not as a stone but as details below with the board/details toggle? This will allow everything at the
    top of each stone to be student facing and everything below to be teacher facing ... and then we can have a research
    toggle below the guide"). So the tabs are the stones only. Under the tool, in Details and never in Board view, come
    the stone's script, then the guide, then the research behind the guide, closed until it is opened, then the page
    section named by guide_tools (the teacher's map). The script on the page moves that block under the tools.

    A stone may also carry demonstrations ("demos" in the lesson file: each a title, a Show, Together, On their own
    script and the tool it uses). They were stones until 1 January 2027. Dante, 31 December 2026: Step 0 "goes at cross
    purposes for teacher learning and student learning"; the three stones made from slides of the teacher presentation
    (L, M, N, O, P; Open and closed; Sounds in a line) were the cause, and he agreed to take them off the learner path
    ("That's good"). A demonstration shows under its stone's script, in Details only, and the script on the page moves
    its tool there."""
    for k, tab, title, line, *_ in stones:
        assert len(re.sub(r"<[^>]+>", "", line).split()) <= 12, line
    def dem(demos):
        return f' data-demos="{" ".join(d["tool"] for d in demos)}"' if demos else ""
    def panel(k, tab, title, line, show, together, alone, extra="", tools="", demos=""):
        return f'<section class="lp-panel" id="lp-{k}" role="tabpanel" aria-label="{tab}" data-tools="{tools}"{dem(demos)}><h3>{title}</h3><p class="lp-sent">{line}</p>{extra}</section>'
    def script(k, tab, title, line, show, together, alone, extra="", tools="", demos=""):
        own = f'<div class="lp-script lp-tblock" data-for="lp-{k}"><h4>Show</h4><p>{show}</p><h4>Together</h4><p>{together}</p><h4>On their own</h4><p>{alone}</p></div>'
        return own + "".join(
            f'<div class="lp-demo lp-tblock" data-for="lp-{k}" data-demo="{d["tool"]}"><p class="lp-for">A demonstration to go with this stone: {d["title"]}</p>'
            f'<div class="lp-script"><h4>Show</h4><p>{d["show"]}</p><h4>Together</h4><p>{d["together"]}</p><h4>On their own</h4><p>{d["alone"]}</p></div></div>'
            for d in demos or [])
    tabs = "".join(f'<button type="button" role="tab" aria-controls="lp-{st[0]}" aria-selected="{"true" if i == 0 else "false"}">{st[1]}</button>' for i, st in enumerate(stones))
    more = f'<details class="lp-research"><summary>Research and reasons</summary><div class="lp-guide">{research}</div></details>' if research else ""
    teach = (f'<section class="about lp-teach t-only" id="lp-guide" data-guide-tools="{guide_tools}" aria-label="For the teacher"><div class="wrap">'
             f'<p class="lp-for">For the teacher: how to teach this stone</p>{"".join(script(*st) for st in stones)}'
             f'<div class="lp-guide">{guide}</div>{more}</div></section>')
    return (f'<section class="about lp-sec" aria-label="{label}"><div class="wrap"><div class="lp lp-strip"><div class="lp-tabs" role="tablist" aria-label="{label}">{tabs}</div>'
            f'<div class="lp-panels">{"".join(panel(*st) for st in stones)}</div>'
            f'<div class="lp-nav"><button type="button" class="lp-prev">Back</button><button type="button" class="lp-next">Next</button>'
            f'<span class="lp-count"></span></div></div></div></section>{teach}')     # the page adds lesson_path.JS after its tools


JS = """<script>(function(){
  var root = document.querySelector('.lp'), whole = document.getElementById('lp-whole'); if (!root) return;
  var panels = [].slice.call(root.querySelectorAll('.lp-panel')), tabs = [].slice.call(root.querySelectorAll('.lp-tabs button'));
  var tools = [].slice.call(document.querySelectorAll('[data-lp-tool]'));
  var teach = document.querySelector('.lp-teach'), scripts = teach ? [].slice.call(teach.querySelectorAll('[data-for]')) : [], gtools = teach ? (teach.getAttribute('data-guide-tools') || '').split(' ') : [];
  var hasGuide = panels.length && panels[0].id === 'lp-guide';     // a family's path still has its guide as the first tab
  var demos = teach ? [].slice.call(teach.querySelectorAll('[data-demo]')) : [], dtools = demos.map(function (d) { return d.getAttribute('data-demo'); });
  var ltools = tools.filter(function (el) { return dtools.indexOf(el.getAttribute('data-lp-tool')) < 0; });      // the tools the learner's stones use
  if (teach && ltools.length) { var last = ltools[ltools.length - 1]; last.parentNode.insertBefore(teach, last.nextSibling);      // the teacher's part goes under the tools,
    tools.forEach(function (el) { if (gtools.indexOf(el.getAttribute('data-lp-tool')) >= 0) teach.parentNode.insertBefore(el, teach.nextSibling); }); }   // and the teacher's map under that
  demos.forEach(function (d) { tools.forEach(function (el) { if (el.getAttribute('data-lp-tool') === d.getAttribute('data-demo')) d.appendChild(el); }); });   // a demonstration's tool sits under its script, in the teacher's part
  var count = root.querySelector('.lp-count'), prev = root.querySelector('.lp-prev'), next = root.querySelector('.lp-next'), allb = root.querySelector('.lp-allbtn'), at = 0;
  root.classList.add('lp-js'); if (tools.length) document.documentElement.classList.add('lp-on');
  function open(on) { if (!whole) return; whole.hidden = !on; allb.setAttribute('aria-expanded', on ? 'true' : 'false'); allb.textContent = on ? 'Hide the whole family' : 'The whole family on one page'; }
  function show(i, quiet) {
    at = Math.max(0, Math.min(panels.length - 1, i));
    panels.forEach(function (p, k) { p.hidden = k !== at; });
    tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === at ? 'true' : 'false'); t.tabIndex = k === at ? 0 : -1; });
    count.textContent = hasGuide ? (at ? 'Stone ' + at + ' of ' + (panels.length - 1) : '') : 'Stone ' + (at + 1) + ' of ' + panels.length;
    scripts.forEach(function (s) { s.hidden = s.getAttribute('data-for') !== panels[at].id; });
    prev.disabled = at === 0; next.disabled = at === panels.length - 1;
    document.documentElement.setAttribute('data-lp-stone', panels[at].id.slice(3));
    if (tools.length) { var want = (panels[at].getAttribute('data-tools') || '').split(' ');
      tools.forEach(function (el) { var n = el.getAttribute('data-lp-tool'); el.hidden = want.indexOf(n) < 0 && gtools.indexOf(n) < 0 && dtools.indexOf(n) < 0; });
      window.dispatchEvent(new Event('resize')); }
    if (!quiet && history.replaceState) history.replaceState(null, '', '#' + panels[at].id);
    if (!quiet) root.scrollIntoView({block: 'start'});
  }
  tabs.forEach(function (t, k) {
    t.addEventListener('click', function () { show(k); });
    t.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { show(at + (e.key === 'ArrowRight' ? 1 : -1)); tabs[at].focus(); e.preventDefault(); } });
  });
  prev.addEventListener('click', function () { show(at - 1); });
  next.addEventListener('click', function () { show(at + 1); });
  if (allb) allb.addEventListener('click', function () { var on = whole.hidden; open(on); if (on) whole.scrollIntoView({block: 'start'}); });
  function fromHash() {                    // a stone by its address; a word or a section in the whole family opens that part
    var h = location.hash, k = panels.findIndex(function (p) { return '#' + p.id === h; });
    if (k >= 0) { show(k, true); return true; }
    if (h === '#lp-guide' && teach) { show(0, true); teach.scrollIntoView({block: 'start'}); return true; }
    var el = h.length > 1 && document.getElementById(decodeURIComponent(h.slice(1)));
    if (el && whole && whole.contains(el)) { open(true); el.scrollIntoView({block: 'start'}); }
    var tool = el && el.closest && el.closest('[data-lp-tool]');          // an address inside a tool opens the first stone that uses it
    if (tool && gtools.indexOf(tool.getAttribute('data-lp-tool')) >= 0) { show(0, true); el.scrollIntoView({block: 'start'}); return true; }
    if (tool) { var name = tool.getAttribute('data-lp-tool'), j = panels.findIndex(function (p) { return ((p.getAttribute('data-tools') || '') + ' ' + (p.getAttribute('data-demos') || '')).split(' ').indexOf(name) >= 0; });
      if (j >= 0) { show(j, true); return true; } }
    return false;
  }
  open(false);
  window.addEventListener('hashchange', fromHash);
  if (!fromHash()) show(0, true);
})();</script>"""

CSS = """
/* A lesson path on top of a family page (24 December 2026) */
.lp { scroll-margin-top: 66px; }
.lp-tabs { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 10px; }
.lp-tabs button { font: inherit; font-size: 0.95rem; padding: 7px 14px; min-height: 40px; border: 1px solid var(--line); border-radius: 999px; background: var(--card); color: var(--ink); cursor: pointer; }
.lp-tabs button[aria-selected="true"] { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.lp-panel { border: 1px solid var(--line); border-radius: 12px; background: var(--card); padding: 16px 20px; }
.lp-panel h3 { margin: 0 0 8px; font-size: 1.4rem; }
.lp-guide p { max-width: 72ch; margin: 0 0 0.7em; }
.lp-words { justify-content: center; gap: 10px 26px; margin: 6px 0 10px; }
.lp-sums { list-style: none; margin: 0 0 8px; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 4px 24px; }
.lp-sums li { display: flex; align-items: center; gap: 10px; }
.lp-sum { font-size: 1.25rem; min-width: 7.2em; }
.lp-arrow { color: var(--soft); }
.lp-label { margin: 8px 0 4px; color: var(--soft); font-size: 0.95rem; }
.lp-tries { display: flex; flex-wrap: wrap; gap: 8px; }
.lp-try { border: 1px solid var(--line); border-radius: 10px; padding: 6px 12px; background: var(--paper); }
.lp-try summary { cursor: pointer; font-size: 1.15rem; }
.lp-try p { margin: 4px 0 2px; font-size: 1.15rem; color: var(--verb); }
.lp-check ol { margin: 6px 0; padding-left: 1.3em; }
.lp-sent { font-size: 1.6rem; line-height: 1.35; margin: 2px 0 8px; }
.lp-links { margin: 8px 0; }
.lp-script { margin-top: 12px; padding-top: 10px; border-top: 1px solid var(--line); display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0 20px; }
.lp-script h4 { grid-row: 1; margin: 0 0 4px; font-size: 0.82rem; letter-spacing: 0.04em; text-transform: uppercase; color: var(--soft); font-weight: 500; }
.lp-script p { grid-row: 2; margin: 0; font-size: 0.95rem; line-height: 1.45; }
.lp-nav { display: none; align-items: center; gap: 10px; margin-top: 10px; flex-wrap: wrap; }
.lp-js .lp-nav { display: flex; }
.lp-nav button { font: inherit; padding: 9px 18px; min-height: 44px; border: 1px solid var(--line); border-radius: 999px; background: var(--card); color: var(--ink); cursor: pointer; }
.lp-nav .lp-next { background: var(--verb); border-color: var(--verb); color: #fff; font-weight: 600; }
.lp-nav button[disabled] { opacity: 0.4; cursor: default; }
.lp-count { color: var(--soft); }
.lp-allbtn { margin-left: auto; }
.lp-sec .wrap { padding-block: 8px 18px; }
.lp-strip .lp-panel { padding: 12px 18px; }
.lp-strip .lp-sent { margin: 0 0 4px; }
.lp-next-links { display: flex; flex-wrap: wrap; gap: 8px; margin: 6px 0 2px; }
/* a page whose tools sit under the stones (the alphabet, 27 December 2026): one tool to a stone, the picture first */
main:has(.lp-strip) .hero .wrap { padding-block: 10px 2px; }
main:has(.lp-strip) .hero h1 { margin: 0; font-size: clamp(1.7rem, 3.6vw, 2.3rem); }
main:has(.lp-strip) .hero .lead, main:has(.lp-strip) .hero .sub { display: none; }
.lp-on [data-lp-tool] > .wrap { padding-block: 0 18px; display: flex; flex-direction: column; }
.lp-on .lp-sec .wrap { padding-block: 6px 6px; }
.lp-on [data-lp-tool]:not([data-lp-tool="why"]) > .wrap > h2 { display: none; }
.lp-on [data-lp-tool] > .wrap > .sub { order: 9; margin-top: 12px; }
.lp-on [data-lp-tool] > .wrap > .lead { display: none; }      /* the stone above carries the learner's line */
.lp-on [data-lp-tool] > .wrap > .lead.t-only { display: block; order: 8; font-size: 1rem; color: var(--soft); margin-top: 10px; }
html[data-view="student"].lp-on [data-lp-tool] > .wrap > .lead.t-only { display: none; }
.lp-circles { justify-content: center; gap: 18px 64px; margin: 10px 0; }
.lp-on [data-lp-tool] > .wrap > button { align-self: flex-start; }
/* the alphabet board under a stone: seven rows, tightened so the board sits on one classroom screen */
.lp-on .lt-board { gap: 4px; }
.lp-on .lt-box { height: 50px; }
.lp-on .lt-dot { width: 20px; height: 20px; }
.lp-on .lt { gap: 2px; }
.lp-on .lt-tools { margin-bottom: 6px; }
/* the note about the graph paper belongs to the one stone that writes on it (27 December 2026, Dante: the note was on all three
   stones that carry the alphabet) */
.lp-on:not([data-lp-stone="write"]) .gp-note { display: none; }
.lp-on[data-lp-stone="name"] .gp, .lp-on[data-lp-stone="sound"] .gp { display: none; }   /* at every width: the paper is on the writing stone only */
/* under the tool, for the teacher: the stone's script, the guide, and the research behind it (27 December 2026) */
.lp-teach { padding-top: 0; }
.lp-teach .lp-for { margin: 0 0 6px; font-size: 0.82rem; letter-spacing: 0.04em; text-transform: uppercase; color: var(--soft); }
.lp-teach .lp-script { margin: 0 0 18px; padding: 12px 16px; border: 1px solid var(--line); border-radius: 12px; background: var(--card); }
.lp-teach [data-for][hidden] { display: none; }
.lp-teach .lp-tblock { margin: 0 0 18px; }
.lp-teach .lp-tblock > .lp-script { margin: 0 0 10px; }
.lp-teach .lp-demo { padding-top: 14px; border-top: 1px solid var(--line); }
/* a step page drawn as a lesson (from Step 1, 1 January 2027): its sections sit inside the page's one column */
main.step-lp .wrap { padding-inline: 0; max-width: none; }
main.step-lp .step-head { padding-block: 14px 0; gap: 4px; }
main.step-lp .lp-tool > .wrap { padding-block: 0 18px; }
main.step-lp .lp-tool .words { justify-content: center; }
main.step-lp .lp-teach, main.step-lp .lp-sec { padding-inline: 0; }
.lp-teach .lp-demo > [data-lp-tool] { padding: 0; }
.lp-teach .lp-demo > [data-lp-tool] > .wrap { padding-inline: 0; max-width: none; }
.lp-teach .lp-guide h3 { margin: 0 0 8px; font-size: 1.15rem; }
.lp-research { margin: 6px 0 0; max-width: 72ch; }
.lp-research summary { cursor: pointer; padding: 8px 0; min-height: 40px; color: var(--ink); font-weight: 500; }
.lp-research .lp-guide { padding: 4px 0 8px; }
/* naming and sounding the letters need no graph paper, so the stone has the alphabet to itself. The seven units read left to
   right, one after another with a gap between them, and wrap to the next line like print (28 December 2026, Dante: "In the
   alphabet that does not have the grid can we put them in a left to right reading with the gaps as we've made them rather than
   a top down reading in two columns? The top down reading is good for the page with the grid."). On the writing stone, beside
   the graph paper, the units stay one under another. */
.lp-on[data-lp-stone="name"] .lt-stage { grid-template-columns: 1fr; }
.lp-on[data-lp-stone="name"] .lt-board { display: flex; flex-wrap: wrap; align-items: flex-start; gap: 12px 44px; }
.lp-on[data-lp-stone="name"] .lt-row { flex-wrap: nowrap; }
@media (min-width: 761px) { .lp-on[data-lp-stone="name"] .lt-box { height: 56px; } }
@media (max-width: 760px) { .lp-on[data-lp-stone="name"] .lt-board { gap: 8px 18px; } }
.lp-strip .lp-script p { font-size: 0.9rem; line-height: 1.4; }
main.root-page:has(.lp) .hero .wrap { padding-block: 10px 2px; gap: 2px; }
main.root-page:has(.lp) .hero h1 { margin: 0; font-size: clamp(1.7rem, 3.6vw, 2.3rem); }
html[data-view="student"] .lp-tabs { display: none; }
html[data-view="student"] .lp-sent { font-size: 2.2rem; }
@media (max-width: 760px) { .lp-script { grid-template-columns: 1fr; } .lp-script h4, .lp-script p { grid-row: auto; } .lp-script p { margin-bottom: 8px; } .lp-allbtn { margin-left: 0; } .lp-sent { font-size: 1.3rem; } }
"""
