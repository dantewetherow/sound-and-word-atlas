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
