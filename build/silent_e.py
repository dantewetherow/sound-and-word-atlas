"""Silent e (28 November 2026): silent-e.html, an article for teachers and anyone curious, under For teachers. Dante asked
for a fairly full treatment of silent e, its history, its uses and misuses, with final v alongside it.

Built from the two books Dante supplied, checked page by page, and from open sources:
- D. G. Scragg, A History of English Spelling (Manchester University Press, 1974): Old English [f]/[v] one sound, pp. 13-14;
  u and v one letter until the 1600s, pp. 47, 81; Camden 1605 on silent e, p. 70; spelling varied to justify lines,
  pp. 71-72; final e's history, Mulcaster, and the letters that never end a word, pp. 79-80; stable by 1700, p. 81.
- Christopher Upward and George Davidson, The History of English Spelling (Wiley-Blackwell, 2011): Old English e endings,
  p. 39, and a endings, p. 34; f and v, five and twelve, the -ves plurals, of and off, pp. 42-43; -le by analogy with French,
  p. 49; French final e and its jobs, pp. 112-14; -ve after u/v, p. 165; o for u beside m, n, u, v, p. 176; e silent in
  the 1300s and 1400s and a length marker, p. 178; u/v and why v doesn't double, pp. 189-90.
- Minkova (2015, VARIENG 16) and Schlueter (2009) for the dating of final schwa loss; Venezky (1967) on final u;
  Brooks (2015) on the tacit rule and its exceptions.
The two counts are the site's own, run 28 November 2026: one-syllable vowel-consonant-e words among the site's marked
words (CMU Pronouncing Dictionary vowels), and CMU words that end in a v sound."""

SOURCES = [
    ("D. G. Scragg, <i>A History of English Spelling</i>, Manchester University Press, 1974", None),
    ("Christopher Upward and George Davidson, <i>The History of English Spelling</i>, Wiley-Blackwell, 2011",
     "https://onlinelibrary.wiley.com/doi/book/10.1002/9781444342994"),
    ("Donka Minkova, &ldquo;A U-turn and its consequences for the history of final schwa in English,&rdquo; VARIENG 16, 2015",
     "https://varieng.helsinki.fi/series/volumes/16/minkova/"),
    ("Julia Schl&uuml;ter, &ldquo;Weak segments and syllable structure in Middle English,&rdquo; 2009",
     "https://fis.uni-bamberg.de/bitstreams/eee18d6e-7762-4620-8e7f-8fbb92944728/download"),
    ("Richard Venezky, &ldquo;English orthography: its graphical structure and its relation to sound,&rdquo; <i>Reading Research Quarterly</i>, 1967",
     "https://www.wordworkskingston.com/WordWorks/Carol_Chomsky,_1970_files/Venezky%201967.pdf"),
    ("Greg Brooks, <i>Dictionary of the British English Spelling System</i>, Open Book Publishers, 2015",
     "https://books.openbookpublishers.com/10.11647/obp.0053.pdf"),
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
<p class="sub">This is its history, the jobs it does now, where the usual classroom rule misleads, and why an e always follows a final v. The page numbers are to Scragg (1974) and to Upward and Davidson (2011); the full list is at the end.</p>
<nav class="ph-toc" aria-label="Sections"><a href="#sound">It was a sound</a><a href="#signal">From sound to signal</a><a href="#jobs">Its jobs now</a><a href="#misleads">Where the rule misleads</a><a href="#v">Final v</a><a href="#teach">For the classroom</a></nav>
</div></section>

<section class="about" id="sound"><div class="wrap prose">
<h2>It was a sound</h2>
<p>Many Old English words ended in vowels that were said: <i>nama</i> (name), <i>mona</i> (moon), <i>lufu</i> (love), <i>sife</i> (sieve). Over the Old English period these unstressed vowels drifted toward one weak vowel and were more and more often written e (Upward and Davidson, pp. 19, 34, 39).</p>
<p>That weak vowel was a schwa, the first sound of <i>about</i>. In Middle English it was still said, though less and less. Before a word starting with a vowel it was dropped early. Before a consonant it was mostly gone by the middle of the 1300s, and by about 1400 to 1450 it was silent everywhere (Schl&uuml;ter, after Minkova; Minkova 2015). Chaucer still sounds it when his metre needs a syllable.</p>
<p>Words from French brought a final e of their own. It was what was left of a Latin ending, as in <i>note</i> from Latin <i>nota</i>. It was already silent in Middle English, where <i>note</i> was also spelled <i>not</i>, <i>noot</i> and <i>noat</i> (Upward and Davidson, p. 112).</p>
</div></section>

<section class="about" id="signal"><div class="wrap prose">
<h2>From sound to signal</h2>
<p>Before the e went silent, the vowel in front of it had grown long. In a word of two syllables like <i>na-me</i>, a short vowel at the end of the first syllable was lengthened (Scragg, p. 80). When the final schwa stopped being said, <i>name</i> was one syllable with a long vowel, still spelled with an e. Readers came to connect the silent e with the long vowel before it (Scragg, p. 80; Upward and Davidson, p. 178).</p>
<p>Then the Great Vowel Shift moved the long vowels in the 1400s and 1500s (Upward and Davidson, p. 177). The vowels the e marked are now the ones that say their letter names: <i>name</i>, <i>fine</i>, <i>note</i>.</p>
<div class="words rrow">{pairs}</div>
<p>For a while, final e was everywhere. Writers after the 1300s used it haphazardly, and printed books of the 1500s added it to almost any word ending in a single consonant. To show a short vowel, they doubled the consonant first: <i>bedde</i>, <i>cumme</i>, <i>fludde</i> (Scragg, p. 80). Early printers also lengthened or shortened words to fill out a line of type, so one word could run from <i>pity</i> to <i>pyttye</i> (Scragg, pp. 71&ndash;72).</p>
<p>By 1605 spelling had settled enough for William Camden to make a claim. Ten writers of the same sentence, he said, would differ only in &ldquo;the adding, or omitting once or twice of our silent E&rdquo; (Scragg, p. 70).</p>
<p>The schoolmaster Richard Mulcaster proposed in 1582 that final e be used regularly as a sign of a long vowel. Through the 1600s its use was cut back to the words that still have it, and spelling was settled by about 1700 (Scragg, pp. 79&ndash;81). Many words lost an e they once had. <i>Act</i>, <i>cup</i> and <i>risk</i> came from French with one, and <i>paper</i> was once <i>papire</i> (Upward and Davidson, p. 114).</p>
</div></section>

<section class="about" id="jobs"><div class="wrap prose">
<h2>The jobs it does now</h2>
<p>A final e today can be doing any of these jobs, and sometimes two at once.</p>
<ul>
<li><b>It marks a long vowel before one consonant:</b> <i>hop</i> and <i>hope</i>, <i>can</i> and <i>cane</i>, <i>not</i> and <i>note</i> (Upward and Davidson, p. 178). On this site that is the vault, <a href="steps/09.html">step 9</a>.</li>
<li><b>It marks c and g as soft:</b> <i>lace</i>, <i>chance</i>, <i>age</i>, <i>change</i> (Upward and Davidson, p. 112).</li>
<li><b>It keeps s from looking like a plural, and keeps it voiceless:</b> <i>tense</i> against <i>tens</i>, and <i>loose</i>, <i>dense</i>, <i>rinse</i> (Upward and Davidson, p. 113; Scragg, p. 80).</li>
<li><b>It keeps v, z and the th of <i>this</i> off the end of a word:</b> <i>have</i>, <i>groove</i>, <i>sneeze</i>, <i>seethe</i>. Scragg lists these as letters that never end a word in standard spelling (p. 80). On this site, <a href="steps/08.html">step 8</a>.</li>
<li><b>It keeps u off the end:</b> <i>blue</i>, <i>true</i>, <i>value</i>, <i>argue</i>. The pattern came with French words and spread to old English ones like <i>true</i> and <i>clue</i> (Venezky 1967, p. 88; Upward and Davidson, p. 113).</li>
<li><b>It completes -le:</b> <i>little</i>, <i>middle</i>. Old English wrote <i>middel</i>; the -le spelling came in Middle English by analogy with French words like <i>people</i> (Upward and Davidson, p. 49).</li>
<li><b>It does no job at all</b> in a few words left over from the years when e was everywhere: <i>done</i>, <i>gone</i>, <i>doctrine</i> (Scragg, p. 80).</li>
</ul>
<div class="words rrow">{jobs}</div>
</div></section>

<section class="about" id="misleads"><div class="wrap prose">
<h2>Where the classroom rule misleads</h2>
<p>The usual rule, that an e at the end makes the vowel say its name, describes only the first job. For one-syllable words it holds up well. Among the 220 vowel-consonant-e words of one syllable that this site marks, 187 have the long vowel (85 per cent), counting by the CMU Pronouncing Dictionary.</p>
<p>The other 33 are not random. Most end in -re (<i>bare</i>, <i>more</i>, <i>there</i>), where r changes the vowel. Nearly all the rest belong to two old groups:</p>
<ul>
<li><b>An e that is there for v:</b> <i>have</i>, <i>give</i>, <i>glove</i>, <i>dove</i>. The e keeps v off the end, not the vowel long. Below, under Final v.</li>
<li><b>An o that is really a u:</b> <i>come</i>, <i>some</i>, <i>done</i>, <i>none</i>, <i>love</i>. Medieval scribes often wrote o for u beside m, n, u and v, whose strokes ran together on the page. <i>Son</i> beside <i>sun</i> is the same thing (Upward and Davidson, p. 176; Venezky, p. 84).</li>
</ul>
<p>The rule also misleads the other way. Some words lost the e and kept the long vowel, spelling it another way. Middle English <i>clene</i> and <i>mone</i> are now <i>clean</i> and <i>moon</i> (p. 178). And words that came in after the Great Vowel Shift kept their French vowel: <i>police</i> beside <i>polite</i> (p. 178).</p>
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
<p>The rule still works on new words: <i>Steve</i> and <i>Dave</i> took an e though nothing was ever said there. Brooks calls it a &ldquo;tacit rule&rdquo; with exceptions only in slang and foreign words: <i>chav</i>, <i>guv</i>, <i>lav</i>, <i>rev</i>, <i>Slav</i>, <i>spiv</i> (Brooks 2015, section 3.7.7).</p>
<p>A count of the CMU Pronouncing Dictionary agrees. Of the words said with a final v sound, 596 are spelled -ve and 169 end in a bare v. About 140 of those 169 are Slavic surnames like <i>Ivanov</i>; the rest are names, clippings and recent loans (<i>Aviv</i>, <i>Slav</i>, <i>improv</i>). Only <i>of</i> and <i>thereof</i> are spelled with f.</p>
</div></section>

<section class="about t-only" id="teach"><div class="wrap prose">
<h2>For the classroom</h2>
<ul>
<li>Name the job the e is doing. Ask learners which one it is: making the vowel long, softening c or g, keeping v or u off the end, completing -le.</li>
<li>Teach <i>have</i>, <i>give</i> and <i>love</i> as e-for-v words, not as exceptions. The site does this at <a href="steps/08.html">step 8</a>, before the vault at <a href="steps/09.html">step 9</a>.</li>
<li>Teach <i>come</i>, <i>some</i> and <i>done</i> with the history of the o: a u written as o so the letters could be read.</li>
<li>The history can be learner-facing: the e was once a sound, and you can still hear it in Chaucer.</li>
</ul>
</div></section>

<section class="about" id="sources"><div class="wrap prose">
<h2>Sources</h2>
<ul class="src">{src}</ul>
<p class="sub t-only">The two counts are the site&rsquo;s own, made on 28 November 2026 with the CMU Pronouncing Dictionary. The first uses the words this site has marked; the second uses the whole dictionary, names included.</p>
</div></section>"""
    door_page("silent-e", "Silent e · Sounds and Words, Assembled",
              "The history of silent e: a sound until about 1400, then a signal; the jobs it does now, where the classroom rule misleads, and why an e always follows a final v.",
              body)
