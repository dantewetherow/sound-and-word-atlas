"""The Parts dictionary loads an entry's words and flow when the entry is opened (ruled 21 December 2026).

Dante's ruling on the sheet was that the Parts dictionary should load each group when it is opened or searched,
because the page had grown to about 4.4 MB. This goes one step finer: each entry loads when it is opened, since a
search has to look across every group at once and would have pulled them all in on the first letter typed.

What stays in parts.html: every entry's heading line (the part, its meaning, its count), the list of its words that
the search reads (data-words), its spelling lesson, "Found beside" and "On the path". What moves to
parts/<entry id>.json: the entry's word flow ("a") and its marked forms and word sums ("b"). The flows at the top of
the page other than the first move to parts/f-<n>.json and load when picked.

This runs last in the build, after the gloss, mark and style checks have read the whole page.
Without script the entries show their heading line and lesson and no word list.
"""
import json, re


def split(OUT):
    f = OUT / "parts.html"
    src = f.read_text(encoding="utf-8")
    before = len(src.encode("utf-8"))
    d = OUT / "parts"; d.mkdir(exist_ok=True)
    for old in d.glob("*.json"): old.unlink()
    n = 0

    def entry(m):
        nonlocal n
        card = m.group(0); pid = m.group(1)
        assert re.fullmatch(r"[a-z0-9-]+", pid), pid
        end_sum = card.index("</summary>") + len("</summary>")
        ul = card.index('<ul class="pwords">'); ul_end = card.rindex("</ul>") + len("</ul>")
        marks = [card.find(x, end_sum) for x in ('<div class="plesson"', '<div class="psaid">', '<p class="pwhat', '<ul class="pwords">')]
        a_end = min(x for x in marks if x >= 0)
        said = card.find('<div class="psaid">', end_sum)
        b_start = said if 0 <= said < ul else ul
        a, b = card[end_sum:a_end], card[b_start:ul_end]
        (d / f"{pid}.json").write_text(json.dumps({"a": a, "b": b}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        n += 1
        head = card[:end_sum].replace('<details class="ppart"', '<details class="ppart" data-lazy', 1)
        return (head + ('<p class="plz sub" data-s="a">Loading the word flow.</p>' if a else "") + card[a_end:b_start]
                + '<p class="plz sub" data-s="b">Loading the words.</p>' + card[ul_end:])
    src = re.sub(r'<details class="ppart" id="([^"]+)".*?</details>', entry, src, flags=re.S)

    # the flows at the top: the one on show stays, the rest load when picked
    i = src.find('<div class="pflow-stage">'); j = src.find('<p class="sub pflow-more">')        # the first thing after the stage (the buttons moved below it, 22 December 2026)
    k = 0
    if 0 <= i < j:
        stage = src[i:j]
        pieces = re.split(r'(?=<div class="pflow-item" data-f=")', stage)
        out = [pieces[0]]
        for p in pieces[1:]:
            tag = p[:p.index(">") + 1]
            if " hidden" not in tag: out.append(p); continue
            inner_end = p.rindex("</div>")                 # the item's own closing tag
            tail = p[inner_end:]
            if p is pieces[-1]: inner_end = p[:inner_end].rindex("</div>"); tail = p[inner_end:]     # the last item is followed by the stage's closing tag
            k += 1
            (d / f"f-{k}.json").write_text(json.dumps({"h": p[len(tag):inner_end]}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            out.append(tag[:-1] + f' data-lazy="parts/f-{k}.json">' + tail)
        src = src[:i] + "".join(out) + src[j:]
    f.write_text(src, encoding="utf-8")
    after = len(src.encode("utf-8"))
    print(f"parts split | parts.html {before // 1024} KB to {after // 1024} KB | {n} entries and {k} flows load when opened")
    return n
