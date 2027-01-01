"""Which spelling units first appear at each step: a proposal made by rule from the mark codes (brief 04, Phase 2).

usage: python3 build/units_by_step.py            prints the report
       python3 build/units_by_step.py --write    prints it and saves research/units-by-step.md

It reads the build and changes nothing. A unit is what legomorphic_words.parse() gives: its kind and its letters.
"""
import json, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import doors                                    # imported first: some of the build's modules import each other in a circle
import lesson
import legomorphic_words as LW
import site_codes as SC
from known_codes import all_codes
import heart_words, apart, ablaut, fv, contractions, word_sum_codes as WSC

OUT = HERE.parent / "research" / "units-by-step.md"

# The name and gloss of each kind, from "THE CODE, unit by unit" at the top of legomorphic_words.py.
KINDS = {
    "c":  ("consonant", "consonant letters, one sound each, with a black circle each; a unit may hold more than one, as in st"),
    "q":  ("qu pair", "qu, the two letters that come together: one bar, and a circle under each letter"),
    "k":  ("consonant unit", "letters that work as one consonant unit: two letters for one sound, or a doubled spelling"),
    "g":  ("green unit", "sh, th, ch and the other spellings drawn green, such as tch and ti, for one sound"),
    "x":  ("block box", "a pair in a block box, which stops a vowel after it from reaching back"),
    "s":  ("short vowel", "a vowel that keeps its short sound"),
    "l":  ("long vowel", "a vowel that spells its name"),
    "b":  ("bare vowel", "a vowel with no cup and no bar: it borrows another vowel's sound, or is unstressed"),
    "w":  ("two-sound vowel", "a vowel letter that spells a consonant sound and then a vowel sound, as the o of one"),
    "t":  ("vowel team", "a vowel unit of two or more letters, with one red bar and one circle"),
    "r":  ("r-controlled", "a vowel and r as one unit"),
    "le": ("final le", "the unit le at the end of a word"),
    "e0": ("silent e", "a silent e in a cone of silence, with no vault"),
    "e>": ("silent e with vault", "a silent e in a cone, with a vault back to the long vowel before it"),
    "z":  ("silent consonant", "a silent consonant letter alone in a cone of silence"),
    "ap": ("apostrophe", "the red apostrophe of a contraction, standing in for the vowel it drops"),
}


def page_codes():
    """The codes as the step pages have them, merged in the order build_site.py merges them (its lines before
    LW.W.clear()). build_site.py cannot be imported without building the site, so the order is repeated here; a change
    to it there has to be made here too. Returns the codes and the set of words whose code was made by rule."""
    load = lambda f: json.loads((HERE / "data" / f).read_text(encoding="utf-8"))
    codes, _ = all_codes()
    for w, c in SC.SITE_CODES.items(): codes.setdefault(w, c)
    codes.update(SC.SITE_RULED)
    for w, c in heart_words.CODES.items(): codes.setdefault(w, c)
    for w, c in apart.CODES.items(): codes.setdefault(w, c)
    for w, c in ablaut.CODES.items(): codes.setdefault(w, c)
    for w, c in fv.CODES.items(): codes.setdefault(w, c)
    codes.update(fv.RULED)
    for w, c in contractions.CODES.items(): codes.setdefault(w, c)
    for _, _, items in WSC.SECTIONS:
        for item in items: codes.setdefault(item[1], item[2])
    for f in ("more_codes.json", "family_codes.json"):
        for w, c in load(f).items(): codes.setdefault(w, c)
    auto, more, steps = load("auto_codes.json"), lesson.more(), lesson.steps()
    on = {w for m in more.values() for w in m.get("words", []) + [x for g in m.get("pairs", []) for x in g]}
    for s in steps:
        on |= {w.strip() for g in (s.get("contrast_md") or "").replace("*", "").split(",") for w in g.split("/") if w.strip()}
    rule = {w for w in on if w not in codes and w in auto}
    for w in rule: codes[w] = auto[w]
    return codes, rule


def units_of(word):
    """The units of a word as (kind, letters), letters in lower case, or None when the step pages have no code for it.
    A word with two readings (the, live, to) is drawn twice on a step page, so the units of both codes are given."""
    if word in SC.UNMARKED: return None
    if word in SC.VARIANTS:
        out, had, old = [], word in LW.W, LW.W.get(word)
        for code, _ in SC.VARIANTS[word]:
            LW.W[word] = code
            out += LW.parse(word)["units"]
        if had: LW.W[word] = old
        else: del LW.W[word]
    elif word in LW.W:
        out = LW.parse(word)["units"]
    else:
        return None
    return [(u["kind"], u["text"].lower()) for u in out]


def label(unit):
    kind, letters = unit
    return f"{KINDS.get(kind, (kind, ''))[0]} `{letters}`"


def report():
    codes, rule = page_codes()
    LW.W.clear(); LW.W.update(codes)
    more = lesson.more()
    taught_seen, extra_listed = {}, {}              # unit -> the step it was first listed at
    counts, spellings = {}, {}                      # kind -> units in taught words; kind -> distinct letters there
    taught_words, extra_words, no_code, by_rule = set(), set(), [], set()
    n_taught = n_extra = 0
    blocks = []
    steps = lesson.steps()
    for s in steps:
        n = s["n"]
        rec = lesson.record(n)
        words = list(dict.fromkeys(rec["words"]))
        m = more.get(str(n), {})
        extra = [w for w in dict.fromkeys([x for g in m.get("pairs", []) for x in g] + m.get("words", [])) if w not in words]
        n_taught += len(words); n_extra += len(extra)
        missing = {"taught": [], "extra": []}

        def found(ws, where):
            out = {}                                # unit -> first word that shows it
            for w in ws:
                us = units_of(w)
                if us is None:
                    missing[where].append(w); continue
                if w in rule and w not in SC.VARIANTS: by_rule.add(w)
                if where == "taught":
                    for u in us:
                        counts[u[0]] = counts.get(u[0], 0) + 1
                        spellings.setdefault(u[0], set()).add(u[1])
                for u in us: out.setdefault(u, w)
            return out

        t = found(words, "taught")
        e = found(extra, "extra")
        taught_words.update(words); extra_words.update(extra)
        new = [(u, w) for u, w in t.items() if u not in taught_seen]
        for u, _ in new: taught_seen[u] = n
        only = [(u, w) for u, w in e.items() if u not in taught_seen]
        mark = lambda w: f"{w} (by rule)" if w in rule and w not in SC.VARIANTS else w
        left = [f"{label(u)}: {mark(w)}" for u, w in new]
        right = []
        for u, w in only:
            again = f" (also listed at step {extra_listed[u]})" if u in extra_listed else ""
            extra_listed.setdefault(u, n)
            right.append(f"{label(u)}: {mark(w)}{again}")
        b = [f"## Step {n}: {s['title'].replace('*', '')}", "",
             f"Taught words ({len(words)}): {', '.join(words) or 'none'}", "",
             "| New in the taught words | In extra words only, not yet in a taught word |", "|---|---|"]
        for i in range(max(len(left), len(right), 1)):
            a = left[i] if i < len(left) else ("none" if i == 0 else "")
            c = right[i] if i < len(right) else ("none" if i == 0 else "")
            b.append(f"| {a} | {c} |")
        for where, ws in missing.items():
            if ws:
                b += ["", f"No code ({where} words): {', '.join(ws)}"]
                no_code += [(n, where, w) for w in ws]
        blocks.append("\n".join(b))

    extra_only = [u for u in extra_listed if u not in taught_seen]
    head = f"""# Spelling units by step: a first proposal

This file lists, for each step, the spelling units that appear in the step's taught words and in no earlier step's taught words. The second column lists units that appear in the step's extra words (more words and contrast pairs) and in no taught word up to and including that step, so one unit can be listed there at several steps.

It is made by rule from the mark codes by `build/units_by_step.py`. It is a proposal for the lead to correct. It does not state what a step teaches.

What it cannot see:

- A unit is a kind of mark and its letters. That tells how a spelling is marked, which is not always one sound. A vowel marked long, bare or as a team may spell different sounds in different words, and marks written over a unit (schwa, a borrowed sound, a cup) are not counted here.
- A consonant unit of more than one letter, such as `st`, is one group in the code and still has one sound to each letter. It is listed as new even when learners have met s and t.
- Step 0 teaches the letters and is not in the list of steps, so a letter taught there shows up here at the first step whose words use it.
- Words named only in a step's contrast line are not read, unless they are also among the taught or extra words.
- "(by rule)" after a word means its code was made by rule and has not been checked by hand.

Totals: {len(steps)} steps; {n_taught} taught words ({len(taught_words)} different); {n_extra} extra words ({len(extra_words)} different); {len(taught_seen)} different units in taught words; {len(extra_only)} more that appear only in extra words; {len(no_code)} words with no code."""

    tail = ["## Unit kinds", "",
            "Counts are for the taught words. \"Uses\" counts each unit each time a step's word list has it; a word with two readings counts both.",
            "", "| Code | Kind | Uses | Different spellings | What it means |", "|---|---|---|---|---|"]
    for k in list(KINDS) + sorted(set(counts) - set(KINDS)):
        name, gloss = KINDS.get(k, (k, "not found in the parser's comments"))
        tail.append(f"| `{k}` | {name} | {counts.get(k, 0)} | {len(spellings.get(k, ()))} | {gloss} |")
    tail += ["", "## Words with no code", ""]
    tail += [f"- Step {n}, {where} word: {w}" for n, where, w in no_code] or ["None."]
    tail += ["", f"Words used above whose code was made by rule: {', '.join(sorted(by_rule, key=str.lower)) or 'none'}."]
    return "\n\n".join([head] + blocks + ["\n".join(tail)]) + "\n"


SHORT = {"c": "", "q": "", "k": "unit", "g": "green", "x": "box", "s": "short", "l": "long", "b": "bare", "w": "two-sound", "t": "team",
         "r": "with r", "le": "final", "e0": "silent", "e>": "vaulting", "z": "silent", "ap": "apostrophe"}
DATA = HERE / "data" / "new_spellings.json"


def by_step():
    """For each step, the spellings in its taught words that no earlier step's taught words have: [name, letters, word].
    The same rule as the report. build/path.py reads the saved file for the New spellings column of Scope and sequence
    (1 January 2027, after Dante ruled that the course is its own method and can be taught alone)."""
    codes, rule = page_codes()
    LW.W.clear(); LW.W.update(codes)
    seen, out = set(), {}
    for s in lesson.steps():
        row = []
        for w in dict.fromkeys(lesson.record(s["n"])["words"]):
            us = []
            for u in units_of(w) or []:             # a group of consonants with a sound each (st, ld) counts letter by letter
                us += [("c", x) for x in u[1]] if u[0] == "c" else [u]
            for u in us:
                if u not in seen:
                    seen.add(u); row.append([SHORT.get(u[0], u[0]), u[1], w])
        out[str(s["n"])] = row
    return out


if __name__ == "__main__":
    text = report()
    if "--write" in sys.argv[1:]:
        OUT.write_text(text, encoding="utf-8")
        DATA.write_text(json.dumps(by_step(), ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
        print(f"written: {OUT.relative_to(HERE.parent)}")
    else:
        try:
            sys.stdout.write(text); sys.stdout.flush()
        except BrokenPipeError:                      # piped into head
            sys.stderr.close()
