# Brief 04. A report of which spelling units first appear at each step

Helper: sonnet. Written by the lead, 27 December 2026. This is the first piece of Phase 2 in `REDESIGN.md`. It is a report only: it changes no page and no data.

## Why

The steps do not record which sounds and spellings each one brings in. The lead will draft that list for Dante to correct, and needs a first proposal made by rule from the words each step teaches. The site already has, for every marked word, a mark code that splits the word into its units (a consonant, a short vowel, a long vowel, a team, an r-controlled unit, a silent e and so on). So the proposal can be read from the codes.

## Read first

`CLAUDE.md` (the section "Marks and word sums"), `REDESIGN.md` (Phase 2), `build/lesson.py`, `build/legomorphic_words.py` (how a code is parsed into units and what each unit kind means), `build/known_codes.py` and `build/site_codes.py` (where a word's code comes from; `known_codes.all_codes` is how `build_site.py` gets them), and how `build/build_site.py` looks up the code for a step's word.

## Task

Write `build/units_by_step.py`, a script that prints a report and, with `--write`, saves it as `research/units-by-step.md`. It imports from the build and changes nothing else.

1. For each lesson in teaching order (`lesson.steps()`), take the step's `words` (the words the lesson is taught on). Keep the step's extra words (`lesson.more()`, both `words` and the words inside `pairs`) apart: they are a second column, never mixed into the first.
2. For each word, get its mark code the same way the step pages do, and split it into units. A unit is its kind and its letters, for example a short vowel spelled `a`, a team spelled `ai`, a consonant spelled `th`. Use the parser the build already has; do not write a second one. If a word has no code, list it under "no code" for that step and go on.
3. For each step, report the units that appear in its taught words and in no earlier step's taught words: kind, letters, and the first word that shows it. Then, in a second column, the units that appear in its extra words and in no taught word up to and including this step.
4. At the top of the report say, in plain words, what a reader is looking at, that it is made by rule from the mark codes, that it is a proposal for the lead and not a statement about what a step teaches, and what it cannot see (a unit kind tells how a spelling is marked, which is not always one sound; Step 0 teaches letters and is not in the list of steps).
5. At the bottom, list: every unit kind with a count and one plain-words gloss taken from the parser's own comments or names (if you cannot find what a kind means, say so and do not guess); and every word with no code.

The report is for a teacher-facing draft later, but this file itself is working material. Write its few sentences plainly: Canadian spelling, no em dashes, "learners" and not "students", letters "spell" sounds.

## May change

New files only: `build/units_by_step.py` and `research/units-by-step.md`. And this brief (the report).

## Must not change

Any existing file. Anything in `docs/`. Do not push.

## Exit test

```
python3 build/units_by_step.py | head -40          # prints the report
python3 build/units_by_step.py --write && ls -la research/units-by-step.md
python3 build/build_site.py build/data/route.json docs --standalone > /tmp/build.log 2>&1; tail -5 /tmp/build.log
git status --short            # must show only the two new files and this brief
python3 build/audit.py docs   # must end "0 with flags"
```

## When done

Commit on your own branch with the trailer below, and add a report under the last line: what the script does, the totals (steps, taught words, words with no code, distinct units), three or four things in the output that look surprising or wrong to you, what you checked and what you did not, and anything in the brief that was wrong or unclear.

```
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBe5YS3G1aEsWeRdQiXfd5
```

## Report

Written by Claude Sonnet 5.6, 28 December 2026 (UTC).

`build/units_by_step.py` reads each step's taught words (`lesson.record(n)["words"]`) and extra words (`lesson.more()`), gets each word's code by repeating the merge order in `build_site.py`, splits it with `legomorphic_words.parse`, and lists the units that are new. `--write` saves `research/units-by-step.md`. A word with two readings (the, live, to, produce, conduct) gives the units of both codes, because the step page draws both. Letters are compared in lower case, so I and i are one unit. A unit listed again in the second column is marked with the step where it was first listed.

Totals: 47 steps; 505 taught words (487 different); 1135 extra words (997 different); 0 words with no code; 148 different units in taught words, and 24 more only in extra words.

Things that look surprising or wrong:

1. 26 of the 148 units are consonant groups coded as one unit (st, bl, scr, nd, ns and others), against 19 single consonant letters. They are not new spellings. The lead will probably want them split or dropped. I kept them because the brief asks for the parser's units.
2. Step 8 lists "silent e with vault" and, through the same word, the vault appears one step before step 9 teaches it. It comes from the second reading of *live* ("a live show") in `site_codes.VARIANTS`.
3. Step 5 lists "bare vowel e" from the weak reading of *the*. The same effect could follow any word with two readings.
4. The vowel letters give little: step 28 (open and closed in longer words), 30, 38 and 44 bring no new unit, because those steps teach something the unit kinds do not record (syllables, schwa, suffixes).
5. r-controlled `re` first appears at step 43 in *nature* (`g.tu r.re`), so the -ture ending is split in a way a teacher may not expect.
6. Single consonants arrive by accident of the word lists: k is first taught at step 15 (*make*) although step 4's extra words use it.

Checked: ran every command of the exit test (the build ends with all checks passing, `git status` shows only the new files and this brief, the audit ends "0 with flags"). Separately, drew every taught and extra word with the script's codes and found all 1646 drawings, character for character, in the built step pages. Read these codes against the report by hand: I, it, pin, would, have, live, the, gym, nature, sure, announce, hockey, cousin, design; they agree.

Not checked: whether any mark code is itself right; the glosses for the kinds are my short rewording of the parser's comments; the contrast lines' words are not read.

About the brief: it was clear. One limit: `build_site.py` cannot be imported without building the site, so the order in which codes are merged is now written in two places. If it changes there, this script has to change too.
