"""The art and science of legomorphics (30 November 2026): art-and-science.html, under Roots and their sources.

Dante asked for a page on the art and science of legomorphics, with the two families' word sums or matrices. Art is
from *ar-, to fit together; science is from *skei-, to cut, to split, through Latin scire, to know, which Watkins 1985
traces to "to separate one thing from another", "discern". The link from those meanings to what a word sum does is
our reading, and the page says so."""
import html


def write(OUT, door_page, X):
    import matrix, roots
    byslug = {r["slug"]: r for r in roots.ROOTS}
    svg_of = X["svg_of"]

    def sums(slug, key):
        R = byslug[slug]
        return [(w, p) for c, w, p, m, b in roots.cluster_words(R) if c["key"] == key and p]

    def fig(w, cap):
        return f'<figure class="word">{svg_of(w, 46, label=f"{w}, marked")}<figcaption>{cap}</figcaption></figure>'

    def ws(parts, word):
        return f'<p class="lead">{" + ".join(html.escape(p) for p in parts)} &rarr; <i>{html.escape(word)}</i></p>'

    sci = sums("skei", "sci")
    art = sums("ar", "art")
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="derivations.html">Roots and their sources</a> &middot; The art and science of legomorphics</p>
<h1>The art and science of legomorphics</h1>
<p class="lead">Legomorphics takes a word apart and puts it back together. The two words for that, art and science, come from two old roots. <i>Art</i> is from *ar-, to fit together. <i>Science</i> is from *skei-, to cut, to split (Watkins 1985).</p>
<p class="sub t-only">The roots and their meanings are from Watkins 1985. The link from those meanings to word sums is our reading.</p>
</div></section>

<section class="about" id="science"><div class="wrap">
<h2>Science: cutting a word at its seams</h2>
<p>Latin <i>sc&imacr;re</i> means to know. Watkins (1985) traces it to an older sense: to separate one thing from another, to discern. English has <i>science</i>, <i>conscience</i> and <i>conscious</i> from it.</p>
<p>A word sum separates a word into its parts. The marks separate its letters into units, each spelling one sound.</p>
<div class="words rrow">{fig("science", "sci + ence")}{fig("conscious", "con + sci + ous")}{fig("conscience", "con + sci + ence")}</div>
<p class="sub">In <i>science</i>, s and c spell /s/. In <i>conscious</i>, s, c and i spell /sh/. The part is sci in both. More on <a href="roots/skei.html">the *skei- page</a>.</p>
{matrix.build("sci", sci, label="sci", up="")}
</div></section>

<section class="about" id="art"><div class="wrap">
<h2>Art: fitting the parts together</h2>
<p>Latin <i>ars</i>, stem <i>art-</i>, means art, skill, craft. Watkins (1985) puts it under *ar-, to fit together, with <i>arm</i>, <i>harmony</i> and <i>article</i>.</p>
<p>Building a word fits parts together at their seams. Some joins change a letter: the e drops, y turns to i, a consonant doubles.</p>
<div class="words rrow">{fig("artist", "art + ist")}{fig("artistic", "art + ist + ic")}{fig("harmony", "harmon + y")}</div>
<p class="sub">Each suffix fits onto the one before it. More on <a href="roots/ar.html">the *ar- page</a>.</p>
{matrix.build("art", art, label="art", up="")}
</div></section>

<section class="about" id="both"><div class="wrap">
<h2>Both in one word sum</h2>
<p>A word sum shows both steps. The plus signs show where the word is cut. The arrow shows the parts fitted back together.</p>
{ws(["con", "sci", "ous"], "conscious")}{ws(["art", "ist", "ic"], "artistic")}
<p class="sub">The matrices above work the same way. Tap parts from left to right to build a word, or tap a word to see its parts.</p>
<p class="sub t-only srcnote">Sources: Watkins 1985, <i>skei-</i> and <i>ar-</i>. The reading of art as fitting and science as cutting, applied to word sums, is ours.</p>
</div></section>
{matrix.JS}"""
    door_page("art-and-science", "The art and science of legomorphics · Sounds and Words, Assembled",
              "Art from *ar-, to fit together, and science from *skei-, to cut: the sci and art families, their word sums and matrices.",
              body)
