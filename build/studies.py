"""Word studies (20 November 2026): presentations for learners, one family or one idea each, built a piece at a time.

The slides speak to the learner. Teachers' notes sit in a strip along the bottom of each slide, shown with N or the
Notes button: word sums, the history, sources. The shelf is studies.html, beside Explorations under Words.

A study names the words, root page and spelling list it covers (STUDIES), and the build links it from each of them: the
word walk (walk.py), the root page (roots.py), the spelling list (lists.py) and the Presentations page (sessions.py).
A new study only has to be added here to be linked everywhere it belongs.

The deck engine is the one the teachers' decks use (ytoi.py): a 1600 by 900 stage scaled to the screen, pieces that come
in a click at a time (data-s), and keys, taps, swipes and full screen. Words with checked marks on the site are drawn;
everyday examples without them are set in type.
"""
import html, re
import legomorphic_words as LW

STUDIES = [{
    "slug": "hope",
    "title": "Hop, hope",
    "sub": "the e at the end",
    "root": "step 9", "root_page": "steps/09.html", "list": "steps/09.html",
    "words": ["hop", "hope", "hopping", "hoping", "not", "note", "dim", "dime", "cub", "cube", "mad", "made", "them", "theme", "these", "type", "make", "like",
              "time", "home", "name"],
    "blurb": "An e at the end changes the vowel: <i>hop</i>, <i>hope</i>; <i>not</i>, <i>note</i>. Learners see the e reach "
             "back to the vowel, and learn to look to the end of a word before they say it. They find out the e was once said. "
             "Then they meet e&rsquo;s that do other jobs, in <i>have</i>, <i>lace</i> and <i>blue</i>, and add -ing to "
             "<i>hop</i> and <i>hope</i>.",
}, {
    "slug": "spek",
    "title": "A special species",
    "sub": "one old word for a look and a kind",
    "root": "*spek-", "root_page": "roots/spek.html", "list": "lists/family-spek.html",
    "words": ["special", "species", "specific", "specimen", "inspect", "respect", "expect", "prospect", "spectacle", "spectator",
              "telescope", "microscope", "spy", "spice", "social", "official", "musician", "delicious", "precious", "ancient"],
    "blurb": "<i>Species</i> and <i>special</i> are one old word for a look and a kind. Learners find spec in a set of words, "
             "then hear the <i>ci</i> of <i>special</i> against the <i>ci</i> of <i>specific</i>. They learn to ask the base "
             "whether to write c or t. Then come <i>inspect</i> and <i>expect</i>, where the x takes up an s, and "
             "<i>telescope</i>, <i>spy</i> and <i>spice</i>.",
}, {
    "slug": "per",
    "title": "Try it out",
    "sub": "experiment and experience",
    "root": "*per-", "root_page": "roots/per.html", "list": "lists/family-per.html",
    "words": ["experiment", "experience", "experimental", "experimentation", "experimenter", "experienced", "inexperienced",
              "experiential"],
    "blurb": "Two long words built from the same parts: <i>ex-</i> (out), <i>per</i> (try), and <i>-ment</i> or <i>-ence</i>. "
             "Read from the end, the parts give the meaning: an experiment is a trying-out. Then a test: is -ment just -ent with "
             "an m? Then the words built on the pair: <i>experimental</i>, <i>experimentation</i>, <i>inexperienced</i>, "
             "<i>experiential</i>. The beat moves and the vowels change; the spelling of each part stays the same.",
}, {
    "slug": "education",
    "title": "From duct to education",
    "sub": "duct, duce, and the words built on them",
    "root": "*deuk-", "root_page": "roots/deuk.html", "list": "lists/family-deuk.html",
    "words": ["duct", "produce", "product", "production", "reduce", "reduction", "conduct", "educate", "education",
              "educational", "educator", "miseducation", "introduce", "introduction", "aqueduct"],
    "blurb": "A duct leads air along, and duce and duct appear in the same families: <i>produce</i>, <i>product</i>. Then <i>ex-</i> becomes "
             "<i>e-</i>, and <i>education</i> is built a part at a time. The e of <i>-ate</i> drops out, and the i of <i>-ion</i> "
             "makes the a long. The study ends with <i>educational</i>, <i>miseducation</i> and where the stress falls.",
}, {
    "slug": "leg",
    "title": "Gather, read, say",
    "sub": "from *leg- to legomorphics",
    "root": "*leg-", "root_page": "roots/leg.html", "list": "lists/family-leg.html",
    "words": ["collect", "collection", "select", "selection", "elect", "election", "lecture", "lesson", "legend", "legendary",
              "legible", "illegible", "lexicon", "lexical", "logic", "logical", "dialogue", "prologue", "catalogue", "dialect",
              "intellect", "intelligent", "eligible", "neglect", "recollect", "legomorphic", "legomorphics", "prolegomenon"],
    "blurb": "One old word for <i>gather</i>, and three meanings: choose (<i>collect</i>, <i>select</i>), read in "
             "Latin (<i>lecture</i>, <i>legend</i>), and say in Greek (<i>lexicon</i>, <i>logic</i>). A lesson "
             "was first a reading. A legend on a map is the key you read. The study builds the notation&rsquo;s own name, "
             "and ends with a look-alike: LEGO, from Danish.",
}, {
    "slug": "sign",
    "title": "The g in sign",
    "sub": "sign, signal, signature, design, and the family",
    "root": "sign", "root_page": "roots/sign.html", "list": "lists/family-sign.html",
    "words": ["sign", "signs", "signing", "signal", "signature", "signatory", "signet", "signify", "significant", "significance",
              "design", "designer", "designate", "designation", "assign", "assignment", "resign", "resignation", "consign",
              "insignia", "seal", "sigil"],
    "blurb": "The question: why is there a g in <i>sign</i> when you can&rsquo;t hear it? <i>Signal</i>, <i>signature</i> "
             "and <i>signify</i> sound it, and the spelling keeps the same part in all of them. Then: how the silent g makes the i "
             "long, <i>design</i> as marking out, and the sign matrix. Last, <i>seal</i>: a sign that lost its g.",
}, {
    "slug": "protect",
    "title": "Protect, part by part",
    "sub": "tect and every affix built on it",
    "root": "*(s)teg-", "root_page": "roots/steg.html", "list": "lists/family-steg.html",
    "words": ["protect", "protects", "protected", "protecting", "protection", "protective", "protectively", "protectiveness",
              "protector", "unprotected", "overprotective", "detect", "detective", "detection", "detector", "undetected"],
    "blurb": "<i>Protect</i> is pro + tect: covered in front. Learners sort the family, build it a part at a time, and watch each "
             "word turn into the next. On the way they meet g becoming c before t (<i>tegere</i>, <i>tectus</i>), the three sounds of <i>-ed</i>, and the "
             "t that spells sh in <i>protection</i>. Then the e on <i>-ive</i>, a beat that stays on tect, <i>detect</i>, and "
             "the tect matrix.",
}, {
    "slug": "form",
    "title": "Form, inform, information",
    "sub": "a shape, and the words built on it",
    "root": "form", "root_page": "roots/form.html", "list": "lists/family-form.html",
    "words": ["form", "inform", "information", "formal", "informal", "formality", "formation", "transform", "uniform", "reform",
              "informative", "misinformation"],
    "blurb": "<i>Inform</i> is in + form: to put a shape into a mind. Learners build <i>information</i>, then ask where "
             "<i>informate</i> went: <i>education</i> has <i>educate</i> inside it, and <i>information</i> has nothing "
             "between form and -ation. Then the beat moves, two prefixes share the spelling in-, and the same parts turn up "
             "in Ukrainian: &#1110;&#1085;&#1092;&#1086;&#1088;&#1084;&#1072;&#1094;&#1110;&#1103;.",
}, {
    "slug": "voice",
    "title": "Voiced and unvoiced",
    "sub": "consonants that come in pairs",
    "root": "sounds", "root_page": "teams.html", "list": "teams.html",
    "words": ["cats", "dogs", "dishes", "jumped", "rained", "wanted"],
    "blurb": "Learners feel the difference at the throat: f is unvoiced, v is voiced, and the mouth is the same for both. "
             "They meet eight consonant pairs and the sounds with no pair. Then they find the pattern in plural s and past "
             "-ed: each ending takes the voicing of the sound before it.",
}, {
    "slug": "one",
    "title": "One",
    "sub": "a word you can&rsquo;t sound out, and its family",
    "root": "*oi-no-", "root_page": "roots/oino.html", "list": "roots/oino.html",
    "words": ["one", "once", "only", "alone", "lone", "lonely", "atone", "none", "an", "any", "anyone", "someone",
              "union", "uniform", "unicorn", "inch", "ounce"],
    "blurb": "<i>One</i> starts with a w sound and has no w. Learners find <i>one</i> inside <i>alone</i>, <i>lone</i> and "
             "<i>only</i>, where the o still spells its name, and hear how <i>one</i> used to sound. Then the family, "
             "as Watkins (2011) lists it: <i>once</i>, <i>none</i>, <i>an</i>, <i>any</i>, Latin <i>uni</i> in <i>uniform</i> "
             "and <i>unicorn</i>, and <i>inch</i> and <i>ounce</i>.",
}, {
    "slug": "music",
    "title": "Music and magic",
    "sub": "two words with -ic, and the people who make them",
    "root": "*men-", "root_page": "roots/men.html", "list": "roots/men.html",
    "words": ["music", "musical", "musically", "musician", "museum", "mosaic", "magic", "magical", "magically", "magician"],
    "blurb": "The Greeks told of nine sisters, the Muses, who looked after song, poems and the other arts. <i>Music</i> is "
             "mus + ic, an art of the Muses, and a <i>museum</i> was a place of theirs (Merriam-Webster). <i>Magic</i> is "
             "mag + ic, the art of a <i>magos</i>, a Persian priest (Merriam-Webster). The two words are not family. They "
             "are built the same way, and -ian turns each into a person: <i>musician</i>, <i>magician</i>.",
}, {
    "slug": "fv",
    "title": "Knife, knives",
    "sub": "why some f words change to v",
    "root": "f and v", "root_page": "fv.html", "list": "fv.html",
    "words": ["knife", "knives", "leaf", "leaves", "wolf", "wolves", "half", "halves", "halve", "shelf", "shelves", "shelve",
              "calf", "calves", "loaf", "loaves", "wife", "wives", "life", "lives", "elf", "elves", "self", "selves", "thief",
              "thieves", "safe", "save", "belief", "believe", "proof", "prove", "bath", "bathe"],
    "blurb": "A few old words change f to v in the plural or as a verb: <i>knife, knives</i>; <i>half, halve</i>. Learners "
             "sort which words do it and find out why v has an e after it. They learn where the change came from: Old "
             "English said f as v between voiced sounds (Scragg, pp. 13&ndash;14). Then <i>safe</i> and <i>save</i> from French, and th and s doing the same thing.",
}, {
    "slug": "phonesthemes",
    "title": "Glow, gleam, glitter",
    "sub": "sounds shared by words with related meanings",
    "root": "phonesthemes", "root_page": "lists/phonesthemes.html", "list": "lists/phonesthemes.html",
    "words": ["glow", "gleam", "glitter", "glimmer", "glint", "glisten", "sniff", "snout", "sneeze", "snore", "slide", "slip",
              "slither", "swing", "swirl", "twist", "twirl", "twin", "twelve", "growl", "howl", "scowl", "bash", "crash", "smash",
              "bump", "lump", "clump"],
    "blurb": "Why do <i>glow</i>, <i>gleam</i> and <i>glitter</i> all start with gl-, and <i>sniff</i>, <i>snout</i> and "
             "<i>sneeze</i> with sn-? Learners sort words before anything is explained. They take gl- away to see that it "
             "means nothing alone, and find the words that don&rsquo;t fit. Then they learn that many gl- and tw- words share "
             "an old root. Then they sort again and make up words of their own.",
}]


def for_word(w):
    return [s for s in STUDIES if w in s["words"]]


def for_page(path):
    """The studies that cover a root page or a spelling list, by its path from the site's root."""
    return [s for s in STUDIES if path in (s["root_page"], s["list"])]


def link(s, up=0):
    return f'{"../" * up}studies/{s["slug"]}.html'


# ------------------------------------------------------------------ the deck engine
LAYER_STEP = {"5": 1, "4": 1, "1": 2, "2": 2, "6": 3, "3": 4, "7": 5, "8": 5, "9": 6}


def word(w, h, steps=None, label=None):
    """A marked word as an svg, h pixels tall; set in type if the site has no checked marks for it."""
    if w not in LW.W:
        return f'<span class="tw" style="font-size:{h * 0.44:.0f}px;padding-bottom:{h * 0.3:.0f}px">{html.escape(w)}</span>'   # sized to sit level with a marked word
    g, wd, H = LW.svg_word(w, 100.0, 0.0, cls=steps is not None)
    if steps is not None:
        g = re.sub(r'<rect class="wt"[^>]*/>', "", g)
        g = re.sub(r'class="(nz(\d)[^"]*)"', lambda m: f'class="{m.group(1)}" data-s="{steps + LAYER_STEP[m.group(2)] - 1}"', g)
    return (f'<svg class="mw" viewBox="0 0 {wd:.0f} {H:.0f}" style="height:{h}px" role="img" '
            f'aria-label="{html.escape(label or w + ", marked")}">{g}</svg>')


def i(s): return f"<i>{s}</i>"


class Deck:
    def __init__(self): self.slides = []

    def slide(self, label, body, note="", cls="", steps=0):
        n = f'<aside class="tnote" aria-label="Teacher&rsquo;s note">{note}</aside>' if note else ""
        self.slides.append(f'<section class="slide {cls}" aria-label="{html.escape(label)}"' + (f' data-max="{steps}"' if steps else "")
                           + f">\n{body}\n{n}\n</section>")


def drop(p):
    """at(e) shows its e until the parts close up, then the e drops out."""
    return re.sub(r"\((\w+)\)", r'<span class="xx">\1</span>', p)


def join(parts, meanings, word_svg, start, read_end=None):
    """Parts that join into a word: the parts (with plus signs), then what each means, then they close up, then the
    marked word, then (if given) the meaning read from the end. Uses start, start+1, ... start+3 of the slide's clicks."""
    tiles = '<span class="plus">+</span>'.join(
        f'<span class="pc"><b>{drop(p)}</b><em data-s="{start}">{m}</em></span>' for p, m in zip(parts, meanings))
    out = (f'<i class="trig" data-s="{start + 1}"></i><div class="pieces">{tiles}</div>'
           f'<div class="joined" data-s="{start + 2}">{word_svg}</div>')
    if read_end:
        out += f'<p class="q end" data-s="{start + 3}">{read_end}</p>'
    return out



def grow(words, caps, h, start):
    """One word turns into the next in place (24 November 2026). Each click fades in the next word, drawn at the same
    scale and from the same left edge, so the letters the words share stay still and only the new part and its marks
    change. caps: a line under each word. Uses start, start+1, ... for words 2, 3, ..."""
    drawn = [LW.svg_word(w, 100.0, 0.0, cls=False) for w in words]
    W, H = max(d[1] for d in drawn), max(d[2] for d in drawn)
    ds = lambda k: f' data-s="{start + k - 1}"' if k else ""
    svgs = "".join(f'<svg class="mw gw"{ds(k)} viewBox="0 0 {W:.0f} {H:.0f}" style="height:{h}px" role="img" '
                   f'aria-label="{html.escape(w)}, marked">{g}</svg>' for k, (w, (g, _, _)) in enumerate(zip(words, drawn)))
    lines = "".join(f'<span class="gc"{ds(k)}>{c}</span>' for k, c in enumerate(caps))
    return f'<div class="grow">{svgs}</div><div class="grow gcaps">{lines}</div>'


FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..600;1,9..144,400..600&family=Lexend:wght@300;400;500;600&display=swap" rel="stylesheet">
"""

CSS = """
:root{--paper:#ede5d3;--panel:#f4eddd;--line:#dacdb5;--ink:#2b2b2b;--soft:#6b6256;--subject:#3a7d44;--verb:#b5402f;--modal:#3f6488;
  --serif:"Fraunces",Georgia,serif;--sans:"Lexend",system-ui,sans-serif;}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--paper:#1d1b18;--panel:#26231f;--line:#3b362f;--ink:#ece5d8;--soft:#a89e8f;--subject:#7dbb87;--verb:#e2836e;--modal:#95b6db;}}
:root[data-theme="dark"]{--paper:#1d1b18;--panel:#26231f;--line:#3b362f;--ink:#ece5d8;--soft:#a89e8f;--subject:#7dbb87;--verb:#e2836e;--modal:#95b6db;}
*,*::before,*::after{box-sizing:border-box}
html,body{height:100%;margin:0}
body{background:var(--paper);color:var(--ink);font-family:var(--sans);overflow:hidden;-webkit-font-smoothing:antialiased}
#viewport{position:relative;width:100%;height:100%;overflow:hidden}
#stage{position:absolute;top:0;left:0;width:1600px;height:900px;transform-origin:0 0;background:var(--paper)}
.slide{position:absolute;inset:0;padding:84px 132px 110px;display:flex;flex-direction:column;visibility:hidden}
.slide.on{visibility:visible}
.slide.mid{justify-content:center}
.num{position:absolute;left:132px;bottom:34px;font-size:20px;color:var(--soft);font-variant-numeric:tabular-nums}
.progress{position:absolute;left:0;bottom:0;height:4px;background:var(--soft);opacity:.28;transition:width .35s ease}
.kicker{font-size:24px;letter-spacing:.08em;text-transform:uppercase;color:var(--soft);margin:0 0 18px}
.display{font-family:var(--serif);font-weight:600;font-size:132px;line-height:1;letter-spacing:-.018em;margin:0}
.subtitle{font-family:var(--serif);font-style:italic;font-size:48px;margin:18px 0 0}
.head{font-family:var(--serif);font-weight:500;font-size:68px;line-height:1.1;letter-spacing:-.012em;margin:0 0 34px}
.head i,.q i,.lede i{font-family:var(--serif);font-style:italic}
.lede{font-size:38px;line-height:1.35;color:var(--soft);margin:22px 0 0;max-width:1250px}
.q{font-family:var(--serif);font-style:italic;font-size:52px;line-height:1.2;margin:34px 0 0;max-width:1300px}
.q.end{font-size:46px;margin-top:30px;padding-top:24px;border-top:1.5px solid var(--line);font-style:normal}
.q b{color:var(--verb);font-weight:600}
.r{color:var(--verb)}
.pair{display:flex;align-items:flex-end;gap:60px;margin-top:56px;flex-wrap:wrap}
.stack{display:grid;gap:26px;margin:6px 0 0}
.mw{display:block;width:auto;max-width:100%}
.tw{font-family:var(--sans);line-height:1;display:block}
.typed{font-size:96px;line-height:1.1;letter-spacing:.01em;margin:0}
.same{color:var(--modal)}
.diff{color:var(--verb);text-decoration:underline;text-decoration-thickness:6px;text-underline-offset:14px}
.felt{display:grid;grid-template-columns:repeat(2,1fr);gap:26px 70px;margin:4px 0 0}
.felt > div{display:flex;align-items:baseline;gap:22px;border-bottom:1.5px solid var(--line);padding-bottom:16px}
.felt .w{font-size:64px;line-height:1}
.felt .w b{color:var(--verb);font-weight:500}
.felt .g{font-family:var(--serif);font-style:italic;font-size:36px;color:var(--soft)}
.fam{display:grid;grid-template-columns:repeat(2,1fr);gap:26px 70px}
.wrow{display:flex;flex-wrap:wrap;gap:18px 44px;align-items:flex-end;margin-top:20px}
.wrow.dim{opacity:.5}
.wrow .aside{font-family:var(--serif);font-style:italic;font-size:34px;color:var(--soft);margin:0 0 12px}
.wrow .aside.old{font-family:var(--sans);font-style:normal;font-size:64px;color:var(--ink);margin:0 0 4px}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:40px 80px;margin-top:10px}
.cols2 .lede{margin-top:0}
.sorted{display:grid;gap:8px;margin-top:6px}
.sorted > div{display:flex;align-items:flex-end;gap:30px}
.sorted > div > b{font-size:40px;min-width:120px;color:var(--verb)}
.sorted .wrow{margin-top:0}
.fam > div{display:flex;align-items:flex-end;gap:28px}
.fam .g{font-family:var(--serif);font-style:italic;font-size:34px;color:var(--soft);padding-bottom:12px}
.ishas{display:grid;grid-template-columns:1fr 1fr;gap:10px 80px;margin-top:4px}
.ishas h3{margin:0 0 8px;font-family:var(--sans);font-weight:400;font-size:28px;color:var(--soft);border-bottom:1.5px solid var(--line);padding-bottom:10px}
.ishas h3 b{color:var(--verb);font-weight:500}
.ishas p{margin:0;font-size:50px;line-height:1.25}
.ishas p b{color:var(--verb);font-weight:inherit}
.ishas.tight p{font-size:38px;line-height:1.15}
.tri{grid-template-columns:repeat(3,1fr);gap:10px 50px}
.tri p{font-size:46px}
.ladder{grid-template-columns:1fr;gap:22px}
.edgrid{gap:4px 50px}
/* the cognate on a slide (25 November 2026) */
.cog-slide .cog{display:grid;gap:12px;margin:0 0 14px}
.cog-slide .cog-row{display:grid;grid-template-columns:240px repeat(4,auto) 1fr;align-items:center;gap:0 14px;justify-content:start}
.cog-slide .cog-lab{font-size:30px;color:var(--soft)}
.cog-slide .cg{display:inline-block;text-align:center;font-size:62px;line-height:1.1;padding:4px 20px;border:3px solid var(--kc);border-radius:14px;color:var(--kc)}
.cog-slide .cg-pre{--kc:var(--modal)} .cog-slide .cg-base{--kc:var(--ink)} .cog-slide .cg-suf{--kc:var(--verb)} .cog-slide .cg-end{--kc:var(--soft);border-style:dashed}
.cog-slide .cg-none{border-color:transparent}
.cog-slide .cog-say{font-size:30px;color:var(--soft);padding-left:18px}
.cog-slide .cog-say i{display:block;font-size:26px}
.cog-slide .cog-g{font-size:24px;color:var(--soft);text-align:center;line-height:1.2;max-width:9em}
.edgrid > div{min-height:96px}
/* one word turning into the next (grow): stacked in one cell; a later word fading in fades the earlier ones out */
.ovr{display:none}   /* weak and borrowed sounds stay hidden in the decks too, while they are checked (23 November 2026) */
.grow{display:grid;justify-items:start;margin-top:6px}
.grow > *{grid-area:1/1;transition:opacity .5s ease}
.grow > .gw:has(~ .in),.grow > .gc:has(~ .in){opacity:0}
.gcaps{margin-top:18px}
.gcaps .gc{font-family:var(--serif);font-style:italic;font-size:42px;color:var(--soft)}
.gcaps .gc b{font-style:normal;color:var(--verb);font-weight:500}
.cloud{display:flex;flex-wrap:wrap;gap:26px 56px;font-size:60px;line-height:1.1;max-width:1300px;margin-top:6px}
.cloud span:nth-child(3n+2){transform:translateY(18px)}
.duo{display:flex;gap:120px;align-items:flex-end;margin-top:40px}
.duo figure{margin:0;display:grid;justify-items:start;gap:14px}
.duo figcaption{font-family:var(--serif);font-style:italic;font-size:38px;color:var(--soft)}
.matrix{display:flex;align-items:center;gap:0;margin:10px 0 0;font-family:var(--sans)}
.matrix .mbox{border:3px solid var(--ink);padding:12px 26px;display:grid;gap:0;font-size:31px;line-height:1.12;background:var(--panel)}
.matrix .mbase{font-size:80px;line-height:1;font-family:var(--serif);color:var(--verb);padding:20px 40px;border-width:4px;margin:0 -3px}
.matrix .mcols{display:flex;border:3px solid var(--ink);background:var(--panel)}
.matrix .mcols .mbox{border:0;border-left:3px solid var(--line)}
.matrix .mcols .mbox:first-child{border-left:0}
.paths{display:flex;gap:40px;flex-wrap:wrap;margin-top:18px;font-size:30px;color:var(--soft)}
.paths b{color:var(--ink);font-weight:500}
.fork{display:grid;grid-template-columns:1fr 1fr;gap:0 90px;margin:0 60px}
.fork .top{grid-column:1/-1;text-align:center;padding-bottom:14px;margin-bottom:16px;border-bottom:4px solid var(--line)}
.fork .lw{font-family:var(--serif);font-size:84px;line-height:1}
.fork .lw b{color:var(--verb);font-weight:inherit}
.fork .g{display:block;font-family:var(--serif);font-style:italic;font-size:34px;color:var(--soft);margin-top:4px}
.fork .g b{font-style:normal;color:var(--verb);font-weight:inherit}
.fork h3{font-family:var(--serif);font-weight:500;font-size:40px;margin:0 0 8px}
.fork h3 small{font-family:var(--serif);font-size:36px;color:var(--soft);font-weight:400;margin-left:14px}
.fork p{font-family:var(--serif);font-size:44px;line-height:1.05;margin:0 0 12px;padding-left:34px;position:relative}
.fork p::before{content:"↓";position:absolute;left:0;top:2px;font-size:30px;color:var(--soft)}
.fork p small{display:block;font-family:var(--sans);font-size:23px;color:var(--soft);margin-top:4px}
.roads3{display:grid;grid-template-columns:repeat(3,1fr);gap:0 46px;margin-top:4px}
.roads3 > div{border-top:4px solid var(--line);padding-top:16px;display:grid;gap:12px;align-content:start}
.roads3 h3{font-family:var(--serif);font-weight:500;font-size:46px;margin:0 0 4px}
.roads3 h3 small{display:block;font-family:var(--sans);font-size:22px;color:var(--soft);font-weight:400;margin-top:4px}
.roads3 .tw2{font-size:44px;line-height:1.1}
.roads3 .tw2 b{color:var(--verb);font-weight:500}
.chain{display:grid;gap:22px;margin-top:6px}
.chain p{margin:0;font-size:72px;line-height:1}
.chain p small{font-family:var(--serif);font-style:italic;font-size:36px;color:var(--soft);margin-left:24px}
.fam6{display:grid;grid-template-columns:repeat(3,1fr);gap:34px 50px;align-items:end;margin-top:10px}
.syl{display:flex;gap:16px;font-size:96px;line-height:1.1;margin:0 0 10px}
.syl span{color:var(--soft)}
.syl .hit{color:var(--verb);font-weight:500}
.syl .dot{color:var(--line)}
.blanks{list-style:none;margin:0;padding:0;display:grid;gap:34px;font-size:52px}
.blanks .gap{display:inline-block;min-width:330px;border-bottom:3px solid var(--soft);text-align:center;margin:0 10px}
.blanks .ans{font-family:var(--serif);font-style:italic;color:var(--verb)}
/* parts joining: the tiles, what each means, then they close up, then the word */
.pieces{display:flex;align-items:flex-start;gap:26px;padding-bottom:72px;transition:gap .6s ease}
.pc{position:relative;display:block}
.pc b{display:inline-block;font-weight:500;font-size:110px;line-height:1;padding:10px 26px 18px;border:2px solid var(--line);border-radius:22px;background:var(--panel);transition:border-color .6s ease,background .6s ease,padding .6s ease,border-radius .6s ease}
.pc em{position:absolute;top:calc(100% + 16px);left:-240px;right:-240px;text-align:center;white-space:nowrap;font-family:var(--serif);font-size:36px;color:var(--soft)}
.trig.in ~ .pieces .pc em{opacity:0}   /* the parts have joined: their meanings come back in the line read from the end */
.plus{font-size:80px;line-height:1;color:var(--soft);padding-top:20px;max-width:80px;overflow:hidden;transition:max-width .6s ease,opacity .4s ease}
.trig{display:none}
.trig.in ~ .pieces{gap:0}
.trig.in ~ .pieces .plus{max-width:0;opacity:0}
.xx{display:inline-block;max-width:1.2em;overflow:hidden;vertical-align:bottom;color:var(--verb);transition:max-width .7s ease .2s,opacity .5s ease .2s}
.trig.in ~ .pieces .xx{max-width:0;opacity:0}
.trig.in ~ .pieces .pc b{border-color:transparent;background:transparent;padding-left:0;padding-right:0}
.joined{margin-top:26px}
/* the teacher's notes: a strip along the bottom, hidden until N or the Notes button */
.tnote{position:absolute;left:132px;right:132px;bottom:76px;font-size:22px;line-height:1.45;color:var(--soft);border-top:1.5px solid var(--line);padding-top:14px;display:none}
.tnote i{font-family:var(--serif)}
.tnote a{color:var(--modal)}
body.notes .tnote{display:block}
body.notes .slide{padding-bottom:230px}
/* builds: a click brings the next part in */
[data-s]{opacity:0;transition:opacity .45s ease,transform .45s ease;transform:translateY(10px)}
[data-s].in{opacity:1;transform:none}
.trig[data-s]{opacity:1;transform:none}
svg [data-s]{transform:none}
@media (prefers-reduced-motion: reduce){[data-s],.pieces,.plus,.pc b{transition:none}}
#controls{position:fixed;right:18px;bottom:16px;display:flex;gap:8px;opacity:0;transition:opacity .3s ease}
body.awake #controls,#controls:focus-within{opacity:1}
#controls a,#controls button{font:inherit;font-size:22px;min-width:44px;height:44px;padding:0 10px;display:grid;place-items:center;border:1px solid var(--line);border-radius:999px;background:var(--panel);color:var(--ink);text-decoration:none;cursor:pointer}
#controls #notes{font-size:17px}
#controls button[aria-pressed="true"]{background:var(--ink);color:var(--paper)}
#controls a:focus-visible,#controls button:focus-visible{outline:3px solid var(--modal);outline-offset:3px}
"""

JS = """<script>
(function(){
  var vp = document.getElementById("viewport"), stage = document.getElementById("stage");
  var slides = [].slice.call(document.querySelectorAll(".slide")), N = slides.length, cur = 0, KEY = "study:" + document.body.dataset.slug;
  var num = document.getElementById("num"), prog = document.getElementById("progress"), nb = document.getElementById("notes");
  function fit(){ var s = Math.min(vp.clientWidth / 1600, vp.clientHeight / 900);
    stage.style.transform = "translate(" + (vp.clientWidth - 1600 * s) / 2 + "px," + (vp.clientHeight - 900 * s) / 2 + "px) scale(" + s + ")"; }
  window.addEventListener("resize", fit); fit();
  function max(sl){ return parseInt(sl.getAttribute("data-max") || "0", 10); }
  function step(sl, k){ sl._k = k; sl.querySelectorAll("[data-s]").forEach(function(el){
    var on = parseInt(el.getAttribute("data-s"), 10) <= k;
    if (el.classList.contains("in") !== on) el.classList.toggle("in", on); }); }
  function show(n, back){
    n = Math.max(0, Math.min(N - 1, n));
    slides.forEach(function(sl, i){ var on = i === n; sl.classList.toggle("on", on); sl.setAttribute("aria-hidden", on ? "false" : "true"); });
    cur = n; step(slides[n], back ? max(slides[n]) : 0);
    num.textContent = (n + 1) + " / " + N; prog.style.width = ((n + 1) / N * 100) + "%";
    try { history.replaceState(null, "", "#" + (n + 1)); } catch (e) {}
    try { localStorage.setItem(KEY, String(n)); } catch (e) {}
  }
  function next(){ var sl = slides[cur]; if ((sl._k || 0) < max(sl)) { step(sl, (sl._k || 0) + 1); return; } if (cur < N - 1) show(cur + 1); }
  function prev(){ var sl = slides[cur]; if ((sl._k || 0) > 0) { step(sl, sl._k - 1); return; } if (cur > 0) show(cur - 1, true); }
  function full(){ try { if (!document.fullscreenElement) document.documentElement.requestFullscreen(); else document.exitFullscreen(); } catch (e) {} }
  function notes(on){ document.body.classList.toggle("notes", on); nb.setAttribute("aria-pressed", String(on)); try { localStorage.setItem("study:notes", on ? "1" : ""); } catch (e) {} }
  document.getElementById("prev").addEventListener("click", function(e){ e.stopPropagation(); prev(); });
  document.getElementById("next").addEventListener("click", function(e){ e.stopPropagation(); next(); });
  document.getElementById("full").addEventListener("click", function(e){ e.stopPropagation(); full(); });
  nb.addEventListener("click", function(e){ e.stopPropagation(); notes(!document.body.classList.contains("notes")); });
  document.addEventListener("keydown", function(e){
    if (e.target && e.target.closest && e.target.closest("button,a") && (e.key === " " || e.key === "Enter")) return;
    if (["ArrowRight", "ArrowDown", "PageDown", " "].indexOf(e.key) > -1){ e.preventDefault(); next(); }
    else if (["ArrowLeft", "ArrowUp", "PageUp"].indexOf(e.key) > -1){ e.preventDefault(); prev(); }
    else if (e.key === "Home") show(0); else if (e.key === "End") show(N - 1);
    else if (e.key === "f" || e.key === "F") full();
    else if (e.key === "n" || e.key === "N") notes(!document.body.classList.contains("notes"));
  });
  stage.addEventListener("click", function(e){ if (e.target.closest("a,button,.tnote")) return;
    var r = stage.getBoundingClientRect(); if (e.clientX - r.left < r.width / 3) prev(); else next(); });
  var tx = null, ty = null;
  vp.addEventListener("touchstart", function(e){ tx = e.touches[0].clientX; ty = e.touches[0].clientY; }, {passive: true});
  vp.addEventListener("touchend", function(e){ if (tx === null) return; var dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty;
    if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy)) { if (dx < 0) next(); else prev(); } tx = null; }, {passive: true});
  var idle; function wake(){ document.body.classList.add("awake"); clearTimeout(idle); idle = setTimeout(function(){ document.body.classList.remove("awake"); }, 2600); }
  ["mousemove", "touchstart", "keydown"].forEach(function(ev){ document.addEventListener(ev, wake, {passive: true}); });
  window.addEventListener("hashchange", function(){ var h = parseInt((location.hash || "").replace("#", ""), 10); if (h >= 1 && h <= N && h - 1 !== cur) show(h - 1); });
  try { notes(localStorage.getItem("study:notes") === "1"); } catch (e) { notes(false); }
  var h = parseInt((location.hash || "").replace("#", ""), 10), s0 = 0;
  if (h >= 1 && h <= N) s0 = h - 1; else { try { var v = parseInt(localStorage.getItem(KEY), 10); if (v >= 0 && v < N) s0 = v; } catch (e) {} }
  show(s0);
})();
</script>"""


def page(s, deck):
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(s["title"])}: a word study</title>
<meta name="description" content="A word study for learners: {html.escape(re.sub(r'<[^>]+>', '', s['sub']))}, built a piece at a time.">
{FONTS}<style>{CSS}</style>
</head>
<body data-slug="{s["slug"]}">
<div id="viewport"><div id="stage">
{chr(10).join(deck.slides)}
  <div class="progress" id="progress" aria-hidden="true"></div>
  <div class="num" id="num" aria-live="polite"></div>
</div>
<div id="controls">
  <a id="home" href="../studies.html" title="All word studies" aria-label="All word studies on legomorphics.ca" onclick="event.stopPropagation()">&#8962;</a>
  <button id="notes" aria-pressed="false" title="Teacher&rsquo;s notes (N)">Notes</button>
  <button id="prev" aria-label="Previous slide">&lsaquo;</button>
  <button id="next" aria-label="Next slide">&rsaquo;</button>
  {__import__("pointer").DECK_BUTTON}
  <button id="full" aria-label="Full screen">&#10530;</button>
</div>
</div>
{JS}
{__import__("pointer").SCRIPT}
</body>
</html>
"""


# ------------------------------------------------------------------ *per-: Try it out
def per_deck():
    D = Deck()
    D.slide("Title", f"""<p class="kicker">A word study &middot; <i>*per-</i></p>
<h1 class="display">Try it out</h1>
<p class="subtitle">experiment and experience</p>
<div class="pair">{word("experiment", 120)}{word("experience", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "The page for teachers is <a href=\"../roots/per.html\">*per-</a>, with its <a href=\"../lists/family-per.html\">spelling list</a>.", "mid")

    D.slide("What's the same", f"""<h2 class="head">Two long words, the same start</h2>
<div class="stack">
<p class="typed"><span class="same" data-s="1">experi</span><span class="diff" data-s="2">ment</span></p>
<p class="typed"><span class="same" data-s="1">experi</span><span class="diff" data-s="2">ence</span></p>
</div>
<p class="q" data-s="3">The same start. A different end.</p>""",
            "Both are ex + peri, with a different ending: -ment and -ence. The next three slides give each part a felt meaning "
            "from words learners know, before the parts go back together.", steps=3)

    def felt(head, rows, says, note):
        cells = "".join(f'<div data-s="{k + 1}"><span class="w">{w}</span><span class="g">{g}</span></div>' for k, (w, g) in enumerate(rows))
        D.slide(head, f"""<h2 class="head">{head}</h2>
<div class="felt">{cells}</div>
<p class="q" data-s="{len(rows) + 1}">{says}</p>""", note, steps=len(rows) + 1)

    felt("ex-", [("<b>ex</b>it", "a way out"), ("<b>ex</b>hale", "breathe out"), ("<b>ex</b>port", "send out"), ("<b>ex</b>plode", "burst out")],
         "<b>ex-</b> means <b>out</b>.",
         "Latin <i>ex</i>, out of; in some words, all the way, thoroughly. Before some letters it shrinks to e-: "
         "<i>educate</i>, <i>emerge</i>. The examples are set in type: the site has no checked marks for them yet.")
    felt("-ment", [("pay &rarr; pay<b>ment</b>", "the paying"), ("move &rarr; move<b>ment</b>", "the moving"),
                   ("agree &rarr; agree<b>ment</b>", "what you agree"), ("enjoy &rarr; enjoy<b>ment</b>", "what you get from it")],
         "<b>-ment</b>: the doing of it, or what comes of it.",
         "Latin <i>-mentum</i>: the act, the means or the result. It makes a noun from a verb.")
    # -ent describes, -ence names (20 November 2026): shown in pairs of sentences, not defined.
    rows = [("she is pati<b>ent</b>", "she has pati<b>ence</b>"), ("they are differ<b>ent</b>", "there is a differ<b>ence</b>"),
            ("he is abs<b>ent</b>", "we noticed his abs<b>ence</b>"), ("the room is sil<b>ent</b>", "we sat in sil<b>ence</b>")]
    cells = "".join(f'<p data-s="{k + 1}">{x}</p><p data-s="{k + 1}">{y}</p>' for k, (x, y) in enumerate(rows))
    D.slide("-ence", f"""<h2 class="head">-ence</h2>
<div class="ishas"><h3><b>-ent</b> describes</h3><h3><b>-ence</b> names</h3>{cells}</div>
<p class="q" data-s="5"><b>-ent</b> tells what something is like. <b>-ence</b> turns it into a thing you can have.</p>""",
            "Show the job, not a definition: -ent describes, -ence names. Latin&rsquo;s present form, <i>-ens</i> "
            "(<i>patiens</i>, enduring; <i>absens</i>, being away), and its noun, <i>-entia</i>. &lsquo;Have&rsquo; is a handle, not "
            "a rule: we sat in silence, we noticed his absence. Check by ear: The room was ___ (silent). We sat in ___ (silence).", steps=5)

    # -ment and -ent (23 November 2026): two suffixes, not one with an m added. Tested on the slide, not told.
    D.slide("m or no m", f"""<h2 class="head"><b>-ment</b> and <b>-ent</b></h2>
<p class="lede" data-s="1" style="margin:0 0 22px">An idea to test: the m keeps two vowels apart.</p>
<div class="ishas"><h3>a vowel before it</h3><h3>a consonant before it</h3>
<p data-s="2">agree<b>ment</b></p><p data-s="3">govern<b>ment</b></p>
<p data-s="4">flu<b>ent</b></p><p data-s="5">differ<b>ent</b></p></div>
<p class="lede" data-s="6">-ment comes after both. So does -ent, with no m.</p>
<p class="q" data-s="7"><b>-ment</b> and <b>-ent</b> are two suffixes with two jobs.</p>""",
            "If the m kept two vowels apart, -ment would come only after vowels, and -ent never would. Both come after both. "
            "<i>Experiment</i> and <i>experience</i> settle it: both endings follow the same i. "
            "Latin <i>-mentum</i> made nouns for the means or the result of a verb: <i>mon&emacr;re</i>, to warn, <i>monumentum</i>. "
            "Latin <i>-&emacr;ns</i>, <i>-entis</i> was the present form of a verb, and <i>-entia</i> its noun. "
            "The two look alike in Latin too; their histories are separate.", steps=7)

    D.slide("Build experiment", f"""<h2 class="head">Build it</h2>
{join(["ex", "peri", "ment"], ["out", "try", "the doing"], word("experiment", 150), 1,
      "Read it from the end: <b>the doing</b> of <b>trying</b> it <b>out</b>. An experiment is a trying-out.")}""",
            "Word sum: ex + peri + ment &rarr; <i>experiment</i>. Read from the last part back, the parts give the meaning in "
            "order. The suffix tells you what kind of word it is (a thing, an act). The rest tells you what it is about.", steps=4)
    D.slide("Build experience", f"""<h2 class="head">And the other one</h2>
{join(["ex", "peri", "ence"], ["out", "try", "a thing you have"], word("experience", 150), 1,
      "From the end: <b>what you have</b> from <b>trying</b> things <b>out</b>. Experience is what trying leaves you with.")}""",
            "Word sum: ex + peri + ence &rarr; <i>experience</i>. -ence names, as on the -ence slide: she <i>has</i> experience; "
            "the word that describes her is <i>experienced</i>. In Latin, <i>experientia</i> was the trying and the knowing "
            "that comes of it. English once used the two words almost the same way; French still uses one, <i>exp&eacute;rience</i>, for both.", steps=4)

    # 20 November 2026: the e is long or short by what comes after the i, not by where the syllable breaks (that was
    # circular: the break is chosen from the sound). Some say exPEERiment, as Merriam-Webster allows.
    D.slide("Listen to the e", f"""<h2 class="head">The e is short in one word and long in the other</h2>
<div class="ishas"><h3>i, then a consonant</h3><h3>i, then a vowel</h3>
<p class="typed" style="font-size:80px">exp<b class="r">e</b>r<span class="diff">i</span><b style="color:var(--ink);text-decoration:underline">m</b>ent</p>
<p class="typed" data-s="2" style="font-size:80px">exp<b class="r">e</b>r<span class="diff">i</span><b style="text-decoration:underline">e</b>nce</p>
<p data-s="1" style="font-size:34px;color:var(--soft)">The e is short:<br>ex-<b>PAIR</b>-i-ment</p>
<p data-s="3" style="font-size:34px;color:var(--soft)">The i makes the e long:<br>ex-<b>PEER</b>-i-ence</p>
</div>
<p class="q" data-s="4">Some say ex-<b>PEER</b>-i-ment too: same parts, same spelling.</p>""",
            "An i before a vowel makes the vowel before it long (<i>period</i>, <i>serious</i>); before a consonant it doesn&rsquo;t "
            "(<i>peril</i>, <i>merit</i>). The vault in <i>experience</i> draws it. Merriam-Webster gives ik-SPER-i-ment, also "
            "ik-SPIR-i-ment: mark what the learner says. More on the <a href=\"../roots/per.html#break-h\">teacher&rsquo;s page</a>.", steps=4)

    D.slide("And the i", f"""<h2 class="head">The i after per</h2>
<div class="stack"><p class="typed">exper<span class="diff">i</span>ment</p><p class="typed">exper<span class="diff">i</span>ence</p></div>
<p class="lede" data-s="1">Both words have an i after <b class="r">per</b>. It comes from the Latin verb.</p>
<p class="q" data-s="2">You can read both words without knowing why the i is there.</p>""",
            "The i is Latin&rsquo;s theme vowel: <i>exper&imacr;r&imacr;</i> is a fourth-conjugation verb, whose stem ends in &imacr; "
            "(Wiktionary, <i>experior</i>). It marks the verb&rsquo;s class and carries no meaning. "
            "<i>Expert</i>, from <i>expertus</i>, has none: the root is per. In <i>experience</i> it also does a job in sound, "
            "making the e long. None of this is needed to teach the morphology, phonology, spelling or history here.", steps=2)

    def ladder(head, rows, q, note):
        cells = "".join(f'<div data-s="{k + 1}">{word(w, 92)}<span class="g">{g}</span></div>' for k, (w, g) in enumerate(rows))
        D.slide(head, f"""<h2 class="head">{head}</h2>
<div class="fam ladder">{cells}</div>
<p class="q" data-s="{len(rows) + 1}">{q}</p>""", note, steps=len(rows) + 1)

    ladder("Keep building", [("experimental", "<b>+ al</b>: to do with experiments"),
                             ("experimentation", "<b>+ ation</b>: the doing of experiments"),
                             ("experimenter", "<b>+ er</b>: one who does the experiment")],
           "Each ending makes a new kind of word.",
           "Word sums: experiment + al &rarr; <i>experimental</i>; experiment + ation &rarr; <i>experimentation</i>; "
           "experiment + er &rarr; <i>experimenter</i>. English has no experimentate, so -ation is written whole. "
           "Read from the end: -al describes, -ion names a doing, -er names the one who does it.")

    D.slide("The beat moves", f"""<h2 class="head">Say them. The beat moves.</h2>
<p class="syl" style="font-size:64px;margin:0 0 4px"><span>ex</span><span class="dot">&middot;</span><span class="hit">PER</span><span class="dot">&middot;</span><span>i</span><span class="dot">&middot;</span><span>ment</span></p>
<p class="syl" style="font-size:64px;margin:0 0 4px" data-s="1"><span>ex</span><span class="dot">&middot;</span><span>per</span><span class="dot">&middot;</span><span>i</span><span class="dot">&middot;</span><span class="hit">MEN</span><span class="dot">&middot;</span><span>tal</span></p>
<p class="syl" style="font-size:64px;margin:0 0 4px" data-s="2"><span>ex</span><span class="dot">&middot;</span><span>per</span><span class="dot">&middot;</span><span>i</span><span class="dot">&middot;</span><span>men</span><span class="dot">&middot;</span><span class="hit">TA</span><span class="dot">&middot;</span><span>tion</span></p>
<p class="lede" data-s="3">In <b>experiment</b>, the e of <b class="r">ment</b> is hard to hear.</p>
<p class="lede" data-s="4">In <b>experimental</b>, it&rsquo;s a clear short e.</p>
<p class="q" data-s="5">Not sure of a vowel? Say a longer word in the family.</p>""",
            "-al and -ion pull the stress to the syllable just before them: exPERiment, experiMENtal, experimenTAtion. "
            "The e of ment is weak (a schwa) in <i>experiment</i>. In <i>experimental</i> it is stressed, a short e. "
            "In <i>experimentation</i> people say it both ways (Merriam-Webster). "
            "The spelling is ment in all three, so the word with the stress on that syllable tells you which vowel to write. "
            "The same test works for -ence: <i>experience</i>, <i>experiential</i>.", steps=5)

    ladder("Build on experience", [("experienced", "<b>+ ed</b>: has experience"),
                                   ("inexperienced", "<b>in + &hellip; + ed</b>: not experienced"),
                                   ("experiential", "learned by doing")],
           "experien<b>c</b>e, experien<b>t</b>ial: where does the t come from?",
           "Word sums: experienc(e) + ed &rarr; <i>experienced</i>; in + experienc(e) + ed &rarr; <i>inexperienced</i>; "
           "ex + peri + ent + ial &rarr; <i>experiential</i>. The e at the end of <i>experience</i> drops before -ed. "
           "In <i>experiential</i> the stress lands on en, and the e is a clear short e.")

    rows = [("confid<b>ent</b>", "confid<b>ence</b>", "confid<b>ential</b>"), ("resid<b>ent</b>", "resid<b>ence</b>", "resid<b>ential</b>"),
            ("", "experi<b>ence</b>", "experi<b>ential</b>")]
    cells = "".join("".join(f'<p data-s="{k + 1}">{x}</p>' for x in r) for k, r in enumerate(rows))
    D.slide("c or t", f"""<h2 class="head">A c in one word, a t in the other</h2>
<div class="ishas tri"><h3><b>-ent</b> describes</h3><h3><b>-ence</b> names</h3><h3><b>-ential</b> describes</h3>{cells}</div>
<p class="lede" data-s="4">In <b>-ence</b>, the c spells /s/. In <b>-ential</b>, ti spells /sh/.</p>
<p class="q" data-s="5"><b>-ence</b> and <b>-ential</b> both grow from <b>-ent</b>.</p>""",
            "Latin&rsquo;s present form ended in -ent- (<i>confidens</i>, <i>confidentis</i>). Its noun added -ia "
            "(<i>confidentia</i>), and the describing word -ialis. English spells the noun&rsquo;s end -ence, with c for /s/, and "
            "keeps the t before -ial. English has no <i>experient</i>, but Latin had <i>experiens</i>, so the t is in "
            "<i>experiential</i> all the same. Word sums: confid + ent + ial, resid + ent + ial, ex + peri + ent + ial.", steps=5)

    D.slide("Your turn", f"""<h2 class="head">Your turn</h2>
<ol class="blanks">
<li>We did an <span class="gap"><span class="ans" data-s="1">experiment</span></span> with ice.</li>
<li>Camp was a good <span class="gap"><span class="ans" data-s="2">experience</span></span>.</li>
<li>This plane has an <span class="gap"><span class="ans" data-s="3">experimental</span></span> engine.</li>
<li>The plan was made by an <span class="gap"><span class="ans" data-s="4">inexperienced</span></span> crew.</li>
</ol>""",
            "Say each sentence with the blank first, and let the class choose before the click shows the word. The "
            "<a href=\"../lists/family-per.html\">spelling list</a> has more to build and use.", steps=4)

    D.slide("For teachers", f"""<h2 class="head">For teachers</h2>
<p class="lede">Word sums: ex + peri + ment &rarr; <i>experiment</i>; ex + peri + ence &rarr; <i>experience</i>; experiment + al &rarr; <i>experimental</i>; experiment + ation &rarr; <i>experimentation</i>; experiment + er &rarr; <i>experimenter</i>; in + experienc(e) + ed &rarr; <i>inexperienced</i>; ex + peri + ent + ial &rarr; <i>experiential</i>.</p>
<p class="lede">-ment and -ent are two suffixes: Latin <i>-mentum</i> (<a href="https://kaikki.org/dictionary/Latin/meaning/-/-m/-mentum.html">Wiktionary</a>), and the present form <i>-&emacr;ns</i>, <i>-entis</i>, with its noun <i>-entia</i> (Peter Smith, <a href="https://ecampusontario.pressbooks.pub/greeklatinroots/chapter/%C2%A782-english-derivatives-from-latin-present-participles/"><i>Greek and Latin Roots</i>, &sect;82</a>).</p>
<p class="lede">The wider family, with <i>expert</i>, <i>peril</i> and <i>empirical</i>, is on the <a href="../roots/per.html">*per- page</a>, after the Indo-European Lexicon (per- 2e). Words from the root that no longer look related, such as <i>pirate</i> and <i>fear</i>, are on <a href="../surprising.html">Surprising connections</a>.</p>""", cls="mid")
    return D


def per_deck_marked():
    """The words built on experiment and experience have checked codes in the data files; lent to LW.W for this deck."""
    return with_codes(per_deck, ["experimental", "experimentation", "experimenter", "experienced", "inexperienced", "experiential"])


def with_codes(make, words, strict=True):
    """Lend LW.W the codes of words it lacks while make() builds a deck. strict: every word must have a code."""
    import json, gym, pathlib
    from noun_codes import NOUN_CODES
    here = pathlib.Path(__file__).resolve().parent
    pool = json.loads((here / "data" / "auto_codes.json").read_text(encoding="utf-8")); pool.update(NOUN_CODES); pool.update(gym.codes())
    for fn in ("more_codes.json", "family_codes.json"): pool.update(json.loads((here / "data" / fn).read_text(encoding="utf-8")))
    lent = [w for w in set(words) if w not in LW.W and (strict or w in pool)]
    for w in lent:
        assert w in pool, w
        LW.W[w] = pool[w]
    try: return make()
    finally:
        for w in lent: LW.W.pop(w, None)


# ------------------------------------------------------------------ *deuk-: From duct to education
def educ_deck():
    D = Deck()
    D.slide("Title", f"""<p class="kicker">A word study &middot; <i>*deuk-</i></p>
<h1 class="display">From duct to education</h1>
<p class="subtitle">a word that leads, and the words built on it</p>
<div class="pair">{word("duct", 120)}{word("education", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "The page for teachers is <a href=\"../roots/deuk.html\">*deuk-</a>, with its <a href=\"../lists/family-deuk.html\">spelling list</a>.", "mid")

    D.slide("duct", f"""<h2 class="head">A <b class="r">duct</b> leads something along</h2>
<div class="pair" style="margin-top:0">{word("duct", 150)}</div>
<p class="lede" data-s="1">A duct leads air through a building. An aqueduct leads water.</p>
<p class="q" data-s="2"><b>duct</b>, and its partner <b>duce</b>: <b>lead</b>.</p>""",
            "Latin <i>d&umacr;cere</i>, to lead, and <i>ductus</i>, a leading (Merriam-Webster). English verbs have duce and their "
            "nouns duct. The root is <i>*deuk-</i>, to lead. Old English words from it gave <i>tug</i> "
            "and <i>tow</i> (Watkins 2011).", steps=2)

    def felt(head, rows, says, note):
        cells = "".join(f'<div data-s="{k + 1}"><span class="w">{w}</span><span class="g">{g}</span></div>' for k, (w, g) in enumerate(rows))
        D.slide(head, f"""<h2 class="head">{head}</h2>
<div class="felt">{cells}</div>
<p class="q" data-s="{len(rows) + 1}">{says}</p>""", note, steps=len(rows) + 1)

    felt("duce and duct", [("pro<b>duce</b>", "lead forward: make"), ("pro<b>duct</b>", "what is made"),
                                      ("re<b>duce</b>", "lead back: make less"), ("re<b>duct</b>ion", "the making less")],
         "The verb is spelled with <b>duce</b>. Add an ending, and it is spelled with <b>duct</b>.",
         "duce is Latin&rsquo;s present form, duct its past form: <i>produce</i>, <i>product</i>, <i>production</i>; "
         "<i>reduce</i>, <i>reduction</i>. The front part tells you which way the leading goes: pro, forward; re, back; "
         "intro, inside; con, together.")

    D.slide("ex becomes e", f"""<h2 class="head"><b class="r">ex-</b> means out. Before d, it gets shorter.</h2>
<i class="trig" data-s="2"></i><div class="pieces"><span class="pc"><b>e<span class="xx">x</span></b><em data-s="1">out</em></span><span class="plus">+</span><span class="pc"><b>duc</b><em data-s="1">lead</em></span></div>
<p class="lede" data-s="3">Try saying <b>ex-duc</b>. Now <b>e-duc</b>. The x drops out: it&rsquo;s easier to say.</p>
<p class="q" data-s="4">Same part, shorter spelling: <b>e-</b> means <b>out</b>.</p>""",
            "Latin <i>ex-</i> is written <i>e-</i> before d, l, m, n, r and v: <i>educate</i>, <i>emerge</i>, <i>elect</i>, "
            "<i>evict</i>. The same thing happens inside Latin itself: it said <i>&emacr;d&umacr;cere</i>, to lead out, "
            "not <i>exd&umacr;cere</i>.", steps=4)

    felt("-ate and -ion", [("decor<b>ate</b>", "to make it pretty"), ("decor<b>ation</b>", "what you make"),
                           ("celebr<b>ate</b>", "to have a party"), ("celebr<b>ation</b>", "the party")],
         "<b>-ate</b> makes a doing word. <b>-ion</b> names the doing.",
         "Both are Latin. -ate is the past form of a verb, made into an English verb; -ion makes a noun of an act. "
         "When -ion joins -ate, the e drops and the t spells sh: <i>decorate</i>, <i>decoration</i>.")

    D.slide("The i takes over", f"""<h2 class="head">The e drops out. The i takes over its job.</h2>
<div class="fam" style="grid-template-columns:1fr">
<div data-s="1">{word("notate", 120)}<span class="g">the e at the end makes the a spell its name</span></div>
<div data-s="2">{word("notation", 120)}<span class="g">no e now: the i of <b class="r">-ion</b> does the same job</span></div>
</div>
<p class="q" data-s="3">Letters can drop out, and others do their jobs.</p>""",
            "The notation draws it. In <i>notate</i> the vault comes from the final e. In <i>notation</i> the e is gone. The "
            "vault comes from the i of -ion, which stands before another vowel (the pattern on the "
            "<a href=\"../roots/per.html#break-h\">*per- page</a>). The t spells sh before i and a vowel: the green bar under ti.", steps=3)

    D.slide("Build educate", f"""<h2 class="head">Build it</h2>
{join(["e", "duc", "ate"], ["out", "lead, bring up", "do it"], word("educate", 150), 1,
      "Read it from the end: <b>do</b> the <b>bringing up</b>, the leading <b>out</b>. To educate is to bring someone up: to raise and teach them.")}""",
            "Word sum: e + duc + ate &rarr; <i>educate</i>. Latin <i>&emacr;duc&amacr;re</i>, to bring up, to rear, a verb "
            "beside <i>&emacr;d&umacr;cere</i>, to lead out. To educate was first to raise a child. Reading it as leading "
            "out what is in a learner came later, and it fits the parts (the <a href=\"../roots/deuk.html\">*deuk- page</a>).", steps=4)
    D.slide("Build education", f"""<h2 class="head">Name the doing</h2>
{join(["e", "duc", "at(e)", "ion"], ["out", "lead", "do it", "the doing"], word("education", 150), 1,
      "From the end: <b>the doing</b> of <b>bringing up</b> and leading <b>out</b>.")}""",
            "Word sum: e + duc + at(e) + ion &rarr; <i>education</i>. The e of -ate drops before -ion, and the i of -ion takes over "
            "its job, making the a long. The t spells sh.", steps=4)
    D.slide("Build educational", f"""<h2 class="head">One more part</h2>
{join(["education", "al"], ["the bringing up", "having to do with"], word("educational", 140), 1,
      "From the end: <b>having to do with</b> the <b>bringing up</b>. An educational game helps you learn.")}""",
            "Word sum: e + duc + at(e) + ion + al &rarr; <i>educational</i>. Each ending turns the word into a new kind: "
            "a doing word (-ate), a thing (-ion), a describing word (-al). Read from the last part back, they come in order.", steps=4)
    D.slide("Build miseducation", f"""<h2 class="head">And one at the front</h2>
<p class="lede" data-s="1" style="margin:0 0 26px"><b class="r">mis</b>take, <b class="r">mis</b>spell: done <b>wrongly</b>.</p>
{join(["mis", "education"], ["wrongly", "the bringing up"], word("miseducation", 120), 2,
      "<b>mis-</b> means <b>wrongly</b>: miseducation is teaching that leads you wrong.")}""",
            "Word sum: mis + e + duc + at(e) + ion &rarr; <i>miseducation</i>. A prefix joins at the front with no change: mis + "
            "spell keeps both s&rsquo;s, <i>misspell</i>.", steps=5)

    D.slide("The beat moves", f"""<h2 class="head">Say them. The beat moves.</h2>
<p class="syl"><span class="hit">ED</span><span class="dot">&middot;</span><span>u</span><span class="dot">&middot;</span><span>cate</span></p>
<p class="syl" data-s="1"><span>ed</span><span class="dot">&middot;</span><span>u</span><span class="dot">&middot;</span><span class="hit">CA</span><span class="dot">&middot;</span><span>tion</span></p>
<p class="syl" data-s="2"><span>ed</span><span class="dot">&middot;</span><span>u</span><span class="dot">&middot;</span><span class="hit">CA</span><span class="dot">&middot;</span><span>tion</span><span class="dot">&middot;</span><span>al</span></p>
<p class="lede" data-s="3">The beat moves, and the spelling stays the same.</p>
<p class="lede" data-s="4">Many people say <b>ED-ju-cate</b>. The spelling keeps the d of <b class="r">duc</b>.</p>""",
            "-ion pulls the stress to the syllable just before it: EDucate, eduCAtion, eduCAtional. The a is long in all three. "
            "In most speech the d and the u blend into the sound of j, as in <i>gradual</i> and <i>procedure</i>. The spelling "
            "keeps the parts, and the notation has no mark for the blend.", steps=4)

    six = [("duct", "a pipe that leads air"), ("product", "what is made"), ("reduce", "make less"),
           ("conduct", "how you lead yourself"), ("education", "the bringing up"), ("team", "from Old English: a group working together")]
    cells = "".join(f'<div data-s="{k + 1}">{word(w, 84)}<span class="g">{g}</span></div>' for k, (w, g) in enumerate(six))
    D.slide("The family", f"""<h2 class="head">One old word for <b class="r">lead</b>, a family of words</h2>
<div class="fam">{cells}</div>""",
            "<i>Team</i> came down through English, not Latin. In the Germanic languages the root&rsquo;s d became t. "
            "So <i>tug</i>, <i>tow</i>, <i>tie</i> and <i>team</i> start with t where Latin&rsquo;s words start with d. The whole family is on the "
            "<a href=\"../roots/deuk.html\">*deuk- page</a>.", steps=6)

    D.slide("Your turn", f"""<h2 class="head">Your turn</h2>
<ol class="blanks">
<li>Air comes in through the <span class="gap"><span class="ans" data-s="1">duct</span></span>.</li>
<li>Farms <span class="gap"><span class="ans" data-s="2">produce</span></span> food.</li>
<li>Reading is a big part of your <span class="gap"><span class="ans" data-s="3">education</span></span>.</li>
</ol>""",
            "Say each sentence with the blank first, and let the class choose before the click shows the word. The "
            "<a href=\"../lists/family-deuk.html\">spelling list</a> has more to build and use.", steps=3)

    D.slide("For teachers", f"""<h2 class="head">For teachers</h2>
<p class="lede">Word sums: e + duc + ate &rarr; <i>educate</i>; e + duc + at(e) + ion &rarr; <i>education</i>; e + duc + at(e) + ion + al &rarr; <i>educational</i>; mis + e + duc + at(e) + ion &rarr; <i>miseducation</i>; pro + duce, pro + duct, re + duct + ion.</p>
<p class="lede">The family follows the Indo-European Lexicon (deuk-), checked against Etymonline; <i>educate</i> is from Latin <i>&emacr;duc&amacr;re</i>, to bring up. The teacher&rsquo;s page is <a href="../roots/deuk.html">*deuk-</a>; the list to print is the <a href="../lists/family-deuk.html">*deuk- spelling list</a>.</p>
<p class="lede">The words with marks are drawn in Legomorphic Notation; the marks are on the <a href="../notations.html">marks</a> page.</p>""", cls="mid")
    return D


# ------------------------------------------------------------------ *leg-: From *leg- to legomorphics
def leg_deck():
    D = Deck()
    D.slide("Title", f"""<p class="kicker">A word study &middot; <i>*leg-</i></p>
<h1 class="display">Gather, read, say</h1>
<p class="subtitle">from an old word for gather to legomorphics</p>
<div class="pair">{word("legomorphic", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "The page for teachers is <a href='../roots/leg.html'>*leg-</a>, with its <a href='../lists/family-leg.html'>spelling list</a>.", "mid")

    D.slide("gather", f"""<h2 class="head"><b class="r">leg</b>: the root means <b>gather</b></h2>
{join(["col", "lect"], ["together", "gathered"], word("collect", 150), 1, "To <b>collect</b> is to gather things <b>together</b>.")}""",
            "The root <i>*leg-</i> meant to gather, to collect. Latin made it <i>legere</i>. After a prefix its past form is "
            "<i>-lectus</i>, which gives English lect. In col + lect, col is con, together, changed to match the l after it.", steps=4)

    def felt(head, rows, says, note):
        cells = "".join(f'<div data-s="{k + 1}">{word(w, 96)}<span class="g">{g}</span></div>' for k, (w, g) in enumerate(rows))
        D.slide(head, f"""<h2 class="head">{head}</h2>
<div class="fam">{cells}</div>
<p class="q" data-s="{len(rows) + 1}">{says}</p>""", note, steps=len(rows) + 1)

    felt("Gather the ones you want, and you <b class='r'>choose</b>", [("select", "pick out"), ("elect", "choose by voting"), ("collect", "gather together"), ("election", "a choosing by vote")],
         "Gathering turns into <b>choosing</b>.",
         "se, apart; e, out (ex before l): select is to gather apart, elect to gather out. Latin used <i>legere</i> for choosing "
         "as well as gathering. <i>Election</i> is e + lect + ion: <i>elect</i> is the doing, and -ion names it. "
         "<i>Lesson</i> belongs with reading, not here: Latin <i>l&emacr;cti&omacr;</i>, a reading (Wiktionary, <i>lesson</i>).")
    # Legō itself, at the fork (20 November 2026): the same word went to reading in Latin and to saying in Greek. The
    # gentle senses only; the breath and the bones stay on the teacher's page.
    D.slide("lego: read, say", f"""<h2 class="head">One word, two languages</h2>
<div class="fork">
<div class="top"><span class="lw">leg<b>&omacr;</b></span><span class="g">gather + <b>I</b>: I gather</span></div>
<div><h3 data-s="1">Latin<small>leg&omacr;</small></h3>
<p data-s="1">I pick out<small>footprints, going back the way you came</small></p>
<p data-s="2">I <b class="r">read</b><small>letters, gathered with your eyes</small></p></div>
<div><h3 data-s="3">Greek<small lang="grc">λέγω</small></h3>
<p data-s="3">I count<small>seals on a beach, one by one</small></p>
<p data-s="4">I <b class="r">say</b><small>words, laid out in order</small></p></div>
</div>
<p class="q" data-s="5">The same word: <b>read</b> in Latin, <b>say</b> in Greek.</p>""",
            "Greek and Latin both have <i>leg&omacr;</i>; the &omacr; is the ending for I, as in Latin <i>veto</i>, I forbid (Wiktionary; Etymonline, <i>veto</i>). "
            "Virgil uses it for a man picking up his own footprints (<i>Aeneid</i> 9.392&ndash;393); Homer, for the sea god "
            "Proteus counting his seals (<i>Odyssey</i> 4.451). The next two slides follow each road into English. More lines are "
            "in <a href='../roots/leg.html#lego-h'>Leg&omacr; in Latin and in Greek</a>, with the poets&rsquo; uses for the dying, for teachers.", steps=5)
    felt("Gather words with your eyes, and you <b class='r'>read</b>", [("lecture", "a reading, a talk"), ("lesson", "something to read and learn"),
                                                                       ("legend", "a story to be read"), ("legible", "clear enough to read")],
         "In Latin, <b>legere</b> also means <b>read</b>.",
         "Latin <i>legere</i>: gather, choose, read. To read is to gather the letters with your eyes. <i>Lecture</i> is lect + ure; "
         "<i>legend</i> is leg + end, Medieval Latin <i>legenda</i>, things to be read (Merriam-Webster); <i>legible</i> is leg + ible. The g spells j before e and i.")
    felt("Gather words in your mouth, and you <b class='r'>say</b>", [("lexicon", "the words of a language"), ("logic", "reasons that hold together"),
                                                                      ("dialogue", "talk between people"), ("prologue", "words before the story")],
         "In Greek, <b>legein</b> also means <b>say</b>.",
         "Greek <i>leg&omacr;</i>: I gather, I count, I say (Wiktionary). Greek gave "
         "<i>logos</i>, speech, word, reason (Watkins 2011): lex, log, logue. <i>Dialogue</i> and <i>prologue</i> are set in type: the "
         "site has no checked marks for -logue yet.")

    roads = [("gather, choose", "the root", ["col<b>lect</b>", "se<b>lect</b>", "e<b>lect</b>"]),
             ("read", "Latin <i>legere</i>", ["<b>lect</b>ure", "<b>les</b>son", "<b>leg</b>end", "<b>leg</b>ible"]),
             ("say", "Greek <i>legein</i>", ["<b>lex</b>icon", "<b>log</b>ic", "dia<b>logue</b>", "pro<b>logue</b>"])]
    cols = "".join(f'<div data-s="{k + 1}"><h3>{h}<small>{s}</small></h3>' + "".join(f'<span class="tw2">{w}</span>' for w in ws) + "</div>"
                   for k, (h, s, ws) in enumerate(roads))
    D.slide("Three roads", f"""<h2 class="head">One old word, three meanings</h2>
<div class="roads3">{cols}</div>
<p class="q" data-s="4">Gather, choose, read, say: all <b>leg</b>.</p>""",
            "Greek and Latin used the root for words about words: gathering words, choosing them, reading them and saying them. "
            "English borrowed from this family many times, from Latin, Greek and French.", steps=4)

    D.slide("legend", f"""<h2 class="head">A <b class="r">legend</b> is something to read</h2>
{join(["leg", "end"], ["read", "to be"], word("legend", 150), 1,
      "From the end: something <b>to be read</b>. On a map, the legend is the key to the marks.")}""",
            "Medieval Latin <i>legenda</i>, things to be read (Merriam-Webster). A legend is also the "
            "words written on a coin or a map, and so the key to a map&rsquo;s marks. This site was called <i>A Legend for "
            "English Words</i> for a week in November 2026.", steps=4)

    D.slide("lesson", f"""<h2 class="head">Spellings change when words are borrowed</h2>
<div class="chain">
<p data-s="1">lectio<small>Latin: a reading</small></p>
<p data-s="2">le&ccedil;on<small>French: the c and t dropped out</small></p>
<p data-s="3">{word("lesson", 110)}</p>
</div>
<p class="q" data-s="4">A <b>lesson</b> was first a reading.</p>""",
            "Latin <i>l&emacr;cti&omacr;</i>, a reading (lect + ion), became Old French <i>le&ccedil;on</i>, and English <i>lesson</i> (Wiktionary, <i>lesson</i>). "
            "The spelling no longer shows lect. The meaning still links it to <i>lecture</i> and <i>lectern</i>, a stand to read from.", steps=4)

    D.slide("Build legomorphic", f"""<h2 class="head">Build the notation&rsquo;s name</h2>
{join(["leg", "o", "morph", "ic"], ["gather", "I", "form", "to do with"], word("legomorphic", 140), 1,
      "From the end: <b>to do with</b> the <b>forms I gather</b>. Legomorphic: how sounds and letters gather into words.")}""",
            "Word sum: leg + o + morph + ic &rarr; <i>legomorphic</i>. The o is the ending for I in Greek and Latin alike. So "
            "<i>leg&omacr;</i> is I gather, as Latin <i>veto</i> is I forbid. Morph is Greek <i>morph&emacr;</i>, form. The verb in both languages, with the poets&rsquo; lines, is in <a href='../roots/leg.html#lego-h'>Leg&omacr; in Latin and in Greek</a>.", steps=4)

    D.slide("legomorphics", f"""<h2 class="head">Sounds and words, assembled</h2>
<div class="pair" style="margin-top:0">{word("legomorphics", 140)}</div>
<p class="lede" data-s="1">With <b>-s</b>, the name of the study, as in <i>phonics</i> and <i>mathematics</i>.</p>
<p class="q" data-s="2">Gathering sounds into words, and words into sentences: <b>assembling</b> them.</p>""",
            "-ics names a field of study (phonics, mathematics, linguistics). The site&rsquo;s name, <i>Sounds and Words, "
            "Assembled</i>, says the same thing in other words: assemble is another root, <i>*sem-</i>, together.", steps=2)

    D.slide("Not every leg", f"""<h2 class="head">A word that only looks like it</h2>
<p class="typed" style="font-size:90px">LEGO</p>
<p class="lede" data-s="1">The name of the bricks is Danish: <b>leg godt</b>, <b>play well</b>. A different word, from a different place.</p>
<p class="q" data-s="2">But a good picture: pieces that click together to make something new.</p>""",
            "The toy company&rsquo;s name is an abbreviation of Danish <i>leg godt</i>, play well (the LEGO Group&rsquo;s history page). "
            "Watkins 1985 puts the Old Norse verb for play, <i>leika</i>, under a different root, <i>*leig-</i> (the 2011 edition drops that entry). Look-alikes are worth naming, so learners test a family by meaning as well as by letters.", steps=2)

    six = ["collect", "select", "lesson", "legend", "lexicon", "legomorphic"]
    D.slide("The family", f"""<h2 class="head">One old word for <b class="r">gather</b>, a family of words</h2>
<div class="fam6">{"".join(f'<div data-s="{k + 1}">{word(w, 84)}</div>' for k, w in enumerate(six))}</div>
<p class="q" data-s="7">Gather, choose, read, say.</p>""",
            "The whole family is on the <a href='../roots/leg.html'>*leg- page</a>. It shows lig and lect taking turns "
            "(<i>eligible</i>, <i>elect</i>; <i>intelligent</i>, <i>intellect</i>), the words the sources disagree about "
            "(<i>legal</i>, <i>loyal</i>), and <i>prolegomenon</i>.", steps=7)

    D.slide("Your turn", f"""<h2 class="head">Your turn</h2>
<ol class="blanks">
<li>Write so that it is <span class="gap"><span class="ans" data-s="1">legible</span></span>.</li>
<li>We will <span class="gap"><span class="ans" data-s="2">elect</span></span> a class leader.</li>
<li>Today&rsquo;s <span class="gap"><span class="ans" data-s="3">lesson</span></span> is about maps.</li>
</ol>""",
            "Say each sentence with the blank first, and let the class choose before the click shows the word. The "
            "<a href='../lists/family-leg.html'>spelling list</a> has more to build and use.", steps=3)

    D.slide("For teachers", f"""<h2 class="head">For teachers</h2>
<p class="lede">Word sums: col + lect &rarr; <i>collect</i>; se + lect &rarr; <i>select</i>; lect + ure &rarr; <i>lecture</i>; leg + end &rarr; <i>legend</i>; leg + ible &rarr; <i>legible</i>; lex + ic + on &rarr; <i>lexicon</i>; log + ic &rarr; <i>logic</i>; leg + o + morph + ic &rarr; <i>legomorphic</i>.</p>
<p class="lede">The family follows Etymonline and the Indo-European Lexicon on <i>*leg-</i>, with Wiktionary on Greek <i>l&eacute;g&omacr;</i> and Latin <i>leg&omacr;</i>. The teacher&rsquo;s page is <a href="../roots/leg.html">*leg-</a>. Its section <a href="../roots/leg.html#lego-h">Leg&omacr; in Latin and in Greek</a> follows the verb through the poets, from a last breath to a name read on a tomb. The list to print is the <a href="../lists/family-leg.html">*leg- spelling list</a>.</p>
<p class="lede">The words with marks are drawn in Legomorphic Notation; the marks are on the <a href="../notations.html">marks</a> page.</p>""", cls="mid")
    return D


def sign_deck():
    """The g in sign (20 November 2026): the classic word of structured word inquiry. The g is silent in sign and said in
    signal; the spelling keeps it, so the family stays visible. Marks follow the ruling of 12 November 2026."""
    D = Deck()
    D.slide("Title", f"""<p class="kicker">A word study &middot; <i>sign</i></p>
<h1 class="display">The g in sign</h1>
<p class="subtitle">sign, signal, signature, design, and the family</p>
<div class="pair">{word("sign", 130)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "The page for teachers is <a href='../roots/sign.html'>sign</a>, with its <a href='../lists/family-sign.html'>spelling list</a>.", "mid")

    D.slide("Where's the g?", f"""<h2 class="head">Say it: <b class="r">sign</b></h2>
<div class="pair" style="margin-top:10px">{word("sign", 200)}</div>
<p class="lede" data-s="1">There&rsquo;s a <b>g</b> in it. Can you hear it?</p>
<p class="q" data-s="2">No. So why is it there?</p>""",
            "Let learners say <i>sign</i> slowly and listen for a g. The dotted ring is the cone of silence: a letter that is "
            "there but not said. Hold the question open; the next slides answer it.", steps=2)

    def fam(head, rows, says, note, h=96):
        cells = "".join(f'<div data-s="{k + 1}">{word(w, h)}<span class="g">{g}</span></div>' for k, (w, g) in enumerate(rows))
        D.slide(re.sub(r"<[^>]+>", "", head), f"""<h2 class="head">{head}</h2>
<div class="fam">{cells}</div>
<p class="q" data-s="{len(rows) + 1}">{says}</p>""", note, steps=len(rows) + 1)

    fam("Listen for the <b class='r'>g</b>", [("signal", "a light or a sound that tells you something"), ("signature", "your name, written by you"),
                                             ("signify", "to show, to mean"), ("designate", "to name, to choose")],
        "In these words, you <b>hear</b> the g.",
        "The same part, sign, in every word, and here the g is said. These are the words that keep the g in <i>sign</i>.")

    D.slide("Build signal", f"""<h2 class="head">Build <b class="r">signal</b></h2>
{join(["sign", "al"], ["a mark", "to do with"], word("signal", 150), 1, "From the end: something <b>to do with</b> a <b>sign</b>. A signal is a sign that sends a message.")}""",
            "Word sum: sign + al &rarr; <i>signal</i>. Say it in syllables: "
            "sig-nal. The g closes the first syllable, so it is said.", steps=4)

    D.slide("Build signature", f"""<h2 class="head">Build <b class="r">signature</b></h2>
{join(["sign", "ature"], ["a mark", "what comes of doing it"], word("signature", 140), 1, "From the end: <b>what comes of making</b> a <b>mark</b>. Your signature is the mark your name makes.")}""",
            "Word sum: sign + ature &rarr; <i>signature</i>. English has no signate, so -ature is written whole, as -ation is in <i>information</i>. The e of -ate "
            "drops before the vowel of -ure, and the t and ure join as they do in <i>picture</i> and <i>nature</i>.", steps=4)

    D.slide("The g keeps the family", f"""<h2 class="head">One part, one spelling</h2>
<div class="duo">
<figure data-s="1">{word("sign", 150)}<figcaption>the g is silent</figcaption></figure>
<figure data-s="2">{word("signal", 150)}<figcaption>the g is said</figcaption></figure>
</div>
<p class="q" data-s="3">Keep the g, and you can <b>see</b> the family.</p>""",
            "This is the answer to the first question. Written <i>sine</i>, the word would lose its family. Carney calls a letter "
            "like this inert: silent in one word, said in another (<i>A Survey of English Spelling</i>, 1994: 41). The cone keeps "
            "the g in the same place in every word of the family.", steps=3)

    D.slide("Silent g, long i", f"""<h2 class="head">When the g is silent, the <b class="r">i</b> spells its name</h2>
<div class="pair" style="margin-top:20px" data-s="1">{word("sign", 120)}{word("find", 120)}{word("child", 120)}</div>
<p class="syl" data-s="2" style="margin-top:40px"><span class="hit">sig</span><span class="dot">&middot;</span><span>nal</span></p>
<p class="q" data-s="3">When the g is said, it closes the syllable: <b>sig</b>. The i is short.</p>""",
            "Sign, find, child: the i spells its name with no e after it to make it long (Carney&rsquo;s rules I.11 and I.12). In "
            "<i>signal</i> the g closes the syllable and the i is short. Venezky calls this a compensatory alternation: the vowel "
            "is long where the consonant is silent.", steps=3)

    D.slide("Build design", f"""<h2 class="head">Build <b class="r">design</b></h2>
{join(["de", "sign"], ["out", "mark"], word("design", 150), 1, "From the end: <b>mark</b> it <b>out</b>. A design is a plan, marked out.")}""",
            "Word sum: de + sign &rarr; <i>design</i>. The g is silent again: "
            "sign ends the word.", steps=4)

    fam("The g stays <b class='r'>silent</b>", [("designer", "someone who designs"), ("assign", "to give someone a job"),
                                              ("assignment", "a job you are given"), ("resign", "to give up a job")],
        "With <b>-er</b> and <b>-ment</b>, the g is still silent.",
        "English endings after sign leave the g silent: <i>signs</i>, <i>signing</i>, <i>designer</i>, <i>assignment</i>. "
        "<i>Assign</i> is as + sign: Latin <i>ad-</i>, to, written <i>as-</i> before the s, so each part brings its own s. "
        "<i>Resign</i> is re + sign: to sign back, to give up.")

    D.slide("Build signify", f"""<h2 class="head">Build <b class="r">signify</b></h2>
{join(["sign", "i", "fy"], ["a mark", "joins", "make"], word("signify", 140), 1, "From the end: <b>make</b> a <b>sign</b>. To signify is to show, to mean.")}""",
            "Word sum: sign + i + fy &rarr; <i>signify</i>. The i is a "
            "connecting vowel. Saussure used <i>signifier</i> and <i>signified</i> for the sound of a word and "
            "the idea it stands for.", steps=4)

    fam("The g is <b class='r'>said</b> in these too", [("significant", "full of meaning: it matters"), ("designation", "a name or a title"),
                                               ("resignation", "the giving up of a job"), ("signatory", "someone who signs an agreement")],
        "Add <b>-ify</b> or <b>-ation</b> to sign, and you hear the g.",
        "sign + i + fic + ant; de + sign + at(e) + ion; re + sign + ation; sign + atory. In <i>designation</i> "
        "and <i>resignation</i> the s spells z and the e is short: des-ig-na-tion.", h=88)

    D.slide("The sign matrix", f"""<h2 class="head">The <b class="r">sign</b> matrix</h2>
<div class="matrix">
<div class="mbox" data-s="1"><span>as</span><span>con</span><span>de</span><span>re</span></div>
<div class="mbox mbase">sign</div>
<div class="mcols" data-s="2"><div class="mbox"><span>al</span><span>ate</span><span>ation</span><span>ature</span><span>atory</span><span>er</span><span>ify</span><span>ing</span><span>ment</span><span>s</span></div>
<div class="mbox"><span>ion</span><span>s</span></div></div>
</div>
<div class="paths" data-s="3"><span><b>de + sign + er</b></span><span><b>as + sign + ment</b></span><span><b>sign + ature</b></span><span><b>de + sign + at(e) + ion</b></span></div>
<p class="q" data-s="4">Read across. Which paths make words?</p>""",
            "The word matrix is Melvyn Ramsden&rsquo;s (Real Spelling); <i>sign</i> is a classic first matrix in Pete Bowers&rsquo;s "
            "structured word inquiry. Read left to right, skipping any box. Not every path is a word (<i>con + sign + al</i>): check "
            "a path by saying it and using it. The last column follows <i>ate</i>.", steps=4)

    D.slide("seal", f"""<h2 class="head">A little sign that lost its g</h2>
<div class="chain">
<p data-s="1">sigillum<small>Latin: a little sign</small></p>
<p data-s="2">seel<small>French: the g dropped out</small></p>
<p data-s="3">{word("seal", 110)}</p>
</div>
<p class="q" data-s="4">A <b>seal</b> was a little sign, pressed into wax.</p>""",
            "Latin <i>sigillum</i>, a little sign, came into English through Anglo-French <i>seal</i>, without the g (Merriam-Webster, <i>seal</i>). "
            "<i>Sigil</i>, a seal or a sign of power, keeps the g. The sea animal <i>seal</i> is a different word.", steps=4)

    D.slide("Your turn", f"""<h2 class="head">Your turn</h2>
<ol class="blanks">
<li>Stop at the red <span class="gap"><span class="ans" data-s="1">sign</span></span>.</li>
<li>Write your <span class="gap"><span class="ans" data-s="2">signature</span></span> here.</li>
<li>Wait for the green <span class="gap"><span class="ans" data-s="3">signal</span></span>.</li>
</ol>""",
            "Say each sentence with the blank first, and let the class choose before the click shows the word. Then ask: in "
            "which word is the g silent? The <a href='../lists/family-sign.html'>spelling list</a> has more to build and use.", steps=3)

    D.slide("For teachers", f"""<h2 class="head">For teachers</h2>
<p class="lede">Word sums: sign + al &rarr; <i>signal</i>; sign + ature &rarr; <i>signature</i>; de + sign &rarr; <i>design</i>; de + sign + er &rarr; <i>designer</i>; as + sign + ment &rarr; <i>assignment</i>; sign + i + fy &rarr; <i>signify</i>; sign + i + fic + ant &rarr; <i>significant</i>.</p>
<p class="lede">The g follows Carney and Venezky, as the site ruled on 12 November 2026. Chomsky and Halle used <i>sign</i> and <i>signify</i> for the same point. Where Latin <i>signum</i> comes from is debated: a root meaning follow, or one meaning cut. The teacher&rsquo;s page is <a href="../roots/sign.html">sign</a>, with the root, Saussure&rsquo;s signifier, and the sources. The list to print is the <a href="../lists/family-sign.html">sign spelling list</a>.</p>""", cls="mid")
    return D



def phon_deck():
    """Glow, gleam, glitter (21 November 2026): phonesthemes, from Dante's question whether a sound can mean anything on
    its own ("try growling at a cat"). Clusters, evidence and sources are in phonesthemes.py."""
    D = Deck()
    row = lambda ws, h=96, start=1, dim=False: (f'<div class="wrow{" dim" if dim else ""}">' + "".join(
        f'<div data-s="{start + k}">{word(w, h)}</div>' if start else f'<div>{word(w, h)}</div>' for k, w in enumerate(ws)) + "</div>")
    D.slide("Title", f"""<p class="kicker">A word study &middot; phonesthemes</p>
<h1 class="display">Glow, gleam, glitter</h1>
<p class="subtitle">sounds shared by words with related meanings</p>
{row(["glow", "gleam", "glitter"], 120, 0)}""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "The teacher&rsquo;s page is <a href='../lists/phonesthemes.html'>Sound and meaning</a>, with ten clusters to sort and the sources.", "mid")

    mixed = ["glimmer", "sniff", "crash", "swirl", "glint", "snout", "lump", "swoop", "smash", "glow", "sneeze", "bump"]
    D.slide("Sort", f"""<h2 class="head">Sort these into groups</h2>
{row(mixed, 74, 0)}
<p class="q" data-s="1">Any groups you like. <span data-s="2">How did you decide?</span></p>""",
            "Before anything is explained (22 November 2026: the sort comes first, to start the wondering). Say each word and "
            "let learners group them however they like: by sound, by letters, by meaning. Don&rsquo;t confirm or correct yet; "
            "collect their reasons on the board. The class comes back to this pile near the end, with names for what they found.", steps=2)

    D.slide("grr", f"""<h2 class="head">Growl like a dog: <b class="r">grr</b></h2>
<p class="lede" data-s="1">What does it mean?</p>
<p class="q" data-s="2">Most people say anger, or a warning. You can tell from the sound.</p>""",
            "Let the class growl. <i>Grr</i> is an interjection, like <i>shh</i> and <i>ouch</i>: its sound suggests its "
            "meaning. This study is about a related pattern inside ordinary words: groups of words that share a sound and a "
            "meaning.", steps=2)

    D.slide("-owl", f"""<h2 class="head">Words that end in -owl</h2>
{row(["growl", "howl", "yowl", "scowl", "prowl"], 96)}
<p class="q" data-s="6">All five are angry sounds or looks, or creeping up to hunt.</p>
<div class="wrow dim" data-s="7"><div>{word("bowl", 96)}</div><p class="aside">same letters, a different sound: not in the group</p></div>""",
            "-owl: growl, howl, yowl, scowl, prowl, and the owl that hunts at night. <i>Bowl</i> spells the o of <i>snow</i> with "
            "its ow, so it doesn&rsquo;t sound like the others and isn&rsquo;t in the group. A phonestheme is a shared sound; "
            "the spelling usually shows it.", steps=7)

    D.slide("gl-", f"""<h2 class="head">Words that start with gl-</h2>
{row(["glow", "gleam", "glint", "glitter", "glimmer", "glisten"], 92)}
<p class="q" data-s="7">What do they share? <span data-s="8"><b>Light</b>, and seeing.</span></p>""",
            "Every one of these is about light: glow, gleam, glint, glitter, glimmer, glisten. Add glare, glance and glimpse for "
            "seeing. In one count of written English, about 4 in 10 different gl- words had to do with light or seeing, and "
            "6 in 10 of their uses (Bergen 2004).", steps=8)

    D.slide("Take gl away", f"""<h2 class="head">The words without <b class="r">gl</b></h2>
<div class="chain">
<p data-s="1">gl + ow<small>ow?</small></p>
<p data-s="2">gl + eam<small>eam?</small></p>
<p data-s="3">gl + itter<small>itter?</small></p>
</div>
<p class="q" data-s="4">What&rsquo;s left means nothing, so gl- is not a morpheme. A shared sound like this is a <b>phonestheme</b>.</p>""",
            "Here is the line between a phonestheme and a morpheme. A word sum needs every part to carry meaning: re + play, "
            "sign + al. With gl-, the rest of the word means nothing, so there is no sum. J. R. Firth named this in 1930: a "
            "<i>phonestheme</i>, from Greek <i>ph&omacr;n&emacr;</i>, sound, and <i>aisth&emacr;ma</i>, what is felt.", steps=4)

    D.slide("Not every gl-", f"""<h2 class="head">Not every <b class="r">gl</b> word</h2>
{row(["glove", "glue", "globe", "glum"], 100)}
<p class="q" data-s="5">Many gl- words are about light. Not all of them are.</p>""",
            "A glove, glue and a globe don&rsquo;t shine. Every cluster has words like these. Showing them keeps learners from treating "
            "the pattern as a rule.", steps=5)

    D.slide("An old family", f"""<h2 class="head">Many gl- light words share a root</h2>
<div class="chain"><p data-s="1">*ghel-<small>a very old word: to shine</small></p></div>
{row(["gleam", "glow", "glass", "gold", "yellow"], 90, 2)}
<p class="q" data-s="7">These words all come from one old root meaning <b>to shine</b>.</p>""",
            "The Indo-European root <i>*ghel-</i>, to shine, is behind gleam, glow, glass, glare, glimmer, glitter and glisten. "
            "It is also behind gold and yellow (Indo-European Lexicon, University of Texas, after Pokorny). So the gl- light words are "
            "partly one word family and partly words that joined the group later.", steps=7)

    D.slide("sn-", f"""<h2 class="head">Words that start with sn-</h2>
{row(["sniff", "snout", "sneeze", "snore", "snort"], 96)}
<p class="q" data-s="6">The <b>nose</b>.</p>
<div class="wrow" data-s="7"><p class="aside old">fnese &rarr;</p><div>{word("sneeze", 90)}</div><p class="aside">the Old English word changed its first sound</p></div>""",
            "<i>Sneeze</i> was <i>fn&emacr;san</i> in Old English, and should have come down as <i>fnese</i>. The fn- dropped "
            "out and sn- took its place, perhaps because sn- suited the nose (Anatoly Liberman, OUPblog, 2019). So a group can "
            "change the spelling of a word that joins it. Snail, snake and snow don&rsquo;t fit.", steps=7)

    D.slide("sl-", f"""<h2 class="head">Words that start with sl-</h2>
{row(["slide", "slip", "slick", "slither", "slush", "slime"], 92)}
<p class="q" data-s="7">Sliding and slipping. <span data-s="8">But <b>sleep</b> and <b>slim</b> are not.</span></p>""",
            "sl- was Firth&rsquo;s own first example. A count of the whole dictionary didn&rsquo;t back it up (Otis and Sagi "
            "2008): there are plenty of sl- words that don&rsquo;t slide. Many readers notice the pattern; the numbers do not support it.", steps=8)

    D.slide("sw- and tw-", f"""<h2 class="head">Words that start with sw- and tw-</h2>
<div class="cols2">
<div><p class="lede" data-s="1"><b>sw-</b>: swinging and sweeping</p>{row(["swing", "sway", "swirl", "swoop"], 84, 2)}</div>
<div><p class="lede" data-s="6"><b>tw-</b>: twisting</p>{row(["twist", "twirl", "twitch", "tweak"], 84, 7)}</div>
</div>""",
            "sw- words name swinging, sweeping or circling movements: swing, sway, sweep, swirl, swoop, swish. tw- words name twisting: twist, twirl, twine, "
            "twitch, tweak. Sweet, swan and swamp don&rsquo;t swing.", steps=10)

    D.slide("tw- and two", f"""<h2 class="head">tw- and <b class="r">two</b></h2>
{row(["two", "twin", "twelve", "twenty", "twice", "twig", "between"], 84)}
<p class="q" data-s="8">These come from the old word for <b>two</b>. <span data-s="9">So does <b>twist</b>: two strands.</span></p>""",
            "Indo-European <i>*dwo-</i>, two, gives two, twin, twelve, twenty, twice, between, and twig (where a branch splits). "
            "<i>Twist</i> and <i>twine</i> are in the family too, as thread of two strands. <i>Twirl</i>, <i>tweak</i> and "
            "<i>twitch</i> share only the sound and a related meaning. <i>Between</i> is be + tween, &ldquo;by two&rdquo;, marked with its seam like <i>before</i> and <i>behind</i>.", steps=9)

    D.slide("-ash and -ump", f"""<h2 class="head">Words that end in -ash and -ump</h2>
<div class="cols2">
<div><p class="lede" data-s="1"><b>-ash</b>: a hard, fast hit</p>{row(["bash", "crash", "smash", "splash"], 84, 2)}</div>
<div><p class="lede" data-s="6"><b>-ump</b>: a rounded lump</p>{row(["bump", "lump", "clump", "stump"], 84, 7)}</div>
</div>
<p class="q" data-s="11">And <b>wash</b>? The w changes the a&rsquo;s sound. It isn&rsquo;t in the group.</p>""",
            "-ash: bash, crash, smash, splash, clash, dash, flash. -ump: bump, lump, clump, stump, plump. Cash and ash don&rsquo;t "
            "hit; jump and pump aren&rsquo;t lumps. In <i>wash</i> the a spells a different sound after w, so it falls out of "
            "the cluster altogether.", steps=11)

    D.slide("In your head?", f"""<h2 class="head">What an experiment found</h2>
<p class="lede" data-s="1">People saw pairs like <b>glitter</b> and <b>glow</b>, then read the second word.</p>
<p class="lede" data-s="2">This was faster than for pairs sharing only letters or meaning.</p>
<p class="q" data-s="3">Readers connect words that share both a sound and a meaning.</p>""",
            "Benjamin Bergen, &ldquo;The psychological reality of phonaesthemes,&rdquo; <i>Language</i> 80 (2004): a priming "
            "test with gl- and sn- pairs. Pairs that shared a phonestheme were read faster than pairs that "
            "shared only letters or only meaning. Otis and Sagi (2008) then counted the whole dictionary: gl-, sn-, sw-, tw-, "
            "str-, -ash and -ump held up; sl- didn&rsquo;t.", steps=3)

    D.slide("Sorted", f"""<h2 class="head">Back to the sort</h2>
<div class="sorted">
<div data-s="1"><b>gl-</b>{row(["glimmer", "glint", "glow"], 64, 0)}</div>
<div data-s="2"><b>sn-</b>{row(["sniff", "snout", "sneeze"], 64, 0)}</div>
<div data-s="3"><b>-ash</b>{row(["crash", "smash"], 64, 0)}</div>
<div data-s="4"><b>sw-</b>{row(["swirl", "swoop"], 64, 0)}</div>
<div data-s="5"><b>-ump</b>{row(["lump", "bump"], 64, 0)}</div>
</div>""",
            "The pile from the start, sorted by phonestheme. Compare it with the groups learners made: who sorted by meaning, who "
            "by letters, and where the two agreed. Then go back to the odd ones: glove, snail, sleep, cash.", steps=5)

    D.slide("Make one up", f"""<h2 class="head">Make one up</h2>
<p class="lede" data-s="1">A <b>glimp</b> is probably&hellip; <span data-s="2"><i>a tiny flash of light</i></span></p>
<p class="lede" data-s="3">A <b>snoffle</b> is probably&hellip; <span data-s="4"><i>a small, quick sniff</i></span></p>
<p class="q" data-s="5">Your turn: a gl- word, an sn- word, an -ash word. What do they mean?</p>""",
            "Made-up words test the pattern: learners often agree on what a <i>glimp</i> might be without being told. People coining "
            "new words follow these clusters too. Keep the words silly, not awkward.", steps=5)

    D.slide("For teachers", f"""<h2 class="head">For teachers</h2>
<p class="lede">A phonestheme is a sound many words with a shared meaning have in common. It isn&rsquo;t a morpheme: the rest of the word means nothing alone, so there is no word sum. It isn&rsquo;t a rule either: every cluster has words with the letters but not the meaning. Some clusters are partly old families (gl- from <i>*ghel-</i>, to shine; tw- from <i>*dwo-</i>, two).</p>
<p class="lede">Sources: J. R. Firth, <i>Speech</i> (1930); Bolinger (1949); Marchand (1959); Bergen, <i>Language</i> 80 (2004); Otis and Sagi (2008); Liberman, OUPblog (2019). The ten clusters, each word marked, are on <a href="../lists/phonesthemes.html">Sound and meaning</a>.</p>""", cls="mid")
    return D

def phon_deck_marked():
    """The clusters' words come from every code source (gym, nouns, rule-made), lent to LW.W for this deck only."""
    import phonesthemes
    return with_codes(phon_deck, set(phonesthemes.words()) | {"gold", "yellow", "two"}, strict=False)


# ------------------------------------------------------------------ *(s)teg-: Protect, part by part (24 November 2026)
def protect_deck():
    """For intermediate readers and spellers: every common affix on tect, and what each does to the sound. The root and
    its other roads are on roots/steg.html; this deck stays with tect."""
    D = Deck()
    D.slide("Title", f"""<p class="kicker">A word study &middot; <i>*(s)teg-</i></p>
<h1 class="display">Protect, part by part</h1>
<p class="subtitle">one part, every affix, and what each does to the sound</p>
<div class="pair">{word("protect", 120)}{word("overprotective", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "The page for teachers is <a href=\"../roots/steg.html\">*(s)teg-</a>, with its "
            "<a href=\"../lists/family-steg.html\">spelling list</a>.", "mid")

    sort = ["protection", "unprotected", "protects", "protective", "overprotective", "protector", "protecting", "protectively", "protected"]
    D.slide("What do they share?", f"""<h2 class="head">What these words share</h2>
<div class="cloud">{"".join(f"<span>{w}</span>" for w in sort)}</div>
<p class="lede" data-s="1">Find the part they all have.</p>
<p class="q" data-s="2">Then: what changes from word to word?</p>""",
            "Give the class time before anything is explained. Most will find protect quickly. Ask what the rest of each word "
            "adds, and keep their guesses: the slides that follow test them.", steps=2)

    D.slide("Build protect", f"""<h2 class="head">Build it</h2>
{join(["pro", "tect"], ["in front", "covered"], word("protect", 150), 1,
      "Read it from the end: <b>covered</b> in <b>front</b>. To protect is to keep safe.")}""",
            "Word sum: pro + tect &rarr; <i>protect</i>. Latin <i>pr&#x014D;tegere</i>, to cover in front, to shield: "
            "<i>pr&#x014D;</i>, in front, and <i>tegere</i>, to cover.", steps=4)

    def rows2(head, rows, says, note, extra=""):
        cells = "".join(f'<div data-s="{k + 1}"><span class="w">{w}</span><span class="g">{g}</span></div>' for k, (w, g) in enumerate(rows))
        D.slide(head, f"""<h2 class="head">{head}</h2>
<div class="felt" style="grid-template-columns:1fr">{cells}</div>
<p class="q" data-s="{len(rows) + 1}">{says}</p>{extra}""", note, steps=len(rows) + 1)

    rows2("An old word for cover", [("*(s)teg-", "to cover, often with a roof"), ("Latin <b>tegere</b>", "to cover"),
                                    ("Latin <b>tectus</b>", "covered: the part in <i>protect</i>")],
          "<b>tect</b> means <b>covered</b>.",
          "The root is <i>*(s)teg-</i>, to cover (Watkins 2011). English has words from it by "
          "other routes: <i>thatch</i> and <i>deck</i> (Germanic), <i>tile</i> and <i>toga</i> (Latin), <i>stegosaurus</i> "
          "(Greek <i>stegos</i>, a roof). They are on the <a href=\"../roots/steg.html\">*(s)teg- page</a>. This study stays with tect.")

    D.slide("g to c", f"""<h2 class="head">tect, not teg: g becomes c before t</h2>
<p class="lede" data-s="1" style="margin:0 0 22px">Latin&rsquo;s word for cover was <b>tegere</b>, with a g.</p>
<div class="ishas"><h3>with a g</h3><h3>a c before t</h3>
<p data-s="2">te<b>g</b>ere: to cover</p><p data-s="2">pro<b>tect</b>: covered in front</p>
<p data-s="3">le<b>g</b>end</p><p data-s="3">col<b>lect</b></p>
<p data-s="4">re<b>g</b>al</p><p data-s="4">di<b>rect</b></p></div>
<p class="lede" data-s="5">Say /g/, then /k/. Your tongue is in the same place.</p>
<p class="q" data-s="6">Before a t, Latin&rsquo;s g became c.</p>""",
            "Latin <i>tegere</i>, <i>tectus</i>; <i>legere</i>, <i>lectus</i>; <i>regere</i>, <i>rectus</i>. Allen and Greenough "
            "give the rule: g before t became c (&sect;15.10). /k/ is /g/ without the voice, and the t that followed has no voice "
            "either. English borrowed the past forms, so the parts are tect, lect and rect.", steps=6)

    D.slide("-s, -ed, -ing", f"""<h2 class="head">Add an ending. Watch the word.</h2>
{grow(["protect", "protects", "protected", "protecting"],
      ["protect", "<b>+ s</b>: does it now", "<b>+ ed</b>: already done", "<b>+ ing</b>: doing it now"], 200, 1)}
<p class="lede" data-s="4">Count the beats: pro-tect, pro-tects, pro-tec-ted, pro-tec-ting.</p>""",
            "Word sums: pro + tect + s, pro + tect + ed, pro + tect + ing. Each word fades into the next at the same size, so "
            "only the new ending and its marks change. Ask which ending adds a syllable.", steps=4)

    D.slide("-ed, three sounds", f"""<h2 class="head"><b class="r">-ed</b>: one spelling, three sounds</h2>
<div class="ishas tri edgrid"><h3>/t/: one swoop</h3><h3>/d/: one swoop</h3><h3>/id/: a swoop of its own</h3>
<div data-s="1">{word("jumped", 92)}</div><div data-s="1">{word("played", 92)}</div><div data-s="1">{word("protected", 92)}</div>
<div data-s="2">{word("looked", 92)}</div><div data-s="2">{word("rained", 92)}</div><div data-s="2">{word("detected", 92)}</div>
<div data-s="3">{word("helped", 92)}</div><div data-s="3">{word("filled", 92)}</div><div data-s="3">{word("landed", 92)}</div></div>
<p class="lede" data-s="4">Count the swoops: one for each syllable.</p>
<p class="lede" data-s="5">protect ends in /t/. land ends in /d/.</p>
<p class="q" data-s="6">After /t/ or /d/, -ed is a syllable of its own.</p>""",
            "The marks show it. In <i>jumped</i> and <i>played</i> the e of -ed sits in a cone, not said, and the word keeps "
            "one syllable swoop. In <i>protected</i> and <i>landed</i> the e is said, and -ed starts a swoop of its own. "
            "-ed spells /t/ after a sound made without the voice (p, k, s, f, sh, ch) and /d/ after one made with it, vowels "
            "included. After t or d it adds a syllable, so <i>protected</i> has three. "
            "Spelling these jumpt or playd would lose the ending, and with it the meaning: already done.", steps=6)

    D.slide("Build protection", f"""<h2 class="head">Name the act</h2>
{join(["pro", "tect", "ion"], ["in front", "covered", "the act of"], word("protection", 150), 1,
      "From the end: <b>the act of</b> covering in front. Protection keeps you safe.")}""",
            "Word sum: pro + tect + ion &rarr; <i>protection</i>. A suffix that starts with a vowel joins tect with no change "
            "to its spelling.", steps=4)

    D.slide("The t in protection", f"""<h2 class="head">The t in <b class="r">protection</b> spells /sh/</h2>
{grow(["protect", "protection"], ["the t is said", "<b>ti</b> spells /sh/, and the t stays"], 210, 1)}
<p class="lede" data-s="2">act, action &middot; collect, collection &middot; direct, direction</p>
<p class="q" data-s="3">Spell the part, not the sound: <b>tect + ion</b>.</p>""",
            "Watch the t: a black circle in <i>protect</i>, and a green bar under ti in <i>protection</i>. The green bar "
            "marks one sound spelled with two letters. The t never leaves the spelling, so <i>protection</i> still shows "
            "<i>protect</i>. A learner who writes protecshun has spelled the sound and lost the word.", steps=3)

    def ladder(head, rows, q, note):
        cells = "".join(f'<div data-s="{k + 1}">{word(w, 150)}<span class="g">{g}</span></div>' for k, (w, g) in enumerate(rows))
        D.slide(head, f"""<h2 class="head">{head}</h2>
<div class="fam ladder">{cells}</div>
<p class="q" data-s="{len(rows) + 1}">{q}</p>""", note, steps=len(rows) + 1)

    ladder("Two more endings", [("protective", "<b>+ ive</b>: that protects"), ("protector", "<b>+ or</b>: one who protects")],
           "<b>-or</b> sounds like -er. It is the ending in actor and collector.",
           "Word sums: pro + tect + ive &rarr; <i>protective</i>; pro + tect + or &rarr; <i>protector</i>. -or is also the "
           "ending in <i>actor</i>, <i>collector</i>, <i>conductor</i> and "
           "<i>detector</i>. -er is the ending in <i>teacher</i> and <i>painter</i>.")

    D.slide("The e on -ive", f"""<h2 class="head">The e on <b class="r">-ive</b></h2>
<div class="pair" style="margin-top:0">{word("protective", 190, steps=1)}</div>
<p class="lede" data-s="7">The e is silent. The i stays short.</p>
<p class="lede" data-s="8">English words don&rsquo;t end in v: have, give, live, active.</p>
<p class="q" data-s="9">The e is there because the word would end in v.</p>""",
            "The marks come in a layer at a time: the circles, the cup on the short i, then the e that isn&rsquo;t said. The e of -ive makes no vault: the i is short. English spelling avoids a final v, so <i>give</i>, "
            "<i>have</i> and <i>live</i> carry an e that does nothing to the vowel. A few short new words break it, such as "
            "<i>rev</i>.", steps=9)

    D.slide("-ly and -ness", f"""<h2 class="head">Keep going</h2>
{grow(["protective", "protectively", "protectiveness"],
      ["protective", "<b>+ ly</b>: in a protective way", "<b>+ ness</b>: being protective"], 190, 1)}
<p class="lede" data-s="3">-ly and -ness start with a consonant. The e stays.</p>
<p class="q" data-s="4">Before a vowel, the e drops: active, activity.</p>""",
            "Word sums: pro + tect + ive + ly &rarr; <i>protectively</i>; pro + tect + ive + ness &rarr; <i>protectiveness</i>. "
            "The usual rule for a final e: it drops before a suffix that starts with a vowel, as in act + iv(e) + ity &rarr; "
            "<i>activity</i>. It stays before one that starts with a consonant.", steps=4)

    D.slide("un-", f"""<h2 class="head">A part at the front</h2>
{join(["un", "protect", "ed"], ["not", "keep safe", "done"], word("unprotected", 130), 1,
      "<b>un-</b> means <b>not</b>: not protected.")}""",
            "Word sum: un + pro + tect + ed &rarr; <i>unprotected</i>. A prefix joins with no change to either part. The -ed "
            "is still a syllable of its own after the t: un-pro-tec-ted.", steps=4)
    D.slide("over-", f"""<h2 class="head">And another</h2>
{join(["over", "protect", "ive"], ["too much", "keep safe", "that tends to"], word("overprotective", 120), 1,
      "<b>over-</b> means <b>too much</b>: protective, too much.")}""",
            "Word sum: over + pro + tect + ive &rarr; <i>overprotective</i>. One word, no hyphen. Two prefixes now stand before "
            "tect, and each keeps its spelling.", steps=4)

    syl = lambda parts, hit: ('<span class="dot">&middot;</span>'.join(f'<span class="hit">{p.upper()}</span>' if i == hit else f"<span>{p}</span>"
                                                                      for i, p in enumerate(parts)))
    beats = [(["pro", "tect"], 1), (["pro", "tec", "tion"], 1), (["un", "pro", "tec", "ted"], 2), (["o", "ver", "pro", "tec", "tive"], 3)]
    lines = "".join(f'<p class="syl" style="font-size:66px;margin:0 0 6px"{"" if k == 0 else f" data-s={chr(34)}{k}{chr(34)}"}>{syl(p, h)}</p>'
                    for k, (p, h) in enumerate(beats))
    D.slide("The beat", f"""<h2 class="head">Where the beat falls</h2>
{lines}
<p class="lede" data-s="4">The beat stays on <b class="r">tect</b> every time.</p>
<p class="lede" data-s="5">The o of pro is weak, like the a in about.</p>""",
            "-ion and -ive put the main stress on the syllable just before them, and in this family that syllable is tect "
            "already. So nothing moves, and the vowels hold. Compare <i>experiment</i> and <i>experimental</i> in "
            "<a href=\"per.html\">Try it out</a>, where the beat moves. The o of <i>pro-</i> is clear where pro- has the "
            "stress: <i>prologue</i>, <i>program</i>.", steps=5)

    D.slide("Build detect", f"""<h2 class="head">Take the cover off</h2>
{join(["de", "tect"], ["off, away", "covered"], word("detect", 150), 1,
      "From the end: the cover taken <b>off</b>. To detect is to find out.")}""",
            "Word sum: de + tect &rarr; <i>detect</i>. Watkins 2011 lists <i>detect</i> under Latin <i>tegere</i>, to cover. "
            "A detective&rsquo;s job is finding out.", steps=4)

    D.slide("The detect words", f"""<h2 class="head">The same endings on <b class="r">detect</b></h2>
{grow(["detect", "detective", "detection", "detector"],
      ["detect", "<b>+ ive</b>: one whose job is finding out", "<b>+ ion</b>: the finding out", "<b>+ or</b>: a thing that finds"], 210, 1)}
<p class="lede" data-s="4">The same sound changes come with each ending.</p>""",
            "Word sums: de + tect + ive, de + tect + ion, de + tect + or; and un + de + tect + ed &rarr; <i>undetected</i>. "
            "Ask learners to say which sound changes before you click: the ti of <i>detection</i>, the silent e of "
            "<i>detective</i>.", steps=4)

    D.slide("The tect matrix", f"""<h2 class="head">The <b class="r">tect</b> matrix</h2>
<div class="matrix">
<div class="mbox" data-s="1"><span>un</span><span>over</span></div>
<div class="mbox" data-s="1"><span>pro</span><span>de</span></div>
<div class="mbox mbase">tect</div>
<div class="mcols" data-s="2"><div class="mbox"><span>s</span><span>ed</span><span>ing</span><span>ion</span><span>ive</span><span>or</span></div>
<div class="mbox"><span>ly</span><span>ness</span><span>s</span></div></div>
</div>
<div class="paths" data-s="3"><span><b>un + pro + tect + ed</b></span><span><b>over + pro + tect + ive</b></span><span><b>pro + tect + ive + ness</b></span><span><b>de + tect + or + s</b></span></div>
<p class="q" data-s="4">Read across. Which paths make words?</p>""",
            "The word matrix is Melvyn Ramsden&rsquo;s (Real Spelling), brought into classrooms by Pete Bowers as structured word "
            "inquiry. Read left to right, skipping any box. Not every path is a word (<i>over + de + tect</i>): check each by saying it and using it in a sentence. The last column follows "
            "<i>ive</i> or <i>or</i>.", steps=4)

    D.slide("Your turn", f"""<h2 class="head">Your turn</h2>
<ol class="blanks" style="gap:26px;font-size:48px">
<li>The roof gives <span class="gap"><span class="ans" data-s="1">protection</span></span> from the rain.</li>
<li>The seeds were left <span class="gap"><span class="ans" data-s="2">unprotected</span></span> in the frost.</li>
<li>The case was solved by a <span class="gap"><span class="ans" data-s="3">detective</span></span>.</li>
<li>The smoke <span class="gap"><span class="ans" data-s="4">detector</span></span> beeped.</li>
<li>Put a <span class="gap"><span class="ans" data-s="5">protective</span></span> cover on the book.</li>
</ol>""",
            "Say each sentence with the blank first, and let the class build the word before the click shows it. The "
            "<a href=\"../lists/family-steg.html\">spelling list</a> has more to build and use.", steps=5)

    D.slide("For teachers", f"""<h2 class="head">For teachers</h2>
<p class="lede">Word sums: pro + tect &rarr; <i>protect</i>; pro + tect + ed; pro + tect + ion; pro + tect + ive + ly; pro + tect + ive + ness; pro + tect + or; un + pro + tect + ed; over + pro + tect + ive; de + tect + ive; de + tect + ion; un + de + tect + ed.</p>
<p class="lede">The root and its family follow the <a href="https://lrc.la.utexas.edu/lex/master/1879">Indo-European Lexicon, (s)teg-</a> and <a href="https://www.etymonline.com/word/*(s)teg-">Etymonline</a>. Latin&rsquo;s g before t: <a href="https://dcc.dickinson.edu/grammar/latin/phonetic-changes">Allen and Greenough, &sect;15.10</a>.</p>
<p class="lede">The teacher&rsquo;s page is <a href="../roots/steg.html">*(s)teg-</a>; the list to print is the <a href="../lists/family-steg.html">*(s)teg- spelling list</a>. The marks are on the <a href="../notations.html">marks</a> page.</p>""", cls="mid")
    return D


def protect_deck_marked():
    """The family's words have checked codes in family_codes.json; lent to LW.W for this deck."""
    return with_codes(protect_deck, ["jumped", "played", "looked", "rained", "helped", "filled", "landed", "protect", "protects", "protected", "protecting", "protection", "protective", "protectively",
                                     "protectiveness", "protector", "unprotected", "overprotective", "detect", "detective",
                                     "detection", "detector"])


# ------------------------------------------------------------------ form: Form, inform, information (25 November 2026)
def form_deck():
    """For learners: form, the in- of inform, -ation written whole where there is no -ate verb (option 2), the beat moving,
    the two in- prefixes, and information beside Ukrainian інформація."""
    import cognate
    D = Deck()
    D.slide("Title", f"""<p class="kicker">A word study &middot; <i>form</i></p>
<h1 class="display">Form, inform, information</h1>
<p class="subtitle">a shape, and the words built on it</p>
<div class="pair">{word("form", 120)}{word("information", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "The page for teachers is <a href=\"../roots/form.html\">form</a>, with its "
            "<a href=\"../lists/family-form.html\">spelling list</a>, its matrix and its morpheme cards.", "mid")

    sort = ["uniform", "information", "informal", "transform", "formation", "platform", "reform", "formal", "informative"]
    D.slide("What do they share?", f"""<h2 class="head">What these words share</h2>
<div class="cloud">{"".join(f"<span>{w}</span>" for w in sort)}</div>
<p class="lede" data-s="1">Find the part they all have.</p>
<p class="q" data-s="2">What could it mean in all of them?</p>""",
            "Let the class find form, then guess a meaning that fits every word. A shape works for all of them, "
            "<i>information</i> included: a shape put into a mind.", steps=2)

    D.slide("Build inform", f"""<h2 class="head">Build it</h2>
{join(["in", "form"], ["into", "a shape"], word("inform", 150), 1,
      "From the end: a <b>shape</b> put <b>into</b> a mind. To inform is to tell.")}""",
            "Word sum: in + form &rarr; <i>inform</i>. Latin <i>inf&omacr;rm&amacr;re</i> meant to give shape to, and was used "
            "for shaping a mind: to train, to tell. English took it through Old French <i>enformer</i> (Dictionary.com).", steps=4)

    D.slide("Build information", f"""<h2 class="head">And the noun</h2>
{join(["in", "form", "ation"], ["into", "a shape", "the act of"], word("information", 140), 1,
      "From the end: <b>the act of</b> informing. Information is what informs you.")}""",
            "Word sum: in + form + ation &rarr; <i>information</i>. The next slide asks why -ation is one part here.", steps=4)

    D.slide("Where is informate?", f"""<h2 class="head">No <b class="r">informate</b> inside</h2>
<div class="ishas"><h3>an -ate verb inside</h3><h3>no -ate verb inside</h3>
<p data-s="1">educate &rarr; educat<b>ion</b></p><p data-s="2">inform &rarr; inform<b>ation</b></p>
<p data-s="1">create &rarr; creat<b>ion</b></p><p data-s="2">form &rarr; form<b>ation</b></p></div>
<p class="lede" data-s="3">educate is a word: educat(e) + ion.</p>
<p class="lede" data-s="4">informate isn&rsquo;t: in + form + ation.</p>
<p class="q" data-s="5">No -ate verb? Write <b>-ation</b> as one part.</p>""",
            "English has the verb <i>inform</i>, which came through Old French (Dictionary.com, <i>inform</i>), and no "
            "common verb <i>informate</i>. English also uses -ation on its own verbs: <i>flirtation</i>, "
            "<i>starvation</i> (affixes.org). <i>Informate</i> does exist as a rare word: Kaikki gives it as coined by Shoshana Zuboff in 1988, for turning "
            "work into information. Ask the class what it could mean before you tell them.", steps=5)

    syl = lambda parts, hit: ('<span class="dot">&middot;</span>'.join(f'<span class="hit">{p.upper()}</span>' if i == hit else f"<span>{p}</span>"
                                                                      for i, p in enumerate(parts)))
    beats = [(["form"], 0), (["for", "mal"], 0), (["for", "ma", "tion"], 1), (["for", "mal", "i", "ty"], 1)]
    lines = "".join(f'<p class="syl" style="font-size:70px;margin:0 0 6px"{"" if k == 0 else f" data-s={chr(34)}{k}{chr(34)}"}>{syl(p, h)}</p>'
                    for k, (p, h) in enumerate(beats))
    D.slide("The beat moves", f"""<h2 class="head">Say them. The beat moves.</h2>
{lines}
<p class="lede" data-s="4">When the beat leaves form, its or goes weak.</p>
<p class="q" data-s="5">The sound changes. The spelling stays <b class="r">form</b>.</p>""",
            "-ation, -al with -ity, and most Latin endings move the main stress onto the syllable just before them. In "
            "<i>formation</i> the or of form is weak, close to the er of <i>her</i>. The spelling keeps form, so the word "
            "still shows its family.", steps=5)

    D.slide("Two in- prefixes", f"""<h2 class="head">Two prefixes spelled <b class="r">in-</b></h2>
<div class="ishas"><h3>in-: in, into</h3><h3>in-: not</h3>
<div data-s="1">{word("inform", 110)}</div><div data-s="2">{word("informal", 110)}</div></div>
<p class="lede" data-s="3">inform: put a shape in. informal: not formal.</p>
<p class="q" data-s="4">The meaning tells you which in- you have.</p>""",
            "Latin had two prefixes spelled in-: one meaning in or into (<i>inform</i>, <i>induce</i>), one meaning not "
            "(<i>informal</i>, <i>invisible</i>). English spells both in-. Ask learners to sort a few: <i>include</i>, "
            "<i>incorrect</i>, <i>insert</i>, <i>inactive</i>.", steps=4)

    def ladder(head, rows, q, note):
        cells = "".join(f'<div data-s="{k + 1}">{word(w, 120)}<span class="g">{g}</span></div>' for k, (w, g) in enumerate(rows))
        D.slide(head, f"""<h2 class="head">{head}</h2>
<div class="fam ladder">{cells}</div>
<p class="q" data-s="{len(rows) + 1}">{q}</p>""", note, steps=len(rows) + 1)

    ladder("A part at the front", [("transform", "<b>trans-</b>: across. Change the form completely."),
                                   ("uniform", "<b>uni-</b>: one. One form for everyone."),
                                   ("reform", "<b>re-</b>: again. Shape it again, better.")],
           "Each prefix joins form with no change to either part.",
           "Word sums: trans + form, uni + form, re + form. <i>Platform</i> is plat + form: a flat form. Add the endings next: "
           "<i>transformation</i>, <i>uniformity</i>, <i>reformer</i>.")

    D.slide("The form matrix", f"""<h2 class="head">The <b class="r">form</b> matrix</h2>
<div class="matrix">
<div class="mbox" data-s="1"><span>mis</span><span>dis</span><span>un</span></div>
<div class="mbox" data-s="1"><span>in</span><span>re</span><span>trans</span><span>con</span><span>de</span><span>uni</span></div>
<div class="mbox mbase">form</div>
<div class="mcols" data-s="2"><div class="mbox"><span>al</span><span>ation</span><span>ative</span><span>er</span><span>ity</span><span>s</span><span>ed</span><span>ing</span></div>
<div class="mbox"><span>ity</span><span>ly</span><span>s</span></div></div>
</div>
<div class="paths" data-s="3"><span><b>mis + in + form + ation</b></span><span><b>un + in + form + ed</b></span><span><b>trans + form + ation</b></span><span><b>form + al + ity</b></span></div>
<p class="q" data-s="4">Read across. Which paths make words?</p>""",
            "The word matrix is Melvyn Ramsden&rsquo;s (Real Spelling), brought into classrooms by Pete Bowers as structured word "
            "inquiry. Read left to right, skipping any box. Not every path is a word (<i>uni + in + form</i>): say it, use "
            "it, check it. The family page has this matrix to tap, with every form of every word.", steps=4)

    D.slide("Ukrainian", f"""<h2 class="head">The same word in Ukrainian</h2>
<div class="cog-slide">{cognate.block(steps=True)}</div>
<p class="lede" data-s="6">English ti spells /sh/. Ukrainian &#1094; spells /ts/.</p>
<p class="q" data-s="7">Cognates: words in two languages with one origin.</p>""",
            "Both words come from Latin <i>inf&omacr;rm&amacr;ti&omacr;</i>. Each column comes in on a click: in and &#1110;&#1085;, "
            "form and &#1092;&#1086;&#1088;&#1084;, ation and &#1072;&#1094;&#1110;, then &#1103;. The &#1103; at the end "
            "changes with the word&rsquo;s job in a sentence; that&rsquo;s all learners need about it. Both stress the same "
            "syllable: in-for-MA-tion. Strictly the two are borrowings of one Latin word, which the site counts as cognates "
            "in the plain sense. Ask what is the same: the parts, in the same order. Learners who speak Ukrainian can say "
            "it for the class.", steps=7)

    D.slide("Your turn", f"""<h2 class="head">Your turn</h2>
<ol class="blanks" style="gap:26px;font-size:48px">
<li>The map has <span class="gap"><span class="ans" data-s="1">information</span></span> about the park.</li>
<li>Heat can <span class="gap"><span class="ans" data-s="2">transform</span></span> ice into water.</li>
<li>The team has a blue <span class="gap"><span class="ans" data-s="3">uniform</span></span>.</li>
<li>Jeans are fine: the dinner is <span class="gap"><span class="ans" data-s="4">informal</span></span>.</li>
<li>The sign will <span class="gap"><span class="ans" data-s="5">inform</span></span> you of the rules.</li>
</ol>""",
            "Say each sentence with the blank first, and let the class build the word before the click shows it. The "
            "<a href=\"../lists/family-form.html\">spelling list</a> has more to build and use.", steps=5)

    D.slide("For teachers", f"""<h2 class="head">For teachers</h2>
<p class="lede">Word sums: in + form &rarr; <i>inform</i>; in + form + ation &rarr; <i>information</i>; form + ation; in + form + al; form + al + ity; trans + form + ation; uni + form; re + form + er; mis + in + form + ation; in + form + ative. Compare educat(e) + ion &rarr; <i>education</i>.</p>
<p class="lede">-ation is written whole where English has no -ate verb (<a href="https://www.affixes.org/-ation.html">affixes.org</a>). <i>informate</i>: Shoshana Zuboff, 1988 (<a href="https://kaikki.org/dictionary/English/meaning/i/in/informate.html">Wiktionary</a>). The Ukrainian forms and pronunciation are Wiktionary&rsquo;s.</p>
<p class="lede">The teacher&rsquo;s page is <a href="../roots/form.html">form</a>, with the matrix to tap, look-alikes (<i>perform</i>, <i>former</i>) and sources. To print: the <a href="../lists/family-form.html">form spelling list</a> and the <a href="../tents/form.html">form morpheme cards</a>.</p>""", cls="mid")
    return D


def form_deck_marked():
    return with_codes(form_deck, ["form", "inform", "information", "informal", "transform", "uniform", "reform"])


# ------------------------------------------------------------------ voiced and unvoiced sounds (28 November 2026)
def voice_deck():
    """For learners: what voiced and unvoiced mean, felt at the throat; the consonant pairs; the sounds with no pair; and
    where English uses it: plural s and past -ed take the voicing of the sound before them. Dante asked for this as a
    lesson of its own, split from the f-to-v study, plainly written, with its point stated (28 November 2026)."""
    D = Deck()
    D.slide("Title", """<p class="kicker">A word study &middot; sounds</p>
<h1 class="display">Voiced and unvoiced</h1>
<p class="subtitle">consonants that come in pairs</p>""",
            "A study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "Main idea: many consonants come in pairs made the same way in the mouth, and the only difference is the voice. "
            "Plural s and past -ed use this.", "mid")

    D.slide("Your voice", """<h2 class="head">Feel your voice</h2>
<p class="lede" data-s="1">Put your hand on the front of your throat.</p>
<p class="q" data-s="2">Say <b>aaa</b>. Your throat shakes.</p>
<p class="lede" data-s="3">That shaking is your voice.</p>""",
            "The shaking is the vocal folds vibrating. All vowels are voiced, so a vowel is the easiest place to feel it.", steps=3)

    D.slide("f and v", """<h2 class="head">Voiced and unvoiced</h2>
<p class="q" data-s="1">Say <b>ffff</b>. Your throat doesn&rsquo;t shake.</p>
<p class="lede" data-s="2">f is <b class="r">unvoiced</b>: just air.</p>
<p class="q" data-s="3">Say <b>vvvv</b>. Your throat shakes.</p>
<p class="lede" data-s="4">v is <b class="r">voiced</b>: air and your voice.</p>
<p class="q" data-s="5">Your lips and teeth are in the same place for both.</p>""",
            "Unvoiced is also called voiceless. Keep the hand on the throat, and go back and forth between ffff and vvvv "
            "without stopping. The mouth doesn&rsquo;t move; only the voice switches on and off.", steps=5)

    pairs = [("f", "an", "v", "an"), ("s", "ip", "z", "ip"), ("p", "at", "b", "at"), ("t", "en", "d", "en"), ("c", "oat", "g", "oat"),
             ("ch", "eap", "j", "eep"), ("th", "in", "th", "is"), ("sh", "ip", "s", " in measure")]
    rows = "".join(f'<p data-s="{k + 1}"><b>{a}</b>{b}</p><p data-s="{k + 1}"><b>{c}</b>{d}</p>' for k, (a, b, c, d) in enumerate(pairs))
    D.slide("The pairs", f"""<h2 class="head">Eight pairs</h2>
<div class="ishas tight" style="max-width:900px"><h3>unvoiced</h3><h3>voiced</h3>
{rows}</div>""",
            "Say each pair with a hand on the throat. Each pair is made in the same place in the mouth. Th spells both sounds "
            "of a pair: unvoiced in <i>thin</i>, voiced in <i>this</i>. The voiced partner of sh has no letters of its own: it "
            "is the s of <i>measure</i>.", steps=len(pairs))

    D.slide("No pair", """<h2 class="head">Sounds with no pair</h2>
<p class="lede" data-s="1">Every vowel is voiced.</p>
<p class="q" data-s="2">So are <b>m</b>, <b>n</b>, <b>ng</b>, <b>l</b>, <b>r</b>, <b>w</b> and <b>y</b>.</p>
<p class="lede" data-s="3">h is unvoiced. It is just a breath.</p>""",
            "These sounds have no partner in English, so they never switch. The next slides need one fact from this: a vowel "
            "or one of these sounds counts as voiced.", steps=3)

    rows = "".join(f'<div data-s="{k + 1}">{word(w, 110)}<span class="g">{g}</span></div>' for k, (w, g) in
                   enumerate([("cats", "after t, unvoiced: s spells /s/"), ("dogs", "after g, voiced: s spells /z/"),
                              ("dishes", "after sh: es adds a syllable")]))
    D.slide("Plural s", f"""<h2 class="head">The s at the end of a plural</h2>
<div class="fam ladder">{rows}</div>
<p class="q" data-s="4">The s matches the sound before it.</p>""",
            "After an unvoiced sound, plural s is unvoiced, /s/. After a voiced sound, it is voiced, /z/. After s, z, sh, ch "
            "and j sounds it takes a vowel and adds a syllable. The spelling is s or es every time.", steps=4)

    sorts = [("cups", "bugs"), ("maps", "pens"), ("books", "cars"), ("hats", "trees")]
    rows = "".join(f'<p data-s="{k + 1}">{a}</p><p data-s="{k + 1}">{b}</p>' for k, (a, b) in enumerate(sorts))
    D.slide("Sort the s", f"""<h2 class="head">What the s spells: /s/ or /z/</h2>
<div class="ishas" style="max-width:900px"><h3>s spells /s/</h3><h3>s spells /z/</h3>
{rows}</div>
<p class="q" data-s="{len(sorts) + 1}">Check the sound before the s.</p>""",
            "Before each click, say both words and ask which column each goes in. <i>Trees</i> and <i>cars</i> end in a voiced "
            "sound before the s (a vowel, an r), so their s spells /z/.", steps=len(sorts) + 1)

    rows = "".join(f'<div data-s="{k + 1}">{word(w, 110)}<span class="g">{g}</span></div>' for k, (w, g) in
                   enumerate([("jumped", "after p, unvoiced: -ed spells /t/"), ("rained", "after n, voiced: -ed spells /d/"),
                              ("wanted", "after t: -ed adds a syllable")]))
    D.slide("Past -ed", f"""<h2 class="head">The same thing happens with <b class="r">-ed</b></h2>
<div class="fam ladder">{rows}</div>
<p class="q" data-s="4">The -ed matches the sound before it too.</p>""",
            "After an unvoiced sound, -ed spells /t/; after a voiced sound, /d/. After t or d it adds a syllable. The "
            "<i>protect</i> word study shows this with the syllable marks.", steps=4)

    D.slide("f and v in a few words", f"""<h2 class="head">One more place: f and v</h2>
<div class="pair" data-s="1">{word("knife", 110)}{word("knives", 110)}</div>
<p class="lede" data-s="2">In a few old words, f changes to v in the plural.</p>
<p class="q" data-s="3">The word study <i>Knife, knives</i> tells why.</p>""",
            "Plural s and -ed change with every word, and the spelling doesn&rsquo;t show it. The f-to-v change happens in "
            "only a few words, and the spelling does show it. The <a href=\"fv.html\">Knife, knives</a> study goes through them.", steps=3)

    qs = [("z in <i>zoo</i>", "voiced"), ("s in <i>sun</i>", "unvoiced"), ("b in <i>bus</i>", "voiced"), ("p in <i>pig</i>", "unvoiced"),
          ("g in <i>goat</i>", "voiced"), ("k in <i>kite</i>", "unvoiced")]
    items = "".join(f'<li>{q} <span class="gap"><span class="ans" data-s="{k + 1}">{a}</span></span></li>' for k, (q, a) in enumerate(qs))
    D.slide("Your turn", f"""<h2 class="head">Sort them: voiced or unvoiced</h2>
<ol class="blanks" style="gap:22px;font-size:48px">{items}</ol>""",
            "Hand on the throat for each one, before the click. Then ask for the partner of each sound: z and s, b and p, g and k.",
            steps=len(qs))

    D.slide("For teachers", """<h2 class="head">For teachers</h2>
<p class="lede">Voiced sounds are made with the vocal folds vibrating; unvoiced (voiceless) sounds are not. English has eight voiced and unvoiced pairs of consonants.</p>
<p class="lede">Plural s, possessive s, third person s and past -ed all take the voicing of the sound before them. The change is automatic, and English spells each ending one way.</p>
<p class="lede">The <a href="fv.html">Knife, knives</a> study is the follow-on: an old voicing change that the spelling does show.</p>""", cls="mid")
    return D


def voice_deck_marked():
    return with_codes(voice_deck, ["cats", "dogs", "dishes", "jumped", "rained", "wanted", "knife", "knives"], strict=False)


# ------------------------------------------------------------------ one and its family (9 December 2026)
ONE_DRAWN = ["one", "won", "once", "only", "alone", "lone", "lonely", "atone", "none", "an", "any", "stone", "cone", "union", "uniform", "unicorn",
             "inch", "ounce"]


def one_deck():
    """For learners: one is said with a w that has no letter. The o spells its name in alone, lone, only and atone, which is
    how one was once said. Then the family: once, none, an and a, any, Latin uni, inch and ounce. Dante asked for a
    presentation on one with lone, only, once and ounce (9 December 2026). Sources are in the notes and on the last slide."""
    D = Deck()
    rows = lambda items, h=104: "".join(f'<div data-s="{k + 1}">{word(w, h)}<span class="g">{g}</span></div>' for k, (w, g) in enumerate(items))
    D.slide("Title", f"""<p class="kicker">A word study &middot; a family</p>
<h1 class="display">One</h1>
<p class="subtitle">a word you can&rsquo;t sound out, and its family</p>
<div class="pair">{word("one", 120)}{word("alone", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "The page for teachers is <a href=\"../roots/oino.html\">*oi-no-</a>, with every word in the family and its sources.", "mid")

    D.slide("Say it", f"""<h2 class="head">Say this word</h2>
<div class="pair">{word("one", 150)}</div>
<p class="q" data-s="1">It starts with &lsquo;w&rsquo; said as in <b>wet</b>.</p>
<p class="lede" data-s="2">Look at the spelling. There is no w.</p>
<p class="lede" data-s="3">Here the o does not spell its name.</p>""",
            "<i>One</i> can&rsquo;t be sounded out. Ask what the class would write if they had only heard it: <i>wun</i>. "
            "The next slides show where the spelling comes from.", steps=3)

    D.slide("One inside other words", f"""<h2 class="head">Find <b class="r">one</b> in each word</h2>
<div class="fam">{rows([("alone", "by yourself"), ("lone", "the single one"), ("only", "just this one"), ("atone", "make up for a wrong")])}</div>
<p class="q" data-s="5">In these words the o spells its name.</p>""",
            "Say each word and listen for the o. <i>Only</i> has o and n without the e. Upward and Davidson (2011, p. 187): "
            "the expected pronunciation of <i>one</i> is the one heard in <i>alone</i> and <i>atone</i>.", steps=5)

    D.slide("The same spelling and sound", f"""<h2 class="head">The same spelling, the same sound</h2>
<div class="fam">{rows([("stone", "not in the family"), ("cone", "not in the family"), ("lone", "in the family"), ("alone", "in the family")])}</div>
<p class="q" data-s="5">Long ago, <b>one</b> had &lsquo;o&rsquo; said as in stone.</p>
<p class="lede" data-s="6">Stone and cone are here for the sound. They do not mean one.</p>""",
            "<i>Stone</i> and <i>cone</i> are spelling and sound matches only. Watkins (2011) does not list them under <i>oi-no-</i>: "
            "it sends <i>stone</i> to <i>stei-</i> and has <i>cone</i>, with a &ldquo;possibly&rdquo;, under <i>k&omacr;-</i>, to sharpen. "
            "Read the four words, then say <i>one</i> with the long o of <i>stone</i>. That is the older pronunciation, and "
            "<i>alone</i>, <i>lone</i> and <i>atone</i> kept it.", steps=6)

    D.slide("The sound changed", f"""<h2 class="head">Then the sound changed</h2>
<p class="lede" data-s="1">Some people began to put &lsquo;w&rsquo; said as in wet in front.</p>
<p class="lede" data-s="2">For a long time, people said it both ways.</p>
<p class="q" data-s="3">The w way stayed. The spelling did not change.</p>
<div class="pair" data-s="4">{word("one", 110)}{word("won", 110)}</div>
<p class="lede" data-s="5">Now <b>one</b> is said as <b>won</b> is. They are still two words.</p>
<p class="lede" data-s="6">one: the number 1. &nbsp; won: She won the race.</p>""",
            "Only the sound of <i>one</i> changed. The word did not turn into <i>won</i>, which is the past of <i>win</i> and has its own spelling. "
            "Upward and Davidson (2011, p. 187): a w was added to <i>one</i> and <i>once</i> in popular speech in late Middle English. "
            "Both forms were in use in early modern English, and the w forms became regular in the 17th century. "
            "In 1685 the schoolmaster Christopher Cooper still called the w pronunciation &ldquo;barbarous&rdquo;.", steps=6)

    D.slide("Alone, lone, lonely", f"""<h2 class="head">Words built on <b class="r">one</b></h2>
<div class="fam ladder">{rows([("alone", "al + one: all one"), ("lone", "alone, without the a"), ("lonely", "lone + ly")])}</div>
<p class="q" data-s="4">If you are alone, you are all one: just you.</p>""",
            "Merriam-Webster: <i>alone</i> is Middle English <i>al</i>, all, + <i>one</i>; <i>lone</i> is short for <i>alone</i>. "
            "<i>All</i> is written with one l here, as in <i>also</i> and <i>always</i>, and the seam comes after it. "
            "<i>Lonely</i> is lone + ly: the e of <i>lone</i> stays before a suffix that starts with a consonant.", steps=4)

    D.slide("Only and atone", f"""<h2 class="head">Two more</h2>
<div class="fam ladder">{rows([("only", "one, with -ly"), ("atone", "at + one")])}</div>
<p class="lede" data-s="3">The only cat on the mat is the one cat there.</p>
<p class="lede" data-s="4">To atone is to make things right: to be at one again.</p>""",
            "<i>Only</i> is Old English <i>&amacr;n-l&imacr;c</i> (Bosworth-Toller). Reading it as <i>one</i> with -ly is ours; "
            "the e of <i>one</i> is not in it. Merriam-Webster: <i>atone</i> is from <i>at on</i>, in harmony, at + one.", steps=4)

    D.slide("Once", f"""<h2 class="head">One time</h2>
<div class="pair">{word("once", 130)}</div>
<p class="q" data-s="1">once: <b>one</b> time</p>
<p class="lede" data-s="2">twice: two times</p>
<p class="lede" data-s="3">Both end in &lsquo;s&rsquo; said as in sun, spelled c-e.</p>""",
            "Upward and Davidson (2011, p. 55): <i>once</i> was <i>ones</i> and <i>twice</i> was <i>twies</i>. "
            "They were respelled with -ce to show that the last sound is /s/. <i>Once</i> has the same w sound as <i>one</i>.", steps=3)

    D.slide("None", f"""<h2 class="head">Not one</h2>
<div class="pair">{word("none", 130)}</div>
<p class="q" data-s="1">none: <b>not one</b></p>
<p class="lede" data-s="2">Its o is &lsquo;u&rsquo; said as in sun.</p>
<p class="lede" data-s="3">There were ten plums. Now there are none.</p>""",
            "Watkins (2011) lists <i>none</i> under <i>oi-no-</i>, one, and under <i>ne</i>, not. The site has it on "
            "<a href=\"../roots/ne.html\">*ne</a> too. It keeps the vowel of <i>one</i> without the w.", steps=3)

    D.slide("An and any", f"""<h2 class="head">Small words from the same old word</h2>
<div class="fam ladder">{rows([("an", "an apple: one apple"), ("any", "one, no matter which")])}</div>
<p class="lede" data-s="3"><b>a</b> comes from the same word: a pear, one pear.</p>
<p class="q" data-s="4">some + one &rarr; someone &nbsp; any + one &rarr; anyone</p>""",
            "Watkins (2011), <i>oi-no-</i>: <i>a</i>, <i>an</i>, <i>one</i> and <i>once</i> are all from Old English <i>&amacr;n</i>, one. "
            "<i>Any</i> is from Old English <i>&aelig;nig</i>. Its a spells &lsquo;e&rsquo; said as in <i>bed</i>.", steps=4)

    D.slide("Uni", f"""<h2 class="head">Latin had the word too: <b class="r">uni</b></h2>
<div class="fam ladder">{rows([("uniform", "uni + form: one form for all"), ("unicorn", "a horse in stories, with one horn"), ("union", "many joined as one")])}</div>
<p class="q" data-s="4">When you see uni, think one.</p>""",
            "Watkins (2011): Latin <i>&umacr;nus</i>, one, is from the same root as Old English <i>&amacr;n</i>. "
            "It gives <i>union</i>, <i>unite</i>, <i>unity</i>, <i>uniform</i>, <i>unicorn</i> and <i>universe</i>. "
            "The word sum for <i>union</i> on the site is un + ion.", steps=4)

    D.slide("Inch and ounce", f"""<h2 class="head">Two that hide it</h2>
<div class="pair">{word("inch", 120)}{word("ounce", 120)}</div>
<p class="lede" data-s="1">An inch is one twelfth of a foot.</p>
<p class="q" data-s="2">Inch and ounce were the same Latin word.</p>
<p class="lede" data-s="3">It meant one part out of twelve.</p>""",
            "Watkins (2011): Latin <i>uncia</i>, one twelfth of a unit, gives both <i>inch</i> and <i>ounce</i>. "
            "<i>Uncia</i> is built on <i>&umacr;nus</i>, one. Twelve inches make a foot.", steps=3)

    qs = [("al + one", "alone"), ("one, with -ly", "only"), ("at + one", "atone"), ("not one", "none"), ("one time", "once"),
          ("one horn", "unicorn")]
    items = "".join(f'<li>{q} <span class="gap"><span class="ans" data-s="{k + 1}">{a}</span></span></li>' for k, (q, a) in enumerate(qs))
    D.slide("Your turn", f"""<h2 class="head">Name the word</h2>
<ol class="blanks" style="gap:22px;font-size:48px;grid-template-columns:1fr 1fr">{items}</ol>""",
            "Let the class say or write each word before the click. Then ask which of the six have the w sound (only <i>once</i>) "
            "and which have o spelling its name (<i>alone</i>, <i>only</i>, <i>atone</i>).", steps=len(qs))

    D.slide("For teachers", """<h2 class="head">For teachers</h2>
<p class="lede"><i>One</i> and <i>once</i> have to be learned whole. The spelling is worth it: it is the older pronunciation written down, and it keeps <i>one</i> visible in <i>alone</i>, <i>lone</i>, <i>lonely</i>, <i>only</i>, <i>atone</i> and <i>none</i>.</p>
<p class="lede">Sources: the family is Watkins 2011, <i>oi-no-</i>. The w sound and <i>once</i>, <i>twice</i>: Upward and Davidson, <i>The History of English Spelling</i> (2011), pp. 55 and 187. <i>Alone</i>, <i>lone</i>, <i>atone</i>: <a href="https://www.merriam-webster.com/dictionary/alone">Merriam-Webster</a>. <i>Only</i>: <a href="https://bosworthtoller.com/search?q=anlic">Bosworth-Toller</a>, <i>&amacr;n-l&imacr;c</i>.</p>
<p class="lede">The teacher&rsquo;s page is <a href="../roots/oino.html">*oi-no-</a>, with the word flow, the word tree and <i>eleven</i>.</p>""", cls="mid")
    return D


def one_deck_marked():
    return with_codes(one_deck, ONE_DRAWN)


# ------------------------------------------------------------------ music and the Muses (10 December 2026)
MUSIC_DRAWN = ["music", "musical", "musically", "musician", "museum", "magic", "magician", "magical", "magically", "mind", "remind", "mental", "may", "might", "main"]


def music_deck():
    """For learners: music is mus + ic, an art of the Muses; musical, musician and museum are built on the same base.
    Magic (mag + ic, the art of a magos) was folded in on 14 December 2026 at Dante's request: the two words are not
    family and share -ic and -ian, with the c of -ic joining the i of -ian to spell 'sh' (musician, magician).
    Muse (to think) and amuse look like family and are not. Whether Muse goes back to the root for think is disputed,
    and the deck says so. Dante asked for it on 10 December 2026 after the music words went onto the *men- page."""
    D = Deck()
    rows = lambda items, h=104: "".join(f'<div data-s="{k + 1}">{word(w, h)}<span class="g">{g}</span></div>' for k, (w, g) in enumerate(items))
    D.slide("Title", f"""<p class="kicker">A word study &middot; a family</p>
<h1 class="display">Music and magic</h1>
<p class="subtitle">two words with -ic, and the people who make them</p>
<div class="pair">{word("music", 120)}{word("magic", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "The page for teachers is <a href=\"../roots/men.html\">*men-</a>, with the word flow, the word tree and the sources.", "mid")

    D.slide("The Muses", """<h2 class="head">The Muses</h2>
<p class="lede" data-s="1">Long ago, the Greeks told of nine sisters.</p>
<p class="lede" data-s="2">They were called the <b>Muses</b>.</p>
<p class="lede" data-s="3">They looked after song, poems and the other arts.</p>
<p class="q" data-s="4">Their name is inside some words you know.</p>""",
            "Merriam-Webster, <i>Muse</i>: any of the nine sister goddesses in Greek mythology presiding over song, poetry and the arts and sciences. "
            "Ask what the arts are: singing, dancing, telling tales, making pictures.", steps=4)

    D.slide("Music", f"""<h2 class="head">An art of the Muses</h2>
<div class="pair">{word("music", 150)}</div>
<p class="q" data-s="1">music: <b class="r">mus</b> + ic</p>
<p class="lede" data-s="2">At first, music meant any art of the Muses.</p>
<p class="lede" data-s="3">Now it means the art made of sound.</p>""",
            "Merriam-Webster: <i>music</i> is from Greek <i>mousik&emacr;</i>, any art presided over by the Muses, from <i>Mousa</i>, Muse. "
            "The base is <i>mus</i> and the suffix is -ic, as in <i>comic</i> and <i>topic</i>.", steps=3)

    D.slide("Say it", f"""<h2 class="head">Say it, then look</h2>
<div class="pair">{word("music", 150)}</div>
<p class="lede" data-s="1">The u spells its name.</p>
<p class="lede" data-s="2">The s is &lsquo;z&rsquo; said as in zip.</p>
<p class="q" data-s="3">Two beats: mu, sic. The seam comes after the s.</p>""",
            "The swoop and the seam do not fall in the same place here. The beats are mu and sic; the parts are mus and ic. "
            "The i reaches back over one consonant, which is why the u spells its name.", steps=3)

    D.slide("Build on music", f"""<h2 class="head">Build on <b class="r">music</b></h2>
<div class="fam ladder">{rows([("music", "mus + ic"), ("musical", "mus + ic + al"), ("musically", "mus + ic + al + ly")])}</div>
<p class="q" data-s="4">Each new part goes on the end. The base stays the same.</p>""",
            "Say each word and clap the beats: two, three, four. In <i>musical</i> and <i>musically</i> the a is weak. "
            "Ask for a sentence with each: a musical family, she plays musically.", steps=4)

    D.slide("Magic", f"""<h2 class="head">The art of a magos</h2>
<p class="lede" data-s="1">Long ago, Persia had a group of wise priests.</p>
<p class="lede" data-s="2">The Greeks called one of them a <b>magos</b>.</p>
<div class="pair" data-s="3">{word("magic", 150)}</div>
<p class="q" data-s="4">magic: <b class="r">mag</b> + ic</p>
<p class="lede" data-s="5">At first, magic meant the art of a magos.</p>""",
            "Merriam-Webster: <i>magic</i> is from Greek <i>magik&emacr;</i>, from <i>magos</i>, a magus or sorcerer, a word of Iranian origin. "
            "Its entry for <i>magus</i> gives a member of a priestly class among the ancient Medes and Persians. "
            "The plural is <i>magi</i>, the word used for the wise men from the East.", steps=5)

    D.slide("Two words, one shape", f"""<h2 class="head">Two words built the same way</h2>
<div class="fam ladder">{rows([("music", "mus + ic"), ("magic", "mag + ic")], 120)}</div>
<p class="lede" data-s="3">The Muses and the magi are not the same people.</p>
<p class="q" data-s="4">The two words are not family. They share an ending.</p>""",
            "Each word is a base and -ic. Merriam-Webster gives -ic as of or relating to. "
            "The bases differ in history and meaning, so the shared -ic does not make a family.", steps=4)

    D.slide("Say magic", f"""<h2 class="head">Say them, then look</h2>
<div class="pair">{word("music", 130)}{word("magic", 130)}</div>
<p class="lede" data-s="1">In music, the u spells its name.</p>
<p class="lede" data-s="2">In magic, the a is short, as in <b>map</b>.</p>
<p class="lede" data-s="3">The g is &lsquo;j&rsquo; said as in jam.</p>
<p class="q" data-s="4">The i after it makes the g soft.</p>""",
            "The vowel before -ic is short in most words: <i>magic</i>, <i>comic</i>, <i>topic</i>, <i>panic</i>, <i>logic</i>. "
            "A u keeps its name: <i>music</i>, <i>cubic</i>, <i>tunic</i>. That reading of the pattern is ours. "
            "In <i>magic</i> the beats are mag and ic, so the swoop and the seam fall together.", steps=4)

    D.slide("Build on magic", f"""<h2 class="head">Build on <b class="r">magic</b></h2>
<div class="fam ladder">{rows([("magic", "mag + ic"), ("magical", "mag + ic + al"), ("magically", "mag + ic + al + ly")])}</div>
<p class="q" data-s="4">The same parts went on music: musical, musically.</p>""",
            "Put the two ladders side by side on the board: <i>music, musical, musically</i> and <i>magic, magical, magically</i>. "
            "In both, the i of -ic and the a of -al are weak. Ask for a sentence with each: a magical night, the coin magically came back.", steps=4)

    D.slide("Musician", f"""<h2 class="head">A person who makes music</h2>
<div class="pair">{word("musician", 140)}</div>
<p class="q" data-s="1">musician: <b class="r">mus</b> + ic + ian</p>
<p class="lede" data-s="2">-ian on the end makes the word a person.</p>
<p class="lede" data-s="3">music &rarr; musician</p>""",
            "Merriam-Webster lists -ician as a suffix for a specialist or practitioner, from French <i>-icien</i>: the -ic of words such as <i>rhetoric</i> with -ian. "
            "On this slide the two parts are shown apart, because learners already know <i>music</i>.", steps=3)

    D.slide("Magician", f"""<h2 class="head">A person who does magic</h2>
<div class="pair">{word("magician", 140)}</div>
<p class="q" data-s="1">magician: <b class="r">mag</b> + ic + ian</p>
<p class="lede" data-s="2">magic &rarr; magician</p>
<p class="q" data-s="3">The same two parts go on the end of both bases.</p>""",
            "Ask the class to build it before the click: say <i>magic</i>, then add the part that makes a person. "
            "The first a is weak in <i>magician</i>, and the beat moves to the second part: ma, GI, cian.", steps=3)

    D.slide("Hear the c change", f"""<h2 class="head">The c changes its sound</h2>
<div class="pair">{word("music", 110)}{word("musician", 110)}</div>
<p class="lede" data-s="1">In music, the c is &lsquo;k&rsquo; said as in kit.</p>
<p class="lede" data-s="2">In musician, c-i spells &lsquo;sh&rsquo; said as in ship.</p>
<p class="lede" data-s="3">magic and magician do the same.</p>
<p class="q" data-s="4">The c stays, so you can still see <b>music</b> inside.</p>""",
            "The c of -ic and the i of -ian work as one green unit. The seam falls inside it, between the c and the i. "
            "Spelling the sound with s-h would hide the word <i>music</i>. Keeping the c shows the parts.", steps=4)

    pp = [("electric", "electrician"), ("politics", "politician"), ("mathematics", "mathematician"), ("optics", "optician")]
    cells = "".join(f'<p data-s="{k + 1}">{a2}</p><p data-s="{k + 1}">{b2}</p>' for k, (a2, b2) in enumerate(pp))
    D.slide("More people", f"""<h2 class="head">More words that do this</h2>
<div class="ishas" style="max-width:1000px"><h3>ends in <b>-ic</b></h3><h3>the person</h3>
{cells}</div>
<p class="q" data-s="{len(pp) + 1}">Not family. The same ending, and the same change in the c.</p>""",
            "Say the first word and ask for the person before each click. More pairs: <i>clinic, clinician</i>; <i>logic, logician</i>; "
            "<i>tactic, tactician</i>; <i>statistic, statistician</i>; <i>technical, technician</i>. "
            "<i>Beautician</i> has no -ic word inside it: Merriam-Webster treats -ician there as one suffix.", steps=len(pp) + 1)

    ia = [("library", "librarian"), ("history", "historian"), ("comedy", "comedian"), ("Canada", "Canadian")]
    cells = "".join(f'<p data-s="{k + 1}">{a2}</p><p data-s="{k + 1}">{b2}</p>' for k, (a2, b2) in enumerate(ia))
    D.slide("-ian by itself", f"""<h2 class="head">-ian without -ic</h2>
<div class="ishas" style="max-width:1000px"><h3>the word</h3><h3>the person</h3>
{cells}</div>
<p class="q" data-s="{len(ia) + 1}">No c here, so no &lsquo;sh&rsquo;. You hear the i and the a.</p>""",
            "These show that -ian is a part in its own right. In <i>librarian</i> and <i>historian</i> the y of the base and the i of the ending are one letter. "
            "The <a href=\"../ytoi.html\">y to i</a> page has the convention. The grouping on this slide is ours.", steps=len(ia) + 1)

    D.slide("Museum", f"""<h2 class="head">A place of the Muses</h2>
<div class="pair">{word("museum", 140)}</div>
<p class="q" data-s="1">museum: <b class="r">mus</b> + eum</p>
<p class="lede" data-s="2">Long ago, a museum was a place for the Muses.</p>
<p class="lede" data-s="3">Now it is a place to see old and rare things.</p>""",
            "Merriam-Webster: Latin <i>Museum</i>, a place for learned occupation, from Greek <i>Mouseion</i>, of the Muses. "
            "Three beats: mu, se, um. The e spells its name.", steps=3)

    D.slide("Mosaic", """<h2 class="head">One more, by a long road</h2>
<p class="q" data-s="1"><b>mosaic</b></p>
<p class="lede" data-s="2">A mosaic is a picture made of many small pieces.</p>
<p class="lede" data-s="3">The word started as <b>museum</b> and changed on the way.</p>
<p class="lede" data-s="4">You can&rsquo;t see <b class="r">mus</b> in it any more.</p>""",
            "Merriam-Webster: <i>mosaic</i> is from Medieval Latin <i>musaicum</i>, an alteration of Late Latin <i>musivum</i>, from Latin <i>museum</i>. "
            "It is a relative by history only, so it has no word sum here.", steps=4)

    D.slide("Not in the family", """<h2 class="head">They look like family. They are not.</h2>
<div class="fam ladder"><div data-s="1"><b style="font-size:64px">muse</b><span class="g">to think for a long time: not in the family</span></div>
<div data-s="2"><b style="font-size:64px">amuse</b><span class="g">to make someone smile: not in the family</span></div></div>
<p class="lede" data-s="3">Both came from a French word, <i>muser</i>.</p>
<p class="q" data-s="4">The same letters do not always mean the same family.</p>""",
            "Merriam-Webster: the verb <i>muse</i> is from French <i>muser</i> and has no link to the goddess; <i>amuse</i> is a- + <i>muser</i>. "
            "The test is meaning and history together. <i>Music</i> has a Muse in its history, and <i>amuse</i> does not.", steps=4)

    D.slide("Where Muse came from", """<h2 class="head">Where <b>Muse</b> came from</h2>
<p class="lede" data-s="1">Some people who study words say it meant <b>think</b>.</p>
<p class="lede" data-s="2">Then music and <b>mind</b> would be far-off cousins.</p>
<p class="lede" data-s="3">Other people are not sure.</p>
<p class="q" data-s="4">Nobody knows for certain. That is allowed.</p>""",
            "Watkins (2011) puts Greek <i>Mousa</i> under the root <i>men-</i>, to think, with <i>mind</i> and <i>mental</i>. "
            "Wiktionary&rsquo;s entry calls the origin disputed and lists five proposals. "
            "The <a href=\"../roots/men.html\">*men-</a> page gives both.", steps=4)

    D.slide("The think family", f"""<h2 class="head">If Muse meant <b>think</b></h2>
<div class="fam ladder">{rows([("mind", "the part of you that thinks"), ("remind", "bring back to mind"), ("mental", "of the mind")], 96)}</div>
<p class="q" data-s="4">These would be cousins of music, far back.</p>""",
            "These three are on the <a href=\"../roots/men.html\">*men-</a> page, from the Indo-European Lexicon. Watkins (2011) puts <i>Mousa</i> with them. "
            "None of them has <i>mus</i> in it, so the link is by history and not by spelling.", steps=4)

    D.slide("Where mag came from", """<h2 class="head">Where <b>magos</b> came from</h2>
<p class="lede" data-s="1">The word came to Greek from Old Persian.</p>
<p class="lede" data-s="2">It may be from a root that meant <b>to have power</b>.</p>
<p class="q" data-s="3">That one is a maybe too.</p>""",
            "Watkins (2011) lists <i>magic</i> and <i>magus</i> under the root <i>magh-</i>, to be able or have power, and marks the link as possible. "
            "The same entry has <i>may</i>, <i>might</i>, <i>main</i>, <i>machine</i> and <i>mechanic</i>. "
            "Merriam-Webster traces <i>magic</i> to Old Persian <i>magu&scaron;</i> and stops there.", steps=3)

    D.slide("The power family", f"""<h2 class="head">If magos meant <b>mighty one</b></h2>
<div class="fam ladder">{rows([("may", "at first: be able to"), ("might", "power"), ("main", "at first: power")], 96)}</div>
<p class="lede" data-s="4"><b>machine</b> and <b>mechanic</b> are in this family too.</p>
<p class="q" data-s="5">A machine gives you the power to do a job.</p>""",
            "Watkins (2011), <i>magh-</i>: Old English <i>magan</i>, to be able, gives <i>may</i>; <i>miht</i>, power, gives <i>might</i>; <i>m&aelig;gen</i>, power, gives <i>main</i>. "
            "Greek <i>m&emacr;khan&emacr;</i>, a device, gives <i>machine</i> and <i>mechanic</i>. The page for teachers is <a href=\"../roots/magh.html\">*magh-</a>. "
            "<i>Mechanic</i> is mechan + ic: one more word built with -ic.", steps=5)

    qs = [("mus + ic", "music"), ("mag + ic", "magic"), ("mus + ic + ian", "musician"), ("mag + ic + ian", "magician"),
          ("mus + ic + al", "musical"), ("mus + eum", "museum"), ("electric + ian", "electrician"),
          ("not family: to make someone smile", "amuse")]
    items = "".join(f'<li>{q} <span class="gap"><span class="ans" data-s="{k + 1}">{a}</span></span></li>' for k, (q, a) in enumerate(qs))
    D.slide("Your turn", f"""<h2 class="head">Name the word</h2>
<ol class="blanks" style="gap:22px;font-size:40px;grid-template-columns:1fr 1fr">{items}</ol>""",
            "Let the class say or write each word before the click. Then ask which words have <i>mus</i> in them, which have <i>mag</i>, and which one only looks like family.", steps=len(qs))

    D.slide("For teachers", """<h2 class="head">For teachers</h2>
<p class="lede"><i>Music</i>, <i>musical</i>, <i>musician</i> and <i>museum</i> share the base <i>mus</i>, from Greek <i>Mousa</i>, a Muse (Merriam-Webster). <i>Magic</i> and <i>magician</i> share <i>mag</i>, from Greek <i>magos</i> (Merriam-Webster). The two sets are not related. They share -ic and -ian.</p>
<p class="lede"><i>Mosaic</i> is a relative of <i>music</i> by history. <i>Muse</i>, to think, and <i>amuse</i> are look-alikes from French <i>muser</i>.</p>
<p class="lede">Sources: <a href="https://www.merriam-webster.com/dictionary/music">Merriam-Webster</a> for <i>music</i>, <i>museum</i>, <i>mosaic</i>, <i>muse</i>, <i>amuse</i>, <a href="https://www.merriam-webster.com/dictionary/magic"><i>magic</i></a>, <i>magus</i>, -ic and <a href="https://www.merriam-webster.com/dictionary/-ician">-ician</a>. Watkins 2011, <i>men-</i> and <i>magh-</i>, for the roots. <a href="https://en.wiktionary.org/wiki/%CE%9C%CE%BF%E1%BF%A6%CF%83%CE%B1">Wiktionary</a> for the dispute over <i>Mousa</i>.</p>
<p class="lede">The teacher&rsquo;s page is <a href="../roots/men.html">*men-</a>, where the music words sit beside <i>mind</i>, <i>mental</i> and <i>monitor</i>. The magic words sit on <a href="../roots/magh.html">*magh-</a> beside <i>may</i>, <i>might</i>, <i>main</i> and <i>mechanic</i>.</p>""", cls="mid")
    return D


def music_deck_marked():
    return with_codes(music_deck, MUSIC_DRAWN)


# ------------------------------------------------------------------ f and v: Knife, knives (28 November 2026)
def fv_deck():
    """For learners: the f-to-v pattern, stated first (some f words change f to v in the plural or as a verb); which
    words have it; why v takes an e; where it came from (Old English said f as v between voiced sounds: Scragg, pp. 13&ndash;14); the same change in
    verbs, in words from French, and in th and s; and a summary. Rewritten plainly on 28 November 2026 at Dante's
    request, with voicing moved to its own study (voice) and touched on here in one slide."""
    D = Deck()
    D.slide("Title", f"""<p class="kicker">A word study &middot; <i>f</i> and <i>v</i></p>
<h1 class="display">Knife, knives</h1>
<p class="subtitle">why some f words change to v</p>
<div class="pair">{word("knife", 120)}{word("knives", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "Main idea: a few old English words change f to v in the plural or as a verb. The reason is how Old English "
            "was said. The teacher&rsquo;s page is <a href=\"../fv.html\">From f to v</a>.", "mid")

    pats = [("knife", "knives"), ("leaf", "leaves"), ("wolf", "wolves")]
    cells = "".join(f'<div data-s="{k + 1}">{word(a, 100)}</div><div data-s="{k + 1}">{word(b, 100)}</div>' for k, (a, b) in enumerate(pats))
    D.slide("The pattern", f"""<h2 class="head">The pattern</h2>
<div class="fam" style="gap:14px 90px;max-width:900px">{cells}</div>
<p class="q" data-s="4">In these words, f changes to v in the plural.</p>""",
            "Say each pair before the click shows it. The rest of the study answers three questions: which words do this, "
            "why v has an e after it, and where the change came from.", steps=4)

    D.slide("Hear it", """<h2 class="head">You can hear the change</h2>
<p class="lede" data-s="1">f is unvoiced: just air.</p>
<p class="lede" data-s="2">v is voiced: air and your voice.</p>
<p class="q" data-s="3">Hand on your throat. Say <b>knife</b>, then <b>knives</b>.</p>""",
            "If the class hasn&rsquo;t met voiced and unvoiced, the <a href=\"voice.html\">Voiced and unvoiced</a> study comes "
            "first. Here, one slide is enough: the v of <i>knives</i> is voiced.", steps=3)

    D.slide("Build knives", f"""<h2 class="head">Build it</h2>
{join(["kni(f&rarr;v)e", "s"], ["a tool that cuts", "more than one"], word("knives", 150), 1,
      "From the end: <b>more than one</b> knife.")}""",
            "Word sum: kni(f&rarr;v)e + s &rarr; <i>knives</i>. The base keeps its e; only the f changes. Words ending in f take "
            "-es: lea(f&rarr;v) + es &rarr; <i>leaves</i>.", steps=4)

    sorts = [("leaves", "roofs"), ("wolves", "chiefs"), ("halves", "cliffs"), ("loaves", "beliefs"), ("shelves", "safes")]
    rows = "".join(f'<p data-s="{k + 1}">{a}</p><p data-s="{k + 1}">{b}</p>' for k, (a, b) in enumerate(sorts))
    D.slide("Which ones change?", f"""<h2 class="head">Not every f word changes</h2>
<div class="ishas" style="max-width:1000px"><h3>f changes to <b>v</b></h3><h3>f stays</h3>
{rows}</div>
<p class="q" data-s="{len(sorts) + 1}">No rule tells you which. Learn these words as a list.</p>""",
            "Before each click, say the singular and ask for the plural. The f-to-v words: <i>calf, elf, half, knife, leaf, "
            "life, loaf, self, sheaf, shelf, thief, wife, wolf</i>. New words just add s. <i>Hooves</i> and <i>hoofs</i>, "
            "<i>scarves</i> and <i>scarfs</i> are both right.", steps=len(sorts) + 1)

    D.slide("v takes an e", f"""<h2 class="head">Why there is an e after the v</h2>
<p class="lede" data-s="1">English words almost never end in v.</p>
<div class="pair" data-s="2">{word("have", 120)}{word("give", 120)}{word("leaves", 120)}</div>
<p class="q" data-s="3">So an e comes after the v: have, give, leaves.</p>""",
            "Knife, wife and life keep their own e: kni(f&rarr;v)e + s. Leaf, wolf and half take -es: lea(f&rarr;v) + es. "
            "Either way the e is silent. This rule still works: new words follow it.", steps=3)

    D.slide("Where it came from", """<h2 class="head">Where the pattern came from</h2>
<p class="lede" data-s="1">Old English was spoken over 1,000 years ago.</p>
<p class="lede" data-s="2">It had no letter v. It used f for both sounds.</p>
<p class="lede" data-s="3">Between two vowels, people said that f as v.</p>
<p class="q" data-s="4">One <b>wulf</b>, two <b>wulfas</b>. They said wul-vas.</p>
<p class="lede" data-s="5">Later, writers spelled that sound with a v.</p>
<p class="q" data-s="6">The ending changed to -es, and the v stayed: wolves.</p>""",
            "In Old English, f, th and s were voiced between voiced sounds after a stressed syllable. At the start and end "
            "of a word they were not. The plural ending had a vowel, so the f of <i>wulfas</i> was said v. By Middle English, "
            "f and v were separate sounds. Sources: Wikipedia, Old English phonology; linguisticsgirl.com on plural allomorphs.", steps=6)

    nv = [("half", "halve"), ("shelf", "shelve"), ("belief", "believe"), ("proof", "prove")]
    cells = "".join(f'<div data-s="{k + 1}">{word(a, 92)}</div><div data-s="{k + 1}">{word(b, 92)}</div>' for k, (a, b) in enumerate(nv))
    D.slide("Verbs", f"""<h2 class="head">The same change in verbs</h2>
<div class="fam" style="gap:14px 90px;max-width:900px">{cells}</div>
<p class="q" data-s="{len(nv) + 1}">The noun ends in f. The verb ends in ve.</p>""",
            "More pairs: <i>calf, calve</i>; <i>thief, thieve</i>; <i>grief, grieve</i>; <i>relief, relieve</i>. Old English "
            "verbs ended in a vowel, so their f was said v. The e of <i>halve</i> is where that ending was.", steps=len(nv) + 1)

    D.slide("From French", f"""<h2 class="head">Two words from French</h2>
<div class="pair" data-s="1">{word("safe", 130)}{word("save", 130)}</div>
<p class="lede" data-s="2">safe and save came into English from French.</p>
<p class="q" data-s="3">French makes the same change: <b>neuf</b>, <b>neuve</b> and <b>vif</b>, <b>vive</b>.</p>""",
            "Latin <i>salvus</i> (safe) and <i>salvare</i> (to save) had a v inside. Old French changed a v at the end of a "
            "word to f: <i>sauf</i>, and the verb <i>sauver</i>. <i>Strife</i> and <i>strive</i> came the same way. Learners "
            "who speak French can add more: <i>actif, active</i>.", steps=3)

    tq = [("bath", "bathe"), ("house", "houses")]
    cells = "".join(f'<div data-s="{k + 1}">{word(a, 100)}</div><div data-s="{k + 1}">{word(b, 100)}</div>' for k, (a, b) in enumerate(tq))
    D.slide("th and s", f"""<h2 class="head"><b class="r">th</b> and <b class="r">s</b> change too</h2>
<div class="fam" style="gap:14px 90px;max-width:900px">{cells}</div>
<p class="lede" data-s="3">The th in bathe is voiced. The s in houses spells /z/.</p>
<p class="q" data-s="4">The spelling stays the same, because th and s spell both sounds.</p>""",
            "The same Old English rule, in th and s. English has a letter for f and a letter for v, so only f and v show the "
            "change in spelling. <i>Breath, breathe</i> and <i>cloth, clothe</i> work like <i>bath, bathe</i>.", steps=4)

    D.slide("What we found", """<h2 class="head">What we found</h2>
<p class="lede" data-s="1">Some old words change f to v in a plural or verb.</p>
<p class="lede" data-s="2">The change comes from how Old English was said.</p>
<p class="lede" data-s="3">Only a few words kept it. New words just add s.</p>
<p class="q" data-s="4">English words rarely end in v, so an e follows it.</p>""",
            "The f and v sounds were one sound in Old English (Wikipedia, Old English phonology; Scragg, pp. 13&ndash;14). Nothing here is a rule to apply to new words, except the e after v. "
            "It is a pattern to notice, with a history behind it.", steps=4)

    D.slide("Your turn", """<h2 class="head">Your turn</h2>
<ol class="blanks" style="gap:26px;font-size:48px">
<li>Two <span class="gap"><span class="ans" data-s="1">leaves</span></span> fell off the tree.</li>
<li>Cut the apple into two <span class="gap"><span class="ans" data-s="2">halves</span></span>.</li>
<li>The books go on the <span class="gap"><span class="ans" data-s="3">shelves</span></span>.</li>
<li>The <span class="gap"><span class="ans" data-s="4">wolves</span></span> howled at the moon.</li>
<li>We <span class="gap"><span class="ans" data-s="5">save</span></span> our coins in a jar.</li>
</ol>""",
            "Say each sentence with the blank first, and let the class say and spell the word before the click shows it. The "
            "<a href=\"../fv.html\">From f to v</a> page has every word to build and sort.", steps=5)

    D.slide("For teachers", """<h2 class="head">For teachers</h2>
<p class="lede">Word sums: kni(f&rarr;v)e + s &rarr; <i>knives</i>; wi(f&rarr;v)e + s; li(f&rarr;v)e + s; lea(f&rarr;v) + es &rarr; <i>leaves</i>; wol(f&rarr;v) + es; hal(f&rarr;v) + es; shel(f&rarr;v) + es. Compare roof + s, chief + s.</p>
<p class="lede">The teacher&rsquo;s page is <a href="../fv.html">From f to v</a>. It has every f-to-v plural, the ones that go both ways, the noun-verb pairs, and <i>of</i> and <i>off</i>. Its sources include Swan and the Middle English Dictionary.</p>
<p class="lede">Before this study: <a href="voice.html">Voiced and unvoiced</a>.</p>""", cls="mid")
    return D


def fv_deck_marked():
    import fv
    lent = {w: c for w, c in fv.CODES.items() if w not in LW.W}
    LW.W.update(lent)
    try:
        return with_codes(fv_deck, ["knife", "knives", "leaf", "leaves", "wolf", "wolves", "have", "give", "half", "halve", "shelf",
                                    "shelve", "belief", "believe", "proof", "prove", "safe", "save", "bath", "bathe", "house",
                                    "houses"], strict=False)
    finally:
        for w in lent: LW.W.pop(w, None)


# ------------------------------------------------------------------ step 9: Hop, hope (28 November 2026)
def hope_deck():
    """For learners, at step 9 (the vault): an e at the end changes the vowel; the vault reaches back over one consonant;
    look to the end before you say the vowel; the e was once said; e's that do other jobs (have, lace, blue); -ing on hop
    and hope; a summary and a fill-in. Built from the Silent e article (silent-e.html) at Dante's request, 28 November 2026."""
    D = Deck()
    D.slide("Title", f"""<p class="kicker">A word study &middot; step 9</p>
<h1 class="display">Hop, hope</h1>
<p class="subtitle">the e at the end</p>
<div class="pair">{word("hop", 120)}{word("hope", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "Main idea: an e at the end is silent, and it marks how to read the vowel. "
            "The step is <a href=\"../steps/09.html\">step 9, the vault</a>. The teacher&rsquo;s article is "
            "<a href=\"../silent-e.html\">Silent e</a>.", "mid")

    prs = [("mad", "made"), ("them", "theme"), ("dim", "dime"), ("not", "note"), ("cub", "cube")]      # a, e, i, o, u, as step 9 has them
    cells = "".join(f'<div data-s="{k + 1}">{word(a, 80)}</div><div data-s="{k + 1}">{word(b, 80)}</div>' for k, (a, b) in enumerate(prs))
    D.slide("Add an e", f"""<h2 class="head">Add an <b class="r">e</b></h2>
<div class="fam" style="gap:10px 90px;max-width:900px">{cells}</div>
<p class="q" data-s="{len(prs) + 1}">The e is silent. The vowel spells its name.</p>""",
            "Say each pair before the click shows it. Ask what changed in the sound and what changed in the spelling. "
            "The e isn&rsquo;t said, yet the vowel changes.", steps=len(prs) + 1)

    D.slide("The vault", f"""<h2 class="head">The <b class="r">vault</b></h2>
<div class="pair" style="margin-top:0">{word("hope", 190, steps=1)}</div>
<p class="lede" data-s="7">The vault goes from the e, over the p, to the o.</p>
<p class="q" data-s="8">We draw that reach as an arc: the vault.</p>""",
            "The marks come in a layer at a time. First the circles, the swoop and the long mark over the o; then the cone "
            "over the e and the vault. The cone shows the e isn&rsquo;t said. The vault shows what it does.", steps=8)

    looks = ["name", "these", "time", "home", "cube", "type"]                # a, e, i, o, u, y
    D.slide("Look to the end", f"""<h2 class="head">Look to the end first</h2>
<div class="pair" style="margin-top:0;gap:50px">{"".join(f'<span data-s="{k + 1}">{word(w, 96)}</span>' for k, w in enumerate(looks))}</div>
<p class="lede" data-s="{len(looks) + 1}">The e comes after the vowel, so look ahead.</p>
<p class="q" data-s="{len(looks) + 2}">See an e at the end? Try the vowel&rsquo;s name.</p>""",
            "Readers have to look past the consonant to see the e before they settle the vowel. Practise the look ahead out "
            "loud: find the vowel, check the end, then say the word. Brooks finds the rule holds in 95 to 100 per cent of "
            "i.e, o.e and e.e words. It holds in 68 per cent of a.e words (2015, pp. 452&ndash;54).", steps=len(looks) + 2)

    rd = [("tap", "tape"), ("kit", "kite"), ("rod", "rode"), ("tub", "tube"), ("pin", "pine")]
    rows = "".join(f'<div data-s="{k + 1}">{word(a, 88)}</div><div data-s="{k + 1}">{word(b, 88)}</div>' for k, (a, b) in enumerate(rd))
    D.slide("Read these", f"""<h2 class="head">Read these</h2>
<div class="fam" style="gap:10px 90px;max-width:900px">{rows}</div>""",
            "Cover the marks if the class is ready: say the pair from the letters, then click to check. Ask which word has "
            "the vault, and why.", steps=len(rd))

    D.slide("It was a sound", """<h2 class="head">This e was once said</h2>
<p class="lede" data-s="1">Long ago, people said the e at the end.</p>
<p class="q" data-s="2"><b>name</b> had two beats: <b>na-muh</b>.</p>
<p class="lede" data-s="3">Over time, people stopped saying the e.</p>
<p class="lede" data-s="4">The vowel grew longer, so the word kept its length.</p>
<p class="q" data-s="5">The e stayed in the spelling.</p>""",
            "In Middle English the final e was a weak vowel, a schwa. It was silent everywhere by about 1400 to 1450 "
            "(Minkova 2015). Chaucer still sounds it when his metre needs a syllable. Minkova and Lefkowitz (2020) argue the "
            "vowel grew long to make up for the lost syllable. Older accounts put the lengthening first.", steps=5)

    D.slide("A sign for readers", """<h2 class="head">A sign for readers</h2>
<p class="lede" data-s="1">Readers learned that this e meant a long vowel.</p>
<p class="lede" data-s="2">So writers began to add it on purpose.</p>
<p class="q" data-s="3">Today it is a sign: read the vowel long.</p>""",
            "In the 1500s printers put a final e on almost any word. The teacher Richard Mulcaster proposed in 1582 that it "
            "mark a long vowel. Through the 1600s it was cut back, and spelling was settled by about 1700 (Scragg, pp. 79&ndash;81).", steps=3)

    D.slide("Not every e", f"""<h2 class="head">Not every <b class="r">e</b> makes a vault</h2>
<div class="pair" style="margin-top:0">{word("have", 120)}{word("give", 120)}{word("love", 120)}</div>
<p class="lede" data-s="1">Say have, give and love. Is the vowel long?</p>
<p class="lede" data-s="2">English words don&rsquo;t end in v.</p>
<p class="q" data-s="3">The e is there for the v. The vowel stays short.</p>""",
            "These are the e-for-v words of step 8: a cone of silence on the e, no vault. Until the 1600s u and v were one "
            "letter, and the e showed the v was a consonant (Upward and Davidson, p. 165). The o of <i>love</i> spells the "
            "sound of u: medieval writers used o beside v, m and n.", steps=3)

    D.slide("Other jobs", f"""<h2 class="head">The e has other jobs</h2>
<div class="pair" style="margin-top:0">{word("lace", 120)}{word("page", 120)}{word("blue", 120)}</div>
<p class="lede" data-s="1">In lace, the e makes the c spell s.</p>
<p class="lede" data-s="2">In page, the e makes the g spell j.</p>
<p class="lede" data-s="3">In blue, the e keeps u off the end.</p>
<p class="q" data-s="4">Ask: what job is this e doing?</p>""",
            "A preview, not a lesson: the nice-nudge comes later on the path. The habit to start now is naming the job. An e "
            "can do two jobs at once: in <i>lace</i> it marks the long a and the soft c.", steps=4)

    ing = [("hop", "hopping"), ("hope", "hoping")]
    cells = "".join(f'<div data-s="{k + 1}">{word(a, 100)}</div><div data-s="{k + 1}">{word(b, 100)}</div>' for k, (a, b) in enumerate(ing))
    D.slide("Add -ing", f"""<h2 class="head">Add <b class="r">-ing</b></h2>
<div class="fam" style="gap:14px 90px;max-width:900px">{cells}</div>
<p class="lede" data-s="3">hope drops its e. The i of -ing does its job.</p>
<p class="q" data-s="4">hop doubles its p, so the o stays short.</p>""",
            "Word sums: hope + ing &rarr; <i>hoping</i>; hop + ing &rarr; <i>hopping</i>. The e drops before an ending that "
            "starts with a vowel, and doubling takes over the job of marking the short vowel (Carney, p. 130). Teach the two "
            "together.", steps=4)

    D.slide("What we found", """<h2 class="head">What we found</h2>
<p class="lede" data-s="1">The e at the end is silent.</p>
<p class="lede" data-s="2">It tells you how to read the vowel.</p>
<p class="lede" data-s="3">Look to the end before you say the vowel.</p>
<p class="q" data-s="4">If the vowel stays short, the e has another job.</p>""",
            "Leave the class with this. The rule is reliable for reading. Spelling is harder: the long a of "
            "<i>name</i> can also be spelled ai or ay (Carney, p. 156).", steps=4)

    D.slide("Your turn", """<h2 class="head">Your turn</h2>
<ol class="blanks" style="gap:26px;font-size:48px">
<li>I <span class="gap"><span class="ans" data-s="1">hope</span></span> the bus is on time.</li>
<li>The frog can <span class="gap"><span class="ans" data-s="2">hop</span></span> to the rock.</li>
<li>Write your <span class="gap"><span class="ans" data-s="3">name</span></span> at the top.</li>
<li>Put a <span class="gap"><span class="ans" data-s="4">cube</span></span> of ice in the cup.</li>
<li>Leave a <span class="gap"><span class="ans" data-s="5">note</span></span> on the desk.</li>
</ol>""",
            "Say each sentence with the blank first, and let the class say and spell the word before the click shows it. "
            "Ask which words have the vault.", steps=5)

    D.slide("For teachers", """<h2 class="head">For teachers</h2>
<p class="lede">The step: <a href="../steps/09.html">step 9, the vault</a>. Before it, the e-for-v words of <a href="../steps/08.html">step 8</a>.</p>
<p class="lede">The full account, with sources: <a href="../silent-e.html">Silent e</a>. It covers the history, the e&rsquo;s jobs, endings, and four books on the subject.</p>
<p class="lede">Related studies: <a href="fv.html">Knife, knives</a> and <a href="voice.html">Voiced and unvoiced</a>.</p>""", cls="mid")
    return D


def spek_deck():
    """For learners, with step 42 and the *spek- family (29 November 2026, at Dante's request): species and special are one
    word and its describing form; the ci of special against the ci of specific; the base picks c or t; the spect words,
    with the s of expect taken up by the x; scope, spy and spice. The page for teachers is roots/spek.html."""
    D = Deck()
    D.slide("Title", f"""<p class="kicker">A word study &middot; <i>*spek-</i></p>
<h1 class="display">A special species</h1>
<p class="subtitle">one old word for a look and a kind</p>
<div class="pair">{word("species", 120)}{word("special", 120)}</div>""",
            "A word study for learners. Click, tap, or press the right arrow for each next piece; N shows and hides these notes. "
            "Main idea: <i>species</i> and <i>special</i> share a base that means look, and so do <i>inspect</i>, <i>expect</i> "
            "and <i>telescope</i>. The page for teachers is <a href=\"../roots/spek.html\">*spek-</a>, with its "
            "<a href=\"../lists/family-spek.html\">spelling list</a>.", "mid")

    sort = ["special", "inspect", "species", "spectacle", "respect", "specific", "spectator", "specimen"]
    D.slide("What do they share?", f"""<h2 class="head">What these words share</h2>
<div class="cloud">{"".join(f"<span>{w}</span>" for w in sort)}</div>
<p class="lede" data-s="1">Find the part they all have.</p>
<p class="q" data-s="2">It is <b class="r">spec</b>. What could it mean?</p>""",
            "Give the class time before anything is explained. Keep their guesses about the meaning: the next slides test them.", steps=2)

    rows = [("*spek-", "to look"), ("Latin <b>specere</b>", "to look at"), ("Latin <b>species</b>", "a look, then a kind")]
    cells = "".join(f'<div data-s="{k + 1}"><span class="w">{w}</span><span class="g">{g}</span></div>' for k, (w, g) in enumerate(rows))
    D.slide("An old word for look", f"""<h2 class="head">An old word for look</h2>
<div class="felt" style="grid-template-columns:1fr">{cells}</div>
<p class="q" data-s="4"><b>spec</b> means <b>look</b>.</p>""",
            "The root is <i>*spek-</i>, to observe (Watkins 2011). Watkins gives Latin <i>speci&emacr;s</i> as a seeing, a sight, "
            "a form. Etymonline gives it also as a particular kind.", steps=4)

    D.slide("Species", f"""<h2 class="head">Species</h2>
<div class="pair" style="margin-top:0">{word("species", 170)}</div>
<p class="lede" data-s="1">A species is one kind of living thing.</p>
<p class="lede" data-s="2">You can tell a species by its look.</p>
<p class="q" data-s="3">The word for a look became the word for a kind.</p>""",
            "Ask for examples: a robin and a crow are two species of bird. How do we tell them apart? By looking. The marks "
            "here give the c its soft sound and the <i>ie</i> a long e. Some speakers say sh for the <i>ci</i>.", steps=3)

    D.slide("Special", f"""<h2 class="head">Build it</h2>
{join(["spec", "ial"], ["a kind", "having to do with"], word("special", 150), 1,
      "Read it from the end: <b>having to do with</b> one <b>kind</b>.")}""",
            "Word sum: spec + ial &rarr; <i>special</i>. Latin <i>speci&amacr;lis</i>, belonging to a particular kind "
            "(Etymonline). Something special is of its own kind, not like the rest.", steps=4)

    D.slide("One sound or two", f"""<h2 class="head"><b class="r">ci</b>: one sound in special, two in specific</h2>
<div class="pair" style="margin-top:0">{word("special", 130)}{word("specific", 130)}</div>
<p class="lede" data-s="1">In special, the c and the i spell one sound.</p>
<p class="lede" data-s="2">In specific, they spell two.</p>
<p class="q" data-s="3">The base is spelled the same in both.</p>""",
            "The green bar under <i>ci</i> shows two letters spelling one sound, the sh of <i>ship</i>. The seam runs through "
            "it: the c belongs to spec and the i to <i>-ial</i>. In <i>specific</i> the i nudges the c soft and keeps its own "
            "short sound.", steps=3)

    cl = ["social", "official", "musician", "delicious", "precious", "ancient"]
    D.slide("More ci", f"""<h2 class="head">Find the <b class="r">ci</b></h2>
<div class="pair" style="margin-top:0;gap:40px 60px;flex-wrap:wrap">{"".join(f'<span data-s="{k + 1}">{word(w, 96)}</span>' for k, w in enumerate(cl))}</div>
<p class="lede" data-s="{len(cl) + 1}">Before a vowel, ci often spells this one sound.</p>
<p class="q" data-s="{len(cl) + 2}">Not in species. There the c and the i spell two sounds.</p>""",
            "Say each word before the click shows it, then find the <i>ci</i> and the vowel after it. The rule is for reading. "
            "<i>Species</i> and <i>society</i> are exceptions.", steps=len(cl) + 2)

    D.slide("The base picks the letter", """<h2 class="head">c or t? Ask the base</h2>
<div class="ishas"><h3>the base</h3><h3>the longer word</h3>
<p data-s="1">fa<b>c</b>e</p><p data-s="1">fa<b>ci</b>al</p>
<p data-s="2">musi<b>c</b></p><p data-s="2">musi<b>ci</b>an</p>
<p data-s="3">par<b>t</b></p><p data-s="3">par<b>ti</b>al</p>
<p data-s="4">ac<b>t</b></p><p data-s="4">ac<b>ti</b>on</p></div>
<p class="q" data-s="5">The sound is the same. The letter comes from the base.</p>""",
            "This is where the parts help spelling. <i>ci</i> and <i>ti</i> spell the same sound, and the word a learner already knows "
            "settles which to write. In <i>music</i> and <i>musician</i> the c changes its sound and keeps its spelling.", steps=5)

    lk = [("in + spect", "look into"), ("re + spect", "look back at"), ("pro + spect", "look forward"), ("ex + (s)pect", "look out for")]
    cells = "".join(f'<div data-s="{k + 1}"><span class="w">{w}</span><span class="g">{g}</span></div>' for k, (w, g) in enumerate(lk))
    D.slide("The lookers", f"""<h2 class="head">Four ways to look</h2>
<div class="felt" style="grid-template-columns:1fr">{cells}</div>
<p class="q" data-s="5"><b>spect</b> means <b>look at</b>.</p>""",
            "Latin <i>spect&amacr;re</i>, to look at (Wiktionary, <i>exspect&omacr;</i>). Ask what each prefix adds: re-, back; "
            "pro-, forward; in-, into; ex-, out. A prospect is what you see when you look ahead.", steps=5)

    D.slide("Where the s went", f"""<h2 class="head">Where the <b class="r">s</b> went</h2>
<div class="pair" style="margin-top:0">{word("inspect", 120)}{word("expect", 120)}</div>
<p class="lede" data-s="1">inspect is in + spect. Every letter is there.</p>
<p class="lede" data-s="2">expect is ex + spect, with one s missing.</p>
<p class="q" data-s="3">The x already ends in that sound.</p>""",
            "Say <i>ex</i> slowly: it ends in the sound of s. Latin had both spellings (Wiktionary), <i>exspect&amacr;re</i> and "
            "<i>expect&amacr;re</i>. The word sum shows the s in brackets: ex + (s)pect. Open <i>expect</i> in the Word walk to "
            "watch the x take it up.", steps=3)

    D.slide("Things to look with", f"""<h2 class="head">Things to look at, and look with</h2>
<div class="pair" style="margin-top:0;gap:40px 60px;flex-wrap:wrap">{word("spectacle", 100)}{word("spectator", 100)}{word("telescope", 100)}{word("microscope", 100)}</div>
<p class="lede" data-s="1">A spectacle is a thing to look at. A spectator looks.</p>
<p class="lede" data-s="2">A telescope looks far. A microscope looks at small things.</p>
<p class="q" data-s="3">In Greek, the p and k swap places: <b>spec</b>, <b>scope</b>.</p>""",
            "<i>Scope</i> comes from the same root through Greek <i>skopein</i>, to see (Watkins 2011). Say spec and scope and listen for the "
            "p and the k changing places. <i>Tele</i> is far and <i>micro</i> is small.", steps=3)

    D.slide("Spy and spice", f"""<h2 class="head">spy and spice</h2>
<div class="pair" style="margin-top:0">{word("spy", 130)}{word("spice", 130)}</div>
<p class="lede" data-s="1">A spy looks without being seen.</p>
<p class="lede" data-s="2">Spice comes from species: a kind.</p>
<p class="q" data-s="3">Both words came to English through French.</p>""",
            "<i>Spy</i> is Old French <i>espier</i>, from a Germanic word (Watkins 2011). <i>Spice</i> is Old French "
            "<i>espice</i>, from Late Latin <i>speci&emacr;s</i> (Wiktionary, <i>spice</i>). Neither keeps the spelling spec, so a "
            "learner needs to be shown the link.", steps=3)

    D.slide("What we found", """<h2 class="head">What we found</h2>
<p class="lede" data-s="1">spec and spect mean look.</p>
<p class="lede" data-s="2">A species is a kind. Special means of one kind.</p>
<p class="lede" data-s="3">Before a vowel, ci often spells one sound.</p>
<p class="q" data-s="4">Not sure of c or t? Ask the base.</p>""",
            "Leave the class with this. Learners don&rsquo;t link the family on their own. "
            "The spelling shows the link, and teaching makes the connection.", steps=4)

    D.slide("Your turn", """<h2 class="head">Your turn</h2>
<ol class="blanks" style="gap:26px;font-size:46px">
<li>A robin is one <span class="gap"><span class="ans" data-s="1">species</span></span> of bird.</li>
<li>Pack a <span class="gap"><span class="ans" data-s="2">special</span></span> lunch for the trip.</li>
<li>The coach will <span class="gap"><span class="ans" data-s="3">inspect</span></span> each helmet.</li>
<li>We <span class="gap"><span class="ans" data-s="4">expect</span></span> snow by Friday.</li>
<li>The <span class="gap"><span class="ans" data-s="5">telescope</span></span> shows the moons of Jupiter.</li>
</ol>""",
            "Say each sentence with the blank first, and let the class say and spell the word before the click shows it. "
            "Ask where spec, spect or scope is in each answer.", steps=5)

    D.slide("For teachers", """<h2 class="head">For teachers</h2>
<p class="lede">The family, with a matrix for each spelling: <a href="../roots/spek.html">*spek-</a>. Its <a href="../lists/family-spek.html">spelling list</a>.</p>
<p class="lede">The step: <a href="../steps/42.html">step 42</a>, where <i>ti</i> and <i>ci</i> spell one sound across a seam.</p>
<p class="lede">Related studies: <a href="sign.html">Sign</a> and <a href="protect.html">Protect, part by part</a>.</p>""", cls="mid")
    return D


def spek_deck_marked():
    return with_codes(spek_deck, ["species", "special", "specific", "social", "official", "musician", "delicious", "precious", "ancient",
                                  "inspect", "expect", "spectacle", "spectator", "telescope", "microscope", "spy", "spice"], strict=False)


def hope_deck_marked():
    return with_codes(hope_deck, ["hop", "hope", "hopping", "hoping", "not", "note", "dim", "dime", "cub", "cube", "mad", "made",
                                  "time", "home", "name", "like", "make", "these", "theme", "them", "type", "tap", "tape", "kit", "kite", "rod", "rode", "tub",
                                  "tube", "pin", "pine", "have", "give", "love", "lace", "page", "blue"], strict=False)


DECKS = {"one": one_deck_marked, "music": music_deck_marked, "hope": hope_deck_marked, "spek": spek_deck_marked, "per": per_deck_marked, "education": educ_deck, "leg": leg_deck, "sign": sign_deck, "phonesthemes": phon_deck_marked, "protect": protect_deck_marked, "form": form_deck_marked, "voice": voice_deck_marked, "fv": fv_deck_marked}


def write(OUT, door_page):
    (OUT / "studies").mkdir(exist_ok=True)
    cards = []
    for s in STUDIES:
        D = DECKS[s["slug"]]()
        (OUT / "studies" / f"{s['slug']}.html").write_text(page(s, D), encoding="utf-8")
        cards.append(f"""<article class="study">
<p class="eyebrow">{s["root"]} &middot; {len(D.slides)} slides</p>
<h2><a href="studies/{s['slug']}.html">{s["title"]}</a>: <i>{s["sub"]}</i></h2>
<p>{s["blurb"]}</p>
<p class="deck-links"><a class="btn" href="studies/{s['slug']}.html">Open the word study</a> <span class="t-only">&middot; for teachers: {f'<a href="{s["list"]}">the {s["root"]} page</a>' if s["root_page"] == s["list"] else f'<a href="{s["root_page"]}">the {s["root"]} page</a> and <a href="{s["list"]}">its spelling list</a>'}</span></p>
</article>""")
    door_page("studies", "Word studies · Sounds and Words, Assembled",
              "Presentations for learners: one family of words per deck, built a part at a time.",
              f"""<section class="hero door-hero"><div class="wrap">
<p class="eyebrow t-only">Words &middot; for learners</p>
<h1>Word studies</h1>
<p class="lead">Presentations for learners, one family of words each. A study builds the words a part at a time: what each part means, how the parts join, and how to read the result.</p>
<p class="sub t-only">Click, tap, or press the right arrow for each next piece; the left third of a slide goes back. N, or the Notes button, opens teacher&rsquo;s notes along the bottom: word sums, history and sources. The button shows when you move the mouse. Each study is linked from its words in the word walk, its root page and its spelling list.</p>
</div></section>
<section class="about"><div class="wrap">
{"".join(cards)}
</div></section>""")
    print(f"wrote studies.html | {len(STUDIES)} word stud{'y' if len(STUDIES) == 1 else 'ies'}")
