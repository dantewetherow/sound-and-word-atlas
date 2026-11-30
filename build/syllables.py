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

CONTRASTS = [   # (title, left word, its caption, right word, its caption, what the pair shows)
    ("Nothing changed, or an e dropped", "teacher", "teach + er: the base is whole", "making", "mak(e) + ing: the e dropped",
     "In <i>teacher</i> the swoop ends at the seam. In <i>making</i> it ends a letter sooner, and the gap marks the missing e."),
    ("Dropped, or doubled", "hoping", "hop(e) + ing", "hopping", "hop + p + ing",
     "In <i>hoping</i> the e dropped, and the swoop ends before the p. In <i>hopping</i> the p doubled, and the box holds both."),
    ("One sound across the seam", "actor", "act + or: the base is whole", "action", "act + ion: t and i spell one sound",
     "The seam of <i>action</i> runs through the green bar. No beat can end there, so the swoop ends before it."),
    ("A letter that starts to sound", "sign", "one beat, a silent g", "signal", "sign + al: the g is said",
     "The g moves into speech, and the swoop of <i>signal</i> ends after it. The seam still shows <i>sign</i>."),
    ("Where short and long are written", "diner", "one n, a vault", "dinner", "two, in a box",
     "The letters and their marks carry the vowel. Neither word needs its swoop to say which is which."),
    ("Inside one part", "tiger", "ti | ger", "robin", "rob | in",
     "With no seam, the swoop follows the old classroom pattern. It is a convention here, for the reasons given below."),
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
    pairs = "".join(f"""<div class="sy-pair"><h3>{t}</h3>
<div class="group">{fig(a, ca)}{fig(b, cb)}</div>
<p>{note}</p></div>""" for t, a, ca, b, cb, note in CONTRASTS)
    sources = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in SOURCES)
    door_page("syllables", "Syllables and seams · Sounds and Words, Assembled",
              "The site's position on where a syllable swoop ends: it counts beats, it keeps a base whole when a join changes nothing, and it parts from the seam only where something changed. With contrasts and the studies behind the choice.",
              f"""<section class="about"><div class="wrap">
<p class="eyebrow">A position</p>
<h1>Syllables and seams</h1>
<p class="lead">A marked word carries two kinds of boundary. The swoop shows a beat of speech, and the seam shows where two parts join. This page says where the site ends a swoop, and why.</p>
</div></section>

<section class="about" id="position"><div class="wrap">
<h2>The position</h2>
<ol class="sy-points">
<li><b>The swoop counts beats.</b> There is one for each vowel sound, so a word can be said in beats and none is dropped.</li>
<li><b>Its edge follows the part when the join changed nothing.</b> <i>Teach + er</i> is teach | er. The base stays whole, and the swoop and the seam agree.</li>
<li><b>Its edge follows the sound only where the join changed something.</b> A dropped e, a doubled letter or a shifted sound moves the swoop off the seam. So a gap between the two marks a change to learn.</li>
<li><b>Short and long live in the marks.</b> The cup, the bar, the vault and the box carry them. The swoop makes no claim about the vowel.</li>
</ol>
<div class="group">{fig("legomorphics", "leg + o + morph + ic + s", 70)}</div>
<p class="sub">The site&rsquo;s own name was the test. Said quickly it is mor | phics, and built it is morph + ics. By the second point the base stays whole: morph | ics.</p>
</div></section>

<section class="about" id="contrasts"><div class="wrap">
<h2>Contrasts</h2>
<p class="sub">Each pair sets a join that changes nothing beside one that changes something. Tap a word to walk it.</p>
<div class="sy-grid">{pairs}</div>
</div></section>

<section class="about" id="why"><div class="wrap">
<h2>Why the swoop doesn&rsquo;t follow sound everywhere</h2>
<h3>Nobody agrees where an English syllable ends</h3>
<p>Take the t of <i>photon</i>. One account starts a syllable with as many consonants as the language allows, but only in slow speech. In ordinary speech it puts a consonant after a stressed vowel in both syllables ({src(KAHN, "Kahn 1976")}, pp. 47&ndash;51).</p>
<p>Another puts the consonant with the more strongly stressed syllable, and keeps it with its own part ({src(WELLS, "Wells 1990")}). Two pronouncing dictionaries were found to divide about a quarter of their words differently ({src(EDD1, "Eddington, Treiman and Elzinga 2013")}, citing Marchand).</p>
<h3>Speakers divide words in more than one way</h3>
<p>Eddington, Treiman and Elzinga asked about 22 American speakers to divide each of 4,990 two-syllable words. The words were shown in writing, with the choices in a rough sound spelling. For words with one consonant in the middle, only half were divided the same way by 80% of the speakers.</p>
<table class="sy-table"><thead><tr><th scope="col">The word</th><th scope="col">What most speakers did</th><th scope="col">Share</th></tr></thead><tbody>
<tr><td>A long vowel, one consonant: <i>photon</i></td><td>pho | ton</td><td>82%</td></tr>
<tr><td>A short vowel, one consonant: <i>lemon</i></td><td>le | mon</td><td>64%</td></tr>
<tr><td>A suffix after one consonant: <i>washer</i></td><td>wa | sher</td><td>63%</td></tr>
<tr><td>Two consonants: <i>absent</i></td><td>ab | sent</td><td>79%</td></tr>
<tr><td>A suffix after two consonants: <i>parting</i></td><td>par | ting; part | ing drew 16%</td><td></td></tr>
<tr><td>A prefix: <i>prewar</i></td><td>pre | war</td><td>95%</td></tr>
<tr><td>A compound: <i>without</i></td><td>with | out</td><td>74%</td></tr>
</tbody></table>
<p>Stress, the kind of consonant, the spelling and the parts of the word all pulled on the answers. The authors conclude that speakers make syllables as word-like as they can ({src(EDD1, "part I")}, {src(EDD2, "part II")}). An earlier study found the same pulls from stress and from short vowels ({src(TZ, "Treiman and Zukowski 1990")}).</p>
<h3>Division patterns predict the vowel poorly</h3>
<p>Kearns tested the two patterns most often taught, on 14,844 words from school texts. Two consonants after a vowel are meant to signal a short vowel, as in <i>rabbit</i>. That held for 79% of two-syllable words and 63% of longer ones.</p>
<p>One consonant is meant to signal a long vowel, as in <i>mason</i>. That held for 47% of two-syllable words and 19% of longer ones ({src(KEARNS, "Kearns 2020")}). He recommends three things in place of the patterns: every syllable has a vowel, try the vowel&rsquo;s other sound, and look for bases and affixes.</p>
<h3>What a speller needs from a syllable</h3>
<p>Kearns studied reading. This part is the site&rsquo;s own reading of his figures, and no study here tests it.</p>
<ul>
<li><b>The count.</b> Every beat needs a vowel letter. Saying a word in beats is how a speller catches a dropped syllable.</li>
<li><b>The doubling.</b> Set long against short and leave the weak vowels out. Two consonant letters then mean a short vowel in 94% of Kearns&rsquo;s words. One consonant letter means a long vowel in 53%.</li>
<li><b>Not the edge.</b> Whether the n of <i>dinner</i> sits in the first syllable, the second or both changes nothing a speller writes.</li>
</ul>
<p>Parts do more. Among 650 words that end in one consonant and <i>-ic</i>, the vowel before is short in 93%: <i>topic</i>, <i>magic</i>, <i>logic</i> (Kearns). A division pattern can&rsquo;t predict that, and knowing the suffix can.</p>
</div></section>

<section class="about" id="costs"><div class="wrap">
<h2>What the choice costs</h2>
<ul>
<li><b>It isn&rsquo;t what most speakers report.</b> About a third kept a base like <i>wash</i> whole before a suffix, and 16% kept one like <i>part</i>. The site chooses the base because the page is for learning how words are built.</li>
<li><b>Inside one part it keeps a convention.</b> The site writes rob | in, and 64% of responses put that consonant in the second syllable. The short vowel does pull it back, from 82%. The survey had no way to answer &ldquo;both&rdquo;.</li>
<li><b>The survey is narrow.</b> Its speakers were American, most of them at one university, and every word had two syllables. Longer words here are an extension of it.</li>
<li><b>The claim about spelling is an inference.</b> It rests on a study of reading.</li>
</ul>
</div></section>

<section class="about" id="teach"><div class="wrap">
<h2>In teaching</h2>
<ul>
<li>Say the word in beats and count them. Check that each beat has a vowel letter.</li>
<li>Then find the parts. Where a swoop ends at a seam, the base is whole: read it and spell it as the word you know.</li>
<li>Where a swoop and a seam part, ask what changed. An e dropped, a letter doubled, or a sound shifted.</li>
<li>Read short and long from the marks, and from one consonant letter or two.</li>
</ul>
<p class="sub">The rule is number 18 in the site&rsquo;s marking rules, and the build tests it on every marked word. The ruling is recorded on <a href="calls.html">Marking calls</a> as B5.</p>
</div></section>

<section class="about" id="sources"><div class="wrap">
<h2>Sources</h2>
<p class="sub">Read on 29 November 2026. Kahn was read in part, and Treiman and Zukowski from its abstract.</p>
<ul class="src">{sources}</ul>
</div></section>""")
