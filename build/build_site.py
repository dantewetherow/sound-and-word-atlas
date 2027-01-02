"""Build Sounds and Words, Assembled (Sounds and Words, Assembled from 12 to 18 November 2026, and the Sound and Word Atlas before that; version 1: the path and its steps) from the manual's route data.

usage: python3 build_site.py <route.json> <out dir> [--standalone]
The path.json comes from the manual (see ../README.md). Words are drawn with legomorphic_words.py and the
codes the deck tools already use, plus site_codes.py for route words that had none.
--standalone writes the home page as a full document, for a web host such as GitHub Pages. Without it the home
page has no doctype or head, because claude.ai adds those when it publishes the page as an artifact."""
import sys, json, re, html, pathlib, shutil
HERE = pathlib.Path(__file__).resolve().parent
import hashlib
import pointer   # the board pointer (27 November 2026)
# site.css by its contents (24 November 2026): a new stylesheet gets a new address, so a browser holding the old one
# fetches it at once instead of pairing a new page with old styles until its cache runs out.
CSS_V = hashlib.sha1((HERE / "site.css").read_bytes()).hexdigest()[:10]
sys.path.insert(0, str(HERE))
STANDALONE = "--standalone" in sys.argv[3:]
import legomorphic_words as LW
from known_codes import all_codes
import site_codes as SC
import deck_slide                                            # slides of the first presentation, lifted onto lesson pages (28 December 2026)
import start_here                                            # Start here and the route bar (23 December 2026)
import doors
import lesson
GYM_STEPS = json.loads((pathlib.Path(__file__).resolve().parent / "data" / "gym.json").read_text(encoding="utf-8"))["STEPS"]   # the steps with a gym

route = json.load(open(sys.argv[1], encoding="utf-8"))
route["steps"] = lesson.steps()           # the steps live in lessons/, one file each
OUT = pathlib.Path(sys.argv[2]); (OUT / "steps").mkdir(parents=True, exist_ok=True)
codes, _ = all_codes()
for w, c in SC.SITE_CODES.items(): codes.setdefault(w, c)
codes.update(SC.SITE_RULED)                                   # rulings that change a word the deck tools still mark the old way
import heart_words                                           # heart words the site hadn't marked (13 November 2026)
for w, c in heart_words.CODES.items(): codes.setdefault(w, c)
import apart                                                  # pairs spelled apart (13 November 2026)
for w, c in apart.CODES.items(): codes.setdefault(w, c)
import ablaut                                                 # write, wrote, written and the other ablaut sets (13 November 2026)
for w, c in ablaut.CODES.items(): codes.setdefault(w, c)
import fv                                                     # from f to v: knife, knives and every other one (28 November 2026)
for w, c in fv.CODES.items(): codes.setdefault(w, c)
codes.update(fv.RULED)                                        # leaves and wolves: the seam where their sums put it
import contractions                                           # contractions, drawn with the red apostrophe (13 November 2026)
for w, c in contractions.CODES.items(): codes.setdefault(w, c)
import word_sum_codes as WSC                                  # the grade 3 word sum cards' markings, for Words and Parts
for _, _, items in WSC.SECTIONS:
    for item in items: codes.setdefault(item[1], item[2])
MORE = lesson.more()
# More words on the step pages (19 November 2026): extra examples of each step's pattern, using only what the path has taught
# by that step. Their marks come from the site's own codes where it has them; the rest (more_codes.json) were marked by rule
# or by hand and checked against the step they sit on.
for w, c in json.loads((pathlib.Path(__file__).resolve().parent / "data" / "more_codes.json").read_text(encoding="utf-8")).items(): codes.setdefault(w, c)
# The *per- word study's family (19 November 2026): experiment, experience and their kin, marked after very and here.
for w, c in json.loads((pathlib.Path(__file__).resolve().parent / "data" / "family_codes.json").read_text(encoding="utf-8")).items(): codes.setdefault(w, c)
# Words on the steps marked by rule (30 November 2026): a More word or a contrast with no code of its own takes its
# rule-made code (auto_codes.json), so it draws on the step page, and is labelled as marked by rule there, in the
# drill and in its walk.
_auto = json.loads((pathlib.Path(__file__).resolve().parent / "data" / "auto_codes.json").read_text(encoding="utf-8"))
_onsteps = {w for m in MORE.values() for w in m["words"] + [x for g in m["pairs"] for x in g]}
for _s in route["steps"]:
    _onsteps |= {w.strip() for g in (_s.get("contrast_md") or "").replace("*", "").split(",") for w in g.split("/") if w.strip()}
RULE = {w for w in _onsteps if w not in codes and w in _auto}
for w in RULE: codes[w] = _auto[w]
LW.W.clear(); LW.W.update(codes)
STEPS = route["steps"]; N = len(STEPS)
BUILT = "12 November 2026"
# The fonts come from the site itself (fonts/fonts.css, copied from build/fonts), so a page asks nothing of anyone but
# its host. Until 8 November 2026 they came from Google Fonts.
def FONTS(up=""): return f'<link rel="stylesheet" href="{up}fonts/fonts.css">'

def md(s):
    """The manual's inline markdown (italics for cited words) to HTML."""
    s = html.escape(s.replace("**", ""), quote=False)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)

def plain(s): return re.sub(r"\*", "", s)

def sets_of(words_md):
    """The step's words in the runs the manual writes between semicolons, each with its label where the manual gives
    one (step 28: "long: *tiger, paper, music, open*; short: ..."), and in each run the groups (be/bed is a pair)."""
    main = words_md.replace("**", "").split("; contrast")[0].replace("*", "")
    out = []
    for run in main.split(";"):
        m = re.match(r"\s*([^*:]+):\s*(.*)$", run, re.S)
        label, run = (m.group(1), m.group(2)) if m else ("", run)
        groups = []
        for item in run.split(","):
            for part in item.split("→"):
                g = [w.strip() for w in part.split("/") if w.strip()]
                if g: groups.append(g)
        if groups: out.append((label, groups))
    return out

def contrasts_of(s):
    """The step's contrasts as groups: go/do is a pair, bone/done/gone a three."""
    out = []
    for item in (s.get("contrast_md") or "").replace("*", "").split(","):
        g = [w.strip() for w in item.split("/") if w.strip()]
        if g: out.append(g)
    return out

def clusters(words):
    """Words in clusters that share a spelling (28 November 2026, at Dante's request: examples clustered or in
    contrast, not loose): first by a shared ending (cave, wave, save; cake, lake; the -ly words), then by a shared
    beginning (game, gate; un-, re-), each cluster in the order the words came. A shared spelling that takes in more
    than ten words is the step's own pattern (every -le word at step 32), so those are split by a longer one.
    Whatever is left goes last, together."""
    left, out = list(words), []
    def take(key):
        groups = {}
        for w in left: groups.setdefault(key(w), []).append(w)
        for k, g in sorted(groups.items(), key=lambda kv: -len(kv[1])):
            if k and 1 < len(g) <= 10:
                out.append(g)
                for w in g: left.remove(w)
    for n in (2, 3, 4): take(lambda w: w.lower()[-n:] if len(w) > n else None)
    for n in (2, 3): take(lambda w: w.lower()[:n] if len(w) > n else None)
    out.sort(key=lambda g: words.index(g[0]))
    if left: out.append(left)
    return out

def groups_of(words_md):
    """The step's words, kept in the groups the manual writes them in (be/bed is a pair)."""
    return [g for _, groups in sets_of(words_md) for g in groups]

def with_code(word, code):
    """Put a word's code in place for one drawing, and afterwards leave LW.W as it was (no stray empty code behind)."""
    had, old = word in LW.W, LW.W.get(word)
    LW.W[word] = code
    return lambda: LW.W.__setitem__(word, old) if had else LW.W.pop(word, None)

def svg_of(word, F, code=None, label=None):
    undo = with_code(word, code) if code else None
    try:
        svg, _, _ = LW.svg_strip([word], F=F, cls=False, label=label or f"{word}, marked")
    finally:
        if undo: undo()
    return svg

def coloured(word, code=None):
    """A word with its letters in their colours, as the orientation map shows them."""
    if word in SC.UNMARKED or (word not in LW.W and not code): return f'<span class="cw">{html.escape(word)}</span>'
    undo = with_code(word, code) if code else None
    try: letters = LW.parse(word)["letters"]
    finally:
        if undo: undo()
    cls = {"vowel": "v", "team": "g", "consonant": ""}
    return '<span class="cw">' + "".join(f'<span class="{cls[l["type"]]}">{html.escape(l["ch"])}</span>' if cls[l["type"]] else html.escape(l["ch"]) for l in letters) + "</span>"

def sample_cell(w, k, F=30):
    """A sample word under an affix on a step (3 December 2026): only the affix is marked, so it stands out from a plain
    base. The word can still be tapped and walked whole."""
    bare = k.strip("-")
    span = (0, len(bare) - 1) if k.endswith("-") and w.startswith(bare) else (len(w) - len(bare), len(w) - 1) if k.startswith("-") and w.endswith(bare) else None
    if span: LW.FOCUS[w] = span
    try: pic = svg_of(w, F, label=f"{w}, with {k} marked")
    finally: LW.FOCUS.pop(w, None)
    return (f'<figure class="word" data-walk="{doors.word_id(w)}" data-w="{html.escape(w)}" tabindex="0" role="button" '
            f'aria-label="Walk the word {html.escape(w)}">{pic}</figure>')


def word_cells(group, F, seen=None):
    """The figures for a group of words. With seen (the page's words so far), a word's first figure on the page gets
    an id, so a search can land on it (doors.word_id)."""
    cells = []
    for w in dict.fromkeys(group):         # once each: a word with two readings (live/live) draws both itself
        tag = ""
        if seen is not None and w not in seen:
            seen.add(w); tag = f' id="{doors.word_id(w)}"'
        # data-walk: tap the word to walk it in a pop-up (popwalk.py, 28 November 2026); data-form picks a variant's drawing
        wk = lambda k=0: f' data-walk="{doors.word_id(w)}" data-w="{html.escape(w)}"{f" data-form={k}" if k else ""} tabindex="0" role="button"'
        if w in SC.VARIANTS:
            for k, (code, gloss) in enumerate(SC.VARIANTS[w]):
                cells.append(f'<figure class="word"{tag if k == 0 else ""}{wk(k)} aria-label="Walk the word {html.escape(w)}, as in {html.escape(gloss)}">{svg_of(w, F, code, f"{w}, as in {gloss}, marked")}<figcaption>{html.escape(gloss)}</figcaption></figure>')
        elif w in SC.UNMARKED or w not in LW.W:
            cells.append(f'<figure class="word unmarked"{tag}><span class="plain" style="font-size:{F:.0f}px">{html.escape(w)}</span>'
                         f'<figcaption>(under construction)</figcaption></figure>')
        elif w in RULE:                    # marked by rule, not yet checked: said so under the word, for teachers
            cells.append(f'<figure class="word rule"{tag}{wk()} aria-label="Walk the word {html.escape(w)}, marked by rule">{svg_of(w, F)}<figcaption class="t-only">marked by rule</figcaption></figure>')
        else:
            cells.append(f'<figure class="word"{tag}{wk()} aria-label="Walk the word {html.escape(w)}">{svg_of(w, F)}</figure>')
    return cells

def page(title, body, depth, desc):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{html.escape(desc)}">
<title>{html.escape(html.unescape(title))}</title>
<link rel="icon" href="{up}favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<script>try {{ const t = localStorage.getItem('theme'); if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t; }} catch (e) {{}}</script>
{doors.VIEW_HEAD}
{FONTS(up)}
<link rel="stylesheet" href="{up}site.css?v={CSS_V}">
</head>
<body>
{body}
{THEME_JS}
{doors.VIEW_JS}
{pointer.SCRIPT}
{doors.MENU_JS}
{start_here.ROUTE_JS}
{doors.PIN_JS}
{doors.SEARCH_JS}
</body>
</html>
"""

# Bright and night. The page follows the device until a reader picks one; the pick is kept in this browser, and picking
# what the device already shows goes back to following the device. The script in the head sets the pick before the
# page paints, so it never flashes the other colours. Without script the switch stays hidden and the device decides.
THEME_JS = """<script>(() => {
  const root = document.documentElement, dark = matchMedia('(prefers-color-scheme: dark)'), sw = document.querySelector('.theme');
  if (!sw) return;
  const now = () => root.dataset.theme || (dark.matches ? 'dark' : 'light');
  const show = () => sw.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.pick === now())));
  sw.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const pick = b.dataset.pick, device = dark.matches ? 'dark' : 'light';
    try { if (pick === device) { delete root.dataset.theme; localStorage.removeItem('theme'); }
          else { root.dataset.theme = pick; localStorage.setItem('theme', pick); } }
    catch (err) { root.dataset.theme = pick; }
    show();
  });
  if (dark.addEventListener) dark.addEventListener('change', show);
  sw.hidden = false; show();
})();</script>"""
# Gno, the mascot, beside the site's name in the header (characters.py), in the site's colours so he follows bright and
# night. The brand link names the site, so the drawing is hidden from screen readers. He is the browser tab's icon too
# (logo.py, build/logo.svg). Note sat here from 7 to 10 November 2026, and Go's marks were the tab's icon.
import about_pages, characters
LOGO = characters.lifted(LW, "gno", px_height=54, weight=1.7)

THEME_SWITCH = ('<div class="theme" role="group" aria-label="Page colours" hidden>'
                '<button type="button" data-pick="light">Bright</button><button type="button" data-pick="dark">Night</button></div>')

def header(depth, home=False):
    """The brand, then search, the site map link and the two switches, then the doors (doors.py). The page's
    breadcrumb goes where <!--crumbs--> is, inside the header, once every page is written (doors.finish). Scrolled past,
    the header pins to the top in a compact form (doors.PIN_JS); head-hold keeps its place so the page doesn't jump."""
    up = "../" * depth
    search, smap, view, menu, door_nav = doors.header_parts(up)
    return (f'<div class="head-hold"><header class="site{" is-home" if home else ""}"><div class="wrap"><div class="masthead"><a class="brand" href="{up}index.html"><span class="logo">{LOGO}</span><span class="name"><small>Legomorphic Notation</small><span class="nm">Sounds and Words, Assembled</span></span></a>'
            f'<div class="tools">{search}{smap}{view}{THEME_SWITCH}{pointer.BUTTON}{menu}</div></div>{door_nav}<!--crumbs--></div></header></div><!--after-head-->')

def footer(depth):
    up = "../" * depth
    return ('<footer class="site"><div class="wrap"><p>Page references are to Edward Carney, <i>A Survey of English Spelling</i> '
            '(Routledge, 1994). Updated ' + BUILT + '.</p>'
            '<p>&copy; 2026 Dante Wetherow, B.Ed., M.Ed. Shared under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>. '
            f'<a href="{up}credits.html">Credits and copyright</a> &middot; <a href="{up}sitemap.html">Site map</a></p></div></footer>')

def fname(n): return f"{n:02d}.html"

def uc(text):
    """What's still being built, and what comes next, in the site's one form for it: (Under construction: ...). The
    text is HTML, starting in lower case."""
    return f'<p class="uc">(Under construction: {text})</p>'

# The manual's open items (route["open"]) as the step pages show them: what is still being decided on that step, and
# what comes next. Each item is found by its first words, and it must name the same steps it is shown on, so a new or
# changed item in the manual stops the build until its notes here are written.
UC_OPEN = {
 "Teams with two sounds": {
  20: "decided 21 November 2026 for *oo*: the *oo* of *book* takes a small *ʊ* over it, and the *oo* of *moon* takes "
      "none. Still open: the other teams with two sounds, such as *ow* at step 22.",
  22: "*ow* joins the teams with two sounds here, as in *now* and *snow*. The *oo* of *book* now takes *ʊ* (ruled 21 "
      "November 2026); whether *ow* takes a mark to tell its two sounds apart is still open. Next: decide, then redraw "
      "the words that change."},
 "Step 17 could move up": {
  17: "this step may move up to follow step 13. Its words turn up in reading from the start. Every unit it uses is in "
      "place by step 13, where the seam lets *does* be built as *do* + *es*. Next: decide where it sits in the path.",
  13: "step 17, a vowel that borrows a sound, may move up to follow this step. Every unit it uses is in place by "
      "here. Next: decide where it sits in the path."},
 "The pointer pill": {
  35: "the pointer pill is a proposed mark, not a settled one. Next: decide whether it joins the legend."},
}
for item in route["open"]:
    key = next((k for k in UC_OPEN if item.startswith(k)), None)
    assert key, f"an open item in the manual has no under-construction note on the site yet: {item[:70]}"
    named = {int(x) for x in re.findall(r"\b(?:step|steps)\s+(\d+)", item, re.I)} | {int(x) for x in re.findall(r"\band\s+(\d+)\)", item)}
    assert named == set(UC_OPEN[key]), (key, sorted(named))

SQUEEZED = {            # step: (first word, second word, squeezed word, what was left out, a further remark)
    1: [("it", "is", "it&rsquo;s", "the i was", "")],
    2: [("I", "am", "I&rsquo;m", "the a was", "")],
    4: [("is", "not", "isn&rsquo;t", "the o was", "")],
    6: [("can", "not", "can&rsquo;t", "an n and the o were", ""), ("will", "not", "won&rsquo;t", "the o was", " The vowel of <i>will</i> changes as well, so this one is learned whole.")],
    12: [("we", "are", "we&rsquo;re", "the a was", "")],
    17: [("do", "not", "don&rsquo;t", "the o was", "")],
}

def open_items_for(n):
    return [UC_OPEN[k][n] for k in UC_OPEN if n in UC_OPEN[k] and any(i.startswith(k) for i in route["open"])]

DRAFT_FROM = 16                         # the steps from 16 on were added as a first draft on 15 October 2026 (16 to 32 then; 40 steps since 1 December, 47 since the reorder of 3 December)
DRAFT_NOTE = f"steps {DRAFT_FROM} to {N} are a first draft. Next: a second look at their order and their words."

def new_marks(m):
    """The step's new marks. The manual writes an undecided one as "open: ..." or "proposed: ...", and the step's
    under-construction note says what's being decided."""
    if m.lower() == "none": return "None: the step uses marks already met."
    if re.match(r"(open|proposed):", m, re.I): return "None settled yet."
    return md(m)

# ------------------------------------------------------------------ step pages
import popwalk, path
_SPELL = []
def SPELL_STEPS():
    """The steps the spelling drill has words for: those with a spelling list of their own."""
    if not _SPELL:
        import doors, spell_drill
        _SPELL.append({d["n"] for d in spell_drill.data()})
    return _SPELL[0]
import lists as _lists
for i, s in enumerate(STEPS):
    n = s["n"]; band = s["band"]
    prev_s = STEPS[i - 1] if i else None; next_s = STEPS[i + 1] if i + 1 < N else None
    cells, seen = [], set()
    for label, groups in sets_of(s["words_md"]):
        if label: cells.append(f'<p class="set-label">{html.escape(label.capitalize())}</p>')
        for g in groups:
            inner = word_cells(g, 58, seen)
            cells.append(f'<div class="group{" pair" if len(inner) > 1 else ""}">' + "".join(inner) + "</div>")
    cut = [len(cells)]                       # where the step's own words end, then its contrasts, then its more words
    # The contrasts, drawn: each pair side by side, so the one difference shows (since 10 November 2026).
    cons = contrasts_of(s)
    if cons:
        cells.append('<p class="set-label">Contrast</p>')
        for g in cons:
            cells.append('<div class="group pair">' + "".join(word_cells(g, 58)) + "</div>")
    cut.append(len(cells))
    # More words: the step's pattern in more words, contrasts first, side by side; then singles (since 19 November 2026).
    more = MORE.get(str(n))
    if more:
        own = {w for _, groups in sets_of(s["words_md"]) for g in groups for w in g}
        cells.append('<p class="set-label" id="more">More words</p>')
        cells.append(f'<p class="set-why t-only">More words with this step&rsquo;s pattern, using only what the path has taught so far. Contrasts first: read across each pair for the one difference. <a href="../word-drill.html#step-{n}">Drill this step</a>.</p>')
        for g in more["pairs"]:
            cells.append('<div class="group pair">' + "".join(word_cells(g, 58)) + "</div>")
        singles = [w for w in more["words"] if w not in own]
        for cl in clusters(singles):         # clustered by a shared ending or beginning (28 November 2026), not left loose
            cells.append('<div class="group more">' + "".join(word_cells(cl, 58, seen)) + "</div>")
    cut.append(len(cells))
    # The affixes and roots placed at this step (the manual's "Parts on the steps"): each marked as the step's words are,
    # with its meaning, and a link to every word that has it.
    if s.get("parts"):
        import parts as PT, roots as RT
        cells.append('<p class="set-label" id="parts">Affixes and roots</p>')
        figs = []
        for k in s["parts"]:
            mean = RT.ROOT_PARTS.get(k) or PT.MEANS.get(k) or RT.PARTS.get(k) or ""
            mean = re.split(r"[:;]", re.sub(r"<[^>]+>", "", html.unescape(mean)))[0].strip()
            inside = SC.PART_WORD.get(k)
            if inside: mean += f", in {inside}"
            eg = [w for w in SC.PART_SAMPLES.get(k, []) if w in LW.W and w not in SC.UNMARKED]      # sample words, base a word alone
            egs = f'<div class="parteg">{"".join(sample_cell(w, k) for w in eg)}</div>' if eg else ""
            figs.append(f'<div class="partcol"><figure class="word partfig">{svg_of(inside or k.strip("-"), 58, SC.PART_CODES[k], f"{k}, marked")}'
                        f'<figcaption><a href="../parts.html#{PT.pid(k)}"><b>{html.escape(k)}</b></a>{" " + html.escape(mean) if mean else ""}</figcaption></figure>{egs}</div>')
        cells.append('<div class="group partset">' + "".join(figs) + "</div>")
        cells.append(f'<p class="set-why t-only">{md(s["parts_why"])} Each is marked as it&rsquo;s said on its own; inside a word many are said weakly. In the small words only the part is marked. The base is left plain; it is a word alone, or close to one.</p>')
    notes = []
    marks = s["marks"].strip()
    notes.append(f'<div class="note"><h2>New marks</h2><p>{new_marks(marks)}</p></div>')
    # The move: what a learner tries when the marks alone don't settle a word (the manual's "Moves and research").
    if s.get("move"):
        notes.append(f'<div class="note"><h2>The move</h2><p>{md(s["move"])}</p></div>')
    k = s["kernel_md"].strip()
    notes.append(f'<div class="note"><h2>Kernel words</h2><p>{md(k) if k.lower() != "none" else "None at this step."}</p></div>')
    # Squeezed words where both their words are taught, with step 34 still gathering them (Dante, 21 December 2026, on
    # "together at step 34, or spread out?": "Can we do both?").
    if n in SQUEEZED:
        bits = []
        for w1, w2, sq, out, extra in SQUEEZED[n]:
            bits.append(f"<i>{w1}</i> and <i>{w2}</i> are both taught by this step, so <i>{sq}</i> can be met here: {w1} + {w2}, with an apostrophe where {out} left out.{extra}")
        notes.append('<div class="note"><h2>Squeezed words</h2><p>' + " ".join(bits) +
                     ' <a href="34.html">Step 34</a> gathers the squeezed words and names the apostrophe as a mark.</p></div>')
    notes.append(f'<div class="note"><h2>Carney (1994)</h2><p>{md(s.get("carney", ""))}</p></div>')
    if s.get("research"):
        notes.append(f'<div class="note"><h2>Research</h2><p>{md(s["research"])} '
                     f'<a href="../credits.html#research">The full references</a>.</p></div>')
    # a spelling list whose home is this step (its first link), since 12 November 2026
    import lists as _lists
    homes = [L for L in _lists.LISTS if L.get("links") and L["links"][0][1] in (f"steps/{n}.html", f"steps/{n:02d}.html")]
    if homes:
        notes.append('<div class="note"><h2>Spelling list</h2><p>' + "<br>".join(
            f'<a href="../lists/{L["slug"]}.html">{L["title"]}</a>' for L in homes) + '</p></div>')
    import apart as _apart                                   # pairs spelled apart that this step can handle (13 November 2026)
    pairs = _apart.by_step().get(n, [])
    if pairs:
        notes.append('<div class="note"><h2>Spelled apart</h2><p>' + ", ".join(f'<a href="../lists/apart.html#{pid}">{label}</a>' for pid, label in pairs) + '</p></div>')
    if n == 9:                                               # where silent e came from (13 November 2026)
        notes.append('<div class="note"><h2>Where silent e came from</h2><p>In Middle English, <i>make</i> was said in two syllables, <i>ma-ke</i>, and <i>note</i> as <i>no-te</i>. '
                     'The final e was silent by about 1400 to 1450, and the vowel before it had grown long. Minkova and Lefkowitz (2020) argue the vowel lengthened to make up for the lost syllable.</p>'
                     '<p>Writers then read that e as a sign of a long vowel and added it to words that never had a second syllable. <i>Wife</i> was <i>w&imacr;f</i>, with a long vowel and no e; later spellings add the e (Middle English Dictionary, <i>w&imacr;f</i>).</p>'
                     '<p>The full account, with sources, is the article <a href="../silent-e.html">Silent e</a>. For learners, the word study <a href="../studies/hope.html">Hop, hope</a>.</p></div>')
    if str(n) in GYM_STEPS and "gym.html" not in doors.UNLISTED:   # the step's gym (17 November 2026; unlisted from 18 November)
        notes.append(f'<div class="note"><h2>Gymnasium</h2><p><a href="../gym.html?step={n}">Practise this step in the gym</a>: build sentences from its words on a balance, a round at a time, tipping claims into questions.</p></div>')
    if n == 34:                                              # the contractions page (13 November 2026)
        notes.append('<div class="note"><h2>More contractions</h2><p><a href="../contractions.html">Squeezed into oblivion</a>: twenty-four contractions, each an apostrophe catastrophe: a vowel squeezed out and an apostrophe in its place.</p></div>')
    for text in open_items_for(n):
        notes.append(f'<div class="note uc">{uc(md(text))}</div>')
    unmarked = sorted({SC.UNMARKED[w] for g in groups_of(s["words_md"]) for w in g if w in SC.UNMARKED})
    um = uc("the words in plain letters aren't marked here yet. " + " ".join(f"{md(why)} Next: {md(nxt)}" for why, nxt in unmarked)) if unmarked else ""
    draft = uc(DRAFT_NOTE) if n >= DRAFT_FROM else ""
    pn = '<nav class="pn" aria-label="Steps">'
    pn += (f'<a class="prev" href="{fname(prev_s["n"])}"><span>Step {prev_s["n"]}</span><b class="t-only">{md(prev_s["title"])}</b></a>' if prev_s else '<span></span>')
    pn += (f'<a class="next" href="{fname(next_s["n"])}"><span>Step {next_s["n"]}</span><b class="t-only">{md(next_s["title"])}</b></a>' if next_s else '<span></span>')
    pn += "</nav>"
    # A step whose lesson file has a path (from Step 1, 1 January 2027) is drawn as a lesson: the stones on top, and the
    # step's words cut into the tools the stones show (its contrast pairs, its own words, its more words). The parts and
    # the notes are the teacher's map under the guide. Without a path the page is as it was.
    has_path = bool(lesson._file(n).get("path"))
    if has_path:
        import lesson_path
        def tool(name, part, label):
            inner = "".join(x for x in part if 'class="set-label"' not in x)
            return f'<section class="lp-tool" data-lp-tool="{name}" aria-label="{label}"><div class="wrap"><div class="words">{inner}</div></div></section>' if inner else ""
        plate = (lesson_path.strip(*lesson.path_args(n)) + tool("pair", cells[cut[0]:cut[1]], "The contrast pairs, marked") +
                 tool("words", cells[:cut[0]], "The step's words, marked") + tool("more", cells[cut[1]:cut[2]], "More words, marked") +
                 f'<section class="lp-tool t-only" data-lp-tool="notes" aria-label="Notes for the teacher"><div class="wrap"><div class="plate">'
                 f'<section class="words" aria-label="Affixes and roots at this step">{"".join(cells[cut[2]:])}{um}</section>'
                 f'<aside class="notes">{"".join(notes)}</aside></div></div></section>')
    else:
        plate = f"""<div class="plate">
<section class="words" aria-label="The step's words, marked">
{''.join(cells)}
{um}
</section>
<aside class="notes t-only">
{''.join(notes)}
</aside>
</div>"""
    body = f"""{header(1)}
<main class="wrap{' step-lp' if has_path else ''}">
<div class="step-head">
<p class="eyebrow t-only"><a href="../progressions.html#band-{re.sub(r'[^a-z]+', '-', band.lower()).strip('-')}">{html.escape(band)}</a> · Step {n} of {N}</p>
<h1 class="t-only">{md(s['title'])}</h1>
<h1 class="s-only s-step">Step {n}</h1>
{draft}
<p class="board t-only"><a href="?view=board">Open this step on the board</a>: the words big, without the notes. Tap any word to walk it, a mark at a time.</p>
<p class="step-drill"><a href="../word-drill.html#step-{n}">Drill this step</a> <span class="t-only">its words and contrasts, one at a time</span>{(' &middot; <a href="../spelling-drill.html#step-' + str(n) + '">Spell this step</a> <span class="t-only">hear each word, then spell it</span>') if n in SPELL_STEPS() else ""}</p>
{path.step_row(n)}
</div>
{plate}
{deck_slide.for_step(n)}
{pn}
</main>
{popwalk.DIALOG}
{footer(1)}
{popwalk.SCRIPT}{lesson_path.JS if has_path else ''}"""
    t = f"Step {n}: {plain(s['title'])}"
    (OUT / "steps" / fname(n)).write_text(page(t, body, 1, f"{t}: a step on the path, a lesson in reading and spelling."), encoding="utf-8")

# ------------------------------------------------------------------ home page (the artifact's own page: no doctype, the host adds it)
def tile(s):
    words = []
    for g in groups_of(s["words_md"]):
        for w in g:
            if w in SC.VARIANTS:
                words.append(coloured(w, SC.VARIANTS[w][0][0]))
            else:
                words.append(coloured(w))
    seen, uniq = set(), []
    for w in words:
        if w not in seen: seen.add(w); uniq.append(w)
    return (f'<a class="tile" href="steps/{fname(s["n"])}"><span class="num">{s["n"]}</span>'
            f'<span class="t">{md(s["title"])}</span><span class="w">{" ".join(uniq)}</span></a>')

bands_html = []
for b in route["bands"]:
    ss = [x for x in STEPS if x["n"] in b["steps"]]
    slug = re.sub(r"[^a-z]+", "-", b["name"].lower()).strip("-")
    draft = '<span class="badge">Under construction</span>' if min(b["steps"]) >= DRAFT_FROM else ""
    bands_html.append(f'<section class="band" id="band-{slug}"><div class="band-label"><h3>{html.escape(b["name"])}</h3>'
                      f'<p>Steps {min(b["steps"])} to {max(b["steps"])}</p>{draft}</div>'
                      f'<div class="tiles">{"".join(tile(x) for x in ss)}</div></section>')

KEY = [("Sound circle", "One circle under each sound: red for a vowel sound, black for a consonant, green for <em>sh</em>, <em>th</em>, <em>ch</em> and the <em>sh</em> of <em>-tion</em>", "this", "circle"),
       ("Syllable swoop", "One swoop under each syllable", "happy", "swoop"),
       ("Short mark", "A cup over a vowel that keeps its short sound", "get", "short"),
       ("Long mark", "A bar over a vowel that spells its name", "go", "long"),
       ("Bond bar", "A bar under letters that work as one unit, most of them spelling one sound. It is black for consonant units and doubled letters, boxed or not. It is green for <em>sh</em>, <em>th</em>, <em>ch</em> and the <em>ti</em> of <em>-tion</em>, and red for vowel units. The letters keep their own colours. <em>Qu</em> is the consonant unit with two sounds. The bar ties the <em>q</em> to the <em>u</em> it always comes with, and a circle under each letter counts the <em>k</em> and the <em>w</em>", "teaching", "bond"),
       ("R-controlled unit", "A red bar under a vowel and its <em>r</em>, with the vowel red, the <em>r</em> black and one circle", "car", "r"),
       ("Block box", "A box around the vowel protector at work: a pair or cluster with a vowel after it, which it stops from reaching back. A pair keeps its bond bar when the box comes; a cluster has none", "hopping", "box"),
       ("Cone of silence", "A dotted ring around a silent letter: the <em>e</em> of <em>have</em>. It also rings a consonant said aloud in another form of its word: the <em>g</em> of <em>sign</em> (<em>signal</em>). Other silent consonants join their unit: the <em>kn</em> of <em>knife</em>. &ldquo;All letters are &lsquo;silent&rsquo;, but some are more silent than others&rdquo; (Carney 1994: 40). The <em>g</em> of <em>sign</em> is said in <em>signal</em>", "have", "cone"),
       ("Schwa", "A small ə over a vowel said weakly, one for the whole unit: the <em>a</em> of <em>about</em>, the <em>ou</em> of <em>famous</em>. The symbol is Johann Andreas Schmeller&rsquo;s, from his work on Bavarian speech in the 1820s", "about", "schwa"),
    ("Borrowed sound", "A vowel spelling another vowel&rsquo;s sound has that sound written small over it. Examples: <em>u</em> over the <em>o</em> of <em>come</em>, <em>ah</em> over the <em>a</em> of <em>want</em>, <em>ee</em> over the <em>y</em> of <em>happy</em>. The vowel sound of <em>put</em>, <em>pull</em> and <em>could</em> is written <em>&#650;</em>, the International Phonetic Alphabet&rsquo;s letter for it. The <em>oo</em> of <em>book</em> has the same sound and is left unmarked, and the sound of <em>soon</em> has its own mark, the wave. After Romalda Spalding&rsquo;s marking (1957), which numbers a letter&rsquo;s sounds over it", "come", "says"),
    ("Wave", "A wavy line for the vowel sound of <em>soon</em>. Under a vowel team that spells the sound, the wave takes the place of the straight bond bar: <em>soon</em>, <em>blue</em>, <em>new</em>, <em>shoe</em>, <em>soup</em>. Over a single letter that spells it, one wave sits above: the <em>o</em> of <em>to</em>, <em>do</em> and <em>who</em>. A team with a <em>y</em> sound first keeps the straight bar: <em>few</em>, <em>cue</em>. The <em>oo</em> of <em>book</em> has the straight bar and no other mark", "soon", "wave"),
    ("Vowel vault", "An arc to a vowel from the letter that makes it long. That letter is a silent <em>e</em>, a <em>y</em>, a vowel in a dropped <em>e</em>&rsquo;s place, or an <em>i</em> before a vowel", "make", "vault"),
       ("Nice-nudge", "A small arc under the letters from <em>e</em>, <em>i</em> or <em>y</em> to the <em>c</em> or <em>g</em> it softens", "nice", "nudge"),
       ("Blocked vault", "A half-arc that ends in a red X where a box stops the vault", "getting", "bv"),
       ("Morpheme seam", "A dotted line between morphemes", "going", "seam")]
# Each mark is drawn alone on one word, under its name: the letters in ink and nothing else but that mark
# (legomorphic_words.svg_one_mark). The step pages show every word with all its marks.
# The blocked vault is accurate and busy: a switch shows or hides it on every word of the site (ruled 21 November 2026).
# The choice is kept in the browser; the drawing above the switch always shows it.
BV_SWITCH = ('<label class="bv-switch"><input type="checkbox" checked> Show blocked vaults on every word</label>')
# The weak and borrowed sounds are hidden for now (23 November 2026): this switch shows them on every word.
OV_SWITCH = ('<p class="ov-note">Not listed on the site for now, while the markings are checked.</p>'
             '<label class="bv-switch ov-switch"><input type="checkbox"> Show weak and borrowed sounds on every word</label>')
def one_mark(word, mark, name):
    return LW.svg_one_mark(word, mark, F=34.0, label=f"{word}, with only its {name.lower()} drawn")
key_html = "".join(f'<figure class="mark" id="{doors.mark_id(name)}"><figcaption><b>{name}</b></figcaption><div class="mw">{one_mark(w, m, name)}</div>'
                   f'<p class="t-only">{what}</p>{BV_SWITCH if m == "bv" else OV_SWITCH if m == "schwa" else ""}</figure>' for name, what, w, m in KEY)

uniq = {w for s in STEPS for g in groups_of(s["words_md"]) for w in g}
n_words = len(uniq) + sum(len(v) - 1 for w, v in SC.VARIANTS.items() if w in uniq)
n_marked = n_words - len([w for w in uniq if w in SC.UNMARKED or (w not in LW.W and w not in SC.VARIANTS)])

home_head = f"""<title>Sounds and Words, Assembled</title>
<meta name="claude:viewport-fit-sides" content="cover">
{FONTS()}
<link rel="stylesheet" href="site.css?v={CSS_V}">
"""
import landing, walk
for w in ("legomorphic", "note", "notate", "notation"): assert w in LW.W, w
ROUTE_LEAD = md(route["intro"].split(" The orientation map")[0])
# The path and the legend moved behind their doors on 8 November 2026 (Progressions and Notations). An old link to
# #route, #band-... or #marks lands on the home page, which sends it on.
OLD_ANCHORS = """<script>(() => { const h = location.hash;
  if (h === '#route' || h.indexOf('#band-') === 0) location.replace('progressions.html' + (h.indexOf('#band-') === 0 ? h : ''));
  else if (h === '#marks') location.replace('notations.html'); })();</script>"""
home_body = f"""{header(0, home=True)}
{OLD_ANCHORS}
<main>
{landing.welcome(LW, json.loads((HERE / "data" / "family_codes.json").read_text(encoding="utf-8"))["legomorphics"])}
{doors.home_map()}
</main>
{footer(0)}"""
# the buttons, in their bands, behind the Welcome button (27 November 2026)
(OUT / "tools.html").write_text(page("Lesson matrix · Sounds and Words, Assembled", f"""{header(0)}
<main>
{landing.tools_body(doors.home_grid(path.matrix(md, doors.CHAPTERS)))}
</main>
{footer(0)}""", 0, "Every tool on the site in bands, from the alphabet and letter teams to word families, word studies and the teachers' shelf."), encoding="utf-8")
if STANDALONE:
    home = page("Sounds and Words, Assembled", home_body, 0,
                "The legomorphic path through English spelling, for teachers: 47 steps, with every word marked in Legomorphic Notation.")
else:
    home = home_head + home_body
(OUT / "index.html").write_text(home, encoding="utf-8")

# The word cards page, written when the card PDFs are in <out>/cards (build_elp_cards.py makes them).
CARD_SETS = [("elp-word-cards-kindergarten.pdf", "Kindergarten", "K", "List 1", 8),
             ("elp-word-cards-grade-1.pdf", "Grade 1", "1", "Lists 2 to 10", 10),
             ("elp-word-cards-grade-2.pdf", "Grade 2", "2", "Lists 11 to 13", 10)]
ELP_FILE = HERE / "data" / "elp_hfw.json"
if ELP_FILE.exists() and all((OUT / "cards" / f).exists() for f, *_ in CARD_SETS):
    ELP = json.loads(ELP_FILE.read_text(encoding="utf-8"))
    tiles = []
    for f, title, grade, lists, per in CARD_SETS:
        n = sum(len(v["words"]) for v in ELP["lists"].values() if v["grade"] == grade)
        kb = round((OUT / "cards" / f).stat().st_size / 1024)
        tiles.append(f'<div><h3>{title}</h3><p>{lists}: {n} cards on {-(-n // per)} sheets, {per} to a page.</p>'
                     f'<p><a href="cards/{f}" download>Download the PDF</a> ({kb} KB)</p></div>')
    sample = (f'<div class="words"><figure class="word"><span class="plain" style="font-size:58px">make</span><figcaption>front</figcaption></figure>'
              f'<figure class="word">{svg_of("make", 58)}<figcaption>back</figcaption></figure></div>')

    # The grade 3 word sum cards (build_word_sum_cards.py), shown when their PDF is there too.
    WS_FILE = "word-sum-cards-grade-3.pdf"
    ws_html = ""
    if (OUT / "cards" / WS_FILE).exists():
        import word_sum_codes as WS
        groups = []
        for short, title, rows in WS.SECTIONS:
            groups.append((title, len(rows)))
            if short == "Prefixes": groups.append(("Pairs that aren't word sums", len(WS.PAIRS)))
        sheet, ranges = 1, []
        for title, n in groups:
            k = -(-n // 10)
            ranges.append(f'<li>{"Sheets" if k > 1 else "Sheet"} {sheet}{f"&ndash;{sheet + k - 1}" if k > 1 else ""}: {html.escape(title[0].lower() + title[1:])} ({n} cards)</li>')
            sheet += k
        n_cards = sum(n for _, n in groups)
        kb = round((OUT / "cards" / WS_FILE).stat().st_size / 1024)
        ws_sample = (f'<div class="words"><figure class="word"><span class="plain" style="font-size:58px">making</span><figcaption>front</figcaption></figure>'
                     f'<figure class="word"><span style="font-size:15px;color:var(--soft)">make + ing &rarr; making</span>{svg_of("making", 58)}<figcaption>back</figcaption></figure></div>')
        ws_html = f"""
<section class="about" id="word-sums" aria-labelledby="ws-h"><div class="wrap">
<h2 id="ws-h">Grade 3 word sums</h2>
<p class="sub">An extension for learners who have finished the ELP lists: {n_cards} cards built on the list words. The front has the whole word. The back has its word sum, such as make + ing &rarr; making, and the word coded with a seam at each join. Each group starts on a new sheet, so you can print just the rule you're teaching.</p>
<p><a href="cards/{WS_FILE}" download>Download the PDF</a> ({kb} KB, {sheet - 1} sheets, 10 to a page)</p>
<ul class="sub">{''.join(ranges)}</ul>
{ws_sample}
</div></section>"""
    # The Dolch sight word cards (build_dolch_cards.py), shown when all five PDFs are there.
    DOLCH = json.loads((HERE / "data" / "dolch.json").read_text(encoding="utf-8"))
    elp_words = {w for v in ELP["lists"].values() for w in v["words"]}
    dolch_sets = [(f'dolch-word-cards-{l["key"]}.pdf', l) for l in DOLCH["levels"]] \
               + [("dolch-word-cards-nouns.pdf", {"name": "Nouns", "words": DOLCH["nouns"]})]   # his 95 nouns, since 8 November 2026
    dolch_html = ""
    if all((OUT / "cards" / f).exists() for f, _ in dolch_sets):
        dtiles = []
        for f, l in dolch_sets:
            n, on = len(l["words"]), sum(w in elp_words for w in l["words"])
            kb = round((OUT / "cards" / f).stat().st_size / 1024)
            dtiles.append(f'<div><h3>{html.escape(l["name"])}</h3><p>{n} cards on {-(-n // 10)} sheets, {on} of them on the ELP lists.</p>'
                          f'<p><a href="cards/{f}" download>Download the PDF</a> ({kb} KB)</p></div>')
        n_d, n_n = sum(len(l["words"]) for l in DOLCH["levels"]), len(DOLCH["nouns"])
        dolch_html = f"""
<section class="about" id="dolch" aria-labelledby="dolch-h"><div class="wrap">
<h2 id="dolch-h">Dolch sight words</h2>
<p class="sub">All {n_d} of E. W. Dolch&rsquo;s sight words (1936), one set for each of his levels, and a sixth set for his {n_n} nouns, 10 to a page. Each card&rsquo;s tag names its level, and the ELP list that teaches the word if one does. You can set aside the cards a class has already met. <a href="word-lists.html">Where the ELP words come from</a> shows how the two lists line up.</p>
<div class="cols">{''.join(dtiles)}</div>
</div></section>"""
    # The gym's word cards (build_gym_word_cards.py): every word the gymnasium uses, a set for each step (17 November 2026).
    gym_html = ""
    gym_files = [(n, OUT / "cards" / f"gym-word-cards-step-{n}.pdf") for n in GYM_STEPS]
    if all(f.exists() for _, f in gym_files) and "gym.html" not in doors.UNLISTED:
        gtiles = []
        for n, f in gym_files:
            kb = round(f.stat().st_size / 1024)
            gtiles.append(f'<div><h3>Step {n}</h3><p>{html.escape(GYM_STEPS[n]["name"])}.</p><p><a href="cards/{f.name}" download>Download the PDF</a> ({kb} KB)</p></div>')
        gym_html = f"""
<section class="about" id="gym" aria-labelledby="gym-h"><div class="wrap">
<h2 id="gym-h">The gymnasium</h2>
<p class="sub">Every word the <a href="gym.html">gymnasium</a> uses, eight to a page, in a set for each step. A word is in the set for the step whose gym first uses it, so the sets add up with no repeats, and each card&rsquo;s tag names the round and the job the word first does there. Print in colour, or in greyscale for learners to colour the marks themselves.</p>
<div class="cols">{''.join(gtiles)}</div>
</div></section>"""
    cards_body = f"""{header(0)}
<main>
<section class="hero"><div class="wrap">
<p class="eyebrow">Downloads</p>
<h1>Word cards</h1>
<p class="lead">Printable cards with the plain word on the front and the coded word on the back. They have the high-frequency words from the Early Literacy Profile (Central Okanagan) lists, and all of Dolch&rsquo;s sight words. There are also word sums for learners who have finished the ELP lists.</p>
</div></section>
<section class="about" id="elp" aria-labelledby="elp-h"><div class="wrap">
<h2 id="elp-h">Early Literacy Profile (Central Okanagan) high-frequency words</h2>
<div class="cols">{''.join(tiles)}</div>
{sample}
</div></section>{dolch_html}{gym_html}{ws_html}
<section class="about" aria-label="Notes"><div class="wrap"><div class="cols">
<div><h3>Printing</h3><p>Print in colour and double-sided, flipping on the long edge, so each back lands behind its front. Print one sheet first and hold it up to a window to check that the backs line up, then cut on the grey lines. Spaces left over on a sheet are blank cards to write on.</p></div>
<div><h3>The coding</h3><p>The coded side shows the word in the notation, and <a href="notations.html">The marks</a> page says what each mark means.</p>{uc("a few markings are still being settled, most of the word sums and a few of the Dolch words among them. Next: settle them, then update the cards that change.")}</div>
<div><h3>Where the words come from</h3><p>The Early Literacy Profile (ELP) Assessment &amp; Instructional Guide, Central Okanagan Public Schools (2025), pp. 16&ndash;17. The guide doesn't name a source for its lists. It says they were aligned with a phonics scope and sequence, keeping one word for each pattern. All but three of its 148 words are E. W. Dolch&rsquo;s (1936), as <a href="word-lists.html">Word lists</a> shows. These cards aren't an SD23 publication. The district's own <a href="https://assessment.sd23.bc.ca/elp">ELP page</a> is the place for the assessment itself.</p></div>
<div><h3>Word sums</h3><p>Word sums and word matrices come from Melvyn Ramsden's Real Spelling, and Peter Bowers brought them into classrooms as structured word inquiry. The base words come from the ELP lists and E. W. Dolch's grade 3 list (Dolch, 1936).</p></div>
</div></div></section>
</main>
{footer(0)}"""
    (OUT / "cards.html").write_text(page("Word cards · Sounds and Words, Assembled", cards_body, 0,
                                         "Printable high-frequency word cards from the Early Literacy Profile (Central Okanagan) lists, plain on the front and coded on the back."), encoding="utf-8")
    print("wrote cards.html |", ", ".join(t for _, t, *_ in CARD_SETS))

from dolch_codes import DOLCH_CODES
import word_lists
for w, c in DOLCH_CODES.items(): LW.W.setdefault(w, c)
word_lists.write(OUT, page, header, footer, coloured, LW)

import sessions
sessions.write(OUT, page, header, footer)

about_pages.write(OUT, page, header, footer, svg_of, LW)

import definitions
definitions.write(OUT, page, header, footer, svg_of, KEY, LW)

(OUT / "fonts").mkdir(exist_ok=True)                           # the fonts, served from the site
for f in (HERE / "fonts").iterdir():
    shutil.copy(f, OUT / "fonts" / f.name)

# Every family page goes on the site map (3 December 2026): 13 of 28 were missing, because the list in doors.py was kept by hand.
import roots as _roots_for_map
for _R in _roots_for_map.ROOTS:
    if not any(_p[0] == f"roots/{_R['slug']}.html" for _p in doors.PAGES):
        doors.PAGES.append((f"roots/{_R['slug']}.html", "parts", html.unescape(_R["title"]), html.unescape(_R["desc"])))
# 22 December 2026: every family page is listed by its meaning and spellings, the ones named by hand in doors.PAGES too
_fam_title = {f"roots/{_R['slug']}.html": html.unescape(_R["title"]) for _R in _roots_for_map.ROOTS}
doors.PAGES[:] = [((_p[0], _p[1], _fam_title[_p[0]]) + tuple(_p[3:])) if _p[0] in _fam_title else _p for _p in doors.PAGES]
PAGES = doors.tree(STEPS, plain)
DOLCH_ALL = json.loads((HERE / "data" / "dolch.json").read_text(encoding="utf-8"))
ELP_ALL = json.loads((HERE / "data" / "elp_hfw.json").read_text(encoding="utf-8"))
list_words = {w for v in ELP_ALL["lists"].values() for w in v["words"]} | {w for l in DOLCH_ALL["levels"] for w in l["words"]} | set(DOLCH_ALL.get("nouns", []))
X = dict(uc=uc, md=md, plain=plain, route_lead=ROUTE_LEAD, bands_html="".join(bands_html), key_html=key_html, bv_switch=BV_SWITCH, ov_switch=OV_SWITCH, svg_of=svg_of, LW=LW,
         draft_note=f"steps {DRAFT_FROM} to {N} are a first draft, and a few words show in plain letters until their marking is settled. Next: a second look at their order and their words.",
         morph=landing.MORPH, STEPS=STEPS, pages=PAGES, groups_of=groups_of, KEY=KEY, terms=definitions.terms(KEY), list_words=list_words,
         elp=ELP_ALL, dolch=DOLCH_ALL, SC=SC, with_code=with_code)
X["step_parts"] = {}
X["auto_codes"] = json.loads((HERE / "data" / "auto_codes.json").read_text(encoding="utf-8"))   # marked by rule: the walk and search only
X["rule_steps"] = RULE
for s in STEPS:
    for k in s.get("parts", []): X["step_parts"].setdefault(k, []).append(s["n"])
doors.write(OUT, page, header, footer, X)
n_search = doors.write_search(OUT, X)

if (HERE / "site.css").exists():
    shutil.copy(HERE / "site.css", OUT / "site.css")
shutil.copy(HERE / "logo.svg", OUT / "favicon.svg")          # the tab icon: the logo's own colour rules, light or dark
for icon in ("favicon-32.png", "apple-touch-icon.png"):      # for browsers that can't use an SVG icon
    shutil.copy(HERE / icon, OUT / icon)
n_crumbs = doors.finish(OUT, PAGES)
import topic_links, studies as _studies_for_strip, matrix as _matrix_for_strip   # one strip of links per word topic (21 December 2026)
n_strips = topic_links.apply(OUT, _roots_for_map.ROOTS, _studies_for_strip.STUDIES, _matrix_for_strip.card_sets())
print("topic strips |", n_strips, "pages")
print("wrote", OUT, "| words", n_words, "marked", n_marked, "| search records", n_search, "| pages with breadcrumbs", n_crumbs)
import gloss_check                                            # the gloss rules (20 November 2026): stops the build on a broken gloss
gloss_check.run(OUT)
import mark_check                                             # the marking rules (20 November 2026): every code against them
_hand_bad, _ = mark_check.run(OUT)
if _hand_bad: raise SystemExit("mark check failed (mark_check.py has the rules):\n  " + "\n  ".join(f"{w}: {'; '.join(v)}" for w, v in _hand_bad.items()))
import style_check                                            # the prose style check (22 November 2026): flags for review, site-wide
style_check.run(OUT)
import parts_split                                            # the Parts dictionary's entries load when opened (21 December 2026); last, so the checks above read the whole page
parts_split.split(OUT)
