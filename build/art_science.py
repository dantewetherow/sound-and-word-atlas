"""The art and science of legomorphics (30 November 2026): art-and-science.html, the introduction to parts, word sums,
families, word flows and matrices, linked from Start here on the home page and from every family's flow.

Dante asked for a page on the art and science of legomorphics, then for it to be the page visitors meet first for how
the matrices, families, parts and sums work. Art is from *ar-, to fit together; science is from *skei-, to cut, to split,
through Latin scire, to know, which Watkins 2011 (skei-) traces to "to separate one thing from another", "discern". The link from
those meanings to word sums is our reading, and the page says so.

Credits, as Dante set them: the word matrix is Melvyn Ramsden's (Real Spelling), brought into classrooms by Pete Bowers
(structured word inquiry); the word flow is Dante Wetherow's, inspired by them."""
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

    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="derivations.html">Word families</a> &middot; How sums, flows and matrices work</p>
<h1>The art and science of legomorphics</h1>
<p class="lead">Legomorphics takes a word apart and puts it back together. The two words for that come from two old roots. <i>Science</i> is from *skei-, to cut, to split. <i>Art</i> is from *ar-, to fit together (Watkins 2011).</p>
<p class="sub">This page shows the tools that do both: parts, word sums, families, and the word flows and matrices that hold a family.</p>
<nav class="ph-toc" aria-label="On this page"><a href="#parts">Parts</a><a href="#sums">Word sums</a><a href="#families">Families</a><a href="#flows">Word flows and matrices</a><a href="#back">Reading right to left</a><a href="#science">Science</a><a href="#art">Art</a></nav>
</div></section>

<section class="about" id="parts"><div class="wrap">
<h2>Parts</h2>
<p>Most long words are built from parts. A <b>base</b> carries the main meaning. A <b>prefix</b> comes before it, and a <b>suffix</b> after it. A word can have several of each.</p>
<p><i>Unconscious</i> has two prefixes, <i>un-</i> and <i>con-</i>, the base <i>sci</i>, and one suffix, <i>-ous</i>. Every part on the site, with the words that use it, is in <a href="parts.html">the dictionary of parts</a>.</p>
</div></section>

<section class="about" id="sums"><div class="wrap">
<h2>Word sums</h2>
<p>A word sum writes the parts with plus signs between them, and the word after an arrow. The plus signs show where the word is cut. The arrow shows the parts fitted back together.</p>
{ws(["con", "sci", "ous"], "conscious")}{ws(["art", "ist", "ic"], "artistic")}{ws(["e", "duc", "ate", "ion"], "education")}
<p>Some joins change a letter. In <i>education</i>, the e of <i>-ate</i> drops before <i>-ion</i>. The marks show what each change does to the sound. Word sums come from Melvyn Ramsden&rsquo;s Real Spelling, brought into classrooms by Pete Bowers as structured word inquiry.</p>
</div></section>

<section class="about" id="families"><div class="wrap">
<h2>Families</h2>
<p>A family is a set of words that share a root or a base. Each <a href="derivations.html">family page</a> shows where the words came from. It gives each spelling of the root with its words as word sums, and a word flow for each spelling. The history on each page names its sources.</p>
</div></section>

<section class="about" id="flows"><div class="wrap">
<h2>Word flows and matrices</h2>
<p>A word flow puts a family around its base. Prefixes are on the left, suffixes on the right. An arrow joins two parts only where they sit side by side in a word of the family. So every path along the arrows is one the family uses. Tap parts to build a word, or tap a word to light its path.</p>
<p>The flow saves learners time. In a box matrix, any prefix can be tried with any suffix. A learner can spend a while deciding whether something like <i>subpresciousific</i> is a word. The flow only offers paths that real words take.</p>
<p>The <b>Matrix</b> button shows the same words as a word matrix, in boxes. That is the better view for testing: build any path, then check whether it is a word. <b>Full screen</b> fills the board, with the marked word built above it as you tap.</p>
<p class="sub">The word matrix is Melvyn Ramsden&rsquo;s (Real Spelling), brought into classrooms by Pete Bowers. The word flow is Dante Wetherow&rsquo;s, inspired by their work.</p>
</div></section>

<section class="about" id="back"><div class="wrap">
<h2>Reading right to left</h2>
<p>The <b>Right to left</b> button turns the flow around, the way it would run in a script such as Arabic or Hebrew. It also reads the word back from its last part, which gives a literal gloss:</p>
<p class="lead">ion, the act of &larr; ate, make &larr; duc, lead &larr; e, out</p>
<p><i>Education</i> is the act of leading out. This works well when the suffixes were added last, as in <i>education</i> and <i>protection</i>.</p>
<p>It works less well when a prefix was added last. <i>Unconscious</i> is un + <i>conscious</i>, so the &lsquo;not&rsquo; applies to the whole word, though it comes last in the gloss. Treat the gloss as a starting point for the meaning, and check it against a dictionary.</p>
</div></section>

<section class="about" id="science"><div class="wrap">
<h2>Science: cutting a word at its seams</h2>
<p>Latin <i>sc&imacr;re</i> means to know. Watkins (2011, <i>skei-</i>) traces it to an older sense: to separate one thing from another, to discern. A word sum separates a word into its parts, and the marks separate its letters into units, each spelling one sound.</p>
<div class="words rrow">{fig("science", "sci + ence")}{fig("conscious", "con + sci + ous")}{fig("conscience", "con + sci + ence")}</div>
<p class="sub">In <i>science</i>, s and c spell /s/. In <i>conscious</i>, s, c and i spell /sh/. The part is sci in both. More on <a href="roots/skei.html">the *skei- page</a>.</p>
{matrix.build("sci", sums("skei", "sci"), label="sci", up="")}
</div></section>

<section class="about" id="art"><div class="wrap">
<h2>Art: fitting the parts together</h2>
<p>Latin <i>ars</i>, stem <i>art-</i>, means art, skill, craft. Watkins (2011) puts it under *ar-, to fit together, with <i>arm</i>, <i>harmony</i> and <i>article</i>. Building a word fits parts together at their seams.</p>
<div class="words rrow">{fig("artist", "art + ist")}{fig("artistic", "art + ist + ic")}{fig("harmony", "harmon + y")}</div>
<p class="sub">More on <a href="roots/ar.html">the *ar- page</a>.</p>
{matrix.build("art", sums("ar", "art"), label="art", up="")}
<p class="sub t-only srcnote">Sources: Watkins 2011, <i>skei-</i> and <i>ar-</i>. Applying art as fitting and science as cutting to word sums is our reading.</p>
</div></section>
{matrix.JS}"""
    door_page("art-and-science", "The art and science of legomorphics · Sounds and Words, Assembled",
              "How parts, word sums, families, word flows and matrices work, with science from a root meaning to cut and art from one meaning to fit together.",
              body)
