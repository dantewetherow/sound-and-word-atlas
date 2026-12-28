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
