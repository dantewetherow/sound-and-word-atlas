"""Word matrices (24 November 2026): Melvyn Ramsden's word matrix (Real Spelling), as Pete Bowers brought it into
classrooms in structured word inquiry, built from the word sums the site already has.

One matrix per base spelling: tect, sign, duce and duct are each their own, because a matrix is built around one base
(a family whose base changes its spelling, like *deuk- or *leg-, shows that by having several). Its boxes hold only
parts that some word on the site carries in that place, counted outward from the base: the prefix next to the base,
the one before that; the suffix next to the base, the one after that.

A matrix offers paths that aren't words (over + de + tect). That is how Ramsden meant it: a learner builds a path and
checks it. So the builder says which paths are words in this family, and asks the learner to test the rest. It never
shows a joined spelling it hasn't been given, since the joins (e drop, y to i, doubling) are the lesson to work out.

Used on each family page (a Word sums / Matrix switch) and on the Parts page (a Matrix button on a root or base).

Word flows (30 November 2026): Dante Wetherow's way of drawing the same matrix, after Ramsden and Bowers. Each part is a
node and an arrow joins two parts only where they sit side by side in a real word of the family, so a path along the
arrows is always one the family has; a learner doesn't stop to test paths no word takes. The flow is the default view,
with the box matrix one tap away; it can be laid out right to left, and then gives a literal gloss of the word, part by
part from the last one back (education: the act of, make, lead, out). Same data as the boxes (analyse), drawn in the
browser."""
import html, json


def _key(p):
    return p.replace("(", "").replace(")", "").split(">")[0].split("+")[0]


_DICT = None
INFL = ("-s", "-es", "-ed", "-ing")
# Words that take no inflected form here: the dictionary lists the spelling as a name, not as a form of the word
# (14 December 2026: mays, the surname, is not a form of may).
NO_FORMS = {"may", "wet"}        # wet: its -ing form is left off a page learners read (21 December 2026)

# Checked 30 November 2026, when Dante found knowed in the know matrix. The CMU Pronouncing Dictionary lists dialect,
# slang and rare forms beside standard ones, so a spelling being in it isn't enough.
# Verbs whose past is not -ed: no regular -ed form is offered for them (knew and known, not knowed).
IRREGULAR = {"know", "be", "do", "go", "see", "give", "get", "take", "make", "write", "ride", "read", "say", "keep",
             "eat", "sing", "forget", "beget", "mistake", "wind", "undo", "redo", "rewrite", "think", "bring", "buy",
             "catch", "teach", "find", "hold", "stand", "speak", "break", "choose", "drive", "fly", "grow", "throw"}
# Spellings the CMU list has that aren't standard written English, or are slang, archaic or rare as a plural or verb.
NOT_STANDARD = {"souths", "sunning", "golding", "glassed", "natured", "knowed", "beens", "dones", "moded", "informations", "todays", "somewheres", "aways", "prisoned",
                "duked", "duking", "illegals", "legals", "informals", "actives",
               "scientifics", "artisticals", "biggers", "regionals", "hotters", "laters", "newers", "nicers", "easiers"}


# Short glosses for the word flow's right-to-left reading (30 November 2026). Dante: read right to left, a word like
# education gives a literal gloss, part by part: ion, the act of; ate, making; duc, lead; e, out. Each is cut down from
# the part's full meaning on its family page or in parts.MEANS; a part with no short gloss here takes its family
# gloss up to the first colon or semicolon.
SHORT = {
    "-able": "able to be", "-acle": "a thing for", "-acy": "the state of", "-al": "to do with", "-ance": "the state of",
    "-ant": "doing", "-ar": "to do with", "-ary": "to do with", "-ate": "make", "-ation": "the act of", "-ative": "tending to",
    "-atory": "to do with", "-ature": "the act of", "-ed": "done", "-emia": "a blood condition", "-en": "make",
    "-ence": "the state of", "-end": "to be", "-ent": "being, doing", "-er": "one who", "-es": "more than one, or does", "-ess": "a woman who",
    "-et": "small", "-fic": "making", "-ful": "full of", "-fy": "make", "-i": "", "-ia": "a condition of", "-ial": "to do with",
    "-ible": "able to be", "-ic": "to do with", "-id": "having", "-ies": "", "-ific": "making", "-ify": "make", "-ile": "able to be",
    "-imen": "a result of", "-ing": "doing", "-ion": "the act of", "-ious": "full of", "-is": "", "-ise": "the skill of",
    "-ist": "one who", "-ity": "the state of", "-ive": "tending to", "-ize": "make", "-le": "", "-less": "without",
    "-ly": "in a way", "-ment": "the result of", "-n": "done", "-ness": "the state of being", "-o": "I", "-omenon": "a thing",
    "-on": "", "-or": "one who", "-ory": "to do with", "-ous": "full of", "-s": "more than one, or does", "-ship": "the state of",
    "-ty": "the state of", "-ule": "small", "-ume": "", "-uous": "full of", "-ure": "the act of", "-y": "having",
    "a-": "not, or on", "ab-": "away", "ac-": "to", "ad-": "to", "ana-": "up", "ap-": "to", "apo-": "away from", "as-": "to",
    "be-": "about", "cata-": "down", "circum-": "around", "co-": "together", "col-": "together", "com-": "together",
    "con-": "together", "de-": "down, away", "di-": "apart", "dia-": "through", "dis-": "not, apart", "dys-": "bad", "e-": "out",
    "ec-": "out", "em-": "in", "en-": "in", "enter-": "between", "epi-": "on", "ex-": "out", "for-": "away", "il-": "not, or in",
    "im-": "not, or in", "in-": "in, or not", "intel-": "between", "intro-": "inward", "mis-": "wrongly", "mono-": "one", "neg-": "not",
    "non-": "not", "omni-": "all", "over-": "too much", "pel-": "through", "peri-": "around", "post-": "after",
    "pre-": "before", "pro-": "forward", "re-": "again, back", "retro-": "backward", "se-": "apart", "su-": "under",
    "sub-": "under", "super-": "above", "sur-": "over", "tra-": "across", "tran-": "across", "trans-": "across",
    "un-": "not", "uni-": "one",
    "arm": "arm, weapons", "art": "art, skill", "lect": "gathered, chosen", "leg": "gather, read", "lege": "chosen",
    "duc": "lead", "mod": "a measure", "mode": "a measure", "scope": "look", "semble": "together", "spec": "look",
}


# The sense that fits the word (30 November 2026, Dante): where a part has two meanings, the gloss takes the one that
# fits this word. Each sense is one already in the part's full meaning on the site; these lists only choose between them.
WORD_SENSE = {
    "in-": {"not": {"informal", "incomprehensible", "indescribable"},
            "in, into": {"induce", "induct", "induction", "inductive", "inform", "informant", "information", "informative",
                         "informer", "inscribe", "inscribed", "inscription", "insignia", "inspect", "inspection", "inspector",
                         "misinform", "misinformation", "uninformed", "disinformation"}},
    "il-": {"not": {"illegal", "illegible", "illogical"},
            "in": {"illuminate", "illumination", "illustrate", "illustration", "illustrative", "illustrious"}},
    "im-": {"in": {"imprison"}},
    "re-": {"back": {"respect", "respectful", "disrespect", "reduce", "reducible", "reduction", "resign", "resignation", "rescind"},
            "again": {"recognize", "recognition", "recollect", "recollection", "reform", "reformation", "reformer", "reproduce", "reproduction"}},
    "-en": {"done": {"gotten", "forgotten"}, "make": {"lighten"}},
    "-er": {"a thing that": {"transformer", "transducer"}},
}
BASE_SENSE = {("de-", "scribe"): "down", ("de-", "script"): "down", ("de-", "tect"): "off"}
# After -able and -ible a verb base reads as done to: able to be written, able to be read.
PARTICIPLE = {"scribe": "written", "script": "written", "form": "formed", "duce": "led", "duct": "led", "leg": "read",
              "lig": "chosen", "lect": "chosen", "spect": "looked at", "spic": "looked at", "hend": "taken hold of",
              "hens": "taken hold of", "know": "known", "sign": "marked", "cogn": "known", "note": "noted"}


# A plain definition for each word a path can build (30 November 2026, Dante): the family pages' meanings, and for an
# inflected form the meaning of the word it is a form of, so the teacher has one ready as the learner's word list grows.
MEANS = {}
_MEANS_READ = [False]


def means():
    if not _MEANS_READ[0]:
        import roots
        for R in roots.ROOTS:
            if R.get("clusters"):
                for c, w, p, m, b in roots.cluster_words(R):
                    if m: MEANS.setdefault(w, m)
        _MEANS_READ[0] = True
    return MEANS


def definitions(words):
    M, out = means(), {}
    for path, w in words.items():
        m = M.get(w)
        if not m:
            ps = path.split("|")
            hw = words.get("|".join(ps[:-1])) if ps[-1] in INFL and len(ps) > 1 else None
            if hw and M.get(hw): m = f"a form of <i>{hw}</i>: {M[hw]}"
        if m: out[w] = m
    return out


def glosses(base, words):
    """The flow's gloss data for one matrix: each part's short gloss, the sense each word takes where a part has two,
    and the base read as done to, after -able or -ible."""
    keys = {k for path in words for k in path.split("|")}
    out = {"p": {k: short(k) for k in sorted(keys) if short(k) is not None}, "w": {}, "pp": {}, "l": {}}
    try:
        import parts as PT
        out["l"] = {k: PT.elided(k) for k in sorted(keys) if PT.elided(k)}
    except Exception:
        pass
    for path, w in words.items():
        ps = path.split("|")
        head = ps[:-1] if ps[-1] in INFL and len(ps) > 1 else ps
        root_w = words.get("|".join(head), w)                 # informed takes the sense of inform
        o = {}
        for k in ps:
            for g, ws in WORD_SENSE.get(k, {}).items():
                if root_w in ws or w in ws: o[k] = g
            if (k, base) in BASE_SENSE: o[k] = BASE_SENSE[(k, base)]
        if o: out["w"][w] = o
    if base in PARTICIPLE: out["pp"][base] = PARTICIPLE[base]
    return out


def short(k):
    """A part's short gloss for the flow's right-to-left reading, or None."""
    import re
    if k in SHORT: return SHORT[k]
    try:
        import roots, parts as PT
        g = roots.ROOT_PARTS.get(k) or roots.PARTS.get(k) or PT.MEANS.get(k)
    except Exception:
        g = None
    if not g: return None
    return re.split(r"[:;]", re.sub(r"<[^>]+>", "", g))[0].strip() or None


def _known(w):
    global _DICT
    if _DICT is None:
        import cmudict
        _DICT = set(cmudict.words())
    return w in _DICT


_PRON = None
def _end_stress(w):
    """True where a pronunciation of the word has its main stress on the last syllable, False where none has, None
    where the dictionary doesn't list the word."""
    global _PRON
    if _PRON is None:
        import cmudict
        _PRON = cmudict.dict()
    ps = _PRON.get(w)
    if not ps: return None
    return any([x for x in p if x[-1].isdigit()][-1].endswith("1") for p in ps if any(x[-1].isdigit() for x in p))


def forms(w, parts):
    """A word's inflected forms (24 November 2026): -s or -es, -ed, -ing, with the joins written into the sum: the e
    drops (pro + duc(e) + ing), y turns to i (sign + i + fy>i + es), or the last consonant doubles. Only spellings
    the CMU Pronouncing Dictionary lists are kept, so a noun gets its plural and a verb its -ed and -ing."""
    import re
    if parts[-1] in INFL or not re.fullmatch(r"[a-z]+", w) or w in NO_FORMS: return []
    last, head, out = parts[-1], parts[:-1], []
    drop = lambda p: p[:-1] + "(e)" if p.endswith("e") else p
    cy = re.search(r"[^aeiou]y$", w)
    if re.search(r"(s|x|z|ch|sh)$", w): out.append((w + "es", parts + ["-es"]))
    elif re.search(r"[cgsz]e$", w): out.append((w + "s", head + [drop(last), "-es"]))     # scienc(e) + es: the e of -es is said (30 November 2026, Dante)
    elif cy: out.append((w[:-1] + "ies", head + [last + ">i", "-es"]))
    else: out.append((w + "s", parts + ["-s"]))
    if w.endswith("e"):
        out += [(w + "d", head + [drop(last), "-ed"]), (w[:-1] + "ing", head + [drop(last), "-ing"])]
    elif cy:
        out += [(w[:-1] + "ied", head + [last + ">i", "-ed"]), (w + "ing", parts + ["-ing"])]
    else:
        plain = [(w + "ed", parts + ["-ed"]), (w + "ing", parts + ["-ing"])]
        if re.search(r"[^aeiou][aeiou][bdgklmnprt]$", w):
            # The last consonant doubles where the stress is on the last syllable (prefer, preferred) and stays single
            # where it isn't (offer, offered). The dictionary also lists misspellings such as prefered, so the stress
            # decides which spelling is kept (18 December 2026). A final l may double either way (travelled).
            twice = [(w + w[-1] + "ed", head + [last + "+" + w[-1], "-ed"]), (w + w[-1] + "ing", head + [last + "+" + w[-1], "-ing"])]
            end = _end_stress(w)
            out += twice if end else plain + (twice if end is None or w.endswith("l") else [])
        else:
            out += plain
    return [(f, ps) for f, ps in out if _known(f) and f not in NOT_STANDARD
            and not (ps[-1] == "-ed" and _key(ps[-2]) in IRREGULAR)]


def analyse(base, sums):
    """The matrix's boxes and its words: ({position: {part: {words}}}, {"pre|base|suf": word}). Positions count out
    from the base: -1 is the prefix next to it, 1 the suffix next to it. Each word brings its inflected forms."""
    return _analyse(base, sums)[:2]


def _analyse(base, sums):
    """analyse, and a third thing: {path: the sum as written} for each word whose join changes a letter, so the path
    line can show hap + p + y and not hap + y (1 December 2026)."""
    cols, words, shown = {}, {}, {}
    have = {w for w, _ in sums}
    extra = [f for w, ps in sums for f in forms(w, list(ps)) if f[0] not in have]
    seen = set()
    sums = list(sums) + [f for f in extra if not (f[0] in seen or seen.add(f[0]))]
    for w, parts in sums:
        ks = [_key(p) for p in parts]
        try: i = next(n for n, k in enumerate(ks) if k.strip("-") == base)
        except StopIteration: continue
        pre, suf = ks[:i], ks[i + 1:]
        if not pre and not suf: words[base] = w; continue
        for d, k in enumerate(reversed(pre), 1): cols.setdefault(-d, {}).setdefault(k, set()).add(w)
        for d, k in enumerate(suf, 1): cols.setdefault(d, {}).setdefault(k, set()).add(w)
        words["|".join(pre + [base] + suf)] = w
        if any(c in p for p in parts for c in "+>("):
            try:
                import parts as PT
                shown["|".join(pre + [base] + suf)] = " + ".join("(y&rarr;i)" if p == "-y>i" else PT.split_part(p)[1] for p in parts)
            except Exception:
                pass
    return cols, words, shown


def branch_sums(R):
    """A base family's sums as the flow reads them (1 December 2026): happ is hap+p, the i of happily is -y>i, and the
    prefixes and suffixes carry their hyphens. The same reading parts.collect gives them."""
    import parts as PT
    out = []
    for _, _, ws in R["branches"]:
        for w, parts, sp, mean in ws:
            if not parts: continue
            ps = []
            for i, p in enumerate(parts):
                if p == "happ": ps.append("hap+p")
                elif p == "i": ps.append("-y>i")
                elif i == 0 and p in PT.PREFIXES and len(parts) > 1: ps.append(p + "-")
                elif i > 0 and p in PT.SUFFIXES: ps.append("-" + p)
                else: ps.append(p)
            out.append((w, ps))
    return out + [(w, ps) for w, ps in R.get("flow_more", []) if w not in {x for x, _ in out}]


MIN_CARDS = 3          # a matrix with this many words or more gets its own set of morpheme cards


def card_sets():
    """Every family matrix worth a set of morpheme cards: [(base, family, family label, cluster key, sums)], one per
    base spelling, the same list the family pages and the cards page both read."""
    import roots
    out, seen = [], set()
    for R in roots.ROOTS:
        if not R.get("clusters"):                          # a base family (hap): one set on its base, with the flow's own sums
            sums = branch_sums(R)
            if len(analyse(R["root"], sums)[1]) >= MIN_CARDS and R["root"] not in seen:
                seen.add(R["root"]); out.append((R["root"], R["slug"], R["label"], "", sums))
            continue
        words = roots.cluster_words(R)
        for c in R["clusters"]:
            for sp in c["spells"]:
                if sp in seen: continue
                # every cluster of the family that has this spelling: sign silent and sign said make one set of cards
                sums = [(w, p) for c2, w, p, m, b in words if sp in c2["spells"] and p]
                if len(analyse(sp, sums)[1]) >= MIN_CARDS:
                    seen.add(sp); out.append((sp, R["slug"], R["label"], c["key"], sums))
    return out


_SETS = None


def cards_href(base, up=""):
    global _SETS
    if _SETS is None: _SETS = {b for b, *_ in card_sets()}
    return f"{up}tents/{base}.html" if base in _SETS else None


def _label(k):
    """A part as the flow and the boxes show it: tran(s) for tran-, the letter it lost in brackets."""
    try:
        import parts as PT
        return PT.elided(k) or k.strip("-")
    except Exception:
        return k.strip("-")


def build(base, sums, label=None, up=""):
    """base: the part's key ('tect'); sums: [(word, [part, ...])], parts as the sums write them ('pro-', 'tect',
    '-ion', '-at(e)'). Returns the matrix's html, or '' if no word adds anything to the base. up: the path to the
    site's root, for the link to this matrix's morpheme cards."""
    cols, words, shown = _analyse(base, sums)
    if not words: return ""
    order = lambda col: sorted(col, key=lambda k: (-len(col[k]), k))
    def box(pos):
        col = cols[pos]
        ps = "".join(f'<button type="button" class="mp" data-pos="{pos}" data-p="{html.escape(k)}">{html.escape(_label(k))}</button>' for k in order(col))
        return f'<div class="mcol" data-pos="{pos}">{ps}</div>'
    pre = "".join(box(p) for p in sorted(p for p in cols if p < 0))
    suf = "".join(box(p) for p in sorted(p for p in cols if p > 0))
    chips = "".join(f'<button type="button" class="mw" data-path="{html.escape(k)}">{html.escape(w)}</button>'
                    for k, w in sorted(words.items(), key=lambda kv: (kv[0].count("|"), kv[1])))
    data = json.dumps(words, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    gl = json.dumps({**glosses(base, words), "s": shown}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    df = json.dumps(definitions(words), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (f'<div class="mtx" data-base="{html.escape(base)}" data-mv="flow" data-dir="ltr" role="group" aria-label="{html.escape(label or base)}: the word matrix">'
            '<div class="mbar"><button type="button" class="mfull" aria-pressed="false">Full screen</button>'
            '<span class="mvsw" role="group" aria-label="View"><button type="button" data-mv="flow" aria-pressed="true">Word flow</button><button type="button" data-mv="boxes" aria-pressed="false">Matrix</button></span>'
            '<button type="button" class="mdirb" aria-pressed="false">Right to left</button></div>'
            '<div class="masm" aria-live="polite"><div class="walk-stage masm-stage" role="img" aria-label="The word being built, marked" title="Tap to build it again"></div><p class="masm-cap"></p></div>'
            '<div class="mflow"></div>'
            f'<div class="mgrid">{pre}<div class="mcol mbase"><span>{html.escape(base)}</span></div>{suf}</div>'
            f'<p class="mpath" aria-live="polite">Tap the parts to build a path. Any place can be skipped.</p><p class="mgloss" hidden></p>'
            f'<div class="mlist"><span>Words in it:</span> {chips}</div>'
            + (f'<p class="mcards"><a href="{cards_href(base, up)}">Morpheme cards for this matrix</a>, to print and stand up.</p>' if cards_href(base) else "")
            + f'<script type="application/json" class="mdata">{data}</script><script type="application/json" class="mgl">{gl}</script><script type="application/json" class="mdef">{df}</script></div>')


CSS = """
/* word matrices (24 November 2026): Ramsden's matrix, built from the site's word sums */
.mtx { margin: 14px 0 18px; }
.mgrid { display: flex; align-items: center; flex-wrap: wrap; gap: 0; }
.mcol { display: grid; gap: 2px; padding: 8px 10px; border: 2px solid var(--ink); background: var(--card); margin-left: -2px; }
.mcol:first-child { margin-left: 0; }
.mbase { padding: 14px 20px; border-width: 3px; font-family: var(--display, serif); font-size: 1.9rem; color: var(--verb); z-index: 1; }
.mp { font: inherit; font-size: 1rem; line-height: 1.25; text-align: left; border: 0; border-radius: 6px; padding: 2px 8px; background: transparent; color: var(--ink); cursor: pointer; }
.mp:hover { background: var(--line); }
.mp.on { background: var(--ink); color: var(--paper); }
.mpath { margin: 10px 0 4px; min-height: 1.5em; color: var(--soft); }
.mpath b { color: var(--ink); font-weight: 600; }
.mpath .yes { color: var(--subject); font-weight: 600; }
.mpath .mdf { color: var(--ink); }
.mpath .test { color: var(--verb); }
.mlist { display: flex; flex-wrap: wrap; gap: 4px 6px; align-items: baseline; font-size: 0.9rem; color: var(--soft); margin: 0; }
.mlist .mw { font: inherit; font-style: italic; border: 1px solid var(--line); border-radius: 999px; padding: 1px 10px; background: transparent; color: var(--ink); cursor: pointer; }
.mlist .mw.on { border-color: var(--ink); }
.mx-switch { display: inline-flex; gap: 2px; padding: 2px; border: 1px solid var(--line); border-radius: 999px; margin: 0 0 12px; }
.mx-switch button { font: inherit; font-size: 0.85rem; border: 0; border-radius: 999px; padding: 5px 14px; background: transparent; color: var(--soft); cursor: pointer; }
.mx-switch button[aria-checked="true"] { background: var(--ink); color: var(--paper); }
.cx.mtxview .cgroup, .cx.mtxview .pcard { display: none; }
.cx:not(.mtxview) .mtx { display: none; }
/* 19 December 2026, Dante: in the flow view the flows come first and what is said about them comes after */
.cx.mtxview > .wrap, .cx.ftx:not(.treeview) > .wrap { display: flex; flex-direction: column; }
.cx.mtxview > .wrap > *, .cx.ftx:not(.treeview) > .wrap > * { order: 2; }
.cx.mtxview > .wrap > h2, .cx.mtxview > .wrap > .mx-switch, .cx.mtxview > .wrap > .cchips, .cx.mtxview > .wrap > .cpanels, .cx.mtxview > .wrap > .ft-flow,
.cx.ftx:not(.treeview) > .wrap > h2, .cx.ftx:not(.treeview) > .wrap > .mx-switch, .cx.ftx:not(.treeview) > .wrap > .ft-flow { order: 1; }
.cx > .wrap > .mx-switch { align-self: flex-start; }
.cx.mtxview > .wrap > h2 { display: none; }   /* 21 December 2026: in the flow view the heading goes, so the flow sits higher */
.cx.mtxview .cpanel { flex-direction: column; }
html:not(.cx-on) .cx.mtxview .cpanel, .cx-on .cx.mtxview .cpanel.on { display: flex; }
.cx.mtxview .cpanel > * { order: 2; }
.cx.mtxview .cpanel > h3, .cx.mtxview .cpanel > .mtx { order: 1; }
.cx.mtxview .cpanel > h3 { margin-bottom: 8px; }
.cx.mtxview .cpanel > .rh { margin-top: 10px; }
.hero.cx-up { padding-bottom: 0; min-height: 0; }
.hero.cx-up h1 { margin-bottom: 0; }
.hero.cx-up + .cx, .hero.cx-up + .s-only + .cx { padding-top: 6px; margin-top: 0; }
.cx-about { order: 2; margin-top: 18px; }
.cx-about:empty { display: none; }
.ppart .mtx[hidden] { display: none; }
.mcards { margin: 8px 0 0; font-size: 0.9rem; }
.mfull { font: inherit; font-size: 0.85rem; border: 1px solid var(--line); border-radius: 999px; padding: 4px 12px; background: var(--card); color: var(--ink); cursor: pointer; margin: 0 0 10px; }
.mtx.mfs { position: fixed; inset: 0; z-index: 200; margin: 0; background: var(--paper); overflow: auto; padding: 3vh 4vw; display: grid; align-content: safe center; justify-items: center; gap: 2vh; }
.mtx.mfs .mfull { position: fixed; top: 14px; right: 16px; font-size: 1rem; padding: 8px 16px; }
.mtx.mfs .mcol { padding: 1.2vh 1.4vw; border-width: 3px; margin-left: -3px; }
.mtx.mfs .mcol:first-child { margin-left: 0; }
.mtx.mfs .mp { font-size: clamp(1.3rem, 2.8vw, 2.8rem); padding: 0.2vh 0.8vw; }
.mtx.mfs .mbase { font-size: clamp(2.8rem, 6.5vw, 6.5rem); padding: 2vh 2.4vw; border-width: 5px; }
.mtx.mfs .mpath { font-size: clamp(1.1rem, 2.2vw, 2.1rem); text-align: center; }
.mtx.mfs .mlist { font-size: clamp(0.95rem, 1.6vw, 1.5rem); justify-content: center; max-width: 92vw; }
.mtx.mfs .mcards { display: none; }
body.mfs-on { overflow: hidden; }
/* the assembly (29 November 2026): on the full screen, the word being built is drawn above the matrix, a join at a time */
.masm { display: none; }
.mtx.mfs .masm { display: grid; justify-items: center; gap: 0.6vh; width: 100%; }
.mtx.mfs .masm-stage { margin: 0; padding: 0; border: 0; background: transparent; height: 30vh; width: 100%; }
.mtx.mfs .masm-stage svg { width: auto; max-width: 92vw; height: 100%; max-height: 30vh; }
.mtx.mfs .masm-stage .plainp { font-family: Lexend, system-ui, sans-serif; font-size: clamp(2rem, 6vw, 5rem); color: var(--ink); display: flex; align-items: center; gap: 0.35em; }
.mtx.mfs .masm-stage .plainp i { width: 0; height: 1.3em; border-left: 3px dashed var(--modal); }
.mtx.mfs .masm-cap { margin: 0; min-height: 1.5em; font-size: clamp(1rem, 1.8vw, 1.6rem); color: var(--soft); text-align: center; }
.mtx.mfs .masm-cap i { font-family: var(--display, serif); color: var(--ink); }
.mx-open { font: inherit; font-size: 0.85rem; border: 1px solid var(--line); border-radius: 999px; padding: 4px 12px; background: var(--card); color: var(--ink); cursor: pointer; margin: 4px 0; }
/* word flows (30 November 2026): Dante Wetherow's view of the matrix, after Ramsden and Bowers; the default, with the box matrix a tap away */
.mbar { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 0 0 10px; }
.mbar .mfull { margin: 0; }
.mvsw { display: inline-flex; gap: 2px; padding: 2px; border: 1px solid var(--line); border-radius: 999px; }
.mvsw button, .mdirb { font: inherit; font-size: 0.85rem; border: 0; border-radius: 999px; padding: 4px 12px; background: transparent; color: var(--soft); cursor: pointer; }
.mvsw button[aria-pressed="true"] { background: var(--ink); color: var(--paper); }
.mdirb { border: 1px solid var(--line); }
.mdirb[aria-pressed="true"] { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.mtx[data-mv="flow"] .mgrid { display: none; }
.mtx[data-mv="boxes"] .mflow, .mtx[data-mv="boxes"] .mdirb, .mtx[data-mv="boxes"] .mgloss { display: none; }
.mtx, .cpanels, .cpanel { min-width: 0; max-width: 100%; }
.mflow { overflow-x: auto; max-width: 100%; }
.mflow svg { display: block; }
.fn rect { fill: var(--card); stroke: var(--ink); stroke-width: 1.4; }
.fn text { font-family: var(--body); font-size: 15px; fill: var(--ink); dominant-baseline: central; text-anchor: middle; }
.fn { cursor: pointer; }
.fn:hover rect { fill: var(--line); }
.fn:focus-visible { outline: none; }
.fn:focus-visible rect { stroke: var(--modal); stroke-width: 3; }
.fn.on rect { fill: var(--ink); stroke: var(--ink); }
.fn.on text { fill: var(--paper); }
.fn.fb { cursor: default; }
.fn.fb rect { stroke-width: 2.6; fill: var(--card); }
.fn.fb text { font-family: var(--display, serif); font-size: 24px; fill: var(--verb); }
.fe { fill: none; stroke: var(--soft); stroke-opacity: 0.45; stroke-width: 1.4; }
.fe.on { stroke: var(--verb); stroke-opacity: 1; stroke-width: 2.6; }
.fdim .fe:not(.on) { stroke-opacity: 0.18; }
.ftd { fill: var(--soft); fill-opacity: 0.6; } .fto { fill: var(--verb); }
.mgloss { margin: 2px 0 6px; display: flex; flex-wrap: wrap; gap: 4px 8px; align-items: baseline; }
.mgloss span b { font-weight: 600; color: var(--verb); }
.mgloss i { font-style: normal; color: var(--soft); }
.mgloss small { flex-basis: 100%; color: var(--soft); font-size: 0.82rem; }
.mtx.mfs .mbar { justify-content: center; }
.mtx.mfs .mflow { width: 92vw; overflow: visible; }
.mtx.mfs .mflow svg { width: 100%; height: 36vh; }
.mgloss[hidden] { display: none; }
.mtx.mfs .mgloss { font-size: clamp(1rem, 2vw, 1.8rem); justify-content: center; }
/* full screen on one screen (30 November 2026, Dante on an iPad Pro, as on a board): nothing to scroll, so nothing
   bumps the page out of full screen; the marked word no bigger than the plain parts; the word sum builds below it */
.mtx.mfs { display: flex; flex-direction: column; align-items: center; justify-content: flex-start; height: 100vh; height: 100dvh; overflow: hidden; padding: 1.5vh 3vw; gap: 1vh; }
.mtx.mfs > * { flex: 0 0 auto; }
.mtx.mfs .masm { width: 100%; gap: 0; }
.mtx.mfs .masm-stage { height: 15vh; }
.mtx.mfs .masm-stage svg { height: 15vh; max-height: 15vh; }
.mtx.mfs .masm-stage .plainp { font-size: clamp(1.4rem, 4vw, 3.2rem); }
.mtx.mfs .masm-cap { display: none; }
.mtx.mfs .mflow { flex: 1 1 0; min-height: 0; width: 94vw; }
.mtx.mfs .mflow svg { width: 100%; height: 100%; }
.mtx.mfs .mgrid { flex: 1 1 0; min-height: 0; overflow: auto; align-content: safe center; justify-content: safe center; }
.mtx.mfs .mpath { margin: 0; }
.mtx.mfs .mlist { max-height: 15vh; overflow-y: auto; font-size: clamp(0.85rem, 1.2vw, 1.15rem); }
"""

JS = """<script>(() => {
  const labs = m => m._labs || (m._labs = (JSON.parse((m.querySelector('.mgl') || {}).textContent || '{}').l) || {});
  const lab = (m, p) => labs(m)[p] || p.replace(/^-|-$/g, '');
  const join = (ps, m) => ps.map(p => m ? lab(m, p) : p.replace(/^-|-$/g, '')).join(' + ');
  function state(m) {
    const base = m.dataset.base, sel = [...m.querySelectorAll('.mp.on')].map(b => [+b.dataset.pos, b.dataset.p]);
    const pre = sel.filter(s => s[0] < 0).sort((a, b) => a[0] - b[0]).map(s => s[1]);
    const suf = sel.filter(s => s[0] > 0).sort((a, b) => a[0] - b[0]).map(s => s[1]);
    return pre.concat([base], suf);
  }
  // The assembly, on the full screen (29 November 2026): the word being built, drawn above the matrix. A word of the
  // family plays its own build from the Word walk's drawings: the first part marked, each join with what it changes,
  // then the whole word with every mark and its seams. A path that isn't in the family shows its parts with seams.
  const css = document.querySelector('link[rel="stylesheet"][href*="site.css"]'), up = css ? css.getAttribute('href').replace(/site\\.css.*$/, '') : '', wcache = {};
  const wid = w => 'w-' + w.toLowerCase().replace(/[\u2019']/g, '_').replace(/[^a-z0-9_]+/g, '-').replace(/^-|-$/g, '');
  const svgOf = d => `<svg viewBox="0 0 ${d.W} ${d.H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${d.svg}</svg>`;
  async function assemble(m, path, w) {
    const st = m.querySelector('.masm-stage'), cap = m.querySelector('.masm-cap'); if (!st) return;
    const run = (m._run = (m._run || 0) + 1), live = () => m._run === run, wait = ms => new Promise(r => setTimeout(r, ms));
    const out = m.querySelector('.mpath'), done = () => { if (m._fin && live()) { out.innerHTML = m._fin; m._fin = null; } };
    let nj = 0; const sumTo = n => { if (m._fin && live()) out.innerHTML = '<b>' + join(path.slice(0, Math.min(n, path.length)), m) + '</b>'; };
    const plain = () => { done(); st.innerHTML = '<span class="plainp">' + path.map(p => '<span>' + p.replace(/^-|-$/g, '').replace(/[<&]/g, '') + '</span>').join('<i></i>') + '</span>'; cap.innerHTML = ''; };
    const whole = (f, ms) => { st.innerHTML = svgOf(f); st.querySelectorAll('line.nz4').forEach(l => { l.setAttribute('pathLength', '1'); l.classList.add('dr'); });
      st.getBoundingClientRect(); requestAnimationFrame(() => st.querySelectorAll('[class*="nz"]').forEach(el => { if (el.classList.contains('tip')) el.style.transitionDelay = '.8s'; el.classList.add('on'); })); return wait(ms); };
    st.onclick = () => assemble(m, path, w);
    if (!w) { plain(); return; }
    let rec = wcache[w];
    if (rec === undefined) { try { const r = await fetch(up + 'walk/' + wid(w) + '.json'); rec = wcache[w] = r.ok ? await r.json() : null; } catch (e) { rec = wcache[w] = null; } }
    if (!live()) return;
    const f = rec && rec.forms && rec.forms[0]; if (!f) { plain(); return; }
    for (const b of (f.build || [])) {
      if (b.kind === 'walk') { cap.innerHTML = 'Start with <i>' + b.w + '</i>.'; await whole(b, 1500); }
      else { st.innerHTML = svgOf(b); cap.innerHTML = b.kind === 'join' ? b.cap : '<i>' + b.w + '</i>'; if (b.kind === 'join') sumTo(++nj + 1);
        await wait(b.kind === 'word' ? 1400 : /class="j[mpn]/.test(b.svg) ? 5600 : /jsh|jsl/.test(b.svg) ? 4300 : 3200); }
      if (!live()) return;
    }
    cap.innerHTML = '<i>' + rec.w + '</i>' + (f.sumtxt ? ': ' + f.sumtxt : '');
    done(); whole(f, 0);
  }
  // Word flows (30 November 2026): Dante Wetherow's view of the matrix, after Ramsden and Bowers. Each part is a node;
  // an arrow joins two parts only where they sit side by side in a word of the family. Built from the same data.
  const SVGNS = 'http://www.w3.org/2000/svg';
  const sv = (n, a) => { const e = document.createElementNS(SVGNS, n); for (const k in a) e.setAttribute(k, a[k]); return e; };
  const bare = p => p.replace(/^-|-$/g, '');
  let fuid = 0;
  function flowModel(m) {
    if (m._fm) return m._fm;
    const words = JSON.parse(m.querySelector('.mdata').textContent), base = m.dataset.base, nodes = {}, edges = {};
    const id = (pos, p) => pos + ':' + p;
    nodes[id(0, base)] = { pos: 0, p: base, nb: [] };
    for (const path of Object.keys(words)) {
      const ps = path.split('|'), i = ps.indexOf(base); if (i < 0) continue;
      const ids = ps.map((p, n) => id(n - i, p));
      ids.forEach((k, n) => { if (!nodes[k]) nodes[k] = { pos: n - i, p: ps[n], nb: [] }; });
      for (let n = 0; n < ids.length - 1; n++) { const a = ids[n], b = ids[n + 1];
        if (!edges[a + '>' + b]) { edges[a + '>' + b] = { a, b }; nodes[a].nb.push(b); nodes[b].nb.push(a); } }
    }
    const cols = {}; for (const k in nodes) (cols[nodes[k].pos] = cols[nodes[k].pos] || []).push(k);
    const ps = Object.keys(cols).map(Number).sort((a, b) => a - b), y = {}; y[id(0, base)] = 0;
    const RH = 44;
    [-1, 1].forEach(side => ps.filter(p => side < 0 ? p < 0 : p > 0).sort((a, b) => Math.abs(a) - Math.abs(b)).forEach(p => {
      const inner = p - Math.sign(p);
      const bary = k => { const ns = nodes[k].nb.filter(n => nodes[n].pos === inner && n in y); return ns.length ? ns.reduce((s, n) => s + y[n], 0) / ns.length : 0; };
      cols[p].sort((a, b) => bary(a) - bary(b) || nodes[b].nb.length - nodes[a].nb.length || (a < b ? -1 : 1));
      cols[p].forEach((k, n) => { y[k] = (n - (cols[p].length - 1) / 2) * RH; });
    }));
    const wOf = k => nodes[k].pos === 0 ? Math.max(60, 16 * base.length + 30) : Math.max(38, 9 * lab(m, nodes[k].p).length + 22);
    const colW = {}; ps.forEach(p => { colW[p] = Math.max(...cols[p].map(wOf)); });
    const gap = 54, x = {}; let cx = 6; ps.forEach(p => { x[p] = cx; cx += colW[p] + gap; });
    const vals = Object.values(y), top = Math.min(...vals), bot = Math.max(...vals);
    return (m._fm = { words, base, nodes, edges, x, y, colW, wOf, W: cx - gap + 6, H: bot - top + 64, mid: 32 - top, id, uid: ++fuid });
  }
  const linked = (F, a, b) => !!(F.edges[a + '>' + b] || F.edges[b + '>' + a]);
  function selOf(m) { const s = {}; m.querySelectorAll('.mp.on').forEach(b => { s[+b.dataset.pos] = b.dataset.p; }); return s; }
  function setSel(m, s) {
    m.querySelectorAll('.mp').forEach(b => b.classList.toggle('on', s[+b.dataset.pos] === b.dataset.p));
    say(m);
  }
  // A tap in the flow keeps the path on the arrows: the parts between the tapped one and the base are filled in or
  // swapped for ones an arrow joins, and parts further out that no longer join are dropped.
  function flowPick(m, pos, p) {
    const F = flowModel(m), s = selOf(m), sg = Math.sign(pos), at = q => q === 0 ? F.id(0, F.base) : F.id(q, s[q]);
    if (s[pos] === p) { Object.keys(s).map(Number).filter(q => Math.sign(q) === sg && Math.abs(q) >= Math.abs(pos)).forEach(q => delete s[q]); return setSel(m, s); }
    s[pos] = p;
    for (let q = pos - sg; q !== 0; q -= sg) {
      const outer = at(q + sg);
      if (s[q] !== undefined && linked(F, at(q), outer)) continue;
      const c = Object.keys(F.nodes).find(k => F.nodes[k].pos === q && linked(F, k, outer));
      if (c) s[q] = F.nodes[c].p; else delete s[q];
    }
    for (let q = pos + sg; s[q] !== undefined; q += sg) {
      if (!linked(F, at(q), at(q - sg))) { Object.keys(s).map(Number).filter(r => Math.sign(r) === sg && Math.abs(r) >= Math.abs(q)).forEach(r => delete s[r]); break; }
    }
    setSel(m, s);
  }
  function drawFlow(m) {
    const box = m.querySelector('.mflow'); if (!box) return;
    const F = flowModel(m), rtl = m.dataset.dir === 'rtl', path = state(m), i = path.indexOf(F.base);
    const ids = path.map((p, n) => F.id(n - i, p)), onN = new Set(ids), onE = new Set();
    for (let n = 0; n < ids.length - 1; n++) onE.add(ids[n] + '>' + ids[n + 1]);
    const svg = sv('svg', { viewBox: '0 0 ' + F.W + ' ' + F.H, width: F.W, height: F.H, class: 'fsvg' });
    const defs = sv('defs', {});
    ['d', 'o'].forEach(t => { const mk = sv('marker', { id: 'ft' + t + F.uid, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 9, markerHeight: 9, markerUnits: 'userSpaceOnUse', orient: 'auto' });
      mk.appendChild(sv('path', { d: 'M0,0 L10,5 L0,10 z', class: 'ft' + t })); defs.appendChild(mk); });
    svg.appendChild(defs);
    const geo = k => { const n = F.nodes[k], w = F.wOf(k); let x0 = F.x[n.pos] + (F.colW[n.pos] - w) / 2; if (rtl) x0 = F.W - x0 - w;
      return { x0, w, yc: F.mid + F.y[k], h: n.pos === 0 ? 46 : 32 }; };
    const g = sv('g', { class: ids.length > 1 ? 'fdim' : '' });
    for (const key in F.edges) {
      const { a, b } = F.edges[key], A = geo(a), B = geo(b), on = onE.has(key);
      const sx = rtl ? A.x0 : A.x0 + A.w, ex = rtl ? B.x0 + B.w + 1 : B.x0 - 1, dx = (ex - sx) / 2;
      g.appendChild(sv('path', { class: 'fe' + (on ? ' on' : ''), d: 'M' + sx + ',' + A.yc + ' C' + (sx + dx) + ',' + A.yc + ' ' + (ex - dx) + ',' + B.yc + ' ' + ex + ',' + B.yc,
        'marker-end': 'url(#ft' + (on ? 'o' : 'd') + F.uid + ')' }));
    }
    svg.appendChild(g);
    for (const k in F.nodes) {
      const n = F.nodes[k], G = geo(k), isB = n.pos === 0, on = onN.has(k);
      const nd = sv('g', { class: 'fn' + (isB ? ' fb' : '') + (on && !isB ? ' on' : '') });
      if (!isB) { nd.setAttribute('tabindex', '0'); nd.setAttribute('role', 'button'); nd.setAttribute('aria-pressed', on ? 'true' : 'false');
        nd.setAttribute('aria-label', lab(m, n.p) + (n.pos < 0 ? ', prefix' : ', suffix'));
        const go = () => flowPick(m, n.pos, n.p);
        nd.addEventListener('click', go); nd.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } }); }
      nd.appendChild(sv('rect', { x: G.x0, y: G.yc - G.h / 2, width: G.w, height: G.h, rx: isB ? 6 : 4 }));
      const t = sv('text', { x: G.x0 + G.w / 2, y: G.yc }); t.textContent = lab(m, n.p); nd.appendChild(t);
      svg.appendChild(nd);
    }
    const had = box.contains(document.activeElement) ? document.activeElement.getAttribute('aria-label') : null;
    box.replaceChildren(svg);
    if (had) { const f = [...svg.querySelectorAll('.fn')].find(e => e.getAttribute('aria-label') === had); if (f) f.focus(); }
  }
  // Read right to left, the flow gives a literal gloss: the last part first, back to the first (education: the act
  // of, make, lead, out). A starting point for the meaning, not a definition.
  function gloss(m, path) {
    const el = m.querySelector('.mgloss'); if (!el) return;
    if (m.dataset.dir !== 'rtl' || m.dataset.mv === 'boxes' || path.length < 2) { el.hidden = true; return; }
    const G = JSON.parse((m.querySelector('.mgl') || {}).textContent || '{}'), P = G.p || {}, PP = G.pp || {};
    const w = JSON.parse(m.querySelector('.mdata').textContent)[path.join('|')], O = (G.w || {})[w] || {}, base = m.dataset.base;
    const g = (p, n) => { if (p === base && PP[p] && ['-able', '-ible'].includes(path[n + 1])) return PP[p]; return O[p] || P[p]; };
    const bits = path.map((p, n) => [p, g(p, n)]).reverse().filter(([p, t]) => t !== '').map(([p, t]) => '<span><b>' + lab(m, p) + '</b> ' + (t || '?') + '</span>');
    el.innerHTML = 'Read from the right: ' + bits.join('<i aria-hidden="true">&larr;</i>') + '<small>A literal gloss, part by part. Check it against the meaning.</small>';
    el.hidden = false;
  }
  function view(m, v) {
    m.dataset.mv = v; m.querySelectorAll('.mvsw button').forEach(b => b.setAttribute('aria-pressed', b.dataset.mv === v));
    if (v === 'flow') drawFlow(m); gloss(m, state(m));
  }
  document.addEventListener('click', e => {
    const v = e.target.closest('.mtx .mvsw button'), d = e.target.closest('.mtx .mdirb');
    if (v) view(v.closest('.mtx'), v.dataset.mv);
    if (e.target.closest('.cchip')) document.querySelectorAll('.mtx').forEach(reset);   // a new spelling opens as a flow, left to right
    if (d) { const m = d.closest('.mtx'), r = m.dataset.dir !== 'rtl'; m.dataset.dir = r ? 'rtl' : 'ltr'; d.setAttribute('aria-pressed', r);
      drawFlow(m); gloss(m, state(m)); }
  });
  // Pulling in (17 December 2026, Dante): with a path chosen, each part on it other than the flow's own centre can
  // draw in its own flow, every word here that has that part, under this one. Those flows are files in flows/,
  // fetched when asked for. A pulled-in flow is a flow like any other, so a part chosen in it can pull in another.
  let pullIdx = null;
  const pidOf = p => 'p-' + (p.endsWith('-') ? 'pre-' : p.startsWith('-') ? 'suf-' : '') + p.replace(/^-|-$/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  async function pullBar(m, path) {
    let bar = m.querySelector(':scope > .mpull-bar');
    if (!bar) { bar = document.createElement('p'); bar.className = 'mpull-bar'; const l = m.querySelector(':scope > .mgloss') || m.querySelector(':scope > .mpath'), l2 = m.querySelector(':scope > .mlist'); if (l) l.after(bar); else if (l2) l2.before(bar); else return; }   // right under the word sum and its meaning (Dante, 22 December 2026), where it used to sit under the list of words
    const base = m.dataset.base, own = pidOf(base), wanted = path.join('|');
    bar.dataset.for = wanted; bar.hidden = true;
    if (path.length < 2) return;
    if (pullIdx === null) { try { const r = await fetch(up + 'flows/index.json'); pullIdx = r.ok ? await r.json() : {}; } catch (e) { pullIdx = {}; } }
    if (bar.dataset.for !== wanted) return;
    const ps = path.filter(p => p !== base).map(p => [p, pidOf(p)]).filter(([p, id]) => pullIdx[id] && id.replace(/^p-(pre-|suf-)/, 'p-') !== own);
    if (!ps.length) return;
    bar.innerHTML = '<span>Pull in every word with:</span> ' + ps.map(([p, id]) => '<button type="button" class="mpull" data-pid="' + id + '">' + lab(m, p) + ' <small>' + pullIdx[id] + '</small></button>').join(' ');
    bar.hidden = false;
  }
  document.addEventListener('click', async e => {
    const x = e.target.closest('.mpulled-x'); if (x) { x.closest('.mpulled').remove(); return; }
    const b = e.target.closest('.mpull'); if (!b) return;
    const m = b.closest('.mtx'), id = b.dataset.pid;
    let host = m.nextElementSibling; if (!host || !host.classList.contains('mpulls')) { host = document.createElement('div'); host.className = 'mpulls'; m.after(host); }
    const had = host.querySelector(':scope > .mpulled[data-pid="' + id + '"]'); if (had) { had.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); return; }
    let d = null; try { const r = await fetch(up + 'flows/' + id + '.json'); d = r.ok ? await r.json() : null; } catch (err) {}
    if (!d) return;
    const box = document.createElement('div'); box.className = 'mpulled'; box.dataset.pid = id;
    box.innerHTML = '<p class="mpulled-h"><b></b>: the words here that have it, ' + d.n + ' in all <button type="button" class="mpulled-x">Remove</button></p>' + d.h;
    box.querySelector('.mpulled-h b').textContent = d.k;
    host.prepend(box); box.querySelectorAll('.mtx').forEach(reset);
    box.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  });
  function say(m) {
    const words = JSON.parse(m.querySelector('.mdata').textContent), path = state(m), out = m.querySelector('.mpath');
    m.querySelectorAll('.mw').forEach(b => b.classList.toggle('on', b.dataset.path === path.join('|')));
    drawFlow(m); gloss(m, path); pullBar(m, path);
    if (path.length === 1) { assemble(m, path, words[path[0]] || null); out.textContent = 'Tap the parts to build a path. Any place can be skipped.'; return; }
    const w = words[path.join('|')];
    const defs = JSON.parse((m.querySelector('.mdef') || {}).textContent || '{}');
    const written = w && (JSON.parse((m.querySelector('.mgl') || {}).textContent || '{}').s || {})[path.join('|')];   // hap + p + y: the join as the sum writes it
    const fin = '<b>' + (written || join(path, m)) + '</b> ' + (w ? '&rarr; <span class="yes" data-walk="w-' + w.toLowerCase().replace(/[’']/g, '_').replace(/[^a-z0-9_]+/g, '-').replace(/^-|-$/g, '') + '" data-w="' + w + '" tabindex="0" role="button" title="More about this word">' + w + '</span>' + (defs[w] ? ': <span class="mdf">' + defs[w] + '</span>' : '')
      : '<span class="test">is not a word in this family.' + (m.dataset.mv === 'boxes' ? ' Is it a word somewhere else? Say it, use it in a sentence, check a dictionary.' : '') + '</span>');
    // on the full screen the sum builds here a part at a time with the marked word above, then gives the definition
    if (m.classList.contains('mfs') && w) { m._fin = fin; out.innerHTML = '<b>' + join(path.slice(0, 1), m) + '</b>'; } else { m._fin = null; out.innerHTML = fin; }
    assemble(m, path, w);
  }
  // ?flow=word (1 December 2026): a link from a word's pop-up opens the family page with that word's path lit
  window.addEventListener('load', () => { const q = new URLSearchParams(location.search).get('flow'); if (!q) return;
    setTimeout(() => { const b = [...document.querySelectorAll('.mtx .mw')].find(x => x.textContent.trim() === q && x.offsetParent !== null)
        || [...document.querySelectorAll('.mtx .mw')].find(x => x.textContent.trim() === q);
      if (b) { b.click(); b.closest('.mtx').scrollIntoView({ block: 'center' }); } }, 400); });
  document.addEventListener('click', e => {
    const p = e.target.closest('.mtx .mp'), w = e.target.closest('.mtx .mw');
    if (p) { const m = p.closest('.mtx'), on = !p.classList.contains('on');
      m.querySelectorAll(`.mp[data-pos="${p.dataset.pos}"]`).forEach(b => b.classList.remove('on')); p.classList.toggle('on', on); say(m); }
    if (w) { const m = w.closest('.mtx'), path = w.dataset.path.split('|'), base = m.dataset.base, i = path.indexOf(base);
      m.querySelectorAll('.mp').forEach(b => b.classList.remove('on'));
      path.forEach((k, n) => { if (n === i) return; const pos = n < i ? n - i : n - i;
        const b = m.querySelector(`.mp[data-pos="${pos}"][data-p="${CSS.escape(k)}"]`); if (b) b.classList.add('on'); });
      say(m); }
    const o = e.target.closest('.mx-open'); if (o) { const m = o.nextElementSibling; m.hidden = !m.hidden;
      o.textContent = m.hidden ? 'Show the word flow' : 'Hide the word flow'; }
  });
  // full screen for the board (24 November 2026): the matrix fills the window, and the browser's own full screen
  // where it allows one (an iPad does, an iPhone doesn't); Escape or the button again comes back
  const fsEl = () => document.fullscreenElement || document.webkitFullscreenElement;
  function board(m, on) {
    m.classList.toggle('mfs', on); document.body.classList.toggle('mfs-on', on); if (on) say(m);
    const b = m.querySelector('.mfull'); b.textContent = on ? 'Exit full screen' : 'Full screen'; b.setAttribute('aria-pressed', on);
    try {
      if (on && !fsEl()) (m.requestFullscreen || m.webkitRequestFullscreen || (() => {})).call(m);
      if (!on && fsEl()) (document.exitFullscreen || document.webkitExitFullscreen).call(document);
    } catch (e) {}
  }
  document.addEventListener('click', e => { const b = e.target.closest('.mtx .mfull'); if (b) { const m = b.closest('.mtx'); board(m, !m.classList.contains('mfs')); } });
  document.addEventListener('keydown', e => { const m = document.querySelector('.mtx.mfs'); if (m && e.key === 'Escape') board(m, false); });
  const left = () => { const m = document.querySelector('.mtx.mfs'); if (m && !fsEl()) board(m, false); };
  document.addEventListener('fullscreenchange', left); document.addEventListener('webkitfullscreenchange', left);
  // every matrix opens as a word flow, left to right; Matrix and Right to left last only while it stays open (30 November 2026, Dante)
  function reset(m) { m.dataset.dir = 'ltr'; const d = m.querySelector('.mdirb'); if (d) d.setAttribute('aria-pressed', 'false'); view(m, 'flow'); }
  document.querySelectorAll('.mtx').forEach(reset);
  window.lmFlowReset = el => el.querySelectorAll('.mtx').forEach(reset);   // for flows put on the page later (the Parts dictionary, 21 December 2026)
  // 19 December 2026, Dante: "put the flows at the top of the page and the information about the flow below it". In the
  // flow view the section that holds the flows moves up to sit under the page's heading (and the learner's lines, where
  // there are some), and the page's opening paragraph and marked word go below the flows; in the other views everything
  // goes back to its own place. The styles put each flow above its notes.
  function lift(cx, up) {
    if (!cx.parentNode) return;
    const hero = cx.parentNode.querySelector(':scope > .hero'), wrap = cx.querySelector(':scope > .wrap');
    if (!hero || !wrap) return;
    if (!cx._home) {
      cx._home = document.createComment('the words'); cx.before(cx._home);
      cx._hold = document.createElement('div'); cx._hold.className = 'cx-about'; wrap.append(cx._hold);
      cx._bits = [...hero.querySelectorAll(':scope > .wrap > .lead, :scope > .wrap > .door-word')].map(e => { const c = document.createComment('lead'); e.before(c); return [e, c]; });
    }
    hero.classList.toggle('cx-up', up);
    if (!up) { cx._home.after(cx); cx._bits.forEach(([e, c]) => c.after(e)); return; }
    let a = hero;
    while (a.nextElementSibling && a.nextElementSibling !== cx && a.nextElementSibling.classList.contains('s-only')) a = a.nextElementSibling;
    a.after(cx); cx._bits.forEach(([e]) => cx._hold.append(e));
  }
  // the family pages' switch: word sums or matrices, remembered in this browser
  document.querySelectorAll('.mx-switch').forEach(sw => {
    const cx = sw.closest('.cx'), bs = [...sw.querySelectorAll('button')];
    const set = v => { if (!bs.some(b => b.dataset.v === v)) v = bs.some(b => b.dataset.v === 'matrix') ? 'matrix' : bs[0].dataset.v;
      cx.classList.toggle('mtxview', v === 'matrix'); cx.classList.toggle('treeview', v === 'tree'); lift(cx, v === 'matrix'); bs.forEach(b => b.setAttribute('aria-checked', b.dataset.v === v));
      try { localStorage.setItem('familyview', v); } catch (e) {} };
    bs.forEach(b => b.addEventListener('click', () => set(b.dataset.v)));
    let v = 'matrix'; try { v = localStorage.getItem('familyview') || 'matrix'; } catch (e) {}   // the matrix first (28 November 2026)
    set(v);
  });
  document.querySelectorAll('.cx.ftx').forEach(cx => { if (!cx.querySelector('.mx-switch')) lift(cx, true); });
})();</script>"""


# A flow's built word opens the word pop-up (1 December 2026), so every page with a flow carries the pop-up.
import popwalk as _popwalk
JS = JS + _popwalk.DIALOG + _popwalk.SCRIPT
