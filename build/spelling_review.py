"""Spelling and morphology: what six reviews found: spelling-review.html, on the teachers' shelf (23 December 2026).

Dante, 23 December 2026: "I would like a page that summarizes the meta-analysis as a guide. If there are other similar
meta-analyses then I would like to find them, review them and integrate them if they are relevant and rigorous", and
later the same day: "Let's write the Morphology/Spelling review with the sources we have."

What was read, all in full from PDFs Dante sent, text and tables, reference lists not read. Notes on each are in
research/review-notes.md.
  Chandler and others 2025 (publisher PDF); Petersen-Brown and Kromminga 2024 (publisher PDF, not its supplement);
  Goodwin and Ahn 2010 (publisher PDF); Colenbrander and others 2024 (publisher PDF, open access, not its supplements);
  Bowers, Kirby and Deacon 2010 (publisher PDF); Galuschka and others 2020 (accepted manuscript, read 22 December).
24 December 2026, at Dante's request ("give it a full read and integrate it into the review"): P. Bowers 2012,
chapters 2 and 4 read in full from his PDF; the Structured Word Inquiry trial (Colenbrander, Parsons, Bowers and
Davis 2022) read through four fetched accounts of the full text in the Bristol repository, which the page says.
Cited only as another paper reports them, and the page says so each time: Goodwin and Ahn 2013 (as Colenbrander
reports it); Graham and Santangelo 2014 (as Chandler reports it); Georgiou and others 2021 and the Spelling Mastery
studies (as Chandler reports them).
Not yet read and not used: Hall and others 2023, Galuschka and others 2014, Gillespie and Graham 2014, Donolato and
others 2023, Joye and others 2018, P. Bowers 2012. They bear on reading, writing and spoken language more than on
spelling and morphology, and belong to a later page.
The percentages beside effect sizes, the sorting into sections, and the section on what follows for this site are ours.
"""

CSS = """
/* Spelling and morphology: what six reviews found (23 December 2026) */
.rv-table { width: 100%; border-collapse: collapse; font-size: 0.95rem; }
.rv-table th, .rv-table td { text-align: left; vertical-align: top; padding: 8px 10px; border-bottom: 1px solid var(--line); }
.rv-table th { font-weight: 600; color: var(--soft); font-size: 0.85rem; }
.rv-scroll { overflow-x: auto; }
.rv-table td:first-child { min-width: 11em; }
.src cite { font-style: normal; }
"""


def write(OUT, door_page, X):
    body = """<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explanations.html">Reasons and sources</a> &middot; Spelling and morphology</p>
<h1>Spelling and morphology: what six reviews found</h1>
<p class="lead">This page is for a teacher or a learning assistance teacher who wants to know what the research supports before using a spelling or morphology programme, this one included. We read six reviews in full. Each one pools the controlled studies on a question and reports an average effect.</p>
<p class="lead">Taken together they found four things. Teaching spelling on purpose improves spelling by a small to moderate amount, and most of that gain is on the words that were taught. Teaching morphology, which is how words are built from meaningful parts, also improves spelling, and it is the one kind of teaching where some of the gain was found on words that had not been taught. No review found that morphology teaching beats another well-taught programme. And no review can tell us which parts of morphology teaching do the work, so the marks, word sums, families and flows on this site are untested as separate tools.</p>
</div></section>

<section class="about" id="six"><div class="wrap">
<h2>The six reviews and how we read them</h2>
<p>We read each paper in full, text and tables, from a copy Dante got through a library or from the publisher. We did not read the reference lists, or the online supplements of Petersen-Brown and of Colenbrander. Where a number on this page comes from a paper we have not read, the sentence names the review that reports it. A later section adds one thesis and one trial of a single programme, and says how each of those was read.</p>
<div class="rv-scroll"><table class="rv-table">
<thead><tr><th>Review</th><th>What was taught</th><th>Learners</th><th>Studies</th></tr></thead>
<tbody>
<tr><td>Bowers, Kirby and Deacon 2010</td><td>Morphology</td><td>Preschool to grade 8, four languages</td><td>22</td></tr>
<tr><td>Goodwin and Ahn 2010</td><td>Morphology</td><td>Learners with literacy difficulties, kindergarten to grade 12</td><td>17</td></tr>
<tr><td>Galuschka and others 2020</td><td>Spelling</td><td>Learners with dyslexia or a spelling deficit, several languages</td><td>34, of which 28 pooled</td></tr>
<tr><td>Colenbrander and others 2024</td><td>Morphology</td><td>Primary school, taught in English</td><td>28</td></tr>
<tr><td>Petersen-Brown and Kromminga 2024</td><td>Spelling</td><td>Kindergarten to grade 12 in the United States, with and without difficulty</td><td>81</td></tr>
<tr><td>Chandler and others 2025</td><td>Spelling</td><td>Learners with or at risk for learning disabilities, kindergarten to grade 9, taught in English</td><td>59</td></tr>
</tbody></table></div>
<p>The reviews report an effect size, which is the gap between the taught group and the comparison group, counted in standard deviations. On a normal curve an effect of 0.33 puts the average taught learner ahead of about 63 in 100 learners of the comparison group, where no effect would put them ahead of 50. An effect of 0.07 puts them ahead of about 53. Those percentages are our arithmetic and are not in the papers.</p>
</div></section>

<section class="about" id="spelling"><div class="wrap">
<h2>Teaching spelling improves spelling by a small to moderate amount</h2>
<p>The two newest reviews of spelling teaching agree closely, although they pooled different studies and different learners. Chandler and others (2025) found an effect of 0.33 on spelling across 39 group studies of learners with or at risk for learning disabilities. Petersen-Brown and Kromminga (2024) found 0.32 across 43 group studies of learners of all kinds. Chandler and others also found that word reading improved, by 0.25, and that only one kind of spelling teaching carried over to word reading reliably: teaching learners to spell sound by sound (0.45).</p>
<p>Galuschka and others (2020) reported a larger figure, 0.68, for learners with dyslexia or a spelling deficit. Chandler and others give three reasons for the gap. Their own review kept unpublished theses, kept studies whose comparison group was also taught spelling, and left out studies in other languages, and they count 11 of the studies Galuschka pooled as taught in a language other than English. Galuschka and others found signs themselves that studies with weak results had gone unpublished, and they give 0.43 as an adjusted figure for reading and spelling together. So the smaller figures are the safer ones to plan with.</p>
<p>One research team supplied more than half of the effect sizes in Chandler&rsquo;s spelling figure. Without that team&rsquo;s studies the figure is 0.49, so the estimate depends on which studies are counted and is not a fixed quantity.</p>
</div></section>

<section class="about" id="transfer"><div class="wrap">
<h2>Most of the gain is on the words that were taught</h2>
<p>Petersen-Brown and Kromminga (2024) separated tests made of the taught words from tests made of other words. On taught words the effect was 0.64. On words that had not been taught the authors give it as 0.07, which is close to nothing. Of everything they tested, this was the only difference that passed their strictest check. Chandler and others (2025) found the same thing from another side. The approach with the largest effect in their review was whole word study, which is practising the spelling of whole words (0.56), but the authors point out that 98 in 100 of those studies tested the very words that were practised.</p>
<p>This matters for any teacher who is choosing a programme. A learner who can spell this week&rsquo;s list has been shown to learn a list. The reason to teach patterns, parts or rules is that they should help with a word the learner has not met, and so the fair test of a programme is a set of words it did not teach.</p>
<p>Morphology teaching is the one place where the reviews found some of that. Colenbrander and others (2024) found an effect of 0.85 on the spelling of taught words and 0.55 on the spelling of words that had not been taught, from seven studies. For reading the same comparison gave 0.83 and 0.31, and the 0.31 could not be told apart from zero. The authors rate their confidence in the spelling result as low, because the studies were few and their results varied widely.</p>
</div></section>

<section class="about" id="morph"><div class="wrap">
<h2>Morphology teaching improves spelling, and it has not been shown to beat other teaching</h2>
<p>All three morphology reviews found a gain in spelling over ordinary classroom teaching. Bowers, Kirby and Deacon (2010) give 0.49, as a plain average of the studies with no weighting for their size. Goodwin and Ahn (2010) give 0.20 for learners with literacy difficulties, from 11 effect sizes. Colenbrander and others (2024) give 0.38 for primary learners taught in English. Galuschka and others (2020) found 0.80 for morphological teaching of learners with dyslexia or a spelling deficit, and found that phonics, spelling rules and morphology did not differ reliably from one another.</p>
<p>The picture changes when morphology teaching is set against another taught programme, such as one that teaches the sounds in words or the meanings of words. Bowers, Kirby and Deacon found that the spelling gain then fell to 0.05, and the reading gain to 0.05. Fourteen years later Colenbrander and others found 0.07 across 16 studies. Colenbrander and others conclude that there is not enough evidence to say whether morphology teaching is better than other language teaching for reading and spelling. Bowers, Kirby and Deacon read their own result more warmly: the other programmes were established methods, and a new kind of teaching had matched them.</p>
<p>What the reviews support, then, is that morphology is worth including. They do not support a claim that it is better than well-taught phonics, and this site does not make that claim.</p>
<p>The gains do not reach far beyond the word. Colenbrander and others found 0.13 for reading comprehension, which could not be told apart from zero. On published standardized tests of reading and spelling they found 0.11, also not distinguishable from zero, whereas tests the researchers wrote themselves showed more.</p>
</div></section>

<section class="about" id="with"><div class="wrap">
<h2>Morphology with sounds and letters, or morphology alone</h2>
<p>The two reviews from 2010 found that morphology worked better as part of wider teaching. Goodwin and Ahn found no effect when morphology was taught alone (&minus;0.05, from 12 effect sizes) and an effect of 0.36 when it was taught inside a programme that also taught sounds, decoding or spelling. Bowers, Kirby and Deacon found the same direction in most of their comparisons. Colenbrander and others did not find it again: morphology alone gave 0.25 and multi-component teaching 0.17, with no reliable difference. Their review was stricter about what counted, since morphology had to fill at least half of the teaching time.</p>
<p>So the older finding is not settled. What can be said is that no review found a cost to teaching morphology together with sounds and letters, and two found a benefit. Legomorphics is built that way: the steps teach sounds and their spellings first, and the parts of words are taught on top of them.</p>
</div></section>

<section class="about" id="who"><div class="wrap">
<h2>Which learners, and how early</h2>
<p>Bowers, Kirby and Deacon (2010) found larger average effects for less able readers than for whole classes, and they name the problem with that finding themselves: nearly all the less able learners were taught one to one or in small groups, and most of the others as whole classes. Goodwin and Ahn (2010) found gains for learners with learning disabilities, reading disabilities, speech and language difficulties, and for learners of English. Colenbrander and others (2024) found no difference between learners with difficulties (0.19) and unselected learners (0.21). Galuschka and others (2020) did not find that phonics worked better than morphology for younger learners or for weaker spellers, and say that more studies are needed before anyone can say which should come first.</p>
<p>There is very little evidence about beginners. Colenbrander and others found only three studies with learners in their first two years of school. Bowers, Kirby and Deacon had six studies from four groups of children: a preschool group in Norway, a preschool group with speech and language difficulties, and two groups in grades 2 and 3. Whether morphology should be taught from kindergarten is therefore an open question, with good arguments and almost no trials on either side.</p>
</div></section>

<section class="about" id="how"><div class="wrap">
<h2>How long, how many learners, and who teaches</h2>
<p>A few sessions are not enough. Goodwin and Ahn (2010) found no reliable effect below 10 hours of morphology teaching and effects of about 0.3 above it. Colenbrander and others (2024) found the largest effect above 20 hours, though the differences between amounts were not reliable. For spelling teaching in general, Chandler and others (2025) found that the number of minutes did not predict the gain.</p>
<p>Smaller groups did better in two of the spelling reviews, though neither difference was firm. Chandler and others found 0.86 for one to one teaching and 0.26 for small groups in an exploratory comparison. Galuschka and others found the smallest effect for whole classes.</p>
<p>Most of the teaching in these studies was done by researchers. In Chandler&rsquo;s review researchers taught 69 in 100 of the group programmes and teachers 13 in 100. In Colenbrander&rsquo;s, 17 studies were taught by researchers and three by teachers. The numbers on this page are therefore mostly from teaching by people who were trained in the programme and were checking that it was followed.</p>
<p>Spelling Mastery, a scripted programme that mixes sounds, spelling patterns, morphemes and whole words, gave a mean effect of 1.14 across three studies in Chandler&rsquo;s review, all by one research team. We have not read those studies ourselves.</p>
</div></section>

<section class="about" id="swi"><div class="wrap">
<h2>Structured Word Inquiry, the programme closest to this site</h2>
<p>Structured Word Inquiry is the one morphology programme in these reviews that uses the tools this site also uses: word sums, the word matrix, bound bases and word origins. Peter Bowers gave it the name in the classroom study that became the second chapter of his thesis (Bowers 2012), and he took the word matrix and the word sum from Ramsden&rsquo;s <i>Real Spelling</i> (2001), as he cites it. We read that chapter and the thesis&rsquo;s general discussion in full. We know the later trial (Colenbrander, Parsons, Bowers and Davis 2022) only through a tool&rsquo;s account of the full text in the University of Bristol&rsquo;s repository, so its figures here should be checked against the paper before anyone relies on them.</p>
<p>In the first study Bowers himself taught twenty 50-minute lessons to two classes in grades 4 and 5, and two other classes carried on as usual. Learners were given a question, such as why <i>sign</i> has a <i>g</i>, and a set of words that would answer it, and about half of the time went to practice. Afterwards the taught classes were better at finding the base of a word. They were also better at explaining words they had been taught and new words built on bases they had been taught, and no better at words on bases they had not met. The study measured no spelling or reading in that chapter. Bowers lists its limits plainly: the evidence that learners were keen is anecdotal, and because the study did not vary the use of word sums or the matrix, it cannot show that these tools work better than other approaches. Only four classes took part, and the programme&rsquo;s developer was the teacher.</p>
<p>The trial tested the programme in ordinary conditions. In 13 schools around Bristol, the ten weakest spellers in each of grades 3 and 5 were put at random into Structured Word Inquiry or into a comparison programme of comprehension and vocabulary teaching, in groups of about five, for a planned 72 lessons of 20 minutes. Teaching assistants taught both programmes after three days of training in Structured Word Inquiry from Peter Bowers and one day in the other. At the end there was no reliable difference between the two programmes in reading, spelling, vocabulary or comprehension. In grade 3 the Structured Word Inquiry groups spelled better, on taught and on untaught words, and in grade 5 they did not. On reading the taught words, the weakest readers did better in the comparison programme.</p>
<p>The assistants found Structured Word Inquiry much harder to deliver, rating it 3.11 on a four-point scale of difficulty against 1.84 for the comparison, and they felt less sure of themselves teaching it. Observers saw the word sums, matrices and spelling aloud used less well than the rest of the lessons. The authors&rsquo; main explanation for the result is this difficulty: the ideas were new to the assistants, which may have limited the help they could give, above all to the weakest readers, who may have needed plainer and more explicit teaching first. The paper states that Jeffrey Bowers, one of its authors, is Peter Bowers&rsquo;s brother, and that Peter Bowers runs a company that uses the programme.</p>
<p>Chandler and others (2025) summarize this trial and one other, which we have not read, as giving negative results for spelling. The trial&rsquo;s own analysis, as we have it, found no reliable difference overall and an advantage in grade 3. The two may differ because Chandler and others worked from the groups&rsquo; raw scores and the trial adjusted for where each learner started; we cannot settle that without the paper in hand.</p>
</div></section>

<section class="about" id="gaps"><div class="wrap">
<h2>What the reviews cannot tell us</h2>
<p>None of the six can say which parts of morphology teaching produce the gain. Goodwin and Ahn (2010) list sixteen strategies used in their studies, among them affix meanings, building words, word families, word sorts and word matrices, and say they could not separate them. Bowers, Kirby and Deacon (2010) list what each study taught and did not compare the features, because no study had varied them. Colenbrander and others (2024) write that the research shows morphology teaching works and gives very little information about for whom, in what conditions, or which features make it work.</p>
<p>The two spelling reviews cannot say what morphology adds to spelling teaching. Chandler and others (2025) had too few morphology-only studies to analyse and put them in a mixed group. The list of practices that Petersen-Brown and Kromminga (2024) coded has no item for morphology.</p>
<p>Several other things are missing. Few studies tested the learners again later: about one in three in Petersen-Brown&rsquo;s review, and fewer in Colenbrander&rsquo;s. Chandler and others found only three studies that measured writing beyond the single word. Bowers, Kirby and Deacon note that several study authors remarked on how keen the learners were, and that no study had measured it.</p>
</div></section>

<section class="about" id="here"><div class="wrap">
<h2>What follows for this site</h2>
<p>This section is ours. It sets what Legomorphics does beside what the reviews found, and it says where the reviews give no support.</p>
<p>Three things the site does have support. It teaches spelling on purpose, which all three spelling reviews support. It teaches spelling sound by sound from the first step, which is the kind of spelling teaching that carried over to reading in Chandler&rsquo;s review. And it teaches the parts of words together with sounds and letters, which two reviews favoured and none found a cost to.</p>
<p>Four things on the site have no trial behind them. Nobody has tested the marks, which are our own notation. Dante has used them with learners who have severe reading and spelling difficulties, and reports that these learners tell the marks from the letters without effort and are not confused by them; whether the marks improve spelling is not known. Nobody has tested word sums, flows, families or roots as separate tools. The site teaches bound bases, word origins and the spelling changes at a join, and Bowers, Kirby and Deacon show that few studies have taught these. And much of the site can be used from kindergarten, where the trials are fewest.</p>
<p>The Structured Word Inquiry trial bears on the site directly, because the site uses the same tools. In that trial word sums, matrices and word origins did not do better than a comprehension and vocabulary programme for the weakest spellers, and the adults teaching them found the approach hard. Two things follow for us. A page should give the teacher a fixed routine and worked examples, so that the teaching does not depend on how much linguistics the teacher knows. And for the weakest readers the steps, which teach sounds and spellings plainly, come before the families and flows.</p>
<p>Three practical points follow for a teacher using the site. Test on words that were not taught: after a family or a pattern, dictate a few words from it that the learner has not practised, because the reviews show that a score on the practised list says little. Plan on ten hours or more with a part of the site before judging it. And choose the words with care, since most of the gain in every review was on the words taught: a family is worth teaching when its words are ones the learner will need to read and write.</p>
<p>The <a href="invented-spelling.html">article on invented spelling</a> covers the studies of young children&rsquo;s own spellings, which these reviews do not include.</p>
</div></section>

<section class="about" id="sources"><div class="wrap">
<h2>Sources</h2>
<ul class="src">
<li>Peter N. Bowers, John R. Kirby and S. H&eacute;l&egrave;ne Deacon, &ldquo;The Effects of Morphological Instruction on Literacy Skills: A Systematic Review of the Literature,&rdquo; <i>Review of Educational Research</i> 80, no. 2 (2010): 144&ndash;179 (<a href="https://doi.org/10.3102/0034654309359353">doi</a>). Read in full.</li>
<li>Peter N. Bowers, <i>Morphological Instruction in the Elementary Classroom</i>, PhD thesis, Queen&rsquo;s University, Kingston, Ontario, 2012. We read chapter 2 and chapter 4 in full; chapter 3 is the 2010 review above; chapter 1 and the appendices were not read.</li>
<li>Brennan W. Chandler, Jessica R. Toste, Christina Novelli, Derek B. Rodgers and Emily Hardeman, <cite>&ldquo;A Meta-Analytic Review of Spelling Interventions for Students With or At-Risk for Learning Disabilities,&rdquo;</cite> <i>Journal of Learning Disabilities</i> 59, no. 6 (2026): 331&ndash;358, first published 2025 (<a href="https://doi.org/10.1177/00222194251364836">doi</a>). Read in full.</li>
<li>Danielle Colenbrander, Alexa von Hagen, Saskia Kohnen, Signy Wegener, Katherine Ko, Elisabeth Beyersmann, Ali Behzadnia, Rauno Parrila and Anne Castles, &ldquo;The Effects of Morphological Instruction on Literacy Outcomes for Children in English-Speaking Countries: A Systematic Review and Meta-Analysis,&rdquo; <i>Educational Psychology Review</i> 36 (2024): article 119 (<a href="https://doi.org/10.1007/s10648-024-09953-3">doi</a>, open access). Read in full, without its supplements.</li>
<li>Danielle Colenbrander, L. Parsons, Jeffrey S. Bowers and C. J. Davis, <cite>&ldquo;Assessing the Effectiveness of Structured Word Inquiry for Students in Grades 3 and 5 With Reading and Spelling Difficulties: A Randomized Controlled Trial,&rdquo;</cite> <i>Reading Research Quarterly</i> 57, no. 1 (2022): 307&ndash;352 (<a href="https://doi.org/10.1002/rrq.399">doi</a>). Not read as a document: read through a tool&rsquo;s account of the full text of the published version held by the <a href="https://research-information.bris.ac.uk/ws/files/286502520/Full_text_PDF_final_published_version_.pdf">University of Bristol</a>.</li>
<li>Katharina Galuschka, Ruth G&ouml;rgen, Julia Kalmar, Stefan Haberstroh, Xenia Schmalz and Gerd Schulte-K&ouml;rne, &ldquo;Effectiveness of Spelling Interventions for Learners with Dyslexia: A Meta-Analysis and Systematic Review,&rdquo; <i>Educational Psychologist</i> 55, no. 1 (2020): 1&ndash;20 (<a href="https://doi.org/10.1080/00461520.2019.1659794">doi</a>). We read the accepted manuscript.</li>
<li>Amanda P. Goodwin and Soyeon Ahn, &ldquo;A Meta-Analysis of Morphological Interventions: Effects on Literacy Achievement of Children with Literacy Difficulties,&rdquo; <i>Annals of Dyslexia</i> 60 (2010): 183&ndash;208 (<a href="https://doi.org/10.1007/s11881-010-0041-x">doi</a>). Read in full.</li>
<li>Shawna Petersen-Brown and Kourtney R. Kromminga, &ldquo;Systematic Review and Meta-Analysis of the Implementation and Effectiveness of Spelling Instruction and Intervention,&rdquo; <i>Psychology in the Schools</i> 61, no. 8 (2024): 3315&ndash;3338 (<a href="https://doi.org/10.1002/pits.23223">doi</a>). Read in full, without its supplementary table.</li>
</ul>
</div></section>"""
    door_page("spelling-review", "Spelling and morphology: what six reviews found",
              "For teachers: what six reviews of the research found about teaching spelling and morphology, how sure the findings are, and what follows for this site.", body)
