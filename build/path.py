"""The lesson matrix, the ABC pages and the guide to the site's tools (29 November 2026).

Dante, after the site became a path of seven chapters: chapter 1 is ABC (A the alphabet, B the vowels, C the consonant
contrasts); contrasts and clusters organize everything; the 47 steps are the rows of one lesson matrix, and the columns
are what goes with each step: its contrast, a word study, a spelling list, a family with its matrix, an exploration,
and teaching notes. A cell with nothing in it yet says so in Details, so the gaps can be seen and filled a few at a
time. Each tool that runs through the site (the word walk, spelling, matrices, the dictionary of parts, the marks, word
studies) gets an introduction: what it is, how to use it, and where it turns up.

The placements in STUDY, FAMILY, EXPLORE and NOTES are a first, rough sorting of what was already built. Move a page
by moving its line."""
import html, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent

# ------------------------------------------------------------------ what goes with each row
ABC = [("A", "letters.html", "The alphabet", "*name/sound*"),
       ("B", "vowels.html", "The vowels", "*short/long*"),
       ("C", "contrasts.html", "Consonant contrasts", "*voiced/unvoiced, stop/flow*")]
STUDY = {"C": [("studies/voice.html", "Voiced and unvoiced")],
         6: [("studies/phonesthemes.html", "Sound and meaning")],
         9: [("studies/hope.html", "Hop, hope")],
         13: [("studies/protect.html", "Protect"), ("studies/fv.html", "From f to v")],
         15: [("studies/education.html", "Education")],
         24: [("studies/sign.html", "Sign")],
         33: [("studies/one.html", "One")],
         39: [("studies/form.html", "Form")],
         40: [("studies/leg.html", "Legend")], 44: [("studies/music.html", "Music and magic")],
         42: [("studies/spek.html", "A special species"), ("studies/per.html", "Experiment")]}
FAMILY = {9: [("skribh", "scribe, script")], 10: [("plat", "place, plate")], 12: [("ar", "art, arm")], 13: [("steg", "tect")], 15: [("deuk", "duce, duct"), ("med", "mod, med"), ("hope", "hope"), ("code", "code")],
          19: [("leuk", "lumin, luc")], 21: [("aug", "author")], 23: [("leubh", "believe, belief, love")], 24: [("sign", "sign"), ("gno", "know, cogn")], 25: [("skei", "sci")], 29: [("human", "human")],
          33: [("oino", "one, any, uni"), ("manu", "man, woman")], 35: [("tong", "think, thought, thank"), ("to", "the, this, then"), ("kwo", "who, what, where")], 36: [("sker", "share, sharp, short"), ("hap", "hap")], 37: [("ne", "no, not, un-")],
          39: [("form", "form"), ("sta", "stand, stant, sist"), ("gene", "nat, gener, kin")], 40: [("men", "mind, ment, music"), ("magh", "may, might, magic"), ("werg", "work, wright, organ"), ("kent", "centre, concentrate"), ("bheu", "be, build, fut"), ("leg", "leg, lect"), ("ghend", "hend, hens"), ("port", "port, fare")],
          42: [("akwa", "aqua, aquarium, aqueduct"), ("bher", "fer, bear, birth"), ("dhe", "fact, fect, fic, do"), ("weid", "vis, vide, view, wit"), ("ster", "struct, strue"), ("spek", "spec, spect"), ("per", "peri, pert"), ("reg", "rect, reg, rule")], 45: [("ei", "it"), ("dei", "di, journ, div"), ("sem", "simil, semble"), ("plek", "plic, ply, ploy, plex"), ("wel", "volve, volut"), ("pera", "pare, parent"), ("ger", "greg"), ("kleu", "clude, clus")],
          47: [("ked", "cede, ceed, cess"), ("krei", "cret, cern"), ("rep", "rap, rapt, rept"), ("repc", "reptile")]}
# Collections (1 December 2026, Dante): sets of words that pull together things from several steps: wolf, wolves, knife,
# knives; this, that, these, those. They stay out of the steps. Each hangs from the step where its last word becomes
# readable (coverage.route_step), and the earlier steps that teach part of it link forward to it, because a teacher can
# read a collection aloud before its learners can. One list, used by the lesson matrix, the step pages and the
# Collections page (explorations.html). (href, name, what is in it, its step, the steps that link forward to it)
COLLECTIONS = [
    ("lists/phonesthemes.html", "Phonesthemes", "Words that share a first cluster and a kind of meaning: <i>gl</i> in <i>glow</i>, <i>gleam</i>, <i>glitter</i>.", 6, []),
    ("lists/say-pay-lay.html", "say, pay, lay", "<i>said</i>, <i>paid</i>, <i>laid</i>: three words that turn ay to ai before d.", 20, [11, 18]),
    ("ablaut.html", "What’s that ablaut?", "The vowel changes to mark time: <i>sing</i>, <i>sang</i>, <i>sung</i>; <i>drive</i>, <i>drove</i>, <i>driven</i>.", 29, [13, 24]),
    ("fv.html", "From f to v", "<i>wolf</i>, <i>wolves</i>; <i>wife</i>, <i>wives</i>; <i>knife</i>, <i>knives</i>; <i>leaf</i>, <i>leaves</i>; <i>half</i>, <i>halves</i>.", 25, [13, 18, 24]),
    ("people.html", "Wolf, woman, wife and werewolf", "Old English <i>man</i>, <i>wif</i> and <i>wer</i>, and the words they are still in.", 25, [13, 17]),
    ("contractions.html", "Contractions", "Two words join: the vowel is squeezed out and the apostrophe takes its place.", 34, []),
    ("lists/this-that-then.html", "this, that, these, those, then, there", "A closed set of words that point, all starting with th.", 35, [5, 9]),
    ("surprising.html", "Surprising connections", "Words from one root that no longer look related.", 42, []),
    ("french.html", "Spellings from French", "<i>chef</i>, <i>machine</i>; <i>unique</i>, <i>antique</i>; <i>ballet</i>, <i>bouquet</i>.", 47, [5]),
]
TOOLS = {5: [("teams.html", "Letter teams")], 11: [("teams.html", "Letter teams")]}     # not collections, but in the same column
EXPLORE = {}
for _h, _n, _l, _at, _fwd in COLLECTIONS:
    EXPLORE.setdefault(_at, []).append((_h, _n))
    for _s in _fwd: EXPLORE.setdefault(_s, []).append((_h, f"{_n} (at step {_at})"))
for _s, _v in TOOLS.items(): EXPLORE.setdefault(_s, []).extend(_v)
NOTES = {9: [("silent-e.html", "Silent e")], 28: [("syllables.html", "Where a syllable swoop ends")]}
SPELL = {1: "open-or-closed", 15: "the-e-drops", 35: "this-that-then"}       # a step whose list has a name of its own
COLS = [("Contrasts", False), ("Word study", False), ("Spelling", False), ("Family and matrix", False),
        ("Collections", False), ("Teaching notes", True)]


def _links(items, up=""):
    return "<br>".join(f'<a href="{up}{h}">{html.escape(n)}</a>' for h, n in items)


def _cells(key, contrast, slugs, up=""):
    """The six cells that go with a row: each is HTML, or "" where nothing is built yet."""
    spell = ""
    if isinstance(key, int):
        s = SPELL.get(key) or f"step-{key:02d}"
        if s in slugs: spell = f'<a href="{up}lists/{s}.html">List</a> &middot; <a href="{up}lists/{s}-check.html">Check</a>'
    fam = "<br>".join(f'<a href="{up}roots/{s}.html">{html.escape(n)}</a>' for s, n in FAMILY.get(key, []))
    return [contrast, _links(STUDY.get(key, []), up), spell, fam, _links(EXPLORE.get(key, []), up), _links(NOTES.get(key, []), up)]


def _contrast(s, MORE, md):
    c = (s.get("contrast_md") or "").strip()
    if c: return md(c)
    pairs = (MORE.get(str(s["n"])) or {}).get("pairs") or []
    return "<i>" + ", ".join("/".join(html.escape(w) for w in p) for p in pairs[:2]) + "</i>" if pairs else ""


def matrix(STEPS, MORE, md, slugs, chapters):
    """The lesson matrix for the path page: ABC and the 47 steps down the side, what goes with each across."""
    gap = '<span class="lm-gap t-only">to build</span>'
    def row(key, href, name, cells):
        tds = "".join(f'<td class="{"t-only" if t else ""}" data-col="{html.escape(c)}">{x or gap}</td>' for (c, t), x in zip(COLS, cells))
        return f'<tr><th scope="row"><a href="{href}"><b>{key}</b><span>{name}</span></a></th>{tds}</tr>'
    import doors
    letter = lambda n: doors.CH_LETTER[n]
    out = []
    for n, cname, what, rng in chapters:
        out.append(f'<tr class="lm-ch" id="ch-{n}"><th colspan="{len(COLS) + 1}" scope="colgroup"><b>{cname}</b><span class="t-only">{what}</span></th></tr>')
        if rng is None:
            for i, (k, href, name, con) in enumerate(ABC, 1): out.append(row(f"0.{i}", href, name, _cells(k, md(con), slugs)))
        else:
            for s in STEPS:
                if rng[0] <= s["n"] <= rng[1]:
                    out.append(row(s["n"], f'steps/{s["n"]:02d}.html', md(s["title"]), _cells(s["n"], _contrast(s, MORE, md), slugs)))
    head = "".join(f'<th scope="col" class="{"t-only" if t else ""}">{c}</th>' for c, t in COLS)
    # The same rows as a scope and sequence for the teacher (27 December 2026). Dante: the steps are a structure for the
    # learner that the teacher guides, and he asked where the teacher's scope and sequence goes. Ruling: one matrix, a
    # second view of it, so nothing is kept in step by hand. Every cell is read from the step's own data.
    import ast
    def plist(v, most=99):
        if isinstance(v, str):
            try: v = ast.literal_eval(v)
            except Exception: v = [v] if v.strip() else []
        v = list(v or [])
        return ", ".join(f"<i>{html.escape(x)}</i>" for x in v[:most]) + (" and others" if len(v) > most else "")
    def srow(key, href, name, cells):
        return f'<tr><th scope="row"><a href="{href}"><b>{key}</b><span>{name}</span></a></th>' + "".join(f"<td>{c or '&nbsp;'}</td>" for c in cells) + "</tr>"
    ABC_SS = {"A": ("the 26 letters, by name and by sound", "sound circle"), "B": ("a, e, i, o, u and y, short against long", "short, long"),
              "C": ("the consonants in pairs: voiced or unvoiced, stop or flow", "sound circle")}
    ss = []
    for n, cname, what, rng in chapters:
        ss.append(f'<tr class="lm-ch"><th colspan="6" scope="colgroup"><b>{cname}</b><span>{what}</span></th></tr>')
        if rng is None:
            for i, (k, href, name, con) in enumerate(ABC, 1):
                ss.append(srow(f"0.{i}", href, name, [ABC_SS[k][0], md(con), ABC_SS[k][1], "", ""]))
        else:
            for s in STEPS:
                if rng[0] <= s["n"] <= rng[1]:
                    slug = SPELL.get(s["n"]) or f'step-{s["n"]:02d}'
                    chk = f'<a href="lists/{slug}-check.html">Check</a>' if slug in slugs else ""
                    ss.append(srow(s["n"], f'steps/{s["n"]:02d}.html', md(s["title"]), [plist(s.get("words"), 8), _contrast(s, MORE, md), md(s.get("marks") or ""), plist(s.get("parts")), chk]))
    return f"""<section class="lm-wrap" id="matrix" aria-labelledby="lm-h">
<h2 id="lm-h">The lesson matrix</h2>
<div class="lm-views t-only" role="group" aria-label="Two views of the lesson matrix"><button type="button" aria-pressed="true" data-lm="with">What goes with each lesson</button><button type="button" aria-pressed="false" data-lm="scope">Scope and sequence</button></div>
<div id="lm-with">
<p class="sub t-only">Each row is a lesson. Read across for what goes with it: a contrast, a word study, a spelling list, a family and a collection. A cell marked <i>to build</i> has nothing in it yet.</p>
<div class="lm-scroll" tabindex="0" role="region" aria-label="The lesson matrix, scrolls sideways"><table class="lm">
<thead><tr><th scope="col">Lesson</th>{head}</tr></thead>
<tbody>{"".join(out)}</tbody></table></div>
</div>
<div id="scope" class="t-only">
<p class="sub">The same lessons, read as a scope and sequence for the teacher: what each lesson teaches, in the order it is taught. The words are the ones the lesson is taught on, the contrast is the pair that shows what is new, the marks are those the lesson uses, and the parts are the prefixes and suffixes it meets. Each lesson assumes the ones above it. Every cell is read from the lesson&rsquo;s own page, so this table cannot drift from the lessons.</p>
<div class="lm-scroll" tabindex="0" role="region" aria-label="Scope and sequence, scrolls sideways"><table class="lm lm-ss">
<thead><tr><th scope="col">Lesson</th><th scope="col">Taught on</th><th scope="col">Contrast</th><th scope="col">Marks</th><th scope="col">Parts</th><th scope="col">Check</th></tr></thead>
<tbody>{"".join(ss)}</tbody></table></div>
</div>
<script>(function(){{
  var a = document.getElementById('lm-with'), b = document.getElementById('scope'), bs = [].slice.call(document.querySelectorAll('.lm-views button')); if (!a || !b) return;
  function show(k) {{ a.hidden = k === 'scope'; b.hidden = k !== 'scope'; bs.forEach(function (x) {{ x.setAttribute('aria-pressed', x.getAttribute('data-lm') === k ? 'true' : 'false'); }}); }}
  bs.forEach(function (x) {{ x.addEventListener('click', function () {{ var k = x.getAttribute('data-lm'); show(k); if (history.replaceState) history.replaceState(null, '', k === 'scope' ? '#scope' : '#matrix'); }}); }});
  function fromHash() {{ show(location.hash === '#scope' ? 'scope' : 'with'); if (location.hash === '#scope') document.getElementById('matrix').scrollIntoView({{block: 'start'}}); }}
  window.addEventListener('hashchange', fromHash); fromHash();
}})();</script>
</section>"""


def step_row(n, slugs):
    """On a step page: the rest of the step's row, so its list, study, family and collections are one click away."""
    names = [c for c, _ in COLS]
    cells = _cells(n, "", slugs, "../")
    bits = [f'<span class="{"t-only" if COLS[i][1] else ""}"><b>{names[i]}</b> {x.replace("<br>", " &middot; ")}</span>' for i, x in enumerate(cells) if x]
    return (f'<nav class="step-row" aria-label="With this step">{"".join(bits)}'
            f'<a class="sr-all" href="../tools.html#matrix">The lesson matrix</a></nav>')


def start_band():
    """Start here, on the path page: a button for each tool that runs through the site, each opening its introduction."""
    tiles = [("guide.html#walk", "Word walk", "Tap any marked word and step through its marks, then its parts."),
             ("guide.html#spelling", "Spelling", "A list and a check for each step and each family."),
             ("art-and-science.html", "Sums, flows and matrices", "How parts, word sums, families and word flows work."),
             ("guide.html#dictionary", "Parts dictionary", "Every prefix, suffix and root, with the words that use it."),
             ("guide.html#marks", "The marks", "Each mark in the notation, shown on one word."),
             ("guide.html#studies", "Word studies", "Presentations for learners, one for a step or a family.")]
    t = "".join(f'<a class="door-tile" href="{h}"><span class="dn">{n}</span><span class="pw">{l}</span></a>' for h, n, l in tiles)
    return (f'<section class="hb" id="start-here" aria-label="Start here"><div class="hb-side"><b>Start here</b>'
            f'<span class="t-only">the tools you meet all along the path</span></div><div class="hb-tiles">{t}'
            f'<a class="door-tile t-only" href="system.html"><span class="dn">How it fits together</span><span class="pw">Sound, letter, part, word and sentence as one system.</span></a></div></section>')


# ------------------------------------------------------------------ the pages
VOWELS = [   # (letter, short word, long word, what the letter does further along: (text, step))
    ("a", "mad", "made", [("<i>ar</i> in <i>car</i>", 12), ("<i>ai</i> and <i>ay</i> in <i>rain</i>, <i>day</i>", 18), ("<i>aw</i> in <i>saw</i>", 21)]),
    ("e", "them", "theme", [("<i>ee</i> in <i>see</i>", 11), ("<i>er</i> in <i>her</i>", 12), ("<i>ea</i> in <i>eat</i> and <i>head</i>", 20)]),
    ("i", "dim", "dime", [("<i>igh</i> in <i>night</i>", 11), ("<i>ir</i> in <i>bird</i>", 12), ("<i>ie</i> in <i>pie</i>", 18)]),
    ("o", "not", "note", [("<i>or</i> in <i>for</i>", 12), ("<i>oo</i> in <i>moon</i> and <i>book</i>", 20), ("<i>ou</i>, <i>ow</i>, <i>oi</i>, <i>oy</i>", 22)]),
    ("u", "cub", "cube", [("<i>ur</i> in <i>turn</i>", 12), ("<i>ue</i> and <i>ew</i> in <i>blue</i>, <i>new</i>", 19)]),
    ("y", "gym", "type", [("long <i>i</i> at the end of <i>my</i>", 3), ("<i>ay</i> in <i>day</i>", 11), ("long <i>e</i> at the end of <i>happy</i>", 36)]),
]
SOUNDS = [   # every vowel sound, with a key word and the step where its spelling arrives
    ("The short vowels", [("cat", 4), ("bed", 4), ("pig", 4), ("hot", 4), ("cup", 4)]),
    ("The long vowels", [("cake", 9), ("these", 9), ("time", 9), ("home", 9), ("cube", 9)]),
    ("Two more from <i>oo</i>", [("moon", 19), ("book", 20)]),
    ("The glides", [("cow", 22), ("coin", 22)]),
    ("The <i>aw</i> sound", [("saw", 21)]),
    ("With <i>r</i>", [("car", 12), ("for", 12), ("her", 12)]),
    ("The schwa", [("about", 29)]),
]
PAIRS = [   # (unvoiced letter, word, voiced letter, word, note for teachers)
    ("p", "pat", "b", "bat", ""), ("t", "ten", "d", "den", ""), ("c, k", "cap", "g", "gap", ""),
    ("f", "fan", "v", "van", ""), ("s", "sip", "z", "zip", ""), ("th", "thin", "th", "this", "One spelling for both sounds."),
    ("ch", "chunk", "j", "junk", ""), ("sh", "ship", "s", "vision", "The voiced partner of <i>sh</i> has no letter of its own."),
]
PLACES = [   # (where, stop unvoiced, stop voiced, flow unvoiced, flow voiced, through the nose)
    ("Both lips", "p", "b", "", "w", "m"),
    ("Lip and teeth", "", "", "f", "v", ""),
    ("Tongue and teeth", "", "", "th", "th", ""),
    ("Behind the top teeth", "t", "d", "s", "z, l", "n"),
    ("The roof of the mouth", "ch", "j", "sh", "r, y", ""),
    ("The back of the mouth", "k", "g", "", "", "ng"),
    ("The throat", "", "", "h", "", ""),
]


def write(door_page, X):
    LW = X["LW"]
    pool = dict(X["auto_codes"])
    for fn in ("more_codes.json", "family_codes.json"):
        pool.update(json.loads((HERE / "data" / fn).read_text(encoding="utf-8")))

    def fig(w, cap="", F=58):
        if w not in LW.W and w not in pool:
            print(f"path.py: no code for {w}"); return f'<figure class="word unmarked"><span class="plain" style="font-size:{F}px">{w}</span></figure>'
        code = None if w in LW.W else pool[w]
        return (f'<figure class="word">{X["svg_of"](w, F, code=code, label=f"{w}, marked")}'
                + (f"<figcaption>{cap}</figcaption>" if cap else "") + "</figure>")
    step = lambda n: f'<a href="steps/{n:02d}.html">step {n}</a>'

    # ---- B: the vowels
    btns = "".join(f'<button type="button" class="vb" data-v="{l}" aria-pressed="{"true" if i == 0 else "false"}">{l}</button>' for i, (l, *_) in enumerate(VOWELS))
    panels = []
    for i, (l, sh, lo, later) in enumerate(VOWELS):
        cap_s = "short: a cup" if l != "y" else "short, like <i>i</i>"
        cap_l = f"long: a bar, and <i>{l}</i> spells its name" if l != "y" else "long, like <i>i</i>"
        more = "".join(f"<li>{t}, {step(n)}</li>" for t, n in later)
        panels.append(f'<section class="vp" id="v-{l}" data-v="{l}"{" hidden" if i else ""} aria-label="The letter {l}">'
                      f'<div class="group pair">{fig(sh, cap_s, 76)}{fig(lo, cap_l, 76)}</div>'
                      f'<div class="vp-later t-only"><b>Further along, <i>{l}</i> also helps spell</b><ul>{more}</ul></div></section>')
    rows = "".join(f'<tr><th scope="row">{name}</th><td><div class="group">{"".join(fig(w, step(n), 44) for w, n in ws)}</div></td></tr>' for name, ws in SOUNDS)
    # The lesson path over the page (27 December 2026). Dante asked where an introduction to the phonemes goes; the
    # ruling was the Guide tabs of Step 0, parts 2 and 3, with one stone for the learner on what a sound is. The chart
    # of every vowel sound is the teacher's map and sits under the Guide tab. Stones, scripts, learner lines and the
    # bar for moving on are ours and unread by him.
    import lesson_path
    circles = '<div class="group pair lp-circles">' + "".join(fig(w, "", 84) for w in ("it", "at", "on", "cat")) + "</div>"
    vpath = lesson_path.strip(
        """<h3>Step 0, part 2: the vowels, in three stones</h3>
<p>This path is for a teacher whose learner knows some letters and has not yet worked with the sounds inside a word. It has three stones: count the sounds in a word, hear a short vowel against a long one, and check. Every stone runs the same way: you show first, then the learners work with you, then they work on their own. The work is by ear, so a learner does not need to read the words on the screen.</p>
<p>The chart under this tab is for you and is not shown to learners. It has every vowel sound once, on a key word, with the step where its spelling arrives. English has more vowel sounds than vowel letters, so the letters work in teams and with <i>r</i>, and those spellings come step by step. None of them needs teaching before its step. Short against long is the one contrast to teach now, because Step 1 starts from it.</p>""",
        [("sounds", "1 Sounds in a word", "Sounds in a word", "Say the word slowly. Count its sounds.",
          "Say <i>it</i> slowly and hold up a finger for each sound. Point to the circle under each letter as you say its sound again. A circle stands for one sound.",
          "Say <i>at</i> and <i>on</i> with the learners, a finger for each sound. Then say <i>cat</i> and ask how many circles it needs before you point to them.",
          "Say a short word of two or three sounds that is not on the screen. Each learner says it slowly and holds up a finger for each sound.", "", "circles"),
         ("pairs", "2 Short and long", "Short and long", "Hear the short word. Then hear the long word.",
          "Press <i>a</i>. Read <i>mad</i>, then <i>made</i>. Say the short sound by itself, then the long one, and say that the long sound is the name of the letter. Point to the cup over the short vowel and the bar over the long one.",
          "Press each letter in turn and read its two words. The learners say each word after you, and then say which one has the long sound.",
          "Say one word of a pair without pointing. Each learner says <i>short</i> or <i>long</i>. Mix the letters and the order.", "", "pairs"),
         ("check", "3 Check", "Check", "Hear a word. Say short or long.",
          "Say <i>cub</i> and <i>cube</i>, and say which is short and which is long.",
          "Say three more words from the pairs with the learners answering together.",
          "Say ten words from the pairs to one learner at a time, in a mixed order, with nothing on the screen. A learner who tells short from long on all ten is ready for Step 1. That bar is ours.",
          '<p class="lp-next-links t-only"><a class="btn" href="contrasts.html">Next: Step 0, part 3, consonant contrasts</a><a class="btn" href="steps/01.html">Step 1</a></p>', "")],
        "The lesson, stone by stone", "chart")
    door_page("vowels", "Vowels · Sounds and Words, Assembled",
              "Step 0, part 2: a, e, i, o, u and y, each with its short sound against its long one, and every vowel sound with the step where its spelling arrives.",
              f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="progressions.html">Steps</a> &middot; Step 0, part 2</p>
<h1>Vowels</h1>
</div></section>
{vpath}
<section class="about" data-lp-tool="circles"><div class="wrap">
<h2 class="t-only">A circle for each sound</h2>
{circles}
<p class="sub t-only">Each circle under a letter stands for one sound. <i>It</i>, <i>at</i> and <i>on</i> have two sounds each and <i>cat</i> has three.</p>
</div></section>
<section class="about" data-lp-tool="pairs"><div class="wrap">
<p class="lead t-only">Six letters spell the vowel sounds: <i>a, e, i, o, u</i> and typically <i>y</i>. Each has a short sound, and a long one where it spells its name. Short against long is the first contrast, and the steps keep returning to it.</p>
<div class="vbs" role="group" aria-label="The vowel letters">{btns}</div>
{"".join(panels)}
<p class="sub t-only">The long words carry the vault, a mark from step 9. Here the work is by ear: hear the two sounds, and see the cup and the bar. <i>Y</i> has no vowel sound of its own. It borrows from <i>i</i> and, at the end of longer words, from <i>e</i>.</p>
</div></section>
<section class="about t-only" id="sounds" data-lp-tool="chart"><div class="wrap">
<h2>Every vowel sound</h2>
<p class="sub t-only">English has more vowel sounds than vowel letters, so letters work in teams and with <i>r</i>. Each sound is here once, on a key word, with the step where its spelling arrives. None of them needs teaching before its step.</p>
<table class="vs"><tbody>{rows}</tbody></table>
</div></section>
<script>(() => {{ const bs = [...document.querySelectorAll('.vb')], ps = [...document.querySelectorAll('.vp')];
  const show = v => {{ bs.forEach(b => b.setAttribute('aria-pressed', b.dataset.v === v)); ps.forEach(p => p.hidden = p.dataset.v !== v); }};
  bs.forEach(b => b.addEventListener('click', () => show(b.dataset.v)));
  const h = location.hash.replace('#v-', ''); if (bs.some(b => b.dataset.v === h)) show(h); }})();</script>""" + lesson_path.JS)

    # ---- C: the consonant contrasts
    prow = "".join(f'<tr><td><b class="cl">{a}</b>{fig(wa, "", 50)}</td><td><b class="cl">{b}</b>{fig(wb, "", 50)}</td>'
                   f'<td class="t-only">{note}</td></tr>' for a, wa, b, wb, note in PAIRS)
    grid = "".join(f'<tr><th scope="row">{p}</th>' + "".join(f"<td>{x}</td>" for x in rest) + "</tr>" for p, *rest in PLACES)
    cpath = lesson_path.strip(
        """<h3>Step 0, part 3: consonant contrasts, in four stones</h3>
<p>This path is for a teacher who wants learners to feel how consonants differ before they meet them in words. Three questions sort the consonants: is the voice on, does the air stop, and where in the mouth is the sound made. Each question is a stone, and the fourth stone is a check. Every stone runs the same way: you show first, then the learners work with you, then they work on their own. The work is by ear and by feel, with a hand on the throat or in front of the lips.</p>
<p>The list under this tab is for you. It shows where these contrasts come back in later steps, which is the reason for teaching them now. A list of the step where each consonant sound first arrives is not here yet, because the steps do not record it.</p>""",
        [("voice", "1 Voice on, voice off", "Voice on, voice off", "Hand on your throat. Which word starts with a shake?",
          "Put a hand on your throat. Say <i>sss</i> and then <i>zzz</i>, and say that the throat shakes for the second one. Then read the first pair, <i>pat</i> and <i>bat</i>, the same way.",
          "Read each pair. The learners say both words after you with a hand on the throat, and say which word starts with the voice on.",
          "Say one word of a pair without pointing. Each learner says <i>on</i> or <i>off</i> for its first sound.", "", "voice"),
         ("stop", "2 Stop or flow", "Stop or flow", "Hold sss. Now try to hold t.",
          "Hold <i>sss</i> for three seconds. Then try to hold <i>t</i>, and show that it is over at once. Say that some sounds flow and some stop.",
          "Go through the two rows with the learners. They hold each flow with you, and make each stop once with a hand in front of the lips to feel the puff of air.",
          "Say a sound from either row. Each learner says <i>stop</i> or <i>flow</i>.", "", "stop"),
         ("where", "3 Where in the mouth", "Where in the mouth", "Say each sound slowly. What moves?",
          "Say <i>p</i>, <i>t</i> and <i>k</i> slowly, and say what moves for each: both lips, the tongue behind the top teeth, the back of the tongue.",
          "Go down the rows of the grid. The learners make each sound with you and say what moved.",
          "Say a sound. Each learner makes it and points to where it was made: lips, teeth, tongue or throat.", "", "where"),
         ("check", "4 Check", "Check", "Hear two words. Are they the same?",
          "Say <i>pat</i> and <i>bat</i>, and say that they differ in the first sound. Say <i>pat</i> and <i>pat</i>, and say that they are the same.",
          "Say three more pairs from the first stone, some the same and some different, with the learners answering together.",
          "Say eight pairs to one learner at a time, in a mixed order, with nothing on the screen. A learner who tells same from different on all eight is ready for Step 1. That bar is ours.",
          '<p class="lp-next-links t-only"><a class="btn" href="steps/01.html">Next: Step 1</a><a class="btn" href="studies/voice.html">The word study: Voiced and unvoiced</a></p>', "")],
        "The lesson, stone by stone", "why")
    door_page("contrasts", "Consonant contrasts · Sounds and Words, Assembled",
              "Step 0, part 3: consonants in contrast, voiced against unvoiced and stop against flow, with where each is made in the mouth.",
              f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="progressions.html">Steps</a> &middot; Step 0, part 3</p>
<h1>Consonant contrasts</h1>
</div></section>
{cpath}
<section class="about" id="voice" data-lp-tool="voice"><div class="wrap">
<h2>Voice on, voice off</h2>
<p class="lead">Put a hand on your throat. Read each pair. Which word starts with a shake?</p>
<table class="cp"><thead><tr><th scope="col">Voice off</th><th scope="col">Voice on</th><th scope="col" class="t-only">Note</th></tr></thead><tbody>{prow}</tbody></table>
<p class="sub t-only">Each pair is made the same way in the mouth. Only the voice differs. The word study <a href="studies/voice.html">Voiced and unvoiced</a> presents this to a class.</p>
</div></section>
<section class="about" id="stop" data-lp-tool="stop"><div class="wrap">
<h2>Stop or flow</h2>
<p class="lead">Hold <b>sss</b> for three seconds. Now try to hold <b>t</b>.</p>
<div class="sf"><div><h3>Stops</h3><p class="sf-l">p &nbsp;b &nbsp;t &nbsp;d &nbsp;k &nbsp;g</p><p>The air stops, then pops out.</p></div>
<div><h3>Flows</h3><p class="sf-l">f &nbsp;v &nbsp;s &nbsp;z &nbsp;th &nbsp;sh &nbsp;m &nbsp;n &nbsp;l &nbsp;r</p><p>The air keeps moving. You can hold the sound.</p></div></div>
<p class="sub t-only">Linguists call the flows continuants. <i>Ch</i> and <i>j</i> are both at once: each starts as a stop and lets go as a flow. Hold a hand in front of the lips to feel the puff of air on <i>p</i>, and how much less there is on <i>b</i>.</p>
</div></section>
<section class="about" id="where" data-lp-tool="where"><div class="wrap">
<h2>Where in the mouth</h2>
<p class="lead">Say each sound slowly. What moves: lips, teeth or tongue?</p>
<div class="lm-scroll" tabindex="0" role="region" aria-label="Where each consonant is made, scrolls sideways"><table class="pl"><thead><tr><th></th><th scope="col">Stop, voice off</th><th scope="col">Stop, voice on</th><th scope="col">Flow, voice off</th><th scope="col">Flow, voice on</th><th scope="col">Through the nose</th></tr></thead><tbody>{grid}</tbody></table></div>
<p class="sub t-only">The three nose sounds are voiced flows: close the nose and they stop. <i>Qu</i> and <i>x</i> are not in the grid, since each spells two sounds: <i>kw</i> and <i>ks</i>.</p>
</div></section>
<section class="about t-only" id="why" data-lp-tool="why"><div class="wrap">
<h2>Where the contrasts come back</h2>
<ul>
<li>The plural <i>s</i> is unvoiced in <i>cats</i> and voiced in <i>dogs</i>. It takes the voicing of the sound before it.</li>
<li>The ending <i>-ed</i> does the same: unvoiced in <i>jumped</i>, voiced in <i>played</i> ({step(13)}).</li>
<li><i>Knife</i> and <i>knives</i> swap an unvoiced sound for its voiced partner (<a href="fv.html">From f to v</a>).</li>
<li><i>Thin</i> and <i>this</i> share a spelling across the pair ({step(35)}).</li>
</ul>
<p class="lm-gap">Teaching notes for this page, on why to teach by contrast and how to vary it for different learners, are to write.</p>
</div></section>""" + lesson_path.JS)

    # ---- the guide: an introduction to each tool that runs through the site
    demo = '<div class="group">' + "".join(fig(w, "", 50) for w in ("hoping", "because", "scribble")) + "</div>"
    def sec(i, name, what, how, where, href, go, extra=""):
        return f"""<section class="about gd" id="{i}"><div class="wrap">
<h2>{name}</h2>
<p class="lead">{what}</p>
{extra}
<dl class="gd-dl"><dt>How to use it</dt><dd>{how}</dd><dt>Where you find it</dt><dd>{where}</dd></dl>
<p><a class="btn" href="{href}">{go}</a></p>
</div></section>"""
    door_page("guide", "The tools · Sounds and Words, Assembled",
              "An introduction to each tool that runs through the site: the word walk, spelling lists, family matrices, the dictionary of parts, the marks and the word studies.",
              f"""<section class="about"><div class="wrap">
<h1>The tools</h1>
<p class="lead t-only">Six tools turn up all along the path. Each is introduced here: what it is, how to use it, and where it lives.</p>
</div></section>"""
              + sec("walk", "Word walk", "A word walk builds one word a mark at a time: letters, sounds, vowel marks, jobs, syllables, then parts.",
                    "Tap any marked word. Press Next, or swipe, for each mark. A word with parts is built a part at a time. Under the walk are the word&rsquo;s parts and the pages it sits on.",
                    "On every marked word: in the steps, the families, the spelling lists and the articles. The Word walk page looks up any word and lets a learner try the marks first.",
                    "walk.html", "Open the Word walk page", f'<p class="sub">Try it: tap one of these.</p>{demo}')
              + sec("spelling", "Spelling", "A spelling list gathers one pattern: its words, a contrast, a word to build, and sentences. Each list has a check.",
                    "Read the principle, then the words. Build the word shown. Dictate the check, which uses new words with the same pattern.",
                    "In the Spelling column of the lesson matrix, at the top of each step, and on each family page.",
                    "lists/index.html", "Open the spelling lists")
              + sec("matrices", "Word flows and matrices", "A word flow puts one family around its base: prefixes on the left, suffixes on the right, and an arrow wherever two parts sit side by side in a word. The Matrix button shows the same words in boxes.",
                    "Tap parts along the arrows to build a word. The page writes the word sum and says whether the word is in the family. Right to left reads the word back from its last part.",
                    "On each family page, under Family and matrix in the lesson matrix. A word&rsquo;s walk links to its family.",
                    "art-and-science.html", "How sums, flows and matrices work")
              + sec("dictionary", "Parts dictionary", "The parts dictionary holds every part: prefixes, suffixes, roots and joins. Each part gathers all the words that use it.",
                    "Type a part or a word to find it. The parts are sorted by kind: prefixes, suffixes, roots, bases and joins. Open a part for its meaning and its words.",
                    "From the parts under any word walk, from Affixes and roots on a step, and from every word sum in a family.",
                    "parts.html", "Open the parts dictionary")
              + sec("marks", "The marks", "The notation has a small set of marks. Each is drawn alone on one word, with what it tells a reader.",
                    "Read them in order, or look one up when it first appears on a step.",
                    "Each step lists its new marks in the notes beside its words.",
                    "notations.html", "Open the marks")
              + sec("studies", "Word studies", "A word study is a presentation for learners. It builds one idea a piece at a time, on the board.",
                    "Open it full screen. Click or tap for each next piece. Press N for the teacher&rsquo;s notes.",
                    "In the Word study column of the lesson matrix. Most steps don&rsquo;t have one yet.",
                    "studies.html", "Open the word studies"))
