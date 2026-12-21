"""The word walk (walk.html), made 8 November 2026: type a word that is marked on the site, then tap through it.

Two walks over the same drawing, each bringing in the marks a step at a time:
- Read it starts from the graphemes (the letters, and the bars where letters work together), then decodes: a circle for
  each sound, the vowel marks, the jobs letters do for one another, the syllables, and the parts that carry meaning.
- Spell it starts from the syllables (a band stands in for the letters while only sounds show), then the sounds, then the
  graphemes that spell them, then the marks.

The words are every marked word on the path, the ELP and Dolch lists (nouns too) and the word families. Each is drawn
here once with legomorphic_words.py's layer classes (nz1 to nz9, and the wt band) and saved as docs/walk/<id>.json, which
the page fetches when the word is asked for; docs/walk/index.json lists them. A word with two markings (read, the present
and the past) carries both. Words the site still shows in plain letters aren't in the walk until they're marked.

Any other word would need an automatic first pass from a pronunciation dictionary, which would get some words wrong, so
the walk takes only words that are marked and ruled here."""
import html, json, math, re, pathlib
import doors

# A word's Indo-European root (2 December 2026, Dante: "Let's go with your suggestion"): root, meaning, and a link to
# the family page if the site has one, else to the word's entry in the American Heritage Dictionary, which names the
# root. Data matched from Watkins 2011 for words on the site only (build/data/watkins_roots.json).
_WR = json.loads((pathlib.Path(__file__).resolve().parent / "data" / "watkins_roots.json").read_text(encoding="utf-8"))["words"]
AHD_WORD = "https://ahdictionary.com/word/search.html?q="
def beats_heard(word, ours):
    """The beat counts a word is said with: ours, and any other count the CMU Pronouncing Dictionary lists for it (every in
    two beats or three; actual in two or three). Try it accepts a learner's swoops at any of them (3 December 2026)."""
    out = {ours}
    try:
        import auto_mark
        for pron in auto_mark.CMU.get(word.lower(), []): out.add(sum(1 for ph in pron if ph.rstrip("012") in auto_mark.VOWEL_PH))
    except Exception: pass
    return sorted(out)


def root_of(w):
    """[{r, m, u, f}] for a word on the site with a known root, else None."""
    rs = _WR.get(w.lower())
    if not rs: return None
    return [{"r": r, "m": m, "u": f"roots/{f}.html" if f else AHD_WORD + w.lower(), **({"f": 1} if f else {})} for r, m, f in rs]

KIND_JOBS = {"vault": "vowel vault", "blockedvault": "block box", "nudge": "nice-nudge", "cone": "cone of silence", "block": "block box"}
PAIRS = {"Santa Claus": ("Santa", "Claus")}
HYPHENED = {"good-bye": ("good", "bye")}


def drawn(LW, word, F=80.0):
    """(markup, width, height) with layer classes; swoops and vaults get pathLength so the page can draw them in."""
    parts = PAIRS.get(word) or HYPHENED.get(word)
    if parts:
        g1, w1, H = LW.svg_word(parts[0], F, 0.0, cls=True)
        g2, w2, _ = LW.svg_word(parts[1], F, w1, cls=True)
        y = 1.44 * F - 0.28 * F
        hy = (f'<line class="nz5" x1="{w1 - 0.12 * F:.1f}" y1="{y:.1f}" x2="{w1 + 0.12 * F:.1f}" y2="{y:.1f}" stroke="var(--ink)" '
              f'stroke-width="{0.07 * F:.1f}" stroke-linecap="round"/>') if word in HYPHENED else ""
        g, w = g1 + hy + g2, w1 + w2
    else:
        g, w, H = LW.svg_word(word, F, 0.0, cls=True)
    for layer in ("3", "8"):
        g = g.replace(f'<path class="nz{layer}"', f'<path pathLength="1" class="nz{layer} dr"')
    return g, w, H


# ------------------------------------------------------------------ building a word from its parts (28 November 2026)
# Dante asked for the walk to build a word with more than one part from its base: walk cycle, then add -ing, with the e
# that drops struck out, then walk cycling. A word's build is a list of stages that come before its own walk: the base,
# walked mark by mark; each join, drawn with what changes struck through and the part added beside it; and any word on
# the way that is marked (protect, protective, then protectively), drawn whole.

def surface(p, last):
    """How a part of a sum is spelled: whole where it ends a stretch (cycle), joined where another part follows (cycl)."""
    b = p.strip("-").replace("[e]", "e")                    # n[e]: the participle n, written with a silent e (done, gone)
    if lead(p): b = b[3:]                                   # ex + (s)pect: the s isn't written, the x has it (29 November 2026)
    if "+" in b: base, dbl = b.split("+", 1); return base.replace("(e)", "e") if last else base.replace("(e)", "") + dbl
    if "(e)" in b: return b.replace("(e)", "e") if last else b.replace("(e)", "")
    if ">" in b:
        base, d = b.split(">", 1)
        if d == "i": return base if last else base[:-1] + "i"
        if d == "ve": return base if last else base[:-2] + "ve"
        if d == "v": return base if last else base[:-1] + "v"
    return b


def lead(p):
    """The first letter of a part where the sum writes it in brackets, (s)pect: a letter the part before takes up."""
    b = p.strip("-")
    return b[1] if len(b) > 3 and b[0] == "(" and b[2] == ")" else ""


def disp(p):
    """A part as a sum names it, without its dashes or join: -at(e) is ate, carry>i is carry, hop+p is hop."""
    return p.strip("-").replace("[e]", "").replace("(e)", "e").replace("(", "").replace(")", "").split(">")[0].split("+")[0]


def chunk(parts, i, j): return "".join(surface(parts[k], k == j - 1) for k in range(i, j))


def join_notes(parts, j0, j1):
    """What changes where suffixes parts[j0:j1] are added: the join on each part they follow."""
    notes = []
    for k in range(j0 - 1, j1 - 1):
        b = parts[k].strip("-")
        ns = []
        if "(e)" in b: ns.append("The <i>e</i> drops.")
        if "+" in b: ns.append(f"The <i>{b.split('+')[1]}</i> doubles.")
        if b.endswith(">i"): ns.append("The <i>y</i> changes to <i>i</i>.")
        if b.endswith((">ve", ">v")): ns.append("The <i>f</i> changes to <i>v</i>.")
        notes += [n for n in ns if n not in notes]
    return notes


def strike_at(part, word_len):
    """The letter of a stretch that its last part changes when a suffix is added: the dropped e, the y, the f."""
    b = part.strip("-")
    if "(e)" in b or b.endswith(">i") or b.endswith(">v"): return word_len - 1
    if b.endswith(">ve"): return word_len - 2
    return None


def join_svg(LW, a, parts, i, j, i2, j2, F=80.0):
    """The stretch a, every mark on, with the letter its join changes struck through; then a morpheme seam at each new
    boundary, and the parts added, in plain letters spaced as the word's are (28 November 2026: the seams come in as the
    parts join, be | cause, not all at the end)."""
    S, G, B = LW.slot(a) * F, 0.22 * F, 1.44 * F
    pre = [surface(parts[k], False) for k in range(i2, i)]
    suf = [surface(parts[k], k == j2 - 1) for k in range(j, j2)]          # as spelled in the word: un | happ | y
    dbl = parts[j - 1].split("+")[1] if j2 > j and "+" in parts[j - 1] else ""      # the doubled letter: hop + p | ing
    npre = sum(len(x) for x in pre)
    px = (npre * S + len(pre) * G) if pre else 0.0
    g, wd, H = LW.svg_word(a, F, px, cls=False)
    xs = [float(x) for x in re.findall(r'<text x="([\d.]+)" y="[\d.]+" fill=', re.search(r'<g font-family.*?</g>', g, re.S).group(0))]
    k = strike_at(parts[j - 1], len(xs)) if j2 > j else None
    last = parts[j - 1].strip("-") if j2 > j else ""
    rep = "i" if last.endswith(">i") else "v" if last.endswith((">v", ">ve")) else ""
    late = ' style="animation-delay:{}s"'
    if rep and k is not None and k < len(xs):      # the struck letter will go: it carries jo, so it can fade out
        n = [0]
        def tag(m):
            n[0] += 1
            return m.group(0).replace("<text ", '<text class="jo" ', 1) if n[0] - 1 == k else m.group(0)
        g = re.sub(r'<text x="[\d.]+" y="[\d.]+" fill="[^"]+">', tag, g, count=len(xs))
    out = [g]
    if k is not None and k < len(xs):
        x = xs[k]
        out.append(f'<line class="jx{" jo" if rep else ""}" pathLength="1" x1="{x - 0.30 * F:.1f}" y1="{B + 0.08 * F:.1f}" x2="{x + 0.30 * F:.1f}" y2="{B - 0.70 * F:.1f}" stroke="var(--verb)" stroke-width="{0.07 * F:.1f}" stroke-linecap="round"/>')
        if rep:                                       # y to i, f to v: once struck, the letter goes and its replacement takes its place
            fill = re.findall(r'<text[^>]*x="[\d.]+" y="[\d.]+" fill="([^"]+)">', g)[k]
            out.append(f'<text class="jr" x="{x:.1f}" y="{B:.1f}" font-family="Lexend, system-ui, sans-serif" font-size="{F:.1f}" text-anchor="middle" fill="{fill}">{rep}</text>')
    sd, ad = (late.format(1.65), late.format(2.05)) if rep else ("", "")     # with a replacement, the seam and the part wait for it
    seam = lambda x: (f'<line class="js"{sd} x1="{x:.1f}" y1="{B - 0.95 * F:.1f}" x2="{x:.1f}" y2="{B + 0.46 * F:.1f}" stroke="var(--modal)" '
                      f'stroke-width="{0.03 * F:.1f}" stroke-dasharray="{0.057 * F:.1f} {0.057 * F:.1f}"/>')
    letters = lambda x0, txt: "".join(f'<text class="ja"{ad} x="{x0 + S * n:.1f}" y="{B:.1f}" font-family="Lexend, system-ui, sans-serif" '
                                      f'font-size="{F:.1f}" text-anchor="middle" fill="var(--ink)">{html.escape(ch)}</text>' for n, ch in enumerate(txt))
    x = (xs[0] - S) if xs else 0.0
    for part in reversed(pre):                                # prefixes, right to left from the word: seam, then the part
        out.append(seam(x + S / 2 + G / 2 - G)); x -= G
        x -= S * (len(part) - 1); out.append(letters(x, part)); x -= S
    x = xs[-1] if xs else wd
    if dbl: x += S; out.append(letters(x, dbl))
    for part in suf:                                          # suffixes: seam, then the part
        out.append(seam(x + S / 2 + G / 2)); x += G + S
        out.append(letters(x, part)); x += S * (len(part) - 1)
    W = max(wd + px, x + S / 2 + 0.30 * F)
    return "".join(out), round(W, 1), round(H, 1)


def build_stages(LW, w, parts, can_draw, drawing, part_code=None):
    """The stages before w's own walk, or [] where there is nothing to build from. can_draw(x): x is marked here.
    drawing(x, fn): run fn with x's code in place. part_code(p): a code for a lone affix (be-, un-), or None.
    The word is built left to right where it can be (be, then cause; pro, then protect, protective, protectively):
    from the first part, walked, then a join for each stretch up to the next marked word. Where the first part can't be
    drawn alone, it is built from its base outward, as before."""
    n = len(parts)
    if n < 2: return []
    def walk_stage(key):
        x = key[0] if isinstance(key, tuple) else key
        return drawing(key, lambda: {"kind": "walk", "w": x, **dict(zip(("svg", "W", "H"), (lambda t: (t[0], round(t[1], 1), round(t[2], 1)))(drawn(LW, x)))), **facts(LW, x)})
    st = step_stages(LW, parts, can_draw, drawing, part_code, walk_stage)
    if st: return st
    bases = [k for k, p in enumerate(parts) if not p.startswith("-") and not p.endswith("-")]
    if len(bases) != 1: return []
    b = bases[0]
    spans = sorted(((i, j) for i in range(0, b + 1) for j in range(b + 1, n + 1) if (i, j) != (0, n)), key=lambda t: (t[1] - t[0], -t[0]))
    start = next(((i, j) for i, j in spans if can_draw(chunk(parts, i, j))), None)
    if not start: return []
    i, j = start
    a = chunk(parts, i, j)
    st = [walk_stage(a)]
    while (i, j) != (0, n):
        opts = ([(i, j + 1)] if j < n else []) + ([(i - 1, j)] if i > 0 else [])
        i2, j2 = next((o for o in opts if o == (0, n) or can_draw(chunk(parts, *o))), (0, n))
        st.append(join_stage(LW, a, parts, i, j, i2, j2, drawing, a))
        i, j = i2, j2
        a = chunk(parts, i, j)
        if (i, j) != (0, n):
            g, wd, H = drawing(a, lambda: LW.svg_word(a, 80.0, 0.0, cls=False))
            st.append({"kind": "word", "w": a, "svg": g, "W": round(wd, 1), "H": round(H, 1)})
    return st


# A prefix that changed to match the part after it, marked as it is said on its own, so ad's marks carry on in ac.
ASSIM_CODES = {"ac-": "s.a c.c", "ap-": "s.a c.p", "as-": "s.a c.s", "at-": "s.a c.t", "col-": "c.c s.o c.l", "cor-": "c.c r.or"}


def double_join(prev, letters, xs, S, parts, k, seg, key_for, seam, LW, F=80.0):
    """A join where the last consonant doubles, drawn as the box at work (28 November 2026, Dante's scribble): a seam
    cuts off what the ending replaces (the e of scribe, struck through); the ending moves in, and its vowel throws a
    vault back to the vowel before the consonant, which would make it long (scrible, hoping); then the consonant doubles,
    the new letter coming out of the old one and pushing the ending along; the box closes round the pair, and the vault
    is stopped: a blocked vault, as hopping and scribble are marked. Times in seconds."""
    B, G = 1.44 * F, 0.22 * F
    last = parts[k - 1].strip("-")
    edrop = "(e)" in last
    dbl = last.split("+")[1]
    ci = len(letters) - (2 if edrop else 1)                  # the consonant that doubles
    ti = max(i for i in range(ci) if letters[i] in "aeiouy")  # the vowel it guards
    xb, xt = xs[ci], xs[ti]
    nt = surface(parts[k], True)
    Sp = LW.slot(nt) * F
    vi = next((i for i, ch in enumerate(nt) if ch in "aeiouy"), 0)
    t0 = 0.0 if edrop else -0.8                              # without an e to strike, everything comes sooner
    T = lambda t: f"{max(t + t0, 0):.2f}s"
    out = []
    # Dante's order (30 November 2026): the ending comes in beside the word, after a seam, with the word untouched; the
    # e is struck; the ending slides over the e's place as the e and its marks go, and throws its own vault back; then
    # the consonant doubles and pushes the ending back, and the box stops the vault.
    tin, tx, tgo = 0.2, 0.9, 1.5                             # the ending in; the e struck; the e goes and the ending slides in
    if edrop:                                                # the e of the base: struck, then gone
        n = [0]
        def tag(m):
            n[0] += 1
            return m.group(0).replace("<text ", f'<text class="jo" style="animation-delay:{tgo}s" ', 1) if n[0] - 1 == len(letters) - 1 else m.group(0)
        prev = re.sub(r'<text x="[\d.]+" y="[\d.]+" fill="[^"]+">', tag, prev)
        # and what the e did: its cone, its vault and arrowhead, and the long mark it gave the vowel, go with it
        jo = lambda m: m.group(0).replace(m.group(1), m.group(1) + f' class="jo" style="animation-delay:{tgo}s"', 1)
        prev = re.sub(r'(<(?:circle|ellipse))[^>]*stroke="var\(--soft\)"[^>]*/>', jo, prev)
        prev = re.sub(r'(<path) d="M[^"]*[CL][^"]*"[^>]*stroke="var\(--modal\)"[^>]*/>', jo, prev)
        yb = f"{B - 0.91 * F:.1f}"
        prev = re.sub(r'(<line) x1="[\d.]+" y1="' + re.escape(yb) + r'" x2="[\d.]+" y2="' + re.escape(yb) + r'" stroke="var\(--verb\)"[^>]*/>', jo, prev)
    out.append(prev)
    if edrop:
        xe = xs[-1]
        out.append(f'<line class="jx jo" pathLength="1" style="animation-delay:{tx}s,{tgo}s" x1="{xe - 0.30 * F:.1f}" y1="{B + 0.08 * F:.1f}" x2="{xe + 0.30 * F:.1f}" y2="{B - 0.70 * F:.1f}" stroke="var(--verb)" stroke-width="{0.07 * F:.1f}" stroke-linecap="round"/>')
    x_seam = xb + S / 2 + G / 2
    x0 = xb + S + G                                          # the ending's first letter, where the e was
    g, pxs = seg(nt, key_for(nt, parts[k]), x0)
    push = f'style="--dx:{S:.1f}px;animation-delay:{T(3.4)}"'
    shift = S if edrop else 0.6 * F                          # it waits beside the e, then slides in over its place
    out.append(f'<g class="jp" {push}><g class="jin" style="--dx:{shift:.1f}px;animation-delay:{T(tgo) if edrop else T(1.15)}">'
               + seam(x_seam, f' class="js" style="animation-delay:{tin}s"')
               + f'<g class="ja" style="animation-delay:{tin}s">{g}</g></g></g>')
    # the vault the ending's vowel throws back, before the doubling: drawn, then gone when the box comes
    xv, ys = pxs[vi], B - 0.74 * F
    ex, ey = xt + 0.05 * F, B - 1.12 * F
    c1, c2 = (xv - 0.04 * F, B - 1.40 * F), (ex + 0.41 * F, B - 1.40 * F)
    vd = f'style="--d1:{T(2.2)};--d2:{T(3.4)}"'
    out.append(f'<path class="jv" pathLength="1" {vd} d="M{xv:.1f} {ys:.1f} C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{LW.BLUE}" stroke-width="{0.043 * F:.1f}" stroke-linecap="round"/>')
    dx, dy = ex - c2[0], ey - c2[1]; d = math.hypot(dx, dy) or 1; dx, dy = dx / d, dy / d; c, sn, sz = math.cos(0.5), math.sin(0.5), 0.12 * F
    a = (ex + sz * (-dx * c + dy * sn), ey + sz * (-dx * sn - dy * c)); b = (ex + sz * (-dx * c - dy * sn), ey + sz * (dx * sn - dy * c))
    out.append(f'<path class="jt" style="--d1:{T(2.85)};--d2:{T(3.4)}" d="M{a[0]:.1f} {a[1]:.1f} L{ex:.1f} {ey:.1f} L{b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{LW.BLUE}" stroke-width="{0.043 * F:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    # the doubled letter comes out of the first one
    fill = re.findall(r'<text[^>]*x="[\d.]+" y="[\d.]+" fill="([^"]+)">', prev)[ci]
    out.append(f'<text class="jn" style="--dx:{-S:.1f}px;animation-delay:{T(3.4)}" x="{xb + S:.1f}" y="{B:.1f}" font-family="Lexend, system-ui, sans-serif" font-size="{F:.1f}" text-anchor="middle" fill="{fill}">{html.escape(dbl)}</text>')
    # the box round the pair, and the vault it stops
    bx1, bx2 = xb - 0.30 * F, xb + S + 0.30 * F
    out.append(f'<rect class="jb" pathLength="1" style="animation-delay:{T(4.0)}" x="{bx1:.1f}" y="{B - 0.84 * F:.1f}" width="{bx2 - bx1:.1f}" height="{0.96 * F:.1f}" rx="{0.10 * F:.1f}" fill="none" stroke="{LW.BLUE}" stroke-width="{0.036 * F:.1f}"/>')
    xv2, bx, yx = xv + S, xb + S / 2, B - 1.07 * F
    out.append(f'<path class="jb" pathLength="1" style="animation-delay:{T(4.4)}" d="M{xv2:.1f} {ys:.1f} Q{(xv2 + bx) / 2 + 0.10 * F:.1f} {B - 1.52 * F:.1f} {bx + 0.07 * F:.1f} {yx:.1f}" fill="none" stroke="{LW.BLUE}" stroke-width="{0.043 * F:.1f}" stroke-linecap="round"/>')
    dd = 0.08 * F
    out.append(f'<path class="jxx" style="animation-delay:{T(4.95)}" d="M{bx - dd:.1f} {yx - dd:.1f} L{bx + dd:.1f} {yx + dd:.1f} M{bx + dd:.1f} {yx - dd:.1f} L{bx - dd:.1f} {yx + dd:.1f}" fill="none" stroke="{LW.RED}" stroke-width="{0.05 * F:.1f}" stroke-linecap="round"/>')
    W = pxs[-1] + S + Sp / 2 + 0.30 * F
    v = letters[ti]
    cap = (f"Add <i>-{html.escape(disp(parts[k]))}</i>. " + ("The <i>e</i> drops. " if edrop else "")
           + f"The <i>{html.escape(nt[vi])}</i> of <i>-{html.escape(disp(parts[k]))}</i> would make the <i>{v}</i> long, so the <i>{html.escape(dbl)}</i> doubles: "
           + f"the box stops the vault, and the <i>{v}</i> {'is' if edrop else 'stays'} short.")
    return {"kind": "join", "svg": "".join(out), "W": round(W, 1), "H": round(2.48 * F, 1), "cap": cap}


def step_stages(LW, parts, can_draw, drawing, part_code, walk_stage, F=80.0):
    """Left to right, a part at a time (28 November 2026, after Dante's accommodate: ad, its d struck and replaced by c
    before com; then mode with its silent e; then ate, the e of mode struck; then ion, the e of ate struck). The first
    part is walked; a prefix that changed to match the part after it (ac-, col-, e-) starts as its Latin form (ad-,
    com-, ex-). Each join draws what is there so far: the word, marked, where it is a word the site marks, or else
    each part marked where it can be, in plain letters where it can't, with a seam between. Then it strikes what the
    join changes, sets the replacement in its place, brings in a seam, and brings in the new part. A stretch that is
    itself a marked word (protect, educate) is shown whole before the next part joins. Returns [] where the first part
    can't be drawn on its own."""
    import parts as PT
    n = len(parts)
    p0 = parts[0]
    src = PT.ASSIM.get(p0)                                   # ac- was ad-: start from ad, as the word was built
    first = src.strip("-") if src else surface(p0, True)     # the first part whole: hop, not hopp; cycle, not cycl
    key0 = first if can_draw(first) else ((first, part_code(src or p0)) if part_code and part_code(src or p0) else None)
    st = None
    if key0:
        try: st = [walk_stage(key0)]
        except Exception: st = None

    def key_for(text, part):
        """How to draw a stretch: as a marked word, with an affix's own marking, or None for plain letters."""
        if can_draw(text): return text
        pc = (part_code(part) if part_code else None) or ASSIM_CODES.get(part)
        if not pc and not part.startswith("-") and not part.endswith("-"):
            import site_codes as SC
            pc = SC.PART_CODES.get(text)
        if not pc and part.startswith("-"):
            import site_codes as SC
            pc = SC.PART_CODES.get(part.replace("(e)", "e").split(">")[0].split("+")[0]) if disp(part) == text else None
        return (text, pc) if pc else None

    def seg(text, key, x_first):
        """(markup, letter centres) for one stretch whose first letter is centred at x_first."""
        S = LW.slot(text) * F
        if key:
            try:
                g, wd, H = drawing(key, lambda: LW.svg_word(text, F, x_first - 0.30 * F - S / 2, cls=False))
                xs = [float(x) for x in re.findall(r'<text x="([\d.]+)" y="[\d.]+" fill=', re.search(r'<g font-family.*?</g>', g, re.S).group(0))]
                if len(xs) == len(text): return g, xs
            except Exception:
                pass
        xs = [x_first + S * k for k in range(len(text))]
        g = ('<g font-family="Lexend, system-ui, sans-serif" font-size="%.1f" font-weight="400" text-anchor="middle">' % F
             + "".join(f'<text x="{x:.1f}" y="{1.44 * F:.1f}" fill="var(--ink)">{html.escape(ch)}</text>' for x, ch in zip(xs, text)) + "</g>")
        return g, xs

    if st is None:      # a first part with no marks of its own (circum-): its plain letters, so the word still builds left to right (30 November 2026, Dante)
        g0, xs0 = seg(first, None, 0.30 * F + LW.slot(first) * F / 2)
        st = [{"kind": "word", "w": first, "svg": g0, "W": round(xs0[-1] + LW.slot(first) * F / 2 + 0.30 * F, 1), "H": round(2.48 * F, 1)}]
    B, G = 1.44 * F, 0.22 * F
    seam = lambda x, extra="": (f'<line{extra} x1="{x:.1f}" y1="{B - 0.95 * F:.1f}" x2="{x:.1f}" y2="{B + 0.46 * F:.1f}" stroke="var(--modal)" '
                                f'stroke-width="{0.03 * F:.1f}" stroke-dasharray="{0.057 * F:.1f} {0.057 * F:.1f}"/>')
    for k in range(1, n):
        # what is there so far: the stretch whole if it is a marked word, else part by part
        shown = [src.strip("-") if (src and i == 0 and k == 1) else surface(parts[i], i == k - 1) for i in range(k)]
        so_far = "".join(shown)
        whole = None if (src and k == 1) else (so_far if can_draw(so_far) else None)
        out, x = [], 0.30 * F + LW.slot(shown[0]) * F / 2
        segs = []                                            # (text, letter centres) of each stretch drawn
        if whole:
            g, xs = seg(so_far, whole, x); out.append(g); segs.append((so_far, xs))
        else:
            for i, t in enumerate(shown):
                if i: out.append(seam(segs[-1][1][-1] + LW.slot(segs[-1][0]) * F / 2 + G / 2)); x = segs[-1][1][-1] + LW.slot(segs[-1][0]) * F / 2 + G + LW.slot(t) * F / 2
                g, xs = seg(t, key_for(t, parts[i]) if not (src and i == 0 and k == 1) else key0, x)
                out.append(g); segs.append((t, xs))
        allx = [c for _, xs in segs for c in xs]
        if "+" in parts[k - 1] and not (src and k == 1):    # a doubling join, drawn as the box at work (28 November 2026)
            st.append(double_join("".join(out), "".join(t for t, _ in segs), allx, LW.slot(segs[-1][0]) * F, parts, k, seg, key_for, seam, LW, F))
            if k < n - 1:
                nxt = chunk(parts, 0, k + 1)
                if can_draw(nxt):
                    g2, wd2, H2 = drawing(nxt, lambda: LW.svg_word(nxt, F, 0.0, cls=False))
                    st.append({"kind": "word", "w": nxt, "svg": g2, "W": round(wd2, 1), "H": round(H2, 1)})
            continue
        # what this join changes: the prefix matching the part after it, or the e, y or f of the part before
        strike, rep, notes = [], "", []
        if src and k == 1:
            a_, b_ = src.strip("-"), p0.strip("-")
            c = 0
            while c < min(len(a_), len(b_)) and a_[c] == b_[c]: c += 1
            strike = list(range(c, len(a_))); rep = b_[c:]
            notes.append(f"<i>{a_}-</i> becomes <i>{b_}-</i> before the <i>{disp(parts[1])[0]}</i>." if rep else f"<i>{a_}-</i> drops its <i>{a_[c:]}</i>.")
        else:
            sa = strike_at(parts[k - 1], len(allx))
            if sa is not None: strike = [sa] if not parts[k - 1].strip("-").endswith(">ve") else [sa]
            last = parts[k - 1].strip("-")
            rep = "i" if last.endswith(">i") else "v" if last.endswith((">v", ">ve")) else ""
            notes = join_notes(parts, k, k + 1)
        g_all = "".join(out)
        # the e that drops (30 November 2026, Dante's subscriber; order set 4 December 2026 on decoding): the word stays
        # whole while the seam and the ending come in beside it (code|ing); then the e is struck; the struck e fades;
        # and only then do the seam and the ending slide back over its place. Times in seconds.
        T_SEAM, T_END, T_X, T_GO, T_SLIDE = 0.4, 0.7, 1.7, 2.5, 2.95
        slide = bool(strike) and not rep and not (src and k == 1) and "(e)" in parts[k - 1] and not lead(parts[k]) and "[e]" not in parts[k]
        if slide:
            idx = [0]
            def tag_e(m):
                idx[0] += 1
                return m.group(0).replace("<text ", '<text class="jo" style="animation-delay:%ss" ' % T_GO, 1) if idx[0] - 1 in strike else m.group(0)
            g_all = re.sub(r'<text x="[\d.]+" y="[\d.]+" fill="[^"]+">', tag_e, g_all)
            # the e's marks stay: the ending's vowel lands where the e was and takes over its job (the vault to i in
            # describing; in scribbler, the vault the box still blocks). Where the e sent no vault (science: it only
            # nudged the c), its cone goes, since the ending's vowel is said: scienc(e) + es keeps the nudge, not the cone.
            ex_ = allx[strike[0]]
            vaults = [d for d in re.findall(r'<path d="([^"]+)"[^>]*stroke="var\(--modal\)"', g_all) if " C" in d]   # a vault arcs (C); a nudge dips (Q)
            sends = any(abs(float(x) - ex_) < 0.35 * F for d_ in vaults for x in re.findall(r'(?<![\d.])(\d+\.?\d*)(?= [\d.]+)', d_)[:1] + re.findall(r'(\d+\.?\d*) [\d.]+$', d_.strip()))
            if True:                                         # the e's cone goes with the e (4 December 2026): left behind, it circled the ending's vowel
                def cone(m):
                    cx = float(re.search(r'cx="([\d.]+)"', m.group(0)).group(1))
                    return m.group(0).replace(m.group(1), m.group(1) + ' class="jo" style="animation-delay:%ss"' % T_GO, 1) if abs(cx - ex_) < 0.45 * F else m.group(0)
                g_all = re.sub(r'(<(?:circle|ellipse))(?![^>]*class=)[^>]*stroke="var\(--soft\)"[^>]*/>', cone, g_all)
        if strike and (rep or (src and k == 1)):             # struck letters that go: they fade out
            idx = [0]
            def tag(m):
                idx[0] += 1
                return m.group(0).replace("<text ", '<text class="jo" ', 1) if idx[0] - 1 in strike else m.group(0)
            g_all = re.sub(r'<text x="[\d.]+" y="[\d.]+" fill="[^"]+">', tag, g_all)
        parts_out = [g_all]
        for si in strike:
            xx = allx[si]
            parts_out.append(f'<line class="jx{" jo" if (rep or (src and k == 1) or slide) else ""}"{(' style="animation-delay:%ss,%ss"' % (T_X, T_GO)) if slide else ""} pathLength="1" x1="{xx - 0.30 * F:.1f}" y1="{B + 0.08 * F:.1f}" x2="{xx + 0.30 * F:.1f}" y2="{B - 0.70 * F:.1f}" stroke="var(--verb)" stroke-width="{0.07 * F:.1f}" stroke-linecap="round"/>')
        if rep and strike:                                   # the replacement, in place of what was struck
            for r, si in zip(rep, strike + [strike[-1]] * len(rep)):
                parts_out.append(f'<text class="jr" x="{allx[si]:.1f}" y="{B:.1f}" font-family="Lexend, system-ui, sans-serif" font-size="{F:.1f}" text-anchor="middle" fill="var(--ink)">{html.escape(r)}</text>')
        late = rep or (src and k == 1)
        sd = ' class="js" style="animation-delay:1.65s"' if late else ' class="js"'
        ad = ' style="animation-delay:2.05s"' if late else ""
        if slide: sd, ad = ' class="js" style="animation-delay:%ss"' % T_SEAM, ' style="animation-delay:%ss"' % T_END
        tail = segs[-1][1][-1] + LW.slot(segs[-1][0]) * F / 2
        if parts[k - 1].strip("-").count("+"):                # a doubled letter comes in first: hop + p | ing
            dbl = parts[k - 1].split("+")[1]
            parts_out.append(f'<text class="ja"{ad} x="{tail + LW.slot(segs[-1][0]) * F / 2:.1f}" y="{B:.1f}" font-family="Lexend, system-ui, sans-serif" font-size="{F:.1f}" text-anchor="middle" fill="var(--ink)">{html.escape(dbl)}</text>')
            tail += LW.slot(segs[-1][0]) * F
        if slide: parts_out.append(f'<g class="jsl" style="--dx:{-LW.slot(segs[-1][0]) * F:.1f}px;animation-delay:{T_SLIDE}s">')
        parts_out.append(seam(tail + G / 2, sd))
        nt = surface(parts[k], True)
        ld = lead(parts[k])
        if ld:      # ex + (s)pect: the part comes in whole, then its s slides into the x and the rest closes up
            Sl = LW.slot(nt) * F
            xl = tail + G + Sl / 2
            parts_out.append(f'<text class="ja jab" style="--dx:{allx[-1] - xl:.1f}px" x="{xl:.1f}" y="{B:.1f}" font-family="Lexend, system-ui, sans-serif" font-size="{F:.1f}" text-anchor="middle" fill="var(--ink)">{html.escape(ld)}</text>')
            g, xs = seg(nt, key_for(nt, parts[k]), xl + Sl)
            parts_out.append(f'<g class="ja jsh" style="--dx:{-Sl:.1f}px">{g}</g>')
            notes.append(f"The <i>{ld}</i> isn&rsquo;t written again: the <i>{so_far[-1]}</i> already has that sound.")
        elif "[e]" in parts[k]:
            g, xs = seg(nt, key_for(nt, parts[k]), tail + G + LW.slot(nt) * F / 2)
            parts_out.append(f'<g class="ja"{ad}>{g}</g>')
            notes.append(f"The <i>n</i> marks a finished action, as in <i>seen</i> and <i>known</i>. The vowel changes as well, and the spelling adds a silent <i>e</i>.")
        else:
            g, xs = seg(nt, key_for(nt, parts[k]), tail + G + LW.slot(nt) * F / 2)
            parts_out.append(f'<g class="ja"{ad}>{g}</g>')
        if slide:
            parts_out.append("</g>")
            notes.append("The <i>e</i> drops, and the ending takes its place.")
            notes = list(dict.fromkeys(n for n in notes if n != "The <i>e</i> drops."))
        W = xs[-1] + LW.slot(nt) * F / 2 + 0.30 * F
        cap = f"Add <i>{html.escape(('-' if parts[k].startswith('-') else '') + disp(parts[k]) + ('-' if parts[k].endswith('-') else ''))}</i>."
        st.append({"kind": "join", "svg": "".join(parts_out), "W": round(W, 1), "H": round(2.48 * F, 1), "cap": " ".join([cap] + notes)})
        if k < n - 1:                                        # a marked word on the way, shown whole
            nxt = chunk(parts, 0, k + 1)
            if can_draw(nxt):
                g2, wd2, H2 = drawing(nxt, lambda: LW.svg_word(nxt, F, 0.0, cls=False))
                st.append({"kind": "word", "w": nxt, "svg": g2, "W": round(wd2, 1), "H": round(H2, 1)})
    return st


def join_stage(LW, a, parts, i, j, i2, j2, drawing, key):
    added = [parts[k] for k in range(i2, i)] + [parts[k] for k in range(j, j2)]
    cap = "Add " + " and ".join(f"<i>{html.escape(('-' if p.startswith('-') else '') + disp(p) + ('-' if p.endswith('-') else ''))}</i>" for p in added) + "."
    notes = join_notes(parts, j, j2) if j2 > j else []
    js = drawing(key, lambda: join_svg(LW, a, parts, i, j, i2, j2))
    return {"kind": "join", "svg": js[0], "W": js[1], "H": js[2], "cap": " ".join([cap] + notes)}


def facts(LW, word):
    """What the captions name: the units, the bars, the sounds, the syllables, the vowel marks, the jobs and the parts."""
    words = PAIRS.get(word) or HYPHENED.get(word) or (word,)
    out = {"units": [], "bars": [], "sounds": 0, "sylls": [], "short": [], "long": [], "jobs": [], "parts": []}
    for w in words:
        p = LW.parse(w)
        L = [l["ch"] for l in p["letters"]]
        out["units"] += [u["text"] for u in p["units"]]
        out["bars"] += [u["text"] for u in p["units"] if u["kind"] in ("k", "q", "g", "t", "r", "le") or (u["kind"] == "x" and len(u["text"]) > 1)]
        out["sounds"] += p["sounds"]
        out["sylls"] += ["".join(L[a:b + 1]) for a, b in p["syllables"]]
        out["short"] += [L[m["col"]] for m in p["marks"] if m["type"] == "breve"]
        out["long"] += [L[m["col"]] for m in p["marks"] if m["type"] == "macron"]
        for m in p["marks"]:
            t = m["type"]
            if t == "vault" and m.get("cone", True): jobs = ["cone of silence", "vowel vault"]
            elif t in KIND_JOBS: jobs = [KIND_JOBS[t]]
            else: jobs = []
            for j in jobs:
                if j not in out["jobs"]: out["jobs"].append(j)
        seams = sorted(m["after"] for m in p["marks"] if m["type"] == "seam")
        cuts = [0] + [s + 1 for s in seams] + [len(L)]
        out["parts"] += ["".join(L[a:b]) for a, b in zip(cuts, cuts[1:])]
    if len(out["parts"]) == len(words): out["parts"] = [word]     # no seams: the word is one part (Santa Claus too)
    if len(words) == 1:      # Try it: the marks letter by letter, for a learner's attempt to sit beside
        COL = {"vowel": "v", "team": "t"}
        out["try"] = {"L": "".join(L), "sy": [a for a, b in p["syllables"]][1:], "bt": beats_heard(word, len(p["syllables"])),
                      "d": [[m["cols"][0], m["cols"][-1], 1 if m.get("color") == "vowel" else 0] for m in p["marks"] if m["type"] == "dot"],
                      "b": [[m["from"], m["to"], COL.get(m.get("color"), "c")] for m in p["marks"] if m["type"] == "blendbar"],
                      "sh": [m["col"] for m in p["marks"] if m["type"] == "breve"], "lg": [m["col"] for m in p["marks"] if m["type"] == "macron"],
                      "sm": [m["after"] + 1 for m in p["marks"] if m["type"] == "seam"],
                      # the jobs: vaults [sender, receiver], block boxes [from, to], blocked vaults [sender, box from, box to], cones
                      "v": [[m["to"], m["from"]] for m in p["marks"] if m["type"] == "vault"],     # parse() keeps a vault as from the vowel to its sender
                      "bx": [[m["from"], m["to"]] for m in p["marks"] if m["type"] == "block"],
                      "bv": [[m["from"], m["blockFrom"], m["blockTo"]] for m in p["marks"] if m["type"] == "blockedvault"],
                      "nd": [[m["from"], m["to"]] for m in p["marks"] if m["type"] == "nudge"],
                      # the letters' colours (red vowel letters, green sh, th, ch), and the ə or borrowed sound over a unit
                      "red": [i for i, l in enumerate(p["letters"]) if l["type"] == "vowel"],
                      "gr": [i for i, l in enumerate(p["letters"]) if l["type"] == "team"],
                      "ov": [[m["cols"][0], m["cols"][-1], m["text"]] for m in p["marks"] if m["type"] == "over"],
                      "cn": [m["col"] for m in p["marks"] if m["type"] == "cone"] + [m["to"] for m in p["marks"] if m["type"] == "vault" and m.get("cone", True)]}
    return out


def write(OUT, door_page, X):
    LW, SC, with_code = X["LW"], X["SC"], X["with_code"]
    from noun_codes import NOUN_CODES
    # every word the site shows, and where each is taught
    where = {}
    for st in X["STEPS"]:
        for g in X["groups_of"](st["words_md"]):
            for w in g:
                where.setdefault(w, []).append({"t": f"Step {st['n']}", "u": f"steps/{st['n']:02d}.html#{doors.word_id(w)}"})
    for st in X["STEPS"]:                    # the steps' contrast words, after the steps' own words
        for item in (st.get("contrast_md") or "").replace("*", "").split(","):
            for w in item.split("/"):
                w = w.strip()
                if w and not any(l["t"] == f"Step {st['n']}" for l in where.get(w, [])):
                    where.setdefault(w, []).append({"t": f"Step {st['n']}, contrast", "u": f"steps/{st['n']:02d}.html"})
    more = json.loads((pathlib.Path(__file__).resolve().parent / "data" / "more_words.json").read_text(encoding="utf-8"))
    for n, m in more.items():                # the steps' More words, so each can pop up in a walk (28 November 2026)
        for w in [x for g in m["pairs"] for x in g] + m["words"]:
            if not any(l["t"].startswith(f"Step {n}") for l in where.get(w, [])):
                where.setdefault(w, []).append({"t": f"Step {n}, more words", "u": f"steps/{int(n):02d}.html#more"})
    # Cross-links (1 December 2026, Dante: from a word to its lists, its family, its flow, its studies and its parts).
    # The spelling lists a word is on:
    import lists as _lists
    for L in _lists.LISTS:
        for w in [x[0] for x in L["words"]]:
            if not any(l["u"] == f"lists/{L['slug']}.html" for l in where.get(w, [])):
                where.setdefault(w, []).append({"t": "Spelling list: " + re.sub(r"^Step \d+: ", "", re.sub(r"<[^>]+>|&[a-z]+;", "", L["title"])), "u": f"lists/{L['slug']}.html", "g": "list"})
    fam = {}
    for w, u, label in X.get("roots", []):   # the families behind Derivations, for their words that are drawn
        fam.setdefault(w, []).append({"t": label, "u": u, "g": "fam"})
    # the word flow a word is in: the link opens the family page with the word's path lit (matrix.py reads ?flow=)
    import roots as _roots, matrix as _matrix, path as _path
    for R in _roots.ROOTS:
        if R.get("clusters"):
            cw = _roots.cluster_words(R)
            flows = [(sp, c["key"], [(w, p) for c2, w, p, m, b in cw if c2 is c and p]) for c in R["clusters"] for sp in c["spells"]]
        else:
            flows = [(R["root"], "", _matrix.branch_sums(R))]
        for sp, key, sums_ in flows:
            for w in _matrix.analyse(sp, sums_)[1].values():
                u = f"roots/{R['slug']}.html?flow={w}#" + (f"c-{key}" if key else "flow-h")
                if not any(l.get("g") == "flow" for l in fam.get(w, [])):
                    fam.setdefault(w, []).append({"t": f"Word flow: {sp}", "u": u, "g": "flow"})
    # the collections a word is in
    cname = {h: n for h, n, *_ in _path.COLLECTIONS}
    for h, ws in (X.get("coll_words") or {}).items():
        for w in ws:
            fam.setdefault(w, []).append({"t": "Collection: " + cname.get(h, h), "u": h, "g": "coll"})
    P = X.get("parts") or {"sums": {}}
    words = set(where) | set(X["list_words"]) | {w for w, *_ in X["morph"]} | {"legomorphic"} | {w for w in fam if w in LW.W} | set(P["sums"])
    words |= {"sign"}        # sign, before its walkthrough is built: in the walk now so sign and signal can be set side by side
    words |= set(X.get("heart_words", [])) | set(X.get("ablaut_words", []))             # words with a heart (heart_words.py)
    from gym import GYM_CODES, words as gym_words     # every word the gymnasium can put on the board walks too
    for w, c in GYM_CODES.items(): LW.W.setdefault(w, c)
    words |= set(gym_words())
    AUTO = X.get("auto_codes", {})                     # marked by rule (auto_mark.py), for the walk only, labelled as such
    words |= {w for w in AUTO if w not in LW.W}
    elp = {w for L in X["elp"]["lists"].values() for w in L["words"]}
    d220 = {w for l in X["dolch"]["levels"] for w in l["words"]}
    nouns = X["dolch"]["nouns"]
    def can_draw(x):
        return (x in LW.W or x in AUTO) and x not in SC.UNMARKED and not SC.VARIANTS.get(x)
    def drawing(x, fn):
        if isinstance(x, tuple): x, code = x; u = with_code(x, code) if x not in LW.W else None
        else: u = with_code(x, AUTO[x]) if x not in LW.W and x in AUTO else None
        try: return fn()
        finally:
            if u: u()
    build_fail = []
    import parts as PT
    known = {x.lower() for x in LW.W} | {x.lower() for x in X["list_words"]}
    known_e = known | {x.lower() for x in AUTO}
    (OUT / "walk").mkdir(exist_ok=True)
    for f in (OUT / "walk").glob("*.json"): f.unlink()
    index, skipped = [], []
    for w in sorted(words, key=lambda x: (x.lower(), x)):
        sum_ = P["sums"].get(w)
        wid = doors.word_id(w)
        def sum_only():
            """A word that's taken apart but not marked yet: its sum and where its family is, with no drawing."""
            links = [{"t": sum_["home"][1], "u": sum_["home"][0]}] if sum_["home"] else []
            (OUT / "walk" / f"{wid}.json").write_text(json.dumps({"w": w, "forms": [], "where": links, "sum": sum_["parts"], "mean": sum_["mean"], **({"root": root_of(w)} if root_of(w) else {})}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            index.append([w, wid])
        if w in SC.UNMARKED:
            if sum_: sum_only()
            else: skipped.append(w)
            continue
        forms = SC.VARIANTS.get(w) or [(None, "")]
        undo = []
        is_auto = (w not in LW.W and w in AUTO and not SC.VARIANTS.get(w)) or w in X.get("rule_steps", ())
        if is_auto and w not in LW.W: undo.append(with_code(w, AUTO[w]))
        try:
            for part in (PAIRS.get(w) or HYPHENED.get(w) or (w,)):          # the nouns' codes, only while they're drawn
                if part not in LW.W and part in NOUN_CODES: undo.append(with_code(part, NOUN_CODES[part]))
            if not all(p in LW.W for p in (PAIRS.get(w) or HYPHENED.get(w) or (w,))) and not SC.VARIANTS.get(w):
                if sum_: sum_only()
                else: skipped.append(w)
                continue
            out = []
            for code, gloss in forms:
                u2 = with_code(w, code) if code else None
                try:
                    g, wd, H = drawn(LW, w)
                    out.append({"gloss": gloss, "svg": g, "W": round(wd, 1), "H": round(H, 1), **facts(LW, w)})
                finally:
                    if u2: u2()
            raw = (sum_ or {}).get("raw")
            if not raw and len(out) == 1 and len(out[0]["parts"]) > 1:      # a word marked by rule: its parts from its seams
                raw = PT.fix_long(w, PT.from_seams(w, out[0]["parts"], known, known_e)[0], LW, known_e)
            if raw and len(out) == 1:                                       # build the word from its base, where the base is marked
                try:
                    bs = build_stages(LW, w, raw, can_draw, drawing, lambda p: SC.PART_CODES.get(p) if p.endswith("-") else None)
                except Exception as e:
                    bs = []; build_fail.append((w, repr(e)))
                if bs: out[0]["build"], out[0]["sumtxt"] = bs, " + ".join(f"<i>{PT.split_part(x)[1]}</i>" for x in raw)
        finally:
            for u in reversed(undo): u()
        links = list(where.get(w, []))
        if w in elp or w in d220: links.append({"t": "Word lists", "u": f"word-lists.html#{doors.word_id(w)}", "x": 1})
        if w in nouns: links.append({"t": "Noun cards", "u": f"cards/dolch-word-cards-nouns.pdf#page={2 * (nouns.index(w) // 10) + 2}", "x": 1})
        if w in {m for m, *_ in X["morph"]}: links.append({"t": "Collections", "u": f"explorations.html#{doors.word_id(w)}"})
        links += fam.get(w, [])
        import studies
        links += [{"t": f"Word study: {s['title']}", "u": studies.link(s)} for s in studies.for_word(w)]
        if any(s["slug"] == "leg" for s in studies.for_word(w)): links.append({"t": "Legō in Latin and in Greek", "u": "roots/leg.html#lego-h", "x": 1})
        rec = {"w": w, "forms": out, "where": links}
        if root_of(w): rec["root"] = root_of(w)
        if w in SC.OPEN: rec["open"] = 1
        if is_auto: rec["auto"] = 1
        if sum_: rec["sum"], rec["mean"] = sum_["parts"], sum_["mean"]
        (OUT / "walk" / f"{wid}.json").write_text(json.dumps(rec, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        index.append([w, wid])
    if build_fail: print("walk builds that failed:", build_fail[:10])
    (OUT / "walk" / "index.json").write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    body = f"""<section class="hero walk-hero"><div class="wrap">
<h1><span class="t-only">Word walk</span><span class="s-only">Pick a word</span></h1>
<p class="lead t-only">Type a word, then mark it yourself, read it or spell it.</p>
</div></section>
{section(default_mode="try", note=X["uc"]("a word is either marked, so it can be walked, or shown as a word sum only. Since 13 November 2026 about 2,800 common words of early reading are marked by rule, and say so. Their marks are a first pass for teachers to check, and some will be wrong."))}
<section class="about t-only"><div class="wrap prose"><h2>How the walk works</h2>
<p><b>Try it</b> puts the marks in the learner&rsquo;s hands. Pick a tool, then tap or swipe it onto the word. There is red for vowel letters, green for <i>sh</i>, <i>th</i> and <i>ch</i>, and every mark in the notation. The word&rsquo;s parts can be written as a word sum, or put back together.</p>
<p><b>Show ours</b> sets the site&rsquo;s marks underneath, only the kinds the learner has used, to talk about. Nothing is scored.</p>
<p><b>Read it</b> starts from the word in plain letters and decodes. <b>Spell it</b> starts from the syllables, then the sounds, then the letters. Tap or swipe through either. Under the word is its sum: tap a part to see every word that shares it.</p>
</div></section>
<section class="about"><div class="wrap"><div class="door-tiles"><a class="dtile" href="studies.html"><b>Word studies</b><span class="t-only">Presentations for learners: a family of words built a piece at a time.</span></a><a class="dtile" href="explorations.html"><b>Collections</b><span class="t-only">Words to take apart and build: a family, contractions, and ablaut.</span></a><a class="dtile" href="constructions.html"><b>Sentences</b><span class="t-only">How words make a sentence, and the flip from claim to question.</span></a></div><p class="t-only">Every analysed word, by its parts, is in <a href="parts.html">Parts</a>.</p></div></section>"""
    door_page("walk", "Word walk · Sounds and Words, Assembled", "Look up a word and walk through it: its marks, a move at a time, and its parts.", body)
    return len(index), skipped




def section(note="", head="", lazy=False, url=True, default="which", default_mode="read"):
    """The walk: the word field and its suggestions, the three walks, the stage and its controls, and the script. walk.html
    has it whole; the home page has a copy (head, lazy, and no ?w= in its address), since 9 November 2026."""
    return f"""<section class="walk" aria-label="Word walk" data-default="{default}" data-mode0="{default_mode}"{' data-lazy="1"' if lazy else ''}{' data-url="off"' if not url else ''}><div class="wrap">
{head}<div class="walk-bar">
<form class="walk-form" role="search" autocomplete="off">
<label class="sr" for="walk-q">A word</label>
<div class="walk-field"><input id="walk-q" type="search" placeholder="Type a word" spellcheck="false" autocapitalize="off" autocorrect="off" enterkeyhint="go" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="walk-sug">
<div class="walk-sug" id="walk-sug" role="listbox" aria-label="Words on the site" hidden></div></div>
<button type="submit" class="btn">Show it</button>
</form>
<div class="walk-modes" role="group" aria-label="Walk"><button type="button" data-mode="try" aria-pressed="{str(default_mode == "try").lower()}">Try it</button><button type="button" data-mode="read" aria-pressed="{str(default_mode == "read").lower()}">Read it</button><button type="button" data-mode="spell" aria-pressed="false">Spell it</button></div>
</div>
<div class="walk-forms" hidden></div>
<p class="walk-msg" role="status"></p>
<div class="walk-board"><div class="try-tools" role="group" aria-label="What to mark" hidden></div>
<div class="walk-main"><div class="try-top" hidden><p class="try-say"></p>
<div class="try-acts"><button type="button" class="try-show" aria-pressed="false">Show ours</button><button type="button" class="try-undo">Undo</button><button type="button" class="try-clear">Clear</button></div></div>
<div class="try-row try-ours" hidden><span class="try-lab">Ours</span><div class="try-board"></div></div>
<p class="try-open" hidden>The site&rsquo;s call on this word is still open, so take ours as a draft to talk about, not the answer.</p>
<div class="walk-stage" tabindex="0" aria-label="The word. Tap, swipe left, or press the right arrow, for the next step."></div><div class="try-text"></div></div>
<div class="try-tools try-right" role="group" aria-label="Marks over the word, and its parts" hidden></div></div>
<p class="walk-cap" aria-live="polite"></p>
<div class="walk-nav"><button type="button" class="walk-back">Back</button><span class="walk-dots" aria-hidden="true"></span><button type="button" class="walk-next">Next</button><button type="button" class="walk-all">Show it all</button></div>
<div class="walk-try" hidden>
<p class="try-count" aria-live="polite"></p>
</div>
<p class="walk-sum"></p>
<div class="pcard walk-pop" hidden aria-live="polite"></div>
<p class="walk-where"></p>
<noscript><p>The word walk needs script. Each word is also on its step page.</p></noscript>
{note}
</div></section>
{WALK_JS}"""


WALK_JS = r"""<script>(() => {
  const root = document.querySelector('.walk'); if (!root || !window.fetch) return;
  const $ = s => root.querySelector(s);
  const form = $('.walk-form'), input = $('#walk-q'), sug = $('.walk-sug'), stage = $('.walk-stage'), cap = $('.walk-cap'),
        dots = $('.walk-dots'), msg = $('.walk-msg'), where = $('.walk-where'), formsBox = $('.walk-forms'), sumBox = $('.walk-sum');
  const student = () => document.documentElement.dataset.view === 'student';
  const norm = s => s.trim().toLowerCase().replace(/[’']/g, '').replace(/\s+/g, ' ');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const it = s => '<i>' + esc(s) + '</i>';
  const and = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  let index = [], word = null, form_ = 0, mode = root.dataset.mode0 || 'read', step = 0, steps = [], curD = null;
  const params = new URLSearchParams(location.search);
  if (['read', 'spell', 'try'].includes(params.get('m'))) mode = params.get('m');

  function plan(f) {
    const S = [], beats = n => '<span class="t-only">' + n + (n === 1 ? ' syllable' : ' syllables') + '</span><span class="s-only">' + n + (n === 1 ? ' beat' : ' beats') + '</span>';
    const vowels = () => [f.short.length ? 'a cup for short ' + and(f.short.map(it)) : '', f.long.length ? 'a bar for long ' + and(f.long.map(it)) : ''].filter(Boolean).join('; ');
    const marks = [];
    if (f.short.length || f.long.length) marks.push({show: [6], cap: 'The vowels: ' + vowels() + '.'});
    if (f.jobs.length) marks.push({show: [7, 8], cap: 'Letters doing jobs: ' + and(f.jobs) + '.'});
    if (f.parts.length > 1) marks.push({show: [9], cap: 'The parts: ' + f.parts.map(it).join(' + ') + '.'});
    if (mode === 'read') {
      S.push({show: [5], plain: true, cap: 'The word as it’s written.'});
      S.push({show: [5, 4], cap: f.bars.length ? 'The letters. A bar joins letters that work together: ' + and(f.bars.map(it)) + '.' : 'The letters, each on its own.'});
      S.push({show: [1, 2], cap: 'A circle for each sound: ' + f.sounds + '. Red is a vowel sound.'});
      S.push(...marks.filter(m => m.show[0] !== 9));
      S.push({show: [3], cap: 'Put the sounds together: ' + beats(f.sylls.length) + ', ' + f.sylls.map(it).join(' · ') + '.'});
      S.push(...marks.filter(m => m.show[0] === 9));
    } else {
      S.push({show: [3], band: true, cap: 'Say it and count: ' + beats(f.sylls.length) + '.'});
      S.push({show: [1, 2, 4], band: true, cap: 'Say each sound: ' + f.sounds + '. Red is a vowel sound.' + (f.bars.length ? ' A bond bar comes with the sounds whose letters will work together.' : '')});
      S.push({show: [5], cap: 'Spell each sound: ' + f.units.map(it).join(' · ') + '.'});
      S.push(...marks);
    }
    return S;
  }
  // A word with parts is built first (28 November 2026): its base walked, then each join drawn with what changes struck
  // through and the part added beside it, then the word's own walk. Each step carries its drawing (d).
  function buildPlan(f) {
    const own = plan(f).map(s => Object.assign(s, {d: f}));
    if (mode !== 'read' || !f.build) return own;
    const S = [];
    f.build.forEach(b => {
      if (b.kind === 'walk') { const p = plan(b).map(s => Object.assign(s, {d: b})); p[0].cap = 'Start with ' + it(b.w) + '. ' + p[0].cap; S.push(...p); }
      else S.push({show: [], d: b, cap: b.kind === 'join' ? b.cap : it(b.w) + '.'});
    });
    own.shift();                                    // the seams came in with the joins, so they stay on from here
    own[0].cap = 'Now ' + it(word.w) + '. ' + own[0].cap; own[0].show = own[0].show.concat([9]);
    if (own.length > 1 && own[own.length - 1].show[0] === 9) own.pop();
    if (f.sumtxt) own[own.length - 1].cap += ' The parts: ' + f.sumtxt + '.';
    return S.concat(own);
  }
  function setD(d) {
    stage.innerHTML = '<svg viewBox="0 0 ' + d.W + ' ' + d.H + '" role="img" aria-label="' + esc(d.w || word.w) + ', marked">' + d.svg + '</svg>';
    stage.querySelectorAll('line.nz4').forEach(l => { l.setAttribute('pathLength', '1'); l.classList.add('dr'); });   // a bar draws across, left to right
    curD = d; stage.getBoundingClientRect();
  }
  function apply() {
    const shown = new Set(); let band = false;
    if (steps[step] && steps[step].d && steps[step].d !== curD) setD(steps[step].d);
    let s0 = step; while (s0 > 0 && steps[s0 - 1].d === steps[step].d) s0--;      // the marks shown so far on this drawing
    steps.slice(s0, step + 1).forEach(s => { s.show.forEach(n => shown.add(n)); band = !!s.band; });
    // what comes on at this step comes on from left to right, a mark's place in the word setting its moment (SWEEP
    // seconds across the whole word), so a bond bar arrives with the sound circle under it; reading, a bar comes just
    // after its letters. What goes off goes at once.
    const layer = el => +((el.getAttribute('class') || '').match(/nz(\d)/) || [])[1];
    const els = [...stage.querySelectorAll('[class*="nz"]')], fresh = els.filter(el => shown.has(layer(el)) && !el.classList.contains('on'));
    const mid = el => { const b = el.getBBox(); return b.x + b.width / 2; };
    const pts = fresh.flatMap(el => el.tagName === 'g' ? [...el.querySelectorAll('text')].map(t => +t.getAttribute('x')) : [mid(el)]);
    const lo = Math.min(...pts), span = Math.max(...pts) - lo || 1, SWEEP = 0.8, at = x => (SWEEP * (x - lo) / span).toFixed(2) + 's';
    els.forEach(el => {
      const on = shown.has(layer(el));
      if (!on) { el.style.transitionDelay = el.style.transition = ''; el.querySelectorAll('text').forEach(t => { t.style.transition = t.style.opacity = ''; }); }
      else if (fresh.includes(el)) {
        if (el.tagName === 'g') {      // the letters: each one fades in at its own moment
          el.style.transition = 'none'; const ts = [...el.querySelectorAll('text')];
          ts.forEach(t => { t.style.transition = 'none'; t.style.opacity = '0'; }); el.getBBox();
          requestAnimationFrame(() => ts.forEach(t => { t.style.transition = 'opacity 0.4s ease ' + at(+t.getAttribute('x')); t.style.opacity = '1'; }));
        } else {
          const x = mid(el), arc = el.classList.contains('tip') && el.previousElementSibling;
          // an arrowhead waits for its arc (the path just before it) to finish drawing, then pops on
          el.style.transitionDelay = arc ? (parseFloat(arc.style.transitionDelay || '0') + 0.8).toFixed(2) + 's'
            : mode === 'read' && layer(el) === 4 ? (parseFloat(at(x)) + 0.25).toFixed(2) + 's' : at(x);
        }
      }
      el.classList.toggle('on', on);
    });
    stage.classList.toggle('plain', !!(steps[step] && steps[step].plain));
    const wt = stage.querySelector('.wt'); if (wt) wt.classList.toggle('on', band && !shown.has(5));
    cap.innerHTML = steps[step] ? steps[step].cap : '';
    dots.innerHTML = steps.map((_, i) => '<i class="' + (i === step ? 'now' : i < step ? 'done' : '') + '"></i>').join('');
    $('.walk-back').disabled = step === 0; $('.walk-next').disabled = step >= steps.length - 1;
  }
  function draw() {
    if (!word) return;
    const trying = mode === 'try';
    root.classList.toggle('trying', trying); tryBox.hidden = toolsBox.hidden = rightBox.hidden = tryTop.hidden = !trying; if (!trying) { root.querySelector('.try-ours').hidden = true; root.querySelector('.try-open').hidden = true; } if (!trying) root.classList.remove('texting');
    root.querySelectorAll('[data-mode]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.mode === mode)));
    root.classList.toggle('sum-only', !word.forms.length);
    if (!word.forms.length) {      // taken apart, not marked yet: the word in plain letters
      stage.innerHTML = '<span class="walk-plain">' + esc(word.w) + '</span>'; steps = []; step = 0;
      cap.innerHTML = 'This word isn’t marked yet. Its parts are below.'; dots.innerHTML = '';
      if (trying) tryOpen(); return;
    }
    const f = word.forms[form_];
    stage.innerHTML = '<svg viewBox="0 0 ' + f.W + ' ' + f.H + '" role="img" aria-label="' + esc(word.w) + (trying ? ', to mark' : ', marked') + '">' + f.svg + '</svg>';
    if (trying) { steps = []; step = 0; tryOpen(); return; }
    stage.classList.remove('plain');
    steps = buildPlan(f); step = 0; curD = null; setD(steps[0].d); requestAnimationFrame(apply);
    root.querySelectorAll('[data-mode]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.mode === mode)));
  }
  function show(w) {
    const n = norm(w), hit = index.find(([x]) => norm(x) === n);
    msg.textContent = '';
    if (!hit) { msg.innerHTML = it(w.trim()) + ' isn’t marked on this site yet.<span class="t-only"> The walk takes words from the path, the Early Literacy Profile (Central Okanagan) and Dolch lists and the word families.</span>'; return; }
    fetch('walk/' + hit[1] + '.json').then(r => r.json()).then(j => {
      word = j; form_ = 0; input.value = j.w;
      msg.innerHTML = j.auto ? '<span class="walk-auto">Marked by rule, not yet checked.</span>' : '';
      formsBox.hidden = j.forms.length < 2;
      formsBox.innerHTML = j.forms.length < 2 ? '' : j.forms.map((f, i) => '<button type="button" data-form="' + i + '" aria-pressed="' + (i === 0) + '">' + esc(f.gloss) + '</button>').join('');
      const allT = j.where.length && j.where.every(l => l.x);   // only teachers' links: student view shows no line at all
      where.innerHTML = j.where.length ? '<span' + (allT ? ' class="t-only"' : '') + '>On the site: ' + j.where.map(l => '<a' + (l.x ? ' class="t-only"' : '') + ' href="' + esc(l.u) + '">' + esc(l.t) + '</a>').join(' · ') + '</span>' : '';
      pop.hidden = true;
      sumBox.innerHTML = j.sum ? '<span class="ws-l">Word sum</span> ' + j.sum.map(p => '<button type="button" class="part' + (p.r ? ' root' : '') + '" data-p="' + esc(p.k) + '">' + p.s + '</button>').join(' + ') + ' &rarr; <i>' + esc(j.w) + '</i>'
        + (j.mean ? '<span class="ws-m t-only">' + esc(j.mean) + '</span>' : '') : '';
      // the word's root (2 December 2026): Watkins 2011, linked to the family page or the dictionary entry
      where.innerHTML += (j.root || []).map(r => '<span class="ws-root">Root: ' + esc(r.r) + ', ' + esc(r.m) + ' (Watkins 2011). '
        + (r.f ? '<a href="' + esc(r.u) + '">The family page</a>' : '<a href="' + esc(r.u) + '" rel="noopener">' + esc(j.w) + ' in the American Heritage Dictionary</a>') + '</span>').join('');
      draw();
      if (root.dataset.url !== 'off') { const u = new URL(location.href); u.searchParams.set('w', j.w); history.replaceState(null, '', u); }
    });
  }
  const go = d => { const s = Math.max(0, Math.min(steps.length - 1, step + d)); if (s !== step) { step = s; apply(); } };
  form.addEventListener('submit', e => { e.preventDefault(); sugClose(); input.blur(); show(input.value); });
  // the word field: the site's own suggestions, which leave the cursor in the field (a browser's list took it away on a
  // tablet, a tap for every letter deleted), and a tap in the field selects the word that's there, so typing replaces it
  let sugs = [], sugAt = -1;
  const sugClose = () => { sug.hidden = true; sug.innerHTML = ''; sugs = []; sugAt = -1; input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant'); };
  const sugMark = () => { sug.querySelectorAll('[role="option"]').forEach((o, i) => o.setAttribute('aria-selected', String(i === sugAt)));
    if (sugAt >= 0) { input.setAttribute('aria-activedescendant', 'walk-sug-' + sugAt); sug.children[sugAt].scrollIntoView({block: 'nearest'}); } else input.removeAttribute('aria-activedescendant'); };
  function sugShow() {
    const t = norm(input.value); if (!t || !index.length) { sugClose(); return; }
    const words = index.map(([w]) => w), first = words.filter(w => norm(w).startsWith(t)), more = words.filter(w => !norm(w).startsWith(t) && norm(w).includes(t));
    sugs = first.concat(more).slice(0, 10); sugAt = -1;
    if (!sugs.length || (sugs.length === 1 && norm(sugs[0]) === t && word && norm(word.w) === t)) { sugClose(); return; }
    sug.innerHTML = sugs.map((w, i) => '<div role="option" id="walk-sug-' + i + '" data-w="' + esc(w) + '" aria-selected="false">' + esc(w) + '</div>').join('');
    sug.hidden = false; input.setAttribute('aria-expanded', 'true');
  }
  const pick = w => { sugClose(); input.blur(); show(w); };
  input.addEventListener('input', sugShow);
  input.addEventListener('focus', () => { setTimeout(() => { if (document.activeElement === input) input.setSelectionRange(0, input.value.length); }, 0); });
  input.addEventListener('blur', () => setTimeout(sugClose, 150));
  input.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown' && sugs.length) { e.preventDefault(); sugAt = Math.min(sugs.length - 1, sugAt + 1); sugMark(); }
    else if (e.key === 'ArrowUp' && sugs.length) { e.preventDefault(); sugAt = Math.max(-1, sugAt - 1); sugMark(); }
    else if (e.key === 'Escape') sugClose();
    else if (e.key === 'Enter' && sugAt >= 0) { e.preventDefault(); pick(sugs[sugAt]); }
  });
  sug.addEventListener('pointerdown', e => e.preventDefault());      // keep the field's focus until the pick is made
  sug.addEventListener('click', e => { const o = e.target.closest('[data-w]'); if (o) pick(o.dataset.w); });
  root.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', () => { mode = b.dataset.mode; draw(); }));
  formsBox.addEventListener('click', e => { const b = e.target.closest('[data-form]'); if (!b) return; form_ = +b.dataset.form;
    formsBox.querySelectorAll('[data-form]').forEach(x => x.setAttribute('aria-pressed', String(x === b))); draw(); });
  stage.addEventListener('click', () => { if (mode === 'try') return; if (swiped) { swiped = false; return; } go(1); });
  stage.addEventListener('keydown', e => { if (mode === 'try') return; if (e.key === 'ArrowRight' || e.key === ' ') { e.preventDefault(); go(1); } else if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); } });
  // tap a part of the sum: what it means, and the other words that have it (as on the family pages)
  const pop = $('.walk-pop'); let partsData = null;
  const closePop = () => { pop.hidden = true; sumBox.querySelectorAll('.part.sel').forEach(b => b.classList.remove('sel')); };
  sumBox.addEventListener('click', async e => {
    const b = e.target.closest('.part'); if (!b) return;
    if (b.classList.contains('sel')) { closePop(); return; }
    if (!partsData) { try { partsData = await (await fetch('parts.json')).json(); } catch (err) { partsData = {}; } }
    const k = b.dataset.p, d = partsData[k]; closePop(); if (!d) return;
    const others = d.w.filter(w => w !== word.w), few = others.slice(0, 14);
    pop.innerHTML = '<p><b>' + esc(k) + '</b>' + (d.m ? ' ' + d.m + '.' : '') + '</p>'
      + (others.length ? '<p class="pin">Also in ' + few.map(w => '<a href="walk.html?w=' + encodeURIComponent(w) + '" data-w="' + esc(w) + '">' + esc(w) + '</a>').join(', ')
        + (others.length > few.length ? ', and ' + (others.length - few.length) + ' more' : '') + '.</p>' : '<p class="pin">No other word here has it yet.</p>')
      + '<p class="pin"><a href="' + esc(d.u) + '">See it in Parts</a></p>';
    pop.hidden = false; b.classList.add('sel');
  });
  pop.addEventListener('click', e => { const a = e.target.closest('a[data-w]'); if (a) { e.preventDefault(); input.value = a.dataset.w; show(a.dataset.w); } });
  // Try it: the learner marks the word on the stage itself, picking a mark first so a tap or a swipe means one thing,
  // and the site's marks can be set underneath to compare. Nothing is scored.
  const tryBox = $('.walk-try'), toolsBox = $('.try-tools'), say = $('.try-say'), countBox = $('.try-count'), textBox = $('.try-text'),
        oursRow = $('.try-ours'), oursB = $('.try-ours .try-board'), showB = $('.try-show'), tryTop = $('.try-top');
  const NS = 'http://www.w3.org/2000/svg';
  const ICON = {
    circ: '<circle cx="6.5" cy="11" r="3.6" fill="var(--ink)"/><circle cx="15.5" cy="11" r="3.6" fill="var(--verb)"/>',
    bond: '<line x1="3" y1="11" x2="19" y2="11" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>',
    swoop: '<path d="M3 8 Q11 18 19 8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>',
    breve: '<path d="M5 7 Q11 17 17 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>',
    macron: '<line x1="5" y1="11" x2="17" y2="11" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>',
    seam: '<line x1="11" y1="3" x2="11" y2="19" stroke="currentColor" stroke-width="2.2" stroke-dasharray="3 3"/>',
    cone: '<circle cx="11" cy="11" r="7.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="0.4 3.4"/>',
    vault: '<path d="M18 17 C18 4 6 4 5 10" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path d="M8 9.6 L5 10 L6.3 7.3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    box: '<rect x="4" y="5" width="14" height="12" rx="2.5" fill="none" stroke="currentColor" stroke-width="2.2"/>',
    nudge: '<text x="3.5" y="12" font-size="10" font-family="var(--body)" fill="var(--ink)">c</text><text x="12" y="12" font-size="10" font-family="var(--body)" fill="var(--verb)">e</text><path d="M15 15 Q11 20.5 7 15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
    red: '<text x="11" y="16.5" font-size="15" font-family="var(--body)" text-anchor="middle" fill="var(--verb)">a</text>',
    green: '<text x="11" y="16" font-size="13" font-family="var(--body)" text-anchor="middle" fill="var(--subject)">sh</text>',
    schwa: '<text x="11" y="16" font-size="15" font-family="var(--body)" text-anchor="middle" fill="var(--verb)">&#601;</text>',
    says: '<text x="11" y="15.5" font-size="11" font-family="var(--body)" text-anchor="middle" fill="var(--verb)">oo</text>',
    sum: '<path d="M11 5V17M5 11H17" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>',
    join: '<path d="M4 11H17M12 6l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
  };
  const TOOLS = {
    red: ['Vowels red', 'Tap each vowel letter to make it red. Swipe across a vowel team to colour it all.', 'red letter', 'red letters'],
    green: ['sh, th, ch green', 'Swipe across <i>sh</i>, <i>th</i> or <i>ch</i> to make it green. Tap a green letter to take its colour off.', 'green letter', 'green letters'],
    schwa: ['Schwa', 'Tap a vowel said weakly, like the <i>a</i> of <i>about</i>, to put &#601; over it. Swipe across a vowel team for one &#601;.', 'schwa', 'schwas'],
    says: ['Borrowed sound', 'Pick the sound, then tap the vowel that borrows it: <i>oo</i> over the <i>o</i> of <i>do</i>. Tap it again to take it off.', 'borrowed sound', 'borrowed sounds'],
    circ: ['Sound circles', 'Tap a letter for each sound you say. Where two or more letters spell one sound, swipe across them for one circle.', 'sound circle', 'sound circles'],
    bond: ['Bond bars', 'Swipe across letters that work together to bond them with a bar.', 'bond bar', 'bond bars'],
    swoop: ['Syllable swoops', 'Swipe under each syllable, from its first letter to its last. Tap a letter for a syllable of one letter.', 'syllable swoop', 'syllable swoops'],
    breve: ['Short', 'Tap a vowel with a short sound to give it a short mark.', 'short mark', 'short marks'],
    macron: ['Long', 'Tap a vowel with a long sound to give it a long mark.', 'long mark', 'long marks'],
    cone: ['Cone', 'Tap a letter that makes no sound of its own to put it in a cone of silence.', 'cone of silence', 'cones of silence'],
    vault: ['Vowel vault', 'Swipe from the letter doing the job back to the vowel it makes long: from the e of <i>hope</i> to the o. A block box in the way blocks the vault.', 'vowel vault', 'vowel vaults'],
    box: ['Block box', 'Swipe across the consonants that stop a vault, to put them in a block box.', 'block box', 'block boxes'],
    nudge: ['Nice-nudge', 'Swipe from the e, i or y back to the c or g it makes soft: from the e of <i>face</i> to the c, from the y of <i>gym</i> to the g. Tap a letter to take its nudge off.', 'nice-nudge', 'nice-nudges'],
    seam: ['Seams', 'Tap between two letters where one part ends and the next begins.', 'seam', 'seams'],
    sum: ['Word sum', 'Write the word sum. Put + between the parts and brackets round a letter that drops or changes: <i>hop(e) + ing</i>.'],
    join: ['Put together', 'Here are the parts. Write the word they make.']
  };
  // the tools in groups, around the word: its letters' colours, the marks under it, over it, and around it, then its parts
  // the left of the word holds its letters and what goes under and around them; the right, what goes over it, and its parts
  const GROUPS = [['Letters', ['red', 'green'], 0], ['Under', ['circ', 'bond', 'swoop', 'nudge'], 0], ['Around', ['box', 'seam'], 0],
                  ['Over', ['breve', 'macron', 'schwa', 'says', 'vault', 'cone'], 1], ['Parts', ['sum', 'join'], 1]];
  const rightBox = $('.try-right'), toolBoxes = [toolsBox, rightBox];
  const MARKS = ['red', 'green', 'circ', 'bond', 'swoop', 'nudge', 'breve', 'macron', 'schwa', 'says', 'vault', 'cone', 'box', 'seam'],
        LAYERS = {red: [5], green: [5], circ: [1, 2], bond: [4], swoop: [3], breve: [6], macron: [6], schwa: [6], says: [6], cone: [8], vault: [7, 8], box: [7], nudge: [8], seam: [9]};
  const SAYS = ['ee', 'ah', 'u', '\u028a', 'oo', 'e', 'i'];
  let T = null, G = null, Y = null, tool = 'red', showing = false, undo = [], sound = 'oo';
  const fresh = () => ({red: [], green: [], circ: [], bond: [], swoop: [], breve: [], macron: [], schwa: [], says: [], cone: [], vault: [], box: [], nudge: [], seam: [], sum: '', join: ''});
  // a circle or a bar takes the colour of its letters, as the site's do: red with a vowel letter, green with sh, th or ch
  const hue = (m, a, b) => { for (let i = a; i <= b; i++) if (m.red.includes(i)) return 'var(--verb)';
    for (let i = a; i <= b; i++) if (m.green.includes(i)) return 'var(--subject)'; return 'var(--ink)'; };
  // a learner's vault is blocked when one of their block boxes stands between its sender and the vowel
  const blocker = (m, [s, r]) => m.box.find(([a, b]) => a > Math.min(s, r) && b < Math.max(s, r));
  const plainSum = () => word.sum.map(p => p.s.replace(/\(([^)&]*)&rarr;[^)]*\)/g, '$1').replace(/[()]/g, '')).join(' + ');
  const sumText = () => word.sum.map(p => p.s.replace(/&rarr;/g, '→')).join(' + ');
  const svgOf = () => stage.querySelector('svg');
  function tryOpen() {
    const f = word.forms[form_];
    if (!Y || Y.w !== word.w || Y.f !== form_) { Y = Object.assign(fresh(), {w: word.w, f: form_}); undo = []; showing = false; }
    T = f && f.try || null; G = null;
    const svg = svgOf();
    if (T && svg) {          // the letters' places, read off the drawing: the marks go where the site's would
      const ts = [...svg.querySelectorAll('g.nz5 text')];
      if (ts.length === T.L.length) {
        const x = ts.map(t => +t.getAttribute('x')), base = +ts[0].getAttribute('y');
        G = {x, base, gaps: x.slice(1).map((v, i) => (v + x[i]) / 2)};
        stage.classList.add('plain');
        svg.querySelectorAll('[class*="nz"]').forEach(el => el.classList.toggle('on', /\bnz5\b/.test(el.getAttribute('class'))));
        svg.insertAdjacentHTML('beforeend', '<g class="yours"></g><g class="ghost"></g>');
      }
    }
    const tools = (G ? MARKS : []).concat(word.sum && word.sum.length > 1 ? ['sum', 'join'] : []);
    if (!tools.includes(tool)) tool = tools[0];
    toolBoxes.forEach((box, side) => { box.innerHTML = GROUPS.filter(g => g[2] === side).map(([h, ks]) => { const here = ks.filter(k => tools.includes(k)); if (!here.length) return '';
      return '<span class="try-grp">' + h + '</span>' + here.map(k => '<button type="button" data-tool="' + k + '" aria-pressed="' + (k === tool) + '"><svg viewBox="0 0 22 22" aria-hidden="true">' + ICON[k] + '</svg><span>' + TOOLS[k][0] + '</span></button>').join(''); }).join('');
      box.hidden = !box.innerHTML; });
    if (!tools.length) { say.textContent = 'This word has nothing to mark yet.'; return; }
    tryDraw();
  }
  const isText = () => tool === 'sum' || tool === 'join';
  function tryDraw() {
    root.classList.toggle('texting', isText());
    say.innerHTML = TOOLS[tool][1] + (tool === 'says' ? '<span class="try-sounds" role="group" aria-label="The sound it borrows">' + SAYS.map(v => '<button type="button" data-sound="' + v + '" aria-pressed="' + (v === sound) + '">' + v + '</button>').join('') + '</span>' : '');
    showB.textContent = showing ? 'Hide ours' : 'Show ours'; showB.setAttribute('aria-pressed', String(showing));
    $('.try-undo').hidden = isText(); $('.try-undo').disabled = !undo.length;
    oursRow.hidden = !showing; $('.try-open').hidden = !(showing && word.open);
    if (isText()) {
      const k = tool;
      textBox.innerHTML = (k === 'join' ? '<p class="try-given">' + esc(plainSum()) + ' &rarr;</p>' : '<p class="try-given"><i>' + esc(word.w) + '</i> &rarr;</p>')
        + '<input class="try-in" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="' + (k === 'join' ? 'The word' : 'The word sum') + '" value="' + esc(Y[k]) + '">';
      const inp = textBox.querySelector('input'); inp.addEventListener('input', () => { Y[k] = inp.value; });
      inp.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); showing = true; tryDraw(); } });
      oursB.innerHTML = '<p class="try-given">' + (k === 'join' ? esc(sumText()) + ' &rarr; <i>' + esc(word.w) + '</i>' : '<i>' + esc(word.w) + '</i> &rarr; ' + esc(sumText())) + '</p>';
      countBox.textContent = ''; return;
    }
    textBox.innerHTML = '';
    svgOf().querySelectorAll('g.nz5 text').forEach((t, i) => {     // the learner's colours on the letters themselves
      const c = Y.red.includes(i) ? 'var(--verb)' : Y.green.includes(i) ? 'var(--subject)' : '';
      if (c) t.style.setProperty('fill', c, 'important'); else t.style.removeProperty('fill'); });
    ink(svgOf().querySelector('g.yours'), Y);
    if (showing) ours();
    countBox.innerHTML = counts();
  }
  // the learner's marks, drawn as the site draws them (legomorphic_words.py, at 80 units a letter's height)
  function ink(g, m, ghost) {
    if (!g || !G) return;
    const x = G.x, B = G.base, line = (x1, y1, x2, y2, c, w, d) => '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (d ? ' stroke-dasharray="4.6 4.6"' : '') + '/>';
    let o = '';
    m.seam.forEach(k => { o += line(G.gaps[k - 1], B - 76, G.gaps[k - 1], B + 36.8, 'var(--modal)', 2.4, 1); });
    m.breve.forEach(i => { o += '<path d="M' + (x[i] - 20.6) + ' ' + (B - 78) + ' Q' + x[i] + ' ' + (B - 62) + ' ' + (x[i] + 20.6) + ' ' + (B - 78) + '" fill="none" stroke="var(--verb)" stroke-width="4" stroke-linecap="round"/>'; });
    m.macron.forEach(i => { o += line(x[i] - 22.3, B - 72.8, x[i] + 22.3, B - 72.8, 'var(--verb)', 4); });
    m.bond.forEach(([a, b]) => { o += line(x[a] - 20.6, B + 26.4, x[b] + 20.6, B + 26.4, hue(m, a, b), 4); });
    m.circ.forEach(([a, b]) => { o += '<circle cx="' + (x[a] + x[b]) / 2 + '" cy="' + (B + 44.8) + '" r="5.8" fill="' + hue(m, a, b) + '"/>'; });
    const over = (a, b, t, fs) => { const ch = ((T && T.L) || '').slice(a, b + 1), up = /[ijl]/.test(ch) ? 78.4 : 64, bar = m.macron.some(i => i >= a && i <= b) ? 92.8 : up;
      return '<text x="' + (x[a] + x[b]) / 2 + '" y="' + (B - bar) + '" font-family="Lexend, system-ui, sans-serif" font-size="' + fs + '" text-anchor="middle" fill="var(--verb)">' + esc(t) + '</text>'; };
    m.schwa.forEach(([a, b]) => { o += over(a, b, '\u0259', 40); });
    m.says.forEach(([a, b, t]) => { o += over(a, b, t, 32); });
    m.cone.forEach(i => {     // the cone fits its letter, as the site draws it: up over a tall one, down over one that hangs
      const ch = (T && T.L[i]) || '', cy = /[bdfhklt]/.test(ch) ? B - 32 : /[gjpqy]/.test(ch) ? B - 11.2 : B - 20.8, ry = /[bdfhklt]/.test(ch) ? 41.6 : /[gjpqy]/.test(ch) ? 40 : 29.6;
      o += '<ellipse cx="' + x[i] + '" cy="' + cy + '" rx="29.6" ry="' + ry + '" fill="none" stroke="var(--soft)" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 6.2"/>'; });
    m.box.forEach(([a, b]) => { o += '<rect x="' + (x[a] - 24) + '" y="' + (B - 67.2) + '" width="' + (x[b] - x[a] + 48) + '" height="76.8" rx="8" fill="none" stroke="var(--modal)" stroke-width="2.9"/>'; });
    m.vault.forEach(([s, r]) => {
      const k = s > r ? 1 : -1, ys = m.cone.includes(s) ? B - 50.4 : B - 88, bx = blocker(m, [s, r]), path = d => '<path d="' + d + '" fill="none" stroke="var(--modal)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>';
      if (bx) {        // blocked: the vault comes down on the box, with a red cross
        const c = (x[bx[0]] + x[bx[1]]) / 2, e = c + 4.6 * k, y = B - 85.6;
        o += path('M' + x[s] + ' ' + ys + ' Q' + ((x[s] + e) / 2 + 5.2 * k) + ' ' + (B - 121.6) + ' ' + e + ' ' + y);
        o += '<path d="M' + (c - 6.4) + ' ' + (y - 6.4) + ' L' + (c + 6.4) + ' ' + (y + 6.4) + ' M' + (c + 6.4) + ' ' + (y - 6.4) + ' L' + (c - 6.4) + ' ' + (y + 6.4) + '" fill="none" stroke="var(--verb)" stroke-width="4" stroke-linecap="round"/>';
      } else {
        const e = x[r] + 4 * k, y = B - 89.6;
        o += path('M' + x[s] + ' ' + ys + ' C' + (x[s] - 3.2 * k) + ' ' + (B - 112) + ' ' + (x[r] + 32.8 * k) + ' ' + (B - 112) + ' ' + e + ' ' + y);
        o += path('M' + (e + 9.6 * k) + ' ' + (y - 1) + ' L' + e + ' ' + y + ' L' + (e + 4.4 * k) + ' ' + (y - 8.6));
      }
    });
    m.nudge.forEach(([s, r]) => {     // as the site draws it: a small arc under the letters, from the vowel to the c or g
      const d = x[s] > x[r] ? 1 : -1, low = /[gjpqy]/.test((T && T.L[r]) || ''), y0 = low ? B + 28.8 : B + 16, yd = low ? B + 36.8 : B + 40;
      const a = x[s] - d * 5.6, b = x[r] + d * 6.4;
      o += '<path d="M' + a + ' ' + y0 + ' Q' + (a + b) / 2 + ' ' + yd + ' ' + b + ' ' + y0 + '" fill="none" stroke="var(--modal)" stroke-width="3.4" stroke-linecap="round"/>'
        + '<path d="M' + (b + 1.9 * d) + ' ' + (y0 + 8.6) + ' L' + b + ' ' + y0 + ' L' + (b + 8.2 * d) + ' ' + (y0 + 3.1) + '" fill="none" stroke="var(--modal)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'; });
    m.swoop.forEach(([a, b]) => { o += '<path d="M' + (x[a] - 8.6) + ' ' + (B + 68) + ' Q' + (x[a] + x[b]) / 2 + ' ' + (B + 84) + ' ' + (x[b] + 8.6) + ' ' + (B + 68) + '" fill="none" stroke="var(--modal)" stroke-width="3.7" stroke-linecap="round"/>'; });
    g.innerHTML = o; g.style.opacity = ghost ? 0.35 : '';
  }
  const used = () => MARKS.filter(k => k === tool || Y[k].length);
  function ours() {
    const f = word.forms[form_], show = new Set([5]), u = used(); u.forEach(k => LAYERS[k].forEach(n => show.add(n)));
    const cups = u.includes('breve') || u.includes('macron'), overs = u.includes('schwa') || u.includes('says');
    oursB.innerHTML = '<svg viewBox="0 0 ' + f.W + ' ' + f.H + '" role="img" aria-label="' + esc(word.w) + ', as the site marks it">' + f.svg + '</svg>';
    oursB.classList.toggle('inkonly', !u.includes('red') && !u.includes('green')); oursB.classList.toggle('ov', overs);
    oursB.querySelectorAll('[class*="nz"]').forEach(el => { const c = el.getAttribute('class') || '', n = +(c.match(/nz(\d)/) || [])[1];
      el.classList.toggle('on', show.has(n) && (n !== 6 || (/\bovr\b/.test(c) ? overs : cups))); });
  }
  function counts() {
    const blocked = Y.vault.filter(v => blocker(Y, v)).length;
    const ovs = (T.ov || []), sch = ovs.filter(o => o[2] === '\u0259').length;
    const mine = {red: Y.red.length, green: Y.green.length, schwa: Y.schwa.length, says: Y.says.length, circ: Y.circ.length, bond: Y.bond.length, swoop: Y.swoop.length, breve: Y.breve.length, macron: Y.macron.length,
                  cone: Y.cone.length, vault: Y.vault.length - blocked, bv: blocked, box: Y.box.length, nudge: Y.nudge.length, seam: Y.seam.length},
          site = {red: (T.red || []).length, green: (T.gr || []).length, schwa: sch, says: ovs.length - sch, circ: T.d.length, bond: T.b.length, swoop: T.sy.length + 1, breve: T.sh.length, macron: T.lg.length,
                  cone: T.cn.length, vault: T.v.length, bv: T.bv.length, box: T.bx.length, nudge: (T.nd || []).length, seam: T.sm.length};
    const NAME = Object.assign({bv: [0, 0, 'blocked vault', 'blocked vaults']}, TOOLS);
    let ks = used().filter(k => mine[k] || showing);
    if (ks.includes('vault') || ks.includes('box')) ks.splice(Math.max(ks.indexOf('vault'), ks.indexOf('box')) + 1, 0, 'bv');
    ks = ks.filter(k => k !== 'bv' || mine.bv || showing); if (!ks.length) return '';
    const say_ = c => ks.map(k => c[k] + ' ' + NAME[k][c[k] === 1 ? 2 : 3]).join(', ');
    return 'Yours: ' + say_(mine) + '.' + (showing ? '<br>Ours: ' + say_(site) + '.' + sylls_ok() : '');
  }
  // The learner's syllables against ours (3 December 2026, Dante): the same breaks match; other breaks count too when the
  // number of beats is one the word is said with, the swoops cover the word, each holds a vowel letter, and no unit is
  // split (a doubled consonant may be: hap + py). T.bt lists the beat counts heard for the word (every: 2 or 3).
  function sylls_ok() {
    const sw = [...Y.swoop].sort((p, q) => p[0] - q[0]), n = T.L.length;
    if (!sw.length) return '';
    const ours = [0, ...T.sy].map((a, i, s) => [a, i + 1 < s.length ? s[i + 1] - 1 : n - 1]);
    if (sw.length === ours.length && sw.every((s, i) => s[0] === ours[i][0] && s[1] === ours[i][1])) return '<br>Your syllables match ours.';
    let at = 0;
    for (const [a, b] of sw) { if (a !== at || b < a) return ''; at = b + 1; }
    if (at !== n) return '';
    if (!sw.every(([a, b]) => /[aeiouy]/.test(T.L.slice(a, b + 1)))) return '';
    const whole = ([p, q]) => (q === p + 1 && T.L[p] === T.L[q] && !/[aeiouy]/.test(T.L[p])) || sw.some(([a, b]) => a <= p && q <= b);
    if (!T.d.every(whole) || !T.b.every(whole)) return '';
    if (sw.length === ours.length) return '<br>Your syllables work too: the same beats, a vowel in each.';
    if ((T.bt || []).includes(sw.length)) return '<br>Your syllables work too: some people say it in ' + sw.length + ' beats.';
    return '';
  }
  // a tap or a swipe on the stage, read for the mark that's picked
  const span = (a, b, list) => list.filter(([p, q]) => !(q < a || p > b));
  function act(t, x0, x1, tap) {
    const n = G.x.length, near = v => G.x.reduce((k, c, i) => Math.abs(c - v) < Math.abs(G.x[k] - v) ? i : k, 0);
    const gap = v => G.gaps.reduce((k, c, i) => Math.abs(c - v) < Math.abs(G.gaps[k - 1] - v) ? i + 1 : k, 1);
    const lo = Math.min(x0, x1), hi = Math.max(x0, x1), pad = 14;
    let a = G.x.findIndex(c => c >= lo - pad), b = n - 1 - [...G.x].reverse().findIndex(c => c <= hi + pad);
    if (tap || a < 0 || b < a || a >= n) a = b = near(tap ? x0 : (x0 + x1) / 2);
    const m = JSON.parse(JSON.stringify(Y));
    if (t === 'red' || t === 'green') {        // a tap toggles one letter; a swipe colours the run, or clears it if it's all coloured
      const o = t === 'red' ? 'green' : 'red', run = []; for (let i = a; i <= b; i++) run.push(i);
      const all = run.every(i => m[t].includes(i));
      m[t] = all ? m[t].filter(i => !run.includes(i)) : [...new Set(m[t].concat(run))]; m[o] = m[o].filter(i => !run.includes(i)); return m;
    }
    if (t === 'schwa' || t === 'says') {       // one over each unit: a tap takes off what's there, or puts one on
      const hit = (m.schwa.concat(m.says)).filter(([p, q]) => !(q < a || p > b));
      m.schwa = m.schwa.filter(r => !hit.includes(r)); m.says = m.says.filter(r => !hit.includes(r));
      if (hit.length && tap) return m;
      m[t].push(t === 'says' ? [a, b, sound] : [a, b]);
      for (let i = a; i <= b; i++) { m.breve = m.breve.filter(v => v !== i); if (t === 'schwa') m.macron = m.macron.filter(v => v !== i); }
      return m;
    }
    if (t === 'cone') { const i = near(x0); m.cone.includes(i) ? m.cone = m.cone.filter(v => v !== i) : m.cone.push(i); return m; }
    if (t === 'vault') {           // from the letter the swipe starts on to the one it ends on; a tap takes off a vault there
      const s = near(x0), r = near(x1);
      if (tap || s === r) { const keep = m.vault.filter(([p, q]) => p !== s && q !== s); if (keep.length === m.vault.length) return null; m.vault = keep; return m; }
      m.vault = m.vault.filter(([p]) => p !== s); m.vault.push([s, r]); return m;
    }
    if (t === 'nudge') {           // from the e, i or y the swipe starts on to the c or g it ends on; a tap takes off a nudge there
      const s = near(x0), r = near(x1);
      if (tap || s === r) { const keep = m.nudge.filter(([p, q]) => p !== s && q !== s); if (keep.length === m.nudge.length) return null; m.nudge = keep; return m; }
      m.nudge = m.nudge.filter(([p]) => p !== s); m.nudge.push([s, r]); return m;
    }
    if (t === 'box') {
      const hit = span(a, b, m.box);
      if (tap) { if (hit.length) m.box = m.box.filter(r => !hit.includes(r)); else m.box.push([a, a]); }
      else { m.box = m.box.filter(r => !hit.includes(r)); m.box.push([a, b]); }
      m.box.sort((p, q) => p[0] - q[0]); return m;
    }
    if (t === 'seam') { if (n < 2) return null; const k = gap(tap ? x0 : (x0 + x1) / 2), i = m.seam.indexOf(k); i < 0 ? m.seam.push(k) : m.seam.splice(i, 1); }
    else if (t === 'breve' || t === 'macron') { const o = t === 'breve' ? 'macron' : 'breve', i = near(x0);
      m[o] = m[o].filter(v => v !== i); m[t].includes(i) ? m[t] = m[t].filter(v => v !== i) : m[t].push(i);
      m.schwa = m.schwa.filter(([p, q]) => i < p || i > q); if (t === 'breve') m.says = m.says.filter(([p, q]) => i < p || i > q); }
    else {
      const hit = span(a, b, m[t]);
      if (tap) { if (hit.length) m[t] = m[t].filter(r => !hit.includes(r)); else if (t !== 'bond') m[t].push([a, a]); }
      else { if (t === 'bond' && a === b) return null; m[t] = m[t].filter(r => !hit.includes(r)); m[t].push([a, b]); }
      m[t].sort((p, q) => p[0] - q[0]);
    }
    return m;
  }
  let px = null, py = null, pid = null;
  const toSvg = e => { const svg = svgOf(), pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY; return pt.matrixTransform(svg.getScreenCTM().inverse()); };
  stage.addEventListener('pointerdown', e => { if (mode !== 'try' || !G || isText() || !svgOf()) return; e.preventDefault();
    const p = toSvg(e); px = p.x; py = p.y; pid = e.pointerId; try { stage.setPointerCapture(pid); } catch (err) {} });
  stage.addEventListener('pointermove', e => { if (px === null || e.pointerId !== pid) return; const p = toSvg(e);
    if (Math.abs(p.x - px) < 10) { svgOf().querySelector('g.ghost').innerHTML = ''; return; }
    const m = act(tool, px, p.x, false); if (!m) return;
    // the swipe so far, faint: just the new mark, or for a vault or a box the jobs as they'd stand, so a block shows
    const jobs = tool === 'vault' || tool === 'box', same = (k, r) => Y[k].some(q => JSON.stringify(q) === JSON.stringify(r));
    const g = Object.fromEntries(MARKS.map(k => [k, jobs ? (['vault', 'box', 'cone'].includes(k) ? m[k] : []) : k === tool ? m[k].filter(r => !same(k, r)) : []]));
    ink(svgOf().querySelector('g.ghost'), g, true); });
  const lift = e => { if (px === null || e.pointerId !== pid) return; const p = toSvg(e), tap = Math.abs(p.x - px) < 10 && Math.abs(p.y - py) < 30;
    const m = e.type === 'pointerup' ? act(tool, px, p.x, tap) : null; px = null; svgOf().querySelector('g.ghost').innerHTML = '';
    if (m) { undo.push(JSON.stringify(Y)); Y = m; tryDraw(); } };
  stage.addEventListener('pointerup', lift); stage.addEventListener('pointercancel', lift);
  toolBoxes.forEach(box => box.addEventListener('click', e => { const b = e.target.closest('[data-tool]'); if (!b) return; tool = b.dataset.tool;
    root.querySelectorAll('[data-tool]').forEach(x => x.setAttribute('aria-pressed', String(x === b))); tryDraw(); }));
  showB.addEventListener('click', () => { showing = !showing; tryDraw();       // ours sits just under the button, above the word: bring it into view
    if (showing) (isText() ? textBox : oursRow).scrollIntoView({behavior: 'smooth', block: 'nearest'}); });
  say.addEventListener('click', e => { const b = e.target.closest('[data-sound]'); if (!b) return; sound = b.dataset.sound;
    say.querySelectorAll('[data-sound]').forEach(x => x.setAttribute('aria-pressed', String(x === b))); });
  $('.try-undo').addEventListener('click', () => { if (undo.length) { Y = JSON.parse(undo.pop()); tryDraw(); } });
  $('.try-clear').addEventListener('click', () => { if (!Y) return; undo.push(JSON.stringify(Y));
    if (isText()) Y[tool] = ''; else MARKS.forEach(k => { Y[k] = []; }); showing = false; tryDraw(); });
  // swipe left for the next move, right to go back, as a page turns
  // the first few pixels decide the direction: sideways locks the page so it can't scroll, up or down scrolls as usual
  let sx = null, sy = null, lx = null, swiped = false, axis = null;
  stage.addEventListener('touchstart', e => { if (mode === 'try' || e.touches.length > 1) { sx = null; return; } const t = e.touches[0]; sx = lx = t.clientX; sy = t.clientY; swiped = false; axis = null; }, {passive: true});
  stage.addEventListener('touchmove', e => { if (sx === null) return; if (e.touches.length > 1) { sx = null; axis = null; return; }
    const t = e.touches[0], dx = t.clientX - sx, dy = t.clientY - sy; lx = t.clientX;
    if (!axis && Math.max(Math.abs(dx), Math.abs(dy)) > 8) axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
    if (axis === 'x' && e.cancelable) e.preventDefault(); }, {passive: false});
  const endSwipe = e => { if (sx === null) return; const t = e.changedTouches[0], dx = (t ? t.clientX : lx) - sx; sx = null;
    if (axis === 'x' && Math.abs(dx) > 40) { swiped = true; go(dx < 0 ? 1 : -1); } axis = null; };
  stage.addEventListener('touchend', endSwipe);
  stage.addEventListener('touchcancel', () => { sx = null; axis = null; });
  $('.walk-next').addEventListener('click', () => go(1));
  $('.walk-back').addEventListener('click', () => go(-1));
  $('.walk-all').addEventListener('click', () => { step = steps.length - 1; apply(); });
  const start = () => fetch('walk/index.json').then(r => r.json()).then(j => {
    index = j;
    show((root.dataset.url !== 'off' && params.get('w')) || root.dataset.default);
  });
  // on the home page the walk waits until it scrolls into view
  if (root.dataset.lazy === '1' && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); start(); } }, {rootMargin: '200px'});
    io.observe(root);
  } else start();
})();</script>"""
