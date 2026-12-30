# Brief 06. Check every root family against Merriam-Webster

Helpers: four, sonnet, one slice each. Written by the lead, 30 December 2026. Dante asked for it that day: "Can we run a check with Merriam-Webster as a standard", and "the large job that you can hand to a helper". It is a report only: it changes no page and no data.

## Why

The part family was built from Watkins and Etymonline. A check against Merriam-Webster found that Merriam-Webster does not link *portion* to Latin *pars* at all, so the page claimed more than the sources together allow. The same may be true in other families.

## Read first

`CLAUDE.md` (the sections "Sources" and "Things that must never happen"), this brief.

## Task

1. `research/mw-check-worklist.json` lists each root family: its page, its root and gloss, and for each cluster the page's claim about where that spelling comes from (`claim`) and the words to check (`word`, and `sum`, the word sum the page gives, or null). `research/mw-check-slices.json` says which families are in your slice. Do only your slice.
2. For each word, find its Merriam-Webster dictionary entry and read the Etymology (or Word History) section. Your fetch tool opens only addresses a search has returned, so search first (for example `merriam-webster <word> definition`, limited to merriam-webster.com) and then fetch the `https://www.merriam-webster.com/dictionary/<word>` address the search gives. The shell cannot reach the site: do not use curl. Do not go round a refusal. If an entry has no etymology section, or sends you to another entry with "more at", follow that once.
3. Compare. For each word give one verdict:
   - `agrees`: Merriam-Webster traces the word to the same Latin, Greek or Old English source the cluster's claim names.
   - `silent`: Merriam-Webster gives no etymology, or stops before the point the page's claim is about. Say where it stops.
   - `differs`: Merriam-Webster gives a different source, or says "probably", "perhaps", "origin unknown" where the page states it plainly, or the entry shows the page's word sum cuts the word in the wrong place (for example *partner* is an alteration of *parcener*, so it is not part + ner). Say what Merriam-Webster says, in your own words, with at most one short phrase quoted.
   Merriam-Webster rarely names a reconstructed root. That is `agrees` or `silent` as far as it goes; note any "akin to" that points at a different family.
4. Write `research/mw-check-part<N>.md` (N is your slice number). One plain paragraph at the top: what was checked, how, how many words, and what was not checked. Then the words that differ, family by family, each with the page's claim, what Merriam-Webster says, and the entry's address. Then a table of every word: family, word, verdict, one line. Say for each entry that it was read as a fetched account, and give the stored-copy date if the fetch shows one.

## Rules

- Never report an entry you did not open. If a word could not be opened after a search and one retry, mark it `not opened` and move on.
- Do not copy Merriam-Webster's text: facts in your own words, one short attributed phrase at most per word.
- Plain words, no bold lead-in lists, no em dashes.

## May change

One new file, `research/mw-check-part<N>.md`.

## Must not change

Any existing file. Anything in `build/` or `docs/`. Do not push. Do not correct a page, even one that is plainly wrong: report it.

## Exit test

```
ls -la research/mw-check-part<N>.md
git status --short     # must show only the new file
```

## When done

Commit on your own branch with the trailer below. Your final message is the report: how many words, how many of each verdict, the words that differ with one line each, and what you did not check.

```
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBe5YS3G1aEsWeRdQiXfd5
```

## Second pass (30 December, later)

Dante ruled "All four": fix the seven, add Merriam-Webster's hedge to the 22, check hap, hope, code and human, and run a second pass on every word. The second pass uses the same task and rules with two new files: `research/mw-check-worklist-2.json` (every word the first pass did not cover, with hap, hope, code and human added; plain -s, -ed and -ing forms of a word already in the family are left out) and `research/mw-check-slices-2.json` (slices 5 to 11). Write `research/mw-check-part<N>.md` for your slice.

Two additions for this pass. Many of these words are derived forms (*preparation*, *departure*) whose entries have no etymology section: mark those `silent` in the table with "no etymology of its own" and do not follow them further, unless the entry points somewhere with "more at". And look harder at the word sum: where the entry shows the word was not built from the parts the page gives (as *partner* is an alteration of *parcener*, and *office* is a contraction of *opificium*), that is `differs`.
