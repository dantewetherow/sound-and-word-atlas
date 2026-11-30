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

CONTRASTS = [   # (left word, its caption, right word, its caption, the note)
    ("teacher", "teach + er", "making", "mak(e) + ing",
     "<i>Teach</i> is unchanged, so the swoop ends at the seam. <i>Make</i> lost its e, so the swoop ends one letter before the seam."),
    ("hoping", "hop(e) + ing", "hopping", "hop + p + ing",
     "<i>Hope</i> lost its e, so the swoop ends before the p. In <i>hopping</i> the p is doubled, and both letters are in the first syllable."),
    ("actor", "act + or", "action", "act + ion",
     "<i>Act</i> is unchanged in <i>actor</i>. In <i>action</i> the t and the i spell one sound, so the syllable ends before the t."),
    ("sign", "one syllable", "signal", "sign + al",
     "The g is silent in <i>sign</i> and pronounced in <i>signal</i>. The first syllable of <i>signal</i> ends after the g."),
    ("diner", "one n", "dinner", "two",
     "The vault in <i>diner</i> and the box in <i>dinner</i> mark the long and the short vowel. The swoops are not needed for this."),
    ("tiger", "ti | ger", "robin", "rob | in",
     "These words have no suffix. The division is open after a long vowel and closed after a short vowel."),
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
              "The rule this site uses for ending a syllable swoop when a word's syllables and morphemes do not line up, with examples and a summary of the research.",
              f"""<section class="about"><div class="wrap">
<h1>Where a syllable swoop ends</h1>
<p class="lead">A swoop is the curved line under each syllable of a marked word. A seam is the dotted line between two morphemes. This page gives the rule for words where a syllable and a morpheme end in different places. It also summarizes the research behind the rule.</p>
</div></section>

<section class="about" id="position"><div class="wrap">
<h2>The rule</h2>
<ol class="sy-points">
<li>Each syllable gets one swoop.</li>
<li>If a suffix is added and the base keeps its spelling and pronunciation, the swoop ends at the seam. Examples: teach | er, old | er, morph | ics.</li>
<li>If adding the suffix changes the spelling or pronunciation of the base, the swoop ends where the spoken syllable ends. Examples: ma | king, sig | nal, ac | tion.</li>
<li>A prefix or a compound is divided at its seam. Examples: pro | duct, week | end.</li>
<li>In a word with no affix, one consonant after a long vowel starts the next syllable: ti | ger. One consonant after a short stressed vowel ends the syllable: rob | in.</li>
</ol>
<p>The swoop does not indicate whether a vowel is short or long. The cup, bar, vault and box indicate that.</p>
<p>Under rule 2, a swoop and a seam end in different places only when the base has changed.</p>
<div class="group">{fig("legomorphics", "leg + o + morph + ic + s", 70)}</div>
</div></section>

<section class="about" id="contrasts"><div class="wrap">
<h2>Examples</h2>
<p class="sub">Tap a word to see it built one step at a time.</p>
<div class="sy-grid">{pairs}</div>
</div></section>

<section class="about" id="why"><div class="wrap">
<h2>Research</h2>
<h3>Phonetic analyses</h3>
<p>Phoneticians give different analyses of a single consonant between a stressed vowel and an unstressed vowel, such as the p of <i>happy</i>.</p>
<ul>
<li>Kahn ({src(KAHN, "1976")}, pp. 47&ndash;51) assigns it to both syllables in ordinary speech, and to the second syllable in slow speech.</li>
<li>Wells ({src(WELLS, "1990")}) assigns it to the more strongly stressed syllable. He also keeps a consonant in the same syllable as the rest of its morpheme.</li>
</ul>
<p>A comparison of two dictionaries found different syllable divisions in about 25% of entries (Marchand and others 2009, cited in {src(EDD1, "Eddington, Treiman and Elzinga 2013")}).</p>
<h3>A survey of speakers</h3>
<p>Eddington, Treiman and Elzinga ({src(EDD1, "part I")}, {src(EDD2, "part II")}) asked about 22 American speakers to divide each of 4,990 two-syllable words. Each word was shown in ordinary spelling. The choices were written in a rough phonetic spelling.</p>
<table class="sy-table"><thead><tr><th scope="col">Type of word</th><th scope="col">Most common division</th><th scope="col">Share of responses</th></tr></thead><tbody>
<tr><td>Long vowel, one consonant: <i>photon</i></td><td>pho | ton</td><td>82%</td></tr>
<tr><td>Short vowel, one consonant: <i>lemon</i></td><td>le | mon</td><td>64%</td></tr>
<tr><td>Suffix after one consonant: <i>washer</i></td><td>wa | sher</td><td>63%</td></tr>
<tr><td>Two consonants: <i>absent</i></td><td>ab | sent</td><td>79%</td></tr>
<tr><td>Prefix: <i>prewar</i></td><td>pre | war</td><td>95%</td></tr>
<tr><td>Compound: <i>without</i></td><td>with | out</td><td>74%</td></tr>
</tbody></table>
<p>Other results:</p>
<ul>
<li>For a suffix after two consonants, as in <i>parting</i>, 16% of responses kept the base whole (part | ing).</li>
<li>Of the words with one middle consonant, half were divided the same way by at least 80% of speakers.</li>
<li>The division depended on stress, the type of consonant, spelling, and the presence of a prefix or suffix.</li>
</ul>
<p>Treiman and Zukowski ({src(TZ, "1990")}) reported similar effects of stress and of short vowels.</p>
<h3>Division rules and vowel sounds</h3>
<p>Kearns ({src(KEARNS, "2020")}) tested two commonly taught division rules on 14,844 words from school texts.</p>
<table class="sy-table"><thead><tr><th scope="col">Rule</th><th scope="col">Correct in two-syllable words</th><th scope="col">Correct in longer words</th></tr></thead><tbody>
<tr><td>A vowel before two consonants is short: <i>rabbit</i></td><td>79%</td><td>63%</td></tr>
<tr><td>A vowel before one consonant is long: <i>mason</i></td><td>47%</td><td>19%</td></tr>
</tbody></table>
<p>Kearns recommends teaching these strategies in place of the rules:</p>
<ul>
<li>Every syllable has at least one vowel.</li>
<li>If one vowel sound does not produce a known word, try another.</li>
<li>Look for bases and affixes.</li>
</ul>
<p>He also reports that in 650 words ending in one consonant and <i>-ic</i>, the vowel before the consonant was short in 93%. Examples are <i>topic</i>, <i>magic</i> and <i>logic</i>.</p>
<h3>Spelling</h3>
<p>Kearns studied reading. We did not find a study that tests the same question for spelling. The following points are our inferences from his data.</p>
<ul>
<li>Counting syllables is useful for spelling, because each syllable needs a vowel letter.</li>
<li>The number of consonant letters after a vowel is useful. With unstressed vowels excluded, a vowel before two consonant letters was short in 94% of words. A vowel before one consonant letter was long in 53%.</li>
<li>The position of the syllable boundary does not change the spelling. <i>Dinner</i> has two n&rsquo;s whether the boundary is before them, between them or after them.</li>
</ul>
</div></section>

<section class="about" id="costs"><div class="wrap">
<h2>Limitations</h2>
<ul>
<li>Rule 2 differs from what most surveyed speakers did. They kept the base whole in 37% of responses for words like <i>washer</i>, and in 16% for words like <i>parting</i>. The rule keeps the base whole because the marking is meant to show how words are built.</li>
<li>The division rob | in in rule 5 differs from the majority response. For a short vowel and one consonant, 64% of responses put the consonant in the second syllable.</li>
<li>The survey did not allow a response that put the consonant in both syllables.</li>
<li>The survey used American speakers, most from one university, and two-syllable words. Rule 2 is applied here to longer words as well.</li>
<li>The points about spelling are inferences from a study of reading.</li>
</ul>
</div></section>

<section class="about" id="teach"><div class="wrap">
<h2>Classroom use</h2>
<ol class="sy-points">
<li>Learners say the word one syllable at a time and count the syllables.</li>
<li>They check that each syllable has a vowel letter.</li>
<li>They find the base and the affixes.</li>
<li>If a swoop ends at a seam, the base is spelled as it is when it stands alone.</li>
<li>If a swoop and a seam end in different places, they identify what changed: a dropped e, a doubled letter, or a changed sound.</li>
</ol>
<p class="sub">This is rule 18 in the marking rules. The build checks every marked word against it. The decision is recorded as B5 on <a href="calls.html">Marking calls</a>.</p>
</div></section>

<section class="about" id="sources"><div class="wrap">
<h2>Sources</h2>
<p class="sub">Read on 29 November 2026. Kahn was read in part. Treiman and Zukowski was read in abstract only.</p>
<ul class="src">{sources}</ul>
</div></section>""")
