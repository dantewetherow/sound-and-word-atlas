"""Roots: what they are, and why they are on the family pages (22 December 2026).

Dante, 22 December 2026: "we need a way to kind of guide users into the whole thing ... some kind of introduction about
why pi roots, what they are. But if there's any way to make those friendlier, maybe by minimizing the pi rootness of
them and maximizing the what do they mean, what's the underlying meaning of them, and then we could highlight that as
kind of the organizing piece." He then ruled, on three questions: a family leads with its meaning and then its
spellings ("Gather: leg, lect, lig"), with the root lower down and cited; words where the meaning still shows come
before words that have moved away from it; and the roots are done first, before a guide to the whole site.

This file holds the names (NAMES: a meaning and up to three spellings for each family, ours, taken from the gloss each
family already cites) and writes why-roots.html. roots.py reads NAMES to set each family's name, title and label.
The sorting of words by how plainly the meaning shows is not built yet.

Read for this page: the guide to the Indo-European roots appendix of the American Heritage Dictionary
(ahdictionary.com/word/ieguide.html), through a fetched account of the page, for what the asterisk means and for the
remark that the appendix asserts and does not show its evidence. The examples are from the family pages, which cite
their own sources.
"""

# slug: (the meaning, the spellings a teacher will look for). The meaning is the family's cited gloss, shortened.
NAMES = {
    "leg": ("Gather", "leg, lect, lig"), "hap": ("Luck", "hap"), "deuk": ("Lead", "duce, duct"), "sem": ("One, same", "sim, same, some"),
    "med": ("Measure", "mod, med"), "leuk": ("Light", "light, lumin, luc"), "per": ("Try, risk", "peri, pert, peril"), "sign": ("Mark", "sign"),
    "steg": ("Cover", "tect, deck, thatch"), "form": ("Shape", "form"), "aug": ("Increase", "author, aug, auct"), "skribh": ("Cut", "scribe, script"),
    "spek": ("Look, observe", "spec, spect, scope"), "ghend": ("Seize, take", "hend, prise, get"), "gno": ("Know", "know, cogn, not"),
    "skei": ("Cut, split", "sci, shed"), "ar": ("Fit together", "art, arm, harmon"), "hope": ("Trust, wish", "hope"), "code": ("Laws, signs", "code"),
    "sta": ("Stand", "stand, stat, sist"), "gene": ("Give birth", "gen, nat, kin"), "port": ("Lead, pass over", "port, fare"),
    "sker": ("Cut", "share, sharp, short"), "reg": ("Straight line, rule", "right, rect, reg"), "to": ("That", "th"), "kwo": ("Who, what", "wh, qu"),
    "oino": ("One", "one, an, uni"), "magh": ("Be able", "may, might, mag"), "werg": ("Do", "work, erg, organ"), "ne": ("Not", "no, un, non"),
    "human": ("Person", "hum"), "ster": ("Spread", "struct, stroy"), "weid": ("See", "vis, vid, wit"), "bher": ("Carry", "fer, bear, phor"),
    "dhe": ("Set, put", "do, fact, fic"), "men": ("Think", "mind, ment"), "tong": ("Think, feel", "think, thought, thank"),
    "dei": ("Shine", "di, journ, div"), "manu": ("Person", "man"), "bheu": ("Be, grow", "be, build, phys"), "bha": ("Speak", "fame, fab, phon"),
    "ei": ("Go", "it"), "kent": ("Prick", "centre, center, centr"), "akwa": ("Water", "aqua, aqu"), "plek": ("Plait", "ply, plic, plex"),
    "leubh": ("Care, love", "love, lieve"), "wel": ("Turn, roll", "volve, volut"), "plat": ("Spread", "place, plate, plat"),
    "pera": ("Produce, get", "pare, par, parent"), "part": ("Grant, share out", "part, portion"), "ger": ("Gather", "greg"), "kleu": ("Hook, peg", "clude, clus, close"),
    "ked": ("Go, yield", "cede, ceed, cess"), "krei": ("Sieve, tell apart", "cret, cern"), "rep": ("Snatch", "rap, rapt"), "repc": ("Creep", "reptil"),
    "wed": ("Water, wet", "water, wet, hydr"), "ghel": ("Shine", "gold, yellow, glass"), "newo": ("New", "new, nov"), "pleu": ("Flow", "flow, flood, float"), "penetr": ("Go into", "penetr"), "sawel": ("Sun", "sun, sol"),
    "gwere": ("Heavy", "grav"), "ak": ("Sharp", "edge, acid, acu"), "ker": ("Heat, fire", "hearth, carbon"), "arg": ("Shine, white", "argue"),
}

# the source of the root where the family does not rest on Watkins (as its page cites it)
ROOT_SRC = {"dei": "Pokorny, pp. 183&ndash;187", "manu": "Pokorny, p. 700"}


def write(OUT, door_page, X):
    body = """<section class="hero"><div class="wrap">
<p class="eyebrow">Parts &middot; for teachers</p>
<h1>Roots: what they are, and why they are on the family pages</h1>
<p class="lead">This page is for a teacher who opens a word family and meets a form such as <i>*leg-</i>. You do not need to learn these forms, and learners do not need to see them. What you teach is on the top of each family page: the meaning the words share (<i>gather</i>) and the spellings that carry it (<b>leg</b>, <b>lect</b>, <b>lig</b>).</p>
<p class="lead">The root is on the page for one reason. It is how we check that the words in a family are related, and it is where you can check us.</p>
</div></section>

<section class="about" aria-labelledby="wr-what"><div class="wrap prose">
<h2 id="wr-what">What a root is</h2>
<p><i>Collect</i>, <i>select</i>, <i>lesson</i> and <i>legend</i> all come from one Latin verb, <i>legere</i>, which meant to gather, to choose and to read (Watkins 2011, <i>leg-</i>). Greek had a verb very like it, <i>legein</i>, which gives English <i>logic</i> and <i>dialogue</i> (Watkins 2011, <i>leg-</i>). The two verbs match in sound and in meaning, and Watkins 2011 accounts for the match by deriving both from one older form, which he writes <i>leg-</i> and which is written here as <i>*leg-</i>. The <a href="roots/leg.html">family page</a> sets out each word.</p>
<p>That older language was never written down. Its forms are worked out by comparing the languages that came from it, and so each one is written with an asterisk. In the guide to the roots appendix of the <i>American Heritage Dictionary</i>, the asterisk is glossed with one word: &ldquo;unattested&rdquo; (<a href="https://ahdictionary.com/word/ieguide.html">American Heritage Dictionary, guide to the appendix</a>). A root is therefore a reasoned claim about a word nobody recorded. It is not a word that anyone can be shown to have said.</p>
</div></section>

<section class="about" aria-labelledby="wr-why"><div class="wrap prose">
<h2 id="wr-why">Why the families are checked against roots</h2>
<p>Spelling alone can mislead in two ways. Some words look alike and are not related. <i>Reptile</i> and <i>rapid</i> could both be filed under <i>rep</i>, yet <i>reptile</i> is from a Latin verb that meant to crawl and <i>rapid</i> is from one that meant to seize, so they have a <a href="roots/repc.html">family</a> <a href="roots/rep.html">each</a> (Merriam-Webster, <i>reptile</i> and <i>rapid</i>; Watkins 1985). Other words look nothing alike and are related: <i>water</i> and <i>hydrant</i> are in <a href="roots/wed.html">one family</a>, because Old English <i>w&aelig;ter</i> and Greek <i>hud&omacr;r</i> go back to one root (Watkins 2011, <i>wed-</i>).</p>
<p>A published root gives us a test that does not depend on our own eye. A word goes into a family when a source we name puts it there, and when the source calls a link uncertain, the page states that and sets the word apart. The appendix we use most states its conclusions and does not set out the evidence for them (its guide states this, and points to a larger dictionary for the evidence). So a family page can tell you what the source says. It cannot prove the source right.</p>
</div></section>

<section class="about" aria-labelledby="wr-page"><div class="wrap prose">
<h2 id="wr-page">What a family page puts first</h2>
<p>Each family now opens with its meaning and then its spellings, for example <b>Gather: leg, lect, lig</b>. The meaning is the one the source gives for the root, shortened by us. The spellings are the ones a teacher will look for in English words. The root follows in a smaller line with its source, and the same name is used in search results, in the trail of links under the header and on the <a href="derivations.html">Word families</a> page.</p>
<p>Two families can share a meaning. There are three that mean <i>cut</i> and three that mean <i>shine</i>, and the spellings tell them apart: <b>Cut: scribe, script</b> and <b>Cut: share, sharp, short</b>.</p>
</div></section>

<section class="about" aria-labelledby="wr-far"><div class="wrap prose">
<h2 id="wr-far">How far the meaning carries</h2>
<p>The meaning at the top of a page is the root&rsquo;s meaning. It is not the meaning of every word below it. In some words it still shows: to <i>collect</i> is to gather together. In others it has moved. A <i>lesson</i> was a reading, and reading was one of the senses of the Latin verb. <i>Science</i> is in a family headed <i>cut, split</i>, because the Latin verb for knowing is traced to an older sense of separating one thing from another (Watkins 2011, as cited on the <a href="roots/skei.html">family page</a>). Nobody should tell a learner that science means cutting.</p>
<p>Every word on a family page has its own short meaning beside it, and that line is the one to teach from. We have not yet sorted the words so that those where the meaning still shows come first. That is the next piece of work on these pages.</p>
</div></section>

<section class="about" aria-labelledby="wr-use"><div class="wrap prose">
<h2 id="wr-use">What to do with a root in a lesson</h2>
<p>Teach the spelling and the meaning, and build words from them with word sums. Leave the asterisk form out. If a learner asks where <b>lect</b> comes from, the answer on the family page is enough: it is a form of the Latin verb for gathering and reading (Watkins 2011, <i>leg-</i>). Say that the words are related, and do not say that one word turned into another: <i>collect</i> did not become <i>lesson</i>. Where a page marks a link as uncertain, treat it as uncertain in class as well.</p>
</div></section>

<section class="about" id="sources" aria-labelledby="wr-src"><div class="wrap prose">
<h2 id="wr-src">Sources</h2>
<p class="sub">We read the guide below through a fetched account of the page, not in the printed book. The examples are from the family pages, which cite their own sources.</p>
<ul class="credits">
<li><a href="https://ahdictionary.com/word/ieguide.html">Guide to the Indo-European roots appendix</a>, <i>The American Heritage Dictionary of the English Language</i>: the asterisk, and the remark that the appendix asserts and does not show its evidence.</li>
<li>Calvert Watkins, <i>The American Heritage Dictionary of Indo-European Roots</i>, 3rd ed. (Houghton Mifflin Harcourt, 2011): the roots themselves, cited entry by entry on each family page.</li>
</ul>
</div></section>"""
    door_page("why-roots", "Roots: what they are, and why they are on the family pages · Sounds and Words, Assembled",
              "For teachers: what a root with an asterisk is, why the word families are checked against roots, and why nobody needs to learn them.",
              body)
