"""Outliers (3 December 2026, Dante): a place to collect spellings that have no step yet, until they find a home.

Each row is a spelling, its common words and a first guess at where it could go: a step, a collection, or the by-heart
list. The rows came from running the 6,000 commonest words (wordfreq) through the rule marker and the coverage rules, and
keeping the small sets that no step teaches. To add a row, add a tuple to ROWS. Words the site has marked are drawn; the
rest are set plain. Nothing here is cited yet: the rows are our own sorting, and the page says so."""
import html

ROWS = [   # (id, the spelling, the words, a first guess at a home)
    ("ea", "<i>ea</i> for long a", ["great", "break", "steak"], "With a team&rsquo;s second sound (step 20), as a third sound for <i>ea</i>."),
    ("oo", "<i>oo</i> for the u of <i>up</i>", ["blood", "flood"], "With more teams with a second sound (step 23)."),
    ("oe", "<i>oe</i> for the vowel of <i>moon</i>", ["shoe", "canoe"], "With the long u sound (step 19)."),
    ("ey", "<i>ey</i> for long e at the end", ["key", "money", "monkey", "hockey", "valley"], "With teams for the long vowels (step 18), beside <i>they</i>."),
    ("ei", "<i>ie</i> and <i>ei</i> with other sounds", ["view", "weird", "height", "friend"], "By heart, or a collection on <i>ie</i> and <i>ei</i>."),
    ("re", "<i>-re</i> for the sound of <i>her</i>", ["centre", "metre", "litre", "theatre"], "Beside <i>-ure</i> (step 42). These are the Canadian and British spellings."),
    ("our", "<i>-our</i> for the sound of <i>her</i>", ["colour", "honour", "favourite"], "With more r-controlled units (step 26). These are the Canadian and British spellings."),
    ("eau", "<i>eau</i>", ["beauty", "beautiful"], "With spellings from French, a collection."),
    ("s", "<i>s</i> for /sh/ at the start", ["sugar"], "Beside <i>sure</i> (step 42). The u of <i>sugar</i> is its vowel, so <i>su</i> takes no bond bar here."),
    ("x", "<i>x</i> for /gz/", ["exact", "exam", "example"], "No home yet."),
    ("au", "<i>au</i> for short a", ["laugh", "aunt"], "By heart. Step 25 has the <i>gh</i> of <i>laugh</i>."),
    ("ew", "<i>ew</i> for long o", ["sew"], "By heart."),
    ("eo", "<i>eo</i> and <i>eye</i>", ["people", "eye"], "By heart."),
    ("one", "One of a kind", ["iron", "colonel", "busy", "pretty", "women"], "By heart. <i>Busy</i>, <i>pretty</i> and <i>women</i> are on the words with a heart page."),
]


def write(OUT, door_page, X):
    svg_of, LW = X["svg_of"], X["LW"]

    def fig(w):
        pic = svg_of(w, 40, label=f"{w}, marked") if w in LW.W else f'<span class="plain" style="font-size:40px">{html.escape(w)}</span>'
        return f'<figure class="word">{pic}</figure>'

    rows = "".join(f'<section class="about" id="o-{i}"><div class="wrap"><h2>{name}</h2><div class="words rrow">{"".join(fig(w) for w in ws)}</div>'
                   f'<p class="sub t-only">Where it could go: {home}</p></div></section>' for i, name, ws, home in ROWS)
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explorations.html">Collections</a></p>
<h1>Outliers</h1>
<p class="lead">Spellings that have no step yet. They are kept here until they find a home: a step, a collection, or the list of words learned by heart.</p>
<p class="sub t-only">The sets came from sorting the 6,000 commonest English words by the spellings the steps teach, and keeping the small sets that were left over. The sorting and the guesses at a home are ours, and none of it is checked against Carney yet. Words in plain type have not been marked.</p>
</div></section>
{rows}"""
    door_page("outliers", "Outliers · Sounds and Words, Assembled", "Spellings that have no step yet, kept in one place until they find a home.", body)
    return [w for _, _, ws, _ in ROWS for w in ws]
