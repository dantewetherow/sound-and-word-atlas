"""The site's layers, its tree, breadcrumbs, search and the Teacher/Student view.

Since 10 November 2026 the atlas has three layers and a shelf, so a teacher holds three things in mind, not eight:
Steps (the path, in order, with the marks), Words (look up a word: its walk and its sum) and Parts (prefixes,
suffixes, roots and joins, each with its words; parts.py). Everything a teacher prints, presents or checks is on the
For teachers shelf. From 8 to 10 November there were eight doors named as one -ion family (Progressions, Notations,
Explorations, Constructions, Derivations, Instructions, Connections, Explanations); their pages keep their addresses
and now sit inside a layer or on the shelf (HEADS). PAGES is the one place that says which page sits where: the
header, the breadcrumbs, the site map and the search's page records all come from it.

The Details/Board switch (named Teacher/Student until 10 November 2026, and still "teacher" and "student" in the
code) shows the same pages two ways, as Bright/Night shows them in two colourings. The site is a teacher's, used with
learners, so the second view is the board: it draws the words big and hides the teacher's notes and the build's under-construction notes. A
link ending ?view=student opens a page that way, and the pick is kept in this browser. Without script, a page shows
the teacher view.

Search runs in the reader's browser over search.json, which the build writes: every word, part, step, mark, term and
page. Nothing typed leaves the device. Without script the box stays hidden, and the header's Site map link stands in."""
import html, json, re

DOORS = [   # slug, name, (unused), in plain words, the short word in student view (None: for teachers only)
    ("progressions", "Steps", "", "Lessons in reading and spelling, in order: the legomorphic path through English spelling. Start here to learn the notation.", "Steps"),
    ("walk", "Words", "", "Look up a word and walk through it: its marks, a move at a time, and its parts.", "Words"),
    ("parts", "Parts dictionary", "", "Prefixes, suffixes, roots and joins, each with every word that has it.", "Parts"),
    ("teachers", "For teachers", "", "To print and present, how the path lines up with programs, and the reasons and sources.", None),
]
DOOR = {d[0]: d for d in DOORS}
# The header's row (17 December 2026, Dante: "the word studies for example are unfindable and the other header labels
# have sprawl"). The row of 5 December had eleven links and an All pages menu that grouped the same pages another way.
# Now the row is seven names, the same on every page, and each opens a short list. Between them the lists hold what
# All pages held, so that menu is gone. The lesson matrix leads the first list (15 December: it had been dropped twice).
# (key, name, teachers only, [(href, name, teachers only)], the folders whose pages light the group)
NAV_GROUPS = [
    # 21 December 2026, Dante's rulings on the map of the site: sentences get a group of their own; Word studies is
    # called Presentations; the two pages that held only links (To print and present, Programs and word lists) give
    # their links to these lists; and every page's title is the label it has here.
    ("lessons", "Lessons", False, [("start.html", "Start here", False), ("tools.html", "Lesson matrix", False), ("progressions.html", "Steps", False),
                                   ("placement.html", "Finding a starting step", False), ("guide.html", "The tools", False)], ("steps/",)),
    ("sounds", "Sounds and letters", False, [("letters.html", "The alphabet", False), ("vowels.html", "Vowels", False),
                                             ("contrasts.html", "Consonant contrasts", False), ("teams.html", "Letter teams", False),
                                             ("notations.html", "The marks", False)], ()),
    ("words", "Words", False, [("walk.html", "Word walk", False), ("lists/index.html", "Spelling lists", True),
                               ("explorations.html", "Collections", False), ("outliers.html", "Outliers", False)], ("lists/",)),
    ("parts", "Parts", False, [("parts.html", "Parts dictionary", False), ("parts.html#flows", "Word flows", False),
                               ("derivations.html", "Word families", False), ("trees.html", "Word trees", False), ("elements.html", "The elements", False)], ("roots/",)),
    ("sentences", "Sentences", False, [("constructions.html", "Constructions", False), ("sentence-drill.html", "Sentence drill", False),
                                       ("beam.html", "The beam", False), ("contractions.html", "Squeezed into oblivion", False)], ()),
    ("shows", "Presentations", False, [("studies.html", "Presentations", False), ("presentations.html", "Teacher presentations", True),
                                       ("tents.html", "Morpheme cards", True), ("cards.html", "Word cards", True)], ("studies/",)),
    ("drills", "Drills", False, [("letter-drill.html", "Letter drill", False), ("word-drill.html", "Word drill", False),
                                 ("spelling-drill.html", "Spelling drill", False), ("tracker.html", "Tracker", False)], ()),
    ("teachers", "For teachers", True, [("word-lists.html", "Early Literacy Profile and Dolch", True), ("ufli.html", "UFLI Foundations", True),
                                        ("explanations.html", "Reasons and sources", True), ("system.html", "How it fits together", True)], ()),
]
DOOR_GROUP = {"progressions": "lessons", "walk": "words", "parts": "parts", "teachers": "teachers"}   # a page in no list lights its door's group


def nav_group(p, d):
    """The header group a page lights: the one that lists it, else the one that owns its folder, else its door's."""
    for k, _, _, items, _ in NAV_GROUPS:
        if any(h == p for h, _, _ in items): return k
    for k, _, _, _, folders in NAV_GROUPS:
        if folders and p.startswith(folders): return k
    return DOOR_GROUP.get(d)

# The pages that were doors until 10 November 2026, and now sit inside a layer or on the teachers' shelf: slug ->
# (heading, in plain words, the heading in student view or None).
HEADS = {
    "progressions": ("Steps", DOORS[0][3], "Steps"),
    "notations": ("The marks", "The marks, and what each one shows.", "Marks"),
    "explorations": ("Collections", "Sets of words that belong together and sit along the path: f to v, write and wrote, this and that, contractions.", "Words"),
    "constructions": ("Sentences", "How sentences are built: actors, operators and actions, and the flip from claim to question.", "Sentences"),
    "derivations": ("Word families", "The root families, grouped by what each root means.", "Roots"),
    "instructions": ("To print and present", "Presentations, word cards and morpheme cards.", None),
    "connections": ("Programs and word lists", "How the path lines up with UFLI Foundations and with the word lists schools already use.", None),
    "explanations": ("Reasons and sources", "Definitions, the notation and its name, and credits.", None),
    "teachers": ("For teachers", DOORS[3][3], None),
}

# The tree: (path, layer, title, one-line summary). Steps join it in tree().
PAGES = [
    ("index.html", None, "Home", "Welcome: Legomorphics assembling, what the site is, and the way in."),
    ("start.html", None, "Start here", "Three ways in, by who you are: a class tomorrow, one learner who cannot spell, or the marks themselves."),
    ("tools.html", None, "Lesson matrix", "The site as nine chapters, from the first sound to words built from parts, with the teachers' shelf."),
    ("progressions.html", "progressions", "Steps", "The legomorphic path through English spelling: the steps in their bands."),
    ("guide.html", None, "The tools", "An introduction to each tool that runs through the site: the word walk, spelling, matrices, the parts dictionary, the marks and word studies."),
    ("vowels.html", "progressions", "Vowels", "Step 0, part 2: a, e, i, o, u and y, short against long, and every vowel sound with the step where its spelling arrives."),
    ("contrasts.html", "progressions", "Consonant contrasts", "Step 0, part 3: voiced against unvoiced, stop against flow, and where each consonant is made in the mouth."),
    ("letters.html", "progressions", "The alphabet", "Step 0, part 1: the alphabet in the song's units, as tiles to turn over, with a sound circle under each letter."),
    ("teams.html", "progressions", "Letter teams", "The common digraphs and trigraphs in their colours, each with a key word, and a drill."),
    ("letter-drill.html", "progressions", "Letter drill", "The alphabet as a drill: see a letter, say its sound, in A to Z order, the steps' order, or shuffled."),
    ("word-drill.html", "progressions", "Word drill", "Each step's words and contrasts as a drill, easiest first: marked, plain, or plain with the marks a tap away."),
    ("beam.html", "progressions", "The beam", "A helping word on a beam, and the four things it can do: take not, ask, stand in, and carry the stress."),
    ("sentence-drill.html", "progressions", "Sentence drill", "Sentences to read aloud in eight levels, from the simple sentence to two kinds of embedding, with easy words throughout."),
    ("spelling-drill.html", "progressions", "Spelling drill", "Hear a word and a sentence, then spell it: each step's list as a drill, with a finder for the step to start at."),
    ("placement.html", "progressions", "Finding a starting step", "A reading ladder and a spelling ladder to print, to find where a learner should start."),
    ("tracker.html", "progressions", "Tracker", "A spreadsheet to download and keep: each learner's reading step and spelling step."),
    ("notations.html", "progressions", "The marks", "The marks of Legomorphic Notation, each drawn alone on one word."),
    ("walk.html", "walk", "Word walk", "Look up a word and walk through it, a move at a time, with its parts."),
    ("studies.html", "walk", "Presentations", "Presentations for learners: one family of words per deck, built a part at a time."),
    ("explorations.html", "walk", "Collections", "Sets of words that belong together, each with its step: wolf, wolves; write, wrote, written; this, that, these, those; contractions."),
    ("contractions.html", "walk", "Squeezed into oblivion", "Contractions: the vowel squeezed out, the apostrophe in its place: the apostrophe catastrophe."),
    ("review.html", None, "Marks to review", "The words marked by hand and not yet checked: those since 17 December 2026 by family, to flag, and those of 1 December by pattern."),
    ("people.html", "walk", "Wolf, woman, wife and werewolf", "A collection: the Old English words man, wif and wer, and the words they are still in."),
    ("outliers.html", "walk", "Outliers", "Spellings that have no step yet, kept in one place until they find a home."),
    ("french.html", "walk", "Spellings from French", "A collection: ch for the sound of sh, -ique, and -et for long a."),
    ("ablaut.html", "walk", "What’s that ablaut?", "write, wrote, written: the vowel changes to mark time, and the spelling around it does its usual jobs."),
    ("fv-grid.html", "walk", "The f and v grid", "Every f word that can turn to v, by plural, verb, adjectives and related words: clusters, gaps and breaks."),
    ("fv.html", "walk", "From f to v", "knife, knives; leaf, leaves; wolf, wolves: every f-to-v plural, half and halve, and th and s doing the same."),
    ("parts.html", "parts", "Parts dictionary", "Prefixes, suffixes, roots and joins, each with every word that has it."),
    ("parts-lessons.html", "parts", "What the parts teach", "What a part or a family teaches about spelling, each with its words."),
    ("roots/leg.html", "parts", "*leg-: to gather", "The first root family: Greek and Latin words for gathering, choosing, reading and saying."),
    ("roots/deuk.html", "parts", "*deuk-: to lead", "A root family: produce, reduce, conduct, educate, duke and tug, with a lesson on stress."),
    ("roots/sem.html", "parts", "*sem-: one, same", "A root family: similar, simple, assemble and same, with a lesson on doubles at the front of a word."),
    ("roots/med.html", "parts", "*med-: to measure", "A root family: mode, model, modern, medicine, must and accommodate."),
    ("roots/leuk.html", "parts", "*leuk-: light", "A root family: illustrate, illuminate, lucid, lunar, light and lynx."),
    ("surprising.html", "parts", "Surprising connections", "Words from one root that no longer look related: experiment, pirate and fear; gold and yellow; two and twig; educate, tug and team; sign and seal."),
    ("roots/per.html", "parts", "*per-: to try, to risk", "A word study: experiment and experience, two words that were one, with expert, peril, pirate, empirical and fear."),
    ("roots/sign.html", "parts", "sign: a mark", "A base family: why sign keeps a g that signal says, with design, assign, signature, signify and seal."),
    ("roots/aug.html", "parts", "*aug-: to increase", "A root family: author, authority, authorship, authorize, augment and auction, with eke, wax and nickname, and the h that came into author."),
    ("roots/gno.html", "parts", "*gno-: to know", "A root family: know and knowledge, can and could, cognition and recognize, note and noble, narrate and ignore, diagnosis."),
    ("roots/ghend.html", "parts", "*ghend-: to seize, to take", "A root family: comprehend and comprehension, surprise and comprise, prison and prey, get and forget."),
    ("roots/spek.html", "parts", "*spek-: to look", "A root family: special, species and specific; spectacle, inspect and expect; telescope, spy and spice, and the ci that spells sh."),
    ("elements.html", "parts", "The elements", "The periodic table sorted by where each name comes from, with each name taken apart."),
    ("trees.html", "parts", "Word trees", "Every family as a word tree: the root at the bottom, each word growing from the word it is built on."),
    ("roots/men.html", "parts", "*men-: to think", "A root family of thinking: mind, remind, mental, mention, comment and monitor."),
    ("roots/tong.html", "parts", "*tong-: to think, to feel", "A root family of thinking: think, thought and thank."),
    ("roots/dei.html", "parts", "*dei-: to shine", "A root family of the bright sky: diary, journal, journey, divine and deity."),
    ("roots/manu.html", "parts", "*man-: a person", "A root family of people: man, men, mankind, woman and women."),
    ("roots/bheu.html", "parts", "*bheu-: to be, to grow", "A root family of being and growing: be, build, future and physics."),
    ("roots/bha.html", "parts", "*bh&amacr;-: to speak", "A root family of speaking: fable, fame, fate, infant, confess, phone and phonics."),
    ("roots/ei.html", "parts", "*ei-: to go", "A root family of going: exit, transit, initial and ambition."),
    ("roots/bher.html", "parts", "*bher-: to carry", "A root family of carrying: transfer, refer, offer, differ, bear, birth and metaphor."),
    ("roots/dhe.html", "parts", "*dh&emacr;-: to set, to put", "A root family of doing and making: do, deed, fact, face, perfect, effect, efficient and thesis."),
    ("roots/weid.html", "parts", "*weid-: to see", "A root family of seeing and knowing: provide, vision, view, wit, wise, idea and history."),
    ("roots/ster.html", "parts", "*ster-: to spread", "A root family: construe, structure, construct, instruct and destroy, and the t of the past form."),
    ("roots/skribh.html", "parts", "*skribh-: to cut", "A root family: scribe, scribble, describe and prescribe; script, description and manuscript, and why the b becomes p."),
    ("roots/skei.html", "parts", "*skei-: to cut, to split", "A root family: science, scientist and scientific; conscience and conscious, where s, c and i spell sh; omniscient, nice, rescind, shed and ski."),
    ("roots/ar.html", "parts", "*ar-: to fit together", "A root family: art, artist and artificial; arm, army and alarm; harmony and harmonious; with order, reason and read as debated members."),
    ("art-and-science.html", "parts", "The art and science of legomorphics", "How parts, word sums, families, word flows and matrices work: start here before a family page."),
    ("roots/hap.html", "parts", "hap: chance, luck", "A base family: happy, happen, mishap and haphazard, and why happy has two p's and mishap one."),
    ("derivations.html", "parts", "Word families", "The root families, grouped by what each root means, with sources."),
    ("teachers.html", "teachers", "For teachers", "To print and present, connections to programs, and the reasons and sources."),
    ("constructions.html", "walk", "Sentences", "How sentences are built, and the flip from claim to question."),
    ("gym.html", "walk", "The gymnasium", "A gym for each step: build sentences from the step's words on a balance, a round at a time."),
    ("instructions.html", "teachers", "To print and present", "Presentations, word cards and morpheme cards."),
    ("presentations.html", "teachers", "Teacher presentations", "The staff series and decks on single concepts, with their handouts."),
    ("tents.html", "teachers", "Morpheme cards", "Prefixes, roots and suffixes on cards that stand up, eight to a page, with a set for each word matrix."),
    ("cards.html", "teachers", "Word cards", "Printable cards: the Early Literacy Profile (Central Okanagan) and Dolch words, and grade 3 word sums."),
    ("connections.html", "teachers", "Programs and word lists", "How the path lines up with the word lists and programs schools already use."),
    ("why-roots.html", "parts", "Roots: what they are", "For teachers: what a root with an asterisk is, why the word families are checked against roots, and why nobody needs to learn them."),
    ("spelling-review.html", "teachers", "Spelling and morphology: the reviews", "For teachers: what ten reviews of the research found about teaching spelling and morphology, which practices they support and which they do not, and what follows for this site."),
    ("education-research.html", "teachers", "How education research works", "For teachers: how a study decides that teaching worked, what an effect size is, why published effects shrink under strict tests, and how to judge and test a practice."),
    ("premise.html", "teachers", "The premise of legomorphics", "For teachers: the idea these pages are built on, what supports it and what has not been tested."),
    ("invented-spelling.html", "teachers", "Invented spelling", "For teachers of kindergarten and grade 1: who named invented spelling, how the studies used it, and three classroom uses set beside the studies."),
    ("word-lists.html", "teachers", "Early Literacy Profile and Dolch", "Where the Early Literacy Profile (Central Okanagan) words come from in Dolch's lists."),
    ("ufli.html", "teachers", "UFLI Foundations", "For schools that run UFLI: where its lessons meet the path, the mark to draw alongside each part of UFLI, and why the two orders differ."),
    ("explanations.html", "teachers", "Reasons and sources", "Definitions, the notation and its name, and credits."),
    ("definitions.html", "teachers", "Definitions", "What the notation's words mean, and where they come from."),
    ("syllables.html", "teachers", "Where a syllable swoop ends", "What we do when a word's syllables and morphemes don't line up, with examples and the research behind it."),
    ("silent-e.html", "teachers", "Silent e", "An article: silent e as a sound until about 1400, then a signal; its jobs now, where the classroom rule misleads, and final v."),
    ("system.html", "teachers", "How it fits together", "System definitions as rings, from phone to meaning: each term, how it fits the others, and who named it."),
    ("about.html", "teachers", "About the notation", "The notation, its name, and how it came about."),
    ("credits.html", "teachers", "Credits and copyright", "The writers the notation draws on, and how to get in touch."),
    ("calls.html", "teachers", "Marking calls", "Every place the marks rest on a choice: each drawn as marked now, with the other reading beside it."),
    ("sitemap.html", None, "Site map", "Every page, layer by layer."),
]
import lists as _lists
PAGES[-1:-1] = _lists.PAGES                 # the spelling lists, on the teachers' shelf
# The page each shelf page sits behind, for its breadcrumb: the four teachers' doors (13 November 2026).
SHELF_PARENT = {"gym.html": "constructions.html", "ufli.html": "connections.html", "word-lists.html": "connections.html",
                "presentations.html": "instructions.html", "cards.html": "instructions.html", "tents.html": "instructions.html",
                "definitions.html": "explanations.html", "system.html": "explanations.html", "silent-e.html": "explanations.html", "syllables.html": "explanations.html", "about.html": "explanations.html", "credits.html": "explanations.html",
                "calls.html": "explanations.html", "invented-spelling.html": "explanations.html", "spelling-review.html": "explanations.html", "education-research.html": "explanations.html", "premise.html": "explanations.html", "why-roots.html": "derivations.html"}
# Pages built and kept at their address, but linked from nowhere: no site map, search, door or step-page link (18 November 2026:
# the gym, while it needs work). Take a page out of this set to list it again.
UNLISTED = {"gym.html"}
WORDS_PARENT = {"outliers.html": "explorations.html", "people.html": "explorations.html", "french.html": "explorations.html", "contractions.html": "explorations.html", "ablaut.html": "explorations.html", "fv.html": "explorations.html", "fv-grid.html": "explorations.html"}
# Pages on the teachers' shelf that the board view still shows.
BOARD_OK = {"constructions.html"}
TEACHERS = {s for s, *_, w in DOORS if w is None}
NUMBER = {2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten"}


GYM_SEC = '''<section class="about" id="gym" aria-labelledby="gym-h"><div class="wrap">
<h2 id="gym-h">The gymnasium</h2>
<p class="sub t-only">A gym for each step on the path, for the board at the front of the room: the step&rsquo;s words on a balance, a round at a time. Tip the beam from a claim to a question, add <i>not</i> and squeeze it to <i>n&rsquo;t</i>, and check each sentence: it works, it&rsquo;s almost standard English, it&rsquo;s missing a piece, or it crashes. Steps 1 to 6 are built, as a trial.</p>
<p><a href="gym.html">Open the gymnasium</a></p>
</div></section>\n'''


def tree(STEPS, plain):
    steps = [(f"steps/{s['n']:02d}.html", "progressions", f"Step {s['n']}: {plain(s['title'])}", f"The words of step {s['n']}, marked.")
             for s in STEPS]
    i = next(k for k, p in enumerate(PAGES) if p[0] == "progressions.html")
    return PAGES[:i + 1] + steps + PAGES[i + 1:]


# ------------------------------------------------------------------ the header's pieces
VIEW_HEAD = ("<script>(() => { const r = document.documentElement; let v = null;"
             " try { v = new URLSearchParams(location.search).get('view'); if (v === 'board') v = 'student'; if (v === 'details') v = 'teacher'; } catch (e) {}"
             " try { if (v === 'student' || v === 'teacher') localStorage.setItem('view', v); else v = localStorage.getItem('view'); } catch (e) {}"
             " if (v === 'student') r.dataset.view = 'student';"
             " try { if (localStorage.getItem('bv') === 'off') r.dataset.bv = 'off'; if (localStorage.getItem('ov') === 'on') r.dataset.ov = 'on'; } catch (e) {} })();</script>")

VIEW_SWITCH = ('<div class="view" role="group" aria-label="View" hidden>'
               '<button type="button" data-v="teacher">Details</button><button type="button" data-v="student">Board</button></div>')


def header_parts(up):
    """The search box, the site map link, the view switch, the menu button and the doors, for header()."""
    search = (f'<div class="search" data-up="{up}" role="search" hidden><label class="sr" for="q">Search the site</label>'
              f'<input id="q" type="search" placeholder="Search words, steps, marks" autocomplete="off" spellcheck="false" '
              f'aria-describedby="q-count"><span class="sr" id="q-count" aria-live="polite"></span><div class="results" hidden></div></div>')
    smap = f'<a class="smap" href="{up}sitemap.html">Site map</a>'
    menu = '<button class="menu" type="button" aria-expanded="false" aria-controls="doors" hidden>Menu</button>'
    def group(k, name, t, items, _):
        links = "".join(f'<a class="{"t-only" if tt else ""}" href="{up}{h}" data-ni="{h}">{n}</a>' for h, n, tt in items)
        return (f'<details class="navg{" t-only" if t else ""}" name="navg" data-g="{k}"><summary>{name}</summary>'
                f'<div class="ng-panel">{links}</div></details>')
    links = "".join(group(*g) for g in NAV_GROUPS)
    doors = f'<nav class="doors" id="doors" aria-label="Site">{links}</nav>'
    return search, smap, VIEW_SWITCH, menu, doors


VIEW_JS = """<script>(() => {
  const root = document.documentElement, sw = document.querySelector('.view');
  const gs = [...document.querySelectorAll('details.navg')];          // a header list closes on Escape or a click outside
  document.addEventListener('click', e => gs.forEach(g => { if (g.open && !g.contains(e.target)) g.open = false; }));
  document.addEventListener('keydown', e => { const g = e.key === 'Escape' && gs.find(g => g.open); if (g) { g.open = false; g.querySelector('summary').focus(); } });
  gs.forEach(g => g.addEventListener('toggle', () => { if (g.open) gs.forEach(o => { if (o !== g) o.open = false; }); }));
  document.querySelectorAll('.ov-switch input').forEach(i => {        // weak and borrowed sounds: hidden unless switched on
    i.checked = root.dataset.ov === 'on';
    i.addEventListener('change', () => {
      if (i.checked) root.dataset.ov = 'on'; else delete root.dataset.ov;
      try { localStorage.setItem('ov', i.checked ? 'on' : 'off'); } catch (err) {}
    });
  });
  document.querySelectorAll('.bv-switch:not(.ov-switch) input').forEach(i => {        // blocked vaults on every word, or not
    i.checked = root.dataset.bv !== 'off';
    i.addEventListener('change', () => {
      if (i.checked) delete root.dataset.bv; else root.dataset.bv = 'off';
      try { localStorage.setItem('bv', i.checked ? 'on' : 'off'); } catch (err) {}
    });
  });
  if (!sw) return;
  const now = () => root.dataset.view === 'student' ? 'student' : 'teacher';
  const show = () => sw.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.v === now())));
  sw.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.v === 'student') root.dataset.view = 'student'; else delete root.dataset.view;
    try { localStorage.setItem('view', b.dataset.v); } catch (err) {}
    show();
  });
  sw.hidden = false; show();
})();</script>"""

# On a narrow screen the doors fold into one Menu button. Without script they stay open.
MENU_JS = """<script>(() => {
  const head = document.querySelector('header.site'), b = head && head.querySelector('.menu');
  if (!b) return;
  document.documentElement.classList.add('js-menu'); b.hidden = false;
  b.addEventListener('click', () => { const open = head.classList.toggle('open'); b.setAttribute('aria-expanded', String(open)); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && head.classList.contains('open')) { head.classList.remove('open'); b.setAttribute('aria-expanded', 'false'); b.focus(); } });
})();</script>"""

# Scrolled past, the header pins to the top in a compact form: the logo, the breadcrumb trail, search and Menu. On the
# board too, since 11 November 2026, though the trail stays hidden there. head-hold keeps the header's height while
# it's pinned, so nothing on the page moves.
PIN_JS = """<script>(() => {
  const head = document.querySelector('header.site'), hold = head && head.parentElement, root = document.documentElement;
  if (!head || !hold.classList.contains('head-hold')) return;
  let pinned = false, H = 0;
  const set = on => {
    if (on === pinned) return; pinned = on;
    if (on) { H = head.offsetHeight; hold.style.height = H + 'px'; head.classList.add('pinned'); root.style.setProperty('--pin-h', head.offsetHeight + 'px'); }
    else { head.classList.remove('pinned', 'open'); hold.style.height = ''; root.style.setProperty('--pin-h', '0px');
      const m = head.querySelector('.menu'); if (m) m.setAttribute('aria-expanded', 'false'); }
  };
  // pin once the header has gone; unpin only once there's room for it again, so it can't flicker at the line
  // a header list open (1 December 2026, Dante): the header doesn't pin while one is open, so the list scrolls with
  // the page to its end instead of vanishing with the row when the header goes compact
  const gs = [...head.querySelectorAll('details.navg')], anyOpen = () => gs.some(g => g.open);
  const check = () => { if (anyOpen() && !pinned) return; set(pinned ? scrollY > H - head.offsetHeight : scrollY > head.offsetHeight); };
  gs.forEach(g => g.addEventListener('toggle', () => { if (!anyOpen()) check(); }));
  let ticking = false;
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { ticking = false; check(); }); } }, {passive: true});
  // a phone's address bar showing and hiding is a resize too: only a change of width means the header needs measuring
  let W = innerWidth;
  addEventListener('resize', () => { if (innerWidth === W) return; W = innerWidth; set(false); check(); });
  new MutationObserver(() => { set(false); check(); }).observe(root, {attributes: true, attributeFilter: ['data-view']});   // the board's header is a different height
  check();
})();</script>"""

SEARCH_JS = """<script>(() => {
  const box = document.querySelector('.search');
  if (!box || !window.fetch) return;
  const up = box.dataset.up || '', q = box.querySelector('input'), out = box.querySelector('.results'), count = box.querySelector('#q-count');
  box.hidden = false; document.documentElement.classList.add('js-search');
  let data = null, loading = null;
  const load = () => loading || (loading = fetch(up + 'search.json', { cache: 'no-cache' }).then(r => r.json()).then(j => { data = j; render(); }).catch(() => { data = []; }));
  const KINDS = [['word', 'Words'], ['part', 'Parts'], ['step', 'Steps'], ['mark', 'Marks'], ['term', 'Terms'], ['page', 'Pages']], CAP = 6;
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/[’']/g, '');
  const esc = s => s.replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const student = () => document.documentElement.dataset.view === 'student';
  function render() {
    const said = q.value.trim(), t = norm(said);
    if (!t) { out.hidden = true; out.innerHTML = ''; count.textContent = ''; return; }
    if (!data) { load(); return; }
    // several words are also looked up one at a time, in the order typed: she could go
    const terms = [...new Set(t.split(/[^a-z0-9-]+/).filter(Boolean))], many = terms.length > 1;
    const hits = {}, found = new Set();
    for (const r of data) {
      if (r.x && student()) continue;
      const l = norm(r.l), k = r.k ? norm(r.k) : '';
      let s = l === t ? 0 : l.startsWith(t) ? 1 : l.includes(t) ? 2 : (' ' + k).includes(' ' + t) ? 3 : k.includes(t) ? 4 : -1;
      if (many && r.t === 'word' && terms.includes(l)) { s = 0.5 + terms.indexOf(l) / 1000; found.add(l); }
      else if (s < 0 && many && terms.every(w => (l + ' ' + k).includes(w))) s = 5;   // every word typed, in any order: short vowel
      if (s >= 0) (hits[r.t] = hits[r.t] || []).push([s, r]);
    }
    let h = '', n = 0;
    for (const [kind, label] of KINDS) {
      const list = (hits[kind] || []).sort((a, b) => a[0] - b[0] || a[1].l.length - b[1].l.length || a[1].l.localeCompare(b[1].l));
      if (!list.length) continue;
      const more = list.length > CAP;
      h += '<p class="rk">' + label + (more ? ' (' + list.length + ')' : '') + '</p><ul>'
         + list.map(([, r], i) => '<li' + (i >= CAP ? ' hidden' : '') + '><a href="' + esc(up + r.u) + '">' + esc(r.l) + (r.s ? '<span>' + esc(r.s) + '</span>' : '') + '</a></li>').join('')
         + '</ul>' + (more ? '<button type="button" class="more">Show all ' + list.length + '</button>' : '');
      n += list.length;
    }
    const missing = many && found.size ? terms.filter(w => !found.has(w) && (w.length > 1 || w === 'a' || w === 'i')) : [];
    if (n && missing.length) h += '<p class="rk none">Not on the site yet: ' + missing.map(esc).join(', ') + '</p>';
    out.innerHTML = n ? h : '<p class="rk none">Nothing found for \\u201c' + esc(said) + '\\u201d. The <a href="' + up + 'sitemap.html">site map</a> lists every page.</p>';
    out.hidden = false;
    count.textContent = n ? n + (n === 1 ? ' result' : ' results') : 'No results';
  }
  const links = () => [...out.querySelectorAll('a, button.more')].filter(e => !e.hidden && !e.closest('[hidden]'));
  const close = () => { out.hidden = true; };
  out.addEventListener('click', e => {             // Show all: the rest of that group, and focus on the first of them
    const b = e.target.closest('button.more'); if (!b) return;
    const ul = b.previousElementSibling, first = ul.querySelector('li[hidden] a');
    ul.querySelectorAll('li[hidden]').forEach(li => { li.hidden = false; });
    b.hidden = true; if (first) first.focus();
  });
  q.addEventListener('focus', load);
  q.addEventListener('input', render);
  q.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown') { const a = links()[0]; if (a) { e.preventDefault(); a.focus(); } }
    else if (e.key === 'Escape') { q.value = ''; render(); }
    else if (e.key === 'Enter') { const a = out.querySelector('a'); if (a && !out.hidden) { e.preventDefault(); location.href = a.href; } }
  });
  out.addEventListener('keydown', e => {
    const ls = links(), i = ls.indexOf(document.activeElement);
    if (e.key === 'ArrowDown' && i < ls.length - 1) { e.preventDefault(); ls[i + 1].focus(); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); (i > 0 ? ls[i - 1] : q).focus(); }
    else if (e.key === 'Escape') { close(); q.focus(); }
  });
  document.addEventListener('click', e => { if (!box.contains(e.target)) close(); });
  q.addEventListener('focus', () => { if (q.value.trim()) render(); });
})();</script>"""


# ------------------------------------------------------------------ the pages
def door_head(slug, extra=""):
    name, plain_words, sw = HEADS[slug]
    student = f'<h1 class="s-only">{sw}</h1>' if sw else ""
    board = '<p class="board t-only"><a href="?view=board">Open this page on the board</a>: the words big, the notes hidden.</p>' if sw else ""
    return (f'<section class="hero door-hero"><div class="wrap">'
            f'<h1 class="t-only">{name}</h1>{student}'
            f'<p class="lead t-only">{plain_words}</p>{extra}{board}'
            f'</div></section>')


def write(OUT, page, header, footer, X):
    """The door pages and the site map. X carries what they need from build_site: the path, the legend, the
    drawing tools and the helpers."""
    uc, md = X["uc"], X["md"]

    def door_page(slug, title, desc, inner):
        body = f"""{header(0)}
<main class="door-page">
{inner}
</main>
{footer(0)}"""
        (OUT / f"{slug}.html").write_text(page(title, body, 0, desc), encoding="utf-8")

    # Progressions: the path, moved from the home page.
    door_page("progressions", "Steps · Sounds and Words, Assembled", "The legomorphic path through English spelling, step by step.", f"""{door_head("progressions")}
<section class="route" id="route" aria-labelledby="route-h"><div class="wrap">
<h2 id="route-h" class="t-only">The legomorphic path at a glance</h2>
<p class="lead t-only">{X["route_lead"]} Open a step to see its words marked, the marks it brings in, and the pages in Carney's survey that back it.</p>
<p class="sub t-only">Each word is shown with its letters in colour: red for vowel letters, green for <em>sh</em>, <em>th</em> and <em>ch</em>, black for the rest.</p>
<div class="door-tiles route-tiles"><a class="dtile" href="letters.html"><b>Step 0: letters</b><span class="t-only">Letters, names and sounds: the alphabet in the song&rsquo;s units, with a sound circle under each letter.</span></a><a class="dtile" href="teams.html"><b>Letter teams</b><span class="t-only">The common digraphs and trigraphs in their colours, each with a key word, and a drill.</span></a><a class="dtile" href="word-drill.html"><b>Word drill</b><span class="t-only">Each step&rsquo;s words and contrasts, one at a time or all at once, from the easiest words into the endings.</span></a><a class="dtile" href="spelling-drill.html"><b>Spelling drill</b><span class="t-only">Hear a word and a sentence, then spell it. A finder gives the step to start at.</span></a><a class="dtile" href="placement.html"><b>Finding a starting step</b><span class="t-only">A reading ladder and a spelling ladder to print.</span></a><a class="dtile" href="tracker.html"><b>Tracker</b><span class="t-only">A spreadsheet to keep: each learner&rsquo;s reading step and spelling step.</span></a><a class="dtile" href="notations.html"><b>The marks</b><span class="t-only">The fifteen marks, one to a screen, each drawn onto one word with the reason for it.</span></a></div>
{X["bands_html"]}
{uc(X["draft_note"])}
</div></section>""")

    import letters                                        # the alphabet before step 1 (13 November 2026)
    letters.write(door_page, door_head)
    import teams                                          # digraphs and trigraphs, with a drill (24 November 2026)
    X["team_words"] = teams.write(door_page, X)
    import tree                                           # every family's word tree (5 December 2026)
    tree.write(door_page, X)
    import elements                                       # the periodic table as a table of names (21 December 2026)
    elements.write(door_page, X)
    import letter_drill                                   # the alphabet as a drill (4 December 2026)
    letter_drill.write(door_page, X)
    import word_drill                                     # each step's words and contrasts as a drill (30 November 2026)
    word_drill.write(door_page, X)
    import sentence_drill                                 # sentences to read aloud, in eight levels of structure (18 December 2026)
    sentence_drill.write(door_page, X)
    import beam                                           # the gymnasium's beam, held to a few model sentences (19 December 2026)
    beam.write(door_page, X)
    import spell_drill, tracker                           # the spelling drill, the tracker and the starting-step ladders (1 December 2026)
    spell_drill.write(door_page, X)
    tracker.write(OUT, door_page, X)

    # Notations: the legend, moved from the home page.
    import marks_tabs                                     # one mark to a screen, with the reason for each (23 December 2026)
    note_word = X["svg_of"]("notation", 58, label="notation, marked")
    door_page("notations", "The marks · Sounds and Words, Assembled", "The marks of Legomorphic Notation, each drawn alone on one word.", f"""{door_head("notations")}
<section class="marks" id="marks" aria-labelledby="marks-h"><div class="wrap">
<h2 id="marks-h">Reading the marks</h2>
{marks_tabs.section(dict(X, bv_switch=X["bv_switch"], ov_switch=X["ov_switch"]), mark_id)}
<p class="sub t-only mk-about">This page is for a teacher who is meeting the notation, and for a class seeing a mark for the first time on the classroom screen. There are fifteen marks and each has one tab. A tab shows a word in plain letters, draws the mark onto it, and says what the mark is and why it is drawn. The reasons are ours. A step page shows a word with all its marks at once, and <a href="definitions.html#marks">Definitions</a> says where each name comes from.</p>
</div></section>""")

    # Explorations: the first family on the site, note to notation; hop and hope come next.
    LW, svg_of = X["LW"], X["svg_of"]
    fam = "".join(f'<figure class="word" id="{word_id(w)}">{svg_of(w, 58, label=f"{w}, marked")}<figcaption><span class="ws">{s}</span><span class="t-only">{c}</span></figcaption></figure>'
                  for w, s, c in X["morph"])
    door_page("explorations", "Collections · Sounds and Words, Assembled", "Collections of words that sit along the path, each with the step it hangs from.", f"""{door_head("explorations")}
<section class="about"><div class="wrap"><p class="sub t-only">A collection pulls together things from several steps. Each one hangs from the step where its last word can be read, and earlier steps link forward to it. A teacher can read one aloud well before then.</p><div class="door-tiles"><a class="dtile" href="#note-family"><b>A family: <i>note</i>, <i>notate</i>, <i>notation</i></b><span class="t-only">A word built in three moves, each from the one before.</span></a>{"".join(f'<a class="dtile" href="{h}"><b>{n}</b><span class="t-only">{l} <i>Step {at}.</i></span></a>' for h, n, l, at, _ in __import__("path").COLLECTIONS)}<a class="dtile" href="fv-grid.html"><b>The f and v grid</b><span class="t-only">Every f word that can turn to v, by plural, verb, adjectives and related words: where the pattern holds and where it breaks.</span></a></div></div></section>
<section class="about" id="note-family" aria-labelledby="nf-h"><div class="wrap">
<h2 id="nf-h">A family: <i>note</i>, <i>notate</i>, <i>notation</i></h2>
<p class="sub t-only">Each word is built from the one before it. At each seam the <i>e</i> drops, and its job, making the <i>o</i> spell its name, passes to the next vowel.</p>
<div class="words fam">{fam}</div>
</div></section>
<section class="about" aria-labelledby="next-h"><div class="wrap">
<h2 id="next-h" class="t-only">Coming next</h2>
{uc("next, the first contrast, <i>hop</i> and <i>hope</i>, built in full. That means their families marked, cards to print, a presentation for teachers and an exercise for learners. Then more families and contrasts, and a page for every word.")}
<p class="t-only">For word sums now, the <a href="cards.html#word-sums">grade 3 word sum cards</a> take high-frequency words apart at their seams.</p>
<p class="s-only s-soon">More words to take apart are coming soon.</p>
<p><a href="parts.html">Parts dictionary</a>: every word that&rsquo;s taken apart, by its parts.</p>
<p><a href="outliers.html">Outliers</a>: spellings that have no step yet, kept until they find a home.</p>
</div></section>""")

    import ablaut, contractions
    import fv                                             # from f to v (28 November 2026)
    X["coll_words"] = {"ablaut.html": ablaut.write(OUT, door_page, X), "contractions.html": contractions.write(OUT, door_page, X), "fv.html": fv.write(OUT, door_page, X)}
    import review_page                                    # the hand codes of 1 December, grouped for Dante's rulings
    review_page.write(OUT, door_page, X)
    import collections_more
    X["coll_words"]["people.html"] = collections_more.write(OUT, door_page, X)
    import outliers                                       # spellings with no step yet (3 December 2026)
    outliers.write(OUT, door_page, X)
    X["ablaut_words"] = [w for ws in X["coll_words"].values() for w in ws]
    import fv_grid; fv_grid.write(door_page)              # the f and v grid (28 November 2026)
    import path as _path; _path.write(door_page, X)        # the ABC pages and the guide to the tools (29 November 2026)
    import silent_e; silent_e.write(door_page, X)
    import syllables; syllables.write(door_page, X)      # the position on swoops and seams (29 November 2026)         # the silent e article (28 November 2026)

    # Constructions: the Dialogue Team and the sentence cards.
    import characters, sessions
    team = characters.team(LW)
    hand = []
    for d in sessions.DECKS:
        for name, title, what in d.get("handouts", []):
            if any(k in name for k in ("operator", "modal", "sentence", "verb", "action", "actor")) and (OUT / "sessions" / "handouts" / f"{name}.pdf").exists():
                hand.append(f'<li><a href="sessions/handouts/{name}.pdf">{html.escape(title)}</a><span class="what">{what}</span></li>')
    hands = f'<ul class="handouts">{"".join(hand)}</ul>' if hand else ""
    import builder                                        # build a sentence (13 November 2026)
    sb = builder.section(X, lambda w: LW.W.get(w) or X["auto_codes"].get(w))
    door_page("constructions", "Constructions · Sounds and Words, Assembled", "How sentences are built, and the flip from claim to question.", f"""{door_head("constructions")}
{sb}
{"" if "gym.html" in UNLISTED else GYM_SEC}<section class="about" id="flip" aria-labelledby="flip-h"><div class="wrap">
<h2 id="flip-h">From a claim to a question</h2>
<p class="sub t-only">An actor, an operator and an action make a claim. When the operator moves to the front, the claim becomes a question. The Dialogue Team acts it out with their faces: their words with the letters lifted out.</p>
{team}
</div></section>
<section class="about t-only" id="sentence-cards" aria-labelledby="sc-h"><div class="wrap">
<h2 id="sc-h">Cards for building sentences</h2>
<p class="sub">From the first session of the staff series, on <a href="presentations.html">Presentations</a>. Print them in colour on card stock.</p>
{hands}
{uc("next, each sentence pattern as a concept of its own, with cards, a presentation for teachers and an exercise for learners.")}
</div></section>""")

    # Derivations: the plan for the roots, and what's here now.
    import roots
    X["roots"] = roots.write(OUT, page, header, footer, X)
    import surprising                                     # words from one root that no longer look related (23 November 2026)
    X["surprising_words"] = surprising.write(OUT, door_page, X)
    import art_science                                    # the art and science of legomorphics (30 November 2026)
    art_science.write(OUT, door_page, X)
    import invented_spelling                              # a teacher-facing article (14 December 2026)
    invented_spelling.write(OUT, door_page, X)
    import spelling_review                                # what the reviews found about spelling and morphology (23 December 2026)
    spelling_review.write(OUT, door_page, X)
    import research_guide                                 # how education research works, and where it fails (24 December 2026)
    research_guide.write(OUT, door_page, X)
    import premise                                        # the premise of legomorphics (24 December 2026)
    premise.write(OUT, door_page, X)
    import why_roots                                      # what a root is and why it is on the family pages (22 December 2026)
    why_roots.write(OUT, door_page, X)
    import start_here                                     # one way in, by who the reader is (23 December 2026)
    start_here.write(OUT, door_page, X)
    # the zooming spiral draft (spiral.html) was removed on 21 December 2026, on Dante's ruling; build/spiral.py is kept
    import system_page                                    # the system definitions as rings (27 November 2026)
    system_page.write(door_page, X)
    # Word families, grouped by the kind of action the root names (30 November 2026, Dante). The groups are ours; each
    # root's meaning is from the sources on its own page.
    # A family whose root crosses two groups is listed in both (5 December 2026, Dante): *bher- carries and gives birth.
    # 5 December 2026 (Dante): the two "Not an action" groups get names of their own, so new families can fall into
    # categories. Three bands: what a root does, what it names, and the small words of grammar.
    BANDS = [
        ("Actions", "Roots that name something done.", [
            ("Seeing and knowing", ["weid", "spek", "gno"]), ("Thinking", ["men", "tong"]), ("Speaking", ["bha"]), ("Going", ["ei", "ked", "repc", "penetr"]), ("Taking and gathering", ["ghend", "leg", "ger", "rep"]), ("Leading and ruling", ["deuk", "reg"]),
            ("Carrying across", ["port", "bher"]), ("Trying", ["per"]), ("Sharing out", ["part"]), ("Cutting and covering", ["skribh", "skei", "sker", "steg"]), ("Pricking", ["kent"]), ("Folding", ["plek"]), ("Closing", ["kleu"]), ("Sifting and judging", ["krei"]), ("Turning and rolling", ["wel"]), ("Flowing", ["pleu"]),
            ("Fitting together and building", ["ar", "ster", "bheu"]), ("Measuring and increasing", ["med", "aug"]), ("Standing and setting", ["sta", "dhe"]), ("Making and doing", ["dhe", "werg", "pera"]),
            ("Being, growing and being born", ["bheu", "gene", "bher"]), ("Wishing, trusting and loving", ["hope", "leubh"]), ("Being able", ["magh"])]),
        ("Things and qualities", "Roots and bases that name a thing, a person or what something is like.", [
            ("Marks, shapes and codes", ["sign", "form", "code"]), ("Light and fire", ["leuk", "dei", "ghel", "arg", "sawel", "ker"]), ("People", ["human", "manu"]), ("Water", ["akwa", "wed"]), ("Flat and broad", ["plat"]), ("New, heavy, sharp", ["newo", "gwere", "ak"]), ("Chance", ["hap"])]),
        ("Small words", "Roots of the words that point, ask, count and say no.", [
            ("One and together", ["oino", "sem"]), ("Saying no", ["ne"]), ("Pointing and asking", ["to", "kwo"])]),
    ]
    ACTIONS = [g for _, _, gs in BANDS for g in gs]
    byslug = {r["slug"]: r for r in roots.ROOTS}
    placed = {s for _, ss in ACTIONS for s in ss}
    assert placed == set(byslug), ("families not grouped", set(byslug) - placed)
    def ftile(r):
        ws = ", ".join(f"<i>{w}</i>" for w in r.get("students", [])[:5])
        return (f'<a class="dtile" href="roots/{r["slug"]}.html"><b>{html.escape(r["title"])}</b>'
                f'<span>{ws}</span><span class="fam-from">{"base" if r["kind"].startswith("a base") else "root"} {r["root"]}</span></a>')
    groups = "".join(f'<section class="about fam-band"><div class="wrap"><h2>{band}</h2><p class="sub">{what}</p>'
                     + "".join(f'<h3 class="fam-g">{name}</h3><div class="door-tiles">{"".join(ftile(byslug[s]) for s in ss)}</div>' for name, ss in gs)
                     + '</div></section>' for band, what, gs in BANDS)
    door_page("derivations", "Word families · Sounds and Words, Assembled",
              "The root families on this site, grouped by what each root means: actions such as seeing and knowing, things and qualities such as marks and light, and the small words that count, point and say no.",
              f"""<section class="about"><div class="wrap">
<h1>Word families</h1>
<p class="lead">Each family is a set of English words that share a root or a base. A family is named by the meaning its words share, and then by the spellings that carry that meaning: <b>Gather: leg, lect, lig</b>. The families are grouped by meaning: an action, a thing or a quality, or one of the small words of grammar. The groups are ours. Each meaning is the one that the sources on the family&rsquo;s page give for its root.</p>
<p class="sub t-only">You teach the spellings and what they mean, and nobody needs to learn the roots. <a href="why-roots.html">What a root is, and why it is on the family pages</a>.</p>
</div></section>
{groups}
<section class="about t-only"><div class="wrap prose">
<h2>Sources</h2>
<p>Most of the roots are reconstructed Proto-Indo-European roots, marked with an asterisk. Each family is checked against Calvert Watkins&rsquo;s <i>American Heritage Dictionary of Indo-European Roots</i> (3rd edition, 2011; see <a href="credits.html">Credits</a>). The <a href="https://lrc.la.utexas.edu/lex">Indo-European Lexicon</a> (University of Texas at Austin) lists the English words from each root. <a href="https://www.etymonline.com">Etymonline</a> gives the history of single words. Its grouping of roots by meaning, after Carl Darling Buck&rsquo;s 1949 dictionary of synonyms, is at <a href="https://lrc.la.utexas.edu/lex/semantic">Indo-European Lexicon: semantic fields</a>.</p>
</div></section>""")

    # Instructions and Explanations: teachers' doors, leading to the pages that are already here.
    def tiles(items):
        return '<div class="door-tiles">' + "".join(
            f'<a class="dtile" href="{p}"><b>{t}</b><span>{s}</span></a>' for p, t, s in items) + "</div>"
    pick = lambda door: [(p, t, s) for p, d, t, s in PAGES if d == door and p != f"{door}.html" and p not in UNLISTED]
    door_page("instructions", "To print and present · Sounds and Words, Assembled", "Presentations, word cards and morpheme cards.", f"""{door_head("instructions")}
<section class="about"><div class="wrap">
{tiles([x for x in pick("teachers") if x[0] in ("presentations.html", "cards.html", "tents.html")])}
{uc("next, the routines: the learning loop, marking a word by hand, flips from claim to question, and word sums at the seam.")}
</div></section>""")
    door_page("explanations", "Reasons and sources · Sounds and Words, Assembled", "Definitions, the notation and its name, and credits.", f"""{door_head("explanations")}
<section class="about"><div class="wrap">
{tiles([x for x in pick("teachers") if x[0] in ("system.html", "silent-e.html", "syllables.html", "definitions.html", "about.html", "credits.html", "calls.html", "invented-spelling.html", "premise.html", "spelling-review.html", "education-research.html")])}
{uc("next, pages of ideas: why English spells the way it does, and what the name claims.")}
</div></section>""")

    # The teachers' shelf: everything a teacher prints, presents or checks, on one page.
    import lists
    lists.write(OUT, page, header, footer, X)
    import tents
    tents.write(OUT, page, header, footer, X)
    # Four doors, never more (ruled 13 November 2026): each opens on a page of three or four.
    shelf = [("lists/index.html", "Spelling", "Spelling lists by step and by family, words with a heart, words spelled apart, and lists for UFLI lessons."),
             ("connections.html", "Programs and word lists", "UFLI Foundations lesson by lesson, and the Early Literacy Profile (Central Okanagan) and Dolch lists."),
             ("instructions.html", "To print and present", "Presentations, word cards and morpheme cards."),
             ("explanations.html", "Reasons and sources", "About the notation, definitions, and credits.")]
    door_page("teachers", "For teachers · Sounds and Words, Assembled", DOOR["teachers"][3], f"""{door_head("teachers")}
<section class="about"><div class="wrap">{tiles(shelf)}</div></section>""")

    # The Parts layer (parts.py), then the Words layer (walk.py), which shows each word's sum.
    import parts
    X["parts"] = parts.write(OUT, door_page, X)
    import walk
    import os, pathlib as _pl
    if os.environ.get("DUMP_SUMS"):                       # for marking by rule: every analysed word and whether it is marked
        import json as _j
        _pl.Path(os.environ["DUMP_SUMS"]).write_text(_j.dumps({"sums": {w: d["parts"] for w, d in parts.collect(X)[0].items()},
            "marked": sorted(X["LW"].W), "auto": sorted(X.get("auto_codes", {})), "codes": {**X.get("auto_codes", {}), **dict(X["LW"].W)}}), encoding="utf-8")
    X["walk"] = walk.write(OUT, door_page, X)
    import gym                                            # the gymnasium, after the walk it borrows from (17 November 2026)
    X["gym_steps"] = gym.write(OUT, door_page, X["LW"])
    if "gym.html" in UNLISTED:                            # not published while it needs work (26 November 2026): the page and its
        (OUT / "gym.html").unlink(missing_ok=True)        # word cards come off the site; gym.py and build_gym_word_cards.py
        for f in (OUT / "cards").glob("gym-word-cards-step-*.pdf"): f.unlink()   # make them again when it is listed
    import studies                                        # word studies: presentations for learners (20 November 2026)
    studies.write(OUT, door_page)
    import calls_page                                     # marking calls, drawn both ways (21 November 2026)
    calls_page.write(OUT, door_page, LW)

    # Connections: the crosswalks (connections.py).
    import connections
    connections.write(OUT, door_page, door_head, uc, X)

    # The site map: the tree, written out.
    items = []
    for slug, name, _, plain_words, sw in DOORS:
        sub = [(p, t_, s) for p, d, t_, s in X["pages"] if d == slug and p != f"{slug}.html" and p not in UNLISTED and not p.startswith("steps/") and (not p.startswith("lists/") or p == "lists/index.html")]
        kids = "".join(f'<li><a href="{p}">{t_}</a> <span>{html.escape(s)}</span></li>' for p, t_, s in sub)
        steps = "".join(f'<li><a href="steps/{s["n"]:02d}.html">Step {s["n"]}: {md(s["title"])}</a></li>' for s in X["STEPS"]) if slug == "progressions" else ""
        items.append(f'<li{" class=t-only" if sw is None else ""}><a href="{slug}.html"><b>{name}</b></a> <span>{plain_words}</span>'
                     + (f'<ol class="kids">{steps}</ol>' if steps else "") + (f'<ul class="kids">{kids}</ul>' if kids else "") + "</li>")
    door_page("sitemap", "Site map · Sounds and Words, Assembled", "Every page of the site, layer by layer.", f"""<section class="hero"><div class="wrap">
<h1>Site map</h1>
<p class="lead">Every page. Three layers hold the site: the steps in order, the words one at a time, and the parts words are built from. The rest is on the teachers&rsquo; shelf.</p>
</div></section>
<section class="about"><div class="wrap"><ul class="smap-tree"><li><a href="index.html"><b>Home</b></a></li>{"".join(items)}</ul></div></section>""")


# Every major button on the home page (22 November 2026, Dante's list): the word walk first, then the rest.
# (href, name, one line, for teachers only)
# The path as chapters (29 November 2026, Dante: "it just feels like a website ... I want a sense that you walk in and the
# path walks you through, and you can jump off the path"). Seven chapters then, eight since the path grew to 40 steps on 1 December, nine since the reorder of 3 December (46 steps since four were added that afternoon), in the order orthographic mapping builds a word:
# sounds, letters, units and their jobs, the parts that carry meaning, the word in its family. The steps are the spine;
# everything else is a jump-off from a chapter, or sits on the teachers' shelf. This replaces the five bands of 25 November.
CHAPTERS = [(1, "ABC", "step 0, in three parts: the alphabet, the vowels, the consonant contrasts", None),
            (2, "Sounds and syllables", "steps 1 to 4", (1, 4)),
            (3, "Units", "steps 5 to 8", (5, 8)),
            (4, "Jobs across letters", "steps 9 to 12", (9, 12)),
            (5, "Morphemes", "steps 13 to 15", (13, 15)),
            (6, "Teams and units", "steps 16 to 27", (16, 27)),
            (7, "Longer words", "steps 28 to 32", (28, 32)),
            (8, "Families", "steps 33 to 38", (33, 38)),
            (9, "Words built from parts", "steps 39 to 47", (39, 47))]
CHAPTER = {n: name for n, name, _, _ in CHAPTERS}
CH_LETTER = {n: "ABCDEFGHIJKLMNOP"[n - 1] for n, _, _, _ in CHAPTERS}    # chapters were lettered from 3 December 2026; from 24 December they are named only, and ABC is Step 0 in three parts


def chapter_of(step): return next(n for n, _, _, r in CHAPTERS if r and r[0] <= step <= r[1])


HOME_BANDS = [   # (band, what it holds, [(href, name for teachers, name in Board view or None, one line, for teachers only)])
    ("Start here", "how the site works", [
        ("system.html", "How it fits together", None, "Sound, letter, part, word and sentence as one system.", True),
        ("progressions.html", "Steps", None, "All 47 steps in teaching order, on one page.", False),
        ("guide.html", "The tools", None, "The word walk, spelling, matrices, the parts dictionary, the marks and word studies: what each is and where it lives.", False),
        ("walk.html", "Word walk", None, "Look up any word and step through its marks one at a time, then its parts.", False),
        ("lists/index.html", "Spelling lists", None, "A list for each step and word family, each with a check.", True),
        ("explorations.html", "Collections", None, "Sets of words that belong together, each with the step it hangs from.", False),
        ("outliers.html", "Outliers", None, "Spellings that have no step yet, kept until they find a home.", False)]),
    ("1 ABC", "step 0, in three parts", [
        ("letters.html", "Step 0, part 1: the alphabet", None, "Letters, names and sounds, with a sound circle under each letter.", False),
        ("vowels.html", "Step 0, part 2: the vowels", None, "a, e, i, o, u and y: short against long, and every vowel sound.", False),
        ("contrasts.html", "Step 0, part 3: consonant contrasts", None, "Voice on or off, stop or flow, and where in the mouth.", False),
        ("letter-drill.html", "Letter drill", None, "See a letter, say its sound: A to Z, the steps' order, or shuffled.", False),
        ("teams.html", "Letter teams", None, "Digraphs and trigraphs in their colours, each with a key word, and a drill.", False),
        ("word-drill.html", "Word drill", None, "Each step's words and contrasts as a drill, easiest first.", False),
        ("sentence-drill.html", "Sentence drill", None, "Sentences to read aloud, from the simplest kind to the most built-up.", False),
        ("beam.html", "The beam", None, "A helping word on a beam, and the four things it can do.", False),
        ("spelling-drill.html", "Spelling drill", None, "Hear a word and a sentence, then spell it.", False),
        ("placement.html", "Finding a starting step", None, "A reading ladder and a spelling ladder to print.", False),
        ("tracker.html", "Tracker", None, "A spreadsheet to keep: each learner's reading step and spelling step.", False),
        ("notations.html", "The marks", None, "Each mark in the notation, shown on one word.", False)]),
    ("2 Sounds and syllables", "steps 1 to 4", [
        ("steps/01.html", "Steps 1 to 4", None, "Open and closed syllables, and the first prefixes.", False)]),
    ("3 Units", "steps 5 to 8", [
        ("steps/05.html", "Steps 5 to 8", None, "Two letters, one sound; the kernel words; the e after v.", False)]),
    ("4 Jobs across letters", "steps 9 to 12", [
        ("steps/09.html", "Steps 9 to 12", None, "The vault, the nice-nudge, vowel teams, r-controlled units.", False),
        ("silent-e.html", "Silent e", None, "From step 9: the history of the e, its jobs, and how far the rule holds.", True),
        ("studies/hope.html", "Hop, hope", None, "From step 9: a word study on the e at the end.", False)]),
    ("5 Morphemes", "steps 13 to 15", [
        ("steps/13.html", "Steps 13 to 15", None, "The seam, the box, and the e that drops.", False),
        ("parts.html", "Parts dictionary", "Parts", "Every part: prefixes, suffixes, roots and joins, with the words that use each.", False),
        ("elements.html", "The elements", None, "The periodic table sorted by where each name comes from, with each name taken apart.", False),
        ("trees.html", "Word trees", None, "Every family as a tree: the root at the bottom, each word growing from the word it is built on.", False),
        ("art-and-science.html", "The art and science of legomorphics", None, "How parts, word sums, families, word flows and matrices work.", False),
        ("derivations.html", "Word families", None, "The root families, grouped by what each root means, with word sums and a matrix for each.", False),
        ("ablaut.html", "What&rsquo;s that ablaut?", None, "A collection, read ahead from step 13: write, wrote, written.", False),
        ("fv.html", "From f to v", None, "A collection, read ahead from step 13: knife, knives; leaf, leaves.", False),
        ("people.html", "Wolf, woman, wife and werewolf", None, "A collection: Old English man, wif and wer.", False),
        ("french.html", "Spellings from French", None, "A collection: chef, unique, ballet.", False)]),
    ("6 Teams and units", "steps 16 to 27", [
        ("steps/16.html", "Steps 16 to 27", None, "Long vowels before two consonants, borrowed sounds, the vowel teams and their second sounds, silent letters, r-controlled units.", False)]),
    ("7 Longer words", "steps 28 to 32", [
        ("steps/28.html", "Steps 28 to 32", None, "Open and closed syllables in longer words, weak vowels, vowels that drop out, consonant + le.", False),
        ("syllables.html", "Where a syllable swoop ends", None, "What we do when syllables and morphemes don't line up, and why.", True),
        ("studies.html", "Word studies", None, "Presentations for learners: one word family per deck.", False)]),
    ("8 Families", "steps 33 to 38", [
        ("steps/33.html", "Steps 33 to 38", None, "Compounds, contractions, the th and wh words, -y and -ly, un- and re-, -ful and -less.", False),
        ("contractions.html", "Contractions", None, "From step 34: the vowel squeezed out, the apostrophe in its place.", False),
        ("surprising.html", "Surprising connections", None, "Words from one root that no longer look related.", False)]),
    ("9 Words built from parts", "steps 39 to 47", [
        ("steps/39.html", "Steps 39 to 47", None, "Prefixes that keep or change their spelling, the suffixes, ti, ci and si, tu and su, ph, ch and ps, and ough.", False)]),
    ("Sentences", "words working together", [
        ("gym.html", "Sentence gym", "Gym", "Build sentences from each step&rsquo;s words.", False)]),
    ("For teachers", "to print, present and look up", [
        ("presentations.html", "Teacher presentations", None, "The staff series and single-concept decks, with handouts.", True),
        ("instructions.html", "To print and present", None, "Presentations, word cards and morpheme cards.", True),
        ("connections.html", "Programs and word lists", None, "How the steps line up with UFLI, Dolch and the Early Literacy Profile.", True),
        ("explanations.html", "Reasons and sources", None, "Definitions, the notation&rsquo;s name, credits, and open marking decisions.", True)]),
]
# An unlisted page (the gym, hidden again 26 November 2026) leaves its band, and a band left empty goes.
HOME_BANDS = [(b, w, [t for t in ts if t[0] not in UNLISTED]) for b, w, ts in HOME_BANDS]
HOME_BANDS = [x for x in HOME_BANDS if x[2]]
HOME_TILES = [t for _, _, ts in HOME_BANDS for t in ts]   # the All pages menu reads them in the same order
# The All pages menu (3 December 2026): the same order, with the three alphabet pages on one line and the single
# collections left to the Collections page, so the menu is short enough to scan.
_ABC = {"letters.html", "vowels.html", "contrasts.html"}
_ONE_COLLECTION = {"ablaut.html", "fv.html", "people.html", "french.html", "contractions.html", "surprising.html"}
# The path, with the lesson matrix, comes first: it was reachable only from the home page (3 December 2026).
MENU_TILES = [("tools.html", "The path", None, "The lesson matrix: every lesson as a row, with its contrasts, lists, families and collections.", False)]
for _t in HOME_TILES:
    if _t[0] in _ONE_COLLECTION: continue
    if _t[0] in _ABC:
        if _t[0] == "letters.html": MENU_TILES.append(("tools.html#ch-1", "ABC", None, "The alphabet, the vowels and the consonant contrasts.", False))
        continue
    MENU_TILES.append(_t)


# The home page shows the header's groups, each with its pages and one line (Dante's ruling on the map of the site,
# 21 December 2026: "Show the header's groups on it, each with its pages and one line"). The lines are written for
# this list; a page in NAV_GROUPS with no line here stops the build.
HOME_LINES = {
    "start.html": "Three routes of four pages, by who you are.",
    "tools.html": "Every chapter and tool in one grid.",
    "progressions.html": "The steps of the path, in order.",
    "placement.html": "A reading ladder and a spelling ladder to print.",
    "guide.html": "What each tool is and how to use it.",
    "letters.html": "The letters as tiles, with a sound circle under each.",
    "vowels.html": "Short against long, and the step where each vowel spelling arrives.",
    "contrasts.html": "Voiced against unvoiced, and where each consonant is made in the mouth.",
    "teams.html": "The common two-letter and three-letter units, each with a key word.",
    "notations.html": "Each mark of the notation, drawn on one word.",
    "walk.html": "Look up a word and walk through it, one move at a time.",
    "lists/index.html": "A list to print for every step and family.",
    "explorations.html": "Sets of words that belong together, such as wolf and wolves.",
    "outliers.html": "Spellings that have no step yet.",
    "parts.html": "Every prefix, suffix, root and base, with the words that have it.",
    "parts.html#flows": "The parts with the most words, drawn as flows.",
    "derivations.html": "The root families, grouped by what each root means.",
    "trees.html": "Each family as a tree, a word growing from the word it is built on.",
    "elements.html": "The periodic table, with each name taken apart.",
    "constructions.html": "How a sentence is built, and how a claim turns into a question.",
    "sentence-drill.html": "Sentences to read aloud, easiest first.",
    "beam.html": "A helping word and the four things it can do.",
    "contractions.html": "Contractions, and the apostrophe that marks what was left out.",
    "studies.html": "One family of words per deck, for learners.",
    "presentations.html": "The staff series and decks on single ideas, with handouts.",
    "tents.html": "Parts on cards that stand up, eight to a page.",
    "cards.html": "Printable cards for the Early Literacy Profile and Dolch words.",
    "letter-drill.html": "See a letter, say its sound.",
    "word-drill.html": "Each step&rsquo;s words and contrasts, easiest first.",
    "spelling-drill.html": "Hear a word, then spell it.",
    "tracker.html": "A spreadsheet for each learner&rsquo;s reading step and spelling step.",
    "word-lists.html": "Where the Early Literacy Profile words come from in Dolch&rsquo;s lists.",
    "ufli.html": "Where UFLI&rsquo;s lessons meet the steps.",
    "explanations.html": "Definitions, the articles, and credits.",
    "system.html": "The terms from sound to meaning, and how each fits the others.",
}


def home_map():
    out = ['<section class="about home-map" id="here"><div class="wrap"><h2>What is here</h2><div class="hm-groups">']
    for gid, label, t_only, items, _ in NAV_GROUPS:
        lis = []
        for href, name, t in items:
            assert href in HOME_LINES, f"the home page has no line for {href}"
            lis.append(f'<li{" class=t-only" if t else ""}><a href="{href}">{name}</a><span>{HOME_LINES[href]}</span></li>')
        out.append(f'<div class="hm-group{" t-only" if t_only else ""}"><h3>{label}</h3><ul>{"".join(lis)}</ul></div>')
    out.append('</div></div></section>')
    return "".join(out)


def home_grid(matrix=""):
    """The home page's buttons in bands, least complex to most, each band's theme on its left (25 November 2026)."""
    def tile(h, n, board, line, t):
        name = f'<span class="t-only">{n}</span><span class="s-only">{board}</span>' if board else n
        return (f'<a class="door-tile{" t-only" if t else ""}" href="{h}">'
                f'<span class="dn">{name}</span><span class="pw">{line}</span></a>')
    bands = "".join(
        f'<section class="hb{" t-only" if all(x[4] for x in ts) else ""}" id="{("ch-" + band[0]) if band[0].isdigit() else band.lower().replace(" ", "-")}" aria-label="{band}"><div class="hb-side"><b>{band}</b><span class="t-only">{what}</span></div>'
        f'<div class="hb-tiles">{"".join(tile(*x) for x in ts)}</div></section>' for band, what, ts in HOME_BANDS
        if not band[0].isdigit() and band != "Start here")
    import path as _path                      # 29 November 2026: the chapters are the lesson matrix now
    # the matrix comes first on the path page, above the Start here tiles (15 December 2026)
    return f'{matrix}<nav class="home-grid" aria-label="The site">{_path.start_band()}</nav><nav class="home-grid" aria-label="For teachers">{bands}</nav>'


def door_grid(order=None):
    """The four primary buttons for the top of the home page (21 November 2026): the three layers and For teachers, alike.
    Every other page has them in the bar above (header_parts)."""
    return '<nav class="door-grid home-doors" aria-label="Doors">' + "".join(
        f'<a class="door-tile{" t-only" if sw is None else ""}" href="{slug}.html"><span class="dn">{name}</span>'
        f'{f"<span class=sn>{sw}</span>" if sw else ""}<span class="pw t-only">{plain}</span></a>'
        for slug, name, _, plain, sw in ([DOOR[k] for k in order] if order else DOORS)) + '</nav>'


def doors_section():
    """The way in on the home page until 21 November 2026: the three layers, then the teachers' shelf."""
    out = []
    for n, (slug, name, _, plain_words, sw) in enumerate(DOORS, 1):
        num = f'<span class="ln">{n}</span>' if sw else ""
        out.append(f'<a class="door-tile{" t-only shelf" if sw is None else ""}" href="{slug}.html">{num}<span class="dn">{name}</span>{f"<span class=sn>{sw}</span>" if sw else ""}'
                   f'<span class="pw t-only">{plain_words}</span></a>')
    return f"""<section class="doors-home" id="doors-home" aria-labelledby="doors-h"><div class="wrap">
<h2 id="doors-h"><span class="t-only">Three layers</span><span class="s-only">Pick one</span></h2>
<p class="sub t-only">Legomorphic Notation is a language for teaching spelling and reading, for a teacher to use with learners. Learn it in order in Steps, look up any word in Words, and see what words share in Parts.</p>
<div class="door-grid">{"".join(out)}</div>
</div></section>"""


# ------------------------------------------------------------------ search
def write_search(OUT, X):
    recs, seen = [], set()
    def add(t, l, u, s="", k="", teacher=False):
        key = (t, l.lower(), u)
        if key in seen: return
        seen.add(key)
        r = {"t": t, "l": l, "u": u}
        if s: r["s"] = s
        if k: r["k"] = k
        if teacher: r["x"] = 1
        recs.append(r)
    strip = lambda s: re.sub(r"<[^>]+>", "", html.unescape(s))
    # words on the path, at the first step that has them
    where = {}
    for st in X["STEPS"]:
        for g in X["groups_of"](st["words_md"]):
            for w in g: where.setdefault(w, []).append(st["n"])
    for w, ns in sorted(where.items()):
        add("word", w, f"steps/{ns[0]:02d}.html#{word_id(w)}", "Step " + ", ".join(str(n) for n in ns[:3]) + ("…" if len(ns) > 3 else ""))
    for st in X["STEPS"]:                    # contrast words that are on no step's own list
        for item in (st.get("contrast_md") or "").replace("*", "").split(","):
            for w in (x.strip() for x in item.split("/")):
                if w and w not in where: add("word", w, f"steps/{st['n']:02d}.html", f"Step {st['n']}, contrast")
    # Words on the lists but not the path land on their place in the word lists' table, which holds every ELP word and
    # Dolch's 220, or, for Dolch's nouns, on the coded side of their card in the noun set: ten cards a sheet, each sheet a
    # plain page and then its coded page (build_dolch_cards.py)
    elp_of, dolch_of = {}, {w: "Dolch " + l["name"].lower() for l in X["dolch"]["levels"] for w in l["words"]}
    for n, L in X["elp"]["lists"].items():
        for w in L["words"]: elp_of.setdefault(w, f"ELP list {n}")
    nouns = X["dolch"]["nouns"]
    from pypdf import PdfReader
    cards = OUT / "cards" / "dolch-word-cards-nouns.pdf"
    assert len(PdfReader(str(cards)).pages) == 2 * -(-len(nouns) // 10), "the noun cards' pages have changed"
    for w in sorted(X["list_words"]):
        if w in where: continue
        if w in elp_of or w in dolch_of:
            add("word", w, f"word-lists.html#{word_id(w)}", ", ".join(x for x in (elp_of.get(w), dolch_of.get(w)) if x), teacher=True)
        else:
            add("word", w, f"cards/dolch-word-cards-nouns.pdf#page={2 * (nouns.index(w) // 10) + 2}", "Dolch noun, word cards", teacher=True)
    for w, *_ in X["morph"]:   # the family on Explorations
        if w not in where: add("word", w, f"explorations.html#{word_id(w)}", "Collections")
    for w, u, label in X.get("roots", []):   # the families' words
        if w not in where: add("word", w, u, label)
    P = X.get("parts")
    if P:
        for w, d in P["sums"].items():           # every other analysed word: its walk if it's marked, else its place in Parts
            if P["marked"](w): add("word", w, "walk.html?w=" + w, "Words")
        import elements                           # every element name: its card on the table (21 December 2026)
        have = {r["l"] for r in recs if r["t"] == "word"}
        for z, v in elements.E.items():
            if v[1] not in have: add("word", v[1], f"elements.html?z={z}", "The elements"); have.add(v[1])
        for w, d in P["sums"].items():           # a word with a sum and no marks: the Parts dictionary, searched for it
            if w not in have: add("word", w, "parts.html?q=" + w, "Parts dictionary")
        seen_words = {r["l"] for r in recs if r["t"] == "word"}
        for w in X.get("auto_codes", {}):        # words marked by rule (auto_mark.py): their walk
            if w not in seen_words: add("word", w, "walk.html?w=" + w, "Words, marked by rule")
        for k, u, s in P["search"]: add("part", k, u, s)
    for st in X["STEPS"]:
        words = " ".join(w for g in X["groups_of"](st["words_md"]) for w in g)
        add("step", f"Step {st['n']}: {X['plain'](st['title'])}", f"steps/{st['n']:02d}.html", st["band"],
            k=words + " " + X["plain"](st.get("marks", "")) + " " + X["plain"](st.get("contrast_md", "") or ""))
    for name, what, w, m in X["KEY"]:
        add("mark", name, "notations.html#" + mark_id(name), f"drawn on {w}", k=strip(what))
    for term, anchor in X["terms"]:
        add("term", term, "definitions.html#" + anchor, "Definitions", teacher=True)
    import roots
    for t, u, s, k in roots.SECTIONS: add("page", t, u, s, k=k, teacher=True)   # sections worth finding by name
    for p, d, t, s in X["pages"]:
        if p.startswith("steps/") or p in UNLISTED: continue
        add("page", t, p, DOOR[d][1] if d and p != f"{d}.html" else "", k=s, teacher=d in TEACHERS and p not in BOARD_OK)
    for r in recs:                                         # search results are written as plain text: no HTML names for letters (21 December 2026)
        if isinstance(r, dict):
            for k_, v_ in r.items():
                if isinstance(v_, str) and k_ != "u": r[k_] = html.unescape(v_)
    (OUT / "search.json").write_text(json.dumps(recs, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return len(recs)


def mark_id(name): return "mark-" + re.sub(r"[^a-z]+", "-", name.lower()).strip("-")


def word_id(w):
    """The id a word's figure or entry carries, so a search lands on the word itself: w-don_t for don't, w-i for I.
    The apostrophe is kept as an underscore (18 December 2026, Dante: the word drill showed it's, marked, over a
    sentence about its). With the apostrophe dropped, its and it's shared one id and one walk file, and the later
    word overwrote the earlier. The same held for were and we're, well and we'll, shell and she'll, ill and I'll."""
    return "w-" + re.sub(r"[^a-z0-9_]+", "-", w.lower().replace("’", "_").replace("'", "_")).strip("-")


# ------------------------------------------------------------------ breadcrumbs, the current door, and teachers' pages
def door_label(d):
    """A door's name, with its short word beside it for student view (a teachers' door has none)."""
    return DOOR[d][1]


# Where a page sits (29 November 2026): the path in order, and the pages that are jump-offs from a step or a chapter.
PATH = (["tools.html", "guide.html", "letters.html", "vowels.html", "contrasts.html"]
        + [f"steps/{n:02d}.html" for n in range(1, 48)] + ["derivations.html"])
PATH_NAME = {"tools.html": "The path", "guide.html": "The tools", "progressions.html": "Steps", "derivations.html": "Word families",
             "letters.html": "Step 0.1: the alphabet", "vowels.html": "Step 0.2: the vowels", "contrasts.html": "Step 0.3: consonant contrasts"}
# a jump-off: the step it comes from (a number), or the page it sits behind
JUMPS = {"silent-e.html": 9, "syllables.html": 28, "studies/hope.html": 9, "fv.html": 25, "fv-grid.html": "fv.html", "studies/fv.html": 13,
         "studies/voice.html": "contrasts.html", "studies/one.html": 33, "studies/music.html": 44, "teams.html": 5, "letter-drill.html": "letters.html", "trees.html": "parts.html", "elements.html": "derivations.html", "sentence-drill.html": "word-drill.html", "beam.html": "sentence-drill.html", "word-drill.html": "progressions.html", "spelling-drill.html": "progressions.html", "placement.html": "progressions.html", "tracker.html": "progressions.html", "notations.html": "guide.html", "system.html": "tools.html", "progressions.html": "tools.html",
         "walk.html": "guide.html", "lists/index.html": "guide.html", "studies/phonesthemes.html": 6, "studies/protect.html": 13, "studies/education.html": 15,
         "studies/sign.html": 24, "studies/form.html": 39, "studies/spek.html": 42, "studies/leg.html": 40, "studies/per.html": 42, "ablaut.html": 29, "people.html": 25, "french.html": 47, "parts.html": 13, "contractions.html": 34, "surprising.html": "derivations.html",
         "studies.html": "guide.html", "explorations.html": "tools.html", "outliers.html": "explorations.html", "about.html": "system.html"}


def chapter_strip(p, pages, up):
    """The strip under the header that says where a page sits: back and next along the path with the chapter between,
    or, for a jump-off, the way back to the step it came from."""
    title = {p2: t2 for p2, _, t2, _ in pages}
    def name(q):
        if q.startswith("steps/"): return f"Step {int(q[6:8])}"
        return PATH_NAME.get(q) or html.escape(title.get(q, q).split(":")[0])
    def chap(q):
        if q.startswith("steps/"): return chapter_of(int(q[6:8]))
        return {"letters.html": 1, "vowels.html": 1, "contrasts.html": 1, "derivations.html": 7}.get(q)
    if p in PATH:
        i = PATH.index(p); c = chap(p)
        back = f'<a class="cb" href="{up}{PATH[i - 1]}">&larr; {name(PATH[i - 1])}</a>' if i else '<span class="cb"></span>'
        nxt = f'<a class="cn" href="{up}{PATH[i + 1]}">{name(PATH[i + 1])} &rarr;</a>' if i + 1 < len(PATH) else f'<a class="cn" href="{up}teachers.html">For teachers &rarr;</a>'
        mid = (f'<a class="cc" href="{up}tools.html#ch-{c}">Chapter: {CHAPTER[c]}</a>' if c
               else f'<a class="cc" href="{up}tools.html">Start here</a>')
        return f'<nav class="chap" aria-label="Where this page sits"><div class="wrap">{back}{mid}{nxt}</div></nav>'
    j = JUMPS.get(p) or (("derivations.html") if p.startswith("roots/") else None)
    if j is None: return ""
    if isinstance(j, int):
        c = chapter_of(j)
        return (f'<nav class="chap jump" aria-label="Where this page sits"><div class="wrap"><a class="cb" href="{up}steps/{j:02d}.html">&larr; Back to step {j}</a>'
                f'<a class="cc" href="{up}tools.html#ch-{c}">A jump-off from the chapter {CHAPTER[c]}</a><span class="cn"></span></div></nav>')
    c = chap(j)
    mid = f'<a class="cc" href="{up}tools.html#ch-{c}">Part of the chapter {CHAPTER[c]}</a>' if c else '<span class="cc"></span>'
    return (f'<nav class="chap jump" aria-label="Where this page sits"><div class="wrap"><a class="cb" href="{up}{j}">&larr; Back to {name(j)}</a>'
            f'{mid}<span class="cn"></span></div></nav>')


def finish(OUT, pages):
    """Every page built: put its breadcrumb where header() left <!--crumbs-->, mark its door as the current one, and
    tell a student who lands on a teachers' page that it's for teachers."""
    done = 0
    for p, d, t, s in pages:
        f = OUT / p
        if not f.exists(): continue
        src = f.read_text(encoding="utf-8")
        if "<!--crumbs-->" not in src: continue
        up = "../" * p.count("/")
        trail = []
        if p != "index.html":
            trail.append(f'<li><a href="{up}index.html">Home</a></li>')
            if d and p != f"{d}.html":
                trail.append(f'<li><a href="{up}{d}.html">{door_label(d)}</a></li>')
            if p in SHELF_PARENT:                                  # a page behind one of the four teachers' doors
                pp = SHELF_PARENT[p]; pt = next(t2 for p2, _, t2, _ in pages if p2 == pp)
                trail.append(f'<li><a href="{up}{pp}">{html.escape(html.unescape(pt))}</a></li>')
            elif p in WORDS_PARENT:
                trail.append(f'<li><a href="{up}{WORDS_PARENT[p]}">Collections</a></li>')
            if p.startswith("lists/ufli-"):
                trail.append(f'<li><a href="{up}connections.html">Programs and word lists</a></li><li><a href="{up}ufli.html">UFLI Foundations</a></li>')
            elif p.startswith("lists/") and p != "lists/index.html":
                trail.append(f'<li><a href="{up}lists/index.html">Legomorphic spelling</a></li>')
            here = door_label(d) if d and p == f"{d}.html" else html.escape(html.unescape(t.split(":")[0] if p.startswith("steps/") else t))
            if p.startswith("lists/") and t.startswith("Spelling list: "):
                here = t[len("Spelling list: "):].split(":")[0]
            if p.startswith("lists/") and p.endswith("-check.html"):
                lt = next((t2 for p2, _, t2, _ in pages if p2 == p[:-11] + ".html"), "")
                trail.append(f'<li><a href="{up}{p[:-11]}.html">{lt[len("Spelling list: "):].split(":")[0]}</a></li>')
                here = "Check"
            trail.append(f'<li aria-current="page">{here}</li>')
        crumbs = f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(trail)}</ol></nav>' if trail else ""
        notice = ""
        if d in TEACHERS and p not in BOARD_OK:
            notice = (f'<div class="for-teachers s-only"><div class="wrap"><p>This page is all details, so the board has nothing to show. To read it, pick Details at the top '
                       f'of the page, or go <a href="{up}index.html">back to the start</a>.</p></div></div>')
        src = src.replace("<!--crumbs-->", crumbs, 1).replace("<!--after-head-->", notice + chapter_strip(p, pages, up), 1)
        # Every drawn word walks (29 November 2026): outside the steps, which tag their own figures, and the decks and
        # the Word walk page, where a tap already means something, a marked word with a drawing opens the pop-up walk.
        if not p.startswith(("steps/", "studies/", "tents/", "cards/", "sessions/")) and p not in ("walk.html", "gym.html") and 'dialog class="pwalk"' not in src:
            import popwalk
            hit = []
            def tag(m):
                w = m.group(2)
                if not (OUT / "walk" / f"{word_id(w)}.json").exists(): return m.group(0)
                hit.append(w)
                return f'<svg class="nz wk" data-walk="{word_id(w)}" data-w="{html.escape(w)}" tabindex="0"{m.group(1)} aria-label="{w}, marked"'
            src = re.sub(r'<svg class="nz"([^>]*?) aria-label="([a-z\'’-]+), marked"', tag, src)
            if hit and "</body>" in src:
                src = src.replace("</body>", f"{popwalk.DIALOG}\n{popwalk.SCRIPT}\n</body>", 1)
        if 'class="mtx' in src and 'dialog class="pwalk"' not in src and "</body>" in src:      # a flow's built word opens the pop-up too (1 December 2026)
            import popwalk
            src = src.replace("</body>", f"{popwalk.DIALOG}\n{popwalk.SCRIPT}\n</body>", 1)
        # the header lights the group the page belongs to, and the page's own line in that group's list
        g = nav_group(p, d)
        if g: src = src.replace(f'data-g="{g}">', f'data-g="{g}" data-here>', 1)
        src = src.replace(f'data-ni="{p}">', f'data-ni="{p}" aria-current="page">', 1)
        f.write_text(src, encoding="utf-8")
        done += 1
    return done
