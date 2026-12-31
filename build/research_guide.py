"""How education research works, and where it fails: education-research.html, on the teachers' shelf (24 December 2026).

Dante, 24 December, after reading the review of spelling and morphology ("This all feels like weak science"):
"Provide an introduction to the science of education research, its limits, its pitfalls, its failures and how to
apply and develop empirically based practices." He also asked for effect sizes on bell curves with "digging in the
sand and other non-treatment conditions", and one of the strongest effects in broad educational practice on them.
It is its own page so that the review and the invented spelling article can both point to it; that placement is ours.

How each source was read.
  Read in full (see research/review-notes.md): the reviews named on spelling-review.html.
  Abstract only, from a Consensus search on 24 December 2026: Kraft 2020 and 2023; Lortie-Forgues and Inglis 2019;
  Makel and Plucker 2014; Cheung and Slavin 2016; Slavin and Smith 2009; Nickow, Oreopoulos and Quan 2020 (working
  paper) and 2023 (journal); Bloom, Hill, Black and Lipsey 2008; Suggate 2014; Ehri and others 2001; Hansford 2025.
  Bloom 1984: the opening paragraph only, as the same search returned it, and the two-sigma figure as later papers
  state it. The page says so.
The five questions, the steps for testing a practice in one's own room, and the percentages are ours.

31 December 2026: Dante sent a generated outside review of this page and said to use it "as feedback and fodder".
Taken from it: the five reasons are of two kinds (three change the question, two inflate the number); the Galuschka
gap by who taught was a trend (p = .09, from our notes on the paper read in full) and the reason given for it is a
guess; 0.17 is an average and not a forecast; a shrinking lead is not the same as forgetting; multisensory programs
showed no advantage in five programs, which does not prove they are equal (Hall and others 2023, read in full); the
tutoring line is a reference point and cost matters (Kraft 2020, abstract re-read that day on the Annenberg page);
"a large trial"; ten hours is a rough guide. Not taken: a section on confidence intervals (offered to Dante, not
asked for), the three kinds of knowledge, a new title.
"""
import effect_curves as ec

C = "https://consensus.app/papers/details/"


def write(OUT, door_page, X):
    f_read = ec.figure([
        (0.0, "sand", "No effect. Both groups dug in the sand, so the two curves sit on top of each other."),
        (0.29, "mixed", "Tutoring in school, pooled from randomized trials (Nickow and others 2023)."),
        (0.52, "sand", "Spelling teaching against no spelling teaching (Petersen-Brown and Kromminga 2024)."),
    ], "The grey curve is the comparison group, and the words under it say what that group was doing. The coloured curve is the taught group, moved to the right by the effect size. The dashed line marks tutoring at 0.29 on every figure, as a fixed point to judge the others by.")
    f_cmp = ec.figure([
        (0.52, "sand", "Spelling teaching against a group that got no spelling teaching (Petersen-Brown and Kromminga 2024)."),
        (0.17, "usual", "Spelling teaching against a school&rsquo;s usual teaching or another method (the same review)."),
    ], ec.KEY)
    f_test = ec.figure([
        (0.64, "mixed", "Spelling teaching, tested on the words that were taught (Petersen-Brown and Kromminga 2024)."),
        (0.07, "mixed", "The same teaching, tested on words that were not taught."),
    ], ec.KEY)
    f_who = ec.figure([
        (0.81, "mixed", "Treatments for reading disability taught by the study&rsquo;s own authors (Galuschka and others 2014)."),
        (0.25, "mixed", "The same kinds of treatment taught by teachers."),
    ], ec.KEY)
    f_bloom = ec.figure([
        (2.0, "usual", "One to one tutoring against a conventional class of about 30, in two doctoral studies (as Bloom 1984 is reported)."),
        (0.29, "mixed", "Tutoring across dozens of randomized trials (Nickow and others 2023)."),
        (0.06, "mixed", "The average of 141 large funded trials of school programs (Lortie-Forgues and Inglis 2019)."),
    ], ec.KEY)
    f_fade = ec.figure([
        (0.37, "mixed", "Reading programs, tested at the end of the teaching (Suggate 2014)."),
        (0.22, "mixed", "The same programs, tested about eleven months later."),
    ], ec.KEY)

    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explanations.html">Reasons and sources</a> &middot; Education research</p>
<h1>How education research works, and where it fails</h1>
<p class="lead">This page is for a teacher who is told that a practice is &ldquo;evidence-based&rdquo; and wants to know what that is worth. It explains how a study decides that teaching worked, what an effect size is, and why a published effect is seldom the effect a school should expect. It ends with five questions to ask of any study and a way to test a practice in one&rsquo;s own room.</p>
<p class="lead">The claim of the page is this. Education research can show what kind of teaching tends to help, and it has done so for a few things, such as teaching letter-sound correspondences to beginning and struggling readers. It can rarely show which lesson, which tool or which wording made the difference. The numbers it reports depend on what the comparison group was doing, on who wrote the test and on who did the teaching, and when those three are made strict the numbers shrink, often to less than a third of their size. A smaller number from a stricter test is partly a correction and partly the answer to a harder question, and the page keeps the two apart. A teacher can still use the research, but only by reading past the number to those three things.</p>
</div></section>

<section class="about" id="study"><div class="wrap">
<h2>How a study decides whether teaching worked</h2>
<p>A controlled study has two groups of learners. One group is taught the thing being tested. The other, the comparison group, is not. Both groups take the same test at the end, and the study reports the gap between them. In the best studies a coin toss decides which learner goes into which group, because any other way of choosing can put the keener or the stronger learners on one side.</p>
<p>What the comparison group does in the meantime matters as much as the teaching. There are three common arrangements. In the first, the comparison group gets no teaching on the subject at all: it waits, or does something unrelated. On this site we call that digging in the sand. In the second, the comparison group carries on with the school&rsquo;s usual teaching. In the third, the comparison group is taught a different program with the same care and for the same number of hours. A practice that beats the sandbox has shown that teaching is better than no teaching. Only a practice that beats another well-taught program has shown that it is the better way to teach.</p>
<p>The gap between the groups is reported as an effect size: the difference between the two averages, counted in standard deviations, which is a measure of how spread out the scores are. An effect size of 0 means the groups scored the same. On a normal curve, an effect of 0.29 puts the average taught learner ahead of 61 in 100 learners of the comparison group, where no effect would put them ahead of 50. The percentages on this page are our arithmetic from the normal curve.</p>
{f_read}
<p>The first row is what a study finds when the teaching did nothing. The second is one of the strongest results there is from randomized trials in ordinary schools: tutoring, at 0.29. Nickow and others (2023) pooled the randomized trials of tutoring from preschool to grade 12 and call it one of the most versatile tools available. We have read that review&rsquo;s abstract and not the paper. Its dashed line is on every figure on this page and on the <a href="spelling-review.html">review of spelling and morphology</a>, so that each result can be set beside it. The line is a reference point and no more. What a result is worth also depends on what it costs: a five-minute routine with an effect of 0.15 can be a better use of a school&rsquo;s time than a costly program with an effect of 0.29. That example is ours, and Kraft (2020) argues in his abstract that effects should be weighed against cost and against how widely a program can be run.</p>
</div></section>

<section class="about" id="review"><div class="wrap">
<h2>What a review of many studies adds, and what it loses</h2>
<p>One study of forty learners can come out high or low by chance. A meta-analysis gathers every controlled study on a question, turns each result into an effect size and reports the average. That average is steadier than any one study. A good review also tests whether the result changes with the learners&rsquo; age, the hours of teaching, the kind of test and the kind of comparison group.</p>
<p>The cost is that the average is taken over programs that may share little more than a label. The 53 studies pooled by Hall and others (2023) tested 70 different reading programs. Because of this a review can say that teaching of a certain kind tends to help. It cannot say which part of a program did the work, because the studies almost never changed one part at a time. Bowers, Kirby and Deacon (2010) say this of morphology teaching, and Colenbrander and others (2024) say it again fourteen years later.</p>
<p>A review also inherits the faults of its studies. One research team supplied more than half of the effect sizes in the spelling review by Chandler and others (2025). In the review of spoken language teaching by Donolato and others (2023), the median study had a 22 in 100 chance of detecting the effect the review found, which means most of its studies were too small to see what they were looking for.</p>
</div></section>

<section class="about" id="large"><div class="wrap">
<h2>Five reasons a published effect is not the one a school will get</h2>
<p>The five reasons are of two kinds, and it matters which is which. The first three change the question a study answers: what the comparison group did, who wrote the test and who did the teaching. A study with a stricter version of any of these asks a harder question, so its smaller number and the larger number from an easier study can both be true. The last two inflate the number itself: small studies give unsteady results, and studies that found nothing tend not to be published. Only those two make a published figure wrong.</p>

<h3 class="rv-find">The comparison group was digging in the sand</h3>
<p>Petersen-Brown and Kromminga (2024) sorted spelling studies by what the comparison group did. Against no spelling teaching the effect was 0.52. Against a school&rsquo;s usual teaching or another method it was about 0.17. A school that already teaches spelling is in the second position, so the second number is the nearer guide. Both numbers are true: the first says that teaching spelling beats not teaching it, and the second says how much a new method added to teaching that was already there. The 0.17 is an average over many schools and programs, and it does not forecast what one school will get.</p>
{f_cmp}

<h3 class="rv-find">The researchers wrote the test</h3>
<p>A test written for a study usually samples what the study taught. Cheung and Slavin (2016) looked at 645 studies of school programs and report in their abstract that effects were roughly twice as large on tests made by the experimenters as on independent tests. In the spelling review above, the effect was 0.64 on the words that had been taught and 0.07 on words that had not. The two kinds of test ask different things. A test of the taught words asks whether the learners learned what they were taught, and a test of other words asks whether that learning carried anywhere. A broad standardized test can also be too blunt to show a real gain on what was taught, so a small effect on such a test does not prove that nothing was learned.</p>
{f_test}

<h3 class="rv-find">The people who built the program taught it</h3>
<p>In the randomized trials pooled by Galuschka and others (2014), the effect was 0.81 where the authors of the study did the teaching and 0.25 where teachers did. By the review&rsquo;s own test that gap fell short of the usual bar (p = .09), and the authors warn that their subgroups overlap, so something else about those studies may explain it. A likely reason is that a developer knows the program, believes in it and teaches a small group under good conditions, but the review did not test that reason. What is certain is that a school gets the program without the developer.</p>
{f_who}

<h3 class="rv-find">The studies were small</h3>
<p>Cheung and Slavin (2016) report effects roughly twice as large in small trials as in large ones. Slavin and Smith (2009) found the same in 185 studies of mathematics programs. A small study can be run closely by its authors, and a small study with a disappointing result is easy to leave unpublished.</p>

<h3 class="rv-find">The studies that found nothing were not published</h3>
<p>Cheung and Slavin (2016) report effects roughly twice as large in published articles as in unpublished reports. Reviews can test for this, because small studies with weak results go missing in a pattern. Galuschka and others (2020) found that pattern in spelling studies and lowered their estimate from 0.68 to 0.43. Donolato and others (2023) found it in studies of spoken language teaching, where one correction brought their estimate of 0.27 to about zero.</p>
</div></section>

<section class="about" id="strict"><div class="wrap">
<h2>What happens when the tests are made strict</h2>
<p>Two public bodies, the Education Endowment Foundation in England and the National Center for Education Evaluation in the United States, pay for large randomized trials of school programs, with independent tests and with teachers doing the teaching. Lortie-Forgues and Inglis (2019) gathered 141 of these trials, covering more than 1.2 million learners. The average effect was 0.06, and the range of uncertainty around each result was wide enough that the authors call the trials often uninformative. Kraft (2023) reports that 36 in 100 effect sizes from randomized trials with standardized tests are below 0.05.</p>
<p>Results are also seldom checked by a second team. Makel and Plucker (2014) searched the whole history of the hundred leading education journals and found that 0.13 in 100 articles were replications. Most of those replications agreed with the original study, but fewer agreed when no author of the original was among the authors of the replication.</p>
<p>The lead over the comparison group shrinks with time. Suggate (2014) gathered reading studies that tested learners again, on average eleven months later. The effect was 0.37 at the end of teaching and 0.22 at the later test, and the abstract says that phonics and fluency programs held up less well than comprehension programs. A smaller lead does not have to mean that the taught learners lost what they had learned, because the comparison group may have caught up in the meantime. Most studies never test again: in the reviews of spelling teaching we read, about one in three did.</p>
{f_fade}
<p>Because of all this, Kraft (2020) argues in his abstract that the old rule of thumb from Jacob Cohen, by which 0.2 is small and 0.8 is large, does not fit school programs, where effects that the rule calls small are large beside what most programs achieve in the field. On that view tutoring at 0.29 is a large effect, and it is the reason for the dashed line.</p>
</div></section>

<section class="about" id="failures"><div class="wrap">
<h2>Three cases where practice ran ahead of the evidence</h2>
<h3 class="rv-find">Two-sigma tutoring</h3>
<p>Bloom (1984) reported two doctoral studies at the University of Chicago in which learners taught by a tutor were compared with learners in a conventional class of about 30. The figure taken from that article, and repeated ever since, is that the tutored learners scored two standard deviations higher. We have read only the opening of the article and later accounts of it. Dozens of randomized trials later, the pooled effect of tutoring is 0.29 (Nickow and others 2023). The first version of that same review, a working paper in 2020, gave 0.37.</p>
{f_bloom}
<h3 class="rv-find">Reading and spelling left to be picked up</h3>
<p>For a generation many schools in North America taught reading without systematic teaching of letter-sound correspondences, on the view that children would work the code out from reading and writing. The National Reading Panel&rsquo;s analysis (Ehri and others 2001) found that systematic phonics gave 0.41 on reading over unsystematic phonics or none, and 0.55 when it began by grade 1; we have read its abstract. The <a href="invented-spelling.html">article on invented spelling</a> follows one strand of that period.</p>
<h3 class="rv-find">Treatments sold on a cause</h3>
<p>Coloured overlays and lenses, auditory training and other treatments were sold on a theory of what causes reading difficulty. In randomized trials they gave effects that could not be told apart from zero, and coloured lenses did no better than placebo lenses (Galuschka and others 2014). Programs sold as multisensory showed no advantage over other explicit, systematic programs in the five that Hall and others (2023) could compare. Five programs are too few to prove that the two kinds are equal, and the authors conclude only that there is not enough evidence to require multisensory programs.</p>
</div></section>

<section class="about" id="limits"><div class="wrap">
<h2>What the numbers cannot tell a teacher</h2>
<p>An effect size is an average over a group, and it says nothing certain about one learner. In the Structured Word Inquiry trial the program did about as well as its comparison overall, and the weakest readers did worse in it on one measure. A second limit is that almost no study separates the ingredients of a program, so nobody knows whether the word sums, the matrix or the practice did the work. A third is that few studies measure anything beyond a test score a few weeks later. Bowers, Kirby and Deacon (2010) note that study authors often remarked on how keen the learners were, and that none had measured it. Donolato and others (2023) note that no study in their review measured harm, such as what a child misses when taken out of class for the program.</p>
<p>None of this makes the research useless. A few results have held under strict conditions and across many teams, and they are the ones to build on. But a bare claim that a practice is evidence-based says very little until it comes with the comparison, the test and the teacher.</p>
</div></section>

<section class="about" id="ask"><div class="wrap">
<h2>Five questions to ask of any study or program</h2>
<p>These are ours, drawn from the sections above.</p>
<ol>
<li>Compared with what? Find out whether the comparison group dug in the sand, had usual teaching or had another program taught just as well.</li>
<li>Tested on what? A published test, or the researchers&rsquo; own test of the material they taught?</li>
<li>Who taught it? The people who built it, or teachers and assistants with ordinary training?</li>
<li>How many learners, and were they tested again later?</li>
<li>Has a second team, with no stake in the program, found the same?</li>
</ol>
<p>A program with good answers to all five is rare. One good example of how to ask them is the trial of Structured Word Inquiry by Colenbrander and others (2022), which is set out in the <a href="spelling-review.html#swi">review</a>: it was registered in advance, it used a taught comparison program, teaching assistants did the teaching, and the authors published a result that did not favour the program.</p>
</div></section>

<section class="about" id="own"><div class="wrap">
<h2>Testing a practice in your own room</h2>
<p>A teacher cannot run a large trial, and can still collect evidence that is better than an impression. The steps below are ours. They follow the single-case designs that the spelling reviews count as evidence: Chandler and others (2025) include 20 such studies and Petersen-Brown and Kromminga (2024) include 38.</p>
<ol>
<li>Decide what you will measure before you start, and choose something the learner has not been taught. For spelling, that is a short dictation of words from the pattern that will not be practised.</li>
<li>Measure it two or three times before the teaching begins, so that you know where the learner was and whether they were already improving.</li>
<li>Change one thing. If a new tool and a new routine start in the same week, a gain cannot be traced to either.</li>
<li>Teach for long enough. Two morphology reviews found little below ten hours, though neither fixes a least amount.</li>
<li>Measure again with new unpractised words, and once more a month after the teaching stops.</li>
<li>Write down the result when nothing changed. That is the result that goes missing from the research, and it is worth as much to the next teacher as a gain.</li>
</ol>
<p>Keep such records with the school&rsquo;s own files. Nothing about a learner belongs on a website, and this site collects nothing.</p>
<p>A practice grows into an evidence-based one in stages: reasoning and classroom observation first, then a small controlled study, then a repeat by people who did not invent it, then a trial in ordinary schools with ordinary staff. This site is at the first stage. Its marks, word flows and families rest on my reasoning and on what I have seen with my own learners, and no study has tested them. The <a href="spelling-review.html">review of spelling and morphology</a> sets out what the research supports around them.</p>
</div></section>

<section class="about" id="sources"><div class="wrap">
<h2>Sources</h2>
<p>The reviews by Bowers, Kirby and Deacon, Chandler, Colenbrander, Donolato, Galuschka and Hall and others, and Petersen-Brown and Kromminga, are listed with the way we read each on the <a href="spelling-review.html#sources">review page</a>. The papers below are known to us from their abstracts only, found by a search on 24 December 2026. Each link goes to the publisher, to an open copy, or to a record of the paper.</p>
<ul class="src">
<li>Benjamin S. Bloom, <cite>&ldquo;The 2 Sigma Problem: The Search for Methods of Group Instruction as Effective as One-to-One Tutoring,&rdquo;</cite> <i>Educational Researcher</i>, 1984 (<a href="{C}w:1de2f586-a7bc-4552-9653-5cb7648f7222/">record</a>). Opening paragraph only.</li>
<li>Howard S. Bloom and others, <cite>&ldquo;Performance Trajectories and Performance Gaps as Achievement Effect-Size Benchmarks for Educational Interventions,&rdquo;</cite> <i>Journal of Research on Educational Effectiveness</i>, 2008 (<a href="{C}w:cb21cb23-da2c-429f-a7db-08a2f079ddae/">record</a>). Not cited above; it gives yearly growth in achievement as a yardstick, and we would use it once read.</li>
<li>Alan C. K. Cheung and Robert E. Slavin, &ldquo;How Methodological Features Affect Effect Sizes in Education,&rdquo; <i>Educational Researcher</i>, 2016 (<a href="{C}w:ad140704-9741-4fa2-b676-c53bf4cb6d19/">record</a>; <a href="https://bestevidence.org/2021/02/07/methods-methodological-features-and-effect-sizes/">the authors&rsquo; summary</a>).</li>
<li>Linnea C. Ehri and others, <cite>&ldquo;Systematic Phonics Instruction Helps Students Learn to Read: Evidence from the National Reading Panel&rsquo;s Meta-Analysis,&rdquo;</cite> <i>Review of Educational Research</i>, 2001 (<a href="https://journals.sagepub.com/doi/10.3102/00346543071003393">publisher</a>).</li>
<li>Matthew A. Kraft, &ldquo;Interpreting Effect Sizes of Education Interventions,&rdquo; <i>Educational Researcher</i>, 2020 (<a href="https://annenberg.brown.edu/publications/interpreting-effect-sizes-education-interventions">open copy at Brown University</a>).</li>
<li>Matthew A. Kraft, &ldquo;The Effect-Size Benchmark That Matters Most: Education Interventions Often Fail,&rdquo; <i>Educational Researcher</i>, 2023 (<a href="{C}w:eb9433a1-e1f3-4049-bca1-3c6f9b820445/">record</a>).</li>
<li>Hugues Lortie-Forgues and Matthew Inglis, &ldquo;Rigorous Large-Scale Educational RCTs Are Often Uninformative: Should We Be Concerned?&rdquo; <i>Educational Researcher</i>, 2019 (<a href="https://eprints.whiterose.ac.uk/141754/">open copy at White Rose</a>).</li>
<li>Matthew C. Makel and Jonathan A. Plucker, &ldquo;Facts Are More Important Than Novelty: Replication in the Education Sciences,&rdquo; <i>Educational Researcher</i>, 2014 (<a href="{C}w:d97b7bab-3def-4c7d-8882-34cb411fa45f/">record</a>).</li>
<li>Andre Joshua Nickow, Philip Oreopoulos and Vincent Quan, &ldquo;The Promise of Tutoring for PreK&ndash;12 Learning: A Systematic Review and Meta-Analysis of the Experimental Evidence,&rdquo; <i>American Educational Research Journal</i>, 2023 (<a href="https://journals.sagepub.com/doi/10.3102/00028312231208687">publisher</a>); and the working paper, &ldquo;The Impressive Effects of Tutoring on PreK-12 Learning,&rdquo; National Bureau of Economic Research, 2020 (<a href="https://www.nber.org/papers/w27476">open copy</a>).</li>
<li>Robert E. Slavin and Dewi Smith, &ldquo;The Relationship Between Sample Sizes and Effect Sizes in Systematic Reviews in Education,&rdquo; <i>Educational Evaluation and Policy Analysis</i>, 2009 (<a href="{C}w:a57971ad-c408-4e75-a343-0dbafa007cdd/">record</a>).</li>
<li>Sebastian P. Suggate, &ldquo;A Meta-Analysis of the Long-Term Effects of Phonemic Awareness, Phonics, Fluency, and Reading Comprehension Interventions,&rdquo; <i>Journal of Learning Disabilities</i>, 2014 (<a href="https://doi.org/10.1177/0022219414528540">doi</a>; <a href="https://epub.uni-regensburg.de/35639/">open copy at Regensburg</a>).</li>
</ul>
</div></section>"""
    door_page("education-research", "How education research works, and where it fails",
              "For teachers: how a study decides that teaching worked, what an effect size is, why published effects shrink under strict tests, and how to judge and test a practice.", body)
