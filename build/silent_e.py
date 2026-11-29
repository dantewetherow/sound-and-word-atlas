"""Silent e (28 November 2026, revised 29 November): silent-e.html, an article for teachers and anyone curious, under For
teachers. Dante asked for a fairly full treatment of silent e, its history, its uses and misuses, with final v alongside it,
then for the four books he supplied to be put in dialogue with a summary analysis.

Built from the four books, checked page by page, and from open sources:
- D. G. Scragg, A History of English Spelling (Manchester University Press, 1974): Old English [f]/[v] one sound, pp. 13-14;
  u and v one letter until the 1600s, pp. 47, 81; Camden 1605 on silent e, p. 70; spelling varied to justify lines,
  pp. 71-72; lengthening dated to the eleventh century, final e's history, Mulcaster, and the letters that never end a
  word, pp. 79-80; stable by 1700, p. 81.
- Christopher Upward and George Davidson, The History of English Spelling (Wiley-Blackwell, 2011): Old English e endings,
  p. 39, and a endings, p. 34; f and v, five and twelve, the -ves plurals and OE wulfas, of and off, pp. 42-43; -le by
  analogy with French, p. 49; French final e and its jobs, pp. 112-14; -ve after u/v, p. 165; o for u beside m, n, u, v,
  p. 176; e silent in the 1300s and 1400s and a length marker, p. 178; u/v and why v doesn't double, pp. 189-90.
- Edward Carney, A Survey of English Spelling (Routledge, 1994): philological and functional approaches complementary,
  p. 3; copse, bottle, file as <i..e>, giraffe, Venezky's markers, pp. 42-43; e-marking rules #L1, #E2 (praise/prays,
  bath/bathe), #E3 (giraffe, cassette), pp. 129-30; deleting or keeping e before endings, pp. 130-31; the short word rule
  after Jespersen, Milton's mee, pp. 131-33; Table 21, e-marked spellings as a share of each vowel's spellings, p. 156;
  final v, Albrow's -ve as the doubled v, "not a particularly effective spelling", fave, Dave, serve, valve, pp. 230-31;
  rule E.2, final e an empty letter, 98 per cent in words and 89 in names, pp. 307-8.
- Greg Brooks, Dictionary of the British English Spelling System (Open Book Publishers, 2015, CC BY): defers history to
  Upward and Davidson and Crystal, p. 3; split digraphs, section 1.8, pp. 6-7; the tacit rule, the 1,000 and 700 counts,
  Dewey, few words where e does both jobs, the "unclear" plurals, section 3.7.7, pp. 79-81; dual-functioning e, section
  7.1, p. 245; Clymer's rules, section 11.1, pp. 447-48; his tightened rule and Table 11.3, section 11.4, pp. 452-54.
- Minkova (2015, VARIENG 16) and Schlueter (2009) for the dating of final schwa loss; Minkova and Lefkowitz (2020) for the
  lengthening (English Language and Linguistics 25.1, supplied by Dante): c. 1200-1400 and timeline fuzzy, first rhymes
  mid-1200s in the north, few texts 1066 to later 1100s, p. 157; high vowels rarely lengthened, lufu, sunu, gyfan, p. 158;
  words that lost the second syllable lengthened near-categorically, those that kept it (seven, gannet, planet) mostly
  didn't, pp. 159-60; lengthening as compensation for the lost schwa, pp. 167-68, 177; hope/hop, mate/mat and other
  pairs pre-1400, p. 177. Venezky (1967) on final u.
The two counts are the site's own, run 28 November 2026: one-syllable vowel-consonant-e words among the site's marked
words (CMU Pronouncing Dictionary vowels), and CMU words that end in a v sound."""

SOURCES = [
    ("D. G. Scragg, <i>A History of English Spelling</i>, Manchester University Press, 1974", None),
    ("Christopher Upward and George Davidson, <i>The History of English Spelling</i>, Wiley-Blackwell, 2011",
     "https://onlinelibrary.wiley.com/doi/book/10.1002/9781444342994"),
    ("Edward Carney, <i>A Survey of English Spelling</i>, Routledge, 1994", None),
    ("Greg Brooks, <i>Dictionary of the British English Spelling System</i>, Open Book Publishers, 2015",
     "https://books.openbookpublishers.com/10.11647/obp.0053.pdf"),
    ("Donka Minkova, &ldquo;A U-turn and its consequences for the history of final schwa in English,&rdquo; VARIENG 16, 2015",
     "https://varieng.helsinki.fi/series/volumes/16/minkova/"),
    ("Julia Schl&uuml;ter, &ldquo;Weak segments and syllable structure in Middle English,&rdquo; 2009",
     "https://fis.uni-bamberg.de/bitstreams/eee18d6e-7762-4620-8e7f-8fbb92944728/download"),
    ("Donka Minkova and Michael Lefkowitz, &ldquo;Middle English open syllable lengthening (MEOSL) or Middle English compensatory lengthening (MECL)?&rdquo; <i>English Language and Linguistics</i> 25, 2020",
     "https://doi.org/10.1017/S1360674319000522"),
    ("Richard Venezky, &ldquo;English orthography: its graphical structure and its relation to sound,&rdquo; <i>Reading Research Quarterly</i>, 1967",
     "https://www.wordworkskingston.com/WordWorks/Carol_Chomsky,_1970_files/Venezky%201967.pdf"),
    ("The CMU Pronouncing Dictionary", "http://www.speech.cs.cmu.edu/cgi-bin/cmudict"),
]

PAIRS = [("hop", "hope"), ("can", "cane"), ("bit", "bite")]
JOB_WORDS = ["lace", "page", "have", "blue", "little"]


def write(door_page, X):
    import json, pathlib
    here = pathlib.Path(__file__).resolve().parent
    LW = X["LW"]
    pool = dict(X["auto_codes"])
    for fn in ("more_codes.json", "family_codes.json"):
        pool.update(json.loads((here / "data" / fn).read_text(encoding="utf-8")))

    def fig(w, cap, F=44):
        if w not in LW.W and w not in pool: return ""
        code = None if w in LW.W else pool[w]
        return (f'<figure class="word">{X["svg_of"](w, F, code=code, label=f"{w}, marked")}'
                f'<figcaption><span class="sc-road">{cap}</span></figcaption></figure>')

    pairs = "".join(fig(a, "") + fig(b, "") for a, b in PAIRS)
    jobs = "".join(fig(w, c) for w, c in [("lace", "c says s"), ("page", "g says j"), ("have", "v not last"),
                                          ("blue", "u not last"), ("little", "the e of -le")])
    src = "".join(f'<li><a href="{u}">{t}</a></li>' if u else f"<li>{t}</li>" for t, u in SOURCES)
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explanations.html">For teachers</a> &middot; an article</p>
<h1>Silent e</h1>
<p class="lead">The e at the end of <i>name</i>, <i>have</i> and <i>blue</i> was once a sound. It stopped being said about six hundred years ago and took on new jobs.</p>
<p class="sub">This is its history, the jobs it does now, how far the classroom rule holds, and why an e always follows a final v. It draws on two histories of English spelling and two descriptions of it, and ends by setting the four side by side.</p>
<nav class="ph-toc" aria-label="Sections"><a href="#sound">It was a sound</a><a href="#signal">From sound to signal</a><a href="#jobs">Its jobs now</a><a href="#endings">Adding endings</a><a href="#rule">How far the rule holds</a><a href="#v">Final v</a><a href="#books">Four books</a><a href="#teach">For the classroom</a></nav>
</div></section>

<section class="about" id="sound"><div class="wrap prose">
<h2>It was a sound</h2>
<p>Many Old English words ended in vowels that were said: <i>nama</i> (name), <i>mona</i> (moon), <i>lufu</i> (love), <i>sife</i> (sieve). Over the Old English period these unstressed vowels drifted toward one weak vowel and were more and more often written e (Upward and Davidson, pp. 19, 34, 39).</p>
<p>That weak vowel was a schwa, the first sound of <i>about</i>. In Middle English it was still said, though less and less. Before a word starting with a vowel it was dropped early. Before a consonant it was mostly gone by the middle of the 1300s, and by about 1400 to 1450 it was silent everywhere (Schl&uuml;ter, after Minkova; Minkova 2015). Chaucer still sounds it when his metre needs a syllable.</p>
<p>Words from French brought a final e of their own. It was what was left of a Latin ending, as in <i>note</i> from Latin <i>nota</i>. It was already silent in Middle English, where <i>note</i> was also spelled <i>not</i>, <i>noot</i> and <i>noat</i> (Upward and Davidson, p. 112).</p>
</div></section>

<section class="about" id="signal"><div class="wrap prose">
<h2>From sound to signal</h2>
<p>As the final schwa faded, the vowel in front of it grew long. In <i>na-me</i>, the short a of the first syllable became a long one.</p>
<p>The older account puts the lengthening first, while the schwa was still said. Scragg dates it to the eleventh century (p. 80).</p>
<p>Minkova and Lefkowitz (2020) argue that the two changes were one. The vowel grew long to make up for the lost syllable (pp. 167&ndash;68, 177).</p>
<p>Their evidence is which words lengthened. Nearly all words like <i>name</i>, <i>meat</i> and <i>nose</i> lost the second syllable and lengthened (p. 159).</p>
<p>Words that kept a second syllable, like <i>seven</i>, <i>planet</i> and <i>gannet</i>, mostly kept the short vowel (pp. 159&ndash;60). The first sure signs are rhymes from the north in the mid-1200s (p. 157).</p>
<p>Either way, <i>name</i> ended up as one syllable with a long vowel, still spelled with an e. Readers came to connect the silent e with the long vowel before it (Scragg, p. 80; Upward and Davidson, p. 178).</p>
<p>Pairs like <i>hop</i> and <i>hope</i>, or <i>mat</i> and <i>mate</i>, were already different words in speech before 1400 (Minkova and Lefkowitz, p. 177).</p>
<p>Then the Great Vowel Shift moved the long vowels in the 1400s and 1500s (Upward and Davidson, p. 177). The vowels the e marked are now the ones that spell their letter names: <i>name</i>, <i>fine</i>, <i>note</i>.</p>
<div class="words rrow">{pairs}</div>
<p>For a while, final e was everywhere. Writers after the 1300s used it haphazardly, and printed books of the 1500s added it to almost any word ending in a single consonant. To show a short vowel, they doubled the consonant first: <i>bedde</i>, <i>cumme</i>, <i>fludde</i> (Scragg, p. 80). Early printers also lengthened or shortened words to fill out a line of type, so one word could run from <i>pity</i> to <i>pyttye</i> (Scragg, pp. 71&ndash;72).</p>
<p>By 1605 spelling had settled enough for William Camden to make a claim. Ten writers of the same sentence, he said, would differ only in &ldquo;the adding, or omitting once or twice of our silent E&rdquo; (Scragg, p. 70).</p>
<p>The schoolmaster Richard Mulcaster proposed in 1582 that final e be used regularly as a sign of a long vowel. Through the 1600s its use was cut back to the words that still have it, and spelling was settled by about 1700 (Scragg, pp. 79&ndash;81). Many words lost an e they once had. <i>Act</i>, <i>cup</i> and <i>risk</i> came from French with one, and <i>paper</i> was once <i>papire</i> (Upward and Davidson, p. 114).</p>
</div></section>

<section class="about" id="jobs"><div class="wrap prose">
<h2>The jobs it does now</h2>
<p>A final e today can be doing any of these jobs, and sometimes two at once.</p>
<ul>
<li><b>It marks a long vowel before one consonant:</b> <i>hop</i> and <i>hope</i>, <i>can</i> and <i>cane</i>, <i>not</i> and <i>note</i> (Upward and Davidson, p. 178). Brooks calls the pair of letters a split digraph: a.e, e.e, i.e, o.e, u.e and y.e (pp. 6&ndash;7). On this site that is the vault, <a href="steps/09.html">step 9</a>.</li>
<li><b>It marks c and g as soft:</b> <i>lace</i>, <i>chance</i>, <i>age</i>, <i>change</i> (Upward and Davidson, p. 112).</li>
<li><b>It shows that a final s or z belongs to the word itself:</b> <i>tense</i> against <i>tens</i>, <i>praise</i> against <i>prays</i>, <i>freeze</i> against <i>frees</i>, <i>copse</i> against <i>cops</i>. Without the e, the s would look like an ending (Carney, pp. 42, 129&ndash;30; Upward and Davidson, p. 113).</li>
<li><b>It separates some verbs from nouns:</b> <i>bathe</i> from <i>bath</i>, <i>loathe</i> from <i>loath</i>, <i>breathe</i> from <i>breath</i>. The e marks the th of <i>this</i>. The verb <i>mouth</i> is the exception (Carney, p. 130).</li>
<li><b>It keeps v, z and the th of <i>this</i> off the end of a word:</b> <i>have</i>, <i>groove</i>, <i>sneeze</i>, <i>seethe</i>. Scragg lists these as letters that never end a word in standard spelling (p. 80). On this site, <a href="steps/08.html">step 8</a>.</li>
<li><b>It keeps u off the end:</b> <i>blue</i>, <i>true</i>, <i>value</i>, <i>argue</i>. The pattern came with French words and spread to old English ones like <i>true</i> and <i>clue</i> (Venezky 1967, p. 88; Upward and Davidson, p. 113).</li>
<li><b>It completes -le:</b> <i>little</i>, <i>middle</i>. Old English wrote <i>middel</i>; the -le spelling came in Middle English by analogy with French words like <i>people</i> (Upward and Davidson, p. 49). English always spells a syllable like this with a vowel letter, so <i>bottl</i> isn&rsquo;t possible (Carney, p. 42).</li>
<li><b>It marks the stress at the end of some French words:</b> <i>giraffe</i>, <i>gazelle</i>, <i>cassette</i>, <i>brunette</i>. The doubled consonant and e go with a stressed last syllable (Carney, pp. 43, 130).</li>
<li><b>It makes a short content word look like one:</b> <i>bye</i> beside <i>by</i>, <i>bee</i> beside <i>be</i>, <i>toe</i>, <i>rue</i>. Content words of one syllable usually have at least three letters; small function words don&rsquo;t (Carney, pp. 131&ndash;33, after Jespersen 1909).</li>
<li><b>It does no job at all</b> in a few words left over from the years when e was everywhere: <i>done</i>, <i>gone</i>, <i>doctrine</i> (Scragg, p. 80).</li>
</ul>
<div class="words rrow">{jobs}</div>
<p>The three-letter habit once went further. Milton printed <i>mee</i> where the word was stressed and <i>me</i> where it wasn&rsquo;t (Carney, p. 132).</p>
<p>Carney calls final e &ldquo;usually an empty letter&rdquo; (pp. 307&ndash;8). In his count it is silent in 98 per cent of words and 89 per cent of names. In names it is often there for no reason at all. Words that say it are mostly Greek or French: <i>acme</i>, <i>psyche</i>, <i>cafe</i>. Brooks finds about 39 such words, and only <i>cafe</i> is common (p. 454).</p>
</div></section>

<section class="about" id="endings"><div class="wrap prose">
<h2>Keeping or dropping it before an ending</h2>
<p>Learners meet the e again when they add an ending. The basic rule is simple, and Carney sets out where it bends (pp. 130&ndash;31).</p>
<ul>
<li><b>Drop it before an ending that starts with a vowel:</b> <i>mate</i>, <i>mated</i>, <i>mating</i>. Nothing is lost, because a short vowel now doubles the consonant: <i>mat</i>, <i>matted</i>, <i>matting</i>.</li>
<li><b>Keep it before an ending that starts with a consonant:</b> <i>hateful</i>, <i>finely</i>, <i>paleness</i>.</li>
<li><b>Keep it where it still has a job:</b> <i>noticeable</i>, <i>manageable</i>, where c and g must stay soft before a. <i>Singeing</i> keeps its e so it can&rsquo;t be read as <i>singing</i>.</li>
<li><b>Keep it in ee and oe:</b> <i>seeing</i>, <i>agreeing</i>, <i>canoeing</i>, <i>toeing</i>. Without it, <i>seing</i> and <i>shoing</i> would look like ei and oi.</li>
<li><b>Drop the e of v and of <i>come</i> too:</b> <i>loving</i>, <i>lover</i>, <i>coming</i>.</li>
</ul>
<p>The rule isn&rsquo;t applied evenly. We write <i>changeable</i> but <i>changing</i>, and dictionaries allow both <i>likeable</i> and <i>likable</i>. <i>Blueish</i> and <i>bluish</i> are both in use. Carney suggests the system could be made more regular here (p. 131).</p>
</div></section>

<section class="about" id="rule"><div class="wrap prose">
<h2>How far the classroom rule holds</h2>
<p>The usual rule says that an e at the end gives the vowel its letter name. Brooks tested a tighter version of it (pp. 452&ndash;54).</p>
<p>His version applies when the e follows one consonant letter, not r, w, x or y, after one vowel letter. Then the e is silent and the vowel has its letter name.</p>
<p>Leaving out the main groups of exceptions, words with e.e have the letter name every time. Words with i.e have it 97 per cent of the time, and words with o.e 95. Words with u.e sound like <i>cute</i> 89 per cent of the time and like <i>rude</i> for the rest. Words with a.e are the weakest, at 68 per cent. Brooks concludes the rules &ldquo;hold good and are worth teaching&rdquo; (p. 454).</p>
<p>That puts it among the rules that work. Of the vowel rules in Clymer&rsquo;s well-known 1963 study, Brooks keeps four and rejects one: &ldquo;when two vowels go walking&rdquo; (pp. 447&ndash;49).</p>
<p>The site&rsquo;s own count agrees. Among the 220 vowel-consonant-e words of one syllable that this site marks, 187 have the long vowel (85 per cent), counting by the CMU Pronouncing Dictionary.</p>
<p>The other 33 are not random. Most end in -re (<i>bare</i>, <i>more</i>, <i>there</i>), where r changes the vowel. Nearly all the rest belong to two old groups:</p>
<ul>
<li><b>An e that is there for v:</b> <i>have</i>, <i>give</i>, <i>glove</i>, <i>dove</i>. The e keeps v off the end, not the vowel long. Below, under Final v.</li>
<li><b>An o that is really a u:</b> <i>come</i>, <i>some</i>, <i>done</i>, <i>none</i>, <i>love</i>. Medieval scribes often wrote o for u beside m, n, u and v, whose strokes ran together on the page. <i>Son</i> beside <i>sun</i> is the same thing (Upward and Davidson, p. 176; Venezky, p. 84).</li>
</ul>
<p>Some of these words have an older reason for the short vowel too. Old English <i>lufu</i> (love), <i>sunu</i> (son) and <i>gyfan</i> (give) had short u and i.</p>
<p>Those two vowels almost never lengthened, even where a, e and o did (Minkova and Lefkowitz, p. 158). So the e of <i>love</i> was never a sign of length.</p>
<h3>Reading and spelling are not the same test</h3>
<p>Brooks measures reading: you see a.e and ask what sound it spells. Carney also measures spelling: you hear the vowel of <i>name</i> and ask how to write it (p. 156).</p>
<p>From that side the e is much weaker. Carney counts the vowel-consonant-e spelling as about two in five spellings of the vowels in <i>mate</i> and <i>mite</i>. It is about one in six for <i>note</i> and <i>mute</i>, and only 3 per cent for <i>mete</i>.</p>
<p>English has few e.e words of one syllable: <i>scene</i>, <i>theme</i>, <i>gene</i>, <i>eve</i>. The vowel of <i>meet</i> is usually ee or ea (Carney, p. 156). So the rule is a good guide for reading and a weak one for spelling.</p>
<h3>Where it misleads</h3>
<p>Some words lost the e and kept the long vowel, spelling it another way. Middle English <i>clene</i> and <i>mone</i> are now <i>clean</i> and <i>moon</i> (Upward and Davidson, p. 178). Words that came in after the Great Vowel Shift kept their French vowel: <i>police</i> beside <i>polite</i> (p. 178).</p>
<p>A smaller misuse is decorative. In shop-sign English like <i>Ye Olde Shoppe</i>, the extra e&rsquo;s are modern ornament. The y of <i>ye</i> was never a y: it stands for the old letter thorn, the th of <i>the</i> (Upward and Davidson, p. 190).</p>
</div></section>

<section class="about" id="v"><div class="wrap prose">
<h2>Final v</h2>
<p>English words almost never end in the letter v. The reasons are four, and they arrived one after another.</p>
<ol>
<li><b>Old English had no final v sound.</b> It had one letter, f, for both [f] and [v]. Single f was said v between voiced sounds and f at the end of a word (Upward and Davidson, p. 42; Scragg, pp. 13&ndash;14). A final v sound appeared only when a vowel after it was lost. <i>Five</i> and <i>twelve</i> come from the inflected <i>f&iacute;fe</i> and <i>twelfe</i>, not from <i>f&iacute;f</i> and <i>twelf</i> (p. 42). The plurals <i>wolves</i> and <i>knives</i> come the same way (p. 43; see <a href="fv.html">From f to v</a>).</li>
<li><b>u and v were one letter.</b> Until the 1600s, v was written at the start of a word and u elsewhere, whatever the sound: <i>vnder</i>, <i>haue</i>, <i>loue</i> (Upward and Davidson, p. 189; Scragg, p. 47). Dictionaries still listed them together in the 1800s (Scragg, p. 81). So writers put an e after a final v sound to show it was a consonant. They did it in <i>have</i> and <i>love</i> as much as in French words (Upward and Davidson, p. 165).</li>
<li><b>The standard of the 1600s made it a rule.</b> When final e was cut back, it stayed after v, z and the th of <i>seethe</i> (Scragg, p. 80).</li>
<li><b>v can&rsquo;t double.</b> A double v would read as w, so a short vowel before v can&rsquo;t be shown by doubling it. That is why <i>give</i>, <i>giving</i> and <i>have</i>, <i>having</i> are spelled like <i>dive</i>, <i>diving</i> and not like <i>sit</i>, <i>sitting</i> (Upward and Davidson, p. 190).</li>
</ol>
<p>The control case is <i>of</i>. It ends in a v sound because it is said weakly, never had a vowel after its f, and is still spelled with f. Its stressed form came to be written <i>off</i> from about 1400 (Upward and Davidson, p. 43).</p>
<h3>How the e after v works now</h3>
<p>Carney, following the linguist John Albrow, reads -ve as the doubled form of v (pp. 230&ndash;31). In <i>love</i> the ve does what tt does in <i>sitting</i>: it closes a short vowel.</p>
<p>In <i>cove</i> the same e belongs with the o, as in <i>code</i>. Brooks agrees that at the end of a word, ve stands in for a doubled v (p. 79).</p>
<p>He also finds that the e rarely does both jobs. Only in words like <i>gave</i>, <i>drive</i> and <i>cove</i> does it mark the vowel as well as the v (p. 80). Brooks counts at least 1,000 words ending in -ve, and at least 700 of them end in -ive (p. 79). A century ago Melvil Dewey tried to drop that e from American spelling and failed.</p>
<p>Carney doesn&rsquo;t think much of the arrangement. He calls -ve &ldquo;not a particularly effective spelling&rdquo; (p. 231). The same letters spell a short vowel in <i>have</i> and a long one in <i>wave</i>. The e also drops before an ending, as in <i>loving</i>, so the doubling it stood for disappears.</p>
<p>The rule also reaches past single consonants: <i>serve</i>, <i>valve</i> (Carney, p. 231). It still works on new words. Shortened names like <i>Dave</i> and <i>fave</i> take an e though nothing was ever said there (p. 230).</p>
<p>The exceptions are slang, clippings and loans: <i>guv</i>, <i>lav</i>, <i>rev</i>, <i>spiv</i>, <i>Slav</i>. Brooks calls the whole pattern a &ldquo;tacit rule&rdquo; (p. 79; Carney, p. 230).</p>
<p>A count of the CMU Pronouncing Dictionary agrees. Of the words said with a final v sound, 596 are spelled -ve and 169 end in a bare v. About 140 of those 169 are Slavic surnames like <i>Ivanov</i>; the rest are names, clippings and recent loans (<i>Aviv</i>, <i>Slav</i>, <i>improv</i>). Only <i>of</i> and <i>thereof</i> are spelled with f.</p>
<h3>Brooks&rsquo;s open question about plurals</h3>
<p>Brooks finds it &ldquo;unclear&rdquo; why <i>leaves</i> and <i>elves</i> have an e at all (p. 80). They could be spelled <i>leavs</i> and <i>elvs</i>, since the v isn&rsquo;t last.</p>
<p>He guesses that verbs like <i>leave</i> and <i>shelve</i> pulled the nouns along, or that the ban on final v reaches into plurals. History gives a simpler answer.</p>
<p>The Old English plural of <i>wulf</i> was <i>wulfas</i>, with a vowel after the f (Upward and Davidson, p. 43). In Middle English that ending was -es, said as a syllable, as it still is in <i>horses</i>. The e of <i>wolves</i> is the vowel of that old ending, kept in the spelling after it stopped being said.</p>
</div></section>

<section class="about" id="books"><div class="wrap prose">
<h2>Four books in dialogue</h2>
<p>This article rests on four books that ask different questions. Two are histories: Scragg (1974) and Upward and Davidson (2011), who draw on Scragg. Two are descriptions of spelling as it is now.</p>
<p>Carney (1994) is a survey of the whole system with frequency counts. Brooks (2015) is a dictionary of British spelling, built on Carney&rsquo;s counts.</p>
<p>Carney names the difference. A historical approach asks how spellings came about; his asks how the present system works. &ldquo;The two approaches are not at odds; they are complementary&rdquo; (p. 3). Brooks leaves the history to Upward and Davidson and to David Crystal (p. 3).</p>

<h3>Where they agree</h3>
<ul>
<li><b>Final e is almost always silent.</b> The historians say when it fell silent. Carney&rsquo;s 98 per cent, and the 39 or so words Brooks finds that still say it, show how complete the change was.</li>
<li><b>Its main job is to mark a long vowel.</b> Scragg and Upward and Davidson trace that job to the lengthening of the vowel before it. Carney and Brooks show it still does that job reliably.</li>
<li><b>English doesn&rsquo;t end words with v.</b> All four say so, and Carney and Brooks list the same few exceptions, mostly slang and clippings.</li>
</ul>

<h3>Where they differ</h3>
<p><b>Why v takes an e.</b> Upward and Davidson give a cause: u and v were one letter, so the e showed the consonant (p. 165). Scragg states the rule but gives no cause (p. 80). Carney and Brooks describe what the e does now: it stands in for a doubled v.</p>
<p>These answers are not rivals. One says how the habit started; the other says what keeps it useful.</p>
<p><b>When the vowels grew long.</b> Scragg puts the lengthening in the eleventh century, before the e fell silent (p. 80). Minkova and Lefkowitz find the first sure evidence in the mid-1200s.</p>
<p>They argue the vowel lengthened as the e was lost, not before. Few texts survive from 1066 to the later 1100s, so an earlier start can&rsquo;t be ruled out (p. 157).</p>
<p>The difference matters less for teaching than it seems. On either account, the e ended up beside a long vowel, and readers learned to link the two.</p>
<p><b>Whether the rule is worth teaching.</b> Brooks says yes, with figures. Carney&rsquo;s figures show it is a weak guide for spelling. They are measuring opposite directions, reading and spelling, so both are right.</p>
<p><b>What the e is.</b> Venezky treats it as a &ldquo;marker&rdquo;, a letter with no sound of its own (Carney, p. 43). Carney treats i..e in <i>file</i> as one unit spelling one vowel (p. 42).</p>
<p>Brooks calls it the second half of a split digraph, and lets one e belong to two units at once, as in <i>gave</i> (p. 245). The site&rsquo;s vault is closest to Brooks: the e and the vowel letter work as a pair.</p>

<h3>What each one adds</h3>
<ul>
<li><b>Scragg</b> gives the timeline: the e everywhere in the 1500s, Mulcaster&rsquo;s proposal, the cutting back, and the standard by 1700.</li>
<li><b>Upward and Davidson</b> give the causes: the Old English f, the single u/v letter, the o written for u, and the French e.</li>
<li><b>Carney</b> lists the e&rsquo;s jobs, counts them, and sets out when it is kept or dropped before an ending.</li>
<li><b>Brooks</b> turns the classroom rule into one that can be tested, and gives the figures a teacher can use.</li>
</ul>

<h3>What is still open</h3>
<ul>
<li>Whether the vowel lengthened before the e fell silent or because it did. Minkova and Lefkowitz&rsquo;s case rests on which words lengthened, not on dated spellings, and it is a proposal, not yet the consensus.</li>
<li>The u/v explanation for -ve rests mainly on one page of Upward and Davidson. Neither history tests it against dated spellings, though Scragg&rsquo;s timeline fits it.</li>
<li>Brooks&rsquo;s plural question has a historical answer, given above. He doesn&rsquo;t consider it because his book leaves history aside.</li>
<li>Carney&rsquo;s wish for more regular endings, like <i>changeing</i>, is a question of reform, not of fact.</li>
</ul>

<h3>Summary</h3>
<p>The histories explain why each e is there. The descriptions show that the e&rsquo;s now form a working system with a few jobs. Read together, they settle most of the questions a teacher meets.</p>
<p>The long-vowel rule is reliable for reading, so it is worth teaching early. The e&rsquo;s other jobs cover most words the rule doesn&rsquo;t, like <i>lace</i>, <i>praise</i> and <i>have</i>.</p>
<p>The history covers the rest, like <i>come</i>, <i>love</i> and <i>wolves</i>. Spelling with e is harder than reading it, because the same vowel has several spellings.</p>
</div></section>

<section class="about t-only" id="teach"><div class="wrap prose">
<h2>For the classroom</h2>
<ul>
<li>Name the job the e is doing. Ask learners which one it is: making the vowel long, softening c or g, keeping v or u off the end, completing -le.</li>
<li>Teach the long-vowel pattern as a split digraph: the vowel letter and the e work as a pair. On this site it is the vault.</li>
<li>Teach <i>have</i>, <i>give</i> and <i>love</i> as e-for-v words, not as exceptions. The site does this at <a href="steps/08.html">step 8</a>, before the vault at <a href="steps/09.html">step 9</a>.</li>
<li>Teach <i>come</i>, <i>some</i> and <i>done</i> with the history of the o: a u written as o so the letters could be read.</li>
<li>Expect more trouble in spelling than in reading. A learner who reads <i>theme</i> easily may still write <i>theem</i>.</li>
<li>When adding endings, teach the kept e&rsquo;s as jobs, not exceptions: <i>noticeable</i> keeps c soft, <i>seeing</i> keeps ee.</li>
<li>The history can be learner-facing: the e was once a sound, and you can still hear it in Chaucer.</li>
</ul>
</div></section>

<section class="about" id="sources"><div class="wrap prose">
<h2>Sources</h2>
<ul class="src">{src}</ul>
<p class="sub t-only">The two counts are the site&rsquo;s own, made on 28 November 2026 with the CMU Pronouncing Dictionary. The first uses the words this site has marked; the second uses the whole dictionary, names included.</p>
</div></section>"""
    door_page("silent-e", "Silent e · Sounds and Words, Assembled",
              "The history of silent e: a sound until about 1400, then a signal; the jobs it does now, how far the classroom rule holds, why an e always follows a final v, and four books on it set side by side.",
              body)
