# The redesign: plan and process

Draft of 27 December 2026. Dante asked for it that evening: "Let's do this redesign. I want you to plan a process for the redesign that utilizes the models most effectively based on my available budget for each model." He has not read it yet. `CLAUDE.md` holds the standing rules and overrides anything here.

## What is being built

The site has grown as an atlas (families, parts, roots) faster than as a course. The redesign puts a course in front and keeps the atlas behind it as a library.

- The course is Step 0 and steps 1 to 47, every lesson the same shape: a Guide tab, stones with a script headed Show, Together, On their own, a spelling list, and a check on words that were not practised, with a stated bar for moving on.
- The library is the Parts dictionary, the families, the word flows, the trees and the collections. Lessons draw on it and search reaches it.
- The reasons are the premise, the reviews and the research guide.

One lesson serves a whole class, a small group and one learner. Four things vary between those settings: where a learner starts, how many sittings a lesson gets, how learners answer (together, in turn, one to one), and how much practice a row offers. The check joins the settings, because learners under the bar on a class check get the same row again in a small group. That link is ours and untested.

Nothing is rebuilt from nothing. The repository, the mark codes, the build's checks and the data stay. Old pages stay reachable and are retired only when a lesson replaces them.

## Who does what

Dante's reading sets the pace. He has about an hour a day, and every script, learner line and sentence is unread until he has read it. No model writes drafts faster than he can read them, and spare budget goes to checking.

| Who | Work | Rule |
|---|---|---|
| Dante | Rulings, reading, teaching the lessons | About an hour a day, one reading packet a day |
| Fable, the lead | Talks with Dante. Writes every brief. Writes by hand everything a learner or teacher reads. Writes hand mark codes. Reads sources and writes cited reviews. Checks every helper's work and pushes. | This work is not handed down to save budget |
| Opus, the second reader | Reads what the lead wrote, cold, against the giggle rule, the six style tests and the sources rule. Reviews the builder's changes. Re-checks cited figures against the notes and PDFs we hold. | Reports flags and changes no learner text |
| Sonnet, the builder | Code that a machine test can pass or fail: moving data, build checks, page templates, print sheets, menus, browser checks at 1280 and 390 | Every task has an exit test |
| Haiku, the checker | Chores with a yes or no answer: run the loop and report, check links, count flags, find spellings | Reports only and commits nothing |

If the model names change, the four roles stay. A session that is not on the lead's model does builder or checker work only, unless Dante says otherwise in that session.

Only the lead has worked on this repository so far. The first task given to each helper is a trial with a hard test.

## How a task is handed off

1. The lead writes a brief in `briefs/` (template below) and starts one helper on it, in its own working copy.
2. The helper reads `CLAUDE.md`, this file and the brief, does the one task, and adds its report to the brief.
3. The lead runs the exit test itself, reads the change, and only then commits and pushes. Helpers do not push.
4. Anything a learner will read goes to the second reader before it goes to Dante.
5. One task goes to one helper, and one phase to one chat. A long chat re-reads itself on every turn and loses detail when it is summarized.

```
Task: one sentence
Helper: sonnet | opus | haiku
Read first: CLAUDE.md, REDESIGN.md, and these files: ...
May change: ...
Must not change: learner sentences, scripts, mark codes, docs/ by hand
Exit test: the command, and what it must print
Report: what changed, what was checked, what was not checked
```

## Budget

Dante's plan shows three meters: the current session, the week across all models, and the week for Fable alone. The week resets on Monday at 9 pm Pacific. Helpers on Sonnet, Opus and Haiku should draw on the all-models meter and leave the Fable meter alone. That is to be confirmed on the first handoff by watching the meters.

- The lead's share goes to judgement: rulings, briefs, learner text, sources, the last check. If the Fable meter runs short in a week, learner text waits for the reset, and code and checks carry on with helpers.
- A large batch of helper work starts early in a session window. No new helper starts when the session meter is high.
- Budget left on the last day of the week is spent on the standing checks below, which need no reading from Dante.
- A task that runs out of budget stops at a commit, and its brief says where it stopped.

Standing checks for spare budget:

- Open every link to a paper and confirm it leads to that paper.
- Re-check every figure on the review pages against the notes in `research/` and the PDFs held.
- Load every page at 1280 and 390 wide and list page errors and sideways scroll.
- Read old pages against the six style tests and report, changing nothing.
- List in one place every hand mark code that Dante has not reviewed.
- Read the "Words in it" line of every flow for words that are not words.

## The phases

Each phase ends with a test. A phase starts when the one before it has passed, except where noted.

### Phase 0. Rulings and the pattern

Dante rules by tap on four things: which setting the course is tried in first; whether it is a companion to a school's phonics program or a program by itself; one name for each thing (lesson, stone, check; the Flow family against the word flow; the lesson matrix against a word matrix); and the rule for what follows a check. He reads Step 0, parts 1 to 3, and corrects them. His corrections are written into `CLAUDE.md` before another row is written, since Step 0 is the pattern for 47 more.

Done when the rulings are in `CLAUDE.md` and on the to-do list, and Step 0 is marked read.

Sorted on 1 January 2027, at Dante's word, so the redesign waits on as little as possible. The to-do list had 49 open calls. Two stayed as calls: whether the course is a companion to a school's phonics program or a program by itself, and his read of Step 0. He ruled on the first the same day: "I think it needs to be its own method." The course can be taught alone, and crosswalks (UFLI first, as the template) let a school with a program of its own fit legomorphics into it. So the lessons teach the consonant sounds, Step 0 sits in front of Step 1, and j and qu need taught words in an early step. The rule is in `CLAUDE.md`. For the others a default was taken and written on the item, for him to overturn. The defaults that bear on this plan: the course is tried first in his own small groups; the names lesson, stone, check, word flow and lesson matrix stay; after a check a learner at the bar goes on, a learner under it gets the same row again in a small group, and a learner under it twice goes back to the row where the missed pattern was taught; a lesson names what it teaches that is not a spelling; and no more slides of the first presentation become stones. These are defaults and not his rulings, so none of them is in `CLAUDE.md`. One default was replaced by his ruling the same day: the banned words guard sentences only, and a word list may hold any of them.

### Phase 1. One record for each lesson

A lesson's data sat in eight places: `build/data/route.json` (words, marks, contrast, parts), `build/data/more_words.json`, `build/path.py` (studies, families, tools, notes), `build/step_lists.py` and `build/lists.py` (the spelling lists), `build/checks.py` (their checks), `build/doors.py` (chapters and jumps) and `build/data/ufli_crosswalk.json`.

How it is done (settled 27 December, when the work began):

- `build/lesson.py` is the one reader. `record(key)` gathers everything about a lesson. New pages ask it and nothing else.
- Each lesson has a file of its own, `build/lessons/s00_1.py` to `s47.py`, holding a dict named `LESSON`. Python, so that a hand-written script can run over several lines and a ruling can be noted beside the line it governs.
- The data moves into those files one field at a time. Each move is one brief, and its test is that the build writes the same `docs/` as before (`git status --short docs` prints nothing).
- Old pages that walk the list of steps are not rewritten. They are handed the same list as before, made from the lesson files in one place.

Done on 27 December by the lead: the reader; the lesson files; the studies, families, tools, notes and list names moved out of `build/path.py`; the lesson matrix and the row on each step page reading from the record.

Done on 27 December by a helper (brief 01): the step's own fields (title, band, words, contrast, marks, kernel, parts, page in Carney, and the move and research on some steps) moved out of `route.json`; readers get the list from `lesson.steps()`. `route.json` keeps the introduction, the bands and the notes.

Done on 27 December by a helper (brief 02): each step's extra words and contrast pairs (`more`, once `build/data/more_words.json`) and its UFLI lesson numbers and our note (`ufli`, once the `map` in `build/data/ufli_crosswalk.json`); readers get them from `lesson.more()` and `lesson.ufli_map()`. The crosswalk file keeps what is about the whole crosswalk.

Done on 27 December by a helper (brief 03): each step's spelling list (`spelling`, once in `build/step_lists.py` and `build/lists.py`) and its check (`spelling_check`, once in `build/checks.py`). The family lists, `say-pay-lay`, `hap` and their checks are not lessons and stay where they were. The check for step 15's list stays in `build/lists.py` (`CHECKS`), because its shape is not the shape of the others.

Done on 27 December by the lead: the guide and stones of Step 0's three parts (`path`, once in `build/letters.py` and `build/path.py`), each stone a dict with its learner line and its Show, Together and On their own script. That is the shape a stone takes in every lesson file from Step 1 on. The shared control words for the checks are kept once, in `build/lesson.py`, and a lesson's check names the set it uses.

Not moved: the check for step 15's list, which has a shape of its own and stays in `build/lists.py`; the family lists and checks, which belong to the library.

Phase 1 passed its test on 27 December: after every move the build wrote the same `docs/`, and the lists and checks compared equal character for character. Three helper tasks on Sonnet (briefs 01 to 03) each passed on the first run and each took about three minutes.

Done when a lesson's file holds everything about the lesson and the build writes the same `docs/` as before. Dante reads a half page on what a record holds. This phase needs none of his rulings and runs alongside Phase 0.

### Phase 2. What each lesson teaches

The steps do not record which sounds and spellings each one brings in. The builder writes a script that proposes them from each step's words. The lead drafts the list for all 47 steps, and Dante corrects it in one sitting. The builder then adds a build check that a lesson's words use only what has been taught, with a short list of words learned whole. The check's first report goes to the lead and Dante, who move a word or list it as an exception.

Done on 27 December: the report by rule (`build/units_by_step.py`, `research/units-by-step.md`; a helper, brief 04) and the lead's draft for Dante to correct, with five things for him to rule on (`research/sounds-by-step-draft.md`). The draft's main finding is that most single consonants are never taught on a word, and j and qu are in no taught word. The build check waits for his corrections. On 1 January 2027 the list by rule went onto the site as the New spellings column of Scope and sequence (`tools.html#scope`), labelled as made by rule and not yet corrected; `python3 build/units_by_step.py --write` saves the file it reads, `build/data/new_spellings.json`. For a course taught alone the column showed consonants arriving late (k and r at step 15, x at step 39, z at step 45, j and qu in no taught word). Dante, the same day: "Let's fill the missing consonants and spread them over steps 4 to 6." Done: run, lid and jam at step 4; quit and fox at step 5; kid, van and zip at step 6. Every consonant now has a taught word by step 6. Which word goes at which step was the lead's choice.

Done when the list is corrected and the check passes. The list gives the Sounds column in Scope and sequence, the consonant list on the Guide tab of Step 0, part 3, and the rule for the word bank. Before the site says anything about why this matters, a cited review comes first.

### Phase 3. The lesson page, row by row from Step 1

The builder makes the template that draws a row's tools, list, check and contrast from its record. The lead writes each row's stones and sentences by hand, with earlier words coming back at the start of the lesson. The second reader reads them cold. Dante then reads at most two rows a day. Each chapter ends with a family made from that chapter's words, so the families come in early.

A row is done when the loop in `CLAUDE.md` passes, the second reader has no open flags, and Dante has read it. The record carries the date he read it.

### Phase 4. For a class, a group and one learner

- A bank of twenty or more words for each row, chosen by the rule from Phase 2. The builder makes it, the second reader reads every word against the giggle rule, and Dante reads a sample. Which word source we may use is an open question.
- A printable class check and a one-line paper record for each lesson. The site still saves nothing.
- A one-page plan for each lesson that an assistant can follow, made from the stones.
- A placement by short dictation. A cited review comes first.

Done when Dante has taught one row from these sheets and said what to change.

### Phase 5. The front

Three menus: Teach, Look up, Why. One way in. Old addresses keep working. The front changes when Step 0 and the first chapter are read, so that the first thing a teacher meets is finished. The builder makes it, the checker loads every page at both widths, the lead reads it, and Dante reads the front page and the menus.

### Phase 6. Trying it

Dante teaches rows with his own groups and keeps the paper record. What he finds comes back as rulings. No student data goes into a chat or onto the site.

## What is not known

- Whether Opus, Sonnet and Haiku keep to `CLAUDE.md` on this repository. The first handoffs will show it.
- How a helper's use is counted on the meters.
- How long a row takes Dante to read and correct. Two rows a day is a guess until he has read Step 0.
- Whether one course can serve a class, a group and one learner. Nothing we read tested it.
