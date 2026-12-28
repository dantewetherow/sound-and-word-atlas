# Brief 03. Move each step's spelling list and its check into its lesson file

Helper: sonnet. Written by the lead, 27 December 2026. Briefs 01 and 02 are the pattern: read both reports first. This move is harder than those two, because the data is Python code and not JSON.

## Read first

`CLAUDE.md`, `REDESIGN.md` (Phase 1), `briefs/01-route-steps.md` and `briefs/02-more-words-and-ufli.md` with their reports, `build/lesson.py`, `build/step_lists.py`, `build/lists.py` (lines 1 to 210), `build/checks.py`, one lesson file.

## What is there now

- `build/step_lists.py` has 44 calls `L.append(S(n, principle, words, contrast, build, use, check, notes, build_h=..., listen=..., more_links=...))`, one for each step that has no hand-made list, then 17 calls `L.append(F(slug, ...))` for families. `STEP_LISTS = L`.
- `build/lists.py` starts with a literal `LISTS = [ ... ]` of five complete dicts, in this order: `open-or-closed` (step 1), `say-pay-lay`, `hap`, `the-e-drops` (step 15), `this-that-then` (step 35). Then `LISTS += step_lists.STEP_LISTS`.
- `build/checks.py` has `DATA`, a dict from a list's slug to a tuple of seven things: feature question, look-for, taught words, transfer, limit, control, invented. Its keys are the five named lists that have a check, then `step-02` onward, then `family-...`.

## Task

Move the list and the check of each of the 47 steps into that step's lesson file. Family lists, family checks, `say-pay-lay` and `hap` are not lessons and stay where they are.

1. Before changing anything, run the build and confirm `git status --short docs` prints nothing. Then save, outside the repository, a record of the data as it is now: `repr()` of `lists.LISTS` (the whole list, in order) and `repr()` of `list(checks.DATA.items())`. Import `doors` first, then `lists`, `checks`: importing `lists` first fails with a circular import.
2. With a script kept outside the repository, add to each step's `LESSON` dict:
   - `"spelling"`: for the 44 steps with an `S(...)` call, a dict of that call's arguments by name (`principle`, `words`, `contrast`, `build`, `use`, `check`, `notes`, and `build_h`, `listen`, `more_links` only where the call gives them). For steps 1, 15 and 35, the complete dict from `lists.py` as it is, every key.
   - `"spelling_check"`: a dict with the keys `feature`, `look`, `taught`, `transfer`, `limit`, `control`, `invented`, holding the seven things of that step's `DATA` entry, in that order.
   Get the values by evaluating the source (the `ast` module), never by retyping. Tuples stay tuples and lists stay lists. Place the two keys after `ufli` and before `studies`, `families`, `tools`, `notes`, `list`.
3. In `build/lesson.py` add what the old files need to rebuild their data from the lesson files without importing `doors`, `path` or `lists` (they must stay importable early, like `steps()`).
4. In `build/step_lists.py`, replace the 44 `S(...)` calls with a loop that makes the same 44 lists, in the same order, from the lesson files. Leave `S`, `F` and the family calls as they are. In `build/lists.py`, the three step lists come from the lesson files; `say-pay-lay` and `hap` stay as literals; the order of `LISTS` must be exactly what it was. In `build/checks.py`, the step entries of `DATA` come from the lesson files; the other entries stay as literals; the key order of `DATA` must be exactly what it was (page order depends on it).
5. Update the table in the docstring of `build/lesson.py`, the Phase 1 section of `REDESIGN.md`, the "A lesson path on a family page" and lists lines of `README.md` if they say where a step's list or check is kept, and line 42 of `README.md`, which still says the `parts` of a step are in `route.json` (they are in the lesson files).

## May change

`build/lessons/*.py`, `build/lesson.py`, `build/step_lists.py`, `build/lists.py`, `build/checks.py`, `REDESIGN.md` (Phase 1 only), `README.md` (only lines about where this data is kept), this brief (the report).

## Must not change

Any value: every sentence, word, look-for and note moves exactly as it is, including HTML entities such as `&rsquo;`. Do not correct, reword or reorder anything, even if a sentence looks wrong to you: list it in your report. Anything in `docs/` by hand. `CLAUDE.md`. Do not push.

## Exit test

```
python3 build/build_site.py build/data/route.json docs --standalone > /tmp/build.log 2>&1; tail -5 /tmp/build.log
git status --short docs        # must print nothing
python3 build/audit.py docs    # must end "0 with flags"
python3 build/lesson.py | tail -1    # must print "50 lessons | with a list 47 | with a check 47 | a list and no check: none"
grep -c "^L.append(S(" build/step_lists.py    # must print 0
```

And the data comparison: after your change, `repr(lists.LISTS)` and `repr(list(checks.DATA.items()))` must equal the records you saved in step 1, character for character. Put the result in the report.

The build log must still show `all within the rules`, `0 to look at | ... 0 to look at` and `reviewed and clean: 35 of 35`. If the exit test cannot be passed, do not weaken it. Put things back as they were and report what stopped you.

## When done

Commit on your own branch with the trailer below, and add a report under the last line: what changed, what you checked, what you did not check, and anything in the brief that was wrong or unclear.

```
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBe5YS3G1aEsWeRdQiXfd5
```

## Report

The task is done and the exit test passes.

### What changed

- The 47 step lists are now `"spelling"` in `build/lessons/s01.py` to `s47.py`, and 46 checks are `"spelling_check"` (not step 15; see below). A script outside the repository read the old values with `ast` and wrote them with `repr`, after `ufli` and before `studies`, `families`, `tools`, `notes` and `list`.
- `build/lesson.py` has `spelling(n)` and `spelling_check(n)` (a new copy each call), and two tuples, `LIST_ORDER` and `CHECK_KEYS`. Docstring table updated.
- `LIST_ORDER` is needed because the old order of the calls is not step order (27 to 32 come before 16, and 42 before 41), and page order depends on it.
- `step_lists.py` makes the 44 lists in a loop. `lists.py` places steps 1, 15 and 35 from the lesson files. `checks.py` takes its step entries from them. `say-pay-lay`, `hap` and the families stay as literals.
- Docstrings of `step_lists.py`, `lists.py` and `checks.py`, `REDESIGN.md` Phase 1, and three lines of `README.md` (the `lists.py` line twice, and the `parts` sentence on line 42) updated.

### What I checked

Build before any change: `git status --short docs` printed nothing. After:

```
$ python3 build/build_site.py build/data/route.json docs --standalone > /tmp/build.log 2>&1; tail -5 /tmp/build.log
wrote docs | words 492 marked 492 | search records 8719 | pages with breadcrumbs 381
gloss check | 1761 glosses, 334 parts, all within the rules
mark check | 2184 hand-checked codes, 0 to look at | 3254 rule-made, 0 to look at | 1198 checked against word sums
style check | 603 pages, 34 flags on 18 pages (docs/style-audit.json) | reviewed and clean: 35 of 35
parts split | parts.html 4478 KB to 412 KB | 573 entries and 103 flows load when opened
$ git status --short docs
(nothing)
$ python3 build/audit.py docs | tail -1
audit | 603 pages, 0 with flags | sources 0, rhetoric 0, headings 0, bold lead-ins 0
$ python3 build/lesson.py | tail -1
50 lessons | with a list 47 | with a check 47 | a list and no check: none
$ grep -c "^L.append(S(" build/step_lists.py
0
```

The data, `repr()` saved before the change and compared with `cmp` after it (`doors` imported first):

```
lists identical (143907 bytes)      lists.LISTS, 66 lists
data identical (31702 bytes)        list(checks.DATA.items()), 54 entries
checks identical (66281 bytes)      list(lists.CHECKS.items()), 55 checks, step 15's included
```

The diff of `build/lessons/` adds lines only.

### What I did not check

- No page opened in a browser, because `docs/` is byte for byte what it was.
- I did not read the moved sentences one by one.
- The to-do list was not updated; that is left to the lead.

### Wrong or unclear in the brief

- Step 15 has no entry in `checks.DATA`. Its check is the hand-written `the-e-drops` dict in `lists.CHECKS`, with a different shape (a title, a list of items, a scoring example), so it does not fit the seven keys. It stays in `lists.py`, and `lesson.py` and `REDESIGN.md` say so. The lead should decide whether it moves, and in what shape.
- The control words in `checks.py` were three shared sets (`EARLY`, `MID`, `LATE`). Each step file now holds its own written-out copy, as the brief's "evaluate the source" implies. A change to a set in `checks.py` now reaches only `say-pay-lay`, `hap` and the families.

### Noticed, not changed

- Step 2's list has the sentence "Put it (on or an) the box." `box` is on the giggle rule's banned list in `build/seed_dog_man.py`, and nothing checks these lists against that list.
