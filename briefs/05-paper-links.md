# Brief 05. Check that every link to a paper leads to that paper

Helper: sonnet. Written by the lead, 27 December 2026. A standing check from `REDESIGN.md`. It is a report only: it changes no page and no data.

## Read first

`CLAUDE.md` (the section "Sources"), this brief.

## Task

1. List every distinct link in the built pages (`docs/**/*.html`) whose address starts with `https://doi.org/`, with the page it is on and the words of the citation around it (the author names and year the page gives, and the link text). A short script does this; keep the script outside the repository.
2. For each distinct DOI, open the link with your web fetch tool and find the title, the first author and the year of the paper it leads to. If the fetch is redirected to another host, follow it once. If a publisher's page will not load, try a web search for the DOI in quotes. The shell cannot reach these sites, so do not use curl.
3. Compare what the link leads to with what the page says it is. Mark each DOI as one of: matches; does not match (say what it leads to); could not be opened (say what you tried).
4. Write the result as `research/link-check-dec27.md`: one table with the page, the citation as the page gives it, the DOI, what the link leads to, and the verdict. Put the links that do not match or could not be opened first. One plain paragraph at the top says what was checked, how, and what was not (links to other hosts such as consensus.app, publishers and archive.org are not in this check; a match of title and author does not show that the page reports the paper's findings correctly).

## May change

One new file, `research/link-check-dec27.md`, and this brief (the report).

## Must not change

Any existing file. Anything in `docs/`. Do not push. Do not correct a link, even one that is plainly wrong: report it.

## Exit test

```
ls -la research/link-check-dec27.md
git status --short     # must show only the new file and this brief
```

## When done

Commit on your own branch with the trailer below, and add a report under the last line: how many distinct DOIs, how many match, the ones that do not or could not be opened, and what you did not check.

```
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBe5YS3G1aEsWeRdQiXfd5
```

## Report

The full table is `research/link-check-dec27.md`. There are 36 distinct DOIs: 35 match, 0 lead to a different paper in any record seen, and 1 could not be opened.

Limit that matters: none of the 36 doi.org links was actually followed. The fetch tool refuses addresses a search has not returned, and the one that was returned (Pulido and Morin) failed at tandfonline. "Matches" means a record carrying that DOI agrees with the page: an opened publisher, repository, ERIC or article-copy page (19), a PubMed record (11), or another page citing the paper with that DOI (5, weaker: Berninger, Pulido and Morin, Bowers Kirby and Deacon, Galuschka 2020, Kearns).

Could not be opened: Dixon and Kaminska 2007, `10.1111/j.1467-9817.2007.00337.x` (invented-spelling.html). Wiley and ResearchGate did not load; a search listing at the Wiley address shows the same title, author and year.

Seen on the way: "Sascha Kohnen" on credits.html should probably be "Saskia"; Pulido and Morin is dated 2017 on the page and 2018 in the record seen; Suggate 2014 is the online date of a 2016 issue.

Not checked: live resolution of each doi.org address, links to other hosts, whether findings are reported correctly, and volume or page numbers the records did not show.
