"""Ablaut (13 November 2026; renamed from a question title 30 November 2026): ablaut.html, behind Words, beside the note family in Explorations.

Ablaut is a change of the vowel inside a base to mark time: write, wrote, written. The consonants hold still and the
vowel moves. It is the oldest way English marks the past, older than -ed. The page sets the core set beside the
spelling machinery the notation already shows: the silent e's vault in write and wrote, the tt that boxes off the said e
of -en in written; then spoken, chosen and frozen, where one consonant lets the vault through to a long o, and driven,
given and risen, where the i is short with one consonant and no box (v can't double; risen just doesn't).

The box tells a reader the i of written is short; it doesn't explain why the vowel changed. Ablaut explains the vowel,
the box explains the reading. The -en takes a seam, as in been (be + en)."""
import html

CODES = {
    "wrote": "k.wr l.o c.t e>", "written": "k.wr s.i x.tt + | b.e c.n ; bv 3>2 ; schwa 3",
    "ride": "c.r l.i c.d e>", "rode": "c.r l.o c.d e>", "ridden": "c.r s.i x.dd + | b.e c.n ; bv 3>2 ; schwa 3",
    "bite": "c.b l.i c.t e>", "bit": "c.b s.i c.t", "bitten": "c.b s.i x.tt + | b.e c.n ; bv 3>2 ; schwa 3",
    "hide": "c.h l.i c.d e>", "hid": "c.h s.i c.d", "hidden": "c.h s.i x.dd + | b.e c.n ; bv 3>2 ; schwa 3",
    "rise": "c.r l.i c.s e>", "rose": "c.r l.o c.s e>", "risen": "c.r s.i c.s + | b.e c.n ; schwa 3",
    "choose": "g.ch t.oo c.s e0", "chose": "g.ch l.o c.s e>", "chosen": "g.ch l.o | c.s + b.e c.n ; vault 3>1 ; schwa 3",
    "freeze": "c.fr t.ee c.z e0", "froze": "c.fr l.o c.z e>", "frozen": "c.fr l.o | c.z + b.e c.n ; vault 3>1 ; schwa 3",
    "drive": "c.dr l.i c.v e>", "drove": "c.dr l.o c.v e>", "driven": "c.dr s.i c.v + | b.e c.n ; schwa 3",
    "given": "c.g s.i c.v + | b.e c.n ; schwa 3",
    "sing": "c.s s.i k.ng", "sang": "c.s s.a k.ng", "sung": "c.s s.u k.ng", "song": "c.s s.o k.ng",
    "speak": "c.sp t.ea c.k", "spoke": "c.sp l.o c.k e>", "spoken": "c.sp l.o | c.k + b.e c.n ; vault 3>1 ; schwa 3",
    "grew": "c.gr t.ew", "grown": "c.gr t.ow + c.n", "blow": "c.bl t.ow", "blew": "c.bl t.ew", "blown": "c.bl t.ow + c.n",
    "knew": "k.kn t.ew", "known": "k.kn t.ow + c.n",
    "break": "c.br t.ea c.k", "broke": "c.br l.o c.k e>", "broken": "c.br l.o | c.k + b.e c.n ; vault 3>1 ; schwa 3",
    "steal": "c.st t.ea c.l", "stole": "c.st l.o c.l e>", "stolen": "c.st l.o | c.l + b.e c.n ; vault 3>1 ; schwa 3",
    "wake": "c.w l.a c.k e>", "woke": "c.w l.o c.k e>", "woken": "c.w l.o | c.k + b.e c.n ; vault 3>1 ; schwa 3",
    "weave": "c.w t.ea c.v e0", "wove": "c.w l.o c.v e>", "woven": "c.w l.o | c.v + b.e c.n ; vault 3>1 ; schwa 3",
    "strive": "c.str l.i c.v e>", "strove": "c.str l.o c.v e>", "striven": "c.str s.i c.v + | b.e c.n ; schwa 3",
    "ring": "c.r s.i k.ng", "rang": "c.r s.a k.ng", "rung": "c.r s.u k.ng",
    "drink": "c.dr s.i c.nk", "drank": "c.dr s.a c.nk", "drunk": "c.dr s.u c.nk",
    "swim": "c.sw s.i c.m", "swam": "c.sw s.a c.m", "swum": "c.sw s.u c.m",
    "begin": "c.b l.e | c.g s.i c.n", "began": "c.b l.e | c.g s.a c.n", "begun": "c.b l.e | c.g s.u c.n",
    "throw": "g.th c.r t.ow", "threw": "g.th c.r t.ew", "thrown": "g.th c.r t.ow + c.n",
    "fly": "c.fl l.y", "flew": "c.fl t.ew", "flown": "c.fl t.ow + c.n",
    "took": "c.t t.oo c.k ; says 1 ʊ", "taken": "c.t l.a | c.k + b.e c.n ; vault 3>1 ; schwa 3",
    "shake": "g.sh l.a c.k e>", "shook": "g.sh t.oo c.k ; says 1 ʊ", "shaken": "g.sh l.a | c.k + b.e c.n ; vault 3>1 ; schwa 3",
    "eaten": "t.ea c.t + | b.e c.n ; schwa 2", "seen": "c.s t.ee + c.n",
    "got": "c.g s.o c.t", "gotten": "c.g s.o x.tt + | b.e c.n ; bv 3>2 ; schwa 3",
    "forget": "c.f r.or + | c.g s.e c.t", "forgot": "c.f r.or + | c.g s.o c.t", "forgotten": "c.f r.or + | c.g s.o x.tt + | b.e c.n ; bv 5>4 ; schwa 5",
}

CORE = [("write", "<i>write</i>", "A vault runs from the silent e over the t to the i, so the i spells its name."),
        ("wrote", "<i>wrote</i>", "The vowel changes. The w, r and t stay the same. The same silent e and vault mark the o long."),
        ("written", "<i>writ(e) + t + en</i> &rarr; <i>written</i>",
         "The e of -en is said. With one t, a vault from it would mark the i long: <i>writen</i> would read &ldquo;wright-en.&rdquo; "
         "The doubled t is a block box. It stops the vault, and the i is short.")]

SETS = [
    ("Short i behind a box: ride, rode, ridden", "Long in the first two, short behind a box in the third.",
     [[("ride", ""), ("rode", ""), ("ridden", "rid(e) + d + en")], [("bite", ""), ("bit", ""), ("bitten", "bit(e) + t + en")],
      [("hide", ""), ("hid", ""), ("hidden", "hid(e) + d + en")]]),
    ("Long o with no box: speak, spoke, spoken", "One consonant and no box, so a vault runs from the e of -en to the o, and the o "
     "spells its name. This contrast shows what the box in <i>written</i> does.",
     [[("speak", ""), ("spoke", ""), ("spoken", "spok(e) + en")], [("break", ""), ("broke", ""), ("broken", "brok(e) + en")],
      [("steal", ""), ("stole", ""), ("stolen", "stol(e) + en")], [("wake", ""), ("woke", ""), ("woken", "wok(e) + en")],
      [("weave", ""), ("wove", ""), ("woven", "wov(e) + en")], [("freeze", ""), ("froze", ""), ("frozen", "froz(e) + en")],
      [("choose", ""), ("chose", ""), ("chosen", "chos(e) + en")]]),
    ("Short i with no box: drive, drove, driven", "Short i with one consonant and no box. In <i>driven</i>, <i>striven</i> and <i>given</i>, v "
     "can&rsquo;t double (step 8), so there is no box to build. In <i>risen</i>, s could double and doesn&rsquo;t. Each reads as "
     "a long i (&ldquo;dryven&rdquo;, &ldquo;ryzen&rdquo;) until a learner knows the word. Here the spelling shows the family, not the sound.",
     [[("drive", ""), ("drove", ""), ("driven", "driv(e) + en")], [("strive", ""), ("strove", ""), ("striven", "striv(e) + en")],
      [("rise", ""), ("rose", ""), ("risen", "ris(e) + en")], [("give", ""), ("gave", ""), ("given", "giv(e) + en")]]),
    ("The box with a short o", "The same box after a short o: the tt stops the vault from the e of -en.",
     [[("get", ""), ("got", ""), ("gotten", "got + t + en")], [("forget", ""), ("forgot", ""), ("forgotten", "for + got + t + en")]]),
    ("i, a, u", "The vowel steps through three short sounds and nothing else changes. The noun takes a fourth: <i>song</i>.",
     [[("sing", ""), ("sang", ""), ("sung", ""), ("song", "")], [("ring", ""), ("rang", ""), ("rung", "")],
      [("drink", ""), ("drank", ""), ("drunk", "")], [("swim", ""), ("swam", ""), ("swum", "")], [("begin", ""), ("began", ""), ("begun", "")]]),
    ("ow, ew, own", "A team changes to another team, and -n joins the first one.",
     [[("grow", ""), ("grew", ""), ("grown", "grow + n")], [("blow", ""), ("blew", ""), ("blown", "blow + n")],
      [("know", ""), ("knew", ""), ("known", "know + n")], [("throw", ""), ("threw", ""), ("thrown", "throw + n")],
      [("fly", ""), ("flew", ""), ("flown", "")]]),
    ("-n with a silent e", "<i>Done</i> is do + n and <i>gone</i> is go + n. The n is the past participle ending, as in <i>seen</i> "
     "and <i>known</i>. The vowel changes, and the spelling adds a silent e. <i>Went</i> was first the past tense of "
     "<i>wend</i>. It replaced <i>eode</i>, the Old English past tense of <i>go</i>, in the 1400s "
     "(<a href=\"https://www.etymonline.com/word/went\">Etymonline, <i>went</i></a>).",
     [[("do", ""), ("did", ""), ("done", "do + n")], [("go", ""), ("went", ""), ("gone", "go + n")]]),
    ("Back to the first vowel", "The past changes the vowel, and the -en form goes back to the vowel of the present.",
     [[("take", ""), ("took", ""), ("taken", "tak(e) + en")], [("shake", ""), ("shook", ""), ("shaken", "shak(e) + en")],
      [("eat", ""), ("ate", ""), ("eaten", "eat + en")], [("see", ""), ("saw", ""), ("seen", "see + n")]]),
]

PATTERN = """<p>These sets share a pattern. When the past is spelled o-consonant-e, the -en form keeps the o and its vault.
Examples: <i>spoke, spoken</i>; <i>broke, broken</i>; <i>stole, stolen</i>; <i>woke, woken</i>; <i>wove, woven</i>; <i>froze, frozen</i>;
<i>chose, chosen</i>. The i verbs go the other way: <i>drove, driven</i>; <i>rode, ridden</i>; <i>wrote, written</i>;
<i>rose, risen</i>; <i>strove, striven</i>. There the -en form goes back to an i, and the i is short.
It is behind a box where the consonant can double, and has no box where it can&rsquo;t or doesn&rsquo;t.</p>"""


def write(OUT, door_page, X):
    LW = X["LW"]
    def fig(w, sub, F, cap=""):
        code = None if w in LW.W else (CODES.get(w) or X["auto_codes"][w])
        return (f'<figure class="word">{X["svg_of"](w, F, code=code, label=f"{w}, marked")}'
                f'<figcaption>{f"<span class=ws>{sub}</span>" if sub else ""}{f"<span class=t-only>{cap}</span>" if cap else ""}</figcaption></figure>')
    core = "".join(fig(w, s, 58, c) for w, s, c in CORE)
    secs = []
    for h, sub, rows in SETS:
        r = "".join(f'<div class="ab-row">{"".join(fig(w, s, 40) for w, s in row)}</div>' for row in rows)
        secs.append(f'<section class="about"><div class="wrap"><h2>{h}</h2><p class="sub t-only">{sub}</p><div class="ab-rows">{r}</div></div></section>')
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explorations.html">Collections</a></p>
<h1>What&rsquo;s that ablaut?</h1>
<p class="lead"><i>write</i>, <i>wrote</i>, <i>written</i></p>
<p class="lead">Ablaut is a change of the vowel inside a word to mark time: <i>write</i>, <i>wrote</i>, <i>written</i>. The consonants stay the same and the vowel changes. Verbs that work this way are called strong verbs. Their system goes back to Proto-Indo-European. The <i>-ed</i> ending developed later (<a href="https://en.wikipedia.org/wiki/Germanic_strong_verb">Wikipedia, Germanic strong verb</a>).</p>
</div></section>
<section class="about" id="write"><div class="wrap">
<h2><i>write</i>, <i>wrote</i>, <i>written</i></h2>
<p class="sub t-only">The vowel changes, and the spelling around it follows its usual patterns.</p>
<div class="words fam">{core}</div>
<p class="sub t-only">Say them in a frame: <i>Today I write. Yesterday I wrote. I have written.</i></p>
</div></section>
{"".join(secs)}
<section class="about t-only"><div class="wrap prose">
<h2>The long o and the short i</h2>
{PATTERN}
<h2>What ablaut explains and what the box explains</h2>
<p>The doubled t in <i>written</i> shows a reader that the i is short. It does not explain why the vowel is different from the i of <i>write</i>. Ablaut explains the change of vowel. The box explains how to read the word.</p>
<p>The <i>-en</i> takes a seam, as it does in <i>been</i> (<i>be + en</i>), <i>driven</i> and <i>awaken</i>. Some of these pairs are also on <a href="lists/apart.html#new-knew">Spelled apart</a>: <i>knew</i> and <i>new</i>, <i>blew</i> and <i>blue</i>. Every word here can be looked up in <a href="walk.html">Words</a>.</p>
{X["uc"]("the first page for a presentation on ablaut, since 13 November 2026. Next: a spelling list on the pattern, and the animated deck once the page reads right.")}
</div></section>"""
    door_page("ablaut", "What’s that ablaut? · Sounds and Words, Assembled", "write, wrote, written: the vowel changes to mark time, and the spelling around it does its usual jobs.", body)
    return sorted({w for w, *_ in CORE} | {w for _, _, rows in SETS for row in rows for w, _ in row})
