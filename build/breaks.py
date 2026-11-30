"""Where a syllable swoop ends (29 November 2026): rule 18 of mark_check.py, as code.

The swoop counts beats. Its edge follows the part when the join changed nothing (teach | er, old | er, act | ive,
morph | ics), and follows the sound only where the join changed the base's spelling or sound (ma | k + ing, sig | n + al,
ac | t + ion). So a gap between a swoop and a seam always marks a change. snap() moves a break to a seam that sits one
consonant, or one split pair, later, when the base before the seam is a word whose vowels are marked the same there."""
import re

VOW = ("s", "l", "b", "t", "r", "w")


def _toks(code):
    body, *ann = [p.strip() for p in code.split(";")]
    return body.split(), ann


def _letters(t):
    return "le" if t == "le" else "e" if t in ("e0", "e>") else t.split(".", 1)[1] if "." in t else ""


def _vowels(toks):
    return [(_letters(t), t[0]) for t in toks if t not in ("|", "+") and t[0] in VOW and "." in t]


def _unchanged(toks, k, lookup, words, single):
    """Is the base that ends at the seam toks[k] a word, marked here as it is alone? Tries the letters from the word's
    start and from the seam before."""
    starts = [0] + [i + 1 for i, t in enumerate(toks[:k]) if t == "+"]
    for s in dict.fromkeys(starts):
        part = [t for t in toks[s:k] if t not in ("|", "+")]
        stem = "".join(_letters(t) for t in part)
        if len(stem) < 3: continue
        if stem in lookup:
            if _vowels(lookup[stem].split(";")[0].split()) == _vowels(part): return stem
        elif stem in words and len(stem) >= 4:          # a word nobody has marked: only a longer one is trusted (com is not come)
            v = _vowels(part)
            if v and not (single and v[-1][1] == "l"): return stem          # din + er is not dine + er: can't tell, so leave it
    return None


def snap(word, code, lookup, words=()):
    """The code with every such break moved to its seam, or the same code."""
    toks, ann = _toks(code)
    moved = True
    while moved:
        moved = False
        for k, t in enumerate(toks):
            if t != "+" or k + 1 >= len(toks) or toks[k + 1] == "|" or toks[k + 1][0] not in VOW: continue
            if toks[k + 1] == "r.ur": continue                               # lec | t + ure: the t changes its sound
            last = len([x for x in toks[:k] if x not in ("|", "+")]) - 1
            if any(a.split()[0] == "nudge" and a.split()[1].endswith(f">{last}") for a in ann): continue   # analog, analogy: the g changes
            # two consonants split by the break, the seam after the second: c.n | c.t + V
            if k >= 3 and toks[k - 2] == "|" and re.fullmatch(r"c\.[a-z]", toks[k - 1]) and re.fullmatch(r"c\.[a-z]", toks[k - 3]) \
                    and _letters(toks[k - 1]) != _letters(toks[k - 3]):
                if _unchanged(toks, k, lookup, words, False):
                    idx = len([x for x in toks[:k - 3] if x not in ("|", "+")])
                    toks[k - 3:k + 1] = [f"c.{_letters(toks[k - 3])}{_letters(toks[k - 1])}", "+", "|"]
                    def sh(n): return n - 1 if n > idx else n
                    out = []
                    for a in ann:
                        p = a.split()
                        if p[0] == "seam": out.append(a)
                        elif ">" in p[1]: x, y = p[1].split(">"); out.append(" ".join([p[0], f"{sh(int(x))}>{sh(int(y))}"] + p[2:]))
                        else: out.append(" ".join([p[0], str(sh(int(p[1])))] + p[2:]))
                    ann = out; moved = True; break
            # one consonant after the break, the seam after it: V | C + V
            if k >= 2 and toks[k - 2] == "|" and toks[k - 1][0] in ("c", "g", "k") and (k < 3 or toks[k - 3][0] in VOW):
                if _unchanged(toks, k, lookup, words, True):
                    toks[k - 2:k + 1] = [toks[k - 1], "+", "|"]; moved = True; break
    return " ; ".join([" ".join(toks)] + ann)


def pools():
    """(lookup, words): the codes of whole words, and a wider list of words, for the unchanged-base test."""
    import json, pathlib, gym, site_codes
    H = pathlib.Path(__file__).resolve().parent
    lookup = dict(json.loads((H / "data" / "auto_codes.json").read_text(encoding="utf-8")))
    lookup.update(gym.codes())
    for fn in ("more_codes.json", "family_codes.json"): lookup.update(json.loads((H / "data" / fn).read_text(encoding="utf-8")))
    lookup = {w.lower(): c for w, c in lookup.items()}
    bound = {k for k in site_codes.PART_CODES if k not in lookup}            # duc, lect, tect: parts, not words
    lookup.setdefault("morph", site_codes.PART_CODES["morph"])              # a word, though only its code as a part is stored
    try:
        import cmudict; words = set(cmudict.words()) - bound - {"duc", "educ"}
    except ImportError: words = set()
    return lookup, words
