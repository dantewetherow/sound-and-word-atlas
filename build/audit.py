"""The plain-language and sources audit (30 November 2026).

Dante: every claim that isn't ours is sourced and cited, and the rhetorical style is squeezed out of every page, article,
heading and presentation, in the direct style of Silent e and Where a syllable swoop ends. This script finds the work.
It reports; it doesn't fail the build. A person decides each flag.

Flags
  S  source: a sentence about a word's history (a language, a date, a root) with no source in the same paragraph or item.
     A source is a named reference (Etymonline, Scragg, p. 80 ...), a link out, or "our own" for our own reading.
  R  rhetoric: set phrases of the trailer style; letters and marks given human verbs (tells, knows, wants, reaches back);
     the site's coined names (road, time-lapse, jump-off)
  Q  a heading that is a question or a slogan, not a description of what is under it
  B  a bold sentence used as a lead-in: the slogan-then-gloss pattern

Usage: python3 build/audit.py docs            writes docs/audit.json and prints the pages with the most flags
       python3 build/audit.py docs roots/      only pages under roots/"""
import json, re, sys, pathlib
from bs4 import BeautifulSoup
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from style_check import sentences

HIST = re.compile(r"\b(Old English|Middle English|Old French|Anglo-French|Old Norse|Late Latin|Medieval Latin|Latin|Greek|Proto-[A-Z]\w+|PIE|Sanskrit|"
                  r"Germanic|Etruscan|Norman|1[0-9]{3}s?|[2-9]\d0s|centur(y|ies)|borrowed (from|into|by)|reconstructed|the root \*)\b")
CITE = re.compile(r"(Lutz 1986|Hall and others|Piasta and Wagner|Joye and others|Kraft|Lortie-Forgues|Makel and Plucker|Cheung and Slavin|Slavin and Smith|Nickow|Bloom \(1984\)|Bloom 1984|Suggate|Gillespie and Graham|Donolato|Bowers 2012|Chandler|Petersen-Brown|Colenbrander|Goodwin and Ahn|Bowers, Kirby and Deacon|Galuschka|Levin and Aram \(2013\)|Pulido and Morin \(2017\)|Read 1975|Ouellette, S\S+ and Haley \(2013\)|Dixon 1997|Ouellette and S\S+ \(2008\)|List of chemical element name etymologies|Holden 2019|Koppenol and others 2016|Etymonline|de Vaan|linguisticsgirl|Grammarphobia|Liberman|Bergen|Marchand|Bolinger|Swan|Middle English Dictionary|Allen and Greenough|Dolch|Quirk|Saussure|Bloomfield|Firth|Spalding|Schmeller|Wikipedia|Britannica|Mugdan|Meletis|Ehri|Seidenberg|Carney|Kahn|Selkirk|Turk|Ben Hedia|Zuboff|Lewis and Short|Dictionary\.com|latindictionary|Dickinson|Perseus|Lexicon|Wiktionary|Kaikki|Scragg|Carney|Brooks|Upward|Venezky|Kearns|Minkova|Lefkowitz|Kahn|Wells|Eddington|"
                  r"Treiman|Merriam|Oxford|OED|Bosworth|Middle English Dictionary|Watkins|Schl|Jespersen|Albrow|Clymer|Chomsky|Halle|"
                  r"Ramsden|Bowers|Ehri|Seidenberg|Scarborough|Rastle|Deacon|Kirby|Marchand|Mulcaster|Camden|Pokorny|Buck|Crystal|"
                  r"\bp\. ?\d|\bpp\. ?\d|our own)", re.I)
RHET = [
    (r"\b(here(&rsquo;|’|')s (the|why|how|what)|it turns out|the point:|the trick|the payoff|does the work|doing the work|"
     r"in plain sight|that(&rsquo;|’|')s why|two things at once|the catch|the twist|the clue:)", "a set phrase: state the fact"),
    (r"\b(swoop|seam|vault|box|cup|bar|nudge|bond bar|marks?|spelling|site|page|letters?|root|base|suffix|prefix|e) "
     r"(tells|knows|wants|chooses|decides|reaches( back)?|throws|pushes|refuses|remembers|hides|asks|insists|counts on)\b",
     "a mark or letter given a human verb: say what it marks or spells"),
    (r"(\broads? into\b|\b(its|their|English&rsquo;s|English’s|English's|Germanic|Greek|Latin|French|own) (\w+ )?road\b|\btime-lapse\b|\bsnapshot\b|\bjump-off\b|\bdoors? (to|into)\b)",
     "a coined name: use the plain term (way into English, history, link)"),
]
STEP_TITLES = sorted((s["title"] for s in json.loads((pathlib.Path(__file__).resolve().parent / "data" / "route.json").read_text(encoding="utf-8"))["steps"]
                      if "title" in s), key=len, reverse=True) if (pathlib.Path(__file__).resolve().parent / "data" / "route.json").exists() else []
# Dante's own pun, asked back on 1 December 2026 so the misspelling catches the eye: it stays.
HEAD_OK = re.compile(r"^what(&rsquo;|’|')?s that ablaut\?$", re.I)
SLOGAN_HEAD = re.compile(r"(\?$|^(the|a|an) \w+ (does|did) it|again$|^what(&rsquo;|’|')?s that|^take the .* away|^where the rule stops)", re.I)


def audit_page(path):
    is_credits = str(path).endswith(("credits.html", "sitemap.html"))   # the sources page cites; the site map only names pages
    soup = BeautifulSoup(pathlib.Path(path).read_text(encoding="utf-8"), "html.parser")
    for t in soup(["script", "style", "svg", "noscript"]): t.decompose()
    for t in soup.select("header, footer, nav, .chap, .crumbs, .step-row"): t.decompose()
    out = []
    main = soup.find("main") or soup
    for h in main.find_all("h2"):                          # a Sources section is the citations themselves
        if h.get_text(strip=True) in ("Sources", "Sources and further reading"):
            sec = h.find_parent("section")
            if sec: sec.decompose()
    for h in main.find_all(["h1", "h2", "h3"]):
        t = h.get_text(" ", strip=True)
        if SLOGAN_HEAD.search(t) and not HEAD_OK.search(t): out.append(("Q", t, "describe what is under the heading"))
        for pat, note in RHET:
            if re.search(pat, t, re.I): out.append(("R", t, note))
    for el in main.find_all(["p", "li", "td", "dd", "figcaption"]):
        if el.find(["p", "li"]): continue                       # the innermost block only
        text = el.get_text(" ", strip=True)
        if not text: continue
        links_out = any((a.get("href") or "").startswith("http") for a in el.find_all("a"))
        notes = [n for sec in el.find_parents("section") for n in sec.find_all(class_="srcnote", recursive=False)
                 + [n for w in sec.find_all("div", class_="wrap", recursive=False) for n in w.find_all(class_="srcnote", recursive=False)]]
        notes += [n for sec in el.find_parents("section") for n in sec.find_all("aside", class_="tnote", recursive=False)]  # a slide's teacher note
        lst = el.find_parent(["ul", "ol"]) if el.name == "li" else None
        intro = lst.find_previous_sibling("p") if lst else None                       # the paragraph that leads into a list
        row = el.find_parent("tr") if el.name == "td" else None
        cited = (links_out or CITE.search(text) or any(CITE.search(n.get_text(" ", strip=True)) for n in notes)
                 or (intro is not None and CITE.search(intro.get_text(" ", strip=True)))
                 or (row is not None and CITE.search(row.get_text(" ", strip=True))))
        titles = " ".join(i.get_text(" ", strip=True) for i in el.find_all("i"))
        for t in STEP_TITLES: text = text.replace(t, "")                    # a step's title names the step; it is not a claim
        for s in sentences(text):
            if not cited and HIST.search(s) and not is_credits: out.append(("S", s, "a claim about history with no source"))
            for pat, note in RHET:
                hit = re.search(pat, s, re.I)
                if hit and hit.group(0) not in titles: out.append(("R", s, note))   # a word inside a title is the title's
        first = next((c for c in el.children if getattr(c, "name", None) or str(c).strip()), None)
        if getattr(first, "name", None) in ("b", "strong") and first.get_text(strip=True).endswith("."):
            out.append(("B", first.get_text(" ", strip=True), "a bold slogan as a lead-in: write it as a plain sentence"))
    seen, uniq = set(), []
    for r in out:
        if r not in seen: seen.add(r); uniq.append(r)
    return uniq


def main(OUT, prefix=""):
    OUT = pathlib.Path(OUT)
    paths = sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*.html")
                   if "sessions" not in p.parts and "walk" not in p.parts and str(p.relative_to(OUT)).startswith(prefix))
    res = {p: v for p in paths if (v := audit_page(OUT / p))}
    (OUT / "audit.json").write_text(json.dumps({p: [list(r) for r in v] for p, v in res.items()}, ensure_ascii=False, indent=1), encoding="utf-8")
    tot = {k: sum(1 for v in res.values() for r in v if r[0] == k) for k in "SRQB"}
    print(f"audit | {len(paths)} pages, {len(res)} with flags | sources {tot['S']}, rhetoric {tot['R']}, headings {tot['Q']}, bold lead-ins {tot['B']}")
    return res


if __name__ == "__main__":
    res = main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "")
    for p, v in sorted(res.items(), key=lambda kv: -len(kv[1]))[:40]:
        c = {k: sum(1 for r in v if r[0] == k) for k in "SRQB"}
        print(f"{len(v):4}  {p:40} S{c['S']:3} R{c['R']:3} Q{c['Q']:3} B{c['B']:3}")
