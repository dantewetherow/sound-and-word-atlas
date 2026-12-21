"""The elements (21 December 2026): the periodic table as a table of names. Dante asked what would happen if every
element got a family. More than half of the 118 are named after a place, a person, a god or a planet, and a name has
no family, so he chose one page: a table to tap, each element with its word sum and where its name comes from, a link
to a root family where the site has one, and two short sections on what the endings mark and on the symbols that come
from another language.

Sources. Dante asked for a stronger source than Wikipedia the same day, then for the Etymonline lookup, then to
integrate the names into the existing families. Who named each element after what: Norman Holden, "History of the
Origin of the Chemical Elements and Their Discoverers" (Brookhaven National Laboratory, for the 50th IUPAC General
Assembly, 2019). The older history of 42 names (the old words for metals and minerals, and the Greek-built names with
a root) was read entry by entry on Etymonline on 21 December 2026, each through a fetched account of its page; where
Etymonline says uncertain or unknown the line says so and stops. Holden's anti + monos for antimony and magnes for
manganese are not followed. The five kinds and the rule for the endings are IUPAC's (Koppenol and others 2016). The
sorting into the kinds and the word sums are ours. The links to root families follow the PIE roots Etymonline prints:
*gene- (hydrogen, nitrogen, oxygen), *werg- (argon), *sta- (astatine), *bher- (phosphorus) and, with a perhaps,
*plat- (platinum). Those words are also on the family pages (build/roots.py). Not linked: dysprosium (*ei-, which
Etymonline gives as a maybe), iodine (eidos, *weid-, not checked), and the roots with no family here yet (*ghel- for
gold and arsenic, *newo- for neon, *sawel- for helium, *gwere- for barium, *wed- for hydrogen, *ak- for oxygen,
*ker- for carbon). Names follow IUPAC.
"""
import html, json

# number: (symbol, name, kind, word sum or "", origin in our words, symbol note or "", family link or "")
#   kinds: d describes it; o an older word for the stuff or its ore; p a place; n a person; m a god, a myth or the sky
E = {
1: ("H", "hydrogen", "d", "hydr + o + gen", "Greek hydōr, water, and French -gène, maker: it makes water when it burns.", "", "wed:hydr gene:gen"),
2: ("He", "helium", "m", "", "Greek hēlios, the sun, where it was first detected.", "", "sawel:heli"),
3: ("Li", "lithium", "d", "lith + ium", "Greek lithos, stone.", "", ""),
4: ("Be", "beryllium", "o", "beryll + ium", "Beryl, the pale green gem it was found in. The word came through Latin and Greek from India.", "", ""),
5: ("B", "boron", "o", "bor + on", "Borax, a mineral whose name came through Arabic. The ending was taken from carbon.", "", ""),
6: ("C", "carbon", "o", "", "Latin carbō, coal or charcoal, from a root meaning heat or fire.", "", "ker:*"),
7: ("N", "nitrogen", "d", "nitr + o + gen", "Greek nitron, native soda, and French -gène, maker.", "", "gene:gen"),
8: ("O", "oxygen", "d", "oxy + gen", "Greek oxys, sharp or acid, and French -gène, maker: it was thought to make acids.", "", "gene:gen ak:oxy"),
9: ("F", "fluorine", "d", "fluor + ine", "Latin fluor, a flowing, from the mineral fluorspar.", "", ""),
10: ("Ne", "neon", "d", "", "Greek neos, new.", "", "newo:ne"),
11: ("Na", "sodium", "o", "sod(a) + ium", "Soda, a word from Italian or Medieval Latin whose earlier history is uncertain.", "Na is from natrium, a name made from natron, native soda.", ""),
12: ("Mg", "magnesium", "p", "magnes + ium", "Magnesia, a district of Thessaly in Greece.", "", ""),
13: ("Al", "aluminium", "o", "alumin + ium", "Latin alūmen, alum, a bitter salt.", "", ""),
14: ("Si", "silicon", "o", "silic + on", "Latin silex, flint. The ending was taken from carbon.", "", ""),
15: ("P", "phosphorus", "d", "phos + phor + us", "Greek phōs, light, and phoros, bearer: it glows.", "", "bher:phor"),
16: ("S", "sulfur", "o", "", "Latin sulphur, probably from a root meaning to burn.", "", ""),
17: ("Cl", "chlorine", "d", "chlor + ine", "Greek chlōros, pale green.", "", "ghel:chlor"),
18: ("Ar", "argon", "d", "", "Greek argon, inactive, from a-, not, and ergon, work: it reacts with almost nothing.", "", "werg:"),
19: ("K", "potassium", "o", "potass + ium", "Potash, a translation of Dutch potaschen, pot ashes: wood ashes soaked in iron pots.", "K is from the Latin name kalium, from Arabic al-qalī, burnt ashes.", ""),
20: ("Ca", "calcium", "o", "calc + ium", "Latin calx, limestone, from Greek khalix, a pebble.", "", ""),
21: ("Sc", "scandium", "p", "scand + ium", "Scandia, the Latin name for Scandinavia.", "", ""),
22: ("Ti", "titanium", "m", "titan + ium", "The Titans of Greek myth.", "", ""),
23: ("V", "vanadium", "m", "vanad + ium", "Vanadís, an Old Norse name of the goddess Freyja.", "", ""),
24: ("Cr", "chromium", "d", "chrom + ium", "Greek chrōma, colour.", "", ""),
25: ("Mn", "manganese", "p", "", "Magnesia in Greece, the same place as magnesium: manganese is a worn-down form of Medieval Latin magnesia.", "", ""),
26: ("Fe", "iron", "o", "", "Old English īsern, perhaps borrowed long ago from a Celtic language. Its history before that is uncertain.", "Fe is from Latin ferrum, iron.", ""),
27: ("Co", "cobalt", "m", "", "German Kobold, a house goblin; miners gave the name to a troublesome rock.", "", ""),
28: ("Ni", "nickel", "m", "", "German Kupfernickel, copper goblin, the miners’ name for an ore that had the colour of copper.", "", ""),
29: ("Cu", "copper", "p", "", "Cyprus, where it was mined: Latin Cyprium, later cuprum.", "Cu is from Latin cuprum.", ""),
30: ("Zn", "zinc", "o", "", "German Zink, perhaps related to Zinke, a prong or point.", "", ""),
31: ("Ga", "gallium", "p", "gall + ium", "Gallia, the Latin name for Gaul, now France. Holden adds that Latin gallus, a cock, may also be meant.", "", ""),
32: ("Ge", "germanium", "p", "german + ium", "Germania, the Latin name for Germany.", "", ""),
33: ("As", "arsenic", "o", "", "Greek arsenikon, from a Persian word meaning gold-coloured, for a yellow mineral.", "", "ghel:*"),
34: ("Se", "selenium", "m", "selen + ium", "Greek selēnē, the moon.", "", ""),
35: ("Br", "bromine", "d", "brom + ine", "Greek brōmos, a stench.", "", ""),
36: ("Kr", "krypton", "d", "", "Greek kryptos, kept out of sight.", "", ""),
37: ("Rb", "rubidium", "d", "rubid + ium", "Latin rubidus, deep red.", "", ""),
38: ("Sr", "strontium", "p", "stront + ium", "Strontian, a town in Scotland.", "", ""),
39: ("Y", "yttrium", "p", "yttr + ium", "Ytterby, a village in Sweden.", "", ""),
40: ("Zr", "zirconium", "o", "zircon + ium", "Zircon, the gem, from German Zirkon. Its history before that is uncertain.", "", ""),
41: ("Nb", "niobium", "m", "niob + ium", "Niobe of Greek myth, the daughter of Tantalus.", "", ""),
42: ("Mo", "molybdenum", "o", "molybden + um", "Greek molybdos, lead, which its ore was taken for.", "", ""),
43: ("Tc", "technetium", "d", "technet + ium", "Greek technētos, made by skill: the first element made in a laboratory.", "", ""),
44: ("Ru", "ruthenium", "p", "ruthen + ium", "Ruthenia, a Latin name for the land of the Rus.", "", ""),
45: ("Rh", "rhodium", "d", "rhod + ium", "Greek rhodon, a rose.", "", ""),
46: ("Pd", "palladium", "m", "pallad + ium", "The asteroid Pallas, named after Pallas Athena.", "", ""),
47: ("Ag", "silver", "o", "", "Old English seolfor. Its history before that is uncertain; it may have been borrowed from an unknown language.", "Ag is from Latin argentum, silver.", ""),
48: ("Cd", "cadmium", "o", "cadm + ium", "Greek kadmeia, Cadmean earth, an ore found near Thebes, the city founded by Cadmus in Greek myth.", "", ""),
49: ("In", "indium", "d", "ind + ium", "Indigo, the blue dye from India, for a blue line in its light.", "", ""),
50: ("Sn", "tin", "o", "", "Old English tin. The word is found only in the Germanic languages, and its origin is unknown.", "Sn is from Latin stannum.", ""),
51: ("Sb", "antimony", "o", "", "Medieval Latin antimonium. Its history before that is uncertain.", "Sb is from Latin stibium, from Greek stibi, eye paint.", ""),
52: ("Te", "tellurium", "m", "tellur + ium", "Latin tellūs, the Earth.", "", ""),
53: ("I", "iodine", "d", "iod + ine", "Greek iōdēs, violet.", "", ""),
54: ("Xe", "xenon", "d", "", "Greek xenos, foreign, a stranger.", "", ""),
55: ("Cs", "caesium", "d", "caes + ium", "Latin caesius, sky blue.", "", ""),
56: ("Ba", "barium", "d", "bar + ium", "Greek barys, heavy.", "", "gwere:bar"),
57: ("La", "lanthanum", "d", "lanthan + um", "Greek lanthanein, to escape notice.", "", ""),
58: ("Ce", "cerium", "m", "cer + ium", "Ceres, the dwarf planet, named after the Roman goddess of grain.", "", ""),
59: ("Pr", "praseodymium", "d", "prase + o + dym + ium", "Greek prasios, green, and didymos, twin.", "", ""),
60: ("Nd", "neodymium", "d", "neo + dym + ium", "Greek neos, new, and didymos, twin.", "", ""),
61: ("Pm", "promethium", "m", "prometh + ium", "Prometheus of Greek myth.", "", ""),
62: ("Sm", "samarium", "n", "samar + ium", "The mineral samarskite, named after Vassili Samarsky-Bykhovets.", "", ""),
63: ("Eu", "europium", "p", "europ + ium", "Europe.", "", ""),
64: ("Gd", "gadolinium", "n", "gadolin + ium", "The mineral gadolinite, named after Johan Gadolin.", "", ""),
65: ("Tb", "terbium", "p", "terb + ium", "Ytterby, a village in Sweden.", "", ""),
66: ("Dy", "dysprosium", "d", "dyspros + ium", "Greek dysprositos, hard to get at: dys-, hard, and prositos, that can be gone to.", "", ""),
67: ("Ho", "holmium", "p", "holm + ium", "Holmia, the Latin name for Stockholm.", "", ""),
68: ("Er", "erbium", "p", "erb + ium", "Ytterby, a village in Sweden.", "", ""),
69: ("Tm", "thulium", "m", "thul + ium", "Thule, a far northern land in Greek legend.", "", ""),
70: ("Yb", "ytterbium", "p", "ytterb + ium", "Ytterby, a village in Sweden.", "", ""),
71: ("Lu", "lutetium", "p", "lutet + ium", "Lutetia, the Latin name for Paris.", "", ""),
72: ("Hf", "hafnium", "p", "hafn + ium", "Hafnia, the Latin name for Copenhagen.", "", ""),
73: ("Ta", "tantalum", "m", "tantal + um", "Tantalus of Greek myth.", "", ""),
74: ("W", "tungsten", "d", "tung + sten", "Swedish tung sten, heavy stone.", "W is from the German name Wolfram.", ""),
75: ("Re", "rhenium", "p", "rhen + ium", "Rhenus, the Latin name for the Rhine.", "", ""),
76: ("Os", "osmium", "d", "osm + ium", "Greek osmē, a smell.", "", ""),
77: ("Ir", "iridium", "d", "irid + ium", "Greek iris, a rainbow, for the colours of its salts.", "", ""),
78: ("Pt", "platinum", "d", "platin + um", "Spanish platina, little silver, from plata, silver, a word that first meant a sheet of metal.", "", "plat:plat"),
79: ("Au", "gold", "o", "", "Old English gold, from a root meaning to shine.", "Au is from Latin aurum, gold.", "ghel:*"),
80: ("Hg", "mercury", "m", "", "Mercury, the Roman god, and the planet.", "Hg is from hydrargyrum, Greek for liquid silver: hydōr, water, and argyros, silver.", ""),
81: ("Tl", "thallium", "d", "thall + ium", "Greek thallos, a green shoot, for a green line in its light.", "", ""),
82: ("Pb", "lead", "o", "", "Old English lēad. Its history before that is uncertain; it may have been borrowed from a Celtic language.", "Pb is from Latin plumbum.", ""),
83: ("Bi", "bismuth", "o", "", "German Wismut. Its origin is unknown; one guess is a miners’ phrase for white mass.", "", ""),
84: ("Po", "polonium", "p", "polon + ium", "Polonia, the Latin name for Poland, where Marie Curie was born.", "", ""),
85: ("At", "astatine", "d", "astat + ine", "Greek astatos, unstable, from a-, not, and a word for standing.", "", "sta:stat"),
86: ("Rn", "radon", "d", "rad + on", "Radium: radon was first called radium emanation.", "", ""),
87: ("Fr", "francium", "p", "franc + ium", "France.", "", ""),
88: ("Ra", "radium", "d", "rad + ium", "Latin radius, a ray.", "", ""),
89: ("Ac", "actinium", "d", "actin + ium", "Greek aktis, a beam or ray.", "", ""),
90: ("Th", "thorium", "m", "thor + ium", "Thor, the Old Norse god of thunder.", "", ""),
91: ("Pa", "protactinium", "d", "prot + actin + ium", "Greek prōtos, first, and actinium: it decays into actinium.", "", ""),
92: ("U", "uranium", "m", "uran + ium", "The planet Uranus, named after the Greek god of the sky.", "", ""),
93: ("Np", "neptunium", "m", "neptun + ium", "The planet Neptune, named after the Roman god of the sea.", "", ""),
94: ("Pu", "plutonium", "m", "pluton + ium", "Pluto, named after the Greek god of the underworld.", "", ""),
95: ("Am", "americium", "p", "americ + ium", "America, itself named after Amerigo Vespucci.", "", ""),
96: ("Cm", "curium", "n", "cur(ie) + ium", "Marie and Pierre Curie.", "", ""),
97: ("Bk", "berkelium", "p", "berkel + ium", "Berkeley, California, home of the university where it was made.", "", ""),
98: ("Cf", "californium", "p", "californ + ium", "California, the state and its university.", "", ""),
99: ("Es", "einsteinium", "n", "einstein + ium", "Albert Einstein.", "", ""),
100: ("Fm", "fermium", "n", "ferm(i) + ium", "Enrico Fermi.", "", ""),
101: ("Md", "mendelevium", "n", "mendelev + ium", "Dmitri Mendeleev, who drew up the periodic table.", "", ""),
102: ("No", "nobelium", "n", "nobel + ium", "Alfred Nobel.", "", ""),
103: ("Lr", "lawrencium", "n", "lawrenc(e) + ium", "Ernest Lawrence.", "", ""),
104: ("Rf", "rutherfordium", "n", "rutherford + ium", "Ernest Rutherford.", "", ""),
105: ("Db", "dubnium", "p", "dubn + ium", "Dubna, a town in Russia.", "", ""),
106: ("Sg", "seaborgium", "n", "seaborg + ium", "Glenn Seaborg.", "", ""),
107: ("Bh", "bohrium", "n", "bohr + ium", "Niels Bohr.", "", ""),
108: ("Hs", "hassium", "p", "hass + ium", "Hassia, the Latin name for Hesse in Germany.", "", ""),
109: ("Mt", "meitnerium", "n", "meitner + ium", "Lise Meitner.", "", ""),
110: ("Ds", "darmstadtium", "p", "darmstadt + ium", "Darmstadt, a city in Germany.", "", ""),
111: ("Rg", "roentgenium", "n", "roentgen + ium", "Wilhelm Röntgen.", "", ""),
112: ("Cn", "copernicium", "n", "copernic + ium", "Nicolaus Copernicus.", "", ""),
113: ("Nh", "nihonium", "p", "nihon + ium", "Nihon, the Japanese name for Japan.", "", ""),
114: ("Fl", "flerovium", "p", "flerov + ium", "The Flerov Laboratory of Nuclear Reactions in Dubna, itself named after Georgy Flerov.", "", ""),
115: ("Mc", "moscovium", "p", "moscov + ium", "The Moscow region, where Dubna lies, in its Latin form Moscovia.", "", ""),
116: ("Lv", "livermorium", "p", "livermor(e) + ium", "The Lawrence Livermore National Laboratory in Livermore, California.", "", ""),
117: ("Ts", "tennessine", "p", "tenness(ee) + ine", "Tennessee.", "", ""),
118: ("Og", "oganesson", "n", "oganess + on", "Yuri Oganessian.", "", ""),
}
KINDS = [("d", "A property of the element"), ("o", "A mineral, or the substance itself"), ("p", "A place"), ("n", "A person"), ("m", "A myth, or an object in the sky")]
# the last field of an element: "slug:part" for each root family it joins. The part is the piece of the name that
# carries the root; nothing after the colon means some part that does not show, and * means the whole word.
FAMILY = {"gene": ("*gena-", "generate and kin"), "werg": ("*werg-", "energy and work"), "sta": ("*sta-", "station and stand"),
          "bher": ("*bher-", "transfer and bear"), "plat": ("*plat-", "plate and flat"),
          "wed": ("*wed-", "water and wash"), "ghel": ("*ghel-", "yellow and glow"),
          "newo": ("*newo-", "new and novel"), "sawel": ("*sāwel-", "sun and solar"), "gwere": ("*gʷerə-", "gravity and grief"),
          "ak": ("*ak-", "edge and acid"), "ker": ("*ker-", "hearth and cremate")}
MAYBE = {"plat"}                                    # Etymonline gives the tie of plata to the root with a perhaps
def fams(v):
    return [[f"roots/{k}.html", FAMILY[k][0], part, FAMILY[k][1], k in MAYBE] for k, part in (t.split(":") for t in v[6].split())]


def place(z):
    """(row, column) on an 18-column grid; the two long rows of 15 sit below, under columns 3 to 17."""
    if 57 <= z <= 71: return 9, z - 57 + 3
    if 89 <= z <= 103: return 10, z - 89 + 3
    if z == 1: return 1, 1
    if z == 2: return 1, 18
    for row, a, b in ((2, 3, 10), (3, 11, 18)):
        if a <= z <= b: return row, (z - a + 1) if z - a < 2 else (z - a + 11)
    for row, a in ((4, 19), (5, 37)):
        if a <= z <= a + 17: return row, z - a + 1
    for row, a, gap in ((6, 55, 72), (7, 87, 104)):
        if a <= z <= a + 1: return row, z - a + 1
        if gap <= z <= gap + 14: return row, z - gap + 4
    raise ValueError(z)


def check():
    bad = []
    if sorted(E) != list(range(1, 119)): bad.append("not 118 elements")
    seen = {}
    for z, (sym, name, kind, sm, why, symnote, fam) in E.items():
        if kind not in dict(KINDS): bad.append(f"{name}: kind {kind}")
        for t in fam.split():
            k, _, part = t.partition(":")
            if k not in FAMILY or (part not in ("", "*") and part not in name): bad.append(f"{name}: family {t}")
        if sm:                                                          # a sum must spell its word: (x) is dropped, + is a seam
            import re
            built = re.sub(r"\([a-z]+\)", "", sm).replace(" + ", "")
            if built != name: bad.append(f"{name}: {sm} spells {built}")
        rc = place(z)
        if rc in seen: bad.append(f"{name} and {seen[rc]} share a cell")
        seen[rc] = name
        if not why.endswith("."): bad.append(f"{name}: origin has no full stop")
    return bad


def write(door_page, X):
    bad = check()
    assert not bad, "the elements: " + "; ".join(bad)
    esc = html.escape
    n = {k: sum(1 for v in E.values() if v[2] == k) for k, _ in KINDS}
    names = n["p"] + n["n"] + n["m"]
    cells = []
    for z in range(1, 119):
        sym, name, kind, *_ = E[z]
        r, c = place(z)
        cells.append(f'<button type="button" class="el el-{kind}" data-z="{z}" style="grid-row:{r + (1 if r > 7 else 0)};grid-column:{c}" aria-label="{z}, {name}"><small>{z}</small><b>{sym}</b></button>')
    cells.append('<span class="el-gap" style="grid-row:6;grid-column:3">57&ndash;71</span><span class="el-gap" style="grid-row:7;grid-column:3">89&ndash;103</span>')
    legend = "".join(f'<button type="button" class="el-key el-{k}" data-k="{k}" aria-pressed="false"><i></i>{esc(label)} <span>{n[k]}</span></button>' for k, label in KINDS)
    data = {z: {"s": v[0], "n": v[1], "k": v[2], "w": v[3], "o": v[4], "y": v[5],
                "f": fams(v)} for z, v in E.items()}
    rows = "".join(f'<tr><td>{z}</td><td>{v[0]}</td><th scope="row">{esc(v[1])}</th><td>{esc(v[3])}</td><td>{esc(v[4])}{" " + esc(v[5]) if v[5] else ""}</td></tr>' for z, v in E.items())
    by_end = lambda end, skip=(): [v[1] for z, v in E.items() if v[1].endswith(end) and v[1] not in skip]
    ium = by_end("ium"); ine = by_end("ine"); on = [x for x in by_end("on") if x not in ("iron",)]
    gases = [x for x in on if x in ("neon", "argon", "krypton", "xenon", "radon", "oganesson")]
    others = [x for x in on if x not in gases]
    syms = [(v[0], v[1], v[5]) for z, v in E.items() if v[5]]
    symrows = "".join(f'<tr><td><b>{s}</b></td><th scope="row">{esc(nm)}</th><td>{esc(note)}</td></tr>' for s, nm, note in syms)
    it = lambda xs: ", ".join(f"<i>{esc(x)}</i>" for x in xs)
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="derivations.html">Word families</a> &middot; The elements</p>
<h1>The elements and their names</h1>
<p class="lead">This is the periodic table, sorted by where each name comes from. Tap an element to see its name taken apart and the word or the person behind it.</p>
<p class="sub t-only">Of the 118 names, {names} come from a place, a person, a god or a planet, so they have no family of related words. The other {118 - names} are built from Greek or Latin words, or are old words for the metal or its ore, and ten of them join one of seven root families on these pages. What each element is named after is from Holden 2019 and Etymonline; the sorting is ours.</p>
</div></section>

<section class="about elx" aria-labelledby="el-h"><div class="wrap">
<h2 id="el-h">The table</h2>
<p class="sub">The five buttons are the five things a new element may be named after under the rules of the International Union of Pure and Applied Chemistry (Koppenol and others 2016). Sorting all 118 names into them is our own work, and the old names were given long before the rules.</p>
<div class="el-keys" role="group" aria-label="Show one kind of name">{legend}</div>
<div class="el-card" aria-live="polite"><p class="el-hint">Tap an element.</p></div>
<div class="el-scroll"><div class="el-grid">{"".join(cells)}</div></div>
<p class="srcnote">What each element is named after: <a href="https://www.osti.gov/servlets/purl/1543419">Holden 2019</a>, and <a href="https://www.etymonline.com/">Etymonline</a> for the older words and the roots. The word sums are ours.</p>
<script type="application/json" class="el-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
</div></section>

<section class="about" id="endings"><div class="wrap">
<h2>What the endings mark</h2>
<p>Most of the names end the same few ways, and the ending tells you something about the element.</p>
<p><i>-ium</i> ends {len(ium)} of the names, and nearly all of them are metals. The ending has <a href="parts.html#p-suf-ium">its own entry and word flow</a> in the Parts dictionary. In 1953 the International Union of Pure and Applied Chemistry ruled that the name of any new metal should end in <i>-ium</i>, whatever the first part of the name is: <i>einstein + ium</i>. Since 2016 the rule covers every new element in the first sixteen columns of the table (Koppenol and others 2016). The ending is Latin: Latin names of metals such as <i>ferrum</i>, iron, and <i>aurum</i>, gold, end in <i>-um</i>, and in 1811 the chemist Berzelius proposed Latin names for all the elements (Etymonline, <i>-ium</i>). <i>Helium</i> is no metal. It got the ending in 1868 because it was first taken for one (Etymonline). Four older metal names end in <i>-um</i> alone: {it(by_end("um", ium))}.</p>
<p><i>-ine</i> ends {len(ine)} names: {it(ine)}. The ending has <a href="parts.html#p-suf-ine">its own entry</a> in the Parts dictionary. All of them sit in the seventeenth column, and under the 2016 rule a new element in that column must end in <i>-ine</i>. That is why the newest one is <i>tennessine</i> and not <i>tennessium</i>.</p>
<p><i>-on</i> ends the names of the six gases in the last column: {it(gases)}. The ending has <a href="parts.html#p-suf-on">its own entry</a> in the Parts dictionary. <i>Neon</i>, <i>argon</i> and <i>krypton</i> are Greek words that already ended in <i>-on</i> (Etymonline), and <i>xenon</i> is formed the same way. Under the 2016 rule a new element in that column must end in <i>-on</i>, so the newest is <i>oganesson</i>. Three other names end in <i>-on</i> and are no gases at all: {it(others)}. <i>Boron</i> and <i>silicon</i> took the ending from <i>carbon</i> (Etymonline).</p>
<p><i>-gen</i> ends three names, {it(by_end("gen"))}, and it means maker. It has <a href="parts.html#p-suf-gen">its own entry</a> in the Parts dictionary. It goes back to the same root as <i>generate</i> and <i>kin</i>: the <a href="roots/gene.html">*gena- family</a>. In Greek the ending meant born of, and Etymonline says the chemists&rsquo; sense of maker probably comes from a misreading.</p>
<p class="srcnote">The rules for the endings: Koppenol and others 2016. The history of each ending: Etymonline, under <i>-ium</i>, <i>helium</i>, <i>neon</i>, <i>argon</i>, <i>krypton</i>, <i>boron</i> and <i>silicon</i>.</p>
</div></section>

<section class="about" id="symbols"><div class="wrap">
<h2>Symbols that do not match the English name</h2>
<p>Most symbols are the first letter or two of the English name: H, He, Li. For {len(syms)} elements the symbol comes from the name in another language, which is Latin in every case but one. That is why sodium is Na and lead is Pb.</p>
<div class="tablewrap"><table class="tm-tbl"><thead><tr><th scope="col">Symbol</th><th scope="col">English name</th><th scope="col">Where the symbol comes from</th></tr></thead><tbody>{symrows}</tbody></table></div>
<p class="sub">Some of the Latin names live on in other English words. <i>Plumbum</i> gave <i>plumber</i>, a worker in lead pipe, and <i>argentum</i> gave <i>Argentina</i>. Those two examples are ours.</p>
<p class="srcnote">What each element is named after: <a href="https://www.osti.gov/servlets/purl/1543419">Holden 2019</a>, and <a href="https://www.etymonline.com/">Etymonline</a> for the older words and the roots. The word sums are ours.</p>
</div></section>

<section class="about t-only" id="all"><div class="wrap">
<h2>All 118 names</h2>
<p class="sub">A plus sign marks a seam between two parts. Letters in brackets drop out when the parts join: <i>cur(ie) + ium</i>. A name with no sum is one word that does not come apart in English.</p>
<div class="tablewrap"><table class="tm-tbl el-tbl"><thead><tr><th scope="col">No.</th><th scope="col">Symbol</th><th scope="col">Name</th><th scope="col">Word sum</th><th scope="col">Where the name comes from</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="srcnote">What each element is named after: <a href="https://www.osti.gov/servlets/purl/1543419">Holden 2019</a>, and <a href="https://www.etymonline.com/">Etymonline</a> for the older words and the roots. The word sums are ours.</p>
</div></section>

<section class="about t-only" id="sources"><div class="wrap">
<h2>Sources</h2>
<p class="sub srcnote">Who named each element, and after what, is from Holden 2019, read in December 2026. Holden is a nuclear chemist writing for the body that names the elements, so he is a strong source for that and a weaker one for the older history of everyday words. For 42 names that older history was checked the same month against Etymonline, entry by entry: the old words for metals and minerals from <i>iron</i> and <i>gold</i> to <i>zinc</i> and <i>bismuth</i>, and the Greek-built names that have a root. Where Etymonline calls an origin uncertain or unknown, this page says so and stops. The links from <i>hydrogen</i>, <i>nitrogen</i>, <i>oxygen</i>, <i>argon</i>, <i>astatine</i>, <i>phosphorus</i>, <i>platinum</i>, <i>gold</i>, <i>arsenic</i> and <i>chlorine</i> to root families follow the roots Etymonline names for them, which it takes from Watkins. For <i>gold</i>, <i>arsenic</i> and <i>chlorine</i> the root was read in Watkins (2011) itself, under <i>ghel-</i>2, and for <i>hydrogen</i>&rsquo;s <i>hydr</i> under <i>wed-</i>1. The word sums and the sorting into five kinds are ours.</p>
<ul class="src">
<li>Holden, N. E. (2019). <a href="https://www.osti.gov/servlets/purl/1543419">History of the origin of the chemical elements and their discoverers</a>. Brookhaven National Laboratory, report BNL-211891-2019-COPA, prepared for the 50th IUPAC General Assembly.</li>
<li>Koppenol, W. H., Corish, J., Garc&iacute;a-Mart&iacute;nez, J., Meija, J. and Reedijk, J. (2016). <a href="https://doi.org/10.1515/pac-2015-0802">How to name new chemical elements (IUPAC Recommendations 2016)</a>. <i>Pure and Applied Chemistry</i>, 88(4), 401&ndash;405.</li>
<li>Harper, D. <a href="https://www.etymonline.com/">Online Etymology Dictionary</a> (Etymonline), entries for the element names, read December 2026.</li>
<li>Wikipedia. <a href="https://en.wikipedia.org/wiki/List_of_chemical_element_name_etymologies">List of chemical element name etymologies</a>. Used for a first sorting, and no claim on this page now rests on it alone.</li>
</ul>
<p class="sub">The names are spelled as the International Union of Pure and Applied Chemistry spells them. Humphry Davy named the metal <i>aluminum</i> by 1812, and <i>aluminium</i> was proposed in 1811 to match the other names in <i>-ium</i> (Etymonline). In Canada <i>aluminium</i> is usually written <i>aluminum</i> and <i>caesium</i> <i>cesium</i>, and <i>sulfur</i> is often written <i>sulphur</i>.</p>
</div></section>
{JS}"""
    door_page("elements", "The elements and their names · Sounds and Words, Assembled",
              "The periodic table sorted by where each element's name comes from, with each name taken apart.", body)
    print(f"elements.html: 118 names; {n['d']} describe, {n['o']} older words, {n['p']} places, {n['n']} people, {n['m']} gods, myths and the sky")


JS = """<script>(() => {
  const page = document.querySelector('.elx'), D = JSON.parse(page.querySelector('.el-data').textContent), card = page.querySelector('.el-card');
  const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]);
  const cells = [...page.querySelectorAll('.el')], keys = [...page.querySelectorAll('.el-key')];
  const kind = Object.fromEntries(keys.map(k => [k.dataset.k, k.textContent.replace(/\\s*\\d+$/, '').trim()]));
  let on = null;
  function show(z) {
    const e = D[z];
    cells.forEach(c => c.setAttribute('aria-pressed', c.dataset.z === String(z)));
    card.className = 'el-card el-' + e.k;
    card.innerHTML = '<div class="el-big"><small>' + z + '</small><b>' + e.s + '</b></div><div class="el-say"><h3>' + esc(e.n) + '</h3>'
      + (e.w ? '<p class="el-sum">' + esc(e.w) + ' &rarr; ' + esc(e.n) + '</p>' : '')
      + '<p>' + esc(e.o) + '</p>' + (e.y ? '<p>' + esc(e.y) + '</p>' : '')
      + e.f.map(f => '<p>' + (f[2] === '*' ? 'It ' : f[2] ? 'Its <i>' + esc(f[2]) + '</i> ' : 'Part of it ') + (f[4] ? 'perhaps goes' : 'goes') + ' back to the same root as <i>' + esc(f[3]).replace(' and ', '</i> and <i>') + '</i>: the <a href="' + f[0] + '">' + esc(f[1]) + ' family</a>.</p>').join('')
      + '<p class="el-kind">' + esc(kind[e.k]) + '</p></div>';
  }
  cells.forEach(c => c.addEventListener('click', () => show(+c.dataset.z)));
  keys.forEach(k => k.addEventListener('click', () => {
    on = on === k.dataset.k ? null : k.dataset.k;
    keys.forEach(x => x.setAttribute('aria-pressed', x.dataset.k === on));
    page.querySelector('.el-grid').dataset.only = on || '';
    cells.forEach(c => c.classList.toggle('el-dim', !!on && !c.classList.contains('el-' + on)));
  }));
  const grid = page.querySelector('.el-grid');
  grid.addEventListener('keydown', e => {                       // arrow keys walk the table
    const d = { ArrowRight: [0, 1], ArrowLeft: [0, -1], ArrowDown: [1, 0], ArrowUp: [-1, 0] }[e.key], c = e.target.closest('.el');
    if (!d || !c) return;
    const at = x => [+x.style.gridRow, +x.style.gridColumn], [r, k] = at(c);
    let best = null, gap = 99;
    cells.forEach(x => { const [r2, k2] = at(x); const along = d[0] ? (r2 - r) * d[0] : (k2 - k) * d[1], off = d[0] ? Math.abs(k2 - k) : Math.abs(r2 - r);
      if (along > 0 && off === 0 && along < gap) { gap = along; best = x; } });
    if (best) { e.preventDefault(); best.focus(); show(+best.dataset.z); }
  });
  const q = +new URLSearchParams(location.search).get('z'); if (D[q]) show(q);
})();</script>"""

# These styles are also in build/site.css
CSS = """
/* the elements (21 December 2026): the periodic table as a table of names */
.elx { --el-d: var(--modal); --el-o: #8a6d1f; --el-p: var(--subject); --el-n: var(--verb); --el-m: #7a4f9a; }
:root[data-theme="dark"] .elx { --el-o: #d1b25a; --el-m: #b995d6; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .elx { --el-o: #d1b25a; --el-m: #b995d6; } }
.el-d { --c: var(--el-d); } .el-o { --c: var(--el-o); } .el-p { --c: var(--el-p); } .el-n { --c: var(--el-n); } .el-m { --c: var(--el-m); }
.el-keys { display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 14px; }
.el-key { font: inherit; font-size: 0.9rem; display: inline-flex; align-items: center; gap: 8px; padding: 6px 12px; border: 1px solid var(--line); border-radius: 999px; background: none; color: var(--ink); cursor: pointer; }
.el-key i { width: 14px; height: 14px; border-radius: 4px; background: color-mix(in srgb, var(--c) 30%, var(--card)); border: 2px solid var(--c); }
.el-key span { color: var(--soft); }
.el-key[aria-pressed="true"] { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.el-key[aria-pressed="true"] span { color: inherit; }
.el-card { display: flex; gap: 18px; align-items: flex-start; min-height: 9.5rem; padding: 16px 18px; margin: 0 0 16px; background: var(--card); border: 1px solid var(--line); border-left: 6px solid var(--c, var(--line)); border-radius: 14px; }
.el-hint { color: var(--soft); margin: 0; }
.el-big { flex: 0 0 auto; display: grid; justify-items: center; align-content: center; width: 5.4rem; height: 5.4rem; border-radius: 12px; border: 2px solid var(--c); background: color-mix(in srgb, var(--c) 16%, var(--card)); }
.el-big small { color: var(--soft); } .el-big b { font-size: 2.2rem; line-height: 1; }
.el-say h3 { margin: 0 0 4px; font-size: 1.6rem; }
.el-say p { margin: 4px 0; max-width: 46rem; }
.el-say .el-sum { font-family: var(--body); font-size: 1.25rem; }
.el-say .el-kind { color: var(--soft); font-size: 0.9rem; }
.el-scroll { overflow-x: auto; padding-bottom: 6px; }
.el-grid { display: grid; grid-template-columns: repeat(18, minmax(40px, 1fr)); grid-template-rows: repeat(7, auto) 14px repeat(2, auto); gap: 4px; min-width: 790px; }
.el { font: inherit; display: grid; justify-items: center; padding: 4px 0 6px; border: 2px solid color-mix(in srgb, var(--c) 55%, var(--line)); border-radius: 8px; background: color-mix(in srgb, var(--c) 16%, var(--card)); color: var(--ink); cursor: pointer; line-height: 1.1; }
.el small { font-size: 0.66rem; color: var(--soft); } .el b { font-size: 1.05rem; }
.el:hover, .el:focus-visible { border-color: var(--c); }
.el[aria-pressed="true"] { background: var(--c); border-color: var(--c); color: var(--paper); }
.el[aria-pressed="true"] small { color: inherit; }
.el.el-dim { opacity: 0.22; }
.el-gap { display: grid; place-items: center; font-size: 0.62rem; color: var(--soft); border: 1px dashed var(--line); border-radius: 8px; }
.el-tbl td:nth-child(4) { white-space: nowrap; }
@media (max-width: 560px) { .el-card { flex-direction: column; gap: 10px; } .el-big { width: 4.2rem; height: 4.2rem; } .el-big b { font-size: 1.7rem; } }
"""
