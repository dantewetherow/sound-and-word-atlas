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
  Brooks p. 33: <ne> in done, none, gone redundant for sound; without it done, none would read as don, non- (30 November 2026).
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
    jobs = "".join(fig(w, c) for w, c in [("lace", "soft c"), ("page", "soft g"), ("have", "e after v"),
                                          ("blue", "e after u"), ("little", "-le")])
    src = "".join(f'<li><a href="{u}">{t}</a></li>' if u else f"<li>{t}</li>" for t, u in SOURCES)
    def table(head, rows):
        return ('<table class="sy-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
                + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>")
    UD = "Upward and Davidson"
    functions = table(["Function", "Examples", "Notes and source"], [
        ("Marks a long vowel before one consonant", "<i>hop</i>, <i>hope</i>; <i>can</i>, <i>cane</i>; <i>not</i>, <i>note</i>",
         f"{UD}, p. 178. Brooks calls the vowel letter and the e a split digraph (pp. 6&ndash;7). This site marks it with the vault (<a href=\"steps/09.html\">step 9</a>)."),
        ("Marks c or g as soft", "<i>lace</i>, <i>chance</i>, <i>age</i>, <i>change</i>", f"{UD}, p. 112."),
        ("Shows that a final s or z is part of the base, not a suffix", "<i>tense</i>, <i>tens</i>; <i>praise</i>, <i>prays</i>; <i>freeze</i>, <i>frees</i>; <i>copse</i>, <i>cops</i>",
         f"Carney, pp. 42, 129&ndash;30; {UD}, p. 113."),
        ("Distinguishes some verbs from nouns by marking the th of <i>this</i>", "<i>bathe</i>, <i>bath</i>; <i>loathe</i>, <i>loath</i>; <i>breathe</i>, <i>breath</i>",
         "The verb <i>mouth</i> is an exception (Carney, p. 130)."),
        ("Prevents a word from ending in v, z or the th of <i>this</i>", "<i>have</i>, <i>groove</i>, <i>sneeze</i>, <i>seethe</i>",
         "Scragg, p. 80. On this site, <a href=\"steps/08.html\">step 8</a>."),
        ("Prevents a word from ending in u", "<i>blue</i>, <i>true</i>, <i>value</i>, <i>argue</i>",
         f"The pattern came with French words and spread to native words such as <i>true</i> and <i>clue</i> (Venezky 1967, p. 88; {UD}, p. 113)."),
        ("Completes the ending <span class=\"nw\">-le</span>", "<i>little</i>, <i>middle</i>",
         f"Old English wrote <i>middel</i>. The -le spelling followed French words such as <i>people</i> ({UD}, p. 49). A syllable is always spelled with a vowel letter (Carney, p. 42)."),
        ("Marks final stress in some French loanwords", "<i>giraffe</i>, <i>gazelle</i>, <i>cassette</i>, <i>brunette</i>", "Carney, pp. 43, 130."),
        ("Gives a one-syllable content word a third letter", "<i>bye</i> (compare <i>by</i>), <i>bee</i> (compare <i>be</i>), <i>toe</i>, <i>rue</i>",
         "Content words usually have at least three letters. Function words can have fewer (Carney, pp. 131&ndash;33, after Jespersen 1909)."),
        ("No effect on pronunciation; keeps some words distinct in writing", "<i>done</i>, <i>none</i>, <i>gone</i>, <i>doctrine</i>",
         "Scragg lists these as left over from the 1500s, when final e was added to most words (p. 80). Brooks notes that without the e, <i>done</i> and <i>none</i> would be spelled like <i>don</i> and the prefix <i>non-</i> (p. 33)."),
    ])
    endings = table(["Rule", "Examples"], [
        ("Drop the e before a suffix that begins with a vowel.", "<i>mate</i>, <i>mated</i>, <i>mating</i>. A short vowel is shown by a doubled consonant: <i>mat</i>, <i>matted</i>, <i>matting</i>."),
        ("Keep the e before a suffix that begins with a consonant.", "<i>hateful</i>, <i>finely</i>, <i>paleness</i>"),
        ("Keep the e where it marks a soft c or g before a.", "<i>noticeable</i>, <i>manageable</i>. <i>Singeing</i> keeps its e and so differs from <i>singing</i>."),
        ("Keep the e in ee and oe.", "<i>seeing</i>, <i>agreeing</i>, <i>canoeing</i>, <i>toeing</i>. Without it, <i>seing</i> and <i>shoing</i> could be read with ei and oi."),
        ("Drop the e after v, and in <i>come</i>.", "<i>loving</i>, <i>lover</i>, <i>coming</i>"),
    ])
    brooks = table(["Spelling", "Example", "Words where the vowel has its letter-name sound"], [
        ("e, consonant, e", "<i>theme</i>", "100%"), ("i, consonant, e", "<i>time</i>", "97%"), ("o, consonant, e", "<i>home</i>", "95%"),
        ("u, consonant, e", "<i>cute</i>", "89%. The rest have the vowel of <i>rude</i>."), ("a, consonant, e", "<i>name</i>", "68%"),
    ])
    carney = table(["Vowel", "Share of its spellings that use vowel, consonant, e"], [
        ("The vowels of <i>mate</i> and <i>mite</i>", "about 40%"), ("The vowels of <i>note</i> and <i>mute</i>", "about 17%"), ("The vowel of <i>mete</i>", "3%"),
    ])
    cmu = table(["Spelling of the final v sound", "Words", "Notes"], [
        ("-ve", "596", ""), ("v", "169", "About 140 are Slavic surnames such as <i>Ivanov</i>. The rest are names, shortened words and recent loans: <i>Aviv</i>, <i>Slav</i>, <i>improv</i>."),
        ("f", "2", "<i>of</i>, <i>thereof</i>"),
    ])
    books = table(["Book", "Type", "What it contributes on this topic"], [
        ("Scragg (1974)", "History", "The timeline: wide use of final e in the 1500s, Mulcaster&rsquo;s proposal, reduction in the 1600s, a standard by about 1700."),
        (f"{UD} (2011)", "History, drawing on Scragg", "The causes: the Old English letter f, the single letter for u and v, o written for u, and the French final e."),
        ("Carney (1994)", "Description of present-day spelling, with frequency counts", "The functions of final e, how often each occurs, and the rules for e before a suffix."),
        ("Brooks (2015)", "Dictionary of British spelling, using Carney&rsquo;s counts", "A version of the classroom rule that can be tested, with figures."),
    ])
    differ = table(["Question", "Positions", "Comment"], [
        ("Why is final v followed by e?",
         f"{UD}: u and v were one letter, and the e showed that the letter was a consonant (p. 165). Scragg states the rule without a cause (p. 80). Carney and Brooks: the e now functions as a doubled v.",
         "The accounts are compatible. One explains the origin and the other the present function."),
        ("When did the vowels lengthen?",
         "Scragg: in the eleventh century, before the e became silent (p. 80). Minkova and Lefkowitz: as the e was lost, with the first reliable evidence in the mid-1200s.",
         "Few texts survive from 1066 to the later 1100s, so an earlier date cannot be excluded (Minkova and Lefkowitz, p. 157). Both accounts give the same result for teaching."),
        ("Is the long-vowel rule worth teaching?",
         "Brooks: yes, and he gives figures. Carney: his figures show the pattern is a weak guide for spelling.",
         "They measure different directions, reading and spelling. Both findings stand."),
        ("How should the e be classified?",
         "Venezky: a &ldquo;marker&rdquo;, a letter with no sound of its own (Carney, p. 43). Carney: the i and e of <i>file</i> are one unit (p. 42). Brooks: the e is the second half of a split digraph, and one e can belong to two units, as in <i>gave</i> (p. 245).",
         "This site&rsquo;s vault is closest to Brooks."),
    ])
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explanations.html">For teachers</a> &middot; an article</p>
<h1>Silent e</h1>
<p class="lead">The final e in <i>name</i>, <i>have</i> and <i>blue</i> was a pronounced vowel in Middle English. It became silent between about 1350 and 1450 (Minkova 2015; Schl&uuml;ter 2009).</p>
<p class="sub">This article covers its history, its functions in present-day spelling, the reliability of the long-vowel rule, and the spelling of final v. The main sources are two histories of English spelling and two descriptions of the present system.</p>
<nav class="ph-toc" aria-label="Sections"><a href="#sound">History</a><a href="#signal">Vowel lengthening</a><a href="#jobs">Functions</a><a href="#endings">Before a suffix</a><a href="#rule">The long-vowel rule</a><a href="#v">Final v</a><a href="#books">The four sources</a><a href="#teach">Classroom use</a></nav>
</div></section>

<section class="about" id="sound"><div class="wrap prose">
<h2>History: a pronounced vowel</h2>
<p>Many Old English words ended in a pronounced vowel: <i>nama</i> (name), <i>mona</i> (moon), <i>lufu</i> (love), <i>sife</i> (sieve). During the Old English period these unstressed vowels merged into one weak vowel, increasingly written e ({UD}, pp. 19, 34, 39).</p>
<p>The weak vowel was a schwa, the first sound of <i>about</i>. It was lost in stages (Schl&uuml;ter, after Minkova; Minkova 2015):</p>
<ul>
<li>before a word beginning with a vowel, early in Middle English</li>
<li>before a consonant, mostly by the mid-1300s</li>
<li>in all positions, by about 1400 to 1450</li>
</ul>
<p>Chaucer&rsquo;s verse still counts it as a syllable where the metre requires one.</p>
<p>French loanwords had a final e of their own, the remnant of a Latin ending: <i>note</i> from Latin <i>nota</i>. This e was already silent in Middle English. <i>Note</i> was also spelled <i>not</i>, <i>noot</i> and <i>noat</i> ({UD}, p. 112).</p>
</div></section>

<section class="about" id="signal"><div class="wrap prose">
<h2>Vowel lengthening and the spelling standard</h2>
<p>The vowel before the lost schwa became long. In <i>name</i>, the short a of the first syllable lengthened. There are two accounts of when this happened.</p>
<ul>
<li>Scragg dates the lengthening to the eleventh century, while the schwa was still pronounced (p. 80).</li>
<li>Minkova and Lefkowitz (2020) argue that the vowel lengthened as the schwa was lost, to compensate for the lost syllable (pp. 167&ndash;68, 177).</li>
</ul>
<p>Minkova and Lefkowitz base their argument on which words lengthened:</p>
<ul>
<li>Words that lost the second syllable lengthened in nearly all cases: <i>name</i>, <i>meat</i>, <i>nose</i> (p. 159).</li>
<li>Words that kept a second syllable mostly kept the short vowel: <i>seven</i>, <i>planet</i>, <i>gannet</i> (pp. 159&ndash;60).</li>
<li>The earliest reliable evidence is rhymes from northern England in the mid-1200s (p. 157).</li>
</ul>
<p>On both accounts the result was the same. <i>Name</i> became a one-syllable word with a long vowel and a silent e. Readers associated the silent e with the long vowel before it (Scragg, p. 80; {UD}, p. 178).</p>
<p>Pairs such as <i>hop</i> and <i>hope</i>, or <i>mat</i> and <i>mate</i>, were distinct words in speech before 1400 (Minkova and Lefkowitz, p. 177).</p>
<p>The Great Vowel Shift changed the pronunciation of the long vowels in the 1400s and 1500s ({UD}, p. 177). The vowels marked by final e are now pronounced like the names of their letters: <i>name</i>, <i>fine</i>, <i>note</i>.</p>
<div class="words rrow">{pairs}</div>
<p>The use of final e was inconsistent until the 1600s (Scragg, p. 80).</p>
<ul>
<li>Writers after the 1300s added it irregularly (Scragg, p. 80).</li>
<li>Printed books of the 1500s added it to almost any word ending in a single consonant. A short vowel was shown by doubling the consonant before the e: <i>bedde</i>, <i>cumme</i>, <i>fludde</i> (Scragg, p. 80).</li>
<li>Printers also varied spellings to make lines of type the same length. One word could be printed as <i>pity</i> or <i>pyttye</i> (Scragg, pp. 71&ndash;72).</li>
</ul>
<p>In 1582 the schoolmaster Richard Mulcaster proposed using final e consistently to mark a long vowel. During the 1600s it was removed from most other words. Spelling was largely fixed by about 1700 (Scragg, pp. 79&ndash;81).</p>
<p>William Camden described the remaining variation in 1605. Ten writers of one sentence would differ only in &ldquo;the adding, or omitting once or twice of our silent E&rdquo; (Scragg, p. 70).</p>
<p>Many words lost a final e in this period. <i>Act</i>, <i>cup</i> and <i>risk</i> were borrowed from French with one, and <i>paper</i> was earlier <i>papire</i> ({UD}, p. 114).</p>
</div></section>

<section class="about" id="jobs"><div class="wrap prose">
<h2>Functions of final e in present-day spelling</h2>
<p>A final e can have any of the following functions, and sometimes two in one word.</p>
{functions}
<div class="words rrow">{jobs}</div>
<p>The three-letter pattern was once applied more widely. Milton&rsquo;s printed texts have <i>mee</i> where the word is stressed and <i>me</i> where it is not (Carney, p. 132).</p>
<p>Carney describes final e as &ldquo;usually an empty letter&rdquo; (pp. 307&ndash;8). In his count it is silent in 98 per cent of words and 89 per cent of names. In names it often has no function.</p>
<p>Words with a pronounced final e are mostly from Greek or French: <i>acme</i>, <i>psyche</i>, <i>cafe</i>. Brooks lists about 39 of them, of which only <i>cafe</i> is common (p. 454).</p>
</div></section>

<section class="about" id="endings"><div class="wrap prose">
<h2>Final e before a suffix</h2>
<p>Carney sets out the rule and its exceptions (pp. 130&ndash;31).</p>
{endings}
<p>Usage is not consistent. <i>Changeable</i> keeps the e and <i>changing</i> drops it. Dictionaries accept both <i>likeable</i> and <i>likable</i>, and both <i>blueish</i> and <i>bluish</i>. Carney suggests that this part of the system could be made more regular (p. 131).</p>
</div></section>

<section class="about" id="rule"><div class="wrap prose">
<h2>Reliability of the long-vowel rule</h2>
<p>The classroom rule states that a final e gives the vowel before it the sound of its letter name. Brooks tested a more precise version (pp. 452&ndash;54).</p>
<p>In his version, the rule applies when the e follows one consonant letter and that consonant follows one vowel letter. The consonant must not be r, w, x or y. The e is then silent, and the vowel has its letter-name sound.</p>
<p>These are his results, with the main groups of exceptions excluded.</p>
{brooks}
<p>Brooks concludes that the rules &ldquo;hold good and are worth teaching&rdquo; (p. 454). Of the vowel rules in Clymer&rsquo;s 1963 study, he retains four and rejects &ldquo;when two vowels go walking&rdquo; (pp. 447&ndash;49).</p>
<p>A count of this site&rsquo;s marked words gives a similar result. Of 220 one-syllable words spelled vowel, consonant, e, 187 (85 per cent) have the long vowel. The pronunciations are from the CMU Pronouncing Dictionary.</p>
<p>The other 33 words fall into three groups.</p>
<ul>
<li>Words ending in -re, where r changes the vowel: <i>bare</i>, <i>more</i>, <i>there</i>. This is the largest group.</li>
<li>Words where the e follows v and does not mark the vowel: <i>have</i>, <i>give</i>, <i>glove</i>, <i>dove</i>. See Final v, below.</li>
<li>Words where o spells the vowel of <i>cup</i>: <i>come</i>, <i>some</i>, <i>love</i>, <i>done</i>.</li>
</ul>
<p>The third group has two causes. In <i>come</i>, <i>some</i> and <i>love</i> the vowel was a short u. Medieval scribes often wrote o for u next to m, n, u and v, because the strokes of these letters were hard to tell apart. <i>Son</i>, compared with <i>sun</i>, has the same origin ({UD}, p. 176; Venezky, p. 84).</p>
<p><i>Done</i> is different. It had a long o in Middle English, which became the vowel of <i>food</i>. In the 1400s it shortened and changed to the vowel of <i>cup</i>, as in <i>blood</i> and <i>flood</i> ({UD}, p. 187). Its e is not a vowel marker. <i>Done</i> is do + n, the past participle, like <i>seen</i> and <i>known</i>, and the e was added in spelling (Scragg, p. 80). See <a href="ablaut.html">the showing-time sets</a>.</p>
<p>Some of these words also had a vowel that did not lengthen. Old English <i>lufu</i> (love), <i>sunu</i> (son) and <i>gyfan</i> (give) had short u and i. These two vowels rarely lengthened where a, e and o did (Minkova and Lefkowitz, p. 158). The e of <i>love</i> therefore never marked a long vowel.</p>
<h3>Reading compared with spelling</h3>
<p>Brooks measures reading: given the spelling a, consonant, e, how is the vowel pronounced? Carney also measures spelling: given the vowel of <i>name</i>, how is it spelled (p. 156)?</p>
<p>For spelling, the pattern is less dependable. Carney gives these figures.</p>
{carney}
<p>English has few one-syllable words spelled e, consonant, e: <i>scene</i>, <i>theme</i>, <i>gene</i>, <i>eve</i>. The vowel of <i>meet</i> is usually spelled ee or ea (Carney, p. 156).</p>
<p>The rule is therefore a good guide for reading and a weak guide for spelling.</p>
<h3>Other exceptions</h3>
<p>Some words lost the final e, kept the long vowel, and now spell it another way. Middle English <i>clene</i> and <i>mone</i> are now <i>clean</i> and <i>moon</i> ({UD}, p. 178). Words borrowed after the Great Vowel Shift kept their French vowel: <i>police</i>, compared with <i>polite</i> (p. 178).</p>
<p>Final e is also added for decoration, as in <i>Ye Olde Shoppe</i>. These spellings are modern. The y of <i>ye</i> represents the old letter thorn, which spelled th ({UD}, p. 190).</p>
</div></section>

<section class="about" id="v"><div class="wrap prose">
<h2>Final v</h2>
<p>English words rarely end in the letter v. Four historical facts explain this.</p>
<ol>
<li>Old English had no v sound at the end of a word. One letter, f, spelled both [f] and [v]. A single f was pronounced v between voiced sounds and f at the end of a word ({UD}, p. 42; Scragg, pp. 13&ndash;14). A final v sound arose only when a following vowel was lost. <i>Five</i> and <i>twelve</i> come from the inflected forms <i>f&iacute;fe</i> and <i>twelfe</i>, not from <i>f&iacute;f</i> and <i>twelf</i> (p. 42). The plurals <i>wolves</i> and <i>knives</i> arose the same way (p. 43; see <a href="fv.html">From f to v</a>).</li>
<li>U and v were one letter until the 1600s. The form v was written at the start of a word and u elsewhere, for either sound: <i>vnder</i>, <i>haue</i>, <i>loue</i> ({UD}, p. 189; Scragg, p. 47). Dictionaries still listed them together in the 1800s (Scragg, p. 81). Writers added an e after a final v sound to show that the letter was a consonant. They did this in native words such as <i>have</i> and <i>love</i> as well as in French words ({UD}, p. 165).</li>
<li>The spelling standard of the 1600s kept this e. When final e was removed from other words, it remained after v, z and the th of <i>seethe</i> (Scragg, p. 80).</li>
<li>V is not doubled, because a double v would be read as w. A short vowel before v therefore cannot be shown by doubling. <i>Give</i>, <i>giving</i> and <i>have</i>, <i>having</i> are spelled like <i>dive</i>, <i>diving</i>, not like <i>sit</i>, <i>sitting</i> ({UD}, p. 190).</li>
</ol>
<p>The word <i>of</i> is a useful comparison. It ends in a v sound because it is unstressed. It never had a vowel after its f, and it is still spelled with f. Its stressed form has been written <i>off</i> since about 1400 ({UD}, p. 43).</p>
<h3>The function of e after v today</h3>
<p>Carney, following the linguist John Albrow, analyses -ve as the doubled form of v (pp. 230&ndash;31). In <i>love</i>, ve does what tt does in <i>sitting</i>: it follows a short vowel. In <i>cove</i>, the e marks the long o, as in <i>code</i>. Brooks also treats final ve as the equivalent of a doubled v (p. 79).</p>
<p>The e rarely has both functions. Only in words like <i>gave</i>, <i>drive</i> and <i>cove</i> does it mark the vowel as well as follow the v (Brooks, p. 80).</p>
<p>Brooks counts at least 1,000 words ending in -ve, of which at least 700 end in -ive (p. 79). A century ago Melvil Dewey proposed dropping this e from American spelling. The proposal was not adopted.</p>
<p>Carney calls -ve &ldquo;not a particularly effective spelling&rdquo; (p. 231), for two reasons. The same letters follow a short vowel in <i>have</i> and a long vowel in <i>wave</i>. The e is also dropped before a suffix, as in <i>loving</i>, so the signal is lost.</p>
<p>The pattern also applies after two consonants: <i>serve</i>, <i>valve</i> (Carney, p. 231). It applies to new words as well. The shortened forms <i>Dave</i> and <i>fave</i> are spelled with an e (p. 230).</p>
<p>The exceptions are slang, shortened words and loanwords: <i>guv</i>, <i>lav</i>, <i>rev</i>, <i>spiv</i>, <i>Slav</i>. Brooks calls the pattern a &ldquo;tacit rule&rdquo; (p. 79; Carney, p. 230).</p>
<p>A count of the CMU Pronouncing Dictionary gives these figures for words that end in a v sound.</p>
{cmu}
<h3>The e in plurals such as <i>leaves</i></h3>
<p>Brooks says it is &ldquo;unclear&rdquo; why <i>leaves</i> and <i>elves</i> have an e (p. 80). The v is not final, so <i>leavs</i> and <i>elvs</i> would not break the pattern. He suggests two possible causes: the influence of verbs such as <i>leave</i> and <i>shelve</i>, or an extension of the final-v pattern to plurals.</p>
<p>The history gives a more direct explanation. The Old English plural of <i>wulf</i> was <i>wulfas</i>, with a vowel after the f ({UD}, p. 43). In Middle English the ending was -es, pronounced as a syllable, as it still is in <i>horses</i>. The e of <i>wolves</i> is the vowel of that ending. It remained in the spelling after it stopped being pronounced.</p>
</div></section>

<section class="about" id="books"><div class="wrap prose">
<h2>Comparison of the four main sources</h2>
<p>The four books have different aims.</p>
{books}
<p>Carney describes the two approaches as complementary. A historical approach asks how spellings arose, and his asks how the present system works (p. 3). Brooks refers readers to {UD} and to David Crystal for the history (p. 3).</p>
<h3>Points of agreement</h3>
<ul>
<li>Final e is almost always silent. The histories date the change. Carney&rsquo;s 98 per cent, and the 39 or so exceptions Brooks lists, show its extent.</li>
<li>Its main function is to mark a long vowel. The histories trace this to the lengthening of the vowel. Carney and Brooks show that the pattern is still regular.</li>
<li>English words do not end in v. All four books state this. Carney and Brooks list the same exceptions.</li>
</ul>
<h3>Points of difference</h3>
{differ}
<h3>Open questions</h3>
<ul>
<li>Did the vowel lengthen before the e became silent, or as a result? Minkova and Lefkowitz argue from which words lengthened, not from dated spellings. Their account is a proposal and not yet the consensus.</li>
<li>The explanation of -ve from the single letter for u and v relies mainly on one page of {UD}. Neither history tests it against dated spellings. Scragg&rsquo;s timeline is consistent with it.</li>
<li>Brooks&rsquo;s question about plurals has a historical answer, given above. His book does not cover history.</li>
<li>Carney&rsquo;s suggestion of more regular spellings, such as <i>changeing</i>, concerns reform and not fact.</li>
</ul>
<h3>Summary</h3>
<ul>
<li>The long-vowel rule is reliable for reading and can be taught early.</li>
<li>The other functions of final e account for most words the rule does not cover: <i>lace</i>, <i>praise</i>, <i>have</i>.</li>
<li>The history accounts for most of the rest: <i>come</i>, <i>love</i>, <i>wolves</i>.</li>
<li>Spelling with final e is harder than reading it, because each long vowel has several spellings.</li>
</ul>
</div></section>

<section class="about t-only" id="teach"><div class="wrap prose">
<h2>Classroom use</h2>
<ul>
<li>Ask learners to identify the function of the e in a word. The common ones are a long vowel, a soft c or g, a final v or u, and -le.</li>
<li>Teach the long-vowel pattern as two letters working together, the vowel letter and the e. This site marks the pair with the vault.</li>
<li>Teach <i>have</i>, <i>give</i> and <i>love</i> as words where e follows v, not as exceptions to the long-vowel rule. This site does so at <a href="steps/08.html">step 8</a>, before the vault at <a href="steps/09.html">step 9</a>.</li>
<li>Teach <i>come</i>, <i>some</i> and <i>love</i> with the history of the o: scribes wrote o for u next to m, n and v.</li>
<li>Teach <i>done</i> and <i>gone</i> as do + n and go + n, with <i>seen</i> and <i>known</i>.</li>
<li>Expect more errors in spelling than in reading. A learner who reads <i>theme</i> correctly may write <i>theem</i>.</li>
<li>When adding suffixes, explain a kept e by its function. In <i>noticeable</i> it keeps the c soft. In <i>seeing</i> it is part of ee.</li>
<li>The history can be taught to learners. The e was once pronounced, and Chaucer&rsquo;s verse still counts it.</li>
</ul>
</div></section>

<section class="about" id="sources"><div class="wrap prose">
<h2>Sources</h2>
<ul class="src">{src}</ul>
<p class="sub t-only">The two counts are this site&rsquo;s own, made on 28 November 2026 with the CMU Pronouncing Dictionary. The first uses the words this site has marked. The second uses the whole dictionary, including names.</p>
</div></section>"""
    door_page("silent-e", "Silent e · Sounds and Words, Assembled",
              "Silent e: its history as a pronounced vowel, its functions in present-day spelling, the reliability of the long-vowel rule, the spelling of final v, and a comparison of four sources.",
              body)
