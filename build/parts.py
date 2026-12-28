"""The Parts layer (parts.html), made 10 November 2026: every analysed word, gathered by the parts it is built from.

A dictionary files words by their first letter, which scatters a part across the alphabet: the -ion words are under
a, c, d, n and every other letter. Here a part gathers its words, wherever it sits in them, each shown as a word sum,
so a teacher can pull up every word with -ion, or with re-, and see what stacks with what.

The word sums come from four places, in this order (a word keeps the first sum it gets):
- the root families (roots.py): *leg- and hap, with the meanings of their parts;
- the note family on the Words layer (landing.MORPH);
- the grade 3 word sum cards (word_sum_codes.py), as the manual's Word analysis tab writes them;
- every other marked word with a seam in its code: its parts are read off the seams, and the base is put back where
  the join changed it (mak + ing is make with its e dropped, gett + ing is get with its t doubled, carri + es is carry
  with its y turned to i). SUMS overrides a sum the seams can't give.

A word is in one of two states for now: marked (it has a code, so the Words layer can walk it) or sum only (its parts
and their meanings, with no marks yet). The joins (a doubled consonant, a dropped e, y turned to i, a prefix that
changes to match) are parts of a kind too: each lists the words it shapes.

Meanings are in our own words. Each part links to Etymonline's search for it, never to copied text."""
import html, json, re
from urllib.parse import quote
import doors

VOWELS = set("aeiouy")

# English affixes the families' glossary (roots.PARTS) doesn't have, in our own words. One gloss per part (20 November
# 2026): a part the families gloss is glossed there and only there; gloss_check.py stops the build if one turns up here too.
MEANS = {
    "cure": "care", 
    # the ending of the metals (21 December 2026): -ium and the first parts of twenty element names
    "-ium": "the ending for a metal, and for most new elements: <i>lithium</i>",
    "lith": "stone: Greek <i>lithos</i>", "soda": "soda, a salt", "potass": "potash, ashes from a pot", "calc": "lime: Latin <i>calx</i>",
    "magnes": "Magnesia, a district in Greece", "alumin": "alum, a bitter salt: Latin <i>al&umacr;men</i>", "titan": "the Titans of Greek myth",
    "chrom": "colour: Greek <i>khr&omacr;ma</i>", "bar": "heavy: Greek <i>barys</i>", "rad": "a ray: Latin <i>radius</i>", "uran": "the planet Uranus",
    "pluton": "Pluto", "thor": "Thor, the Norse god of thunder", "german": "Germany: Latin <i>Germania</i>", "franc": "France",
    "polon": "Poland: Latin <i>Polonia</i>", "californ": "California", "einstein": "Albert Einstein", "curie": "Marie and Pierre Curie", "nobel": "Alfred Nobel",
    "beryll": "beryl, a pale green gem", "scand": "Scandinavia: Latin <i>Scandia</i>", "vanad": "Vanad&iacute;s, a Norse name of the goddess Freyja", "gall": "Gaul, now France: Latin <i>Gallia</i>",
    "selen": "the moon: Greek <i>sel&emacr;n&emacr;</i>", "rubid": "deep red: Latin <i>rubidus</i>", "stront": "Strontian, a town in Scotland", "yttr": "Ytterby, a village in Sweden: the first of four elements named for it",
    "zircon": "zircon, a gem", "niob": "Niobe of Greek myth", "technet": "made by skill: Greek <i>techn&emacr;tos</i>", "ruthen": "Ruthenia, a Latin name for the land of the Rus",
    "rhod": "a rose: Greek <i>rhodon</i>", "pallad": "the asteroid Pallas", "cadm": "Cadmean earth, an ore: Greek <i>kadmeia</i>", "ind": "indigo, a blue dye",
    "tellur": "the Earth: Latin <i>tell&umacr;s</i>", "caes": "sky blue: Latin <i>caesius</i>", "cer": "Ceres, the dwarf planet", "prase": "green: Greek <i>prasios</i>",
    "dym": "twin: Greek <i>didymos</i>", "neo": "new: Greek <i>neos</i>", "prometh": "Prometheus of Greek myth", "samar": "samarskite, a mineral named after Vassili Samarsky-Bykhovets",
    "europ": "Europe", "gadolin": "gadolinite, a mineral named after Johan Gadolin", "terb": "Ytterby again, with the first letter cut", "dyspros": "hard to get at: Greek <i>dysprositos</i>",
    "holm": "Stockholm: Latin <i>Holmia</i>", "erb": "Ytterby again, cut shorter still", "thul": "Thule, a far northern land in Greek legend", "ytterb": "Ytterby, with only the y cut",
    "lutet": "Paris: Latin <i>Lutetia</i>", "hafn": "Copenhagen: Latin <i>Hafnia</i>", "rhen": "the Rhine: Latin <i>Rhenus</i>", "osm": "a smell: Greek <i>osm&emacr;</i>",
    "irid": "a rainbow: Greek <i>iris</i>", "thall": "a green shoot: Greek <i>thallos</i>", "actin": "a beam or ray: Greek <i>aktis</i>", "prot": "first: Greek <i>pr&omacr;tos</i>",
    "neptun": "the planet Neptune", "americ": "America", "berkel": "Berkeley, California", "fermi": "Enrico Fermi",
    "mendelev": "Dmitri Mendeleev", "lawrence": "Ernest Lawrence", "rutherford": "Ernest Rutherford", "dubn": "Dubna, a town in Russia",
    "seaborg": "Glenn Seaborg", "bohr": "Niels Bohr", "hass": "Hesse in Germany: Latin <i>Hassia</i>", "meitner": "Lise Meitner",
    "darmstadt": "Darmstadt, a city in Germany", "roentgen": "Wilhelm R&ouml;ntgen", "copernic": "Nicolaus Copernicus", "nihon": "Japan: Japanese <i>Nihon</i>",
    "flerov": "the Flerov Laboratory in Dubna", "moscov": "the Moscow region: Latin <i>Moscovia</i>", "livermore": "Livermore, California",
    # the other endings of the elements (21 December 2026): -ine, -on and -gen
    "fluor": "a flowing: Latin <i>fluor</i>", "brom": "a stench: Greek <i>br&omacr;mos</i>", "iod": "violet: Greek <i>i&omacr;eid&emacr;s</i>, violet-coloured",
    "astat": "unstable: Greek <i>astatos</i>", "tennessee": "Tennessee",
    "oganess": "Yuri Oganessian", "bor": "borax, a mineral", "silic": "flint: Latin <i>silex</i>",
    "-gen": "maker: <i>hydrogen</i>, the water-maker", "oxy": "sharp, acid: Greek <i>oxys</i>",
    "nitr": "native soda: Greek <i>nitron</i>", "hal": "salt: Greek <i>hals</i>",
    "-ula": "a small one: <i>formula</i>", "-cule": "a small one: <i>molecule</i>", "caps": "a box", "gran": "a grain", "mole": "a mass",
    "globe": "a ball, a round thing", "node": "a knot; a point where lines meet",
    "un-": "not, or the reverse of an action", "be-": "by, about, around: Old English <i>be-</i>", "a-": "on, in, as in <i>asleep</i>: Old English <i>an</i>, on; or not, as in <i>agnostic</i>: Greek <i>a-</i>",
    "out-": "out, beyond", "per-": "through", "-es": "<i>-s</i> after a hissing sound, or after <i>o</i> and <i>y</i> turned to <i>i</i>",
    "-ly": "in that way; like", "-est": "most", "-less": "without", "-ness": "the state of being", "-th": "the number in order; or a state",
    "-able": "able to be", "ob-": "against, toward", "im-": "not, or into: Latin <i>in-</i>, written <i>im-</i> before m, b and p",
    "-ish": "like; somewhat", "-hood": "the state or time of being",
    "hap": "chance, luck", "note": "a mark", "-d": "<i>-ed</i> without its e, in <i>said</i>, <i>paid</i> and <i>laid</i>",
}
PREFIXES = {"un", "re", "mis", "be", "a", "out", "per", "dis", "de", "pre", "under", "over"}
SUFFIXES = {"s", "es", "ed", "ing", "y", "ly", "er", "est", "en", "less", "ness", "ate", "ion", "ic", "ful", "th", "al", "or", "ive", "able", "ish", "ship", "hood", "ment"}
# A prefix written another way before the root's first letter: the spelling, and the prefix it is.
ASSIM = {"ac-": "ad-", "as-": "ad-", "col-": "com-", "con-": "com-", "e-": "ex-", "intel-": "inter-", "di-": "dis-", "il-": "in-", "pel-": "per-", "tra-": "trans-", "tran-": "trans-", "su-": "sub-", "ap-": "ad-"}

JOINS = [
    ("double", "A consonant doubles", "The base ends in one vowel letter and one consonant, and the ending starts with a vowel. The "
     "consonant doubles so the box can keep the vowel short.", "steps/14.html", "Step 14"),
    ("e-drop", "The e drops", "The base ends in a silent <i>e</i> and the ending starts with a vowel. The <i>e</i> drops, and its "
     "jobs pass to the ending&rsquo;s vowel.", "steps/15.html", "Step 15"),
    ("y-to-i", "y turns to i", "The base ends in a consonant and <i>y</i>. Before an ending the <i>y</i> is written <i>i</i>, "
     "unless the ending starts with <i>i</i>.", "steps/36.html", "Step 36"),
    ("assim", "A prefix changes to match", "A Latin prefix takes the first letter of the root, or loses its own last letter. "
     "Etymonline gives these forms under each prefix. The doubled letter near the front of a word often marks this join.", None, None),
    ("e-added", "A silent e is added", "<i>Done</i> is do + n and <i>gone</i> is go + n. The <i>n</i> is the past participle ending, "
     "as in <i>seen</i> and <i>known</i>. The spelling adds a silent <i>e</i>, left from the 1500s, when printers added final e "
     "to most words (Scragg, p. 80).", "ablaut.html", "What&rsquo;s that ablaut?"),
    ("f-to-v", "f turns to v", "A few words that end in <i>f</i> or <i>fe</i> write <i>v</i> before <i>-es</i>, as they are said.", None, None),
]

# A lesson that rides on a part: (heading, paragraphs). It opens the part's card, and Parts lists it under Lessons.
LESSONS = {
    "-ion": ("It&rsquo;s -ion, not -tion", [
        "The t in <i>action</i> belongs to <i>act</i>. The suffix is <b>-ion</b>: act + ion, collect + ion, product + ion. "
        "Taught as <i>-tion</i>, the base loses its last letter, and its family can&rsquo;t be seen. <i>Ac</i> isn&rsquo;t the base. "
        "<i>Act</i> is: it is in <i>actor</i>, <i>active</i> and <i>react</i>.",
        "This is also why the letter before it varies. It is the base&rsquo;s own letter: t in act + ion, s in discuss + ion and "
        "tens(e) + ion. A speller who finds the base can see which letter to write. A speller who memorizes <i>-tion</i> and "
        "<i>-sion</i> as endings has to guess.",
        "What the i does is join the letter before it. T and i together spell the sh sound, so the notation gives them one "
        "green bond bar across the seam. The t stays black and the i stays red. In <i>opinion</i> and <i>union</i> the i "
        "spells the y sound instead, and nothing before it changes.",
        "Where a verb ends in <i>-ate</i>, the longer ending is two parts with the e dropped: educat(e) + ion, "
        "notat(e) + ion. Where there is no such verb, as in inform + ation, English uses <i>-ation</i> whole.",
        "And <i>-ion</i> moves the stress to the syllable just before it: <b>ED</b>ucate, edu<b>CA</b>tion. More on that is "
        "with <a href=\"roots/deuk.html#shift-h\">produce and production</a>."]),
    # (17 December 2026, Dante: "the -ula family", as the suffix that means small, with its entry here) Merriam-Webster
    # was read that day for -ule, formula, capsule, granule, globule, nodule and molecule.
    "-ule": ("-ule and -ula name a small one", [
        "Latin added <i>-ulus</i>, <i>-ula</i> or <i>-ulum</i> to a noun to name a little one (<a href=\"https://www.merriam-webster.com/dictionary/-ule\">Merriam-Webster, <i>-ule</i></a>). "
        "English spells it <b>-ule</b>, and <b>-ula</b> in words taken whole from Latin. "
        "A <i>capsule</i> is a small box and a <i>granule</i> is a small grain. A <i>globule</i> is a small globe and a <i>nodule</i> is a small knot. "
        "A <i>formula</i> is a small form. Merriam-Webster gives each as a Latin word for a small one.",
        "Before -ar and -ate the last letter drops and u-l stays: granul(e) + ar, mod + ul(e) + ar, form + ul(a) + ate. That u-l is the same suffix. "
        "In <i>molecule</i> the ending is -cule. Merriam-Webster gives the word as a Latin name for a small mass.",
    ]),
}
# The lessons the families carry, for the Parts page's list: (title, link, where).
FAMILY_LESSONS = [
    ("Stress tells the verb from the noun", "roots/deuk.html#stress-h", "*deuk-: produce, conduct"),
    ("An ending can move the stress", "roots/deuk.html#shift-h", "*deuk-: educate, education"),
    ("Duce or duct?", "roots/deuk.html#c-duct", "*deuk-: reduce, reduction"),
    ("A double at the front of a word", "roots/sem.html#front-h", "*sem-: assimilate, collect"),
    ("Il-: in- before l", "roots/leuk.html#il-h", "*leuk-: illustrate, illuminate"),
    ("The c inside lux", "roots/leuk.html#lux-h", "*leuk-: lux, lucid"),
    ("Two lights", "roots/leuk.html#two-h", "*leuk-: light, light"),
    ("Accommodate: two doubles, two joins", "roots/med.html#accommodate-h", "*med-"),
    ("What the double p shows", "roots/hap.html#double-h", "hap: happy"),
    ("Letter pairs the seam splits", "roots/hap.html#pairs-h", "hap: mishap, haphazard"),
    ("Lig or lect?", "roots/leg.html#c-lig", "*leg-: eligible, elect"),
]

# Sums the seams can't give, or give wrongly: word -> parts as the sum writes them ("(e)" a dropped letter).
LESSONS["-ula"] = LESSONS["-ule"]

# (21 December 2026, Dante: "Can we build an -ium family?") The ending of the metals, as an entry here, like -ule. Read
# that day: Etymonline's -ium and helium, and IUPAC's naming rules (Koppenol and others 2016). The first parts and what
# each element is named after are on the table of the elements (elements.py), from Holden 2019 and Etymonline. Twenty
# names are in the flow; the table has them all.
import elements as _EL
_IUM = sum(1 for _v in _EL.E.values() if _v[1].endswith("ium"))
LESSONS["-ine"] = ("-ine ends the names in one column", [
    "Six elements end in <b>-ine</b>: fluorine, chlorine, bromine, iodine, astatine and tennessine. They sit in one column of the "
    "<a href=\"elements.html\">table of the elements</a>, the seventeenth. Humphry Davy named <i>chlorine</i> in 1810, from the Greek for pale green (<a href=\"https://www.etymonline.com/word/chlorine\">Etymonline, <i>chlorine</i></a>), "
    "and <i>fluorine</i> in 1813, from the mineral fluorspar (<a href=\"https://www.etymonline.com/word/fluorine\">Etymonline, <i>fluorine</i></a>). In 1814 he made <i>iodine</i> from French <i>iode</i> and gave it <i>-ine</i> to match the other two (<a href=\"https://www.etymonline.com/word/iodine\">Etymonline, <i>iodine</i></a>).",
    "The ending came from French and was used loosely by chemists in the early 1800s (<a href=\"https://www.etymonline.com/word/bromine\">Etymonline, <i>bromine</i></a>, under <i>-ine</i>). It is why so many names of chemicals end in it. "
    "Since 2016 the rule has been that a new element in the seventeenth column ends in <i>-ine</i> (Koppenol and others 2016, on the table&rsquo;s page), so the newest is <i>tennessine</i>, "
    "from Tennessee, with the two e&rsquo;s dropped: tenness(ee) + ine.",
    "<i>-ine</i> has an older job too, as in <i>divine</i>, where it means like or having to do with. That word is listed below with the element names.",
])
LESSONS["-on"] = ("-on ends the names of the last column", [
    "Six gases fill the last column of the <a href=\"elements.html\">table of the elements</a>, and all but helium end in <b>-on</b>. "
    "<i>Neon</i>, <i>argon</i>, <i>krypton</i> and <i>xenon</i> are Greek words that already ended in <i>-on</i>: the form of <i>neos</i>, new, <i>argos</i>, idle, <i>kryptos</i>, concealed, and <i>xenos</i>, strange, "
    "that goes with a thing (<a href=\"https://www.etymonline.com/word/neon\">Etymonline, <i>neon</i></a>, <a href=\"https://www.etymonline.com/word/argon\">Etymonline, <i>argon</i></a>, <a href=\"https://www.etymonline.com/word/krypton\">Etymonline, <i>krypton</i></a>, <a href=\"https://www.etymonline.com/word/xenon\">Etymonline, <i>xenon</i></a>). They were named between 1894 and 1898. Each is one Greek word, so none has a word sum here.",
    "<i>Radon</i> was named in 1918 from <i>radium</i> and <i>-on</i>, by then the ending for these gases, and it has no word sum here because it shortens a whole word (<a href=\"https://www.etymonline.com/word/radon\">Etymonline, <i>radon</i></a>). "
    "Since 2016 the rule has been that a new element in the last column ends in <i>-on</i> (Koppenol and others 2016, on the table&rsquo;s page), so the newest is <i>oganesson</i>.",
    "Three more names end in <i>-on</i> and are no gases. <i>Carbon</i> is from Latin <i>carb&omacr;</i>, coal, and the n is part of the Latin word (<a href=\"https://www.etymonline.com/word/carbon\">Etymonline, <i>carbon</i></a>). "
    "<i>Boron</i> and <i>silicon</i> were given <i>-on</i> to match carbon, because they behave like it (<a href=\"https://www.etymonline.com/word/boron\">Etymonline, <i>boron</i></a>, <a href=\"https://www.etymonline.com/word/silicon\">Etymonline, <i>silicon</i></a>).",
])
LESSONS["-gen"] = ("-gen means maker", [
    "French chemists of the late 1700s named three gases with <b>-gen</b>, in French <i>-g&egrave;ne</i>: <i>oxygen</i> in 1777, <i>hydrogen</i> in 1787 and <i>nitrogen</i> in 1790 "
    "(<a href=\"https://www.etymonline.com/word/oxygen\">Etymonline, <i>oxygen</i></a>, <a href=\"https://www.etymonline.com/word/hydrogen\">Etymonline, <i>hydrogen</i></a>, <a href=\"https://www.etymonline.com/word/nitrogen\">Etymonline, <i>nitrogen</i></a>). They meant it as a thing that produces. Hydrogen makes water when it burns. Oxygen was thought to make acids, "
    "and nitrogen was named from the Greek for native soda.",
    "The ending is from Greek <i>-gen&emacr;s</i>, which meant born of, and Etymonline says the chemists&rsquo; sense probably comes from a misreading of it (<a href=\"https://www.etymonline.com/word/-gen\">Etymonline, <i>-gen</i></a>). "
    "It goes back to the root of <i>generate</i> and <i>kin</i>, so the three gases are in the <a href=\"roots/gene.html\">*gena- family</a> too. "
    "In 1842 Berzelius made <i>halogen</i>, salt-maker, as a name for chlorine and the elements like it (<a href=\"https://www.etymonline.com/word/halogen\">Etymonline, <i>halogen</i></a>).",
    "The sums here cut out the o that joins the two parts: hydr + o + gen, nitr + o + gen, hal + o + gen. <i>Oxygen</i> has none, because <i>oxy</i> ends in a vowel already. Treating the o as a part of its own is our reading.",
])
LESSONS["-ium"] = ("-ium names a metal", [
    "Latin names of metals end in <i>-um</i>: <i>ferrum</i>, iron, and <i>aurum</i>, gold. In 1811 the chemist Berzelius proposed Latin names for all the elements, "
    "and <b>-ium</b> became the usual ending for a newly found metal (<a href=\"https://www.etymonline.com/word/-ium\">Etymonline, <i>-ium</i></a>). "
    "The first part of the name tells what the metal is like, or where it was found, or whom it honours. <i>Lith + ium</i> is the stone metal and <i>calc + ium</i> the lime metal. "
    "<i>Einstein + ium</i> is named for Einstein and <i>californ + ium</i> for California.",
    f"Of the 118 element names, {_IUM} end in <i>-ium</i>, and all of them are on the <a href=\"elements.html\">table of the elements</a>. "
    "Since 1953 the rule has been that a new metal&rsquo;s name ends in <i>-ium</i>, and since 2016 the rule covers every new element in the first sixteen columns of the table "
    "(Koppenol and others 2016, on the table&rsquo;s page). <i>Helium</i> is a gas. It has the ending because it was first taken for a metal "
    "(<a href=\"https://www.etymonline.com/word/helium\">Etymonline, <i>helium</i></a>).",
    "A first part that ends in a vowel loses it before <i>-ium</i>: sod(a) + ium, cur(ie) + ium. "
    "Other English words end in <i>-ium</i> too, such as <i>stadium</i> and <i>medium</i>. They are not names of elements, and they are left out here.",
])

# (17 December 2026, Dante: "se- family") The prefix, as an entry here, like -ule. Watkins 1985, s(w)e-, 6b, was read
# that day, and Merriam-Webster for separate, seclude, segregate, secret and secede.
# (17 December 2026, Dante: "how about the be- family? before, belong") The prefix, as an entry here. Watkins 1985,
# ambhi, 1b, was read that day, and Merriam-Webster for before and belong.
LESSONS["be-"] = ("be- is by, on all sides", [
    "Old English <i>be-</i> meant on all sides, and it also made a word stronger. Watkins (1985) lists it beside <i>by</i>, under the root for around. "
    "<a href=\"https://www.merriam-webster.com/dictionary/before\">Merriam-Webster</a> gives <i>before</i> as be- and Old English <i>foran</i>, from <i>fore</i>.",
    "In words of place, be- is by or at: before, behind, beside, below, beneath, beyond, between. "
    "On a naming or describing word it makes a doing word: befriend, belittle. On a doing word it adds little that can be heard now: become, behave, beware. These three groups are our sorting.",
    "The base is not always a word today. <a href=\"https://www.merriam-webster.com/dictionary/belong\">Merriam-Webster</a> gives <i>belong</i> as be- and an old verb that meant to be suitable. "
    "It is a different <i>long</i> from the one that means not short. In <i>believe</i> the base is lieve, which stands in no other word.",
])

LESSONS["se-"] = ("se- means apart", [
    "Latin <i>s&emacr;-</i> meant apart, on one&rsquo;s own. Watkins (1985) lists it under *s(w)e-, the root of <i>self</i>. "
    "He gives <i>select</i>, <i>separate</i>, <i>secret</i>, <i>secure</i>, <i>seclude</i>, <i>segregate</i> and <i>secede</i> as words built with it.",
    "Merriam-Webster gives each as se- and a Latin base. To <a href=\"https://www.merriam-webster.com/dictionary/separate\"><i>separate</i></a> is to make ready apart, and to <a href=\"https://www.merriam-webster.com/dictionary/seclude\"><i>seclude</i></a> is to close apart. "
    "To <a href=\"https://www.merriam-webster.com/dictionary/segregate\"><i>segregate</i></a> is to set apart from the herd, and to <a href=\"https://www.merriam-webster.com/dictionary/secede\"><i>secede</i></a> is to go apart. "
    "A <a href=\"https://www.merriam-webster.com/dictionary/secret\"><i>secret</i></a> is a thing sifted apart from the rest.",
    "Most of the bases are bound: clude, greg, cede and cret don&rsquo;t stand alone as words. Each base turns up after other prefixes: prepare, include, congregate, recede.",
])

SUMS = {
    "being": ["be", "-ing"], "into": ["in", "to"], "today": ["to", "day"], "myself": ["my", "self"],
    "notate": ["not(e)", "-ate"], "notation": ["not(e)", "-at(e)", "-ion"], "legomorphic": ["leg", "-o", "morph", "-ic"],
    "music": ["mus(e)", "-ic"], "basic": ["bas(e)", "-ic"],
    # be-, by, on all sides (17 December 2026)
    "belong": ["be-", "long"], "belongs": ["be-", "long", "-s"], "below": ["be-", "low"], "beyond": ["be-", "yond"], "beneath": ["be-", "neath"],
    "behave": ["be-", "have"], "beware": ["be-", "ware"], "befriend": ["be-", "friend"], "belittle": ["be-", "little"],
    # subreption is in the family of *rep- (roots.py)
    # se-, apart (17 December 2026)
    "secure": ["se-", "cure"], "security": ["se-", "cur(e)", "-ity"],
    "insecure": ["in-", "se-", "cure"], 
    # the other endings of the elements (21 December 2026); chlorine has its sum in the family of *ghel- (roots.py)
    "fluorine": ["fluor", "-ine"], "bromine": ["brom", "-ine"], "iodine": ["iod", "-ine"], "astatine": ["astat", "-ine"], "tennessine": ["tenness(ee)", "-ine"],
    "oganesson": ["oganess", "-on"], "boron": ["bor", "-on"], "silicon": ["silic", "-on"],
    "hydrogen": ["hydr", "-o", "-gen"], "oxygen": ["oxy", "-gen"], "nitrogen": ["nitr", "-o", "-gen"], "halogen": ["hal", "-o", "-gen"],
    # the ending of the metals (21 December 2026); the sums are ours, as on the table of the elements
    "lithium": ["lith", "-ium"], "sodium": ["sod(a)", "-ium"], "potassium": ["potass", "-ium"], "calcium": ["calc", "-ium"], "magnesium": ["magnes", "-ium"],
    "aluminium": ["alumin", "-ium"], "titanium": ["titan", "-ium"], "chromium": ["chrom", "-ium"], "barium": ["bar", "-ium"], "radium": ["rad", "-ium"],
    "uranium": ["uran", "-ium"], "plutonium": ["pluton", "-ium"], "thorium": ["thor", "-ium"], "germanium": ["german", "-ium"], "francium": ["franc", "-ium"],
    "polonium": ["polon", "-ium"], "californium": ["californ", "-ium"], "einsteinium": ["einstein", "-ium"], "curium": ["cur(ie)", "-ium"], "nobelium": ["nobel", "-ium"],
    # the other -ium names, so that the entry holds every one that has a sum (ruled 21 December 2026)
    "beryllium": ["beryll", "-ium"], "scandium": ["scand", "-ium"], "vanadium": ["vanad", "-ium"], "gallium": ["gall", "-ium"], "selenium": ["selen", "-ium"],
    "rubidium": ["rubid", "-ium"], "strontium": ["stront", "-ium"], "yttrium": ["yttr", "-ium"], "zirconium": ["zircon", "-ium"], "niobium": ["niob", "-ium"],
    "technetium": ["technet", "-ium"], "ruthenium": ["ruthen", "-ium"], "rhodium": ["rhod", "-ium"], "palladium": ["pallad", "-ium"], "cadmium": ["cadm", "-ium"],
    "indium": ["ind", "-ium"], "tellurium": ["tellur", "-ium"], "caesium": ["caes", "-ium"], "cerium": ["cer", "-ium"], "praseodymium": ["prase", "-o", "dym", "-ium"],
    "neodymium": ["neo", "dym", "-ium"], "promethium": ["prometh", "-ium"], "samarium": ["samar", "-ium"], "europium": ["europ", "-ium"], "gadolinium": ["gadolin", "-ium"],
    "terbium": ["terb", "-ium"], "dysprosium": ["dyspros", "-ium"], "holmium": ["holm", "-ium"], "erbium": ["erb", "-ium"], "thulium": ["thul", "-ium"],
    "ytterbium": ["ytterb", "-ium"], "lutetium": ["lutet", "-ium"], "hafnium": ["hafn", "-ium"], "rhenium": ["rhen", "-ium"], "osmium": ["osm", "-ium"],
    "iridium": ["irid", "-ium"], "thallium": ["thall", "-ium"], "actinium": ["actin", "-ium"], "protactinium": ["prot", "actin", "-ium"], "neptunium": ["neptun", "-ium"],
    "americium": ["americ", "-ium"], "berkelium": ["berkel", "-ium"], "fermium": ["ferm(i)", "-ium"], "mendelevium": ["mendelev", "-ium"], "lawrencium": ["lawrenc(e)", "-ium"],
    "rutherfordium": ["rutherford", "-ium"], "dubnium": ["dubn", "-ium"], "seaborgium": ["seaborg", "-ium"], "bohrium": ["bohr", "-ium"], "hassium": ["hass", "-ium"],
    "meitnerium": ["meitner", "-ium"], "darmstadtium": ["darmstadt", "-ium"], "roentgenium": ["roentgen", "-ium"], "copernicium": ["copernic", "-ium"], "nihonium": ["nihon", "-ium"],
    "flerovium": ["flerov", "-ium"], "moscovium": ["moscov", "-ium"], "livermorium": ["livermor(e)", "-ium"],
    # the suffix that names a small one (17 December 2026): -ule, -ula, and u-l before -ar and -ate
    "formula": ["form", "-ula"], "formulas": ["form", "-ula", "-s"], "formulate": ["form", "-ul(a)", "-ate"], "formulation": ["form", "-ul(a)", "-at(e)", "-ion"],
    "capsule": ["caps", "-ule"], "granule": ["gran", "-ule"], "granular": ["gran", "-ul(e)", "-ar"],
    "globule": ["glob(e)", "-ule"], "globular": ["glob(e)", "-ul(e)", "-ar"], "nodule": ["nod(e)", "-ule"],
    "modular": ["mod", "-ul(e)", "-ar"], "molecule": ["mole", "-cule"], "molecular": ["mole", "-cul(e)", "-ar"],
    "signal": ["sign", "-al"], "design": ["de-", "sign"],     # the g of sign: in a cone in sign and design, said in signal (12 November 2026)
    "action": ["act", "-ion"], "actor": ["act", "-or"], "active": ["act", "-ive"], "react": ["re-", "act"],
    "creation": ["creat(e)", "-ion"], "creator": ["creat(e)", "-or"],
    "teaching": ["teach", "-ing"], "hoping": ["hop(e)", "-ing"], "diving": ["div(e)", "-ing"],
    "flossing": ["floss", "-ing"], "sniffing": ["sniff", "-ing"], "jazzy": ["jazz", "-y"], "said": ["say>i", "-d"],
    "knives": ["knife>ve", "-s"], "wives": ["wife>ve", "-s"], "wolves": ["wolf>v", "-es"], "leaves": ["leaf>v", "-es"],
    # the suffix step (3 December 2026): a dropped e, and y turned to i before a consonant suffix
    "caring": ["car(e)", "-ing"], "argument": ["argu(e)", "-ment"], "truly": ["tru(e)", "-ly"],
    "plentiful": ["plenty>i", "-ful"], "penniless": ["penny>i", "-less"], "silliness": ["silly>i", "-ness"],
}
import fv as _fv                    # every f-to-v plural, and the -fs words beside them (28 November 2026)
for _w, _p in _fv.SUMS.items(): SUMS.setdefault(_w, _p)
# Misspellings the decks draw on purpose, to show what a rule prevents: not words.
NOT_WORDS = {"flosing", "kising", "snifing", "jazy"}


def reconcile(word, parts):
    """Where a sum's parts don't add up to the word as they stand, write the join in: mak(e) + ing, cut+t + ing,
    carry>i + ed, and -y>i for a y written i inside the word."""
    if any(c in p for p in parts for c in "(+>"): return parts
    bs = [p.strip("-") for p in parts]
    if "".join(bs) == word: return parts
    out, pos = [], 0
    for i, (p, b) in enumerate(zip(parts, bs)):
        nxt = bs[i + 1] if i + 1 < len(bs) else None
        rest = word[pos:]
        cands = [(b, p)]
        if nxt is not None:
            if b[-1] not in VOWELS: cands.append((b + b[-1], p + "+" + b[-1]))
            if b.endswith("e") and len(b) > 1: cands.append((b[:-1], p[:len(p) - 1 - p.endswith("-")] + "(e)"))
            if b.endswith("y") and len(b) > 1: cands.append((b[:-1] + "i", p + ">i"))
        if b == "y" and nxt is not None: cands.insert(0, ("i", p + ">i")) if rest.startswith("i") else None
        ok = lambda after: nxt is None or after[:1] == nxt[:1] or (nxt[:1] == "y" and after[:1] == "i")
        hit = next(((s, w) for s, w in cands if rest.startswith(s) and ok(rest[len(s):]) and (nxt is not None or s == rest)), None)
        if not hit: return parts
        out.append(hit[1]); pos += len(hit[0])
    return out


def key_of(p): return p.replace("[e]", "").replace("(", "").replace(")", "")
def kind_of(p): return "pre" if p.endswith("-") else "suf" if p.startswith("-") else "base"
def pid(key):
    k = key.strip("-")
    return "p-" + ("pre-" if key.endswith("-") else "suf-" if key.startswith("-") else "") + re.sub(r"[^a-z0-9]+", "-", k.lower()).strip("-")
def bare(p): return p.strip("-")
def shown(p): return html.escape(bare(p).replace("[e]", ""))


def from_seams(word, pieces, known, known_e=None):
    """Parts read off a code's seams, with the base put back where the join changed it. Returns (parts, joins).
    known_e: words that may be the base of a dropped e (known plus the words marked by rule, so cycling reads
    cycl(e) + ing, 28 November 2026); a piece that is itself a known word keeps its spelling."""
    known_e = known if known_e is None else known_e
    parts, joins = [], set()
    for i, p in enumerate(pieces):
        nxt = pieces[i + 1] if i + 1 < len(pieces) else ""
        last = i == len(pieces) - 1
        if i == 0 and len(pieces) > 1 and p in PREFIXES and nxt not in SUFFIXES: parts.append(p + "-"); continue
        if i > 0 and p in SUFFIXES: parts.append("-" + p); continue
        if last and i > 0 and p == "ne": parts.append("n[e]"); joins.add("e-added"); continue   # do + n, spelled done (30 November 2026)
        if i > 0 and p == "i" and not last: parts.append("-y>i"); joins.add("y-to-i"); continue      # happ + i + ly
        if not last and nxt[:1] in VOWELS:
            if len(p) > 2 and p[-1] == p[-2] and p[-1] not in VOWELS and (p[:-1] in known or p not in known):
                parts.append(p[:-1] + f"+{p[-1]}"); joins.add("double"); continue
            if p + "e" in known_e and p not in known: parts.append(p + "(e)"); joins.add("e-drop"); continue
        if not last and p.endswith("i") and p[:-1] + "y" in known:
            parts.append(p[:-1] + "y>i"); joins.add("y-to-i"); continue
        parts.append(p)
    return parts, joins


def fix_long(word, parts, LW, known_e):
    """A base read off the seams as a word of its own when its vowel is marked long: hop + ed in hoped is hope with its e
    dropped (the code's long mark on the o says so), so it becomes hop(e) + ed (28 November 2026)."""
    if len(parts) < 2: return parts
    try: p = LW.parse(word)
    except Exception: return parts
    longs = {m["col"] for m in p["marks"] if m["type"] == "macron"}
    out, pos = [], 0
    for i, part in enumerate(parts):
        b = part.strip("-"); nxt = parts[i + 1].strip("-") if i + 1 < len(parts) else ""
        plain = not any(c in part for c in "(+>") and not part.startswith("-") and not part.endswith("-")
        if plain and nxt[:1] in VOWELS and b[-1:] not in VOWELS and (b + "e") in known_e:
            vs = [k for k in range(pos, pos + len(b)) if word[k] in "aeiou"]
            if vs and vs[-1] in longs and vs[-1] == pos + len(b) - 2:
                part = b + "(e)"
        out.append(part); pos += len(b)
    return out


def collect(X):
    """Every analysed word: {word: {"parts": [...], "joins": set, "home": (url, label) or None, "mean": str}}."""
    import roots, word_sum_codes as WSC, walk
    LW = X["LW"]
    words, means = {}, dict(MEANS)
    means.update(roots.PARTS)                                      # one gloss per part: the families' wins
    root_means = dict(roots.ROOT_PARTS)
    known = {w.lower() for w in LW.W} | {w.lower() for w in X["list_words"]}

    def add(word, parts, joins=(), home=None, mean=""):
        if word in words or word in NOT_WORDS: return
        parts = reconcile(word, parts)
        js = set(joins)
        for p in parts:
            if "(" in p: js.add("e-drop")
            if "+" in p: js.add("double")
            if p.endswith(">i"): js.add("y-to-i")
            if p.endswith((">ve", ">v")): js.add("f-to-v")
            if p in ASSIM: js.add("assim")
        words[word] = {"parts": parts, "joins": js, "home": home, "mean": mean}

    for R in roots.ROOTS:
        home = lambda w, R=R: (f"roots/{R['slug']}.html#{doors.word_id(w)}", R["label"])
        if R.get("clusters"):
            for c, w, parts, mean, bold in roots.cluster_words(R):
                if parts: add(w, list(parts), home=home(w), mean=mean)
        else:
            for _, _, ws in R["branches"]:
                for w, parts, sp, mean in ws:
                    if not parts: continue
                    out, js = [], set()
                    for i, p in enumerate(parts):
                        if p == "happ": out.append("hap+p"); js.add("double")
                        elif p == "i": out.append("-y>i"); js.add("y-to-i")
                        elif i == 0 and p in PREFIXES and len(parts) > 1: out.append(p + "-")
                        elif i > 0 and p in SUFFIXES: out.append("-" + p)
                        else: out.append(p)
                    add(w, out, js, home(w), mean)
    for w, parts in SUMS.items():
        add(w, parts)
    for _, _, items in WSC.SECTIONS:
        for item in items:
            s, w = item[0], item[1]
            pieces = [x.strip() for x in s.split("→")[0].split("+")]
            out, js = [], set()
            for i, p in enumerate(pieces):
                if i > 0 and len(p) == 1 and p not in VOWELS and out and bare(key_of(out[-1])).endswith(p) and i < len(pieces) - 1:
                    out[-1] = out[-1] + "+" + p; js.add("double")
                elif i > 0 and key_of(p) in SUFFIXES: out.append("-" + p)
                elif i == 0 and p in PREFIXES and len(pieces) > 1 and key_of(pieces[1]) not in SUFFIXES: out.append(p + "-")
                else: out.append(p)
            add(w, out, js)
    # A sum read from a word's marks agrees with the sums written by hand (4 December 2026, Dante: two ex- boxes in the
    # -ment flow, two -o- in leg's). experimenter read from its marks gave ex + peri, but experiment is written
    # ex- + peri; legomorphics gave leg + o, but legomorphic is leg + -o. Where a hand-written sum has the same two
    # neighbours with a hyphen on one, the read sum takes the hyphen, so both words use one box.
    pairs = {(key_of(a), key_of(b)) for e in words.values() for a, b in zip(e["parts"], e["parts"][1:])}
    def agree(parts):
        out = list(parts)
        for i, p in enumerate(out):
            if "-" in p or not key_of(p).isalpha(): continue
            # the part as the hand-written sums have it: with its hyphen, and with a dropped e shown in brackets
            # (inexperienced read from its marks gave enc; experience is written peri + -ence, so it is -enc(e))
            if (i > 0 and (key_of(out[i - 1]), p) in pairs) or (i + 1 < len(out) and (p, key_of(out[i + 1])) in pairs): continue   # already as written by hand
            e = [p + "(e)"] if i > 0 and i < len(out) - 1 and out[i + 1].lstrip("-")[:1] in "aeiouy" else []
            for v in ([p + "-"] if i < len(out) - 1 else []) + (["-" + x for x in [p] + e] if i > 0 else []) + e:
                if (i + 1 < len(out) and (key_of(v), key_of(out[i + 1])) in pairs) or (i > 0 and (key_of(out[i - 1]), key_of(v)) in pairs):
                    out[i] = v; break
        for i in range(len(out) - 2, -1, -1):                 # a prefix before a prefix: in + ex- is in- + ex-
            if out[i].isalpha() and out[i] in PREFIXES and out[i + 1].endswith("-"): out[i] += "-"
        return out
    # and a plural, an -ed or an -ing form of a hand-written word takes that word's sum with the ending added
    # (legislatures is legislature's sum and -s), so it can't be cut a second way
    import matrix
    inflected = {}
    for w0, e0 in list(words.items()):
        for f, ps in matrix.forms(w0, list(e0["parts"])): inflected.setdefault(f, ps)
    for w in sorted(LW.W):
        if w in words or w in X["SC"].UNMARKED or " " in w or "-" in w or "'" in w: continue
        try: pieces = walk.facts(LW, w)["parts"]
        except Exception: continue
        if w in inflected: add(w, list(inflected[w])); continue
        if len(pieces) < 2: continue
        ke = known | {x.lower() for x in X.get("auto_codes", {})}
        parts, js = from_seams(w, pieces, known, ke)
        parts = fix_long(w, parts, LW, ke)
        parts = agree(parts)
        add(w, parts, js)
    return words, means, root_means


def elided(p):
    """A prefix that lost its last letters before the next part, shown with them in brackets (30 November 2026, Dante):
    tran- is tran(s), as in transcribe; su- is su(b). A prefix whose letter changed (ac-, col-) is shown as it is."""
    src = ASSIM.get(p)
    if not src: return None
    a, b = src.strip("-"), p.strip("-")
    return f"{b}({a[len(b):]})" if a.startswith(b) and len(a) > len(b) else None


def split_part(p):
    """A sum's part as (key, what the sum shows): hap+p is the base hap, shown hap + p; mak(e) is make; carry>i is carry."""
    if "+" in p: b, d = p.split("+"); return key_of(b), f"{html.escape(b)} + {html.escape(d)}"      # scrib(e)+b is the base scribe
    if ">" in p:
        b, d = p.split(">"); k = b.strip("-")
        if d == "ve": return b, f"{html.escape(k[:-2])}(f&rarr;v)e"
        if d == "v": return b, f"{html.escape(k[:-1])}(f&rarr;v)"
        return b, f"{html.escape(k[:-1])}(y&rarr;i)" if len(k) > 1 else "y&rarr;i"
    if elided(p): return key_of(p), html.escape(elided(p))
    return key_of(p), shown(p)


def sum_buttons(parts, cur=None, root=None):
    """A sum's parts as buttons the page's script (pop_js) opens: the part's meaning and the other words that have it."""
    out = []
    for p in parts:
        k, s = split_part(p)
        cls = "part" + (" cur" if cur is not None and k == cur else "") + (" root" if root is not None and k == root else "")
        out.append(f'<button type="button" class="{cls}" data-p="{html.escape(k)}">{s}</button>')
    return '<span class="pl"> + </span>'.join(out)


def pop_js(up=""):
    """Tap a part anywhere outside a family's own explorer and the walk: a card under the word, from parts.json."""
    return """<script>(() => {
  const UP = '%s'; let data = null, card = null;
  document.addEventListener('click', async e => {
    const a = e.target.closest('.gpop a[data-close]'); if (a) { e.preventDefault(); close(); return; }
    const b = e.target.closest('.part[data-p]'); if (!b || b.closest('.cx, .walk')) return;
    e.preventDefault();
    if (b.classList.contains('sel')) { close(); return; }
    if (!data) { try { data = await (await fetch(UP + 'parts.json')).json(); } catch (err) { data = {}; } }
    const k = b.dataset.p, d = data[k]; close(); if (!d) return;
    const host = b.closest('li, .wsum, p, div'), own = host.dataset.w || '';
    const others = d.w.filter(w => w !== own), few = others.slice(0, 14), esc = s => s.replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
    card = document.createElement('div'); card.className = 'pcard gpop';
    card.innerHTML = '<p><b>' + esc(k) + '</b>' + (d.m ? ' ' + d.m + '.' : '') + '</p>'
      + (others.length ? '<p class="pin">' + (own ? 'Also in ' : 'In ') + few.map(w => '<a href="' + UP + 'walk.html?w=' + encodeURIComponent(w) + '">' + esc(w) + '</a>').join(', ')
        + (others.length > few.length ? ', and ' + (others.length - few.length) + ' more' : '') + '.</p>' : '')
      + '<p class="pin"><a href="' + UP + esc(d.u) + '">See it in Parts</a></p>';
    host.appendChild(card); b.classList.add('sel');
  });
  function close() { if (card) card.remove(); card = null; document.querySelectorAll('.part.sel').forEach(x => { if (!x.closest('.cx, .walk')) x.classList.remove('sel'); }); }
})();</script>""" % up


def sum_html(word, parts, bold=None):
    bits = []
    for p in parts:
        k, s = split_part(p)
        bits.append(f"<b>{s}</b>" if bold is not None and k == bold else s)
    return " + ".join(bits) + f" &rarr; <i>{html.escape(word)}</i>"


def subcode(word, code, a, b):
    """The marks of one part, cut out of a word's code: the units that cover letters a to b, with the options that sit
    wholly inside them. A unit that straddles the part's edge comes whole (the ti of act + ion). Returns (letters, code)."""
    main, *opts = [x.strip() for x in code.split(";")]
    units, seq, pos = [], [], 0
    for t in main.split():
        if t in ("+", "|"): seq.append(t); continue
        if "." not in t and t not in ("e0", "e>", "le"): return None        # a token this cut doesn't know: leave the word out
        n = 1 if t in ("e0", "e>") else 2 if t == "le" else len(t.split(".", 1)[1])
        units.append((t, pos, pos + n - 1)); seq.append(len(units) - 1); pos += n
    inc = [i for i, (_, s, e) in enumerate(units) if s <= b and e >= a]
    if not inc or pos != len(word): return None
    first, last, base = inc[0], inc[-1], units[inc[0]][1]
    toks = []
    for x in seq:
        if x == "|":
            if toks and toks[-1] != "|": toks.append("|")
        elif x != "+" and first <= x <= last:
            t = units[x][0]
            if t == "e>" and not any(u.startswith("l.") for u in toks): t = "e0"
            toks.append(t)
    while toks and toks[-1] == "|": toks.pop()
    keep = []
    for o in opts:
        k, *r = o.split()
        try:
            if k in ("schwa", "box") and first <= int(r[0]) <= last: keep.append(f"{k} {int(r[0]) - first}")
            elif k == "says" and first <= int(r[0]) <= last: keep.append(f"says {int(r[0]) - first} {r[1]}")
            elif k == "cup" and base <= int(r[0]) <= units[last][2]: keep.append(f"cup {int(r[0]) - base}")
            elif k in ("vault", "nudge", "bv"):
                x, y = (int(v) for v in r[0].split(">"))
                if first <= x <= last and first <= y <= last: keep.append(f"{k} {x - first}>{y - first}")
        except (ValueError, IndexError): pass
    return word[base:units[last][2] + 1], " ; ".join([" ".join(toks)] + keep)


def write(OUT, door_page, X):
    import roots
    LW = X["LW"]
    words, means, root_means = collect(X)
    root_spells = {s for R in roots.ROOTS for c in R.get("clusters", []) for s in c["spells"]} | {"hap"}
    index, joined, where, flows = {}, {j[0]: [] for j in JOINS}, {}, {}
    pulls = {}        # pid -> (the part, how many words, its whole flow): what another flow pulls in (17 December 2026)
    for w, d in words.items():
        for pos, p in enumerate(d["parts"]):
            k, _ = split_part(p)
            e = index.setdefault(k, {"kind": "root" if k in root_spells else kind_of(k), "words": []})
            if w not in [x[0] for x in e["words"]]:
                e["words"].append((w, "start" if pos == 0 else "end" if pos == len(d["parts"]) - 1 else "middle"))
                where[(k, w)] = pos
        for j in d["joins"]: joined[j].append(w)

    on_steps = X.get("step_parts", {})                    # parts the manual places on the path: each gets a card
    for k in on_steps:
        index.setdefault(k, {"kind": "root" if k in root_spells else kind_of(k), "words": []})
    marked = lambda w: (w in LW.W or w in X["SC"].VARIANTS) and w not in X["SC"].UNMARKED
    def word_link(w):
        d = words[w]
        if marked(w): return f'walk.html?w={quote(w)}'
        return d["home"][0] if d["home"] else None
    def word_li(w, bold=None):
        d, u = words[w], word_link(w)
        wd = f'<i>{html.escape(w)}</i>'
        s = sum_buttons(d["parts"], bold) + ' <span class="to">&rarr;</span> ' + (f'<a href="{u}">{wd}</a>' if u else wd)
        state = "" if marked(w) else ' <span class="pstate">sum only</span>'
        mean = f' <span class="pmean t-only">{d["mean"]}</span>' if d["mean"] else ""
        return f'<li data-w="{html.escape(w)}">' + s + state + mean + "</li>"

    def with_it(k):
        """The other affixes this part is found beside, most often first."""
        c = {}
        for w, _ in index[k]["words"]:
            for p in words[w]["parts"]:
                k2, _ = split_part(p)
                if k2 != k and kind_of(k2) != "base": c[k2] = c.get(k2, 0) + 1
        return sorted(c, key=lambda x: (-c[x], x))[:6]

    def plain_few(k, sums_k, most=12, at_most=16):
        """An affix that joins many bases gets a flow of its plainest words only (3 December 2026, Dante): the ones where
        taking the affix off leaves a word (redo, refill; act + ion), hand-picked samples first, up to a dozen bases.
        A flow of every base re- joins is 63 nodes tall and teaches nothing. Returns (the sums to draw, a note or '')."""
        whole = lambda p: re.sub(r"[()]", "", p.split(">")[0].split("+")[0]).strip("-")
        def beside(parts):
            i = parts.index(k) if k in parts else None
            if i is None: return None
            j = i + 1 if k.endswith("-") else i - 1
            return parts[j] if 0 <= j < len(parts) else None
        near = {beside(ps) for _, ps in sums_k} - {None}
        if len(near) <= 14: return sums_k, ""
        import site_codes
        picked = site_codes.PART_SAMPLES.get(k, [])
        def rank(item):
            w, ps = item
            rest = "".join(whole(p) for p in ps if p != k)
            return (w not in picked, not (rest in LW.W and len(rest) > 1), len(ps), len(w), w)
        out, bases = [], set()
        for w, ps in sorted(sums_k, key=rank):
            b = beside(ps)
            if b is None or (b not in bases and len(bases) >= most): continue
            if rank((w, ps))[1] and len(out) >= 6: break               # past the plain ones, and there are enough
            out.append((w, ps)); bases.add(b)
            if len(out) >= at_most: break
        return out, f"This flow shows {len(bases)} of the {len(near)} parts that sit beside {html.escape(k)}: the plainest ones, where taking it off leaves a word."

    def said(k):
        """The ways an affix is drawn across its marked words (3 December 2026): the spelling holds, and the marks show
        where the sound moves. Each drawing is cut from a word's own code, so nothing here is a rule of ours."""
        groups = {}
        for w, _ in index[k]["words"]:
            if not marked(w) or w not in LW.W or (k, w) not in where: continue
            try: seams = sorted(m["after"] for m in LW.parse(w)["marks"] if m["type"] == "seam")
            except Exception: continue
            cuts = [0] + [s + 1 for s in seams] + [len(w)]
            if len(cuts) - 1 != len(words[w]["parts"]): continue
            pos = where[(k, w)]
            sc = subcode(w, LW.W[w], cuts[pos], cuts[pos + 1] - 1)
            if sc: groups.setdefault(sc, []).append(w)
        if len(groups) < 2: return ""
        figs = []
        for (text, code), ws in sorted(groups.items(), key=lambda g: (-len(g[1]), g[0]))[:4]:
            try: pic = X["svg_of"](text, 34, code, f"{k}, as it is marked in {ws[0]}")
            except Exception: continue
            eg = ", ".join(f"<i>{html.escape(w)}</i>" for w in sorted(ws, key=len)[:3])
            figs.append(f'<figure class="word psaid-fig">{pic}<figcaption>in {eg}</figcaption></figure>')
        if len(figs) < 2: return ""
        return f'<div class="psaid"><p class="pwith">Marked {len(figs)} ways in these words. The spelling stays the same.</p><div class="words rrow">{"".join(figs)}</div></div>'

    def card(k):
        e = index[k]
        ws = sorted(e["words"], key=lambda x: (len(words[x[0]]["parts"]), x[0]))
        mean = root_means.get(k) or means.get(k, "")
        if k in ASSIM: mean = mean or f"Latin <i>{ASSIM[k]}</i>, written another way"
        if not mean and e["kind"] == "base" and len(ws) == 1 and ws[0][0] == k: mean = ""
        n = len(ws)
        stack = with_it(k) if e["kind"] in ("pre", "suf") else []
        stacks = (f'<p class="pwith t-only">Found beside: ' + ", ".join(f'<a href="#{pid(x)}">{html.escape(x)}</a>' for x in stack) + ".</p>") if stack else ""
        if k in on_steps:
            stacks += '<p class="pwith">On the path: ' + ", ".join(f'<a href="steps/{n:02d}.html#parts">Step {n}</a>' for n in on_steps[k]) + ".</p>"
        src = f'<p class="psrc t-only"><a href="https://www.etymonline.com/search?q={quote(k)}">Its history in Etymonline</a></p>'
        lesson = ""
        if k in LESSONS:
            lh, lp = LESSONS[k]
            lesson = f'<div class="plesson" id="lesson-{pid(k)[2:]}"><h3>{lh}</h3>{"".join(f"<p>{x}</p>" for x in lp)}</div>'
        mtx = ""
        if e["kind"] in ("root", "base", "pre", "suf"):               # the matrix for a root or base (24 November 2026)
            import matrix                                             # and for a prefix or suffix (3 December 2026, Dante): the affix is the centre
            sums_k, note = [(w, words[w]["parts"]) for w, _ in ws], ""
            if e["kind"] in ("pre", "suf"): sums_k, note = plain_few(k, sums_k)
            m = matrix.build(bare(k) if e["kind"] in ("pre", "suf") else k, sums_k, label=k)
            # (17 December 2026, Dante) a part chosen in any flow can pull in every word that has it. That flow is saved
            # as a file a page fetches when it is asked for.
            # Ruled 21 December 2026 (Dante, on the sheet: "Trim it the same way and list the rest as words"): a trimmed
            # affix flow is pulled in trimmed too, and the words it leaves out are listed under it as plain words.
            if n >= 2 and m:
                pulled = re.sub(r'<p class="mcards">.*?</p>', "", m)
                if note:
                    shown = {w for w, _ in sums_k}
                    rest = [w for w, _ in ws if w not in shown]
                    pulled += (f'<p class="sub pflow-note">{note} The other {len(rest)} words with {html.escape(k)}: '
                               + ", ".join(html.escape(w) for w in rest) + ".</p>") if rest else f'<p class="sub pflow-note">{note}</p>'
                pulls[pid(k)] = (k, n, pulled)
            # (3 December 2026, Dante) the flow is the centrepiece: an opened entry shows it at once, and the parts with
            # the most words are also set out at the top of the page (flows, below)
            if m:
                mtx = '<button type="button" class="mx-open">Hide the word flow</button>' + m + (f'<p class="sub t-only pflow-note">{note} All its words are listed below.</p>' if note else "")
                if n >= 8 and "’" not in k:
                    flows[k] = (n, m + (f'<p class="sub t-only pflow-note">{note} <a href="#{pid(k)}">All {n} words with {html.escape(k)}</a>.</p>' if note else ""), e["kind"])
        return (f'<details class="ppart" id="{pid(k)}" data-k="{html.escape(bare(k))}" data-n="{len(ws)}" data-words="{html.escape(" ".join(w for w, _ in ws))}">'
                f'<summary><b>{html.escape(k)}</b>{f"<span class=pm>{mean}</span>" if mean else ""}<span class="pcnt">{n} {"word" if n == 1 else "words"}</span></summary>{mtx}'
                f'{lesson}{said(k) if e["kind"] in ("pre", "suf") else ""}<ul class="pwords">{"".join(word_li(w, k) for w, _ in ws)}</ul>{stacks}{src}</details>')

    groups = [("pre", "Prefixes", "Before the base."), ("suf", "Suffixes", "After the base. One word can stack several."),
              ("root", "Roots", "A root can have several spellings. Its family page gathers them."),
              ("base", "Bases", "A word, or a part that carries the main meaning, that other parts join.")]
    secs = []
    for kind, head, sub in groups:
        # (3 December 2026, Dante) each group can be put in either order with a switch. Prefixes and suffixes start with
        # the most-used first; roots and bases start A to Z, since most of them have one to three words and the count
        # says little. The order chosen is kept for the viewer in their browser.
        # Every group starts A to Z, with a row of letters that jump to the first part under each (later the same day).
        ks = sorted((k for k, e in index.items() if e["kind"] == kind and not (kind == "base" and len(e["words"]) < 2 and k not in on_steps)),
                    key=lambda k: bare(k).lower())
        if not ks: continue
        firsts = {}
        for k in ks: firsts.setdefault(bare(k)[:1].upper(), k)
        jump = "".join(f'<a href="#{pid(k)}">{html.escape(c)}</a>' for c, k in firsts.items() if c.isalpha())
        switch = (f'<p class="psort" data-g="{kind}" hidden>Order: <button type="button" data-o="az" aria-pressed="true">A to Z</button>'
                  f'<button type="button" data-o="n" aria-pressed="false">Most words first</button></p>'
                  f'<nav class="pjump" aria-label="{head}, by first letter">{jump}</nav>')
        secs.append(f'<section class="about pgroup" id="g-{kind}" aria-labelledby="g-{kind}-h"><div class="wrap">'
                    f'<h2 id="g-{kind}-h">{head}</h2><p class="sub t-only">{sub}</p>{switch}<div class="plist">{"".join(card(k) for k in ks)}</div></div></section>')
    jcards = []
    for jid, head, what, u, ulabel in JOINS:
        ws = sorted(joined[jid])
        if not ws: continue
        step = f' <a href="{u}">{ulabel}</a> teaches it, with Carney&rsquo;s pages.' if u else ""
        jcards.append(f'<details class="ppart" id="j-{jid}" data-k="{html.escape(head.lower())}" data-words="{html.escape(" ".join(ws))}">'
                      f'<summary><b>{head}</b><span class="pcnt">{len(ws)} {"word" if len(ws) == 1 else "words"}</span></summary>'
                      f'<p class="pwhat t-only">{what}{step}</p><ul class="pwords">{"".join(word_li(w) for w in ws)}</ul></details>')
    secs.append(f'<section class="about pgroup" id="g-join" aria-labelledby="g-join-h"><div class="wrap"><h2 id="g-join-h">Joins</h2>'
                f'<p class="sub t-only">What happens to the spelling where two parts meet.</p><div class="plist">{"".join(jcards)}</div></div></section>')

    X["part_sums"] = {w: d["parts"] for w, d in words.items()}
    def fam_words(x):
        """How many words a family holds: every (word, parts, ...) row in its clusters or branches."""
        if isinstance(x, tuple) and len(x) >= 3 and isinstance(x[0], str) and (x[1] is None or isinstance(x[1], list)): return {x[0]}
        if isinstance(x, (list, tuple)): return set().union(*[fam_words(y) for y in x]) if x else set()
        if isinstance(x, dict): return fam_words(list(x.values()))
        return set()
    fkey = lambda name: re.sub(r"[^a-z]", "", html.unescape(re.sub(r"<[^>]+>", "", name)).lower())
    # A family is filed under the spellings a teacher looks for (duce, duct), with the root after them, so A to Z reads
    # as A to Z: filed under the roots alone, *oi-no- sat at O and *(s)teg- at S (3 December 2026).
    import lesson
    spell = {slug: label for r in lesson.all() for slug, label in r["families"]}
    ftiles = []
    for R in roots.ROOTS:
        sp = spell.get(R["slug"])
        name = sp if sp and fkey(sp) != fkey(R["root"]) else None
        ftiles.append((fkey(name or R["root"]), len(fam_words(R.get("clusters", [])) | fam_words(R.get("branches", []))),
                       f'<b>{html.escape(name)}</b><span>{R["root"]}: {R["gloss"]}</span>' if name else f'<b>{R["root"]}</b><span>{R["gloss"]}</span>',
                       f'roots/{R["slug"]}.html'))
    ftiles.append(("note", 3, '<b>note</b><span>note, notate, notation</span>', "explorations.html#note-family"))
    fams = "".join(f'<a class="dtile" href="{u}" data-k="{k}" data-n="{n}">{inner}</a>' for k, n, inner, u in sorted(ftiles))
    import json as _json
    (OUT / "flows").mkdir(exist_ok=True)
    for _p, (_k, _n, _h) in pulls.items():
        (OUT / "flows" / f"{_p}.json").write_text(_json.dumps({"k": _k, "n": _n, "h": _h}, ensure_ascii=False), encoding="utf-8")
    (OUT / "flows" / "index.json").write_text(_json.dumps({_p: _n for _p, (_k, _n, _h) in pulls.items()}, separators=(",", ":")), encoding="utf-8")
    print(f"wrote flows/ | {len(pulls)} parts whose words another flow can pull in")
    # Word flows at the top of the dictionary: the roots and bases with the most words, one flow on show at a time.
    for k in ("-s", "-es", "-ed", "-ing"): flows.pop(k, None)        # the endings every word takes: their flows are in their entries
    first = max((k for k in flows if flows[k][2] in ("root", "base")), key=lambda k: flows[k][0]) if flows else None
    # Dante, 22 December 2026: form, the largest, was too big to give the idea, so flow went first; later that day,
    # "Can we switch flow for code as the first flow?" Code is first; flow is the fallback.
    first = "code" if "code" in flows else "flow" if "flow" in flows else first
    def row(label, kinds):
        ks = sorted((k for k in flows if flows[k][2] in kinds), key=lambda k: bare(k).lower())
        return (f'<p class="pflow-pick"><span>{label}</span>' + "".join(
            f'<button type="button" data-f="{html.escape(k)}" aria-pressed="{"true" if k == first else "false"}">{html.escape(k)}</button>' for k in ks) + '</p>') if ks else ""
    picks = row("Roots and bases", ("root", "base")) + row("Prefixes", ("pre",)) + row("Suffixes", ("suf",))
    shown = "".join(f'<div class="pflow-item" data-f="{html.escape(k)}"{"" if k == first else " hidden"}>{m}</div>' for k, (_, m, _) in flows.items())
    stage = (f"""<section class="about pflows" id="flows" aria-labelledby="flows-h"><div class="wrap">
<h2 id="flows-h">Word flows</h2>
<p class="sub t-only">A part with the words built on it. Each part is a node. An arrow joins two parts only where they sit side by side in a word, so every path along the arrows is a word. A prefix or a suffix can be the centre too. Tap parts to build a word. The word flow is Dante Wetherow&rsquo;s, after the word matrix of Melvyn Ramsden and Pete Bowers; the Matrix button shows their boxes. <a href="art-and-science.html">How flows and matrices work</a>.</p>
<div class="pflow-stage">{shown}</div>
<p class="sub pflow-more">To see another flow, pick its part. The list has every part with eight or more words, in A to Z order.</p>
<div class="pflow-picks" role="group" aria-label="Pick a part">{picks}</div>
<p class="sub t-only">Every part below opens with its own flow.</p>
</div></section>""" if flows else "")
    n_sum = sum(1 for w in words if not marked(w))
    body = f"""<section class="hero door-hero"><div class="wrap">
<h1>Parts dictionary</h1>
<p class="lead t-only">A dictionary files words by their first letter, which scatters a part across the alphabet. Here each part gathers its words, wherever it sits in them, so the meaning they share shows.</p>
<form class="pfilter" role="search" autocomplete="off" hidden><label class="sr" for="pf">Find a part or a word</label>
<input id="pf" type="search" placeholder="Find a part or a word: ion, re, happy" spellcheck="false" autocapitalize="off"><span class="pcount" aria-live="polite"></span></form>
<p class="sub t-only">{len(words):,} words are taken apart so far, {n_sum} of them as a word sum only, with no marks yet. A word that&rsquo;s marked opens in <a href="walk.html">Words</a>.</p>
</div></section>
{stage}
<section class="about" id="families" aria-labelledby="fam-h"><div class="wrap">
<h2 id="fam-h">Families</h2>
<p class="sub t-only">A root or base with all its words gathered, however each is spelled.</p>
<p class="psort" data-g="fam" hidden>Order: <button type="button" data-o="az" aria-pressed="true">A to Z</button><button type="button" data-o="n" aria-pressed="false">Most words first</button></p>
<div class="door-tiles">{fams}</div>
<p class="t-only"><a href="derivations.html">Where the roots come from, and the sources they cite</a>.</p>
<p class="t-only"><a href="parts-lessons.html">What the parts teach about spelling</a>: {len(LESSONS) + len(FAMILY_LESSONS)} short lessons, each with its words.</p>
</div></section>
{"".join(secs)}
<section class="about t-only"><div class="wrap">
{X["uc"]("the parts come from the words analysed so far: the path, the grade 3 word sums and the first families. Next: more families, starting with <i>accommodate</i> and the prefix <i>com-</i>, and a search by where a part sits in the word.")}
</div></section>
{PARTS_JS}{pop_js()}{__import__("matrix").JS}"""
    door_page("parts", "Parts dictionary · Sounds and Words, Assembled", "Every analysed word, gathered by the parts it is built from.", body)

    # What the parts teach (3 December 2026, Dante): the list of spelling lessons has its own page, so the dictionary
    # goes straight from its families to its parts. Each lesson still sits inside its part's entry or on its family page.
    items = "".join(f'<li><a href="parts.html#{pid(k)}">{LESSONS[k][0]}</a> <span>{html.escape(k)}</span></li>' for k in LESSONS)
    items += "".join(f'<li><a href="{u}">{t}</a> <span>{html.escape(w)}</span></li>' for t, u, w in FAMILY_LESSONS)
    door_page("parts-lessons", "What the parts teach · Sounds and Words, Assembled", "What a part or a family teaches about spelling, each with its words.",
              f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="parts.html">Parts dictionary</a></p>
<h1>What the parts teach</h1>
<p class="lead">What a part or a family teaches about spelling, each with its words. A part&rsquo;s lesson opens in its entry in the Parts dictionary; a family&rsquo;s opens on its family page.</p>
</div></section>
<section class="about"><div class="wrap"><ul class="plessons">{items}</ul></div></section>""")

    # for the Words layer: each word's sum, part by part, and for the search: every part
    sums = {}
    for w, d in words.items():
        row = []
        for p in d["parts"]:
            k, s = split_part(p)
            row.append({"s": s, "k": k, "r": int(index[k]["kind"] == "root"), "u": f"parts.html#{pid(k)}", "m": re.sub(r"<[^>]+>", "", html.unescape(root_means.get(k) or means.get(k, "")))})
        sums[w] = {"parts": row, "mean": re.sub(r"<[^>]+>", "", html.unescape(d["mean"])), "home": d["home"], "raw": d["parts"]}
    # the -s, -ed and -ing forms a matrix offers (30 November 2026): each walks and builds from its parts like the word it
    # is a form of, without a line of its own in the dictionary
    import matrix
    for w, d in list(words.items()):
        try: fs = matrix.forms(w, list(d["parts"]))
        except Exception: continue
        for f, ps in fs:
            if f in sums or f in words: continue
            row = []
            for p in ps:
                k, s_ = split_part(p)
                row.append({"s": s_, "k": k, "r": int(k in index and index[k]["kind"] == "root"), "u": f"parts.html#{pid(k)}", "m": re.sub(r"<[^>]+>", "", html.unescape(root_means.get(k) or means.get(k, "")))})
            mean = re.sub(r"<[^>]+>", "", html.unescape(d["mean"]))
            sums[f] = {"parts": row, "mean": f"a form of {w}" + (f": {mean}" if mean else ""), "home": d["home"], "raw": ps}
    # for the popup on a word's sum (Words): each part's meaning and the words that share it
    pop = {k: {"m": root_means.get(k) or means.get(k, "") or (f"Latin <i>{ASSIM[k]}</i>, written another way" if k in ASSIM else ""),
               "u": f"parts.html#{pid(k)}", "w": sorted(w for w, _ in e["words"])} for k, e in index.items()}
    (OUT / "parts.json").write_text(json.dumps(pop, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    recs = [(k, f"parts.html#{pid(k)}", {"pre": "Prefix", "suf": "Suffix", "root": "Root", "base": "Base"}[e["kind"]] + f", {len(e['words'])} words")
            for k, e in index.items() if not (e["kind"] == "base" and len(e["words"]) < 2 and k not in on_steps)]
    print(f"wrote parts.html | {len(words)} words, {n_sum} sum only, {len(index)} parts")
    return {"sums": sums, "search": recs, "marked": marked}


PARTS_JS = """<script>(() => {
  // Word flows at the top: one flow on show, picked from the row of parts
  const pick = document.querySelector('.pflow-picks'), stageEl = document.querySelector('.pflow-stage');
  if (pick && stageEl) pick.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    pick.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
    stageEl.querySelectorAll(':scope > .pflow-item').forEach(m => { m.hidden = m.dataset.f !== b.dataset.f; });
    // a flow that is not on the page yet is fetched when it is picked (21 December 2026)
    const it = [...stageEl.querySelectorAll(':scope > .pflow-item')].find(m => !m.hidden);
    // The buttons are below the flow, so one tap brings the flow into view (Dante, 22 December 2026: "Right now it
    // takes two taps"). A scroll that starts while the flow is still being put on the page is dropped by some browsers,
    // so the page moves once the flow is in place, and again when a fetched flow has been drawn.
    // (later that day: "It's still not scrolling up" on a part picked for the first time.) The move is now a plain
    // jump, which a browser cannot drop part-way as it can a smooth scroll, and it is tried again after the flow has
    // had time to be drawn, for as long as the flow is not yet at the top.
    const jump = () => { const t = stageEl.getBoundingClientRect().top; if (Math.abs(t - 84) > 4) window.scrollTo(0, t + window.scrollY - 84); };
    const toFlow = () => { jump(); requestAnimationFrame(jump); [120, 400, 900].forEach(ms => setTimeout(() => { if (b.getAttribute('aria-pressed') === 'true') jump(); }, ms)); };
    if (it && it.dataset.lazy) { const u = it.dataset.lazy; delete it.dataset.lazy;
      it.style.minHeight = '320px'; it.innerHTML = '<p class="sub">Loading the word flow.</p>';
      fetch(u).then(r => r.ok ? r.json() : Promise.reject()).then(j => { it.innerHTML = j.h; it.style.minHeight = ''; if (window.lmFlowReset) window.lmFlowReset(it); window.dispatchEvent(new Event('resize')); toFlow(); })
        .catch(() => { it.dataset.lazy = u; it.style.minHeight = ''; it.innerHTML = '<p class="sub">The word flow did not load. Pick it again to retry.</p>'; }); }
    window.dispatchEvent(new Event('resize'));           // a flow that was hidden is laid out now it has a width
    toFlow();
  });
  // the order switch on each group: most words first, or A to Z. The choice is remembered in this browser.
  document.querySelectorAll('.psort').forEach(p => {
    const list = p.parentElement.querySelector('.plist, .door-tiles'), key = 'parts-order2-' + p.dataset.g, jump = p.parentElement.querySelector('.pjump'); if (!list) return;
    p.hidden = false;
    const set = (o, keep) => {
      const ds = [...list.children];
      ds.sort((a, b) => (o === 'az' ? 0 : (+b.dataset.n) - (+a.dataset.n)) || a.dataset.k.toLowerCase().localeCompare(b.dataset.k.toLowerCase()));
      ds.forEach(d => list.appendChild(d));
      p.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.o === o ? 'true' : 'false'));
      if (jump) jump.hidden = o !== 'az';                 // the letters only make sense in A to Z order
      if (keep) { try { localStorage.setItem(key, o); } catch (e) {} }
    };
    p.addEventListener('click', e => { const b = e.target.closest('button'); if (b) set(b.dataset.o, true); });
    let saved = null; try { saved = localStorage.getItem(key); } catch (e) {}
    if (saved === 'n') set(saved, false);
  });
})();</script>
<script>(() => {
  const f = document.querySelector('.pfilter'); if (!f) return;
  const q = f.querySelector('input'), count = f.querySelector('.pcount'), parts = [...document.querySelectorAll('details.ppart')];
  f.hidden = false; f.addEventListener('submit', e => e.preventDefault());
  const norm = s => s.toLowerCase().replace(/[^a-z]/g, '');
  function run() {
    const t = norm(q.value); let n = 0; const exact = [];
    document.documentElement.classList.toggle('pfind', !!t);
    back.splice(0).reverse().forEach(([d, home]) => { home.after(d); home.remove(); });            // what the last search moved goes home first
    parts.forEach(d => {
      const k = norm(d.dataset.k), ws = d.dataset.words.split(' ');
      const hit = !t || k === t || k.startsWith(t) || ws.includes(t);
      d.hidden = !hit; if (t) d.open = hit && (k === t || ws.includes(t)); if (hit) n++;
      if (hit && t && k === t) exact.push(d);
      d.querySelectorAll('li').forEach(li => li.classList.toggle('hit', !!t && li.dataset.w === t));
    });
    document.querySelectorAll('.pgroup').forEach(s => { s.hidden = !s.querySelector('details.ppart:not([hidden])'); });
    count.textContent = t ? n + (n === 1 ? ' part' : ' parts') + (n ? ', shown just below' : '') : '';
    // the part that was typed in full goes first in its group, and a group that holds one goes first on the page
    const lift = (d, to) => { const home = document.createComment('home'); d.before(home); back.push([d, home]); to(d); };
    exact.forEach(d => lift(d, x => x.parentElement.prepend(x)));
    const first = document.querySelector('.pgroup');
    [...new Set(exact.map(d => d.closest('.pgroup')))].reverse().forEach(g => { if (g && g !== first) lift(g, x => first.before(x)); });
    if (t) window.dispatchEvent(new Event('resize'));       // a flow that was closed is laid out now it has a width
    // while searching, the results come straight after the search box and Families and Lessons move below them (24 November 2026)
    // (21 December 2026, Dante: a search should answer where the reader is looking) the Word flows section moves below too, so the
    // part that was asked for, with its own flow at the top of it, is the first thing under the search box
    const groups = [...document.querySelectorAll('.pgroup')], top = [document.getElementById('flows'), document.getElementById('families'), document.getElementById('lessons')].filter(Boolean);
    if (groups.length && top.length) {
      if (t && !moved) { const after = groups[groups.length - 1]; top.slice().reverse().forEach(x => after.after(x)); moved = true; }
      if (!t && moved) { top.forEach(x => groups[0].before(x)); moved = false; }
    }
  }
  let moved = false; const back = [];
  q.addEventListener('input', run);
  // an entry's flow and words are fetched when the entry is opened (21 December 2026): parts/<its id>.json
  function fill(d) {
    if (d.dataset.lazy === undefined || d._f) return;
    d._f = fetch('parts/' + d.id + '.json').then(r => r.ok ? r.json() : Promise.reject()).then(j => {
      d.querySelectorAll(':scope > .plz').forEach(s => { s.outerHTML = j[s.dataset.s] || ''; });
      delete d.dataset.lazy;
      if (window.lmFlowReset) window.lmFlowReset(d);
      const t = norm(q.value); d.querySelectorAll('li').forEach(li => li.classList.toggle('hit', !!t && li.dataset.w === t));
      window.dispatchEvent(new Event('resize'));
    }).catch(() => { d._f = null; d.querySelectorAll(':scope > .plz').forEach(s => { s.textContent = 'This did not load. Close the entry and open it again to retry.'; }); });
  }
  document.addEventListener('toggle', e => { const d = e.target; if (d.matches && d.matches('details.ppart') && d.open) fill(d); }, true);
  parts.filter(d => d.open).forEach(fill);
  // a link can carry the search: parts.html?q=ium
  const asked = new URLSearchParams(location.search).get('q'); if (asked) { q.value = asked; run(); }
  // a link to a part opens it
  const open = () => { const d = location.hash && document.getElementById(location.hash.slice(1)); if (d && d.tagName === 'DETAILS') { d.open = true; d.scrollIntoView({block: 'start'}); } };
  addEventListener('hashchange', open); open();
})();</script>"""
