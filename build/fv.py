"""From f to v (28 November 2026): fv.html, behind Words, in Explorations beside ablaut. Dante asked for all of them:
wife, wives; knife, knives; life, lives; leaf, leaves; wolf, wolves; loaf, loaves; strife and strive.

Every -ves plural in Swan's Practical English Usage list is here (calf, elf, half, knife, leaf, life, loaf, self, sheaf,
shelf, thief, wife, wolf), with the five that go both ways (dwarf, hoof, scarf, turf, wharf) and the -f words that just add
s. Then the noun-verb pairs (half, halve; belief, believe; strife, strive), the th and s words that make the same
change where the spelling can't show it (bath, bathe; house, houses), and of beside off.

Strife and strive are a noun and a verb, not a singular and a plural: strife's plural is strifes. Both came into
English from French (Old French estrif and estriver, Middle English Dictionary), with f and v already paired.

The sums follow the site's knives and leaves: kni(f>v)e + s, lea(f>v) + es. The seam goes where the sum puts it (rule
15), before the e of -es; the site's leaves and wolves codes, from the flsz deck, had it before the s, and RULED moves it.
After a short vowel, lv takes helped's box: two consonants stop the e of -es.

History checked 28 November 2026: Old English f, th and s said v, th and z between voiced sounds after a stressed
syllable, and f was written for both (Wikipedia, Old English phonology: cealf, cealfru); chief came from French and
never had the change, and Tolkien spread dwarves (linguisticsgirl.com); of and off were one word until the 1600s
(Grammarphobia, after the OED)."""

CODES = {
    "knives": "k.kn l.i c.v e> + c.s", "wives": "c.w l.i c.v e> + c.s",
    "loaves": "c.l t.oa c.v + e0 c.s", "sheaf": "g.sh t.ea c.f", "sheaves": "g.sh t.ea c.v + e0 c.s",
    "thief": "g.th t.ie c.f", "thieves": "g.th t.ie c.v + e0 c.s",
    "calf": "c.c s.a k.lf", "calves": "c.c s.a k.lv + e0 c.s ; box 2 ; bv 3>2", "half": "c.h s.a k.lf", "halves": "c.h s.a k.lv + e0 c.s ; box 2 ; bv 3>2",
    "elf": "s.e c.lf", "elves": "s.e c.lv + e0 c.s ; box 1 ; bv 2>1", "self": "c.s s.e c.lf", "selves": "c.s s.e c.lv + e0 c.s ; box 2 ; bv 3>2",
    "shelves": "g.sh s.e c.lv + e0 c.s ; box 2 ; bv 3>2",
    "hoof": "c.h t.oo c.f", "hooves": "c.h t.oo c.v + e0 c.s", "hoofs": "c.h t.oo c.f + c.s",
    "scarves": "c.sc r.ar c.v + e0 c.s", "scarfs": "c.sc r.ar c.f + c.s",
    "turf": "c.t r.ur c.f", "turves": "c.t r.ur c.v + e0 c.s", "turfs": "c.t r.ur c.f + c.s",
    "wharf": "k.wh r.ar c.f", "wharves": "k.wh r.ar c.v + e0 c.s", "wharfs": "k.wh r.ar c.f + c.s",
    "dwarf": "c.dw r.ar c.f", "dwarfs": "c.dw r.ar c.f + c.s", "dwarves": "c.dw r.ar c.v + e0 c.s",
    "roofs": "c.r t.oo c.f + c.s", "chief": "g.ch t.ie c.f", "chiefs": "g.ch t.ie c.f + c.s",
    "belief": "c.b l.e | c.l t.ie c.f", "beliefs": "c.b l.e | c.l t.ie c.f + c.s", "proofs": "c.pr t.oo c.f + c.s",
    "safe": "c.s l.a c.f e>", "safes": "c.s l.a c.f e> + c.s", "cliffs": "c.cl s.i k.ff + c.s",
    "reef": "c.r t.ee c.f", "reefs": "c.r t.ee c.f + c.s",
    "halve": "c.h s.a k.lv e0", "calve": "c.c s.a k.lv e0", "shelve": "g.sh s.e c.lv e0", "thieve": "g.th t.ie c.v e0",
    "grief": "c.gr t.ie c.f", "grieve": "c.gr t.ie c.v e0", "believe": "c.b l.e | c.l t.ie c.v e0",
    "relief": "c.r l.e | c.l t.ie c.f", "relieve": "c.r l.e | c.l t.ie c.v e0", "prove": "c.pr b.o c.v e0 ; says 1 oo",
    "strife": "c.str l.i c.f e>",
    "bath": "c.b s.a g.th", "breathe": "c.br t.ea g.th e0", "clothe": "c.cl l.o g.th e>",
    "teeth": "c.t t.ee g.th", "teethe": "c.t t.ee g.th e0", "mouths": "c.m t.ou g.th + c.s", "paths": "c.p s.a g.th + c.s",
}
# The word sums, as the site already wrote knives and leaves: fe becomes ve and takes -s, kni(f>v)e + s; f becomes v and
# takes -es, lea(f>v) + es (parts.SUMS takes these; parts.split_part draws the change)
SUMS = {w: [s + ">ve", "-s"] for s, w in [("knife", "knives"), ("wife", "wives"), ("life", "lives")]}
SUMS.update({w: [s + ">v", "-es"] for s, w in [
    ("leaf", "leaves"), ("loaf", "loaves"), ("sheaf", "sheaves"), ("thief", "thieves"), ("wolf", "wolves"), ("calf", "calves"),
    ("half", "halves"), ("elf", "elves"), ("self", "selves"), ("shelf", "shelves"), ("hoof", "hooves"), ("scarf", "scarves"),
    ("wharf", "wharves"), ("dwarf", "dwarves"), ("turf", "turves")]})
# The site's leaves and wolves (from the flsz deck) put the seam before the s; their sums put it before the e of -es.
# Rule 15 goes with the sum, as in helped and goes, and the box with helped's.
RULED = {"leaves": "c.l t.ea c.v + e0 c.s", "wolves": "c.w b.o c.lv + e0 c.s ; says 1 ʊ ; box 2 ; bv 3>2"}
SUMS.update({w: [w[:-1], "-s"] for w in ("hoofs", "turfs", "scarfs", "wharfs", "dwarfs", "roofs", "chiefs", "beliefs", "proofs", "safes",
                                          "cliffs", "reefs", "mouths", "paths")})
LIVE_VERB = {"live": "c.l s.i c.v e0", "lives": "c.l s.i c.v e0 + c.s"}     # the verb, drawn here only: the site's live is long

# (heading, learner line, teacher note, rows of (word, caption))
SETS = [
    ("fe to ves: the e stays", "The e stays, so the i still spells its name.",
     "Knife, wife and life keep their silent e, and it still sends its vault over the v: <i>kni(f&rarr;v)e + s</i>.",
     [[("knife", ""), ("knives", "kni(f&rarr;v)e + s")], [("wife", ""), ("wives", "wi(f&rarr;v)e + s")], [("life", ""), ("lives", "li(f&rarr;v)e + s")]]),
    ("f to ves after a vowel team", "The team keeps its sound. The f turns to v.",
     "The plural is -es. Its e is silent, and it keeps v from ending the word, as the e of <i>have</i> and <i>give</i> does. The team was long already.",
     [[("leaf", ""), ("leaves", "lea(f&rarr;v) + es")], [("loaf", ""), ("loaves", "loa(f&rarr;v) + es")],
      [("sheaf", ""), ("sheaves", "shea(f&rarr;v) + es")], [("thief", ""), ("thieves", "thie(f&rarr;v) + es")]]),
    ("lf to lves", "The l stays, and the f turns to v.",
     "The l stays. In <i>half</i> and <i>calf</i> the l is silent, so lf and lv each bond into one unit. The two consonants box off the silent e of -es, as in <i>helped</i>. <i>Wolves</i> keeps the ʊ of <i>wolf</i>. <i>Ourselves</i>, <i>themselves</i> and <i>bookshelves</i> follow their last part.",
     [[("wolf", ""), ("wolves", "wol(f&rarr;v) + es")], [("calf", ""), ("calves", "cal(f&rarr;v) + es")], [("half", ""), ("halves", "hal(f&rarr;v) + es")],
      [("elf", ""), ("elves", "el(f&rarr;v) + es")], [("self", ""), ("selves", "sel(f&rarr;v) + es")], [("shelf", ""), ("shelves", "shel(f&rarr;v) + es")]]),
    ("Both ways", "These have two plurals. Either one is right.",
     "Swan finds <i>hooves</i>, <i>scarves</i> and <i>wharves</i> more common than the -fs forms. Upward and Davidson add <i>turves</i> beside <i>turfs</i>. <i>Dwarfs</i> came first; J. R. R. Tolkien&rsquo;s <i>dwarves</i> spread the other.",
     [[("hoof", ""), ("hooves", ""), ("hoofs", "")], [("scarf", ""), ("scarves", ""), ("scarfs", "")],
      [("wharf", ""), ("wharves", ""), ("wharfs", "")], [("turf", ""), ("turves", ""), ("turfs", "")], [("dwarf", ""), ("dwarfs", ""), ("dwarves", "")]]),
    ("Just add s", "These keep the f and add s.",
     "<i>Chief</i> came from French after the change, so it never had it (linguisticsgirl.com). <i>Roofs</i> is often said with v, but it is spelled with f. The Toronto Maple Leafs keep the f because it&rsquo;s a team&rsquo;s name.",
     [[("roof", ""), ("roofs", "")], [("chief", ""), ("chiefs", "")], [("belief", ""), ("beliefs", "")], [("proof", ""), ("proofs", "")],
      [("safe", ""), ("safes", "")], [("cliff", ""), ("cliffs", "")], [("reef", ""), ("reefs", "")]]),
]
PAIRS = ("Noun f, verb v", "The thing has an f. The action has a v.",
         "The same change makes verbs from nouns. <i>Strife</i> and <i>strive</i> came into English from French as a pair, f and v already in place (Old French <i>estrif</i> and <i>estriver</i>; Middle English Dictionary). <i>Strives</i> is the verb with s, not a plural: the plural of <i>strife</i> is <i>strifes</i>.",
         [[("half", ""), ("halve", "")], [("calf", ""), ("calve", "")], [("shelf", ""), ("shelve", "")], [("thief", ""), ("thieve", "")],
          [("grief", ""), ("grieve", "")], [("belief", ""), ("believe", "")], [("relief", ""), ("relieve", "")],
          [("proof", ""), ("prove", "")], [("strife", ""), ("strive", "")]])
QUIET = ("th and s do it too", "Th and s spell both sounds, so the spelling stays.",
         "Th spells the voiceless th of <i>bath</i> and the buzzy th of <i>bathe</i>; s spells the s of <i>house</i> and the z of <i>houses</i>. F and v have a letter each, so only f and v show the change. In <i>mouths</i> and <i>paths</i>, many speakers say the buzzy th.",
         [[("bath", ""), ("bathe", "")], [("breath", ""), ("breathe", "")], [("cloth", ""), ("clothe", "")], [("teeth", ""), ("teethe", "")],
          [("house", ""), ("houses", "")], [("mouth", ""), ("mouths", "")], [("path", ""), ("paths", "")]])

SOURCES = [
    ("D. G. Scragg, <i>A History of English Spelling</i> (1974), pp. 13&ndash;14 and 79&ndash;81", None),
    ("Christopher Upward and George Davidson, <i>The History of English Spelling</i> (2011), pp. 42&ndash;43 and 164&ndash;65", "https://onlinelibrary.wiley.com/doi/book/10.1002/9781444342994"),
    ("Michael Swan, <i>Practical English Usage</i>: irregular and special plurals",
     "https://learnercraft.github.io/docugrammar/english-grammar/peu/peu_entries/grammar/nouns-and-noun-phrases-agreement/irregular-and-special-plurals"),
    ("Old English phonology: f, th and s voiced between voiced sounds", "https://en.wikipedia.org/wiki/Old_English_phonology"),
    ("Allophonic origins of modern plural allomorphs (linguisticsgirl.com)", "https://linguisticsgirl.com/allophonic-origins-of-modern-plural-allomorphs/"),
    ("That&rsquo;s What They Say, &ldquo;When f and v were sort of one&rdquo; (Michigan Public, 2026)",
     "https://www.michiganpublic.org/podcast/thats-what-they-say/2026-10-16/twts-when-f-and-v-were-sort-of-one"),
    ("Middle English Dictionary: <i>strif</i>", "https://quod.lib.umich.edu/m/middle-english-dictionary/dictionary/MED43344"),
    ("Middle English Dictionary: <i>striven</i>", "https://quod.lib.umich.edu/m/middle-english-dictionary/dictionary/MED43365"),
    ("Grammarphobia: why <i>of</i> is said with a v", "https://www.grammarphobia.com/blog/2011/04/of.html"),
]


def write(OUT, door_page, X):
    LW = X["LW"]
    def fig(w, sub, F, cap="", code=None):
        code = code or (None if w in LW.W else (CODES.get(w) or X["auto_codes"][w]))
        return (f'<figure class="word">{X["svg_of"](w, F, code=code, label=f"{w}, marked")}'
                f'<figcaption>{f"<span class=ws>{sub}</span>" if sub else ""}{f"<span class=t-only>{cap}</span>" if cap else ""}</figcaption></figure>')

    def sec(sid, head, line, note, rows):
        r = "".join(f'<div class="ab-row">{"".join(fig(w, s, 40) for w, s in row)}</div>' for row in rows)
        return (f'<section class="about" id="{sid}"><div class="wrap"><h2>{head}</h2><p class="sub">{line}</p>'
                f'<p class="sub t-only">{note}</p><div class="ab-rows">{r}</div></div></section>')

    ids = ["fe", "team", "lf", "both", "add-s"]
    secs = "".join(sec(i, *s) for i, s in zip(ids, SETS))
    core = fig("knife", "", 58) + fig("knives", "kni(f&rarr;v)e + s", 58, "The f changes to v, in sound and in spelling.")
    lives = (fig("lives", "nine lives", 46, "The plural: long i, from <i>life</i>.") +
             fig("lives", "the frog lives here", 46, "The verb: short i, from <i>live</i>, like <i>give</i>.", code=LIVE_VERB["lives"]))
    of = fig("of", "", 46, "Said with a v, spelled with an f.") + fig("off", "", 46, "Said with an f: the ff shows it.")
    toc = "".join(f'<a href="#{i}">{h}</a>' for i, (h, *_) in zip(ids, SETS)) + '<a href="#verbs">Noun f, verb v</a><a href="#th-s">th and s</a><a href="#of">of and off</a>'
    src = "".join(f'<li><a href="{u}">{t}</a></li>' if u else f'<li>{t}</li>' for t, u in SOURCES)
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explorations.html">Explorations</a></p>
<h1>From f to v</h1>
<p class="lead">In a few old words, f changes to v when the word becomes a plural or a verb: <i>knife, knives</i>; <i>half, halve</i>.</p>
<p class="sub t-only">Every common English noun that makes its plural this way is here. So are the ones that go both ways and the ones that just add s. Then the same change making verbs, and in th and s, where the spelling can&rsquo;t show it.</p>
<nav class="ph-toc" aria-label="Sets">{toc}</nav>
<p class="deck-links"><a class="btn" href="studies/fv.html">Word study: Knife, knives</a> <a class="btn" href="studies/voice.html">Word study: Voiced and unvoiced</a> <a class="btn" href="fv-grid.html">The f and v grid</a></p>
</div></section>
<section class="about" id="knife"><div class="wrap">
<h2><i>knife</i>, <i>knives</i></h2>
<div class="words fam">{core}</div>
<p class="sub">Say them in a frame: <i>One knife. Two knives.</i></p>
</div></section>
{secs}
{sec("verbs", *PAIRS)}
<section class="about" id="lives"><div class="wrap">
<h2>Two words spelled <i>lives</i></h2>
<p class="sub">Two words are spelled <i>lives</i>. Read the sentence to know which.</p>
<div class="words fam">{lives}</div>
</div></section>
{sec("th-s", *QUIET)}
<section class="about" id="of"><div class="wrap">
<h2><i>of</i> and <i>off</i></h2>
<p class="sub">The f in <i>of</i> spells v.</p>
<p class="sub t-only"><i>Off</i> began, by about 1200, as the stressed form of <i>of</i>. The two were not firmly fixed apart until the 1600s (<a href="https://www.etymonline.com/word/off">Etymonline, <i>off</i></a>).</p>
<div class="words fam">{of}</div>
</div></section>
<section class="about t-only" id="why"><div class="wrap prose">
<h2>Why: one sound with two forms</h2>
<p>Old English most likely had one f sound with two forms (<a href="https://en.wikipedia.org/wiki/Old_English_phonology">Wikipedia, Old English phonology</a>). It was said f at the start and end of a word, and v between voiced sounds after a stressed syllable. Both were written f, and th and s worked the same way. So <i>&#267;ealf</i>, calf, ended in f, and its plural <i>&#267;ealfru</i> was said with a v.</p>
<p>Endings with a vowel put the f between voiced sounds, and it was said v. By Middle English, f and v were separate sounds, and the spellings came to show the v. Words that came in later, like <i>chief</i> from French, never had the change (linguisticsgirl.com). The pattern is still alive enough to spread: <i>dwarves</i>.</p>
<h3>Why v takes an e</h3>
<p>In old English words, a final v sound appeared only after a final vowel was lost. <i>Five</i> and <i>twelve</i> come from the inflected <i>f&iacute;fe</i> and <i>twelfe</i>, not from <i>f&iacute;f</i> and <i>twelf</i> (Upward and Davidson, p. 42). <i>Of</i> never had a vowel after its f, and it is still spelled with f.</p>
<p>Until the 1600s, u and v were one letter. So writers put an e after a final v, in <i>have</i> and <i>love</i> as much as in French words (Upward and Davidson, p. 165). Scragg (p. 80) puts v with z and the th of <i>seethe</i>: letters that never end a word in standard spelling.</p>
<p>The history of the e, with final v beside it, is in the article <a href="silent-e.html">Silent e</a>.</p>
<p>The part stays the same and its sound shifts as it joins an ending: that is <a href="system.html#sys-morphophonemics">morphophonemics</a>. In <i>sign</i> and <i>signal</i> the spelling holds still while the sound moves. Here the spelling moves with it, because English has a letter for each sound.</p>
<h3>Sources</h3>
<ul class="src">{src}</ul>
{X["uc"]("the first page of this exploration, since 28 November 2026. Every word here can be looked up in Words, and each plural shows its word sum there.")}
</div></section>"""
    door_page("fv", "From f to v · Sounds and Words, Assembled",
              "knife, knives; leaf, leaves; wolf, wolves: every f-to-v plural, the ones that go both ways, half and halve, and the th and s words that change without a new letter.",
              body)
    words = {w for _, _, _, rows in SETS + [PAIRS, QUIET] for row in rows for w, _ in row}
    return sorted(words | {"knife", "knives", "of", "off"})
