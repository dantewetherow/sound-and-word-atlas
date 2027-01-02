# Working on legomorphics.ca

Read this before changing anything. It holds Dante's standing rules for the site, in his words where he gave them. Written 21 December 2026 so that any model or session works to the same rules. README.md says what each build file does.

The redesign (a course in front, the library behind) has its own plan, with who does what and how work is handed between models: `REDESIGN.md`. It is a draft until Dante has read it (27 December).

## The loop for every change

1. `git pull` first. Other sessions commit here too.
2. Change the files in `build/`. Never edit `docs/` by hand: the build writes it.
3. Build: `python3 build/build_site.py build/data/route.json docs --standalone > /tmp/build.log 2>&1`
   (needs `pip install --break-system-packages cmudict beautifulsoup4`).
4. Read the end of the log. It must show:
   - `gloss check | ... all within the rules`
   - `mark check | ... 0 to look at | ... 0 to look at`
   - `style check | ... reviewed and clean: 35 of 35` (the count of flags on other pages may not go up)
5. `python3 build/audit.py docs` must end `0 with flags`.
6. `python3 build/style_check.py docs/<page>.html` on each page you changed: 0 flags, unless the flag was there before.
7. Open the changed page in a browser (Playwright is installed; serve `docs/` with `python3 -m http.server`) at 1280 and 390 wide. Check that it does what was asked, that the page is no wider than the screen at 390, and that there are no page errors.
8. Commit and push every time. Nothing stays local.
9. Update the to-do list the same day (see below).
10. Tell Dante what changed, what you checked, and what you did not check.

If a check fails, fix the cause. Do not add a page to an exemption list to get past a check without saying so to Dante.

## Things that must never happen

- No student data on the site or in a chat.
- UFLI: lesson numbers and our own words only. UFLI's own lists and wording stay off the site.
- Do not take an API key in chat. Do not type passwords, library card numbers or payment details anywhere.
- Never send email for Dante. He sends his own.
- The site tracks nothing. No analytics. Drill tracking and typed sentences stay in the reader's browser for the session.
- Copyright: do not copy Watkins, the OED, Pokorny or Etymonline wholesale. Facts, short attributed phrases, our own words. No pirated OED. The OED licence forbids systematic downloading.
- The LMNŌ sentence-tree draft and the sentence-level primes of Dante's grammar are a separate project. They are not published and not in this repo.

## Sources

- Every claim that is not our own is cited where it is made. Our own readings are marked as ours ("that cut is ours").
- Never cite a source you did not read for that claim. If you read an abstract, a summary or a fetched account, say so on the page or in your report.
- Order of trust for word histories: Watkins 2011 (the online appendix of the American Heritage Dictionary), the OED, Etymonline, Merriam-Webster, the Indo-European Lexicon. Wikipedia alone is not enough.
- Where a source says uncertain or unknown, the page says so and stops.
- A cited research review comes before a new teaching feature (13 December).
- A new root family is checked against Merriam-Webster before it goes up (30 December: "every new family should get this checked before it goes up"). Open the entry for the first word of each group and for any word whose sum is not plain. Where Merriam-Webster gives a different source, or says probably, perhaps or uncertain where the page states the link plainly, the cluster's note says so, and a word sum the entry contradicts comes off. `briefs/06-merriam-webster-check.md` has the method; the notes from the first check of every family are in each family's cluster notes in `build/roots.py`.
- A word sum needs a seam. Look-alike words that are not in the family are labelled as not in the family. Say that a sound changed; do not say one word became another (9 December).

## How the pages are written

Dante's complaint, 19 December: "everything feels like it's being implied and not stated". The fix has six tests:

1. The claim is stated in full in the first two paragraphs.
2. Nothing is pointed at ("this", "that step", "the board") before it has been named. Say which board: the whiteboard or the classroom screen.
3. The reader is told who the page is for.
4. Every abstract noun gets a concrete example, marked as ours if we made it up.
5. The link between two sentences is written out. But, yet, however, because, whereas and so are wanted.
6. No verdict lines ("the criticism is narrow"). Say what was shown and what was not.

Also:

- Plain, direct words. No inflation, no slogans, no coined names, no "the site" as an actor.
- No hushed or mysterious register. `build/style_check.py` lists the flagged words (story, secret, hidden, quiet, magic, unlock, rhyme and others) and what to write instead.
- Not "not X but Y", not "rather than", no -ing clause tacked on the end of a sentence to claim meaning.
- No three short punchy sentences in a row. No one-line paragraphs for effect. Vary sentence length. There is no cap on the length of a teacher sentence.
- No bold lead-in lists on site pages. Descriptive headings, never a question as a heading.
- On the site Dante is "I", and work he and Claude did together is "we" and "ours" (24 December). Do not write "Dante" in page text. His full name stays where a page credits or copyrights something (About, Credits, the footer, "The word flow is Dante Wetherow's").
- Canadian spelling, with "program", not "programme" (24 December), except inside a quoted title. No em dashes. "Learners", not "students". Letters "spell" sounds; they do not "say" them.
- A learner line is 12 words or fewer.

## Sentences for learners: the giggle rule

Test every sentence a learner will read: would a grade 8 boy snicker. Dante, 18 December: "Mom has a wet mop is uncomfortably graphic innuendo. Buns, mops, clams and tan bags are a problem." "If dad has a big log, I quit." "Frogs on logs is fine."

- A thing a person has, gets or holds is *a* or *the* and one noun, with no describing word. Describing words go on the doer only.
- Nothing in or on a person or an animal. People come only after "by" or "with".
- The banned words are a guard for sentences only. A word list may hold any of them (1 January 2027: "We don't need to ban any words in lists, only when we're constructing sentences to avoid uncomfortable constructions"). What is judged in a sentence is how it is built.
- The banned words are in `BANNED` in `build/seed_dog_man.py` (about 65: bun, mop, clam, bag, box, nut, wet, hot, tan, damp, plum, bed, log, yam, fig, pole, stick and others). The build stops on them in the dog-and-man passes. The list does not catch everything: "Mom has a wet mop" passed a word check. Read each sentence.
- Do not generate learner sentences in bulk. 1,080 generated sentences were taken off the site on 19 December for this reason. Sentences are written by hand.
- Words for strong drink are left off pages learners read.

## Marks and word sums

- Mark codes: `build/site_codes.py` (hand codes) and `build/data/auto_codes.json` (made by rule). Units are `c. s. l. b. t. g. k. x. r. e> e0`; `|` is a syllable break and `+` a seam; options follow `;` (`schwa N`, `cup N`, `says N x`, `vault A>B`, `nudge A>B`).
- A hand code you write by analogy is unreviewed until Dante checks it. List every one in your report and on the to-do list.
- A dropped letter is written in brackets: `organiz(e) + er`, `cur(ie) + ium`. A final e drops before -ed and -er (17 December).
- The flow maker adds -s, -ed and -ing forms from a pronouncing dictionary. Check the "Words in it" line of a new flow for words that are not words (golding, glassed) and add them to `NOT_STANDARD` in `build/matrix.py`.

## Where things go

- Legomorphics is its own method (1 January 2027: "I think it needs to be its own method"). The course can be taught alone, so its lessons teach everything a learner needs, the consonant sounds included. A crosswalk to another program is something we build beside it, "with the understanding that the program can be used as a standalone program, but it also allows somebody to have an existing program and to integrate legomorphics into their existing program if they choose". The UFLI crosswalk is the template for others, and the check against the Early Literacy Profile words is kept up.
- A root family: `build/roots.py` (copy a recent one such as `WED` or `REP`), then its group in `BANDS` in `build/doors.py`.
- A prefix or suffix "family": an entry in the Parts dictionary, `build/parts.py` (`MEANS`, `LESSONS`, `SUMS`), like `-ule` and `-ium`.
- A new page: its own file in `build/`, registered in `build/doors.py` (`NAV_GROUPS`, `PAGES`, `MENU_TILES`, `JUMPS`, and the import near the other writers). Page styles go in the page's file and are appended to `build/site.css`.
- What goes with a lesson (its studies, families, tools and notes, and more as the redesign moves it) is in the lesson's own file, `build/lessons/s00_1.py` to `s47.py`. Pages read a lesson through `build/lesson.py` (`record(key)`). A change that only moves data must leave `docs/` the same: after the build, `git status --short docs` prints nothing (27 December).
- The lesson matrix (`build/path.py`, `tools.html`) is the structure under the site, and each row gets a lesson path of stepping stones, built from the first row down; a row's empty cells are filled when the path reaches it (24 December). The alphabet, the vowels and the consonant contrasts are Step 0, parts 1 to 3; steps 1 to 47 keep their numbers; chapters have names and no letters.
- Where teacher material goes, so nothing is written twice (27 December): how to teach a lesson sits on its stone (Board view hides it); why a row is there, what is new in it and when to move on sit on that row's Guide tab; the whole sequence is the lesson matrix in its Scope and sequence view (`tools.html#scope`, read from the steps' own data in `build/path.py`); reasons and evidence stay on the For teachers shelf and are linked from Guide tabs. Do not write a separate teacher curriculum.
- A lesson's guide and stones are written in its lesson file under `path` (see `build/lessons/s00_1.py`); `build/lesson_path.py` draws them. A step whose file has a `path` is drawn as a lesson by `build/build_site.py`: the stones on top, and the step's words cut into three tools a stone can name (`pair` for its contrast pairs, `words` for its own words, `more` for its more words), with its parts and notes under the guide (`notes`). Step 1 is the first (`build/lessons/s01.py`). The lesson path's styles are kept in two places, `CSS` in `build/lesson_path.py` and `build/site.css`; change both.
- On a lesson page the top of each stone is for the learner (its title, its learner line, its tool) and everything under the tool is for the teacher and shows in Details only: the stone's script, then the guide, then a closed "Research and reasons" toggle (`research` in the lesson file), then the teacher's map. The guide is not a tab (27 December: "everything at the top of each stone to be student facing and everything below to be teacher facing").
- A demonstration made for teachers (a slide from a teacher presentation) is not a stone. It goes under the script of the nearest learner stone, as `demos` on that stone in the lesson file, and shows in Details only (1 January 2027; Dante, 31 December: Step 0 "goes at cross purposes for teacher learning and student learning").
- A path's script has three parts headed Show, Together, On their own. Never write "do it" (24 December: "do it is euphemistic").
- A lesson path on a family page: add `lesson` to the family in `build/roots.py` (see `PLEU` and `build/lesson_path.py`), its spelling list in `build/step_lists.py` (`F(...)`) and its check in `build/checks.py`. The check words must not be practised anywhere in the lesson; the build stops if they are. Every sentence is written by hand.
- In the flow view, flows come first and what is said about them comes after (19 December). A search answers where the reader is looking, with the flow at the top (21 December).
- Dante finds stark white and black glaring. Use the site's colour tokens.

## The to-do list

One list, no second copy: the artifact "Legomorphics to-do" at https://claude.ai/artifact/ErGS4JGZUxSPXwDmBxPvmB, database collection `items`. The same day that work finishes or Dante rules on something, tick off, rewrite or add the item. Each item has `section` (`call` for a ruling Dante owes, `do`, `idea`, `parked`), `text`, `note`, `added`, `done`, `doneOn`. A note says what he asked in his words, what was done, and the calls still open for him. A write to an existing item needs its current version.

## Working with Dante

- Push back, and name the weakest point of an idea, his or yours. Do not disown a correct point under pressure.
- Ask what he means before building on a half-stated idea. For a clear request, build it and report.
- Say plainly what you did not check and what you are unsure of. He prefers honest critique to optimism.
- Everything written for him is plain and human: no inflation, no bold-label lists, short.

## Commit trailer

```
Co-Authored-By: <model name> <noreply@anthropic.com>
Claude-Session: <session link>
```
