"""The About page (the word legomorphic and what the notation does) and the Credits page (sources, copyright, the
idea of copywrite, and contact).

build_site.py calls write() with its page, header, footer and svg_of functions. The etymology follows the Online
Etymology Dictionary's entries for *leg- and morphology, opened on 6 November 2026. The marks are described as the site's
legend gives them. The copyright holder, the licence and the contact address are the author's choices of 6 November 2026.
The site is static, so contact is a mail link: the address is put together in the page, which keeps it out of the HTML
that address harvesters read.

The wordmark, λέγω · morphic, stands beside the etymology. logo.py draws it from the fonts into build/wordmark.svg (the
fonts are not in the repository), and this draws it into the page with the site's colours, as every marked word on the
site is drawn, so it follows the page between bright and night. As an image it took its colours from the device instead,
and showed black Greek on a black page where the two disagreed."""
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent

HOLDER = "Dante Wetherow, B.Ed., M.Ed."
LICENCE = ('<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">Creative Commons Attribution-NonCommercial-ShareAlike '
           '4.0 International licence</a> (CC BY-NC-SA 4.0)')
CONTACT = """<p class="contact"><a class="btn" id="contact" href="#contact-note">Email Dante Wetherow</a></p>
<p class="sub" id="contact-note">It opens a new message in your email app.<noscript> Write to dante.wetherow at sd23.bc.ca.</noscript></p>
<script>(() => { const a = document.getElementById('contact'); const u = ['dante', 'wetherow'].join('.'), d = ['sd23', 'bc', 'ca'].join('.');
  a.href = 'mailto:' + u + '@' + d + '?subject=' + encodeURIComponent('Sounds and Words, Assembled'); })();</script>"""

EXAMPLES = [("could", "A red bond bar under <i>oul</i>, the letters that spell its vowel sound."),
            ("like", "The silent <i>e</i> is in a cone. A vault from the <i>e</i> to the <i>i</i> marks the <i>i</i> long."),
            ("nice", "The same vault, and a nudge from the <i>e</i> to the <i>c</i> marks the <i>c</i> soft."),
            ("funny", "A box around <i>nn</i> marks the vault from the <i>y</i> as blocked, so the <i>u</i> is short.")]


SITE_COLOURS = {'class="k"': 'fill="var(--ink)"', 'class="r"': 'fill="var(--verb)"',
                'class="k st"': 'fill="none" stroke="var(--ink)"', 'class="r st"': 'fill="none" stroke="var(--verb)"',
                'class="b st"': 'fill="none" stroke="var(--modal)"', 'class="b seam"': 'fill="none" stroke="var(--modal)"',
                'class="q st"': 'fill="none" stroke="var(--soft)"'}


def in_site_colours(name):
    """A file logo.py drew, ready to draw into a page: its own colour rules out, the site's colours in, so it follows
    the page between bright and night."""
    s = re.sub(r"<style>.*?</style>\n?", "", (HERE / name).read_text(encoding="utf-8"), flags=re.S)
    for cls, paint in sorted(SITE_COLOURS.items(), key=lambda kv: -len(kv[0])):    # the two-class names first
        s = s.replace(cls, paint)
    assert "class=" not in s, f"{name} has a class the page doesn't colour"
    return s


def wordmark():
    s = in_site_colours("wordmark.svg")
    s = s.replace('aria-label="Legomorphic Notation: λέγω, morphic. Language, form, meaning"',
                  'aria-label="The wordmark: λέγω · morphic, over the words language, form, meaning"')
    return (f'<figure class="wordmark">{s}'
            f'<figcaption>λέγω, marked as the notation marks English. A circle goes under each sound, red for the vowels, and a '
            f'swoop under each syllable (λέ and γω). A seam falls where the stem λεγ- meets the ending -ω, &ldquo;I.&rdquo; The '
            f'seam falls inside a syllable, as it does in <i>making</i>.</figcaption></figure>')


def write(OUT, page, header, footer, svg_of, LW):
    import characters
    mark = wordmark()
    gno = characters.lifted(LW, "gno", label="Gno, the notation's mascot: gno with its letters lifted out", scale=1.2)
    import landing
    morph = landing.morph_block(LW)                       # the note-to-notation animation, from the home page (22 November 2026)
    examples ="".join(f'<figure class="ex">{svg_of(w, 56)}<figcaption>{cap}</figcaption></figure>' for w, cap in EXAMPLES)
    about = f"""{header(0)}
<main>
<section class="hero"><div class="wrap about-hero">
<div>
<p class="eyebrow">About</p>
<h1>Legomorphic Notation</h1>
<p class="lead">Legomorphic Notation is a set of marks and colours drawn on a word in its ordinary spelling. The marks show four things that a reader usually has to work out alone: how many sounds the word has, which letters spell each sound, where its parts join, and which letters change the sound of another letter.</p>
<p class="sub">This page is for teachers. It says where the name comes from, what each group of marks shows, and how the notation is meant to be used.</p>
</div>
<figure class="mascot-hero"><a href="definitions.html#def-legomorph">{gno}</a><figcaption>Gno, the notation&rsquo;s mascot: <i>gno</i> with its letters lifted out, gn under one black bar and o spelling its name. His bar is cut short, for a brow.</figcaption></figure>
</div></section>
{morph}

<section class="about" aria-labelledby="word-h"><div class="wrap prose">
<h2 id="word-h">The word</h2>
<p><i>Legomorphic</i> is built from two old words, a word for gathering and a word for shape.</p>
{mark}
<p><i>Lego</i> is the same word in Greek and in Latin. In both it means &ldquo;I gather.&rdquo; Greek <i>legō</i> (λέγω) also means to count and to say. Latin <i>legō</i> (<i>legere</i>) also means to choose and to read. The Greek verb therefore has to do with speaking and the Latin verb with reading, and the notation is about both. In both languages the <i>ō</i> is the ending for &ldquo;I&rdquo;: <i>leg-ō</i>, &ldquo;gather-I.&rdquo; Latin <i>veto</i>, &ldquo;I forbid,&rdquo; works the same way. So the notation puts a seam on each side of the <i>o</i>: <i>leg + o + morph + ic</i>.</p>
<p>Both verbs were used of things as well as of words. The Latin verb is used of a last breath caught in the mouth, of bones gathered after a cremation and of sails being furled, and it also meant to follow footprints and to read a name on a tomb. Every sense of both verbs is listed, each with the line of poetry it comes from, under <a href="roots/leg.html#lego-h">Leg&omacr; in Latin and in Greek</a> on the *leg- page.</p>
<p>English has both families. From the Greek come <i>lexicon</i>, <i>dialogue</i> and <i>logic</i>; from the Latin, <i>legible</i>, <i>lecture</i>, <i>collect</i> and <i>select</i>. Linguists trace them all to a Proto-Indo-European root, written *leg-, to collect or gather.</p>
<p><i>Morphē</i> (μορφή) is Greek for form or shape. It gives us <i>morpheme</i>, and <i>morphology</i>, the study of word forms, which joins the same two roots the other way round.</p>
<p>The name therefore means gathered forms. The notation marks the sounds a speaker says, the letters a reader reads, and the parts that both are built from.</p>
<p>The site is called <i>Sounds and Words, Assembled</i> because the notation shows how sounds are gathered into words and words into sentences, with the parts and the seams between them marked. <i>Assemble</i> is another root, <a href="roots/sem.html"><i>*sem-</i></a>, one or together: from Latin <i>ad</i>, to, and <i>simul</i>, together. From 12 to 18 November 2026 the site was <i>A Legend for English Words</i>, after the key on a map.</p>
<p>The dictionary entry for <i>legomorphic</i>, with <i>legomorph</i> and <i>legomorphics</i>, is on the <a href="definitions.html">Definitions</a> page.</p>
<p class="sub srcnote">Sources for this section: Watkins 2011, <i>leg-</i> and <i>sem-</i>1, and Watkins 1985, <i>merph-</i> (see <a href="credits.html">Credits</a>); Wiktionary, <a href="https://en.wiktionary.org/wiki/%CE%BB%CE%AD%CE%B3%CF%89">λέγω</a> and <a href="https://en.wiktionary.org/wiki/lego#Latin">lego</a>; Etymonline, <a href="https://www.etymonline.com/word/*leg-">*leg-</a>, <a href="https://www.etymonline.com/word/morphology">morphology</a> and <a href="https://www.etymonline.com/word/veto">veto</a>.</p>
</div></section>

<section class="about" aria-labelledby="joined-h"><div class="wrap prose">
<h2 id="joined-h">A word is several things at once</h2>
<p>A word is held together on several levels at the same time. It has its sounds, the phonemes. It has the letters that spell them, the graphemes. It has the parts that carry meaning, the morphemes. And it names an idea. Reading and spelling well means keeping all of them connected.</p>
<p>Linnea Ehri calls the process <i>orthographic mapping</i>. A reader connects a word&rsquo;s letters to the sounds they spell, and the spelling, the pronunciation and the meaning are stored in memory together. After that the word is read on sight, and spelled from memory. As readers grow, larger units join up the same way: syllables, and morphemes such as <i>-ing</i> and <i>-tion</i>.</p>
<p>The notation draws those connections on the word itself. A circle goes under each sound, a bar joins the letters that spell one sound, and a seam falls where two meaningful parts meet. <i>Legomorphics</i> is the name for that joining: the gathering (<i>leg&omacr;</i>) of forms (<i>morph&emacr;</i>).</p>
<p class="sub">Linnea Ehri, &ldquo;Orthographic Mapping in the Acquisition of Sight Word Reading, Spelling Memory, and Vocabulary Learning,&rdquo; <i>Scientific Studies of Reading</i> 18, no. 1 (2014): 5&ndash;21. More sources are on <a href="credits.html">Credits</a>.</p>
</div></section>

<section class="about" aria-labelledby="shows-h"><div class="wrap prose">
<h2 id="shows-h">What it shows</h2>
<p>Inside a word the notation marks three kinds of unit: the phonemes, which are the sounds; the graphemes, which are the letters that spell each sound; and the morphemes, which are the parts that carry meaning. In a sentence it names the job of each word in the order the words are said. Between them these cover four systems of the language: spelling, sound, word structure and sentence structure.</p>
<p>In a word, vowel letters are red, even inside a unit (the <i>u</i> of <i>buy</i>), consonant letters black, and <i>sh</i>, <i>th</i> and <i>ch</i> green. The marks fall into four groups.</p>
<ul class="marks-list">
<li>For sounds: a sound circle under each sound, and a bond bar under letters that work as one unit. A cup or a bar over a vowel marks it short or long. A red bar goes under a vowel and its <i>r</i>.</li>
<li>For parts: a syllable swoop under each syllable, and a morpheme seam between meaningful parts.</li>
<li>For weak and borrowed vowels: a small &#601; over a vowel said weakly (the <i>a</i> of <i>about</i>, the <i>ou</i> of <i>famous</i>). The sound a vowel borrows is written small over it. For example: <i>oo</i> over the <i>o</i> of <i>do</i>, <i>&#650;</i> over the <i>u</i> of <i>put</i>, <i>u</i> over the <i>o</i> of <i>come</i>, <i>ee</i> over the <i>y</i> of <i>happy</i>. Words with a weak and a strong form, <i>the</i>, <i>a</i> and <i>to</i>, are shown both ways on the word walk.</li>
<li>For letters that change other letters&rsquo; sounds: the vowel vault, an arc from the letter that makes a vowel long back to that vowel. The sender can be a silent <i>e</i>, as in <i>make</i> and in the <i>-le</i> of <i>table</i>. It can also be a <i>y</i> (<i>pony</i>), a vowel that takes a dropped <i>e</i>&rsquo;s place (<i>making</i>), or an <i>i</i> before another vowel (<i>experience</i>). A long vowel that no letter causes, as in <i>over</i> and <i>tiger</i>, has its long mark and no vault. Word sums follow structured word inquiry, after Melvyn Ramsden and Pete Bowers. A sum holds when its words share meaning and history. So the vault in <i>modal</i> comes from <i>mode</i>, its family&rsquo;s word, though <i>modal</i> itself was borrowed whole from Latin. The block box goes around a pair or cluster of consonants that stops the vault (<i>hopping</i>, <i>bubble</i>). There, the blocked vault ends in a red X. The cone of silence around a silent <i>e</i>, and the nice-nudge from <i>e</i>, <i>i</i> or <i>y</i> to the <i>c</i> or <i>g</i> it softens.</li>
</ul>
<p>Contractions take a red apostrophe in place of the vowel they drop.</p>
<p>The marks show one way of saying each word, a common Canadian one. Where people say a word differently, the spelling and its parts stay the same, and the sounds change. Some say ex<b>PAIR</b>iment and some ex<b>PEER</b>iment; dictionaries list both. Before an <i>r</i> is where it happens most. Mark what the learner says, and keep the parts.</p>
<div class="examples">{examples}</div>
<p>In a sentence, the parts are named for their jobs: the actor, the operator, the action and the acted-on. The operator is the word that can move to the front to make a question. <a href="definitions.html#sentences">Definitions</a> has each of them, and <a href="notations.html#marks">Notations</a> has the legend, with a drawing of each mark.</p>
</div></section>

<section class="about" aria-labelledby="use-h"><div class="wrap prose">
<h2 id="use-h">How it&rsquo;s used</h2>
<p>It isn&rsquo;t a program. It&rsquo;s an exploration of ways to provide access, and an invitation to experiment with our methods and synthesize our understandings. It can sit beside any systematic phonics program, synthetic or analytic, and it aims to be systematic, analytic, synthetic, responsive, diagnostic and agnostic.</p>
<p>Its teaching cycle is the learning loop. Learners move among seeing, listening, speaking, reading and writing. A pass can run clean, then go back to the start, back to any earlier mode, or between any two. Each pass can swap a part: a sound, its articulation, an actor, an action, an operator, a preposition. The swap fits the learner&rsquo;s need, interest and skill in the moment.</p>
<p>The <a href="progressions.html">path</a> through English spelling on this site is its own scope and sequence. Its backbone is Edward Carney&rsquo;s <i>A Survey of English Spelling</i>, with his page references on every step.</p>
</div></section>

<section class="about" aria-labelledby="who-h"><div class="wrap prose">
<h2 id="who-h">Who made it</h2>
<p>Legomorphic Notation and this site are the work of {HOLDER} The writers it builds on are on the <a href="credits.html">Credits</a> page.</p>
{CONTACT}
<p class="signoff">I thought it through and though it was tough I was thorough.</p>
<p class="signoff-ipa" lang="en-fonipa" title="IPA, North American">/a&#618; &#712;&#952;&#593;t &#618;t &#712;&#952;&#633;u &#601;n &#712;&eth;o&#650; &#618;t w&#601;z &#712;t&#652;f a&#618; w&#601;z &#712;&#952;&#605;o&#650;/</p>
</div></section>
</main>
{footer(0)}"""
    (OUT / "about.html").write_text(page("About Legomorphic Notation · Sounds and Words, Assembled", about, 0,
                                         "What Legomorphic Notation is, where the word comes from, and how it's used."), encoding="utf-8")

    credits = f"""{header(0)}
<main>
<section class="hero"><div class="wrap">
<p class="eyebrow">Credits</p>
<h1>Credits and copyright</h1>
<p class="lead">Legomorphic Notation stands on other people&rsquo;s work. These are the writers it draws on, and the terms for using what&rsquo;s here.</p>
</div></section>

<section class="about" aria-labelledby="sp-h"><div class="wrap prose">
<h2 id="sp-h">Spelling and words</h2>
<ul class="credits">
<li><b>Edward Carney</b>, <i>A Survey of English Spelling</i> (Routledge, 1994). The backbone of the path, cited by page on every step.</li>
<li><b>Richard Venezky</b>, &ldquo;English Orthography: Its Graphical Structure and Its Relation to Sound,&rdquo; <i>Reading Research Quarterly</i> 2 (1967), and <i>The Structure of English Orthography</i> (Mouton, 1970). Spelling as a system, including the letters that mark how other letters are read, such as a silent <i>e</i>: the job the vault, the nudge and the cone show. His later book is <i>The American Way of Spelling</i> (Guilford, 1999).</li>
<li><b>Greg Brooks</b>, <i>Dictionary of the British English Spelling System</i> (Open Book Publishers, 2015), open access (<a href="https://doi.org/10.11647/OBP.0053">doi</a>). Every spelling of every sound, with its frequency and its exceptions. A doubled letter spells one sound, and <i>happy</i> is among his doubled p&rsquo;s, on the <a href="roots/hap.html">hap</a> page.</li>
<li><b>Noam Chomsky and Morris Halle</b>, <i>The Sound Pattern of English</i> (Harper &amp; Row, 1968). Their argument that English spelling keeps a word&rsquo;s parts the same when their sounds change, as in <i>sign</i> and <i>signature</i>, is the premise word sums rest on.</li>
<li><b>Carol Chomsky</b>, &ldquo;Reading, Writing, and Phonology,&rdquo; <i>Harvard Educational Review</i> 40, no. 2 (1970): 287&ndash;309 (<a href="https://doi.org/10.17763/haer.40.2.y7u0242x76w05624">doi</a>). She carried that morphophonemic view of spelling into teaching learners to read and write.</li>
<li><b>Romalda Spalding</b>, whose <i>The Writing Road to Reading</i> (1957) marks which of its sounds a letter is spelling with a small number over it. The site&rsquo;s borrowed-sound mark (<i>oo</i> over the <i>o</i> of <i>do</i>) follows her, writing the sound itself in place of the number.</li>
<li><b>Johann Andreas Schmeller</b>, who first used the letter &#601; for a weak vowel, in his work on Bavarian speech in the 1820s; it is now the International Phonetic Alphabet&rsquo;s schwa, and the site&rsquo;s mark for a vowel said weakly.</li>
<li><b>Melvyn Ramsden</b>, whose <a href="http://www.realspelling.com/">Real Spelling</a> gave us word sums and word matrices, the basis of the grade 3 word sum cards. His book is <i>Rescuing Spelling</i> (Southgate Publishers).</li>
<li><b>Word flows</b>: the arrow view of each family&rsquo;s matrix is Dante Wetherow&rsquo;s, inspired by Ramsden&rsquo;s word matrix and Bowers&rsquo;s structured word inquiry. <a href="art-and-science.html">How sums, flows and matrices work</a>.</li>
<li><b>Pete Bowers</b>, who brought word sums and matrices into classrooms as structured word inquiry. His book is <i>Teaching How the Written Word Works</i>. With John R. Kirby and S. H&eacute;l&egrave;ne Deacon he wrote &ldquo;The Effects of Morphological Instruction on Literacy Skills: A Systematic Review of the Literature,&rdquo; <i>Review of Educational Research</i> 80, no. 2 (2010) (<a href="https://doi.org/10.3102/0034654309359353">doi</a>), and with Jeffrey Bowers, &ldquo;Beyond Phonics: The Case for Teaching Children the Logic of the English Spelling System,&rdquo; <i>Educational Psychologist</i> 52, no. 2 (2017): 124&ndash;141 (<a href="https://doi.org/10.1080/00461520.2017.1288571">doi</a>).</li>
<li><b>Sue Scibetta Hegland</b>, <i><a href="https://shop.thereadingleague.org/products/beneath-the-surface-of-words-what-english-spelling-reveals-and-why-it-matters">Beneath the Surface of Words: What English Spelling Reveals and Why It Matters</a></i> (Learning About Spelling).</li>
<li><b>E. W. Dolch</b>, &ldquo;A Basic Sight Vocabulary,&rdquo; <i>The Elementary School Journal</i> 36, no. 6 (1936): 456&ndash;460. The Dolch cards and the <a href="word-lists.html">Word lists</a> page.</li>
<li><b>Edward Fry</b>, whose first 100 Instant Words hold the three words on the Early Literacy Profile (Central Okanagan) lists that aren&rsquo;t Dolch&rsquo;s: <i>each</i>, <i>other</i> and <i>people</i>.</li>
<li><b>Central Okanagan Public Schools</b>, <i>Early Literacy Profile (ELP) Assessment &amp; Instructional Guide</i> (2025), pp. 16&ndash;17, for the ELP word lists. The cards made from them aren&rsquo;t an SD23 publication.</li>
</ul>
</div></section>

<section class="about" id="histories" aria-labelledby="wh-h"><div class="wrap prose">
<h2 id="wh-h">Words and their histories</h2>
<ul class="credits">
<li><b>Douglas Harper</b>, <a href="https://www.etymonline.com/">Online Etymology Dictionary</a>. The histories behind the <a href="parts.html">Parts dictionary</a>: every word in a family links to its entry.</li>
<li><b>Michiel de Vaan</b>, <i>Etymological Dictionary of Latin and the other Italic Languages</i> (Leiden: Brill, 2008). Used for Latin <i>signum</i>, <i>hom&omacr;</i>, <i>h&umacr;m&amacr;nus</i> and <i>humus</i>, with page numbers on each family.</li>
<li><i>Oxford English Dictionary</i> (Oxford University Press, <a href="https://www.oed.com/">oed.com</a>). Each family&rsquo;s words were checked on 2 December 2026 against the free factsheet of their entries: how a word came into English, its source words and its earliest known use. Full entries were used for <i>human</i>, adj. Cited as OED.</li>
<li><b>Calvert Watkins</b>, <i>The American Heritage Dictionary of Indo-European Roots</i>, 3rd ed. (Houghton Mifflin Harcourt, 2011), also online as <a href="https://ahdictionary.com/word/indoeurop.html">Appendix I of the <i>American Heritage Dictionary</i></a>. The main source for the roots behind the word families: each root&rsquo;s meaning, its forms in Latin, Greek and Old English, and the English words it gives. Cited on the family pages as Watkins 2011, and checked entry by entry against the online appendix on 2 December 2026. It is also the source for the root shown in a word&rsquo;s pop-up and on the Word walk page: about 1,080 words on this site, matched to their roots on 2 December 2026 and checked by hand for words with more than one meaning. Each meaning there is shortened. A word links to its family page where this site has one, and otherwise to its entry in the <i>American Heritage Dictionary</i>.</li>
<li><b>Calvert Watkins</b>, ed., <i>The American Heritage Dictionary of Indo-European Roots</i> (Houghton Mifflin, 1985). The first edition, which the families were first checked against. Still cited as Watkins 1985 where the 2011 edition has nothing to check against: the entries <i>merph-</i> (form), <i>kormo-</i> (harm), <i>sme-</i> (small) and <i>stak-</i> (stay, now under <i>st&amacr;-</i>), and the root <i>leig-</i> for Old Norse <i>leika</i>, to play. Each was searched for in the 2011 print text on 2 December 2026 and is not there.</li>
<li><b>The Linguistics Research Center</b>, University of Texas at Austin, <a href="https://lrc.la.utexas.edu/lex">Indo-European Lexicon</a>, which follows <b>Julius Pokorny</b>, <i>Indogermanisches etymologisches W&ouml;rterbuch</i> (1959). The English, Latin and Greek words from each root, as on the <a href="roots/leg.html">*leg-</a> and <a href="roots/hap.html">hap</a> pages.</li>
<li><b>Wiktionary</b>, for the verb in both languages, <a href="https://en.wiktionary.org/wiki/%CE%BB%CE%AD%CE%B3%CF%89">Greek λέγω</a> and <a href="https://en.wiktionary.org/wiki/lego#Latin">Latin <i>legō</i></a>, and for the root, <a href="https://en.wiktionary.org/wiki/Reconstruction:Proto-Indo-European/le%C7%B5-">*leǵ-</a>.</li>
<li><b>P. G. W. Glare</b>, ed., <i>Oxford Latin Dictionary</i> (Clarendon Press, 1968&ndash;1982), <i>leg&omacr;</i>&sup2;, p. 1014: the nine senses behind <a href="roots/leg.html#lego-h">Leg&omacr; in Latin and in Greek</a>.</li>
<li><b>Ferdinand de Saussure</b>, <i>Course in General Linguistics</i> (1916), for <a href="definitions.html#def-synchronic">synchronic</a> and <a href="definitions.html#def-diachronic">diachronic</a>.</li>
<li><b>Leonard Bloomfield</b>, <i>Language</i> (1933), for <a href="definitions.html#def-free">free</a> and <a href="definitions.html#def-bound">bound</a> forms.</li>
</ul>
</div></section>

<section class="about" id="sounds" aria-labelledby="ss-h"><div class="wrap prose">
<h2 id="ss-h">Sounds and syllables</h2>
<ul class="credits">
<li><b>Daniel Kahn</b>, <i>Syllable-Based Generalizations in English Phonology</i> (PhD diss., MIT, 1976), and <b>Elisabeth Selkirk</b>, &ldquo;The Syllable,&rdquo; in <i>The Structure of Phonological Representations</i>, Part II, ed. Harry van der Hulst and Norval Smith (Foris, 1982). Kahn put a consonant like the p of <i>happy</i> in both syllables; Selkirk put it in the first, as the swoops do. <b>Alice Turk</b> measured lip movements to test the two: &ldquo;Articulatory Phonetic Clues to Syllable Affiliation,&rdquo; in <i>Phonological Structure and Phonetic Form</i>, ed. Patricia Keating (Cambridge University Press, 1994), 107&ndash;135 (<a href="https://www.cambridge.org/core/books/phonological-structure-and-phonetic-form/articulatory-phonetic-clues-to-syllable-affiliation-gestural-characteristics-of-bilabial-stops/55D545433F8A1184F9992C1E25902D68">publisher</a>).</li>
<li><b>Catherine Anderson</b> and colleagues, <i>Essentials of Linguistics</i>, an open textbook: &ldquo;<a href="https://open.maricopa.edu/essentialsoflinguistics/chapter/3-5-aspirated-stops-in-english/">Aspirated Stops in English</a>,&rdquo; on the puff of breath after a p, t or k that starts a stressed syllable.</li>
<li><b>Sonia Ben Hedia</b>, <i>Gemination and Degemination in English Affixation</i> (Language Science Press, 2019), open access (<a href="https://langsci-press.org/catalog/book/221">publisher</a>). English has two of the same consonant sound in a row only across a join, as in <i>unnamed</i>.</li>
</ul>
</div></section>

<section class="about" aria-labelledby="sl-h"><div class="wrap prose">
<h2 id="sl-h">Reading and learning</h2>
<ul class="credits">
<li><b>Daniil Elkonin</b>. Sound circles go back to his boxes, where a learner pushes a counter into a box for each sound.</li>
<li><b>Linnea Ehri</b>, &ldquo;Orthographic Mapping in the Acquisition of Sight Word Reading, Spelling Memory, and Vocabulary Learning,&rdquo; <i>Scientific Studies of Reading</i> 18, no. 1 (2014): 5&ndash;21 (<a href="https://doi.org/10.1080/10888438.2013.819356">doi</a>). Her account of how readers bond a word&rsquo;s spelling to its sounds and meaning is why it helps to mark which letters spell which sound.</li>
<li><b>Norbert Wiener</b>, <i>Cybernetics: Or Control and Communication in the Animal and the Machine</i> (1948), for the idea of feedback the first session is built on.</li>
<li>The studies behind marking by hand are cited on <i>Using the operator cards</i>, in the <a href="presentations.html">Session 1 handouts</a>.</li>
</ul>
</div></section>

<section class="about" id="research" aria-labelledby="rs-h"><div class="wrap prose">
<h2 id="rs-h">Research on teaching the spelling system</h2>
<p>Studies that bear on whether teaching English spelling as a system helps learners read and spell, kept here so the site&rsquo;s claims can be checked against them. Bowers, Kirby and Deacon&rsquo;s review is under Pete Bowers, above.</p>
<ul class="credits">
<li><b>Kathleen Rastle, Clare Lally, Matthew H. Davis and J. S. H. Taylor</b>, &ldquo;The Dramatic Impact of Explicit Instruction on Learning to Read in a New Writing System,&rdquo; <i>Psychological Science</i> 32, no. 4 (2021) (<a href="https://doi.org/10.1177/0956797620968790">doi</a>). Adults learning an invented writing system read new words far better after a short lesson on how its spellings map to sounds and meanings than after reading alone.</li>
<li><b>Katharina Galuschka, Ruth G&ouml;rgen, Julia Kalmar, Stefan Haberstroh, Xenia Schmalz and Gerd Schulte-K&ouml;rne</b>, &ldquo;Effectiveness of Spelling Interventions for Learners with Dyslexia: A Meta-Analysis and Systematic Review,&rdquo; <i>Educational Psychologist</i> 55, no. 1 (2020): 1&ndash;20 (<a href="https://doi.org/10.1080/00461520.2019.1659794">doi</a>). We read the accepted manuscript. It covers 34 controlled trials with learners who had dyslexia or a spelling deficit, and pools 28 of them. Spelling teaching improved spelling (an effect of 0.68) and reading (0.42). Teaching phonics, teaching spelling rules and teaching morphology each improved spelling, by 0.68, 0.67 and 0.80, and the three did not differ reliably. Memorising the spellings of words showed no reliable effect, though only two studies tested it. Teaching a whole class showed the smallest effect (0.28, against 0.65 for a small group and 0.81 one to one), but that difference fell just short of the usual test. The authors found signs that studies with weak results had gone unpublished, and give 0.43 as an adjusted figure for reading and spelling together, against 0.58 unadjusted. Only six studies tested the learners blind. They did not find that phonics worked better than morphology for younger learners or weaker spellers, and they say more studies are needed to settle which should come first. The results hold for learners with dyslexia or a spelling deficit, tested mostly on dictated words.</li>
<li><b>Steve Graham and Tanya Santangelo</b>, &ldquo;Does Spelling Instruction Make Students Better Spellers, Readers, and Writers? A Meta-Analytic Review,&rdquo; <i>Reading and Writing</i> 27 (2014): 1703&ndash;1743 (<a href="https://acuresearchbank.acu.edu.au/item/8v7y9/does-spelling-instruction-make-students-better-spellers-readers-and-writers-a-meta-analytic-review">record</a>). Formal spelling teaching improved spelling, the gains lasted and carried into writing, and reading improved too.</li>
<li><b>V. Devonshire, P. Morris and M. Fluck</b>, &ldquo;Spelling and Reading Development: The Effect of Teaching Children Multiple Levels of Representation in Their Orthography,&rdquo; <i>Learning and Instruction</i> 25 (2013): 85&ndash;94 (<a href="https://researchportal.port.ac.uk/en/publications/spelling-and-reading-development-the-effect-of-teaching-children-/">record</a>). Five to seven year olds taught morphology, etymology and spelling rules read and spelled better than those taught phonics alone.</li>
<li><b>Danielle Colenbrander, Alexa von Hagen, Sascha Kohnen and colleagues</b>, &ldquo;The Effects of Morphological Instruction on Literacy Outcomes for Children in English-Speaking Countries: A Systematic Review and Meta-Analysis,&rdquo; <i>Educational Psychology Review</i> 36 (2024): 119 (<a href="https://doi.org/10.1007/s10648-024-09953-3">doi</a>). Across 28 studies, small effects on reading and spelling overall, with low certainty; larger effects on the words that were taught; some transfer to spelling untaught words, none to reading them.</li>
<li><b>Danielle Colenbrander, Lindsay Parsons, Jeffrey S. Bowers and Colin J. Davis</b>, &ldquo;Assessing the Effectiveness of Structured Word Inquiry for Students in Grades 3 and 5 with Reading and Spelling Difficulties: A Randomized Controlled Trial,&rdquo; <i>Reading Research Quarterly</i> 57, no. 1 (2022): 307&ndash;352 (<a href="https://doi.org/10.1002/rrq.399">doi</a>). Structured word inquiry didn&rsquo;t clearly beat an active comparison, apart from spelling untaught words in grade 3, and the teaching assistants found it harder to deliver.</li>
<li><b>Devin M. Kearns</b>, &ldquo;Does English Have Useful Syllable Division Patterns?&rdquo; <i>Reading Research Quarterly</i> 55, no. S1 (2020): S145&ndash;S160 (<a href="https://doi.org/10.1002/rrq.342">doi</a>). In 14,844 words from texts for grades 1 to 8, a vowel before two consonants was short in 78.8% of two-syllable words and 62.5% of longer ones (about 94% once weak vowels are set aside), while a vowel before one consonant was long in only 47.3% and 18.8%. Weak, unstressed vowels explain much of the gap. He concludes that dividing words by these rules costs more attention than it repays, and points to flexible trying of a vowel&rsquo;s sounds, morphology and practice instead. The data are about the words, not about learners.</li>
<li><b>Shayne B. Piasta, Carol McDonald Connor, Barry J. Fishman and Frederick J. Morrison</b>, &ldquo;Teachers&rsquo; Knowledge of Literacy Concepts, Classroom Practices, and Student Reading Growth,&rdquo; <i>Scientific Studies of Reading</i> 13, no. 3 (2009): 224&ndash;248. More time on explicit decoding went with bigger word-reading gains only when the teacher knew the content well.</li>
<li><b>Leonid Rozenblit and Frank Keil</b>, &ldquo;The Misunderstood Limits of Folk Science: An Illusion of Explanatory Depth,&rdquo; <i>Cognitive Science</i> 26, no. 5 (2002): 521&ndash;562. People believe they understand how things work in more detail than they do, until they try to explain them: a reason to test understanding on new words rather than trust the feeling of it.</li>
<li><b>Thomas R. Kratochwill and colleagues</b>, <i>Single-Case Designs Technical Documentation</i> (What Works Clearinghouse, 2010) (<a href="https://files.eric.ed.gov/fulltext/ED510743.pdf">ERIC</a>). Standards for evidence gathered with care from a few learners at a time.</li>
</ul>
<p class="uc">(Under construction: what these studies show for this notation isn&rsquo;t written up yet. Next: a page weighing them.)</p>
</div></section>

<section class="about" aria-labelledby="se-h"><div class="wrap prose">
<h2 id="se-h">Sentences</h2>
<ul class="credits">
<li><b>Randolph Quirk, Sidney Greenbaum, Geoffrey Leech and Jan Svartvik</b>, <i>A Comprehensive Grammar of the English Language</i> (Longman, 1985), for <i>operator</i>: their name for the first auxiliary, the word that carries the negative and moves to the front to make a question.</li>
<li><b>Zellig Harris</b>, &ldquo;Co-Occurrence and Transformation in Linguistic Structure,&rdquo; <i>Language</i> 33, no. 3 (1957): 283&ndash;340, and <b>Noam Chomsky</b>, <i>Syntactic Structures</i> (Mouton, 1957), for <i>kernel</i>: their name for a language&rsquo;s simplest sentences. The notation keeps the word for what&rsquo;s built first, and grows the rest from it.</li>
</ul>
</div></section>

<section class="about" aria-labelledby="ty-h"><div class="wrap prose">
<h2 id="ty-h">Type and hosting</h2>
<p>Fraunces and Lexend, with Gentium Plus in the deck and handouts, all under the SIL Open Font License. Since 8 November 2026 the site serves them itself, rather than loading them from Google Fonts. The site is hosted on GitHub Pages.</p>
</div></section>

<section class="about" id="copyright" aria-labelledby="cr-h"><div class="wrap prose">
<h2 id="cr-h">Copyright</h2>
<p>&copy; 2026 {HOLDER}</p>
<p>The pages, drawings, word cards, handouts and decks on this site are shared under the {LICENCE}. You may copy them, change them and pass them on, as long as you credit the source, don&rsquo;t sell them, and share what you make under the same terms.</p>
<p>The licence covers this site&rsquo;s own work. The works cited above, the ELP and Dolch word lists, and the fonts keep their own terms. Copyright protects the way something is expressed, not the idea or method behind it.</p>
</div></section>

<section class="about" id="copywrite" aria-labelledby="cw-h"><div class="wrap prose">
<h2 id="cw-h">Copywrite</h2>
<p>Learners come to language by copying it: the voices around them first, then letters and words, until the copies become something they can write for themselves. Every language user does the same, and so does anyone who builds on a language, whether in a lesson, a book or a notation like this.</p>
<p>Copyright guards a particular way of saying something. Copywrite is the older practice underneath it: taking what others have said and written, and writing it again in your own hand. This site is copywrite too, written in its own marks from what the people above worked out. The licence is meant to keep that open. Copy these cards, mark them, change them, and make them fit your learners.</p>
</div></section>

<section class="about" id="contact-us" aria-labelledby="ct-h"><div class="wrap prose">
<h2 id="ct-h">Contact</h2>
<p>Questions, corrections and suggestions are welcome.</p>
{CONTACT}
</div></section>
</main>
{footer(0)}"""
    (OUT / "credits.html").write_text(page("Credits and copyright · Sounds and Words, Assembled", credits, 0,
                                           "The writers Legomorphic Notation draws on, the site's copyright and licence, and how to get in touch."),
                                      encoding="utf-8")
    print("wrote about.html, credits.html")
