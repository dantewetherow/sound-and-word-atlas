"""Syllables and seams: the site's position on where a syllable swoop ends (29 November 2026).

Dante asked whether the swoop under legomorphics should break mor | phics or morph | ics. The marking changed three times
that day while the question was worked through: Kahn (1976) and Wells (1990) on where a syllable ends; Treiman and
Zukowski (1990) and Eddington, Treiman and Elzinga (2013, parts I and II) on how speakers divide words; Kearns (2020)
on whether division patterns help a reader. He asked for the position written down, with contrasts. The rule itself is
rule 18 in mark_check.py, and breaks.py holds it as code."""
import html, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent

SOURCES = [
    ("David Eddington, Rebecca Treiman and Dirk Elzinga, &ldquo;Syllabification of American English: evidence from a large-scale experiment,&rdquo; part I, <i>Journal of Quantitative Linguistics</i> 20, 2013",
     "https://scholarsarchive.byu.edu/facpub/6563"),
    ("Eddington, Treiman and Elzinga, the same study, part II, 2013", "https://scholarsarchive.byu.edu/facpub/6562"),
    ("Devin Kearns, &ldquo;Does English have useful syllable division patterns?&rdquo; <i>Reading Research Quarterly</i> 55 (S1), 2020",
     "https://doi.org/10.1002/rrq.342"),
    ("Rebecca Treiman and Andrea Zukowski, &ldquo;Toward an understanding of English syllabification,&rdquo; <i>Journal of Memory and Language</i> 29, 1990",
     "https://profiles.wustl.edu/en/publications/toward-an-understanding-of-english-syllabification/"),
    ("John Wells, &ldquo;Syllabification and allophony,&rdquo; 1990", "https://www.phon.ucl.ac.uk/home/wells/syllabif"),
    ("Daniel Kahn, <i>Syllable-based Generalizations in English Phonology</i>, 1976", "https://dspace.mit.edu/handle/1721.1/16397"),
]
EDD1, EDD2, KEARNS, TZ, WELLS, KAHN = (u for _, u in SOURCES)

CONTRASTS = [   # (left word, its caption, right word, its caption, what the pair shows)
    ("teacher", "teach + er", "making", "mak(e) + ing",
     "The base <i>teach</i> is unchanged, so its swoop ends at the seam. <i>Make</i> lost its e, so the swoop ends one letter before the seam."),
    ("hoping", "hop(e) + ing", "hopping", "hop + p + ing",
     "<i>Hope</i> lost its e, so the swoop ends before the p. In <i>hopping</i> the p was doubled, and both are boxed with the first syllable."),
    ("actor", "act + or", "action", "act + ion",
     "<i>Act</i> is unchanged in <i>actor</i>. In <i>action</i> the t and the i together spell one sound, so a syllable can&rsquo;t end between them."),
    ("sign", "one syllable", "signal", "sign + al",
     "The g is silent in <i>sign</i> and pronounced in <i>signal</i>, so the first syllable of <i>signal</i> ends after the g."),
    ("diner", "one n", "dinner", "two",
     "These differ by one n. The vault and the box show which vowel is long, so the swoops don&rsquo;t need to."),
    ("tiger", "ti | ger", "robin", "rob | in",
     "Neither word has a suffix. We use the usual classroom division: open after a long vowel, closed after a short one."),
]


def write(door_page, X):
    LW = X["LW"]
    pool = dict(X["auto_codes"])
    for fn in ("more_codes.json", "family_codes.json"):
        pool.update(json.loads((HERE / "data" / fn).read_text(encoding="utf-8")))
    import gym
    pool.update(gym.codes())

    def fig(w, cap="", F=62):
        code = None if w in LW.W else pool[w]
        return (f'<figure class="word">{X["svg_of"](w, F, code=code, label=f"{w}, marked")}'
                + (f"<figcaption>{cap}</figcaption>" if cap else "") + "</figure>")
    src = lambda u, t: f'<a href="{u}">{t}</a>'
    pairs = "".join(f"""<div class="sy-pair"><h3><i>{a}</i> and <i>{b}</i></h3>
<div class="group">{fig(a, ca)}{fig(b, cb)}</div>
<p>{note}</p></div>""" for a, ca, b, cb, note in CONTRASTS)
    sources = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in SOURCES)
    door_page("syllables", "Where a syllable swoop ends · Sounds and Words, Assembled",
              "How this site decides where a syllable swoop ends when the syllables and the morphemes of a word don't line up, with examples and the research behind the decision.",
              f"""<section class="about"><div class="wrap">
<h1>Where a syllable swoop ends</h1>
<p class="lead">Each marked word shows its syllables with swoops and its morphemes with seams. Usually the two fall in the same places. This page explains what we do when they don&rsquo;t, and the research behind the decision.</p>
</div></section>

<section class="about" id="position"><div class="wrap">
<h2>The rule</h2>
<p>A swoop is drawn under each syllable, so a learner can say the word one syllable at a time and check that none is missing.</p>
<p>When a suffix is added and the base is spelled and pronounced as before, the swoop ends at the seam. <i>Teacher</i> is marked teach | er, <i>older</i> is old | er, and <i>legomorphics</i> is morph | ics. Many people would say tea | cher, but dividing it that way cuts through a word the learner already knows.</p>
<p>When adding the suffix changes the base, the swoop follows the pronunciation. <i>Making</i> is ma | king because the e of <i>make</i> was dropped. <i>Signal</i> is sig | nal because the g of <i>sign</i> is now pronounced. In these words the swoop and the seam are in different places, and that shows the learner where the change is.</p>
<p>The swoop isn&rsquo;t meant to show whether a vowel is short or long. The cup, bar, vault and box do that.</p>
<div class="group">{fig("legomorphics", "leg + o + morph + ic + s", 70)}</div>
</div></section>

<section class="about" id="contrasts"><div class="wrap">
<h2>Examples</h2>
<p class="sub">In each pair, one word has its swoop ending at the seam and the other doesn&rsquo;t. Tap a word to see it built a step at a time.</p>
<div class="sy-grid">{pairs}</div>
</div></section>

<section class="about" id="why"><div class="wrap">
<h2>Why the swoop doesn&rsquo;t always follow pronunciation</h2>
<h3>Phoneticians disagree about where syllables end</h3>
<p>Daniel Kahn&rsquo;s analysis puts a consonant that follows a stressed vowel, like the p of <i>happy</i>, in both syllables at once ({src(KAHN, "1976")}, pp. 47&ndash;51). John Wells puts it in the stressed syllable, and keeps each consonant in the same syllable as the rest of its morpheme ({src(WELLS, "1990")}).</p>
<p>Dictionaries disagree as well. A comparison of two of them found different divisions in about a quarter of the entries ({src(EDD1, "Eddington, Treiman and Elzinga 2013")}, citing Marchand).</p>
<h3>Speakers don&rsquo;t all divide words the same way</h3>
<p>Eddington, Treiman and Elzinga asked about 22 American speakers to divide each of 4,990 two-syllable words. Each word was shown in ordinary spelling, and the choices were written in a rough phonetic spelling. Among words with one consonant in the middle, only half were divided the same way by 80% of the speakers.</p>
<table class="sy-table"><thead><tr><th scope="col">Type of word</th><th scope="col">Most common division</th><th scope="col">Share of responses</th></tr></thead><tbody>
<tr><td>A long vowel, then one consonant: <i>photon</i></td><td>pho | ton</td><td>82%</td></tr>
<tr><td>A short vowel, then one consonant: <i>lemon</i></td><td>le | mon</td><td>64%</td></tr>
<tr><td>A suffix after one consonant: <i>washer</i></td><td>wa | sher</td><td>63%</td></tr>
<tr><td>Two consonants: <i>absent</i></td><td>ab | sent</td><td>79%</td></tr>
<tr><td>A suffix after two consonants: <i>parting</i></td><td>par | ting (part | ing was chosen 16% of the time)</td><td></td></tr>
<tr><td>A prefix: <i>prewar</i></td><td>pre | war</td><td>95%</td></tr>
<tr><td>A compound: <i>without</i></td><td>with | out</td><td>74%</td></tr>
</tbody></table>
<p>The answers depended on stress, the type of consonant, spelling, and whether the word had a prefix or suffix ({src(EDD1, "part I")}, {src(EDD2, "part II")}). Treiman and Zukowski had found similar effects of stress and of short vowels ({src(TZ, "1990")}).</p>
<h3>Syllable division rules are unreliable guides to vowel sounds</h3>
<p>Devin Kearns checked the two division rules that are taught most often against 14,844 words from school texts ({src(KEARNS, "2020")}). The first rule says that a vowel followed by two consonants is short, as in <i>rabbit</i>. It was right for 79% of two-syllable words and 63% of longer words.</p>
<p>The second rule says that a vowel followed by one consonant is long, as in <i>mason</i>. It was right for 47% of two-syllable words and 19% of longer ones.</p>
<p>Kearns suggests teaching three things in place of these rules. Every syllable has a vowel. If the first vowel sound doesn&rsquo;t make a word, try another. Look for bases and affixes.</p>
<h3>What this means for spelling</h3>
<p>Kearns studied reading, and we haven&rsquo;t found a study that asks the same question about spelling. What follows is our own reasoning from his figures.</p>
<p>Counting syllables helps a speller. Each syllable needs a vowel letter, and a learner who counts them is less likely to leave one out.</p>
<p>Doubling helps too. When Kearns set aside unstressed vowels, a vowel before two consonant letters was short in 94% of words. A vowel before one consonant letter was long in only 53%.</p>
<p>The exact place where a syllable ends doesn&rsquo;t affect what a speller writes. <i>Dinner</i> is spelled the same way whether the n is counted with the first syllable or the second.</p>
<p>A suffix can be a better guide than a syllable. In 650 words ending in a consonant and <i>-ic</i>, the vowel before was short in 93%, as in <i>topic</i>, <i>magic</i> and <i>logic</i> (Kearns).</p>
</div></section>

<section class="about" id="costs"><div class="wrap">
<h2>Drawbacks</h2>
<p>Most speakers in the survey divided these words differently from the way we mark them. About a third kept a base like <i>wash</i> whole before a suffix, and only 16% kept a base like <i>part</i> whole. We mark the base whole anyway, because the purpose of the marking is to show how words are built.</p>
<p>For words without a suffix, we write rob | in, although 64% of responses put the b in the second syllable. A short vowel did make speakers more likely to keep the consonant with it. The survey also gave them no way to put the consonant in both syllables.</p>
<p>The survey&rsquo;s participants were American, most were from one university, and every word had two syllables. Applying it to longer words is our extension.</p>
<p>Our conclusion about spelling comes from a study of reading, as noted above.</p>
</div></section>

<section class="about" id="teach"><div class="wrap">
<h2>In a lesson</h2>
<p>Have learners say the word a syllable at a time, count the syllables, and check that each has a vowel letter. Then have them find the parts.</p>
<p>If a swoop ends at a seam, the base is a word they already know how to read and spell. If a swoop and a seam are in different places, ask what changed when the suffix was added.</p>
<p>For short and long vowels, point to the marks, and to whether one consonant or two follows the vowel.</p>
<p class="sub">This is rule 18 in the marking rules. The build checks every marked word against it, and the decision is recorded as B5 on <a href="calls.html">Marking calls</a>.</p>
</div></section>

<section class="about" id="sources"><div class="wrap">
<h2>Sources</h2>
<p class="sub">Read on 29 November 2026. Kahn was read in part, and Treiman and Zukowski from its abstract.</p>
<ul class="src">{sources}</ul>
</div></section>""")
