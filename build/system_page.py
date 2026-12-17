"""How it fits together (27 November 2026): system.html, the system definitions. Dante asked for a target: phones in
the middle, then phonemes, graphemes and morphemes, and on outward, each ring opening its definition, written in terms
of the rings around it, with who named it. The welcome page links here, beside Where does the word come from?

The rings follow the familiar concentric picture of the levels of linguistic structure (one public-domain version is
on Wikimedia Commons). That picture has no graphemes; this one adds them, since the site is about spelling. The rings
are an order, not boxes inside boxes: a grapheme doesn't hold phonemes, it spells them. The page says so.

ENTRIES is the one place the definitions live: definitions.py lists the same terms in its section The system, so the
two pages can't drift apart. Each history was checked on 27 November 2026 against the sources it cites:
- phoneme: Mugdan, Historiographia Linguistica 38 (2011), for Dufriche-Desgenettes's manuscripts of 1865; the
  Baudouin de Courtenay article for the usual 1873 date and the Kazan school; Trubetzkoy's definition.
- morpheme: Historiographia Linguistica 28 (Kazan, early 1880s) and the LINGUIST List summary (Meillet's morpheme).
- grapheme: Meletis, Writing Systems Research (2019): Baudouin de Courtenay, Penttilä 1932, Whorf and Twaddell.
- morphology: wordorigins.org: Goethe's notes of 1796, Schleicher 1859.
- morphophonemics: Baudouin de Courtenay's alternations (1894), Trubetzkoy's morphonology (1929, after Trubetzkoy's
  Orphan), Bloomfield's Menomini Morphophonemics (1939).
- allophone: Whorf, about 1929. Semantics: Breal 1883; Morris 1938. Syntax: Apollonius Dyscolus.
- orthographic mapping: Ehri 2014, already on Credits.

29 November 2026, Dante: graphemes aren't a layer. Spelling is a system of its own, laid over speech, and the notation
is laid over the spelling to show how it works. So the page now opens on three systems (meaning, sound, spelling) with
a tie between each pair, after the triangle in Seidenberg and McClelland (1989), drawn on sign and signal. The rings
follow as the usual picture of speech and meaning, without a grapheme ring: spelling is a band beside them."""
import html, math

W = lambda name: "https://en.wikipedia.org/wiki/" + name
EHRI = "https://doi.org/10.1080/10888438.2013.819356"
COMMONS = "https://commons.wikimedia.org/wiki/File:Major_levels_of_linguistic_structure.svg"

# id: (term, part of speech, what it is, how it fits, example (word, mark or None, caption) or None, who named it, sources)
ENTRIES = {
    "phone": ("phone", "noun",
              "A single speech sound, as it is actually said. Phones are written in square brackets: [p], [t].",
              "Phones are the centre: what the mouth makes and the ear takes in. Every ring outside is built on them. "
              "Many phones can count as one phoneme.",
              (None, None, "The p of <i>pin</i> comes with a puff of air, [p&#688;]. The p of <i>spin</i> has none, [p]. "
                           "Two phones, and an English speaker hears one sound."),
              "From Greek <i>ph&omacr;n&emacr;</i>, voice or sound, the root of <i>phonics</i>, <i>phoneme</i> and "
              "<i>telephone</i>. No one person named it. Benjamin Lee Whorf coined <i>allophone</i> around 1929 for the "
              "phones that count as one phoneme.",
              [("Phone (phonetics)", W("Phone_(phonetics)")), ("Allophone", W("Allophone"))]),
    "phonetics": ("phonetics", "noun",
                  "The study of phones: how the mouth makes them, how they travel through the air, and how the ear takes them in.",
                  None, None,
                  "From Greek <i>ph&omacr;n&emacr;tik&oacute;s</i>, of speech. The International Phonetic Alphabet, first "
                  "published in 1888, gives each phone one symbol.",
                  [("Merriam-Webster, <i>phonetic</i>", "https://www.merriam-webster.com/dictionary/phonetic"),
                   ("Wikipedia, History of the International Phonetic Alphabet", "https://en.wikipedia.org/wiki/History_of_the_International_Phonetic_Alphabet")]),
    "phoneme": ("phoneme", "noun",
                "A speech sound that tells words apart in one language. Change it and the word changes: <i>kit</i> and "
                "<i>kid</i>. Phonemes are written between slashes: /t/, /d/.",
                "A phoneme gathers the phones a language treats as one sound. Graphemes spell it.",
                ("ship", "circle", "<i>ship</i> has three phonemes, so it gets three circles: /&#643;/, /&#618;/, /p/."),
                "Antoni Dufriche-Desgenettes was writing French <i>phon&egrave;me</i> for a speech sound by 1865, though "
                "it is usually dated 1873. Jan Baudouin de Courtenay and Miko&#322;aj Kruszewski, at Kazan in the 1870s "
                "and 1880s, gave it its modern sense. Nikolai Trubetzkoy defined it as the smallest unit that tells words "
                "apart (<i>Grundz&uuml;ge der Phonologie</i>, 1939).",
                [("Joachim Mugdan, &ldquo;On the origins of the term <i>phoneme</i>,&rdquo; <i>Historiographia Linguistica</i> 38 (2011)",
                  "https://www.benjamins.com/online/hl/articles/hl.38.1-2.03mug"),
                 ("Jan Baudouin de Courtenay", W("Jan_Baudouin_de_Courtenay"))]),
    "phonology": ("phonology", "noun",
                  "The study of a language&rsquo;s phonemes: which sounds it tells apart, and the orders they may come in.",
                  None, None,
                  "Trubetzkoy and the Prague linguists made phonology a field of its own in the 1920s and 1930s, building "
                  "on the Kazan school.", [("Nikolai Trubetzkoy", W("Nikolai_Trubetzkoy"))]),
    "grapheme": ("grapheme", "noun",
                 "A letter or team of letters that spells one phoneme: the <i>sh</i>, the <i>i</i> and the <i>p</i> of "
                 "<i>ship</i>. A grapheme can be one letter, two (<i>sh</i>), three (<i>igh</i>) or four (the <i>ough</i> "
                 "of <i>thorough</i>).",
                 "Graphemes aren&rsquo;t a ring. Spelling runs beside the rings and ties to three of them. A grapheme "
                 "spells a phoneme. Strung together, graphemes spell a morpheme. Spaces set off a word.",
                 ("ship", "bond", "The bar joins <i>s</i> and <i>h</i>: two letters, one grapheme, one phoneme."),
                 "Baudouin de Courtenay is usually credited with the word, early in the twentieth century, for the "
                 "mind&rsquo;s picture of a letter. Aarni Penttil&auml; used it in 1932, and Benjamin Lee Whorf and W. "
                 "Freeman Twaddell in the 1930s. Two senses are in use. Phonics, and this site, use the first: letters "
                 "that spell a phoneme. Some writing-system research uses the smallest unit that tells written words apart.",
                 [("Dimitrios Meletis, &ldquo;The grapheme as a universal basic unit of writing,&rdquo; <i>Writing Systems Research</i> (2019)",
                   "https://www.tandfonline.com/doi/full/10.1080/17586801.2019.1697412")]),
    "orthography": ("orthography", "noun",
                    "A language&rsquo;s spelling system: its graphemes, and the patterns for which one to use where. "
                    "English orthography spells sounds, and it also keeps the parts of words looking the same.",
                    None, None,
                    "From Greek <i>orthos</i>, straight or correct, and <i>graphia</i>, writing: correct writing.",
                    [("Etymonline, <i>orthography</i>", "https://www.etymonline.com/word/orthography")]),
    "morpheme": ("morpheme", "noun",
                 "The smallest part of a word that carries meaning: a base like <i>sign</i>, a prefix like <i>re-</i>, a "
                 "suffix like <i class=\"nw\">-al</i>.",
                 "A morpheme is said in phonemes and spelled in graphemes. Morphemes join at seams to make words, and "
                 "a word&rsquo;s meaning is built from theirs.",
                 ("signal", "seam", "<i>signal</i> is <i>sign + al</i>: two morphemes, one seam."),
                 "Baudouin de Courtenay and Kruszewski worked out the idea at Kazan in the early 1880s, alongside the "
                 "phoneme. Antoine Meillet&rsquo;s French <i>morph&egrave;me</i> spread it. Leonard Bloomfield made it "
                 "the smallest unit of meaning in <i>Language</i> (1933).",
                 [("<i>Historiographia Linguistica</i> 28, on the morpheme at Kazan", "https://www.jbe-platform.com/content/journals/10.1075/hl.28.1.08com"),
                  ("LINGUIST List, the early sense of <i>morpheme</i> (2011)", "https://listserv.linguistlist.org/pipermail/linguist/2011-June/053579.html")]),
    "morphology": ("morphology", "noun",
                   "The study of morphemes: how words are built from parts, and how a family of words shares a base.",
                   None, None,
                   "Johann Wolfgang von Goethe coined <i>Morphologie</i> for the study of living forms, in notes from 1796. "
                   "August Schleicher applied it to language in 1859.",
                   [("wordorigins.org, <i>morphology</i>", "https://wordorigins.org/big-list-entries/morphology")]),
    "word": ("word", "noun",
             "A unit that can stand alone in speech and in writing. In print it sits between spaces.",
             "A word is one morpheme or several, joined. In a sentence it takes a job.",
             (None, None, "<i>sign</i>, <i>signal</i>, <i>signature</i>: one base, three words."),
             "Leonard Bloomfield defined the word as a minimum free form: the smallest form that can be said on its own. "
             "It is definition 11 of his &ldquo;A Set of Postulates for the Science of Language&rdquo; (1926).",
             [("Leonard Bloomfield, &ldquo;A Set of Postulates for the Science of Language,&rdquo; <i>Language</i> 2 (1926), pp. 153&ndash;164",
               "https://pure.mpg.de/pubman/item/item_2282987_2/component/file_2282986/Bloomfield_1926_Set_Postulates.pdf")]),
    "sentence": ("sentence", "noun",
                 "Words put in order to make a claim or ask a question.",
                 "Words take jobs in a sentence: actor, operator, action, acted-on. The order carries meaning the words "
                 "alone don&rsquo;t. The jobs are on <a href=\"definitions.html#sentences\">Definitions</a>.",
                 (None, None, "<i>She could go.</i> <i>Could she go?</i> The same words; the order makes one a claim and one a question."),
                 None, []),
    "syntax": ("syntax", "noun",
               "The study of how words are put in order to make sentences.",
               None, None,
               "From Greek <i>syntaxis</i>, an arranging. Apollonius Dyscolus wrote the first Greek book on it, <i>On "
               "Syntax</i>, in the second century.",
               [("Britannica, Apollonius Dyscolus", "https://www.britannica.com/biography/Apollonius-Dyscolus")]),
    "meaning": ("meaning", "noun",
                "What a part, a word or a sentence says, and what it does when someone uses it.",
                "Meaning is the outer ring, and every ring inside serves it. Morphemes bring meaning into a word; a "
                "sentence brings it into use.",
                None, None, []),
    "semantics": ("semantics", "noun",
                  "The study of meaning. The study of meaning in use, in context, is pragmatics.",
                  None, None,
                  "Michel Br&eacute;al named it, French <i>s&eacute;mantique</i>, in 1883. Charles Morris (1938) set "
                  "semantics beside syntax and pragmatics.",
                  [("Semantics", W("Semantics"))]),
    "morphophonemics": ("morphophonemics", "noun",
                        "How a morpheme&rsquo;s sounds change when it joins other morphemes. Also called morphophonology, "
                        "or morphonology.",
                        "It is the bridge from the morpheme ring back to the phoneme ring. The morpheme stays the same "
                        "part; its phonemes shift.",
                        ("sign|signal", None, "<i>sign</i> has a long i and a silent g. In <i>signal</i> the i is short and "
                                              "the g is said. The spelling keeps the morpheme the same."),
                        "Baudouin de Courtenay studied these alternations in 1894. Nikolai Trubetzkoy proposed "
                        "morphonology as its own chapter of linguistics in 1929. Leonard Bloomfield&rsquo;s <i>Menomini "
                        "Morphophonemics</i> (1939) gave the English name. Noam Chomsky and Morris Halle (1968) argued that "
                        "English spelling is close to optimal because it keeps morphemes whole. Later studies find that "
                        "claim goes too far.",
                        [("Jan Baudouin de Courtenay", W("Jan_Baudouin_de_Courtenay")),
                         ("<i>Trubetzkoy&rsquo;s Orphan</i> (Benjamins)", "https://www.benjamins.com/catalog/cilt.144"),
                         ("University of Alberta, &ldquo;Sorry, Chomsky&rdquo; (2016)",
                          "https://www.ualberta.ca/science/news/2016/august/sorry-chomsky-english-spelling-is-hardly-close-to-optimal.html")]),
    "orthographic mapping": ("orthographic mapping", "noun",
                             "How a reader stores a word: by connecting its graphemes to its phonemes, so its spelling, "
                             "pronunciation and meaning are kept together.",
                             "It crosses the rings: phonemes, graphemes, morphemes and meaning bonded in one memory. Once "
                             "a word is mapped, it is read on sight and spelled from memory.",
                             ("note", "full", "The marks show what mapping connects: each sound to its letters, and the "
                                              "silent <i>e</i> to the long <i>o</i>."),
                             "The term and the account are Linnea Ehri&rsquo;s, from her research on how readers learn words by sight. Her 2014 paper sets them out.",
                             [("Linnea Ehri, &ldquo;Orthographic Mapping in the Acquisition of Sight Word Reading, Spelling "
                               "Memory, and Vocabulary Learning,&rdquo; <i>Scientific Studies of Reading</i> 18 (2014)", EHRI)]),
}

# The rings, centre outward: (unit, the field that studies it, system: sound, spelling or meaning)
RINGS = [("phone", "phonetics", "sound"), ("phoneme", "phonology", "sound"),
         ("morpheme", "morphology", "mean"), ("word", None, "mean"), ("sentence", "syntax", "mean"),
         ("meaning", "semantics", "mean")]
# The bridges, drawn across the rings: (term, from ring, to ring, angle in degrees, clockwise from 3 o'clock)
BRIDGES = [("morphophonemics", 1, 2, 128), ("orthographic mapping", 1, 5, 58)]
BESIDE = ("grapheme", "orthography")     # spelling: not a ring, a band beside the rings from phoneme out to word
R0, STEP_R = 74, 62          # the centre's radius, then each ring's width


def slug(t): return "sys-" + t.replace(" ", "-")


def radius(i): return R0 + STEP_R * i      # outer radius of ring i


def spiral_fig():
    """The six levels as a Fibonacci spiral (17 December 2026, Dante: the spiral goes on this page "as an illustration,
    maybe"). Squares of side 1, 1, 2, 3, 5, 8, one per ring and in the rings' order, each a link to its definition.
    Spelling has no square, as it has no ring. The drawing is ours; the page says so."""
    import spiral
    U = 60
    for flag in (True, False):
        sq, W, H, _ = spiral.tiling(len(RINGS), flag)
        wide, out = W > H, []            # with six squares the tiling's own wide and tall swap, so go by the shape
        for (x, y, s), (unit, field, sysm) in zip(sq, RINGS):
            X, Y, S = x * U, y * U, s * U
            fs = min(S * 0.2, 40, S * 0.86 / (len(unit) * 0.6))
            out.append(f'<a href="#{slug(unit)}" class="sq r-{sysm}" data-sp="{unit}" aria-label="{unit}{", studied in " + field if field else ""}">'
                       f'<rect x="{X}" y="{Y}" width="{S}" height="{S}"/>'
                       f'<text class="t-unit" x="{X + S / 2}" y="{Y + S / 2 + (fs * 0.1 if field and s > 1 else fs * 0.35):.1f}" font-size="{fs:.1f}">{unit}</text>'
                       + (f'<text class="t-field" x="{X + S / 2}" y="{Y + S / 2 + fs * 1.05:.1f}" font-size="{fs * 0.62:.1f}">{field}</text>' if field and s > 1 else "")
                       + '</a>')
        yield (f'<svg class="sys-sp {"sp-wide" if wide else "sp-tall"}" viewBox="-3 -3 {W * U + 6} {H * U + 6}" role="group" '
               f'aria-label="The six levels as a spiral of squares, phone in the smallest and meaning in the largest">'
               + "".join(out) + f'<path class="arc" d="{spiral.arcs(sq)}" transform="scale({U})" vector-effect="non-scaling-stroke"/></svg>')


def target():
    out = []
    for i in range(len(RINGS) - 1, -1, -1):              # largest first, so each ring's visible band is its own
        unit, field, sysm = RINGS[i]
        out.append(f'<a href="#{slug(unit)}" class="ring r-{sysm}" data-k="{unit}" aria-label="{unit}'
                   f'{", studied in " + field if field else ""}"><circle r="{radius(i)}"/></a>')
    for i, (unit, field, _) in enumerate(RINGS):
        mid = 0 if i == 0 else -(radius(i) + radius(i - 1)) / 2
        out.append(f'<text class="t-unit" y="{mid - (3 if field else -10):.0f}">{unit}</text>')
        if field: out.append(f'<text class="t-field" y="{mid + 20:.0f}">{field}</text>')
    for term, a, b, deg in BRIDGES:
        th = math.radians(deg)
        r1, r2 = radius(a - 1) + 14, radius(b) - 8
        x1, y1, x2, y2 = r1 * math.cos(th), r1 * math.sin(th), r2 * math.cos(th), r2 * math.sin(th)
        px, py = (radius(b) + 30) * math.cos(th), (radius(b) + 30) * math.sin(th)
        wpx = 11.6 * len(term) + 34
        out.append(f'<a href="#{slug(term)}" class="bridge" data-k="{term}" aria-label="{term}, a bridge across the rings">'
                   f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
                   f'<circle class="end" cx="{x1:.1f}" cy="{y1:.1f}" r="7"/><circle class="end" cx="{x2:.1f}" cy="{y2:.1f}" r="7"/>'
                   f'<rect x="{px - wpx / 2:.1f}" y="{py - 21:.1f}" width="{wpx:.1f}" height="42" rx="21"/>'
                   f'<text x="{px:.1f}" y="{py + 7:.1f}">{term}</text></a>')
    bx, bw = radius(0) + 8, radius(3) - radius(0) - 16       # the spelling band, across phoneme, morpheme and word
    out.append(f'<a href="#{slug(BESIDE[0])}" class="band" data-k="{BESIDE[0]}" aria-label="{BESIDE[0]}, studied in {BESIDE[1]}: spelling, beside the rings">'
               f'<rect x="{bx}" y="-34" width="{bw}" height="68" rx="14"/>'
               f'<text class="t-unit" x="{bx + bw / 2}" y="-3">{BESIDE[0]}</text><text class="t-field" x="{bx + bw / 2}" y="22">{BESIDE[1]}</text></a>')
    E = radius(len(RINGS) - 1) + 60
    return (f'<svg class="sys-svg" viewBox="{-E} {-E + 48} {2 * E} {2 * E - 96}" role="group" '
            f'aria-label="Speech and meaning as rings: phone at the centre, then phoneme, morpheme, word, sentence and meaning, with spelling as a band across them">'
            f'{"".join(out)}</svg>')


CSS = """
.sys-svg .band rect { fill: color-mix(in srgb, var(--subject) 22%, var(--card)); stroke: var(--subject); stroke-width: 1.5; cursor: pointer; }
.sys-svg .band:hover rect, .sys-svg .band.on rect { fill: color-mix(in srgb, var(--subject) 40%, var(--card)); stroke-width: 2.5; }
.tri { max-width: 860px; }
.tri-svg { width: 100%; height: auto; display: block; font-family: var(--body); }
.tri-svg .edge line { stroke: var(--line); stroke-width: 5; stroke-linecap: round; }
.tri-svg .edge { cursor: pointer; outline: none; }
.tri-svg .edge:focus-visible rect { stroke: var(--modal); stroke-width: 3; }
.tri-svg .edge rect { fill: var(--paper); stroke: var(--ink); stroke-width: 1.5; }
.tri-svg .edge text { font-size: 19px; font-weight: 600; text-anchor: middle; fill: var(--ink); pointer-events: none; }
.tri-svg .edge:hover rect, .tri-svg .edge.on rect { fill: color-mix(in srgb, var(--modal) 30%, var(--paper)); stroke: var(--modal); }
.tri-svg .edge.on line { stroke: var(--modal); }
.tri-svg .node rect { stroke: var(--line); stroke-width: 1.5; }
.tri-svg .n-mean rect { fill: color-mix(in srgb, var(--modal) 14%, var(--card)); }
.tri-svg .n-spell rect { fill: color-mix(in srgb, var(--subject) 20%, var(--card)); }
.tri-svg .n-sound rect { fill: color-mix(in srgb, var(--verb) 15%, var(--card)); }
.tri-svg .node text { text-anchor: middle; fill: var(--ink); }
.tri-svg .node .nn { font-size: 26px; font-weight: 600; }
.tri-svg .node .ns { font-size: 16px; fill: var(--soft); font-style: italic; font-family: var(--display); }
.tri-svg .tw [class*="nz"] { transition: opacity .3s; }
.tri-svg .tw[hidden] { display: none; }
.tri[data-tie="ss"] .tw :is(.nz8, .nz9), .tri[data-tie="sm"] .tw :is(.nz1, .nz2, .nz3, .nz4, .nz6),
.tri[data-tie="pm"] .tw :is(.nz4, .nz6, .nz8) { opacity: .12; }
.tri[data-tie="pm"] .tw .nz5 { opacity: .3; }
.tri-pick { display: flex; flex-wrap: wrap; gap: 8px; margin: 6px 0 10px; }
.tri-pick button { font: inherit; padding: 6px 16px; border-radius: 999px; border: 1px solid var(--line); background: var(--card); color: var(--ink); cursor: pointer; }
.tri-pick button[aria-pressed="true"] { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.tri-cap { background: var(--card); border: 1px solid var(--line); border-radius: 14px; padding: 14px 18px; margin: 10px 0 0; min-height: 5.2em; }
.tri-cap b { display: block; font-size: .74rem; letter-spacing: .08em; text-transform: uppercase; color: var(--soft); font-weight: 500; }

.sys-grid { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 28px; align-items: start; }
@media (max-width: 860px) { .sys-grid { grid-template-columns: 1fr; } }
.sys-svg { width: 100%; height: auto; display: block; font-family: var(--body); }
.sys-svg .ring circle { stroke: var(--line); stroke-width: 1.5; cursor: pointer; transition: fill .2s; }
.sys-spfig { max-width: 760px; }
.sys-sp { display: block; width: 100%; height: auto; }
.sys-sp.sp-tall { display: none; }
@media (max-width: 620px) { .sys-sp.sp-wide { display: none; } .sys-sp.sp-tall { display: block; max-width: 420px; } }
.sys-sp rect { stroke: var(--ink); stroke-width: 1.5; }
.sys-sp .r-sound rect { fill: color-mix(in srgb, var(--verb) 13%, var(--card)); }
.sys-sp .r-mean rect { fill: color-mix(in srgb, var(--modal) 11%, var(--card)); }
.sys-sp a:hover rect, .sys-sp a:focus-visible rect { stroke-width: 3.5; }
.sys-sp text { text-anchor: middle; fill: var(--ink); pointer-events: none; }
.sys-sp .t-unit { font-weight: 600; }
.sys-sp .t-field { fill: var(--soft); font-style: italic; font-family: var(--display); }
.sys-sp .arc { fill: none; stroke: var(--ink); stroke-width: 2.5; opacity: .55; pointer-events: none; }
.sys-svg .r-sound circle { fill: color-mix(in srgb, var(--verb) 13%, var(--card)); }
.sys-svg .r-spell circle { fill: color-mix(in srgb, var(--subject) 15%, var(--card)); }
.sys-svg .r-mean circle { fill: color-mix(in srgb, var(--modal) 11%, var(--card)); }
.sys-svg .ring[data-k="word"] circle, .sys-svg .ring[data-k="meaning"] circle { fill: color-mix(in srgb, var(--modal) 5%, var(--card)); }
.sys-svg .ring:hover circle, .sys-svg .ring:focus-visible circle { fill: color-mix(in srgb, var(--modal) 24%, var(--card)); }
.sys-svg .ring.on circle { fill: color-mix(in srgb, var(--modal) 34%, var(--card)); stroke: var(--modal); stroke-width: 2.5; }
.sys-svg a:focus-visible { outline: none; }
.sys-svg text { text-anchor: middle; pointer-events: none; fill: var(--ink); }
.sys-svg .t-unit { font-size: 29px; font-weight: 600; }
.sys-svg .t-field { font-size: 20px; fill: var(--soft); font-style: italic; font-family: var(--display); }
.sys-svg .bridge { cursor: pointer; }
.sys-svg .bridge line { stroke: var(--ink); stroke-width: 7; stroke-linecap: round; opacity: .32; stroke-dasharray: 2 13; }
.sys-svg .bridge .end { fill: var(--ink); opacity: .45; }
.sys-svg .bridge rect { fill: var(--paper); stroke: var(--ink); stroke-width: 1.5; }
.sys-svg .bridge text { font-size: 21px; font-weight: 600; }
.sys-svg .bridge:hover rect, .sys-svg .bridge:focus-visible rect, .sys-svg .bridge.on rect { fill: color-mix(in srgb, var(--modal) 30%, var(--paper)); stroke: var(--modal); }
.sys-svg .bridge.on line { opacity: .7; stroke: var(--modal); }
.sys-key { display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: .88rem; color: var(--soft); margin: 10px 0 0; }
.sys-key span::before { content: ""; display: inline-block; width: .9em; height: .9em; border-radius: 50%; margin-right: 6px; vertical-align: -1px; border: 1px solid var(--line); }
.sys-key .k-sound::before { background: color-mix(in srgb, var(--verb) 22%, var(--card)); }
.sys-key .k-spell::before { background: color-mix(in srgb, var(--subject) 25%, var(--card)); }
.sys-key .k-mean::before { background: color-mix(in srgb, var(--modal) 20%, var(--card)); }
.sys-chips { display: flex; flex-wrap: wrap; gap: 6px; margin: 14px 0 14px; padding: 0; list-style: none; }
.sys-chips a { display: inline-block; padding: 4px 12px; border: 1px solid var(--line); border-radius: 999px; text-decoration: none; color: var(--ink); background: var(--card); font-size: .9rem; }
.sys-chips a.on { border-color: var(--modal); background: color-mix(in srgb, var(--modal) 18%, var(--card)); }
.sys-panel { position: sticky; top: 16px; }
.sys-entry { background: var(--card); border: 1px solid var(--line); border-radius: 14px; padding: 18px 22px; margin: 0 0 16px; }
.sys-entry h2 { font-size: 1.7rem; }
.sys-entry h2 .pos, .sys-entry h3 .pos { font-family: var(--body); font-size: .8rem; color: var(--soft); font-weight: 400; margin-left: 6px; }
.sys-entry h3 { font-size: 1.2rem; margin-top: 16px; padding-top: 12px; border-top: 1px solid var(--line); }
.sys-entry p { margin: .55em 0; line-height: 1.55; }
.sys-entry .lab { display: block; font-size: .74rem; letter-spacing: .08em; text-transform: uppercase; color: var(--soft); margin-bottom: 2px; }
.sys-entry .hist { font-size: .95rem; }
.sys-entry .src { font-size: .82rem; color: var(--soft); }
.sys-entry figure { margin: 10px 0; display: flex; gap: 18px; flex-wrap: wrap; align-items: end; }
.sys-entry figure svg { max-height: 110px; width: auto; max-width: 100%; }
.sys-entry figcaption { flex-basis: 100%; font-size: .93rem; color: var(--ink); }
.sys-steps { display: flex; justify-content: space-between; gap: 8px; margin-top: 12px; }
.sys-steps button { font: inherit; font-size: .9rem; padding: 6px 14px; border-radius: 999px; border: 1px solid var(--line); background: var(--paper); color: var(--ink); cursor: pointer; }
.sys-steps button[disabled] { visibility: hidden; }
html.sys-js .sys-entry { display: none; }
html.sys-js .sys-entry.on { display: block; }
"""

JS = """<script>(() => {
  const root = document.documentElement; root.classList.add('sys-js');
  const order = %s;
  const entries = [...document.querySelectorAll('.sys-entry')];
  const marks = [...document.querySelectorAll('[data-k]')];
  function show(k, push) {
    const id = 'sys-' + k.replace(/ /g, '-');
    if (!document.getElementById(id)) return;
    entries.forEach(e => e.classList.toggle('on', e.id === id));
    marks.forEach(m => m.classList.toggle('on', m.dataset.k === k));
    if (push) try { history.replaceState(null, '', '#' + id); } catch (e) {}
    if (push && matchMedia('(max-width: 860px)').matches) document.getElementById(id).scrollIntoView({behavior: 'smooth', block: 'start'});
  }
  marks.forEach(m => m.addEventListener('click', ev => { ev.preventDefault(); show(m.dataset.k, true); }));
  document.querySelectorAll('[data-sp]').forEach(a => a.addEventListener('click', ev => { ev.preventDefault(); show(a.dataset.sp, true);
    document.getElementById('levels').scrollIntoView({behavior: 'smooth', block: 'start'}); }));
  document.querySelectorAll('[data-go]').forEach(b => b.addEventListener('click', () => show(b.dataset.go, true)));
  const h = decodeURIComponent(location.hash.replace(/^#sys-/, '')).replace(/-/g, ' ');
  show(order.includes(h) || h === 'orthographic mapping' || h === 'morphophonemics' || h === 'grapheme' ? h : 'phone', false);
  // the three systems: pick a word, pick a tie
  const tri = document.querySelector('.tri'); if (!tri) return;
  const caps = JSON.parse(tri.dataset.caps), cap = tri.querySelector('.tri-cap');
  let word = 'sign', tie = '';
  function draw() {
    tri.dataset.tie = tie;
    tri.querySelectorAll('.tw').forEach(g => g.toggleAttribute('hidden', g.dataset.w !== word));
    tri.querySelectorAll('.tri-pick button').forEach(b => b.setAttribute('aria-pressed', b.dataset.w === word));
    tri.querySelectorAll('.edge').forEach(e => e.classList.toggle('on', e.dataset.tie === tie));
    cap.innerHTML = tie ? '<b>' + caps.names[tie] + '</b>' + caps[word][tie] : caps.start;
  }
  tri.querySelectorAll('.tri-pick button').forEach(b => b.addEventListener('click', () => { word = b.dataset.w; draw(); }));
  tri.querySelectorAll('.edge').forEach(e => { const go = ev => { ev.preventDefault(); tie = tie === e.dataset.tie ? '' : e.dataset.tie; draw(); };
    e.addEventListener('click', go); e.addEventListener('keydown', ev => { if (ev.key === 'Enter' || ev.key === ' ') go(ev); }); });
  draw();
})();</script>"""


def write(door_page, X):
    import json, pathlib, re
    import gym
    from noun_codes import NOUN_CODES
    here = pathlib.Path(__file__).resolve().parent
    LW = X["LW"]
    pool = dict(X["auto_codes"]); pool.update(NOUN_CODES); pool.update(gym.codes())
    for fn in ("more_codes.json", "family_codes.json"): pool.update(json.loads((here / "data" / fn).read_text(encoding="utf-8")))
    import site_codes
    pool.update(site_codes.SITE_CODES); pool.update(site_codes.SITE_RULED)

    def draw(w, mark):
        had = w in LW.W
        if not had: LW.W[w] = pool[w]
        try:
            if mark in (None, "full"): svg = X["svg_of"](w, 56, label=f"{w}, marked")
            else: svg = LW.svg_one_mark(w, mark, F=56.0, label=f"{w}, with only its {mark}s drawn")
        finally:
            if not had: LW.W.pop(w, None)
        return re.sub(r' style="[^"]*"', "", svg, count=1)

    def block(k, head="h2"):
        term, pos, what, fits, ex, hist, srcs = ENTRIES[k]
        out = [f'<{head}>{term} <span class="pos">{pos}</span></{head}>', f'<p><span class="lab">What it is</span>{what}</p>']
        if fits: out.append(f'<p><span class="lab">How it fits</span>{fits}</p>')
        if ex:
            words, mark, cap = ex
            pics = "".join(draw(w, mark) for w in words.split("|")) if words else ""
            out.append(f'<figure>{pics}<figcaption>{cap}</figcaption></figure>')
        if hist:                                    # the sources sit inside the paragraph they support (30 November 2026)
            src = (' <span class="src">Sources: ' + "; ".join(f'<a href="{u}">{t}</a>' for t, u in srcs) + ".</span>") if srcs else ""
            out.append(f'<p class="hist"><span class="lab">Who named it</span>{hist}{src}</p>')
        return "".join(out)

    # ---- three systems, tied (29 November 2026): sign and signal in the middle, each tie lighting the marks that serve it
    TRI_CAPS = {
        "names": {"ss": "Spelling to sound", "sm": "Spelling to meaning", "pm": "Sound to meaning"},
        "start": "Choose a tie on the triangle to see which marks serve it. Then switch to <i>signal</i> and watch the <i>g</i> change sides.",
        "sign": {"ss": "Four letters, three sounds. <i>S</i>, <i>i</i> and <i>n</i> each get a circle, and the bar marks the long <i>i</i>. The <i>g</i> gets no circle.",
                 "sm": "The <i>g</i> spells no sound here, so it sits in a cone. It stays because <i>sign</i> is the base of <i>signal</i>, <i>signature</i> and <i>design</i>.",
                 "pm": "Said aloud, <i>sign</i> is three sounds that mean a mark that tells you something. The ear gets no <i>g</i>."},
        "signal": {"ss": "Six letters, six sounds. Now the <i>g</i> gets a circle, and the <i>i</i> has a cup: it is short.",
                   "sm": "The seam shows <i>sign + al</i>. The base is spelled just as it is in <i>sign</i>, though it sounds different.",
                   "pm": "The base&rsquo;s sounds shift when <i class=\"nw\">-al</i> joins: a short <i>i</i>, and a <i>g</i> you can hear. Linguists call that shift morphophonemics."},
    }
    def tword(w, cx, cy, scale):
        had = w in LW.W
        if not had: LW.W[w] = pool[w]
        try: g, ww, hh = LW.svg_word(w, 80.0, 0.0, cls=True)
        finally:
            if not had: LW.W.pop(w, None)
        g = re.sub(r'<rect class="wt"[^>]*/>', "", g).replace(' dr"', '"')
        return (f'<svg class="tw" data-w="{w}" x="{cx - ww * scale / 2:.0f}" y="{cy - hh * scale / 2:.0f}" width="{ww * scale:.0f}" height="{hh * scale:.0f}" '
                f'viewBox="0 0 {ww:.0f} {hh:.0f}" role="img" aria-label="{w}, marked"{"" if w == "sign" else " hidden"}>{g}</svg>')
    M, SP, SO = (450, 62), (150, 500), (750, 500)
    def node(c, cls, name, sub):
        return (f'<g class="node {cls}"><rect x="{c[0] - 120}" y="{c[1] - 40}" width="240" height="80" rx="18"/>'
                f'<text class="nn" x="{c[0]}" y="{c[1] - 3}">{name}</text><text class="ns" x="{c[0]}" y="{c[1] + 22}">{sub}</text></g>')
    def edge(a, b, tie, label, dx=0):
        t = 0.5 if not dx else 0.6               # a sloping tie's label sits toward meaning, clear of the word
        mx, my = a[0] + (b[0] - a[0]) * t + dx, a[1] + (b[1] - a[1]) * t
        wpx = 10.5 * len(label) + 36
        return (f'<g class="edge" data-tie="{tie}" tabindex="0" role="button" aria-label="{label}"><line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>'
                f'<rect x="{mx - wpx / 2:.0f}" y="{my - 20:.0f}" width="{wpx:.0f}" height="40" rx="20"/><text x="{mx:.0f}" y="{my + 6:.0f}">{label}</text></g>')
    tri = (f'<svg class="tri-svg" viewBox="0 0 900 560" role="group" aria-label="Three systems, meaning, spelling and sound, with a tie between each pair and a marked word in the middle">'
           + edge(SP, M, "sm", "keeps the part", -40) + edge(SO, M, "pm", "says the word", 40) + edge(SP, SO, "ss", "spells the sounds")
           + node(M, "n-mean", "meaning", "morphemes, words, sentences") + node(SP, "n-spell", "spelling", "graphemes") + node(SO, "n-sound", "sound", "phones, phonemes")
           + tword("sign", 450, 356, 0.8) + tword("signal", 450, 356, 0.8) + "</svg>")
    tri_html = f"""<div class="tri" data-tie="" data-caps="{html.escape(json.dumps(TRI_CAPS), quote=True)}">
<div class="tri-pick" role="group" aria-label="The word"><button type="button" data-w="sign" aria-pressed="true">sign</button><button type="button" data-w="signal" aria-pressed="false">signal</button></div>
{tri}
<p class="tri-cap" aria-live="polite">{TRI_CAPS["start"]}</p>
</div>"""

    order = [u for u, _, _ in RINGS]
    arts = []
    for i, (unit, field, _) in enumerate(RINGS):
        inner = order[i - 1] if i else None
        outer = order[i + 1] if i + 1 < len(order) else None
        steps = (f'<div class="sys-steps"><button type="button" data-go="{inner or ""}"{"" if inner else " disabled"}>&larr; In: {inner or ""}</button>'
                 f'<button type="button" data-go="{outer or ""}"{"" if outer else " disabled"}>Out: {outer or ""} &rarr;</button></div>')
        fld = f'<div class="fld">{block(field, "h3")}</div>' if field else ""
        ring_word = "the centre" if i == 0 else f"ring {i + 1} from the centre"
        arts.append(f'<article class="sys-entry" id="{slug(unit)}" aria-label="{unit}"><p class="eyebrow">{ring_word.capitalize()}</p>'
                    f'{block(unit)}{fld}{steps}</article>')
    for term, a, b, _ in BRIDGES:
        arts.append(f'<article class="sys-entry" id="{slug(term)}" aria-label="{term}"><p class="eyebrow">A bridge: {order[a]} to {order[b]}</p>'
                    f'{block(term)}</article>')
    arts.append(f'<article class="sys-entry" id="{slug(BESIDE[0])}" aria-label="{BESIDE[0]}"><p class="eyebrow">Beside the rings: spelling</p>'
                f'{block(BESIDE[0])}<div class="fld">{block(BESIDE[1], "h3")}</div></article>')
    chips = "".join(f'<li><a href="#{slug(u)}" data-k="{u}">{u}</a></li>' for u in order + [BESIDE[0]]) + \
            "".join(f'<li><a href="#{slug(t)}" data-k="{t}">{t}</a></li>' for t, *_ in BRIDGES)

    body = f"""<style>{CSS}</style>
<section class="hero"><div class="wrap">
<p class="eyebrow">System definitions &middot; <a href="definitions.html#system">Definitions</a></p>
<h1>How it fits together</h1>
<p class="lead">Meaning, sound and spelling are three systems, and a reader ties each one to the other two. The notation draws those ties on the word.</p>
</div></section>
<section class="about" id="three"><div class="wrap">
<h2>Three systems, tied</h2>
<p class="sub">Spelling isn&rsquo;t a level between sounds and parts. It is a system of its own, and it ties to sound and to meaning separately. In <i>sign</i>, the <i>g</i> serves meaning and not sound.</p>
{tri_html}
<p class="sub">Meaning comes first, then speech. Spelling is learned on top of speech, and the marks are drawn on the spelling. That is the order they arrive. In a reader, all three work at once.</p>
</div></section>
<section class="about" id="levels"><div class="wrap">
<h2>The levels of speech and meaning</h2>
<p class="sub">Linguists draw speech and meaning as levels, from a single speech sound to meaning in use. Spelling is the green band: it runs beside the levels and ties to three of them. Choose a ring, the band or a dotted bridge to read what it is and who named it.</p>
</div><div class="wrap sys-grid">
<div class="sys-fig">
{target()}
<p class="sys-key"><span class="k-sound">sound</span><span class="k-spell">spelling</span><span class="k-mean">meaning</span></p>
<ul class="sys-chips" aria-label="Every term on the rings">{chips}</ul>
<p class="sub">The rings are an order, not boxes inside boxes. A morpheme is said in phonemes and spelled in graphemes. One letter can sit at three levels at once: <i>I</i> is a grapheme, a morpheme and a word.</p>
</div>
<div class="sys-panel" aria-live="polite">{"".join(arts)}</div>
</div></section>
<section class="about" id="spiral"><div class="wrap">
<h2>The levels as a spiral</h2>
<p class="sub">The same six levels in the same order, drawn as squares. Each new square sits along the whole of what came before it, as each level is built from the ones inside it. Choose a square to read its definition.</p>
<div class="sys-spfig">{"".join(spiral_fig())}</div>
<p class="sub">The sides run 1, 1, 2, 3, 5, 8, the Fibonacci numbers. They show the order. They don&rsquo;t measure how much there is to learn at a level.</p>
</div></section>
<section class="about"><div class="wrap prose">
<h2>Where the pictures come from</h2>
<p>The triangle follows Mark Seidenberg and James McClelland&rsquo;s model of word reading. In it, spelling, sound and meaning are each connected to the other two (<a href="https://doi.org/10.1037/0033-295X.96.4.523"><i>Psychological Review</i> 96, 1989</a>). Linnea Ehri&rsquo;s orthographic mapping describes the same bonds forming as a word is learned (<a href="{EHRI}">2014</a>).</p>
<p>Linguists often draw the levels of language as rings: speech sounds at the centre, meaning in context at the edge. One public-domain version is <a href="{COMMONS}">on Wikimedia Commons</a>, after a figure by the US National Visualization and Analytics Center.</p>
<p>That picture has no graphemes and no orthography, since it shows a language as it is spoken. Here spelling is set beside the rings as a band. The same terms are listed on <a href="definitions.html#system">Definitions</a>.</p>
<p>The spiral is our own drawing of those levels. It adds no claim to the rings.</p>
</div></section>
{JS % json.dumps(order)}"""
    door_page("system", "How it fits together · Sounds and Words, Assembled",
              "Meaning, sound and spelling as three systems tied in pairs, shown on sign and signal; then the levels of speech and meaning as rings, each with who named it.",
              body)
