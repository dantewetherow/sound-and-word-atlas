# Brief 02. Move each step's extra words and its UFLI lesson numbers into its lesson file

Helper: sonnet. Written by the lead, 27 December 2026. Brief 01 is the pattern: read it and its report first.

## Read first

`CLAUDE.md`, `REDESIGN.md` (Phase 1), `briefs/01-route-steps.md` with its report, `build/lesson.py`, one lesson file (`build/lessons/s09.py`).

## Task

Two more groups of data are keyed by step and belong in the lesson files.

A. `build/data/more_words.json` is a dict from a step's number (as a string) to `{"pairs": [...], "words": [...]}`. 41 of the 47 steps have an entry.

B. `build/data/ufli_crosswalk.json` has a key `map`: a dict from a step's number (as a string) to `{"lessons": [numbers], "note": "..."}`. The other keys of that file (`program`, `of`, `made`, `source`, `link`, `contrasts`) are about the whole crosswalk and stay where they are.

1. Before changing anything, run the build and confirm `git status --short docs` prints nothing. If it prints something, stop and report.
2. With a script kept outside the repository, add to each step's `LESSON` dict a key `"more"` holding that step's entry from `more_words.json` (only for steps that have one), and a key `"ufli"` holding its entry from the `map`. Every value exactly as it is, inner key order kept. Place both after the step's own fields and before `studies`, `families`, `tools`, `notes`, `list`.
3. In `build/lesson.py` add `more()`, which returns the dict in exactly the shape and key order `more_words.json` had, and `ufli_map()`, which returns the dict in exactly the shape and key order the `map` had. Both built from the lesson files, a new copy each call, like `steps()`. Make `record()` read `pairs`, `more_words` and `ufli` from the lesson's file.
4. Delete `build/data/more_words.json`. Remove the `map` key from `build/data/ufli_crosswalk.json`, cutting it out as text so the rest of the file is untouched.
5. Change every reader. `more_words.json` is read in `build/build_site.py` (`MORE`), `build/sentence_drill.py` (two places), `build/walk.py` and `build/word_drill.py`. The `map` is read in `build/connections.py` (three places) and `build/ufli_lists.py`; where a file loads the crosswalk into `D`, set `D["map"] = lesson.ufli_map()` right after loading so the rest of the file is untouched. Search for others: `grep -n 'more_words\|\["map"\]\|ufli_crosswalk' build/*.py`. Mind import order: importing `lesson` is safe anywhere, because `steps()`, `more()` and `ufli_map()` need only the lesson files.
6. Update the table in the docstring of `build/lesson.py`, the Phase 1 section of `REDESIGN.md`, and the lines of `README.md` that name `more_words.json` or the crosswalk's map, to say where the data now is.

## May change

`build/lessons/*.py`, `build/lesson.py`, `build/data/more_words.json` (deleted), `build/data/ufli_crosswalk.json` (the `map` key only), the readers named above and any other reader the search finds, `REDESIGN.md` (Phase 1 only), `README.md` (only lines about these two files), this brief (the report).

## Must not change

Any value. Any learner sentence, script or mark code. Anything in `docs/` by hand. `CLAUDE.md`. UFLI: the lesson numbers and our own notes move as they are; add no UFLI wording. Do not push.

## Exit test

```
python3 build/build_site.py build/data/route.json docs --standalone > /tmp/build.log 2>&1; tail -5 /tmp/build.log
git status --short docs        # must print nothing
python3 build/audit.py docs    # must end "0 with flags"
python3 build/lesson.py | tail -1    # must print "50 lessons | with a list 47 | with a check 47 | a list and no check: none"
ls build/data/more_words.json  # must say no such file
python3 -c "import json; print('map' in json.load(open('build/data/ufli_crosswalk.json')))"    # must print False
```

Also compare the data itself, before against after, and put the result in the report: `lesson.more()` against the old `more_words.json`, and `lesson.ufli_map()` against the old `map`, as `json.dumps(..., ensure_ascii=False)` strings (old versions from `git show HEAD:<path>` before you commit).

The build log must still show `all within the rules`, `0 to look at | ... 0 to look at` and `reviewed and clean: 35 of 35`. If the exit test cannot be passed, do not weaken it. Put things back as they were and report what stopped you.

## When done

Commit on your own branch with the trailer below, and add a report under the last line: what changed, what you checked, what you did not check, and anything in the brief that was wrong or unclear.

```
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBe5YS3G1aEsWeRdQiXfd5
```

## Report
