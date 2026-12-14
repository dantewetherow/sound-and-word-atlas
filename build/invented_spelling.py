"""Invented spelling: what the studies tested (14 December 2026): invented-spelling.html, on the teachers' shelf.

Dante asked for a teacher-facing article after meeting a routine in which the teacher models an approximate spelling
at the board, says it is fine and moves on. The page is about the practice, not about teachers: where invented
spelling comes from, what the kindergarten studies tested (a child's own attempt followed by feedback), what they did
not test, and a routine that keeps the feedback step. The routine is our reading and the page says so.

Every study here was read as an abstract or a record on 13 and 14 December 2026, through Consensus and the web; none
was read in full. The page says that too. The history is from Lutz's 1986 ERIC digest as Reading Rockets hosts it."""


def write(OUT, door_page, X):
    body = """<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explanations.html">Reasons and sources</a> &middot; Invented spelling</p>
<h1>Invented spelling: what the studies tested</h1>
<p class="lead">Invented spelling is a learner&rsquo;s own attempt at a word they have not been taught. Studies support it for beginners when an adult follows the attempt with a better spelling. This page sets out what was tested, and a board routine that keeps that step.</p>
</div></section>

<section class="about" id="from"><div class="wrap">
<h2>Where it comes from</h2>
<p>Charles Read studied preschoolers who knew their letter names. He found that their made-up spellings followed the sounds of the words, and that different children made the same choices (Lutz 1986).</p>
<p>Richard Gentry then described five stages, from strings of letters with no link to sound up to correct spelling (Lutz 1986).</p>
</div></section>

<section class="about" id="tested"><div class="wrap">
<h2>What the studies tested</h2>
<p>The studies are of children in preschool and kindergarten who could not yet read. In each, the child attempts the word. Then an adult responds to that attempt.</p>
<p>Kindergartners spelled words as best they could and got feedback matched to each attempt. They learned to read more words than children trained in sound awareness and children who drew pictures (Ouellette and S&eacute;n&eacute;chal 2008).</p>
<p>The result held for 56 kindergartners with weak sound awareness, taught in 16 small-group sessions (S&eacute;n&eacute;chal, Ouellette, Pagan and Lever 2012).</p>
<p>The feedback carries the gain. With 145 five-year-olds, invented spelling with no feedback did no better than drawing. Invented spelling followed by the correct spelling beat both, and beat copying (Rieben, Ntamakiliro, Gonthier and Fayol 2005).</p>
<p>A study of 132 six-year-olds compared kinds of feedback. Progress was greatest when the adult showed a spelling slightly more advanced than the child&rsquo;s own (Pulido and colleagues 2017).</p>
</div></section>

<section class="about" id="not"><div class="wrap">
<h2>What they did not test</h2>
<p>We found no study of a teacher who writes an approximate spelling in front of a class and leaves it there. In that routine the learners make no attempt of their own, and no better spelling follows.</p>
<p>We found little past the first year of reading. In one small study of first grade, encouraging invented spelling gave longer writing and no more words spelled correctly (Brasacchio, Kuhn and Martin 2001).</p>
<p>Harm from seeing the misspelling has not been shown in children. Adults spell a word worse after seeing it misspelled. Ten-year-olds gained from seeing a correct spelling and showed no measurable loss from a wrong one (Dixon and colleagues 2007).</p>
<p>So the fair criticism is narrow. Leaving the approximate spelling on the board skips the step that the studies found to teach.</p>
</div></section>

<section class="about" id="routine"><div class="wrap">
<h2>A board routine that keeps the feedback</h2>
<p>This routine is our reading of the feedback studies. Nobody has tested it as a whole-class routine.</p>
<ol>
<li>Say the word, then attempt it aloud, one sound at a time, and write the attempt: <i>jumpt</i>.</li>
<li>Check it in front of the class. Say which part you are unsure of.</li>
<li>Write the correct spelling beside the attempt: <i>jumped</i>.</li>
<li>Name what the attempt got right, and give the reason for the rest. &ldquo;Every sound is there. The ending is e-d, because it marks the past: jump + ed.&rdquo;</li>
</ol>
<p>The same holds for a learner&rsquo;s own writing. Accept the attempt, then show one better spelling. Following Pulido and colleagues (2017), the next step up from the learner&rsquo;s attempt may serve better than the full correct form.</p>
<p>The reason in step 4 is where the rest of this site comes in. Each <a href="progressions.html">step</a> gives a convention, and each <a href="derivations.html">word family</a> gives the parts.</p>
</div></section>

<section class="about" id="sources"><div class="wrap">
<h2>Sources</h2>
<p class="sub srcnote">Sources: each study was read as an abstract or a library record in December 2026, and none in full. Sample sizes are as the abstracts give them.</p>
<ul class="src">
<li>Brasacchio, T., Kuhn, B. and Martin, S. (2001). How does encouragement of invented spelling influence conventional spelling development? ERIC document.</li>
<li>Dixon, M. and colleagues (2007). Does exposure to orthography affect children&rsquo;s spelling accuracy? <i>Journal of Research in Reading</i>.</li>
<li>Lutz, E. (1986). <a href="https://www.readingrockets.org/topics/spelling-and-word-study/articles/invented-spelling-and-spelling-development">Invented spelling and spelling development</a>. ERIC Digest, as hosted by Reading Rockets.</li>
<li>Ouellette, G. and S&eacute;n&eacute;chal, M. (2008). Pathways to literacy: a study of invented spelling and its role in learning to read. <i>Child Development</i>.</li>
<li>Pulido, L. and colleagues (2017). Invented spelling: what is the best way to improve literacy skills in kindergarten? <i>Educational Psychology</i>.</li>
<li>Rieben, L., Ntamakiliro, L., Gonthier, B. and Fayol, M. (2005). Effects of various early writing practices on reading and spelling. <i>Scientific Studies of Reading</i>.</li>
<li>S&eacute;n&eacute;chal, M., Ouellette, G., Pagan, S. and Lever, R. (2012). <a href="https://doi.org/10.1007/s11145-011-9310-2">The role of invented spelling on learning to read in low-phoneme awareness kindergartners</a>. <i>Reading and Writing</i>, 25(4), 917&ndash;934.</li>
</ul>
</div></section>"""
    door_page("invented-spelling", "Invented spelling: what the studies tested · Sounds and Words, Assembled",
              "For teachers: where invented spelling comes from, what the kindergarten studies tested, what they did not, and a board routine that keeps the feedback step.",
              body)
