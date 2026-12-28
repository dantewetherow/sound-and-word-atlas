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
