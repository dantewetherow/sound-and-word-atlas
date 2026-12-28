# Brief 01. Move each step's own fields from route.json into its lesson file

Helper: sonnet. Written by the lead, 27 December 2026. This is the first task given to a helper on this repository.

## Read first

`CLAUDE.md`, `REDESIGN.md` (Phase 1), `build/lesson.py`, two lesson files (`build/lessons/s09.py`, `build/lessons/s00_3.py`).

## Task

`build/data/route.json` has a list named `steps`, one dict for each of the 47 steps (keys such as `n`, `title`, `band`, `words_md`, `marks`, `kernel_md`, `carney`, `parts`, `parts_why`, `words`, `contrast_md`, and on some steps `move` and `research`). Move each step's dict into that step's lesson file, and make every reader get the list from `build/lesson.py`.

1. Before changing anything, run the build and confirm `git status --short docs` prints nothing. If it prints something, stop and report.
2. Add each step's fields to the `LESSON` dict in `build/lessons/sNN.py`, every key and value exactly as it is in `route.json`, in the same key order, placed before the keys the file already has. Do not include `n` (the file name carries it). Write a small script to do this; do not retype values by hand. Keep the script out of the repository.
3. In `build/lesson.py`, add `steps()`: the list of 47 dicts in exactly the shape `route.json` had (with `n` first), built from the lesson files. Make `record()` and `keys()` use the lesson files and not `route.json` for step data.
4. Remove the `steps` list from `build/data/route.json`. Leave every other key of that file as it is. Keep the file's formatting (indentation, key order, `ensure_ascii`) so that the diff shows only the removal: check how the file is written before you rewrite it.
5. Change every reader of `route["steps"]` to use `lesson.steps()`. They are in `build/build_site.py` (set `route["steps"] = lesson.steps()` once, right after the file is loaded, so the rest of that file and `coverage.py` are untouched), `build/audit.py`, `build/step_lists.py` (`ROUTE`, `STEPS`), `build/lists.py` (through `step_lists.ROUTE`), `build/sentence_drill.py` (two places) and `build/word_drill.py`. Search for others: `grep -n '"steps"\]' build/*.py`. `build/parse_route.py` is an old converter and is not run; leave it, and add one line to its docstring saying the steps now live in `build/lessons/`.
6. Update the table in the docstring of `build/lesson.py` and the Phase 1 section of `REDESIGN.md` to say this field group has moved.

## May change

`build/lessons/*.py`, `build/lesson.py`, `build/data/route.json`, the readers named above, the docstring of `build/parse_route.py`, `REDESIGN.md` (Phase 1 only), this brief (the report).

## Must not change

Any value of any field. Any learner sentence, script or mark code. Anything in `docs/` by hand. `CLAUDE.md`. Do not push.

## Exit test

```
python3 build/build_site.py build/data/route.json docs --standalone > /tmp/build.log 2>&1; tail -5 /tmp/build.log
git status --short docs        # must print nothing
python3 build/audit.py docs    # must end "0 with flags"
python3 build/lesson.py | tail -1    # must print "50 lessons | with a list 47 | with a check 47 | a list and no check: none"
python3 -c "import json; print('steps' in json.load(open('build/data/route.json')))"    # must print False
```

The build log must still show `all within the rules`, `0 to look at | ... 0 to look at` and `reviewed and clean: 35 of 35`.

If the exit test cannot be passed, do not weaken it. Put things back as they were and report what stopped you.

## When done

Commit on your own branch with the trailer below, and add a report under this line: what changed, what you checked, what you did not check, and anything in the brief that was wrong or unclear.

```
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBe5YS3G1aEsWeRdQiXfd5
```

## Report

The task is done and the exit test passes.

### What changed

- The fields of the 47 steps are now in `build/lessons/s01.py` to `s47.py`, ahead of the keys each file had, in the order `route.json` had them. A script outside the repository wrote them with `repr`, so none were retyped.
- `build/lesson.py` has `steps()`, which returns a new copy of the list each time. `record()` and `keys()` use it. Its docstring table is updated.
- The `steps` list is cut out of `build/data/route.json` as text (1237 lines removed, none added).
- `build_site.py`, `audit.py`, `step_lists.py`, `sentence_drill.py` and `word_drill.py` read `lesson.steps()`. `lists.py` is unchanged: it still reads `step_lists.ROUTE["steps"]`, which is now filled from `lesson.steps()`.
- One line added to the docstring of `parse_route.py`; `REDESIGN.md` Phase 1 updated.

### What I checked

Build run before any change: `git status --short docs` printed nothing. After the change:

```
$ python3 build/build_site.py build/data/route.json docs --standalone > /tmp/build.log 2>&1; tail -5 /tmp/build.log
wrote docs | words 492 marked 492 | search records 8719 | pages with breadcrumbs 381
gloss check | 1761 glosses, 334 parts, all within the rules
mark check | 2184 hand-checked codes, 0 to look at | 3254 rule-made, 0 to look at | 1198 checked against word sums
style check | 603 pages, 34 flags on 18 pages (docs/style-audit.json) | reviewed and clean: 35 of 35
parts split | parts.html 4478 KB to 412 KB | 573 entries and 103 flows load when opened
$ git status --short docs
(nothing)
$ python3 build/audit.py docs | tail -3
audit | 603 pages, 0 with flags | sources 0, rhetoric 0, headings 0, bold lead-ins 0
$ python3 build/lesson.py | tail -1
50 lessons | with a list 47 | with a check 47 | a list and no check: none
$ python3 -c "import json; print('steps' in json.load(open('build/data/route.json')))"
False
```

Also: `lesson.all()`, `lesson.keys()` and `step_lists.ROUTE["steps"]` compare equal before and after (the "before" from a clean export of the last commit), and `lesson.steps()` dumps to the same JSON, key order included, as the old list.

### What I did not check

- No page opened in a browser, because `docs/` is byte for byte what it was.
- `parse_route.py` was not run.
- The to-do list was not updated; that is left to the lead.

### Wrong or unclear in the brief, and other things noticed

- "Keep the file's formatting" cannot be done by re-writing `route.json` with `json.dump`: some lists inside `steps` were compacted by hand. Cutting the block as text avoided the question.
- `README.md` (the `build_site.py`, `lists.py` and `parse_route.py` lines, and the 3 December paragraph) still says the steps are in `route.json`. It is not on the "May change" list, so it is as it was. Someone should fix it: the `parse_route.py` command in README would now write a `steps` list back into `route.json` that nothing reads.
- That command also overwrites `route.json`, which README already warns against.
- Already true before this change: `import step_lists` or `import lists` as the first import fails with a circular import. `import doors` first works.
