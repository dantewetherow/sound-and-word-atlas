"""Spelling and morphology: what the reviews found: spelling-review.html, on the teachers' shelf.

First written 23 December 2026 from six reviews. Rewritten 24 December 2026 after Dante said: "I find the overall
style of the six meta-analyses to be too vague. What are the specifics of the studies, what is ruled out or in as
effective practice and how does this guide the development and use of the site?" and "let's link the studies that
you flag as missing in the review." Each finding is now a heading, followed by the figures and their source, followed
by what the site does about it. The title lost its count because the page now draws on more than six reviews; that
change of title is ours.

How each source was read. Notes on each are in research/review-notes.md.
  Read in full from PDFs Dante sent, text and tables, reference lists not read: Chandler and others 2025;
  Petersen-Brown and Kromminga 2024 (not its supplement); Goodwin and Ahn 2010; Colenbrander and others 2024 (not its
  supplements); Bowers, Kirby and Deacon 2010; Galuschka and others 2020 (accepted manuscript); Hall and others 2023
  (author manuscript); Galuschka and others 2014; Gillespie and Graham 2014; P. Bowers 2012, chapters 2 and 4.
  Read in part: Donolato and others 2023 (abstract, summary, the effects and moderators, the implications).
  The Structured Word Inquiry trial (Colenbrander, Parsons, Bowers and Davis 2022) was first known only through four
  fetched accounts of the Bristol copy. On 31 December 2026 Dante sent the PDF and it was read in full (pages 1 to 25;
  not the result tables of Appendix B). That read corrected the page: the grade 3 lead on taught words was a trend
  (interaction p = .07), the lead on untaught words was reliable (p = .02), the same 28 words were taught in both
  programs, and motivation to read was measured and came out a little higher for Structured Word Inquiry.
  Cited only as another paper reports them, and the page says so each time: Graham and Santangelo 2014, Georgiou and
  others 2021, the Spelling Mastery studies and Berninger and others 1998 (as Chandler reports them); Goodwin and Ahn
  2013 (as Colenbrander reports it); Donegan and Wanzek 2021 (as Hall reports it).
  Abstracts only, found by a Consensus search on 23 December: Ehri and others 2001, Camilli and others 2003, J. Bowers
  2020 (title and the reply's account only), Fletcher and others, Hansford and others 2025, Alfieri and others 2011,
  Stockard and others 2018. The page says so where it lists them.
Links to unread studies: DOIs and ERIC links are copied from the reference lists of Chandler 2025 and Colenbrander
2024 and from Hall's PubMed number; the rest are result links from a web search of 24 December.
The percentages beside effect sizes, the sorting into supported, not supported and untested, and every paragraph
that begins "On this site" are ours.
"""

import effect_curves as ec

CSS = """
/* Spelling and morphology: what the reviews found (23 December 2026, rewritten 24 December) */
.rv-table { width: 100%; border-collapse: collapse; font-size: 0.95rem; }
.rv-table th, .rv-table td { text-align: left; vertical-align: top; padding: 8px 10px; border-bottom: 1px solid var(--line); }
.rv-table th { font-weight: 600; color: var(--soft); font-size: 0.85rem; }
.rv-scroll { overflow-x: auto; }
.rv-table td:first-child { min-width: 11em; }
.src cite { font-style: normal; }
.rv-find { margin-top: 1.6em; }
.rv-here { border-left: 3px solid var(--line); padding-left: 0.9em; }
"""


def write(OUT, door_page, X):
    F = {
      "read": ec.figure([
        (0.07, "mixed", "Spelling teaching, tested on words that were not taught (Petersen-Brown and Kromminga 2024)."),
        (0.33, "mixed", "Reading teaching for learners with or at risk for dyslexia (Hall and others 2023)."),
        (0.93, "mixed", "A writing process taught to learners with learning disabilities (Gillespie and Graham 2014)."),
      ], "The grey curve is the comparison group, and the words under it say what that group was doing: it dug in the sand (no teaching on the subject), it had the school&rsquo;s usual teaching, it had another taught program, or the review pooled comparisons of several kinds. The coloured curve is the taught group, moved by the effect size. The dashed line on every figure is tutoring at 0.29, one of the strongest results from randomized trials in ordinary schools (Nickow and others 2023, of which we have read the abstract)."),
      "spell": ec.figure([
        (0.52, "sand", "Spelling teaching against no spelling teaching (Petersen-Brown and Kromminga 2024)."),
        (0.17, "usual", "Spelling teaching against a school&rsquo;s usual teaching or another method (the same review)."),
      ], ec.KEY),
      "phon": ec.figure([
        (0.33, "mixed", "Reading programs built on letter sounds and decoding, on published tests (Hall and others 2023)."),
        (0.20, "mixed", "Phonics teaching in randomized trials, after the adjustment for unpublished studies (Galuschka and others 2014)."),
      ], ec.KEY),
      "morph": ec.figure([
        (0.49, "usual", "Morphology teaching, effect on spelling, against usual classroom teaching (Bowers, Kirby and Deacon 2010)."),
        (0.05, "other", "Morphology teaching, effect on spelling, against another taught program (the same review)."),
      ], ec.KEY),
      "how": ec.figure([
        (0.93, "mixed", "Learners taught how to carry out a writing process (Gillespie and Graham 2014)."),
        (0.22, "mixed", "Learners given an organizer, cue card or prompt with little or no teaching (the same review)."),
      ], ec.KEY),
      "list": ec.figure([
        (0.64, "mixed", "Spelling teaching, tested on the words that were taught (Petersen-Brown and Kromminga 2024)."),
        (0.07, "mixed", "The same teaching, tested on words that were not taught."),
      ], ec.KEY),
      "alone": ec.figure([
        (0.36, "mixed", "Morphology taught together with sounds, decoding or spelling, for learners with literacy difficulties (Goodwin and Ahn 2010)."),
        (-0.05, "mixed", "Morphology taught alone to the same kind of learner (the same review)."),
      ], ec.KEY),
      "who": ec.figure([
        (0.81, "mixed", "Treatments for reading disability taught by the study&rsquo;s own authors (Galuschka and others 2014)."),
        (0.25, "mixed", "The same kinds of treatment taught by teachers."),
      ], ec.KEY),
    }
    body = """<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explanations.html">Reasons and sources</a> &middot; Spelling and morphology</p>
<h1>Spelling and morphology: what the reviews found</h1>
<p class="lead">This page is for a teacher or a learning assistance teacher who wants to know what the research supports before using a spelling or morphology program, this one included. We read nine reviews in full and a tenth in part. Each review pools the controlled studies on a question and reports an average effect. We also read the thesis in which Structured Word Inquiry was named, and the one large trial of it. That English spelling keeps the parts of words in view is a fact about the writing system, and <a href="premise.html">The premise of legomorphics</a> gives examples. Whether a given way of teaching those parts helps learners is a separate question, and it is the question this page is about.</p>
<p class="lead">The reviews support five practices: teaching spelling on purpose, teaching letter-sound correspondences and decoding to weak readers, having learners spell the words they are learning to read, adding the parts of words to that teaching, and showing a learner how, practising with them, and then having them work on their own. The reviews do not support memorized word lists as a route to spelling new words, morphology in place of sound-and-letter teaching, a tool handed over without teaching, or programs chosen by a learner&rsquo;s diagnosis. Nobody has tested word sums, families, roots or any notation as separate tools in teaching, and that includes the marks and the word flows on this site. The word matrix has been tested once by itself, in an experiment on what undergraduates remember, which is described near the end of the page.</p>
<p class="lead">Every figure on this page is an average with limits, and a separate page, <a href="education-research.html">How education research works, and where it fails</a>, explains how such figures are made and why they shrink under strict tests.</p>
</div></section>

<section class="about" id="six"><div class="wrap">
<h2>The reviews and how we read them</h2>
<p>We read each of the first nine papers below in full, text and tables, from a copy I got through a library or from the publisher. We did not read their reference lists or online supplements. We read Donolato and others in part: the summary, the effects, and the authors&rsquo; implications. Where a number on this page comes from a paper we have not read, the sentence names the review that reports it, and the paper is listed with a link near the end of the page. We chose these reviews ourselves, from searches and from what each review cited, and we did not follow a fixed method of searching, so there may be reviews we have missed.</p>
<div class="rv-scroll"><table class="rv-table">
<thead><tr><th>Review</th><th>What was taught</th><th>Learners</th><th>Studies</th></tr></thead>
<tbody>
<tr><td>Bowers, Kirby and Deacon 2010</td><td>Morphology</td><td>Preschool to grade 8, four languages</td><td>22</td></tr>
<tr><td>Goodwin and Ahn 2010</td><td>Morphology</td><td>Learners with literacy difficulties, kindergarten to grade 12</td><td>17</td></tr>
<tr><td>Galuschka and others 2014</td><td>Any treatment for reading disability</td><td>Children and adolescents reading below the 25th percentile, several languages, randomized trials only</td><td>22</td></tr>
<tr><td>Gillespie and Graham 2014</td><td>Writing</td><td>Grades 1 to 12 with learning disabilities</td><td>43</td></tr>
<tr><td>Galuschka and others 2020</td><td>Spelling</td><td>Learners with dyslexia or a spelling deficit, several languages</td><td>34, of which 28 pooled</td></tr>
<tr><td>Hall and others 2023</td><td>Reading</td><td>Kindergarten to grade 5, with or at risk for dyslexia, taught in English</td><td>53</td></tr>
<tr><td>Donolato and others 2023, read in part</td><td>Spoken language</td><td>Ages 2 to 18 with language disorder, autism and other conditions</td><td>38</td></tr>
<tr><td>Colenbrander and others 2024</td><td>Morphology</td><td>Primary school, taught in English</td><td>28</td></tr>
<tr><td>Petersen-Brown and Kromminga 2024</td><td>Spelling</td><td>Kindergarten to grade 12 in the United States, with and without difficulty</td><td>81</td></tr>
<tr><td>Chandler and others 2025</td><td>Spelling</td><td>Learners with or at risk for learning disabilities, kindergarten to grade 9, taught in English</td><td>59</td></tr>
</tbody></table></div>
<p>The reviews report an effect size, which is the gap between the taught group and the comparison group, counted in standard deviations. On a normal curve an effect of 0.33 puts the average taught learner ahead of about 63 in 100 learners of the comparison group, where no effect would put them ahead of 50. The figure shows three of the results from this page drawn that way. The percentages are our arithmetic and are not in the papers.</p>
[[fig:read]]
<p>An effect size always depends on what the comparison group was doing. Against a group that was taught nothing on the subject, a program looks strong. Against a group that was taught something else well, the same program looks weaker. Each figure below therefore says what it was measured against wherever the review says so. A comparison group that got no teaching on the subject is labelled as having dug in the sand.</p>
</div></section>

<section class="about" id="in"><div class="wrap">
<h2>Practices the reviews support</h2>

<h3 class="rv-find">Spelling taught on purpose beats spelling left to chance</h3>
<p>Petersen-Brown and Kromminga (2024) found an effect of 0.52 where spelling teaching was compared with no spelling teaching, and about 0.17 where it was compared with a school&rsquo;s usual teaching or with another method. Their overall figure across 43 group studies was 0.32. Chandler and others (2025) found 0.33 across 39 group studies of learners with or at risk for learning disabilities, and in about half of those studies the comparison group was also being taught spelling. One research team supplied more than half of Chandler&rsquo;s effect sizes, and without that team the figure is 0.49.</p>
[[fig:spell]]
<p>Galuschka and others (2020) reported a larger figure, 0.68, for learners with dyslexia or a spelling deficit. They found signs that studies with weak results had gone unpublished and give 0.43 as an adjusted figure for reading and spelling together, so the smaller figures are the safer ones to plan with.</p>
<p class="rv-here">On this site, spelling is taught from the first step: a learner goes from the sounds of a word to the letters that spell them. A school that already teaches spelling well should expect the smaller figure, about 0.17, from adding any new method, this one included.</p>

<h3 class="rv-find">Letter-sound correspondences and decoding, taught in order, help weak readers</h3>
<p>Hall and others (2023) pooled 53 studies of 6,053 learners in kindergarten to grade 5 who were at or below the 25th percentile. All but one of the programs taught word reading through letter sounds and decoding. The effect on published reading tests was 0.33, and it was 0.44 for awareness of sounds, 0.34 for word reading and spelling, 0.25 for reading text and 0.26 for comprehension. Galuschka and others (2014) took randomized trials only and counted only tests that were not made of the taught material. Phonics teaching gave 0.32 on reading from 29 comparisons and 0.34 on spelling from 10, and it was the only kind of treatment whose effect was reliably above zero. After an adjustment for studies that may have gone unpublished the reading figure was 0.20.</p>
[[fig:phon]]
<p class="rv-here">On this site, nothing replaces a school&rsquo;s systematic phonics program. The steps teach sounds and their spellings in order and can run beside such a program. A learner who cannot yet decode starts with the steps. Word parts are not held back until the steps are finished, because the steps teach the common endings themselves: <i>-s</i>, <i>-ing</i> and <i>-ed</i> come in at step 13, in words such as <i>gets</i>, <i>going</i> and <i>played</i>. What waits until a learner can decode is the families, the bound bases and the roots.</p>

<h3 class="rv-find">Learners who spell the words they are learning to read gain more in reading</h3>
<p>In Hall and others (2023), programs that taught spelling together with word reading gave 0.37 on reading, and programs that taught word reading without spelling gave 0.23. The difference was reliable when tested alone and was no longer reliable once hours, grade and the other features were in the same analysis. Chandler and others (2025) found that spelling teaching improved word reading by 0.25, and that only one kind of spelling teaching did so reliably: spelling a word sound by sound (0.45).</p>
<p class="rv-here">On this site, a teacher using a step should have learners spell the step&rsquo;s words as well as read them, in the same lesson. The marks show the sounds of a word in order, which is the sound-by-sound route.</p>

<h3 class="rv-find">The parts of words are worth adding to sound-and-letter teaching</h3>
<p>All three morphology reviews found a spelling gain over ordinary classroom teaching: 0.49 in Bowers, Kirby and Deacon (2010), a plain average with no weighting for the size of each study; 0.20 in Goodwin and Ahn (2010), for learners with literacy difficulties, from 11 effect sizes; and 0.38 in Colenbrander and others (2024), for primary learners taught in English. Colenbrander and others also separated taught words from untaught words. The spelling effect was 0.85 on taught words, from six studies, and 0.55 on words that had not been taught, from seven. For reading the same review found 0.83 on taught words and 0.31 on untaught words, and the 0.31, from three studies, could not be told apart from zero. So spelling is the one place in all of these reviews where a gain on untaught words was found. The authors rate their confidence in it as low, because the studies were few and their results varied widely.</p>
<p>Goodwin and Ahn found that morphology worked inside a wider program. Where it was taught together with sounds, decoding or spelling the effect was 0.36, from 67 effect sizes. Colenbrander and others did not find that difference again (0.25 for morphology alone and 0.17 for multi-component teaching), and their review counted a study only if morphology filled at least half of the teaching time.</p>
<p class="rv-here">On this site, the parts of words are taught on top of the steps. The families, word sums and flows are there for the gain on untaught words that Colenbrander and others found, and no study has tested whether these particular tools produce it.</p>

<h3 class="rv-find">Showing how, practising together and handing over is the strongest result we read</h3>
<p>Gillespie and Graham (2014) reviewed the teaching of writing to learners with learning disabilities, and measured the quality of what the learners wrote. Where the teacher modelled a way of planning, drafting or revising and the learners practised it until they could use it alone, the effect was 1.09, from 15 studies. The authors then set every study in which learners were taught how to carry out a writing process (0.93) beside every study in which learners were only given an organizer, a cue card or a prompt (0.22, which could not be told apart from zero). This review is about composing and not about spelling, so it bears on how to teach and says nothing about what to teach.</p>
[[fig:how]]
<p class="rv-here">On this site, a matrix, a flow or a set of marks is a tool of the same kind as an organizer. It should be taught with a model, practice with the teacher, and a point at which the learner works alone. Not every page here gives that routine yet.</p>

<h3 class="rv-find">More hours and an earlier start go with larger gains</h3>
<p>In Hall and others (2023) each added hour of teaching went with a small added gain, about 0.1 for every 50 hours, and the programs averaged 55 hours. Kindergarten to grade 2 gave 0.36 and grades 3 to 5 gave 0.16, a difference that was not reliable with only eight studies of the older grades. Goodwin and Ahn (2010) found no reliable effect below 10 hours of morphology teaching and about 0.3 above it. Colenbrander and others (2024) found 0.14 below 10 hours and 0.54 above 20, again not a reliable difference. For spelling teaching, Chandler and others (2025) found that the number of minutes did not predict the gain.</p>
<p class="rv-here">On this site, a teacher should not judge the parts of words on a few lessons. Two reviews found little below ten hours, so ten hours is a rough guide, although neither review fixes a least amount.</p>

<h3 class="rv-find">One scripted program that mixes sounds, patterns, morphemes and whole words did well</h3>
<p>Chandler and others (2025) report a mean effect of 1.14 for Spelling Mastery, a Direct Instruction program, across three studies of learners with learning disabilities. All three were by one research team, with 28 to 42 learners each. We have not read those studies.</p>
<p>The same review put together the programs that taught several kinds of knowledge about words at once, such as sounds, letter patterns and word parts. Those programs gave 0.43 on spelling and 0.10 on word reading. Word parts were taught in 18 in a hundred of the programs in the review, which was too few to analyse alone, so the review cannot say how much of the 0.43 came from them.</p>
<p class="rv-here">On this site, the teaching mixes sounds, letter patterns and word parts, so it belongs with the programs that gave 0.43, and it has not itself been tested. The result for Spelling Mastery is a reason to give teachers fixed routines with the wording worked out, and it is not evidence for this site&rsquo;s own materials.</p>
</div></section>

<section class="about" id="out"><div class="wrap">
<h2>Practices that were tested and not supported</h2>

<h3 class="rv-find">Memorized word lists improve the listed words and little else</h3>
<p>Whole word study, which is practising the spelling of whole words, had the largest spelling effect in Chandler and others (2025), 0.56. The authors point out that 98 in 100 of those studies tested the very words that were practised, and they set the figure beside Galuschka and others (2020), where memorization gave 0.22 on standardized spelling tests, not reliably above zero. Petersen-Brown and Kromminga (2024) separated the two kinds of test across all spelling teaching: 0.64 on words that were taught and 0.07 on words that were not. Of everything they tested, this was the only difference that passed their strictest check.</p>
[[fig:list]]
<p class="rv-here">On this site, a drill that is scored only on its own words has shown that a learner learned those words. After a family or a pattern, a teacher should dictate a few words from it that the learner has not practised. The drills here do not yet build that check in.</p>

<h3 class="rv-find">Morphology in place of sound-and-letter teaching showed no gain for learners with difficulties</h3>
<p>In Goodwin and Ahn (2010), where morphology was taught alone to learners with literacy difficulties, the effect was &minus;0.05, from 12 effect sizes. Hall and others (2023) found that adding morphology or vocabulary to word-reading teaching for learners with or at risk for dyslexia made no measurable difference to reading (0.34 with and 0.33 without), and only a fifth of those programs had any morphology in them. Neither result proves that morphology taught alone does nothing. A figure near zero from 12 effect sizes leaves room for a small gain or a small loss.</p>
[[fig:alone]]
<p class="rv-here">On this site, the families are an addition for a learner who can already decode the words in them. They are not a way in for a learner who cannot.</p>

<h3 class="rv-find">Morphology teaching matched other well-taught programs and did not beat them</h3>
<p>Bowers, Kirby and Deacon (2010) found that against another taught program, mostly one that taught the sounds or the meanings of words, the spelling gain from morphology teaching was 0.05 and the reading gain 0.05. Fourteen years later Colenbrander and others (2024) found 0.07 across 16 studies, and they conclude that there is not enough evidence to say whether morphology teaching is better than other language teaching for reading and spelling. They found 0.13 for reading comprehension and 0.11 on published standardized tests of reading and spelling, and neither could be told apart from zero.</p>
[[fig:morph]]
<p class="rv-here">On this site, the claim is that morphology is worth including. The site does not claim that it is better than well-taught phonics.</p>

<h3 class="rv-find">A tool handed over without teaching did close to nothing</h3>
<p>This is the 0.22 from Gillespie and Graham (2014), set out above: organizers, cue cards and prompts given to learners with little or no teaching in how to use them.</p>
<p class="rv-here">On this site, a word matrix projected on the classroom screen without a taught routine should be expected to do about as much.</p>

<h3 class="rv-find">Treatments aimed at a supposed cause of reading difficulty are not confirmed</h3>
<p>In the randomized trials pooled by Galuschka and others (2014), auditory training, coloured overlays and lenses, and a drug gave effects that could not be told apart from zero, each from two to five comparisons. Coloured lenses showed an effect only against untreated groups and none against placebo lenses. Hall and others (2023) found that programs describing themselves as multisensory gave 0.20 and the others 0.34, with no reliable difference and only five such programs, and they write that there is not enough evidence to require multisensory programs over other explicit, systematic ones.</p>
<p class="rv-here">On this site, we do not describe the marks as multisensory teaching, and we claim nothing for them on those grounds.</p>

<h3 class="rv-find">Sorting learners by diagnosis did not change what worked</h3>
<p>Hall and others (2023) found the same size of effect for learners with or at risk for dyslexia as three earlier reviews had found for struggling readers in general, and they raise the question of whether learners with dyslexia need teaching of a different kind from other struggling readers. Donolato and others (2023), which we read in part, found that teaching of spoken language gave 0.24 for children with developmental language disorder and 0.29 for children with autism, with no reliable difference by diagnosis, age or severity.</p>
<p class="rv-here">On this site, no page is written for a diagnosis. A learner starts at the step whose words they cannot yet read and spell.</p>

<h3 class="rv-find">Programs look weaker when their developers are not the teachers</h3>
<p>In Galuschka and others (2014) the effect was 0.81 where the study&rsquo;s authors did the teaching and 0.25 where teachers did. In Colenbrander and others (2024) it was 0.35 for researchers and 0.22 for teachers, from only three teacher-taught studies. Researchers taught 69 in 100 of the group programs in Chandler and others (2025). Petersen-Brown and Kromminga (2024) found no difference by who taught.</p>
[[fig:who]]
<p class="rv-here">On this site, what I see when I teach my own system to my own learners is developer-taught teaching, and should be read with that in mind.</p>

<h3 class="rv-find">Group size gave no consistent result</h3>
<p>Chandler and others (2025) found 0.86 for one to one spelling teaching and 0.26 for small groups, in a comparison they call exploratory. Hall and others (2023) found 0.30 and 0.20 for reading, with no reliable difference. Galuschka and others (2014) found the reverse, 0.21 one to one and 0.38 in groups.</p>
</div></section>

<section class="about" id="swi"><div class="wrap">
<h2>Structured Word Inquiry, the program closest to this site</h2>
<p>Structured Word Inquiry is the one morphology program in these reviews that uses the tools this site also uses: word sums, the word matrix, bound bases and word origins. Peter Bowers gave it the name in the classroom study that became the second chapter of his thesis (Bowers 2012), and he took the word matrix and the word sum from Ramsden&rsquo;s <i>Real Spelling</i> (2001), as he cites it. We read that chapter and the thesis&rsquo;s general discussion in full. We also read the later trial (Colenbrander, Parsons, Bowers and Davis 2022) in full, apart from the tables of results in its second appendix.</p>
<p>In the first study Bowers himself taught twenty 50-minute lessons to two classes in grades 4 and 5, and two other classes carried on as usual. Learners were given a question, such as why <i>sign</i> has a <i>g</i>, and a set of words that would answer it, and about half of the time went to practice. Afterwards the taught classes were better at finding the base of a word. They were also better at explaining words they had been taught and new words built on bases they had been taught, and no better at words on bases they had not met. The study measured no spelling or reading in that chapter. Bowers lists its limits plainly: the evidence that learners were keen is anecdotal, and because the study did not vary the use of word sums or the matrix, it cannot show that these tools work better than other approaches. Only four classes took part, and the program&rsquo;s developer was the teacher.</p>
<p>The trial tested the program in ordinary conditions. In 13 schools around Bristol, every child in grades 2 and 4 was given a test of spelling made-up words, and the ten lowest scorers in each grade at each school were invited to take part the next year, when they were in grades 3 and 5. There were 270 of them, and 240 were tested at the end. They were put at random into Structured Word Inquiry or into a comparison program, which taught the meanings of words and ways of working out the meaning of a text and taught nothing about the parts of words. The groups had about five children and were planned to have 72 lessons of 20 minutes over a school year. The same 28 words were taught in both programs. Teaching assistants taught both, after three days of training in Structured Word Inquiry from Peter Bowers and one day in the other program.</p>
<p>At the end the paper reports little evidence of an overall difference between the two programs in reading, spelling, vocabulary or understanding of text. It reports four smaller results. In grade 3 the Structured Word Inquiry groups spelled untaught words better than the comparison groups, and that difference was reliable; in grade 5 there was none. On taught words the grade 3 scores went the same way, and the authors call that a trend and not a reliable difference, because the test for it fell short of the usual bar (p = .07). On reading the taught words, the children who had started as the weakest readers did better in the comparison program, and those who had started stronger did better in Structured Word Inquiry. And on a questionnaire the children in Structured Word Inquiry rated their wish to read a little higher, mostly in grade 3. The authors say that rise was very small and that the assistants themselves gave out the questionnaire in lesson time, so the children may have answered to please them.</p>
<p>The assistants found Structured Word Inquiry much harder to deliver. Nineteen of the 26 answered a questionnaire, and they rated it 3.11 on a four-point scale of difficulty against 1.84 for the comparison, and felt less sure of themselves teaching it. Observers rated the parts of a lesson that belong to Structured Word Inquiry at 3.18 out of 4 on average, and lowest of all the children&rsquo;s own use of spelling aloud (2.79) and of the matrix (2.98). The teaching itself was patchy in both programs: the assistants returned attendance sheets for only 42 in a hundred of the lessons, the assistants at four schools said they gave fewer than three quarters of the lessons, and one school left the trial part way through because it felt the teaching was not helping the children&rsquo;s phonics. The authors&rsquo; main explanation for the result is this difficulty: the ideas were new to the assistants, which may have limited the help they could give, above all to the weakest readers, who may have needed plainer and more explicit teaching first. The paper states that Jeffrey Bowers, one of its authors, is Peter Bowers&rsquo;s brother, and that Peter Bowers runs a company that uses the program.</p>
<p>Chandler and others (2025) summarize this trial and one other, which we have not read, as giving negative results for spelling. The trial&rsquo;s own analysis found little difference overall and an advantage on untaught words in grade 3. The trial&rsquo;s table of raw scores suggests why the two accounts differ. At the end the Structured Word Inquiry groups scored lower than the comparison groups on every spelling test, and they had also scored lower on every one at the start. The trial&rsquo;s analysis allows for where each child started, and a comparison of the end scores alone does not. We have not checked how Chandler and others made their calculation, so that explanation is ours.</p>
<p class="rv-here">On this site, two things follow from the trial. A page should give the teacher a fixed routine and worked examples, so that the teaching does not depend on how much linguistics the teacher knows. And for the weakest readers the steps, which teach sounds, spellings and the common endings plainly, come before the families and flows.</p>
</div></section>

<section class="about" id="gaps"><div class="wrap">
<h2>What nobody has tested</h2>
<p>No review can say which parts of morphology teaching produce the gain. Goodwin and Ahn (2010) list sixteen strategies used in their studies, among them affix meanings, building words, word families, word sorts and word matrices, and say they could not separate them. Bowers, Kirby and Deacon (2010) list what each study taught and did not compare the features, because no study had varied them. All of their studies taught affixes, eight of 21 taught bases, and few taught bound bases, word origins or the spelling changes at a join. Colenbrander and others (2024) write that the research shows morphology teaching works and gives very little information about for whom, in what conditions, or which features make it work.</p>
<p>One experiment has tested the word matrix by itself, and it was a test of memory with no teaching in it. Ng, Bowers and Bowers (2022) asked undergraduates at a British university, 62 in a first experiment and 64 in a second, to study a set of words and then write down all they could remember. Some saw the words in plain lists, some in a matrix that grouped words sharing an affix, and some in a matrix that grouped words sharing a base. In the second experiment the undergraduates recalled 28 in a hundred of the words from the plain lists, 59 from the affix matrix and 71 from the base matrix. In both experiments the lead of the base matrix over the affix matrix was clear on the second round of testing and was not reliable on the first. The authors say that a result with adults in controlled conditions may not hold for children in a classroom. We add three limits. Nothing was taught, and neither spelling nor reading was measured. The words were written down straight after studying them, so the experiment says nothing about what is remembered a week later. And the paper states that Peter Bowers, one of its authors, runs a company where he uses Structured Word Inquiry; Jeffrey Bowers, another, is an author of the trial described above.</p>
<p>The two newest spelling reviews cannot say what morphology adds to spelling teaching. Chandler and others (2025) had too few morphology-only studies to analyse and put them in a mixed group. The list of practices that Petersen-Brown and Kromminga (2024) coded has no item for morphology.</p>
<p>There is very little evidence about beginners. Colenbrander and others found only three studies with learners in their first two years of school. Bowers, Kirby and Deacon had six studies from four groups of children: a preschool group in Norway, a preschool group with speech and language difficulties, and two groups in grades 2 and 3.</p>
<p>Few studies tested the learners again later: about one in three studies in Petersen-Brown&rsquo;s review, and fewer in Colenbrander&rsquo;s, where the later tests came one week to two months after the teaching. Chandler and others found only three studies that measured writing beyond the single word, and Gillespie and Graham (2014) found no spelling study that measured the quality of learners&rsquo; writing. Bowers, Kirby and Deacon note that several study authors remarked on how keen the learners were, and that no study had measured it.</p>
<p class="rv-here">On this site, four things have no trial behind them. Nobody has tested the marks, which are our own notation. I have used them with learners who have severe reading and spelling difficulties, and these learners tell the marks from the letters without effort and are not confused by them; whether the marks improve spelling is not known. Nobody has tested word sums, flows, families or roots as separate tools in teaching. The word flows are built around a base, as the matrix in the memory experiment was, so that experiment bears on them and is not a test of them. The site teaches bound bases, word origins and the spelling changes at a join, which are the features the studies have taught least. And much of the site can be used from kindergarten, where the trials are fewest.</p>
</div></section>

<section class="about" id="here"><div class="wrap">
<h2>What follows for this site, in one place</h2>
<p>This section is ours. It gathers the paragraphs above that begin &ldquo;On this site&rdquo; into a list a teacher can work from.</p>
<ol>
<li>A learner who cannot yet decode starts with the steps, which teach sounds, their spellings and, from step 13, the common endings. The families, bound bases and roots are an addition for later.</li>
<li>Learners spell the words they are reading, in the same lesson.</li>
<li>After a family or a pattern, dictate a few words from it that the learner has not practised. A score on the practised list says little.</li>
<li>Teach each tool: show, practise together, then have the learner work alone. A matrix or a flow that is only shown should be expected to do little.</li>
<li>Use a fixed routine, so that the lesson does not depend on how much linguistics the adult knows.</li>
<li>Choose families whose words the learner will need to read and write, because most of the gain in every review was on the words taught.</li>
<li>Do not judge the parts of words on a few lessons. Ten hours is a rough guide, and no review fixes a least amount.</li>
<li>Treat the marks, word sums, flows and roots as untested. The reviews support including morphology, and they say nothing for or against these tools.</li>
</ol>
<p>The <a href="invented-spelling.html">article on invented spelling</a> covers the studies of young children&rsquo;s own spellings, which these reviews do not include.</p>
</div></section>

<section class="about" id="unread"><div class="wrap">
<h2>Studies named on this page that we have not read</h2>
<p>Each of these is cited above only as another paper reports it, or is a study we would need in order to say more. The links go to the publisher or to an open record.</p>
<ul class="src">
<li>Steve Graham and Tanya Santangelo, <cite>&ldquo;Does Spelling Instruction Make Students Better Spellers, Readers, and Writers? A Meta-Analytic Review,&rdquo;</cite> <i>Reading and Writing</i> 27 (2014): 1703&ndash;1743 (<a href="https://doi.org/10.1007/s11145-014-9517-0">doi</a>). The review built to compare spelling teaching with none. Chandler and others report its spelling figure as 0.54.</li>
<li>Amanda P. Goodwin and Soyeon Ahn, &ldquo;A Meta-Analysis of Morphological Interventions in English: Effects on Literacy Outcomes for School-Age Children,&rdquo; <i>Scientific Studies of Reading</i> 17, no. 4 (2013): 257&ndash;285 (<a href="https://doi.org/10.1080/10888438.2012.689791">doi</a>). Colenbrander and others report its figures as 0.32 overall and 0.30 for spelling.</li>
<li>G. K. Georgiou, R. Savage, K. Dunn, P. Bowers and R. Parrila, &ldquo;Examining the Effects of Structured Word Inquiry on the Reading and Spelling Skills of Persistently Poor Grade 3 Readers,&rdquo; <i>Journal of Research in Reading</i> 44, no. 1 (2021): 131&ndash;153 (<a href="https://doi.org/10.1111/1467-9817.12325">doi</a>). The second Structured Word Inquiry study in Chandler&rsquo;s review.</li>
<li>V. W. Berninger and seven others, &ldquo;Early Intervention for Spelling Problems: Teaching Functional Spelling Units of Varying Size with a Multiple-Connections Framework,&rdquo; <i>Journal of Educational Psychology</i> 90, no. 4 (1998): 587&ndash;605 (<a href="https://doi.org/10.1037/0022-0663.90.4.587">doi</a>). This one study supplied 111 of the 229 spelling effect sizes in Chandler&rsquo;s review.</li>
<li>The three Spelling Mastery studies in Chandler&rsquo;s review: C. Darch and R. G. Simpson, <i>Research in Rural Education</i> 7, no. 1 (1990): 61&ndash;70 (<a href="https://eric.ed.gov/?id=EJ418893">ERIC record</a>); C. Darch, S. Kim, S. Johnson and H. James, <i>Journal of Instructional Psychology</i> 27, no. 1 (2000): 15&ndash;26; C. Darch, R. C. Eaves, D. A. Crowe, K. Simmons and A. Conniff, <i>Journal of Direct Instruction</i> 6, no. 1 (2006): 1&ndash;16 (<a href="https://eric.ed.gov/?id=EJ755191">ERIC record</a>).</li>
<li>R. E. Donegan and J. Wanzek, &ldquo;Effects of Reading Interventions Implemented for Upper Elementary Struggling Readers: A Look at Recent Research,&rdquo; <i>Reading and Writing</i> 34, no. 8 (2021): 1943&ndash;1977 (<a href="https://pubmed.ncbi.nlm.nih.gov/34720414/">PubMed record</a>). Hall and others cite it for an effect of 0.09 on standardized tests of foundational skills in grades 4 and 5.</li>
</ul>
<p>Two wider questions come up beside this one: whether phonics beats whole language, and whether direct teaching beats inquiry. A search on 23 December 2026 found the reviews below. We have read only their abstracts, so what is said of each is what its abstract says.</p>
<ul class="src">
<li>Linnea C. Ehri and others, <cite>&ldquo;Systematic Phonics Instruction Helps Students Learn to Read: Evidence from the National Reading Panel&rsquo;s Meta-Analysis,&rdquo;</cite> <i>Review of Educational Research</i>, 2001 (<a href="https://journals.sagepub.com/doi/10.3102/00346543071003393">publisher</a>). Systematic phonics against unsystematic phonics or none: 0.41 on reading, 0.55 when begun by grade 1 and 0.27 after.</li>
<li>Gregory Camilli and others, &ldquo;Teaching Children to Read: The Fragile Link Between Science and Federal Education Policy,&rdquo; <i>Education Policy Analysis Archives</i>, 2003 (<a href="https://epaa.asu.edu/index.php/epaa/article/view/243">open access</a>). A reanalysis of the same studies: 0.24 for systematic phonics, 0.29 for language activities and 0.40 for tutoring.</li>
<li>Jeffrey S. Bowers, &ldquo;Reconsidering the Evidence That Systematic Phonics Is More Effective Than Alternative Methods of Reading Instruction,&rdquo; <i>Educational Psychology Review</i>, 2020 (<a href="https://link.springer.com/article/10.1007/s10648-019-09515-y">publisher</a>). We have not read its abstract. The reply below describes it as a review of 12 meta-analyses which argues that the evidence for systematic phonics over the alternatives is weak. Its author is an author of the Structured Word Inquiry trial above.</li>
<li>Jack M. Fletcher and others, &ldquo;A Commentary on Bowers (2020) and the Role of Phonics Instruction in Reading,&rdquo; <i>Educational Psychology Review</i> (<a href="https://discovery-pp.ucl.ac.uk/id/eprint/10113101">open copy at University College London</a>). The reply: explicit phonics is well supported as part of a full reading program, and the better question is how to combine the parts.</li>
<li>Nathaniel Hansford and others, &ldquo;An Exploratory Quantitative Analysis of Research on Balanced Literacy and Structured Literacy,&rdquo; <i>Discover Education</i>, 2025 (<a href="https://link.springer.com/article/10.1007/s44217-025-00922-8">publisher</a>). Structured literacy programs 0.43; balanced literacy programs 0.19, with a range that includes zero.</li>
<li>Louis Alfieri and others, &ldquo;Does Discovery-Based Instruction Enhance Learning?&rdquo; <i>Journal of Educational Psychology</i>, 2011 (<a href="https://researchinnovation.kingston.ac.uk/en/publications/does-discovery-based-instruction-enhance-learning-2/">record</a>). Explicit teaching beat discovery without help by 0.38, and discovery with feedback, worked examples and prompts to explain beat other teaching by 0.30. None of its studies is named as a spelling study in the abstract.</li>
<li>Jean Stockard and others, &ldquo;The Effectiveness of Direct Instruction Curricula: A Meta-Analysis of a Half Century of Research,&rdquo; <i>Review of Educational Research</i>, 2018 (<a href="https://scholarsbank.uoregon.edu/items/9c5db747-52be-4bd8-8771-b05d0f7c0b01/full">open record</a>). 328 studies of the scripted Direct Instruction programs, with positive effects in reading, language and spelling. The abstract gives no single figure.</li>
</ul>
</div></section>

<section class="about" id="sources"><div class="wrap">
<h2>Sources</h2>
<ul class="src">
<li>Peter N. Bowers, John R. Kirby and S. H&eacute;l&egrave;ne Deacon, &ldquo;The Effects of Morphological Instruction on Literacy Skills: A Systematic Review of the Literature,&rdquo; <i>Review of Educational Research</i> 80, no. 2 (2010): 144&ndash;179 (<a href="https://doi.org/10.3102/0034654309359353">doi</a>). Read in full.</li>
<li>Peter N. Bowers, <i>Morphological Instruction in the Elementary Classroom</i>, PhD thesis, Queen&rsquo;s University, Kingston, Ontario, 2012. We read chapter 2 and chapter 4 in full; chapter 3 is the 2010 review above; chapter 1 and the appendices were not read.</li>
<li>Brennan W. Chandler, Jessica R. Toste, Christina Novelli, Derek B. Rodgers and Emily Hardeman, <cite>&ldquo;A Meta-Analytic Review of Spelling Interventions for Students With or At-Risk for Learning Disabilities,&rdquo;</cite> <i>Journal of Learning Disabilities</i> 59, no. 6 (2026): 331&ndash;358, first published 2025 (<a href="https://doi.org/10.1177/00222194251364836">doi</a>). Read in full.</li>
<li>Danielle Colenbrander, Alexa von Hagen, Saskia Kohnen, Signy Wegener, Katherine Ko, Elisabeth Beyersmann, Ali Behzadnia, Rauno Parrila and Anne Castles, &ldquo;The Effects of Morphological Instruction on Literacy Outcomes for Children in English-Speaking Countries: A Systematic Review and Meta-Analysis,&rdquo; <i>Educational Psychology Review</i> 36 (2024): article 119 (<a href="https://doi.org/10.1007/s10648-024-09953-3">doi</a>, open access). Read in full, without its supplements.</li>
<li>Danielle Colenbrander, Liam Parsons, Jeffrey S. Bowers and Colin J. Davis, <cite>&ldquo;Assessing the Effectiveness of Structured Word Inquiry for Students in Grades 3 and 5 With Reading and Spelling Difficulties: A Randomized Controlled Trial,&rdquo;</cite> <i>Reading Research Quarterly</i> 57, no. 1 (2022): 307&ndash;352 (<a href="https://doi.org/10.1002/rrq.399">doi</a>). Open access; there is also a <a href="https://research-information.bris.ac.uk/ws/files/286502520/Full_text_PDF_final_published_version_.pdf">copy at the University of Bristol</a>. Read in full on 31 December 2026, apart from the tables of results in its second appendix.</li>
<li>Enrica Donolato, Enrico Toffalini, Kristin Rogde, Anders Nordahl-Hansen, Arne Lerv&aring;g, Courtenay Norbury and Monica Melby-Lerv&aring;g, &ldquo;Oral Language Interventions Can Improve Language Outcomes in Children with Neurodevelopmental Disorders: A Systematic Review and Meta-Analysis,&rdquo; <i>Campbell Systematic Reviews</i> 19, no. 4 (2023): e1368 (<a href="https://doi.org/10.1002/cl2.1368">doi</a>, open access). Read in part: the abstract, the plain language summary, the effects and moderators, and the implications.</li>
<li>Katharina Galuschka, Elena Ise, Kathrin Krick and Gerd Schulte-K&ouml;rne, &ldquo;Effectiveness of Treatment Approaches for Children and Adolescents with Reading Disabilities: A Meta-Analysis of Randomized Controlled Trials,&rdquo; <i>PLoS ONE</i> 9, no. 2 (2014): e89900 (<a href="https://doi.org/10.1371/journal.pone.0089900">doi</a>, open access). Read in full.</li>
<li>Katharina Galuschka, Ruth G&ouml;rgen, Julia Kalmar, Stefan Haberstroh, Xenia Schmalz and Gerd Schulte-K&ouml;rne, &ldquo;Effectiveness of Spelling Interventions for Learners with Dyslexia: A Meta-Analysis and Systematic Review,&rdquo; <i>Educational Psychologist</i> 55, no. 1 (2020): 1&ndash;20 (<a href="https://doi.org/10.1080/00461520.2019.1659794">doi</a>). We read the accepted manuscript.</li>
<li>Amy Gillespie and Steve Graham, <cite>&ldquo;A Meta-Analysis of Writing Interventions for Students With Learning Disabilities,&rdquo;</cite> <i>Exceptional Children</i> 80, no. 4 (2014): 454&ndash;473 (<a href="https://doi.org/10.1177/0014402914527238">doi</a>). Read in full.</li>
<li>Amanda P. Goodwin and Soyeon Ahn, &ldquo;A Meta-Analysis of Morphological Interventions: Effects on Literacy Achievement of Children with Literacy Difficulties,&rdquo; <i>Annals of Dyslexia</i> 60 (2010): 183&ndash;208 (<a href="https://doi.org/10.1007/s11881-010-0041-x">doi</a>). Read in full.</li>
<li>Colby Hall, Katlynn Dahl-Leonard, Eunsoo Cho, Emily J. Solari, Philip Capin, Carlin L. Conner, Alyssa R. Henry, Lysandra Cook, Latisha Hayes, Isabel Vargas, Cassidi L. Richmond and Karen F. Kehoe, <cite>&ldquo;Forty Years of Reading Intervention Research for Elementary Students with or At Risk for Dyslexia: A Systematic Review and Meta-Analysis,&rdquo;</cite> <i>Reading Research Quarterly</i> 58, no. 2 (2023): 285&ndash;312 (<a href="https://doi.org/10.1002/rrq.477">doi</a>). We read the author manuscript in full.</li>
<li>Melvin M. R. Ng, Peter N. Bowers and Jeffrey S. Bowers, &ldquo;A Promising New Tool for Literacy Instruction: The Morphological Matrix,&rdquo; <i>PLoS ONE</i> 17, no. 1 (2022): e0262260 (<a href="https://doi.org/10.1371/journal.pone.0262260">doi</a>, open access). Read in full from the copy in PubMed Central, without its appendices.</li>
<li>Shawna Petersen-Brown and Kourtney R. Kromminga, &ldquo;Systematic Review and Meta-Analysis of the Implementation and Effectiveness of Spelling Instruction and Intervention,&rdquo; <i>Psychology in the Schools</i> 61, no. 8 (2024): 3315&ndash;3338 (<a href="https://doi.org/10.1002/pits.23223">doi</a>). Read in full, without its supplementary table.</li>
</ul>
</div></section>"""
    for k, v in F.items():
        body = body.replace("[[fig:" + k + "]]", v)
    assert "[[fig:" not in body
    door_page("spelling-review", "Spelling and morphology: what the reviews found",
              "For teachers: what ten reviews of the research found about teaching spelling and morphology, which practices they support and which they do not, and what follows for this site.", body)
