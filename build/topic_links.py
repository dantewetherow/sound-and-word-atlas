"""One strip of links for each word topic (ruled 21 December 2026).

Dante's ruling, from the rulings sheet: "Yes, one home page a topic with the strip of links". The problem it answers:
one word topic is spread over several pages that did not point to each other (a family page, its word trees, a
presentation, a spelling list, sets of morpheme cards). Every page of a topic now carries the same strip under the
header, in the same order: Family, Flows, Tree, Presentation, Spelling list, Cards. A link is left out where the
topic has no such page. The family page is the topic's home and comes first; the page being read is marked.

The strip is written into the built pages after doors.finish, just before <main>. The presentations themselves are
full-screen decks with their own controls and do not carry it; their last slide links to the family page.
The two collections that are not root families (knife and knives; glow and gleam) are listed by hand in OTHER.
"""
import html, re

# presentations that belong to a family but name another page as their own (studies.STUDIES root_page)
EXTRA_STUDY = {"men": "music", "magh": "music", "ghel": "phonesthemes"}

# topics that are not root families: (name, [(label, page)])
OTHER = [
    ("Knife and knives", [("Collection", "fv.html"), ("Grid", "fv-grid.html"), ("Presentation", "studies/fv.html")]),
    ("Glow and gleam", [("Spelling list", "lists/phonesthemes.html"), ("Presentation", "studies/phonesthemes.html"),
                        ("Family", "roots/ghel.html")]),
]

CSS = """
/* the strip of links for a word topic (21 December 2026) */
.topic { border-bottom: 1px solid var(--line); background: var(--card); font-size: 0.95rem; }
.topic .wrap { display: flex; flex-wrap: wrap; gap: 4px 18px; align-items: center; padding-top: 6px; padding-bottom: 6px; }
.topic .tp-n { color: var(--soft); margin-right: 4px; }
.topic a, .topic .tp-here { min-height: 32px; display: inline-flex; align-items: center; color: var(--ink); text-decoration: none; }
.topic a:hover { text-decoration: underline; }
.topic .tp-here { font-weight: 600; border-bottom: 2px solid var(--verb); }
@media print { .topic { display: none; } }
"""


def strip(name, links, here, up):
    """links: [(label, page-with-optional-#anchor)]; here: the page this strip is written into."""
    out = []
    for label, href in links:
        page = href.split("#")[0]
        if page == here and (label != "Flows"):
            out.append(f'<span class="tp-here" aria-current="page">{label}</span>')
        elif page == here:
            out.append(f'<a href="#{href.split("#")[1]}">{label}</a>')
        else:
            out.append(f'<a href="{up}{href}">{label}</a>')
    return (f'<nav class="topic t-only" aria-label="Pages for {html.escape(name, quote=True)}"><div class="wrap">'
            f'<span class="tp-n">{name}</span>{"".join(out)}</div></nav>\n')


def topics(OUT, ROOTS, STUDIES, card_sets):
    """[(name, links, pages that carry the strip)]"""
    sets = {}
    for base, slug, *_ in card_sets: sets.setdefault(slug, []).append(base)
    trees = (OUT / "trees.html").read_text(encoding="utf-8") if (OUT / "trees.html").exists() else ""
    out = []
    for R in ROOTS:
        s = R["slug"]; fam = f"roots/{s}.html"
        if not (OUT / fam).exists(): continue
        src = (OUT / fam).read_text(encoding="utf-8")
        links, carry = [("Family", fam)], [fam]
        anchor = "flow-h" if 'id="flow-h"' in src else "fam-h" if 'id="fam-h"' in src else None
        if anchor: links.append(("Flows", f"{fam}#{anchor}"))
        if f'class="tr-one" id="{s}"' in trees: links.append(("Tree", f"trees.html#{s}"))
        st = next((x["slug"] for x in STUDIES if x["root_page"] == fam), None) or EXTRA_STUDY.get(s)
        if st and (OUT / f"studies/{st}.html").exists(): links.append(("Presentation", f"studies/{st}.html"))
        lst = f"lists/family-{s}.html"
        if (OUT / lst).exists():
            links.append(("Spelling list", lst)); carry.append(lst)
        bases = [b for b in sets.get(s, []) if (OUT / f"tents/{b}.html").exists()]
        if len(bases) == 1: links.append(("Cards", f"tents/{bases[0]}.html"))
        elif bases: links.append(("Cards", f"tents.html#set-{s}"))
        carry += [f"tents/{b}.html" for b in bases]
        if len(links) > 1:
            out.append((html.escape(R["title"]), links, carry))     # the family's meaning and spellings, not its root (22 December 2026)
    for name, links in OTHER:
        links = [(l, p) for l, p in links if (OUT / p).exists()]
        out.append((name, links, [p for _, p in links if not p.startswith(("studies/", "roots/"))]))
    return out


def apply(OUT, ROOTS, STUDIES, card_sets):
    n = 0
    for name, links, carry in topics(OUT, ROOTS, STUDIES, card_sets):
        for p in carry:
            f = OUT / p
            src = f.read_text(encoding="utf-8")
            if "<main" not in src or 'class="topic' in src: continue
            up = "../" * p.count("/")
            mine = links
            if p.startswith("tents/"):                    # a set of cards marks Cards as the page being read
                mine = [(l, (p if l == "Cards" else h)) for l, h in links]
            src = re.sub(r"<main", lambda m: strip(name, mine, p, up) + "<main", src, count=1)
            f.write_text(src, encoding="utf-8"); n += 1
    return n
