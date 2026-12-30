# Brief 07. Move the Merriam-Webster notes into the families

Helper: sonnet. Written by the lead, 30 December 2026. Dante said yes to this the same day. It only moves data: the built pages must come out the same.

## Read first

`CLAUDE.md` (the loop, "Sources", "Where things go"), this brief, and the block in `build/roots.py` that starts at the comment "30 December 2026. The families checked against Merriam-Webster" and ends at the line `assert _mw_seen == ...`.

## Why

That block holds `MW_ROADS`, `MW_NOTES` and `MW_NOTES_2` and a loop that, when the file is loaded, replaces a cluster's `road`, adds a sentence to the end of a cluster's `note`, and adds Merriam-Webster entries to the end of a family's `sources`. Someone editing a family does not see its note beside it, and a note stays behind if a word moves to another cluster. The notes should sit in the families.

## Task

1. For each key `(slug, cluster key)` in `MW_ROADS`, write the new road into that cluster's `"road"` in the family's own definition, in place of the old one.
2. For each key in `MW_NOTES` and then `MW_NOTES_2`, add the sentence to the end of that cluster's `"note"` in the family's own definition, joined by one space, exactly as the loop does (a cluster with no note, or `None`, gets the sentence as its note). Where a cluster is in both dictionaries, the `MW_NOTES` sentence comes first.
3. Add to each family's `"sources"` the same Merriam-Webster entries, in the same order and with the same text and address, that the loop adds now. Read the loop to see the order and the rule that skips an address already present.
4. Delete the three dictionaries and the loop. Keep the comment, shortened, as a dated note above the families' end that says the check was made on 30 December 2026, that Dante ruled "All four" and "Yes, let's make those changes", that negligible was left alone at his word, that each entry was opened by the lead and read as a fetched account, and that the notes now sit in each family's clusters.
5. In `CLAUDE.md`, the Sources line about the Merriam-Webster check ends "the notes from the first check of every family are in `MW_NOTES` at the end of the families in `build/roots.py`". Change that ending to say the notes are in each family's cluster notes.

Some families build their clusters from shared pieces or write a note across several string lines. Find where each cluster's note is really written before you edit. Do not change any wording.

## May change

`build/roots.py`, `CLAUDE.md`, this brief (the report).

## Must not change

Any other file. Anything in `docs/` by hand. The words of any note, road or source. Do not push.

## Exit test

```
python3 build/build_site.py build/data/route.json docs --standalone > /tmp/build.log 2>&1
grep -n "gloss check\|mark check\|style check" /tmp/build.log     # all within the rules; 0 to look at | 0 to look at; 34 flags on 18 pages, 35 of 35
python3 build/audit.py docs | tail -1                              # 0 with flags
git status --short docs                                            # must print nothing
grep -c "MW_NOTES\|MW_ROADS" build/roots.py                        # 0
```

If `git status --short docs` prints anything, the move changed a page: find the difference with `git diff docs/roots/<page>.html` and fix the source until it prints nothing. Do not commit a change to `docs/`.

## When done

Commit on your own branch with the trailer below, and add a report under the last line: how many roads, notes and sources were moved, the exit test's output, any cluster where the note was hard to find, and what you did not check.

```
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBe5YS3G1aEsWeRdQiXfd5
```

## Report

Done 30 December 2026 (Claude Sonnet 5.6).

Moved: 2 roads; 51 note sentences (24 from `MW_NOTES`, 27 from `MW_NOTES_2`) into 46 clusters, 5 of which had one from each; 55 source entries. The three dictionaries and the loop are gone. `CLAUDE.md`'s Sources line now points at the cluster notes.

One departure from the task. Fourteen families (deuk, sem, leuk, per, aug, spek, ghend, skei, ar, sta, port, sker, reg, magh) are defined above the loops that add the de Vaan and OED factsheet lines to `"sources"`. Entries written into their `"sources"` would have listed before those lines and changed the pages. Their entries are in a `"mw_sources"` key beside `"sources"`, and a one-line loop after the OED loop appends them and removes the key. The other families have the entries at the end of `"sources"`.

Exit test:

```
19:gloss check | 1784 glosses, 335 parts, all within the rules
20:mark check | 2196 hand-checked codes, 0 to look at | 3253 rule-made, 0 to look at | 1209 checked against word sums
21:style check | 606 pages, 34 flags on 18 pages (docs/style-audit.json) | reviewed and clean: 35 of 35
audit | 606 pages, 0 with flags | sources 0, rhetoric 0, headings 0, bold lead-ins 0
git status --short docs: (nothing)
grep -c "MW_NOTES\|MW_ROADS" build/roots.py: 0
```

Also checked: `roots.ROOTS` loaded before and after the change holds the same values (compared field by field; the one item that did not compare equal, `hope` `extra[0][4]`, showed no difference in its text).

Harder to find: five clusters had no `"note"` at all, so the sentence became the note, after `"road"`: sem `simul`, deuk `french`, leuk `lustr`, leuk `lun`, per `fear`. The older families' clusters are in separate `*_CLUSTERS` lists, away from the family's `"sources"`.

Not checked: no page was opened in a browser (`docs/` did not change), no Merriam-Webster entry was reopened, and the to-do list was not touched. Nothing was pushed.
