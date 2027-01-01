"""Families in the Parts layer: roots/<slug>.html. The first, the root *leg-, made on 8 November 2026; the second, the
base hap, on 9 November 2026; then three roots on 10 November 2026, each with a lesson attached: *deuk- (duce, duct;
stress), *sem- (simil, semble; prefixes that change to match) and *med- (mod, med; accommodate).

*leg- follows Etymonline's entry for the root, which draws on Calvert Watkins, and the Indo-European Lexicon of the
Linguistics Research Center at the University of Texas at Austin, which follows Pokorny; every word in the family is
in one or the other's list, or is a plain derivative of one that is (collection, of collect). The site plan has the
roots follow Watkins's American Heritage Dictionary of Indo-European Roots (3rd ed., 2011), which these pages haven't
yet been checked against.

Since 9 November 2026 the *leg- page is clustered by spelling. It opens with the four roads the root took into English
(ROADS), then a cluster for each spelling (leg, lect, lig, legis, lege and league, the three worn down in French, log,
logue, lex, lego). Each word is a word sum in the site's convention (a letter in brackets drops at the seam): prefixes
end in a hyphen, suffixes start with one, the root's spelling stands bare, and any other bare part is another root
(lat, bio). Every part is a button: the page's script (CX_JS) opens the part's meaning (PARTS, or ROOT_PARTS for the
root's spellings) under the word, with the other words in the family that carry it. Without script every cluster
shows, one after another, and the glossary of parts below them gives the meanings.

Hap is a base rather than a Proto-Indo-European root: a word English took from Old Norse, which is no longer said on
its own (it is bound now, as fun is not). Its page groups the family by what follows hap, since that decides whether
the p doubles, and shows the letter pairs its seams split (mishap, haphazard). Its words are drawn with the codes in
site_codes.py; happy's seam was ruled on 9 November 2026, and the rest follow the analogs named there.

Each word in a family gets an id (doors.word_id), and write() returns (word, link, label) for the search."""
import html, json, re
from urllib.parse import quote
import doors

def etym(word, slug):
    """Where a family word's own history is: its Etymonline entry (by search, so the link holds), or for the notation's
    own name, its entry in Definitions."""
    return "../definitions.html#def-legomorphic" if word == "legomorphic" else f"https://www.etymonline.com/search?q={quote(word)}"


# Where each part's history is stated (30 November 2026). Watkins 1985 by entry; a part not here makes no claim about
# its history, or takes its family's entry (R["watkins"]) when it is one of the root's own spellings, unless ROOT_SRC names more.
WATKINS = "Watkins 2011"
# 2 December 2026: the citations moved to the third edition (2011), as printed in the online appendix of the American
# Heritage Dictionary, checked entry by entry that day. REN gives the entries whose names changed; OLD_ONLY are
# entries the online appendix doesn't have, which stay cited to the 1985 edition.
W_REN = {"pera-1": "per&#601;-1", "leg-1": "leg-", "aug-1": "aug-", "per-4": "per-3", "gena-": "gen&#601;-", "gno-": "gn&omacr;-", "kae-id-": "ka&#601;-id-",
         "pel-3": "pel-2", "dhe-1": "dh&emacr;-", "op-1": "op-", "wi-ro-": "w&imacr;-ro-", "ghel-": "ghel-2", "sta-": "st&amacr;-"}
W_OLD_ONLY = {"rep-1", "rep-", "kleu-3", "merph-", "kormo-", "sme-", "stak-"}
AHD_URL = "https://ahdictionary.com/word/indoeurop.html"
def W(entries):
    """'leg-1' or 'ne; en' as a citation: Watkins 2011, *leg-*; *ne*, *en*. An entry not in the 2011 appendix: Watkins 1985."""
    es = [e.strip() for e in re.split(r";(?=\s)", entries)]        # a ; inside a letter's HTML name (skr&imacr;bh-) is not a break (21 December 2026)
    fmt = lambda e: re.sub(r"(\d)$", r"</i>\1<i>", f"<i>{W_REN.get(e, e)}") + "</i>"
    new = [fmt(e) for e in es if e not in W_OLD_ONLY]; old = [fmt(e) for e in es if e in W_OLD_ONLY]
    parts = ([WATKINS + ", " + "; ".join(new)] if new else []) + (["Watkins 1985, " + "; ".join(old)] if old else [])
    return "; ".join(parts).replace("<i></i>", "")
PART_SRC = {
    "col-": "kom",
    "e-": "eghs",
    "neg-": "ne",
    "intel-": "en",
    "il-": "ne; en",
    "ec-": "eghs",
    "ana-": "an1",
    "apo-": "apo-",
    "cata-": "kat-1",
    "pro-": "per1",
    "epi-": "epi",
    "mono-": "men-4",
    "dys-": "dus-",
    "lat": "telə-",
    "antho": "andh-",
    "bio": "gwei-",
    "eco": "weik-1",
    "psycho": "bhes-2",
    "techno": "teks-",
    "privi": "per1",
    "morph": "merph-",
    "in-": "en; ne",
    "con-": "kom",
    "tra-": "tera-2",
    "aque": "akwā-",
    "aqua": "akwā-",
    "aqu": "akwā-",
    "aqui": "akwā-",
    "as-": "ad-",
    "en-": "en",
    "ple": "plek-",
    "plic": "plek-",
    "reptile": "rep-1",
    "rap": "rep-",
    "rapt": "rep-",
    "rept": "rep-",
    "clude": "kleu-3",
    "clus": "kleu-3",
    "close": "kleu-3",
    "cede": "ked-",
    "ceed": "ked-",
    "cess": "ked-",
    "cret": "krei-",
    "cern": "krei-",
    "ag-": "ad-",
    "greg": "ger-",
    "pare": "pera-1",
    "parent": "pera-1",
    "part": "pera-2",
    "se-": "s(w)e-",
    "work": "werg-",
    "water": "wed-1", "wet": "wed-1", "wash": "wed-1", "winter": "wed-1", "hydr": "wed-1", "und": "wed-1",
    "gold": "ghel-2", "yellow": "ghel-2", "glass": "ghel-2", "chlor": "ghel-2",
    "new": "newo-", "nov": "newo-", "sun": "sawel-", "south": "sawel-", "sol": "sawel-", "grav": "gwere-1",
    "edge": "ak-", "acid": "ak-", "acu": "ak-", "hearth": "ker-3", "carbon": "ker-3", "argue": "arg-",
    "place": "plat-",
    "plate": "plat-",
    "plat": "plat-",
    "volve": "wel-2",
    "volute": "wel-2",
    "lieve": "leubh-",
    "lief": "leubh-",
    "love": "leubh-",
    "ply": "plek-",
    "ploy": "plek-",
    "plex": "plek-",
    "phone": "bha-2",
    "graph": "gerbh-",
    "nym": "no-men-",
    "ac-": "ad-",
    "pel-": "per1",
    "cyte": "(s)keu-",
    "ex-": "eghs",
    "em-": "en",
    "over-": "uper",
    "uni-": "oi-no-",
    "co-": "kom",
    "-ship": "skep-",
    "pre-": "per1",
    "circum-": "sker-3",
    "post-": "apo-",
    "tran-": "tera-2",
    "super-": "uper",
    "non-": "ne",
    "su-": "upo",
    "retro-": "re-",
    "peri-": "per1",
    "ap-": "ad-",
    "-o": "Wiktionary, <i>&lambda;&eacute;&gamma;&omega;</i> and <i>lego</i>; Etymonline, <i>veto</i>",
    "be-": "ambhi", "im-": "ne; en", "a-": "an1; ne",
    "-s": "Wikipedia, <i>Adverbial genitive</i>; Wiktionary, <i>perhaps</i>",
}
def WSRC(entry, note=""):
    """Watkins as an item in a family's sources list: the 2011 edition, linked to the online appendix, or the 1985
    edition for an entry the appendix doesn't have."""
    if entry in W_OLD_ONLY:
        return ("Calvert Watkins, ed., <i>The American Heritage Dictionary of Indo-European Roots</i> (Houghton Mifflin, 1985), "
                + f"<i>{entry}</i>{note}. Not in the 2011 edition&rsquo;s online appendix", "../credits.html")
    e = W_REN.get(entry, entry)
    return ("Calvert Watkins, <i>The American Heritage Dictionary of Indo-European Roots</i>, 3rd ed. (Houghton Mifflin Harcourt, 2011), "
            + re.sub(r"(\d)$", r"</i>\1", f"<i>{e}") + ("" if e[-1].isdigit() else "</i>") + f"{note}", AHD_URL)
ROOT_SRC = {             # a root spelling whose gloss draws on more than its family's Watkins entry
    "leg": W("leg-1") + "; Wiktionary, <i>leg&omacr;</i>",
    "lect": W("leg-1") + "; <i>Oxford Latin Dictionary</i>, <i>leg&omacr;</i>",
    "lig": W("leg-1") + "; Indo-European Lexicon",
    "spec": W("spek-") + "; Etymonline, <i>especial</i>",
    "spect": W("spek-") + "; Wiktionary, <i>exspect&omacr;</i>",
    "spic": W("spek-") + "; Wiktionary, <i>pr&omacr;spici&omacr;</i>",
    "spice": "Wiktionary, <i>spice</i>",
    "pert": W("per-4") + "; Lewis and Short, <i>expertus</i>",
    "duct": W("deuk-") + "; Merriam-Webster, <i>duct</i>",
    "semble": W("sem-1") + "; Etymonline, <i>assemble</i>",
    "manu": W("man-2"),
    "form": W("merph-"),
    "author": "Wiktionary, <i>author</i>", "aug": W("aug-1"), "auct": W("aug-1") + "; latindictionary.io, <i>auge&omacr;</i>",
    "sign": W("sekw-1"), "seal": W("sekw-1") + "; Merriam-Webster, <i>seal</i>", "sig": "Merriam-Webster, <i>seal</i>",
    "hens": W("ghend-") + "; Wiktionary, <i>prehendo</i>", "hend": W("ghend-") + "; Wiktionary, <i>prehendo</i>",
    "prise": "Etymonline, <i>surprise</i>", "prison": W("ghend-") + "; Kaikki, Old French <i>prison</i>",
    "prey": "Etymonline, <i>prey</i>",
    "know": W("gno-"), "knowledge": "Etymonline, <i>acknowledge</i>", "quaint": W("gno-") + "; Etymonline, <i>acquaint</i>",
    "narr": W("gno-") + "; Wiktionary, <i>narro</i>", "noble": W("gno-") + "; Kaikki, <i>n&omacr;bilis</i>",
    "tect": W("(s)teg-") + "; latindictionary.io, <i>teg&omacr;</i>",
    "steg": "Etymonline, <i>*(s)teg-</i>",
    "duc": W("deuk-") + "; Merriam-Webster, <i>duke</i>",
    "duke": "Merriam-Webster, <i>duke</i>",
    "duit": "Merriam-Webster, <i>conduit</i>",
    "due": "Etymonline, <i>subdue</i>",
    "leuk": "Etymonline, <i>*leuk-</i>", "leuko": "Etymonline, <i>*leuk-</i>",
    "au": W("awi-"), "tele": W("kwel-2"), "micro": W("sme-"),
    "legis": "Merriam-Webster, <i>legislator</i>",
    "league": "Lewis and Short, <i>coll&emacr;ga</i>",
    "loy": "Etymonline, <i>loyal</i>",
}
def part_src(k, R):
    if k in ROOT_SRC: return ROOT_SRC[k]
    if k in PART_SRC: v = PART_SRC[k]; return v if v.startswith(("Wiktionary", "Etymonline", "Watkins", "Wikipedia", "Oxford")) else W(v)
    if k in R["root_parts"] and R.get("watkins") and any(k in c["spells"] for c in R["clusters"] + (R.get("debated") or {}).get("clusters", [])): return W(R["watkins"])
    return ""


# ------------------------------------------------------------------ *leg-
# The roads in: (from, its meaning, [(cluster key, the spellings it gave)])
ROADS = [
    ("Latin <i>legere</i>", "to gather, to choose, to read", [("leg", "leg"), ("lect", "lect"), ("lig", "lig"), ("french", "les, lite"), ("lego", "lego")]),
    ("Greek <i>legein</i>, <i>logos</i>", "to gather, to speak; speech, word, reason", [("log", "log"), ("logue", "logue"), ("lex", "lex"), ("lect", "lect"), ("lego", "lego")]),
]

# The clusters, one for each spelling. A word is (word, parts or None, meaning), or with a fourth item, the letters to
# set in bold when it has no parts to show.
CLUSTERS = [
    {"key": "leg", "label": "leg", "spells": ["leg"], "head": "gather, choose, read",
     "road": "Latin <i>legere</i>, to gather, to choose, to read",
     "note": "<i>Elegant</i> and <i>eligible</i> both come from Latin <i>&emacr;ligere</i>, to pick out (Etymonline). <i>Elegant</i> has e where <i>eligible</i> has i.",
     "groups": [
         [("legend", ["leg", "-end"], "a story to be read"), ("legendary", ["leg", "-end", "-ary"], "told of in legends")],
         [("legible", ["leg", "-ible"], "clear enough to read"), ("illegible", ["il-", "leg", "-ible"], "too unclear to read")],
         [("legion", ["leg", "-ion"], "a body of soldiers, chosen and gathered")],
         [("elegant", ["e-", "leg", "-ant"], "chosen with care, graceful")],
     ]},
    {"key": "lect", "label": "lect", "spells": ["lect"], "head": "gathered, chosen, read",
     "road": "Latin <i>lectus</i>, the past form of <i>legere</i> (<i>Oxford Latin Dictionary</i>). <i>Dialect</i> and <i>eclectic</i> come from Greek <i>legein</i> (Watkins 2011)",
     "note": "In this family, <i>-ion</i>, <i>-ive</i> and <i>-or</i> follow lect: <i>collection</i>, <i>selective</i>, <i>elector</i>.",
     "groups": [
         [("collect", ["col-", "lect"], "gather together"), ("collection", ["col-", "lect", "-ion"], "things gathered together"),
          ("collective", ["col-", "lect", "-ive"], "shared by a group"), ("collector", ["col-", "lect", "-or"], "someone who collects"),
          ("recollect", ["re-", "col-", "lect"], "gather up again: remember"),
          ("recollection", ["re-", "col-", "lect", "-ion"], "a gathering up again: a memory")],
         [("select", ["se-", "lect"], "pick out"), ("selection", ["se-", "lect", "-ion"], "what is picked out"),
          ("selective", ["se-", "lect", "-ive"], "careful about what to pick")],
         [("elect", ["e-", "lect"], "choose"), ("election", ["e-", "lect", "-ion"], "a choosing by vote"),
          ("elector", ["e-", "lect", "-or"], "someone who votes")],
         [("neglect", ["neg-", "lect"], "leave untended"), ("neglectful", ["neg-", "lect", "-ful"], "given to neglect")],
         [("intellect", ["intel-", "lect"], "the power to understand")],
         [("lecture", ["lect", "-ure"], "a reading, a talk"), ("lecturer", ["lect", "-ur(e)", "-er"], "someone who gives lectures")],
         [("dialect", ["dia-", "lect"], "a way of speaking"), ("eclectic", ["ec-", "lect", "-ic"], "picked from many places")],
     ]},
    {"key": "lig", "label": "lig", "spells": ["lig"], "head": "choose, gather",
     "road": "Latin <i>-ligere</i>, the form of <i>legere</i> after a prefix, as in <i>eligere</i> and <i>diligere</i>. The past form kept the e: <i>-lectus</i> (Indo-European Lexicon)",
     "note": "Lig and lect appear in the same families: <i>eligible</i> and <i>elect</i>, <i>negligent</i> and <i>neglect</i>, "
             "<i>intelligent</i> and <i>intellect</i>. Lig comes before <i>-ent</i>, <i>-ence</i> and <i>-ible</i>. Lect comes before <i>-ion</i>, <i>-ive</i> and <i>-or</i>.",
     "groups": [
         [("eligible", ["e-", "lig", "-ible"], "able to be chosen")],
         [("negligent", ["neg-", "lig", "-ent"], "careless, not attending"), ("negligible", ["neg-", "lig", "-ible"], "too small to matter")],
         [("intelligent", ["intel-", "lig", "-ent"], "quick to understand"), ("intelligence", ["intel-", "lig", "-ence"], "the power to understand"),
          ("intelligible", ["intel-", "lig", "-ible"], "able to be understood")],
         [("diligent", ["di-", "lig", "-ent"], "careful and hard-working"), ("diligence", ["di-", "lig", "-ence"], "careful, steady work")],
     ]},
    {"key": "french", "label": "les, lite", "spells": ["les", "lite"], "head": "through French",
     "road": "Two Latin words that came into English through French. Latin <i>l&emacr;cti&omacr;</i>, a reading, became Old French <i>le&ccedil;on</i> (Wiktionary, <i>lesson</i>). Latin <i>&emacr;ligere</i>, to choose, became Old French <i>eslire</i>, whose past form gave <i>eslite</i> (Merriam-Webster, <i>elite</i>)",
     "groups": [
         [("lesson", None, "something to read or learn", "les")],
         [("elite", None, "the chosen few", "lite")],
     ]},
    {"key": "log", "label": "log", "spells": ["log"], "head": "word, reason, account",
     "road": "Greek <i>logos</i>, speech, word, reason, from the same root as <i>legein</i>, to gather, to speak (Watkins 2011)",
     "note": "The -y of these words is not the -y of <a href=\"hap.html\"><i>happy</i></a>. Here it marks a study, an art or a quality.",
     "groups": [
         [("logic", ["log", "-ic"], "reasoning that holds together"), ("logical", ["log", "-ic", "-al"], "following reason"),
          ("illogical", ["il-", "log", "-ic", "-al"], "not following reason")],
         [("analogy", ["ana-", "log", "-y"], "a likeness that explains"), ("apology", ["apo-", "log", "-y"], "words said in defence, or to say sorry"),
          ("apologize", ["apo-", "log", "-ize"], "say sorry")],
         [("anthology", ["antho", "log", "-y"], "a collection of writing: a gathering of flowers")],
         [("biology", ["bio", "log", "-y"], "the study of life"), ("geology", ["geo", "log", "-y"], "the study of the earth"),
          ("ecology", ["eco", "log", "-y"], "the study of living things and their homes"),
          ("psychology", ["psycho", "log", "-y"], "the study of the mind"),
          ("technology", ["techno", "log", "-y"], "the study and use of tools and skills")],
     ]},
    {"key": "logue", "label": "logue", "spells": ["logue"], "head": "word, talk",
     "road": "Greek <i>logos</i>, speech, word (Watkins 2011). Canadian spelling keeps the -ue of these words",
     "groups": [
         [("dialogue", ["dia-", "logue"], "talk between people"), ("monologue", ["mono-", "logue"], "talk by one person"),
          ("prologue", ["pro-", "logue"], "words before the story"), ("epilogue", ["epi-", "logue"], "words after the story"),
          ("catalogue", ["cata-", "logue"], "a list of things"), ("analogue", ["ana-", "logue"], "something that is like another")],
     ]},
    {"key": "lex", "label": "lex", "spells": ["lex"], "head": "word, speech",
     "road": "Greek <i>legein</i>, to speak. Watkins 2011 lists <i>lexicon</i> and <i>dyslexia</i> under it",
     "groups": [
         [("lexicon", ["lex", "-ic", "-on"], "the words of a language"), ("lexical", ["lex", "-ic", "-al"], "to do with words"),
          ("dyslexia", ["dys-", "lex", "-ia"], "a lasting difficulty with reading and spelling words")],
     ]},
    {"key": "lego", "label": "lego", "spells": ["leg"], "head": "I gather",
     "road": "Greek <i>l&eacute;g&omacr;</i> and Latin <i>leg&omacr;</i>, the verb itself. In Greek it means I gather, I count, I say; in Latin, I gather, I choose, I read (Wiktionary)",
     "note": "The <i>&omacr;</i> is the ending for I in both languages. So <i>lego</i> is leg + o, gather + I, as Latin <i>veto</i> is I forbid (Etymonline).",
     "groups": [
         [("legomorphic", ["leg", "-o", "morph", "-ic"], "this notation&rsquo;s name: I gather forms")],
         [("prolegomenon", ["pro-", "leg", "-omenon"], "what is said beforehand: a formal introduction to a study. More than one are "
           "<i>prolegomena</i>. <i>Prologue</i> has the same first and second parts: pro + logue")],
     ]},
]

# Words often listed with the root whose road back to it the sources hedge (12 November 2026). They keep their word sums,
# since the parts hold whatever the history, and stay in search and the word walk; they leave the drill-down, the roads
# and the board. Watkins (AHD, leg-) gives the law branch as "possibly", with a question mark on Latin lex as a
# "collection of rules", and a link to *legh- as possible but uncertain; Etymonline gives lex only as "perhaps";
# legare is built on lex. Latin legumen is of unknown origin (Etymonline).
DEBATED_LEAD = ("Some words are often listed with the root, but the sources call the link uncertain. They keep their word sums here, since the parts are the same whatever the history. Only the link to the root is in doubt.")
LEG_DEBATED = {"lead": DEBATED_LEAD, "clusters": [
    {"key": "law", "label": "leg, legis, loy, lege", "spells": ["leg", "legis", "loy", "lege"], "head": "law",
     "road": "Latin <i>l&emacr;x</i>, law; <i>l&emacr;gis</i>, of law, as in <i>l&emacr;gis l&amacr;tor</i>, a proposer of a law (Merriam-Webster, <i>legislator</i>)",
     "why": "Watkins gives this branch as possible only, with a question mark on law as a &lsquo;collection of rules&rsquo;. "
            "He also names a possible but uncertain link to another root, <i>*legh-</i>, to lie, to lay. On that reading, law is what is laid down, the source of English <i>law</i>. Etymonline gives <i>l&emacr;x</i> only as perhaps from "
            "<i>*leg-</i>. De Vaan (2008, p. 337) also reads law as a collection of rules, and calls it uncertain whether the word goes back before Latin and its neighbours.",
     "groups": [
         [("legal", ["leg", "-al"], "to do with the law"), ("illegal", ["il-", "leg", "-al"], "against the law"),
          ("legitimate", None, "allowed by law", "leg")],
         [("legislator", ["legis", "lat", "-or"], "someone who brings in laws"), ("legislation", ["legis", "lat", "-ion"], "laws, and the making of them"),
          ("legislature", ["legis", "lat", "-ure"], "the body that makes laws")],
         [("loyal", ["loy", "-al"], "faithful"),
          ("loyalty", ["loy", "-al", "-ty"], "the quality of being faithful"), ("disloyal", ["dis-", "loy", "-al"], "not faithful")],
         [("privilege", ["privi", "lege"], "a law for one person, a special right")],
     ]},
    {"key": "send", "label": "leg, lege, league", "spells": ["leg", "lege", "league"], "head": "send with a charge",
     "road": "Latin <i>l&emacr;g&amacr;re</i>, to depute, to commission, to charge",
     "why": "Watkins lists <i>l&emacr;g&amacr;re</i> under <i>l&emacr;x</i>, so these words share its doubt. He adds that it may instead come from <i>*legh-</i>. Latin <i>coll&emacr;ga</i>, a colleague, is defined in Lewis and Short as one chosen at the same time as another.",
     "groups": [
         [("delegate", ["de-", "leg", "-ate"], "send someone to act for you"),
          ("delegation", ["de-", "leg", "-at(e)", "-ion"], "a group sent to act for others"),
          ("relegate", ["re-", "leg", "-ate"], "send away, move down"),
          ("legacy", ["leg", "-acy"], "what is handed down")],
         [("college", ["col-", "lege"], "a body of people gathered together"), ("colleague", ["col-", "league"], "someone chosen to work alongside you")],
     ]},
    {"key": "legume", "label": "leg", "spells": ["leg"], "head": "a bean or a pea",
     "road": "Latin <i>leg&umacr;men</i>, a pulse: beans, peas and lentils",
     "why": "Etymonline gives Latin <i>leg&umacr;men</i> as of unknown origin.",
     "groups": [[("legume", ["leg", "-ume"], "a bean or a pea")]]},
]}

# What each part means. The root's own spellings take ROOT_PARTS.
PARTS = {
    # before the root
    "col-": "with, together: Latin <i>com-</i>, spelled <i>col-</i> before l",
    "se-": "apart, aside",
    "e-": "out: Latin <i>ex-</i>, spelled <i>e-</i> in these words",
    "neg-": "not: Latin <i>neg-</i>",
    "intel-": "between: Latin <i>inter-</i>, spelled <i>intel-</i> before l",
    "di-": "apart",
    "re-": "again, back",
    "de-": "down, away",
    "il-": "not, as in <i>illegal</i>; or in, into, as in <i>illuminate</i>: two Latin prefixes spelled <i>in-</i>, both spelled <i>il-</i> before l",
    "dis-": "not, the opposite of",
    "dia-": "through, across, between",
    "ec-": "out: Greek <i>ek</i>",
    "ana-": "on, up, at the rate of: Greek <i>ana</i>",
    "apo-": "away from, from: Greek <i>apo</i>",
    "cata-": "down: Greek <i>kata</i>",
    "pro-": "before, forward: Greek and Latin <i>pro</i>",
    "epi-": "on, over, at: Greek <i>epi</i>",
    "mono-": "alone, single: Greek <i>monos</i>",
    "dys-": "bad: Greek <i>dus-</i>",
    # after the root
    "-ion": "the act or result of",
    "-ive": "describes what something does or tends to do: <i>active</i>, <i>productive</i>",
    "-or": "one who, the thing that",
    "-er": "one who does it, or the thing that does (<i>designer</i>, <i>heater</i>); or more (<i>taller</i>)",
    "-ful": "full of, given to",
    "-ure": "the act or result of",
    "-ic": "having to do with",
    "-al": "having to do with",
    "-ent": "describes what something is like or does, as in <i>silent</i> and <i>patient</i>",
    "-ence": "names it: makes a noun from a describing word in -ent, as patience from patient",
    "-ible": "able to be",
    "-end": "to be: a <i>legend</i> is a thing to be read",
    "-ary": "having to do with; or a person, thing or place for it: <i>luminary</i>, <i>library</i>",
    "-ant": "describes what something is like or does, as -ent does: <i>pleasant</i>, <i>important</i>",
    "-ume": "a noun ending",
    "-ate": "makes a doing word: make, do (<i>designate</i>, <i>educate</i>); or a describing word (<i>separate</i>)",
    "-acy": "a state, an office",
    "-ty": "the state of being",
    "-y": "having, full of (<i>happy</i>, <i>lucky</i>); or, in words like <i>biology</i> and <i>analogy</i>, a study, an art, a quality",
    "-ize": "make, do",
    "-ia": "a condition (<i>dyslexia</i>); or things of one kind (<i>insignia</i>)",
    "-omenon": "a thing being done: a <i>phenomenon</i> is a thing appearing, a <i>prolegomenon</i> a thing said first",
    "-on": "a noun ending, as in <i>lexicon</i>; in chemistry, the ending of <i>neon</i> and its column",
    "-o": "a joining vowel between two Greek parts, as in <i>hydr + o + gen</i>. In <i>legomorphic</i> it is also the ending of the verb&rsquo;s I form in Greek and Latin (<i>l&eacute;g&omacr;</i>, <i>leg&omacr;</i>), as in Latin <i>veto</i>, I forbid",
    # other roots
    "lat": "carried: Latin <i>l&amacr;tus</i>, from another root",
    "antho": "flower: Greek <i>anthos</i>",
    "bio": "life: Greek <i>bios</i>",
    "geo": "earth",
    "eco": "house: Greek <i>oikos</i>",
    "psycho": "breath, spirit, soul: Greek <i>psukh&emacr;</i>",
    "techno": "art, craft, skill: Greek <i>tekhn&emacr;</i>",
    "privi": "single, alone: Latin <i>pr&imacr;vus</i>",
    "morph": "form: Greek <i>morph&emacr;</i>, a word of unknown origin",
}
ROOT_PARTS = {
    "leg": "gather, read; depute; or law: Latin <i>legere</i>, <i>l&emacr;g&amacr;re</i> or <i>l&emacr;x</i>; in "
           "<i>legomorphic</i>, Greek and Latin <i>leg&omacr;</i>, I gather",
    "lect": "gathered, chosen, read: Latin <i>lectus</i>, the past form of <i>legere</i>",
    "lig": "choose, gather: Latin <i>-ligere</i>, the form of <i>legere</i> after a prefix",
    "legis": "of law: Latin <i>l&emacr;gis</i>",
    "lege": "chosen with (<i>college</i>), or law (<i>privilege</i>)",
    "league": "chosen with: Latin <i>coll&emacr;ga</i>, one chosen at the same time as another",
    "loy": "law: Latin <i>l&emacr;g&amacr;lis</i>, legal, through Old French <i>loial</i>",
    "log": "speech, word, reason: Greek <i>logos</i>",
    "logue": "word, talk: Greek <i>logos</i>",
    "lex": "word, speech: from Greek <i>legein</i>, to speak",
}

# Legō in Latin and in Greek, a usage definition (20 November 2026). The Latin senses follow the Oxford Latin Dictionary's
# legō² (1968, p. 1014), strung from the hand to the eye; the lines are the poets' own, checked against their texts, and
# the translations are ours. The Greek road follows Homer.
SECTIONS = [("Legō in Latin and in Greek", "roots/leg.html#lego-h", "Parts, *leg-",
             "lego legō legere legein λέγω lectum logos gather choose read count say usage poets Virgil Homer Ovid Oxford Latin Dictionary")]
LEGO_CSS = """<style>
.lusage{display:grid;grid-template-columns:3fr 2fr;gap:22px;margin:18px 0 6px;align-items:start}
.lusage h3{margin:0 0 4px;font-size:1.2rem}
.lusage .lform{margin:0 0 12px;color:var(--soft)}
.lusage ol{list-style:none;margin:0;padding:0 0 0 18px;border-left:3px solid var(--line);display:grid;gap:14px}
.lusage li{position:relative}
.lusage li::before{content:"";position:absolute;left:-26px;top:.45em;width:13px;height:13px;border-radius:50%;background:var(--card);border:3px solid var(--modal,#3f6488)}
.lusage li.lnow::before{background:var(--modal,#3f6488)}
.lusage b{display:block}
.lusage q{display:block;quotes:none;font-style:italic;font-family:var(--display);font-size:1.08rem;margin:4px 0 0}
.lusage .tr{display:block;margin:2px 0 0}
.lusage cite{display:block;font-style:normal;color:var(--soft);font-size:.9rem}
.lusage .lnote{color:var(--soft);font-size:.95rem;margin:4px 0 0}
@media (max-width:760px){.lusage{grid-template-columns:1fr}}
</style>"""
def _lq(lang, line, tr, cite):
    return f'<q lang="{lang}">{line}</q><span class="tr">{tr}</span><cite>{cite}</cite>'
LEGO_USE = LEGO_CSS + '<div class="lusage">' + (
    '<section><h3>Latin <i>leg&omacr;</i>: I gather, I choose, I read</h3>'
    '<p class="lform"><i>leg&omacr;, legere, l&emacr;g&imacr;, lectum</i>. The <i>lect</i> of <i>collect</i> and <i>lecture</i> is the last of these.</p><ol>'
    '<li><b>with the hand: to pick, to pluck</b>'
    + _lq("la", "legit flōrēs", "she gathers flowers", "Ovid, <i>Metamorphoses</i> 4.315") + '</li>'
    '<li><b>with the mouth</b>'
    + _lq("la", "ē foliīs nātōs, ē suāvibus herbīs / ōre legunt", "the bees gather their young from the leaves and the sweet grasses with their mouths",
          "Virgil, <i>Georgics</i> 4.200&ndash;201, on bees") + '</li>'
    '<li><b>the last breath</b>'
    + _lq("la", "extrēmus sī quis super hālitus errat, / ōre legam", "if any last breath still wanders over you, I will gather it with my mouth",
          "Virgil, <i>Aeneid</i> 4.684&ndash;685: Anna to her sister Dido, dying")
    + _lq("la", "spīritus fugiēns meō legātur ōre", "let your fleeing breath be gathered by my mouth",
          "Seneca, <i>Hercules Oetaeus</i> 1342: Alcmena to her son Hercules")
    + '<p class="lnote">The Dickinson College commentary on the <i>Aeneid</i> line reads it as a last kindness to the dying.</p></li>'
    '<li><b>the bones, after the fire</b>'
    + _lq("la", "quae legat in maestōs ossa perusta sinūs", "a mother to gather my burnt bones into her grieving lap",
          "Tibullus 1.3.6, ill and away from home")
    + _lq("la", "extrēmō quī legat ossa diē", "someone to gather my bones on the last day", "Propertius 2.24.50") + '</li>'
    '<li><b>in a line: sails, ropes, thread</b>'
    + _lq("la", "nauita &hellip; ūmida vēla legit", "the sailor gathers in his wet sails", "Virgil, <i>Georgics</i> 1.373")
    + _lq("la", "extrēmaque Lausō / Parcae fīla legunt", "and the Fates gather in the last threads for Lausus", "Virgil, <i>Aeneid</i> 10.814&ndash;815") + '</li>'
    '<li><b>a path: to follow tracks, to trace a shore</b>'
    + _lq("la", "vestīgia retrō / observāta legit", "he picks up his own footprints, going back the way he came", "Virgil, <i>Aeneid</i> 9.392&ndash;393: Nisus, looking for his friend")
    + _lq("la", "crebrīs legimus freta consita terrīs", "we thread the straits, sown thick with islands", "Virgil, <i>Aeneid</i> 3.127") + '</li>'
    '<li><b>with the eyes and the ears: to pick out</b>'
    + _lq("la", "unde omnīs longō ōrdine posset / adversōs legere", "from where he could pick them all out, face to face, in their long line",
          "Virgil, <i>Aeneid</i> 6.754&ndash;755: Anchises, watching the souls go by")
    + _lq("la", "unde hōrum sermōnem legam", "where I can pick up what they say", "Plautus, <i>Pseudolus</i> 414: listening in") + '</li>'
    '<li><b>to choose</b>Picked out from the rest: <i>select</i>, <i>elect</i>, soldiers enlisted, a senate chosen</li>'
    '<li class="lnow"><b>to read</b>'
    + _lq("la", "nōmen &hellip; in marmore lectum / perfūdit lacrimīs", "she drenched with her tears the name she read on the marble",
          "Ovid, <i>Metamorphoses</i> 2.338: Clymene at her son Phaethon&rsquo;s tomb")
    + _lq("la", "in tōtō plūrimus orbe legor", "all over the world, I am read more than anyone", "Ovid, <i>Tristia</i> 4.10.128, from exile") + '</li>'
    '</ol></section>'
    '<section><h3>Greek <i>leg&omacr;</i>: I gather, I count, I say</h3>'
    '<p class="lform"><i lang="grc">λέγω</i>. Its noun is <i lang="grc">λόγος</i>, <i>logos</i>: a gathering of words, an account, a reason.</p><ol>'
    '<li><b>to gather</b>'
    + _lq("grc", "ὀστέα Πατρόκλοιο Μενοιτιάδαο λέγωμεν", "let us gather the bones of Patroclus, son of Menoetius", "Homer, <i>Iliad</i> 23.239: Achilles")
    + _lq("grc", "ὀστέα λευκὰ λέγοντο", "they gathered the white bones", "Homer, <i>Iliad</i> 24.793: Hector&rsquo;s brothers and friends") + '</li>'
    '<li><b>to count: to gather one by one</b>'
    + _lq("grc", "λέκτο δ’ ἀριθμόν", "he counted their number", "Homer, <i>Odyssey</i> 4.451: Proteus, counting his seals")
    + _lq("grc", "ἐν δ’ ἡμέας πρώτους λέγε κήτεσιν", "he counted us first among the beasts", "<i>Odyssey</i> 4.452: Menelaus and his men, hidden in sealskins") + '</li>'
    '<li><b>to tell over: to lay out a story piece by piece</b>'
    + _lq("grc", "ἴσκε ψεύδεα πολλὰ λέγων ἐτύμοισιν ὁμοῖα", "he told many lies, and made them like the truth", "Homer, <i>Odyssey</i> 19.203: Odysseus, in disguise, to his wife") + '</li>'
    '<li class="lnow"><b>to say</b>In later Greek the everyday word for speaking, and the root of <i>lexicon</i>, <i>logic</i>, <i>dialogue</i> and <i>prologue</i></li>'
    '</ol>'
    '<p class="lnote">One more line in the Odyssey looks the same and isn&rsquo;t: <i lang="grc">ἔπειτα δὲ λέκτο καὶ αὐτός</i>, &ldquo;then he lay down himself&rdquo; '
    '(4.453). That <i>lekto</i> comes from another verb, to lie down, related to <i>λέχος</i>, a bed (Dickinson College commentary). The two forms are two lines apart.</p>'
    '</section>') + '</div>'

LEG = {
    "slug": "leg", "root": "*leg-", "gloss": "to gather, to collect", "kind": "a root family",
    "h1_s": "*leg- means &lsquo;gather&rsquo;",
    "lead": "A Proto-Indo-European root meaning to collect. Its Latin verb, <i>legere</i>, meant to gather, to choose and to read. "
            "Its Greek verb, <i>legein</i>, meant to gather and to speak (Watkins 2011). English has words from both. "
            "The name of this notation, <i>legomorphic</i>, is one of them. <a href=\"#lego-h\">How Latin and Greek poets used leg&omacr;</a>.",
    "watkins": "leg-1",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>leg-</i>, except where another source is named.",
    "drawn": ("legomorphic", "legomorphic, marked: leg + o + morph + ic"),
    "sources": [WSRC("leg-1", ": the root, its Latin and Greek verbs, the law branch"),
                ("Etymonline, *leg-", "https://www.etymonline.com/word/%2Aleg-"),
                ("Indo-European Lexicon, leg̑- (Linguistics Research Center, University of Texas at Austin), with Latin&rsquo;s "
                 "prefixed forms of <i>legere</i>", "https://lrc.la.utexas.edu/lex/master/1131"),
                ("Etymonline, <i>eligible</i>: Latin <i>eligere</i>, <i>ex</i> + <i>legere</i>", "https://www.etymonline.com/word/eligible"),
                ("Etymonline, <i>intelligible</i>: Latin <i>intellegere</i>, <i>inter</i> + <i>legere</i>", "https://www.etymonline.com/word/intelligible"),
                ("Etymonline, <i>elegant</i>: a form of <i>eligere</i>&rsquo;s present participle", "https://www.etymonline.com/word/elegant"),
                ("Wiktionary, Proto-Indo-European *leǵ-", "https://en.wiktionary.org/wiki/Reconstruction:Proto-Indo-European/le%C7%B5-"),
                ("Wiktionary, Ancient Greek <i>λέγω</i>: gather, choose, count, say; its I form", "https://en.wiktionary.org/wiki/%CE%BB%CE%AD%CE%B3%CF%89"),
                ("Wiktionary, Latin <i>leg&omacr;</i>: choose, gather, read; its I form", "https://en.wiktionary.org/wiki/lego#Latin"),
                ("Etymonline, <i>veto</i>: Latin, I forbid", "https://www.etymonline.com/word/veto"),
                ("Wiktionary, <i>lesson</i>: Old French <i>le&ccedil;on</i>, from Latin <i>l&emacr;cti&omacr;</i>, a reading", "https://en.wiktionary.com/wiki/lesson"),
                ("Merriam-Webster, <i>elite</i>: Old French <i>eslite</i>, from <i>eslire</i>, to choose, from Latin <i>&emacr;ligere</i>", "https://www.merriam-webster.com/dictionary/elite"),
                ("Merriam-Webster, <i>legislator</i>: Latin <i>l&emacr;gis l&amacr;tor</i>, proposer of a law", "https://merriam-webster.com/dictionary/legislator"),
                ("Etymonline, <i>loyal</i>: Old French <i>loial</i>, from Latin <i>l&emacr;g&amacr;lem</i>", "https://www.etymonline.com/word/loyal"),
                ("Lewis and Short, <i>A Latin Dictionary</i>, <i>coll&emacr;ga</i>: one chosen at the same time with another", "https://atlas.perseus.tufts.edu/dictionaries/entry/urn:cite2:scaife-viewer:dictionary-entries.atlas_v1:lat.ls.perseus-eng2-n9049"),
                ("Merriam-Webster, <i>legenda</i>: Medieval Latin, things to be read", "https://www.merriam-webster.com/dictionary/Legenda"),
                ("Etymonline, <i>legume</i>: Latin <i>leg&umacr;men</i>, of unknown origin", "https://www.etymonline.com/search?q=legume"),
                ("<i>Oxford Latin Dictionary</i>, ed. P. G. W. Glare (Clarendon Press, 1968&ndash;1982), <i>leg&omacr;</i>&sup2;, p. 1014: the nine senses and the lines for the Latin usage", "../credits.html"),
                ("Dickinson College Commentaries, Virgil&rsquo;s <i>Aeneid</i> 4.642&ndash;705, on <i>&omacr;re legam</i>: catching the last breath", "https://dcc.dickinson.edu/node/4801"),
                ("Dickinson College Commentaries, Homer&rsquo;s <i>Odyssey</i> 4.435&ndash;461: <i>lekto</i>, counted, and <i>lekto</i>, lay down", "https://dcc.dickinson.edu/node/31956"),
                ("Perseus Scaife Viewer, Homer&rsquo;s <i>Iliad</i> 24.793", "https://atlas.perseus.tufts.edu/library/passage/urn:cts:greekLit:tlg0012.tlg001.perseus-grc2:24.793/")],
    "extra": [
        ("lego", "Legō in Latin and in Greek",
         ["Latin and Greek both have the verb <i>leg&omacr;</i>, I gather. In Latin it also means I pick out, I choose and I read. "
          "In Greek it also means I count, I tell and I say (Wiktionary, <i>leg&omacr;</i> and <i>λέγω</i>). "
          "So <i>legomorphic</i> can be read as &lsquo;I gather forms&rsquo;, or, with the Latin sense, &lsquo;I read forms&rsquo;. The second reading is ours.",
          "The Latin list follows the nine senses of <i>leg&omacr;</i> in the <i>Oxford Latin Dictionary</i> (1968), with a line from a Latin author for each. "
          "The Greek list follows Homer. In both languages the verb is used for gathering the bones of the dead after cremation: by Achilles in the "
          "<i>Iliad</i> and by Tibullus. The translations are ours.",
          "A dictionary orders senses by meaning, not by date. So the order shown here is not a history of the verb: the texts do not show one sense turning into another."],
         [], LEGO_USE),
    ],
    "roads": ROADS, "clusters": CLUSTERS, "debated": LEG_DEBATED, "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["collect", "select", "elect", "lesson", "legend", "logic", "dialogue"],
    "s_lead": "These words come from one old word that meant <i>gather</i>.",
    "uc": "the headings and notes were checked against Watkins 2011, <i>leg-</i>, on 30 November 2026. Details that his entry "
          "does not give are cited to the source named beside them. Each word&rsquo;s own history is in its Etymonline entry. "
          "The words Watkins and Etymonline mark as uncertain (the law branch, and <i>legume</i>) are under Marginal or debated. "
          "Next: draw each word in the notation once its marking is ruled.",
    "label": "Root family: *leg-",
    "desc": "The root *leg-, to gather, to collect, and its family of English words, spelling by spelling, with what each part means.",
}


# ------------------------------------------------------------------ hap
HAP = {
    "slug": "hap", "root": "hap", "gloss": "chance, luck", "kind": "a base family",
    "h1_s": "hap means &lsquo;luck&rsquo;",
    "lead": "Chance, luck. English took <i>hap</i> from Old Norse <i>happ</i> around 1200. It&rsquo;s rarely said on its own now, but it is still in <i>happy</i>, <i>happen</i> and <i>mishap</i>. The Indo-European Lexicon and Watkins 2011 trace it to a root <i>*kob-</i>; Watkins glosses it to suit, to fit, to succeed. Its spelling shows how it joins: <b>happ</b> "
            "before a vowel, <b>hap</b> everywhere else.",
    "drawn": ("happy", "happy, marked: happ + y"),
    "sources": [WSRC("kob-", ": Old Norse <i>happ</i>, chance, good luck"),
                ("Etymonline: <i>hap</i>, <i>happy</i>, <i>happen</i>, <i>mishap</i>, <i>haphazard</i>, <i>perhaps</i> and the rest", "https://www.etymonline.com/search?q=hap"),
                ("Indo-European Lexicon, kob- (Linguistics Research Center, University of Texas at Austin)", "https://lrc.la.utexas.edu/lex/master/0991"),
                ("Edward Carney, <i>A Survey of English Spelling</i> (Routledge, 1994): <i>chubby</i>, <i>shabby</i> and "
                 "<i>happy</i>, pp. 1&ndash;3, and the spellings of /p/, p. 16",
                 "https://api.pageplace.de/preview/DT0400.9781134872244_A23786723/preview-9781134872244_A23786723.pdf"),
                ("Greg Brooks, <i>Dictionary of the British English Spelling System</i>, ch. 4: <i>happy</i> among the doubled p&rsquo;s",
                 "https://books.openbookpublishers.com/10.11647/obp.0053/ch4.xhtml"),
                ("Alice Turk, &ldquo;Articulatory Phonetic Clues to Syllable Affiliation&rdquo; (Cambridge University Press, 1994), "
                 "on Daniel Kahn&rsquo;s and Elisabeth Selkirk&rsquo;s accounts of where such a consonant belongs",
                 "https://www.cambridge.org/core/books/phonological-structure-and-phonetic-form/articulatory-phonetic-clues-to-syllable-affiliation-gestural-characteristics-of-bilabial-stops/55D545433F8A1184F9992C1E25902D68"),
                ("<i>Essentials of Linguistics</i>, &ldquo;Aspirated Stops in English&rdquo;: the puff after a p that starts a stressed syllable",
                 "https://open.maricopa.edu/essentialsoflinguistics/chapter/3-5-aspirated-stops-in-english/"),
                ("Sonia Ben Hedia, <i>Gemination and Degemination in English Affixation</i> (Language Science Press, 2019)",
                 "https://langsci-press.org/catalog/book/221")],
    "flow_sub": "Every word in the family on one base. Tap parts to build a word, or tap a word to light its path. Where a vowel comes next the p doubles, shown as hap + p.",
    "flow_more": [("happier", ["hap+p", "-y>i", "-er"]), ("happiest", ["hap+p", "-y>i", "-est"]), ("unhappily", ["un-", "hap+p", "-y>i", "-ly"]),
                  ("unhappiness", ["un-", "hap+p", "-y>i", "-ness"])],
    "spell_h": "One base, two spellings",
    "spell_sub": "The p doubles only when a vowel comes next, as the n of <i>fun</i> does in <i>funny</i>. The box keeps the a short (<a href=\"../steps/14.html\">step 14</a>). Before a consonant there is no vault, and "
                 "English doesn&rsquo;t end a word in pp (<a href=\"../steps/06.html\">step 6</a>), so one p is enough.",
    "spell_drawn": [("happen", "happ + en: a vowel comes next"), ("hapless", "hap + less: a consonant comes next"),
                    ("mishap", "mis + hap: hap ends the word")],
    "fam_sub": "Each word with its parts and what it means, grouped by what comes after <i>hap</i>. Each word links to its history in Etymonline.",
    "branches": [
        ("Before a vowel", "<b>happ</b>: the p doubles and the a stays short. The n of <i>happening</i> stays single, "
                           "because <i>en</i> isn&rsquo;t stressed, as in <i>opening</i>.", [
            ("happy", ["happ", "y"], "happ", "having hap: lucky, at first, then glad"),
            ("happen", ["happ", "en"], "happ", "to come about, at first by chance"),
            ("happily", ["happ", "i", "ly"], "happ", "in a happy way"),
            ("happiness", ["happ", "i", "ness"], "happ", "the feeling of being happy"),
            ("unhappy", ["un", "happ", "y"], "happ", "not happy"),
            ("happening", ["happ", "en", "ing"], "happ", "something that happens"),
        ]),
        ("Before a consonant", "<b>hap</b>: nothing reaches back to the a, so one p is enough.", [
            ("hapless", ["hap", "less"], "hap", "without luck"),
            ("haply", ["hap", "ly"], "hap", "by chance: an old word for perhaps"),
            ("haphazard", ["hap", "hazard"], "hap", "by chance, with no plan"),
        ]),
        ("At the end", "<b>hap</b>: English doesn&rsquo;t end a word in pp.", [
            ("mishap", ["mis", "hap"], "hap", "bad luck, a small accident"),
            ("perhaps", ["per", "hap", "s"], "hap", "by chance: maybe"),
            ("mayhap", ["may", "hap"], "hap", "it may happen: an old word for perhaps"),
        ]),
    ],
    # (id, heading, its paragraphs, words drawn under it as (word, caption))
    "extra": [
        ("pairs", "Letter pairs the seam splits",
         ["Read these without the seam and they go wrong. In <i>mishap</i> the s and the h meet across the seam, so they "
          "don&rsquo;t spell <i>sh</i>: mis + hap, not mish + ap. In <i>haphazard</i> the p and the h meet the same way, so "
          "they don&rsquo;t spell the sound of <i>ph</i> in <a href=\"../steps/46.html\"><i>phone</i></a>: hap + hazard. "
          "<i>Shepherd</i> (sheep + herd) and <i>uphill</i> work like this too."],
         [("mishap", "s + h, not sh"), ("haphazard", "p + h, not ph")]),
        ("meant", "What happy meant",
         ["<i>Happy</i> is hap + y: having hap. Its first meaning, in the late 1300s, was lucky, favoured by fortune, and the "
          "sense of glad came in the same century (Etymonline, <i>happy</i>). <i>Lucky</i>, luck + y, is built the same way, and means now what "
          "<i>happy</i> meant then. The y is the ending of <i>sunny</i> and <i>funny</i>: having, or full of, what the base "
          "names. Read without hap, <i>happy</i> means being in a happy state, which goes in a circle. With hap, it means "
          "having luck."], []),
        ("double", "What the double p shows",
         ["The double p alone does not show the seam. A double keeps a short vowel short whether or not there&rsquo;s a join: <i>rabbit</i> and "
          "<a href=\"leg.html#w-lesson\"><i>lesson</i></a> double with nothing to join. Carney counts <i>happy</i> among the ordinary doubles, with <i>hobby</i>, <i>silly</i> and <i>merry</i>. He notes that <i>chubby</i> and <i>shabby</i> have a seam inside, but you needn&rsquo;t know it to explain their doubles. What shows the seam is the family: the same hap, with "
          "the same meaning, in <i>hapless</i> and <i>mishap</i>, where nothing doubles. <i>Fun</i> is "
          "<a href=\"../definitions.html#def-free\">free</a>, a word on its own, so the seam in <i>funny</i> is easy to see. <i>Hap</i> is <a href=\"../definitions.html#def-bound\">bound</a> now, so its relatives show the seam: <i>hapless</i> and <i>mishap</i>.",
          "Nor does the double p spell two sounds. Carney lists pp among the spellings of the single sound /p/ (p. 16). The lips close once, at the end of <i>ha</i>, and open once, into the y. The break between the syllables falls inside that one sound, so it seems to belong to both. Daniel Kahn called such a consonant <i>ambisyllabic</i>; "
          "Elisabeth Selkirk put it in the first syllable, as the swoops here do. The puff of breath in <i>pen</i> isn&rsquo;t a second p. English adds it where a p starts a stressed syllable, so <i>appear</i> has it and <i>happy</i> doesn&rsquo;t. Two p sounds meet only where two parts each bring one, as in <i>top pick</i>, and the lips stay shut longer. Joins inside words, such as <i>unnamed</i>, work the same way."], []),
    ],
    "students": ["happy", "happen", "mishap", "perhaps"],
    "s_lead": "These words come from <b>hap</b>. It is an old word for luck.",
    "uc": "the family follows Etymonline and the Indo-European Lexicon. On 30 November 2026 it was checked against Watkins 1985, "
          "and on 2 December against Watkins 2011, <i>kob-</i>, which lists <i>hap</i>, <i>happen</i>, <i>happy</i>, <i>hapless</i> and <i>mishap</i> under Old Norse <i>happ</i>.",
    "label": "Base family: hap",
    "desc": "The base hap, chance or luck, and its family: happy, happen, mishap and haphazard, and why happy has two p's and mishap one.",
}
ROOTS = [LEG, HAP]


# ------------------------------------------------------------------ *deuk-
# Made 10 November 2026. The word list follows the Indo-European Lexicon's entry (Pokorny's deuk-, to pull, to tow),
# fetched that day; Etymonline's *deuk- entry (to lead) couldn't be reopened then and is next to check. The family
# carries two lessons: duce and duct take turns, as lig and lect do; and stress tells the verb from the noun
# (proDUCE, PROduce), which the marks show only through the weak vowel, since the notation has no stress mark.
DEUK_ROADS = [
    ("Latin <i>d&umacr;cere</i>", "to lead", [("duce", "duce"), ("duct", "duct")]),
    ("Latin <i>&emacr;duc&amacr;re</i>", "to lead out, to bring up", [("duc", "duc")]),
    ("Latin <i>d&umacr;cere</i> and <i>dux</i>, through French", "to lead; a leader", [("french", "duke, duch, duit, due")]),
    ("Old English <i>t&emacr;on</i>, <i>togian</i>, <i>t&imacr;gan</i>, <i>t&emacr;am</i>", "to pull, to drag, to bind; a family", [("germanic", "tow, tug, tie, team")]),
]
DEUK_CLUSTERS = [
    {"key": "duce", "label": "duce", "spells": ["duce"], "head": "lead",
     "road": "Latin <i>d&umacr;cere</i>, to lead, after a prefix",
     "note": "The final e does two jobs at once: it sends the vault that makes the u long (<a href=\"../steps/09.html\">step 9</a>) and it "
             "nudges the c soft (<a href=\"../steps/10.html\">step 10</a>). Before a vowel suffix the e drops and the suffix&rsquo;s vowel "
             "takes over both jobs: <i>producer</i>, <i>reducible</i>, <i>conducive</i>.",
     "groups": [
         [("produce", ["pro-", "duce"], "lead forth: make, bring out; as a noun, what is grown"),
          ("producer", ["pro-", "duc(e)", "-er"], "one who makes or brings out", "duc"),
          ("reproduce", ["re-", "pro-", "duce"], "make again; make a copy")],
         [("reduce", ["re-", "duce"], "lead back: bring down, make smaller"),
          ("reducible", ["re-", "duc(e)", "-ible"], "able to be made smaller", "duc")],
         [("introduce", ["intro-", "duce"], "lead inside: bring in, make known")],
         [("induce", ["in-", "duce"], "lead into: bring about, persuade"), ("deduce", ["de-", "duce"], "lead down from: work out by reasoning"),
          ("educe", ["e-", "duce"], "lead out: draw out"), ("adduce", ["ad-", "duce"], "lead toward: bring forward as proof")],
         [("conduce", ["con-", "duce"], "lead together: help to bring about"),
          ("conducive", ["con-", "duc(e)", "-ive"], "helping to bring about", "duc")],
         [("traduce", ["tra-", "duce"], "lead across, as a show: speak ill of"),
          ("transducer", ["trans-", "duc(e)", "-er"], "a device that carries energy across from one form to another", "duc")],
     ]},
    {"key": "duct", "label": "duct", "spells": ["duct"], "head": "led",
     "road": "Latin <i>ductus</i>, a leading, from <i>d&umacr;cere</i> (Merriam-Webster, <i>duct</i>)",
     "note": "Duce and duct appear in the same families, as <a href=\"leg.html#c-lig\">lig and lect</a> do. The verb ends in duce. <i>-ion</i>, <i>-ive</i> and "
             "<i>-or</i> follow duct: <i>produce</i> and <i>production</i>, <i>reduce</i> and <i>reduction</i>, "
             "<i>induce</i> and <i>induction</i>. A speller who hears <i>duk-shun</i> can write duct + ion: the c is hard because a t "
             "follows it, and <i>ti</i> spells the sh.",
     "groups": [
         [("duct", ["duct"], "a pipe or channel that leads something along"), ("ductile", ["duct", "-ile"], "able to be drawn out, as wire is"),
          ("aqueduct", ["aque", "duct"], "a channel that leads water")],
         [("product", ["pro-", "duct"], "what is brought forth"), ("production", ["pro-", "duct", "-ion"], "the making of things"),
          ("productive", ["pro-", "duct", "-ive"], "making a lot"), ("productivity", ["pro-", "duct", "-iv(e)", "-ity"], "how much is made"),
          ("reproduction", ["re-", "pro-", "duct", "-ion"], "a making again; a copy")],
         [("reduction", ["re-", "duct", "-ion"], "a making smaller")],
         [("introduction", ["intro-", "duct", "-ion"], "a leading in: a first meeting, an opening part")],
         [("conduct", ["con-", "duct"], "lead together: guide, lead; as a noun, how someone behaves"),
          ("conductor", ["con-", "duct", "-or"], "one who leads; a thing that carries heat or current"),
          ("conduction", ["con-", "duct", "-ion"], "the carrying of heat or current"),
          ("misconduct", ["mis-", "con-", "duct"], "bad behaviour")],
         [("induct", ["in-", "duct"], "lead in: bring into a group"), ("induction", ["in-", "duct", "-ion"], "a leading in; reasoning from cases to a rule"),
          ("inductive", ["in-", "duct", "-ive"], "that reasons from cases to a rule")],
         [("deduct", ["de-", "duct"], "lead away: take off"), ("deduction", ["de-", "duct", "-ion"], "a taking off; or what is deduced"),
          ("deductive", ["de-", "duct", "-ive"], "that reasons from a rule to a case")],
         [("abduct", ["ab-", "duct"], "lead away by force"), ("abduction", ["ab-", "duct", "-ion"], "a taking away by force")],
         # 21 December 2026, Dante's ruling: seduce, seduction and seductive come off the pages learners read
     ]},
    {"key": "duc", "label": "duc", "spells": ["duc"], "head": "bring up",
     "road": "Latin <i>&emacr;duc&amacr;re</i>, to lead out, to bring up",
     "note": "<i>Educate</i> and <i>educe</i> share their parts: e + duc + ate and e + duce. Watkins 2011 lists both under the root.",
     "groups": [
         [("educate", ["e-", "duc", "-ate"], "bring up, teach"), ("education", ["e-", "duc", "-at(e)", "-ion"], "the bringing up and teaching of the young"),
          ("educator", ["e-", "duc", "-at(e)", "-or"], "one who teaches"),
          ("educational", ["e-", "duc", "-at(e)", "-ion", "-al"], "having to do with teaching")],
     ]},
    {"key": "french", "label": "duke, duch, duit, due", "spells": ["duke", "duch", "duc", "duit", "due"], "head": "a leader; and words that came through French",
     "road": "Latin <i>dux</i>, a leader, from <i>d&umacr;cere</i>, became Anglo-French <i>duc</i> (Merriam-Webster, <i>duke</i>). "
             "<i>Conduit</i> came through Anglo-French from Latin <i>cond&umacr;cere</i> (Merriam-Webster, <i>conduit</i>)",
         "note": "Merriam-Webster gives <i>subdue</i> as Latin <i>subd&umacr;cere</i>, to withdraw, come through Anglo-French, where its form and meaning were influenced by Latin <i>subdere</i>, to subject, a verb that is not from <i>d&umacr;cere</i>.",
     "groups": [
         [("duke", ["duke"], "a leader; a noble next below a prince"), ("duchess", ["duch", "-ess"], "a woman of a duke&rsquo;s rank"),
          ("duchy", None, "the land a duke rules", "duch"), ("ducal", ["duc", "-al"], "having to do with a duke")],
         [("conduit", ["con-", "duit"], "a channel that leads water or wires")],
         [("subdue", ["sub-", "due"], "bring under control; Etymonline says its sense was shaped by Latin <i>subdere</i>, to put under")],
     ]},
    {"key": "germanic", "label": "tow, tug, tie, team", "spells": ["tow", "tug", "tie", "team"], "head": "pull: English&rsquo;s own words",
     "road": "Old English <i>t&emacr;on</i>, to pull (<i>tug</i>), and <i>togian</i>, to drag (<i>tow</i>). Also <i>t&imacr;gan</i>, "
             "to bind (<i>tie</i>), and <i>t&emacr;am</i>, a family, a brood (<i>team</i>). English inherited these words; it did not borrow them",
     "note": "Where a Latin word starts with d, the Old English word from the same root starts with t (Watkins 2011, table of sound "
             "correspondences). So <i>tug</i> and <i>duct</i> share a root. <i>Two</i> and <i>dual</i> do too, and so do <i>ten</i> and <i>decimal</i>.",
     "groups": [
         [("tow", None, "pull along behind", "tow"), ("tug", None, "pull hard", "tug")],
         [("tie", None, "a cord that draws tight; to fasten with one", "tie")],
         [("team", None, "a group that works together; first, animals pulling together in harness", "team")],
     ]},
]
PARTS.update({
    "in-": "into, in (<i>inform</i>, <i>induce</i>); or not (<i>informal</i>): two Latin prefixes, both spelled <i>in-</i>",
    "intro-": "to the inside, inward",
    "ad-": "to, toward",
    "con-": "with, together: Latin <i>com-</i>, spelled <i>con-</i> before d and most other consonants",
    "tra-": "across: Latin <i>trans</i>, spelled <i>tra-</i> in these words",
    "trans-": "across",
    "ab-": "away, from",
    "sub-": "under",
    "mis-": "wrongly, badly",
    "-ile": "able to be",
    "-ity": "the state of being",
    "-ess": "a woman who is",
    "aque": "water: Latin <i>aqua</i>, from another root",
})
ROOT_PARTS.update({
    "duce": "lead: Latin <i>d&umacr;cere</i>, in its present form",
    "duct": "a leading: Latin <i>ductus</i>, from <i>d&umacr;cere</i>",
    "duc": "lead, bring up: Latin <i>&emacr;duc&amacr;re</i>, to bring up; and <i>dux</i>, a leader",
    "duke": "a leader: Anglo-French <i>duc</i>, from Latin <i>dux</i>",
    "duch": "a leader: <i>duke</i>, spelled duch before <i>-ess</i> and <i>-y</i>",
    "duit": "lead: from Latin <i>cond&umacr;cere</i>, through Anglo-French",
    "due": "lead: in <i>subdue</i>, from Latin <i>subd&umacr;cere</i>",
})
DEUK = {
    "slug": "deuk", "root": "*deuk-", "gloss": "to lead, to pull", "kind": "a root family",
    "h1_s": "*deuk- means &lsquo;lead&rsquo;",
    "lead": "A Proto-Indo-European root meaning to lead. Latin has <i>d&umacr;cere</i>, to lead, and English has many words "
            "built on it with a prefix: <i>produce</i>, <i>reduce</i>, <i>introduce</i>, <i>conduct</i>. Old English had words "
            "from the same root, the sources of <i>tug</i> and <i>tow</i> (Watkins 2011). The family shows why <i>reduce</i> "
            "makes <i>reduction</i>, and how stress tells <i>proDUCE</i> from <i>PROduce</i>.",
    "watkins": "deuk-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>deuk-</i>, except where another source is named.",
    "drawn": ("duct", "duct, marked"),
    "sources": [WSRC("deuk-"),
                ("Watkins 2011, Table of Indo-European Sound Correspondences: Latin initial d beside Old English initial t", "../credits.html"),
                ("Merriam-Webster, <i>duct</i>: Latin <i>ductus</i>, act of leading, from <i>d&umacr;cere</i>", "https://www.merriam-webster.com/dictionary/duct"),
                ("Merriam-Webster, <i>duke</i>: Anglo-French <i>duc</i>, from Latin <i>dux</i>, from <i>d&umacr;cere</i>", "https://www.merriam-webster.com/dictionary/duke"),
                ("Merriam-Webster, <i>conduit</i>: through Anglo-French, from Latin <i>cond&umacr;cere</i>", "https://merriam-webster.com/dictionary/Conduit"),
                ("Indo-European Lexicon, deuk- (Linguistics Research Center, University of Texas at Austin), which follows Pokorny: the list this family is drawn from", "https://lrc.la.utexas.edu/lex/master/0355"),
                ("Etymonline, *deuk-", "https://www.etymonline.com/word/%2Adeuk-"),
                ("Etymonline: <i>produce</i>, verb and noun", "https://www.etymonline.com/search?q=produce"),
                ("Etymonline: <i>educate</i>, from Latin <i>educare</i>", "https://www.etymonline.com/search?q=educate"),
                ("Etymonline: <i>subdue</i>", "https://www.etymonline.com/search?q=subdue"),
                ("Edward Carney, <i>A Survey of English Spelling</i> (Routledge, 1994): the long vowel before a final e, and the soft c before e. His pages are listed with steps 9 and 10", "../progressions.html")],
    "mw_sources": [
        ("Merriam-Webster, <i>subdue</i>", "https://www.merriam-webster.com/dictionary/subdue")],
    "roads": DEUK_ROADS, "clusters": DEUK_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("stress", "Stress tells the verb from the noun",
         ["<i>Produce</i> is two words with one spelling. The verb is pro<b>DUCE</b>: farms produce food. The noun is "
          "<b>PRO</b>duce: the food itself. <i>Conduct</i> works the same way: to con<b>DUCT</b> a band, but good <b>CON</b>duct. "
          "The verb has the stress on the root. The noun has it on the prefix.",
          "The marks show this only through the first vowel. In the verb the first syllable is said weakly, so its o stays bare. "
          "In the noun it is said in full, so the o takes a long mark. Nothing sends that o a vault: stress makes it long, and "
          "stress isn&rsquo;t a letter. The notation has no mark for stress itself, so the captions use capitals for it. Among the marks, only the &#601; of a weak vowel shows it.",
          "The pattern runs well beyond this family: <i>record</i>, <i>permit</i>, <i>object</i>, <i>present</i>, <i>contract</i>, "
          "<i>rebel</i>. A learner who knows it can hear which word is meant. A speller can see why two words that sound different are written alike. The spelling keeps the parts, pro + duce, and leaves the stress to the speaker."],
         [("produce", "verb: pro<b>DUCE</b>", "c.pr b.o | c.d l.u c.c e> ; nudge 5>4"),
          ("produce", "noun: <b>PRO</b>duce", "c.pr l.o | c.d l.u c.c e> ; nudge 5>4"),
          ("conduct", "verb: con<b>DUCT</b>", "c.c b.o c.n | c.d s.u c.ct"),
          ("conduct", "noun: <b>CON</b>duct", "c.c s.o c.n | c.d s.u c.ct")]),
        ("shift", "An ending can move the stress",
         ["Some suffixes decide where the stress falls. Before <i>-ion</i> it lands on the syllable just ahead of the suffix: "
          "<b>ED</b>ucate becomes edu<b>CA</b>tion, and pro<b>DUCE</b> becomes pro<b>DUC</b>tion. <i>-ity</i> does the same: "
          "pro<b>DUC</b>tive becomes produc<b>TIV</b>ity. The vowels don&rsquo;t always change with it. The a is long in <b>ED</b>ucate, edu<b>CA</b>tion and <b>ED</b>ucator alike; only the beat moves. The spelling stays the same throughout.",
          "Here the parts help the speller. The sounds change from word to word, and the parts do not: "
          "e + duc + ate, e + duc + at(e) + ion, e + duc + at(e) + or."], []),
    ],
    "students": ["produce", "product", "reduce", "conduct", "educate", "duct", "tug"],
    "s_lead": "These words come from one old word that meant <i>lead</i> or <i>pull</i>.",
    "uc": "the headings and notes were checked against Watkins 2011, <i>deuk-</i>, on 30 November 2026, with the other sources named beside them. "
          "Watkins lists every word here, or the word it is made from, except <i>conduit</i>, which Merriam-Webster traces to <i>cond&umacr;cere</i>. "
          "The weak vowel took its mark, &#601;, on 21 November 2026. Next: decide whether stress needs a mark.",
    "label": "Root family: *deuk-",
    "desc": "The root *deuk-, to lead, and its family: produce, reduce, conduct, educate, duke and tug, with why reduce makes reduction and how stress tells proDUCE from PROduce.",
}
ROOTS = [LEG, HAP, DEUK]


# ------------------------------------------------------------------ *sem-
# Made 10 November 2026, for the lesson on assimilation: assimilate is ad + simil + ate, and its own first s is the d of
# ad made like the s after it. The word list follows the Indo-European Lexicon's entry (Pokorny's sem-, one, together),
# fetched that day; simulate and simulation are plain kin of simultaneous and are in Etymonline's list as I recall it,
# which is still to be checked against the entry itself.
SEM_ROADS = [
    ("Latin <i>similis</i>", "of the same kind, like", [("simil", "simil")]),
    ("Latin <i>simul</i>", "at the same time", [("simul", "simul"), ("semble", "semble")]),
    ("Latin <i>simplex</i>, <i>simplus</i>, <i>singulus</i>", "simple, one-fold; alone, single", [("sim", "sim, sin")]),
    ("Greek <i>homos</i>", "same", [("homo", "homo")]),
    ("Old Norse <i>samr</i>, <i>s&oelig;mr</i>; Old English <i>sum</i>", "same; fitting; a certain one", [("germanic", "same, some, seem")]),
]
SEM_CLUSTERS = [
    {"key": "simil", "label": "simil", "spells": ["simil"], "head": "like",
     "road": "Latin <i>similis</i>, of the same kind, like",
     "note": "<i>Assimilate</i> means to make like: ad + simil + ate. Its prefix was itself made like the next sound: <i>ad-</i> "
             "is spelled <i>as-</i> before the s of simil. That is why it has two s&rsquo;s.",
     "groups": [
         [("similar", ["simil", "-ar"], "alike"), ("similarity", ["simil", "-ar", "-ity"], "a likeness"),
          ("dissimilar", ["dis-", "simil", "-ar"], "not alike")],
         [("simile", None, "a likeness drawn in words: as brave as a lion", "simil")],
         [("assimilate", ["as-", "simil", "-ate"], "make like; take in and make part of oneself"),
          ("assimilation", ["as-", "simil", "-at(e)", "-ion"], "a making like: in speech, one sound made like its neighbour")],
     ]},
    {"key": "simul", "label": "simul", "spells": ["simul"], "head": "together, at one time; make like",
     "road": "Latin <i>simul</i>, at the same time",
         "note": "<i>Simulate</i> is spelled simul, but Merriam-Webster derives Latin <i>simul&amacr;re</i>, to pretend, from <i>similis</i>, like. By its history it goes with <i>similar</i>, and by its spelling it sits here.",
     "groups": [
         [("simulate", ["simul", "-ate"], "copy, act like"), ("simulation", ["simul", "-at(e)", "-ion"], "a copy that acts like the real thing")],
         [("simultaneous", None, "happening at one time", "simul")],
     ]},
    {"key": "semble", "label": "semble", "spells": ["semble"], "head": "together; like",
     "road": "Latin <i>simul</i>, at the same time, in <i>assemble</i> and <i>ensemble</i>; and <i>similis</i>, like, in <i>resemble</i>. Both came through Old French (Etymonline, <i>assemble</i>)",
     "note": "<i>Assemble</i> has the same front double as <i>assimilate</i>, for the same reason: ad + semble, written as + semble.",
     "groups": [
         [("assemble", ["as-", "semble"], "bring together"), ("assembly", None, "a gathering; a putting together", "sembl")],
         [("resemble", ["re-", "semble"], "be like"), ("resemblance", ["re-", "sembl(e)", "-ance"], "a likeness", "sembl")],
         [("ensemble", ["en-", "semble"], "all the parts together; a group that plays as one")],
     ]},
    {"key": "sim", "label": "sim, sin", "spells": ["sim", "sin"], "head": "one",
     "road": "Latin <i>simplus</i> and <i>simplex</i>, simple, built as &lsquo;one-fold&rsquo;, and <i>singulus</i>, alone, single. <i>Simple</i> came through French (OED)",
     "groups": [
         [("simple", ["sim", "ple"], "of one fold: not mixed, not hard"), ("simplicity", ["sim", "plic", "-ity"], "the quality of being simple")],
         [("single", None, "one only", "sin"), ("singular", None, "one of a kind; in grammar, naming one", "sin")],
     ]},
    {"key": "homo", "label": "homo", "spells": ["homo"], "head": "same",
     "road": "Greek <i>homos</i>, same",
     "note": "Three words a teacher of spelling uses. <i>To</i>, <i>two</i> and <i>too</i> are homophones; <i>produce</i> the verb "
             "and <i>produce</i> the noun are <a href=\"deuk.html#stress-h\">homographs</a>.",
     "groups": [
         [("homophone", ["homo", "phone"], "a word with the same sound as another"),
          ("homograph", ["homo", "graph"], "a word written the same as another"),
          ("homonym", ["homo", "nym"], "a word with the same name as another: the same sound, the same spelling, or both")],
     ]},
    {"key": "germanic", "label": "same, some, seem", "spells": ["same", "some", "seem"], "head": "from Old Norse and Old English",
     "road": "Old Norse <i>samr</i>, same, and <i>s&oelig;mr</i>, fitting; Old English <i>sum</i>, one, a certain one. <i>Some</i> is inherited; <i>same</i> and <i>seem</i> came from Old Norse",
     "groups": [
         [("same", None, "not another", "same"), ("some", None, "a certain one, a certain amount", "some")],
         [("seem", None, "appear to be", "seem")],
     ]},
]
PARTS.update({
    "as-": "to, toward: Latin <i>ad-</i>, spelled <i>as-</i> before s",
    "en-": "in: from Latin <i>in</i>",
    "-ar": "like, having to do with",
    "-ance": "names it: makes a noun, often from a describing word in -ant, as <i>importance</i> from <i>important</i>",
    "ple": "-fold: Latin <i>-plus</i>, in <i>simplus</i>, simple",
    "phone": "voice, sound: Greek <i>ph&omacr;n&emacr;</i>",
    "graph": "scratch, draw, write: Greek <i>graphein</i>",
    "nym": "name: Greek <i>onuma</i>",
})
ROOT_PARTS.update({
    "simil": "like: Latin <i>similis</i>",
    "simul": "at one time: Latin <i>simul</i>",
    "semble": "together; like: Latin <i>simul</i> and <i>similis</i>, through Old French",
    "sim": "one: Latin <i>sim-</i>, in <i>simplex</i> and <i>simplus</i>",
    "homo": "same: Greek <i>homos</i>",
})
SEM = {
    "slug": "sem", "root": "*sem-", "gloss": "one; as one, together", "kind": "a root family",
    "h1_s": "*sem- means &lsquo;one&rsquo; or &lsquo;same&rsquo;",
    "lead": "A Proto-Indo-European root meaning one; as one, together. Latin has <i>similis</i>, like, and <i>simul</i>, at the "
            "same time. Greek has <i>homos</i>, same. <i>Some</i> comes from Old English, and <i>same</i> and <i>seem</i> from "
            "Old Norse (Watkins 2011). The family shows a spelling pattern: <i>assimilate</i> means to make like, and its double s is a prefix made like the next sound.",
    "watkins": "sem-1",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>sem-</i>1, except where another source is named.",
    "drawn": ("same", "same, marked"),
    "sources": [WSRC("sem-1"), WSRC("pel-3", ": <i>-plo-</i>, -fold, in <i>simplus</i>"),
                ("Indo-European Lexicon, sem- (Linguistics Research Center, University of Texas at Austin), which follows Pokorny: the list this family is drawn from", "https://lrc.la.utexas.edu/lex/master/1686"),
                ("Etymonline, *sem- (1)", "https://www.etymonline.com/search?q=*sem-"),
                ("Etymonline: <i>assimilate</i>, <i>assemble</i>, <i>accommodate</i>, and the prefixes <i>ad-</i>, <i>com-</i>, <i>in-</i>, <i>sub-</i>, <i>ob-</i>, <i>dis-</i> and <i>ex-</i>, each with the forms it takes", "https://www.etymonline.com/search?q=ad-"),
                ("Edward Carney, <i>A Survey of English Spelling</i> (Routledge, 1994), on doubled consonants: his pages are listed with step 14", "../steps/14.html")],
    "mw_sources": [
        ("Merriam-Webster, <i>simulate</i>", "https://www.merriam-webster.com/dictionary/simulate")],
    "roads": SEM_ROADS, "clusters": SEM_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("front", "A double at the front of a word",
         ["A double near the end of a word usually marks a suffix joining a short vowel: get + t + ing "
          "(<a href=\"../steps/14.html\">step 14</a>). A double near the front usually marks something else: a Latin prefix whose "
          "last letter changed to match the first letter of the root. Etymonline gives these forms under each prefix. The spelling shows the change.",
          "<b>ad-</b>, to, toward: <i>ac</i>cept, <i>af</i>fix, <i>al</i>lot, <i>ap</i>pear, <i>as</i>semble, <i>at</i>tract. "
          "<b>com-</b>, with: <i>col</i>lect, <i>cor</i>rect, <i>con</i>duct. "
          "<b>in-</b>, not, or into: <i>il</i>legal, <i>im</i>mature, <i>ir</i>regular. "
          "<b>sub-</b>, under: <i>suc</i>ceed, <i>suf</i>fix, <i>sup</i>port. "
          "<b>ob-</b>, against: <i>oc</i>cur, <i>of</i>fer, <i>op</i>pose. "
          "<b>dis-</b>, apart: <i>dif</i>fer. <b>ex-</b>, out: <i>ef</i>fect.",
          "<i>Affix</i> and <i>suffix</i> are themselves examples: ad + fix, fastened to, and sub + fix, fastened under. The "
          "words for word parts were built the way they describe."], []),
        ("accommodate", "Accommodate: two doubles, two joins",
         ["<i>Accommodate</i> is ad + com + mod + ate: to fit one thing to another. The d of <i>ad-</i> became c before the c of "
          "<i>com-</i>, which gives the two c&rsquo;s. Then <i>com-</i> met the m of <i>mod</i>, a measure, which gives the two "
          "m&rsquo;s with no change at all. A speller who knows the parts writes ac + com + mod + ate and has nothing to remember. Its family is "
          "<a href=\"med.html\">*med-</a>, to measure."], []),
        ("test", "A test for the speller",
         ["Take the front off and see what is left. <i>Collect</i> without <i>col</i> leaves <a href=\"leg.html#c-lect\">lect</a>, "
          "which turns up in <i>select</i> and <i>elect</i>: a prefix and a root, so the double belongs. <i>Assemble</i> without "
          "<i>as</i> leaves semble, as in <i>resemble</i>.",
          "Not every front double is a prefix that changed. In <i>unnatural</i>, <i>misspell</i> and <i>dissatisfied</i> nothing "
          "changed: each part brought its own letter, un + natural, mis + spell, dis + satisfied. And some doubles have no join "
          "at all: <i>rabbit</i>, <a href=\"leg.html#w-lesson\"><i>lesson</i></a>. The family is what shows a join, as it does "
          "for <a href=\"hap.html\"><i>happy</i></a>."], []),
    ],
    "students": ["same", "some", "similar", "simple", "single", "assemble", "resemble"],
    "s_lead": "These words come from one old word that meant <i>one</i> or <i>same</i>.",
    "uc": "the word list follows the Indo-European Lexicon, which follows Pokorny. It was checked on 10 November 2026 against Etymonline&rsquo;s list for the root, read in a copy of that dictionary. That list has <i>simulate</i>, <i>simulation</i>, "
          "<i>homophone</i> and <i>homonym</i>. <i>Simile</i> and <i>homograph</i> are in neither list and are here as "
          "plain kin of <i>similar</i> and <i>homophone</i>. On 30 November 2026 the headings and notes were checked against "
          "Watkins 2011, <i>sem-</i>1. He gives <i>same</i> and <i>seem</i> as Old Norse, so the page no longer calls them inherited. "
          "Next: decide whether the path needs a step for prefixes that change to match.",
    "label": "Root family: *sem-",
    "desc": "The root *sem-, one or same, and its family: similar, simple, single, assemble, resemble and same, with a lesson on assimilation: why assimilate, collect and accommodate double at the front.",
}
ROOTS = [LEG, HAP, DEUK, SEM]


# ------------------------------------------------------------------ *med-
# Made 10 November 2026, as the home of accommodate. The word list follows the Indo-European Lexicon's entry
# (Pokorny's med-, to mete, to allot; to heal, to give advice), fetched that day; accommodation is a plain derivative.
MED_ROADS = [
    ("Latin <i>modus</i>", "measure, size, limit, manner", [("mod", "mod, mode"), ("commod", "mod, after com-"), ("french", "mould")]),
    ("Latin <i>med&emacr;r&imacr;</i>, <i>medit&amacr;r&imacr;</i>", "to look after, to heal; to think about", [("med", "med")]),
    ("Old English <i>metan</i>, <i>m&omacr;tan</i>", "to measure; to be permitted", [("germanic", "mete, must")]),
]
MED_CLUSTERS = [
    {"key": "mod", "label": "mod, mode", "spells": ["mod", "mode"], "head": "a measure, a manner",
     "road": "Latin <i>modus</i>, measure, size, limit, manner",
     "groups": [
         [("mode", ["mode"], "a way of doing something"), ("modal", ["mod(e)", "-al"], "having to do with manner; in grammar, a verb such as <i>can</i> or <i>must</i>", "mod")],
         [("model", None, "a small measure: a pattern to copy", "mod"), ("module", ["mod", "-ule"], "a small measure: a unit that fits with others"),
          ("modulate", ["mod", "-ul(e)", "-ate"], "adjust to a measure")],
         [("moderate", None, "kept within measure", "mod"), ("immoderate", None, "beyond measure", "mod")],
         [("modest", None, "keeping due measure: not boastful", "mod"), ("immodest", None, "not modest", "mod")],
         [("modern", None, "of just now: Latin <i>modo</i>, by the measure, just now", "mod"), ("modicum", None, "a small amount", "mod")],
     ]},
    {"key": "commod", "label": "mod, after com-", "spells": ["mod", "mode"], "head": "with due measure: fitting",
     "road": "Latin <i>commod&amacr;re</i>, built on com- and <i>modus</i> (Etymonline, <i>accommodate</i>)",
     "note": "Com + mod doubles the m with nothing changed: each part brings its own. Put <i>ad-</i> in front and its d turns to c "
             "before the c of com: ac + com + mod + ate.",
     "groups": [
         [("accommodate", ["ac-", "com-", "mod(e)", "-ate"], "fit one thing to another; make room for", "mod"),
          ("accommodation", ["ac-", "com-", "mod(e)", "-at(e)", "-ion"], "a fitting in; a place to stay", "mod")],
         [("commodity", ["com-", "mod", "-ity"], "a useful thing; a thing bought and sold"),
          ("commodious", ["com-", "mod", "-ious"], "roomy"), ("commode", ["com-", "mode"], "a fitting piece of furniture", "mod")],
     ]},
    {"key": "med", "label": "med", "spells": ["med"], "head": "heal; think over",
     "road": "Latin <i>med&emacr;r&imacr;</i>, to look after, to heal, and <i>medit&amacr;r&imacr;</i>, to think about, to consider",
     "groups": [
         [("medical", ["med", "-ic", "-al"], "having to do with healing"), ("medicate", ["med", "-ic", "-ate"], "treat with medicine"),
          ("medicine", None, "the art of healing; what heals", "med")],
         [("remedy", None, "a cure: what heals again", "med")],
         [("meditate", None, "think over", "med")],
     ]},
    {"key": "french", "label": "mould", "spells": ["mould"], "head": "a shape to measure by",
     "road": "From Latin <i>modus</i> (Watkins 2011 lists <i>mold</i> under it), through French <i>molde</i> (OED)",
     "groups": [[("mould", None, "a hollow shape that gives its form to what is poured in; <i>mold</i> in American spelling", "mould")]],
    },
    {"key": "germanic", "label": "mete, must", "spells": ["mete", "must"], "head": "measure; be permitted: from Old English",
     "road": "Old English <i>metan</i>, to measure, and, possibly, <i>m&omacr;tan</i>, to have occasion, to be permitted or obliged",
     "note": "<i>Must</i> is on the path as an <a href=\"../constructions.html\">operator</a>. Watkins 2011 links it to this root "
             "only as possible, through Old English <i>m&omacr;tan</i>.",
     "groups": [[("mete", None, "measure out, as in <i>mete out</i>", "mete"), ("must", None, "have to", "must")]],
    },
]
PARTS.update({
    "ac-": "to, toward: Latin <i>ad-</i>, spelled <i>ac-</i> before c",
    "com-": "with, together",
    "-ule": "small",
    "-ious": "full of, having",
})
ROOT_PARTS.update({
    "mod": "a measure, a manner: Latin <i>modus</i>",
    "mode": "a measure, a manner: Latin <i>modus</i>",
    "med": "heal; think over: Latin <i>med&emacr;r&imacr;</i>, <i>medit&amacr;r&imacr;</i>",
})
MED = {
    "slug": "med", "root": "*med-", "gloss": "to take the right measure", "kind": "a root family",
    "h1_s": "*med- means &lsquo;measure&rsquo;",
    "lead": "A Proto-Indo-European root meaning to take appropriate measures. Latin has <i>modus</i>, measure, manner; "
            "<i>med&emacr;r&imacr;</i>, to heal; and <i>medit&amacr;r&imacr;</i>, to think about. Old English has <i>metan</i>, to measure, "
            "the source of <i>mete</i> (Watkins 2011). <i>Accommodate</i>, a word many people find hard to spell, is in this family. Its parts explain its spelling.",
    "watkins": "med-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>med-</i>, except where another source is named.",
    "drawn": ("mode", "mode, marked"),
    "sources": [WSRC("med-"),
                ("Indo-European Lexicon, med- (Linguistics Research Center, University of Texas at Austin), which follows Pokorny: the list this family is drawn from", "https://lrc.la.utexas.edu/lex/master/1238"),
                ("Etymonline, *med-, read on its page for <i>modus</i>", "https://www.etymonline.com/word/modus"),
                ("Etymonline: <i>accommodate</i>, from Latin <i>ad</i> + <i>commodare</i>", "https://www.etymonline.com/search?q=accommodate"),
                ("Etymonline: <i>must</i>", "https://www.etymonline.com/search?q=must")],
    "roads": MED_ROADS, "clusters": MED_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("accommodate", "Accommodate: two doubles, two joins",
         ["<i>Accommodate</i> is ad + com + mod + ate: to fit one thing to the measure of another. It has two doubles, and "
          "they aren&rsquo;t the same kind.",
          "The two c&rsquo;s are a prefix that changed. The d of <i>ad-</i> became c before the c of <i>com-</i>, as it does in "
          "<i>accept</i> and <i>accuse</i>. The two m&rsquo;s are two parts meeting: <i>com-</i> ends in m and <i>mod</i> begins "
          "with one, and nothing changed. A speller who writes the parts, ac + com + mod + ate, has no letters to count.",
          "More on prefixes that change to match is with <a href=\"sem.html#front-h\"><i>assimilate</i></a>, whose own spelling "
          "shows it."], []),
    ],
    "students": ["mode", "model", "modern", "medicine", "remedy", "must", "accommodate"],
    "s_lead": "These words come from one old word that meant <i>measure</i>.",
    "uc": "the word list follows the Indo-European Lexicon, which follows Pokorny. It was checked on 10 November 2026 against Etymonline&rsquo;s list for the root. "
          "On 30 November 2026 the headings were checked against Watkins 2011, <i>med-</i>, who gives <i>must</i> only as possibly from the root.",
    "label": "Root family: *med-",
    "desc": "The root *med-, to take the right measure, and its family: mode, model, modern, medicine, must and accommodate, with why accommodate has two c's and two m's.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED]


# ------------------------------------------------------------------ *leuk-
# Made 12 November 2026, as the home of illustrate. The word list follows the Indo-European Lexicon's entry (Pokorny's
# leuk-, to light, shine; see), fetched that day, and was checked against Etymonline's list for the root. Etymonline
# lists illustration and illumination (the verbs are their stems). Lynx, which Etymonline gives only as probable, is
# under Marginal or debated (12 November 2026). Illustrate is drawn as Dante ruled that day: il + lustr + ate, the seams
# at the joins of the parts, the syllables il | lus | trate crossing them.
LEUK_ROADS = [
    ("Latin <i>l&umacr;str&amacr;re</i>", "to purify, to illuminate", [("lustr", "lustr, lustre")]),
    ("Latin <i>l&umacr;men</i>", "light", [("lumin", "lumen, lumin")]),
    ("Latin <i>l&umacr;x</i>, <i>l&umacr;c&emacr;re</i>", "light; to shine", [("luc", "luc, lux")]),
    ("Latin <i>l&umacr;na</i>", "the moon", [("lun", "lun")]),
    ("Greek <i>leukos</i> (Watkins 2011)", "clear, white", [("greek", "leuk")]),
    ("Old English <i>l&emacr;oht</i>, from Germanic", "light", [("germanic", "light")]),
]
LEUK_CLUSTERS = [
    {"key": "lustr", "label": "lustr, lustre", "spells": ["lustr", "lustre"], "head": "make bright; a shine",
     "road": "Latin <i>l&umacr;str&amacr;re</i>, to purify, to illuminate (Watkins 2011). Latin <i>ill&umacr;str&amacr;re</i> is <i>in-</i> + <i>l&umacr;str&amacr;re</i> (Etymonline, <i>illustrate</i>)",
         "note": "Merriam-Webster gives <i>illustrious</i> as Latin <i>ill&umacr;stris</i>, which it says is probably from <i>ill&umacr;str&amacr;re</i>.",
     "groups": [
         [("illustrate", ["il-", "lustr", "-ate"], "throw light on: make clear, by an example or a picture"),
          ("illustration", ["il-", "lustr", "-at(e)", "-ion"], "an example or a picture that makes something clear"),
          ("illustrative", ["il-", "lustr", "-at(e)", "-ive"], "serving to make clear")],
         [("illustrious", ["il-", "lustr", "-ious"], "shining: famous for what one has done")],
         [("lustre", None, "a soft shine; <i>luster</i> in American spelling", "lustre"),
          ("lacklustre", ["lack", "lustre"], "without shine: dull")],
     ]},
    {"key": "lumin", "label": "lumen, lumin", "spells": ["lumen", "lumin"], "head": "a light",
     "road": "Latin <i>l&umacr;men</i>, light, an opening",
     "note": "English writes <i>lumen</i> on its own and <i>lumin</i> with an ending after it: lumen, but lumin + ous.",
     "groups": [
         [("illuminate", ["il-", "lumin", "-ate"], "light up; make clear"),
          ("illumination", ["il-", "lumin", "-at(e)", "-ion"], "a lighting up")],
         [("luminous", ["lumin", "-ous"], "giving off light"), ("luminary", ["lumin", "-ary"], "a body that gives light; a person who lights the way")],
         [("lumen", ["lumen"], "a measure of light: what a bulb&rsquo;s box counts")],
     ]},
    {"key": "luc", "label": "luc, lux", "spells": ["luc", "lux"], "head": "light; shine",
     "road": "Latin <i>l&umacr;x</i>, light, and <i>l&umacr;c&emacr;re</i>, to shine",
     "note": "We read <i>lux</i> as luc + s: the x spells the sounds of c and s together. Without the s, the c shows: <i>lucid</i>, <i>lucent</i>.",
     "groups": [
         [("lucid", ["luc", "-id"], "clear: easy to understand"),
          ("elucidate", ["e-", "luc", "-id", "-ate"], "make clear: bring out into the light")],
         [("lucent", ["luc", "-ent"], "shining"), ("translucent", ["trans-", "luc", "-ent"], "letting light through, but not clear like glass")],
         [("pellucid", ["pel-", "luc", "-id"], "clear right through")],
         [("lux", ["lux"], "a measure of the light falling on a surface")],
     ]},
    {"key": "lun", "label": "lun, lune", "spells": ["lun", "lune", "lun(e)"], "head": "the moon",
     "road": "Latin <i>l&umacr;na</i>, the moon",
         "note": "Merriam-Webster says <i>lune</i> was probably borrowed from New Latin <i>l&umacr;na</i>.",
     "groups": [[("lune", ["lune"], "a crescent, the shape of a new moon"), ("lunar", ["lun(e)", "-ar"], "having to do with the moon")]]},
    {"key": "greek", "label": "leuk", "spells": ["leuk", "leuko"], "head": "white, bright",
     "road": "Greek <i>leukos</i>, clear, white (Watkins 2011, <i>leuk-</i>; Etymonline). The 1985 edition did not list it under this root",
     "groups": [
         [("leukemia", ["leuk", "-emia"], "a cancer of the blood, named for its white cells; <i>leukaemia</i> in British spelling"),
          ("leukocyte", ["leuko", "cyte"], "a white blood cell")],
     ]},
    {"key": "germanic", "label": "light", "spells": ["light"], "head": "light: English&rsquo;s own word",
     "road": "Old English <i>l&emacr;oht</i>, light, from Germanic",
     "note": "Not every <i>light</i> is this root&rsquo;s. See <a href=\"#two-h\">Two lights</a>.",
     "groups": [
         [("light", ["light"], "brightness: what lets us see"), ("lighten", ["light", "-en"], "make brighter")],
         [("lightning", None, "a flash of light in a storm", "light")],
     ]},
]
PARTS.update({
    "pel-": "through: Latin <i>per</i>, spelled <i>pel-</i> before l",
    "lack": "be without: an English word",
    "-ous": "full of, having",
    "-id": "having the quality of",
    "-emia": "a condition of the blood",
    "cyte": "a cell: Greek <i>kutos</i>, a hollow, a vessel",
    "-en": "make or become (<i>lighten</i>); or a past form (<i>taken</i>)",
})
ROOT_PARTS.update({
    "lustr": "purify, illuminate: Latin <i>l&umacr;str&amacr;re</i>",
    "lustre": "a shine",
    "lumin": "light: Latin <i>l&umacr;men</i>",
    "lumen": "light: Latin <i>l&umacr;men</i>",
    "luc": "light, shine: Latin <i>l&umacr;x</i>, <i>l&umacr;c&emacr;re</i>",
    "lux": "light: Latin <i>l&umacr;x</i>",
    "lun": "the moon: Latin <i>l&umacr;na</i>",
    "lune": "the moon: Latin <i>l&umacr;na</i>",
    "leuk": "white: Greek <i>leukos</i>",
    "leuko": "white: Greek <i>leukos</i>",
    "light": "light: Old English <i>l&emacr;oht</i>",
})
LEUK_DEBATED = {"lead": DEBATED_LEAD, "clusters": [
    {"key": "lynx", "label": "lynx", "spells": ["lynx"], "head": "a wild cat", "road": "Greek <i>lunx</i>, lynx",
     "why": "Watkins 2011 says some attribute Greek <i>lunx</i> to this root, as if named for its shining eyes, but that it is more likely of obscure origin. The Indo-European Lexicon lists it with the root. Etymonline gives the link only as probable.",
     "groups": [[("lynx", None, "a wild cat with sharp eyes", "lynx")]]},
]}
LEUK = {
    "slug": "leuk", "root": "*leuk-", "gloss": "light, brightness", "kind": "a root family",
    "h1_s": "*leuk- means &lsquo;light&rsquo;",
    "lead": "A Proto-Indo-European root meaning light, brightness. Latin has <i>l&umacr;x</i>, light; <i>l&umacr;c&emacr;re</i>, to shine; "
            "<i>l&umacr;men</i>, light; <i>l&umacr;na</i>, the moon; and <i>l&umacr;str&amacr;re</i>, to purify, to illuminate. "
            "Old English has <i>l&emacr;oht</i>, light (Watkins 2011). <i>Illustrate</i> is in this family: to put light on a thing, by an example or a picture.",
    "watkins": "leuk-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>leuk-</i>, except where another source is named.",
    "drawn": ("illustrate", "illustrate, marked: il + lustr + ate"),
    "sources": [WSRC("leuk-"),
                ("Indo-European Lexicon, leuk- (Linguistics Research Center, University of Texas at Austin), which follows Pokorny: the list this family is drawn from", "https://lrc.la.utexas.edu/lex/master/1197"),
                ("Etymonline, *leuk-: the root&rsquo;s list, which has illustration, illumination and every word here", "https://www.etymonline.com/word/*leuk-"),
                ("Etymonline: <i>illustrate</i>, from Latin <i>ill&umacr;str&amacr;re</i>, in- + <i>l&umacr;str&amacr;re</i>", "https://www.etymonline.com/search?q=illustrate"),
                ("Etymonline: <i>illuminate</i>, from Latin in- + <i>l&umacr;men</i>", "https://www.etymonline.com/word/Illuminate"),
                ("Etymonline, *legwh-: the root of <i>light</i>, not heavy, and of <i>lung</i>", "https://www.etymonline.com/word/*legwh-")],
    "mw_sources": [
        ("Merriam-Webster, <i>illustrious</i>", "https://www.merriam-webster.com/dictionary/illustrious"),
        ("Merriam-Webster, <i>lune</i>", "https://www.merriam-webster.com/dictionary/lune")],
    "roads": LEUK_ROADS, "clusters": LEUK_CLUSTERS, "debated": LEUK_DEBATED, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("il", "Il-: in- before l",
         ["<i>Illustrate</i> has two l&rsquo;s because each part brings one: il + lustr + ate, il + lumin + ate. The prefix "
          "is <i>in-</i>, spelled <i>il-</i> before l, as in <i>illegal</i>.",
          "Here <i>in-</i> means in, into: to put light into a thing. In <i>illegal</i> it means not. They are two Latin "
          "prefixes spelled alike (Watkins 2011, <i>en</i> and <i>ne</i>), and both are spelled <i>il-</i> before l. <i>Pellucid</i> does the same with "
          "<i>per-</i>, through: pel + luc + id.",
          "More on prefixes that change to match is with <a href=\"sem.html#front-h\"><i>assimilate</i></a>."], []),
        ("lux", "The c inside lux",
         ["<i>Lux</i>, light, ends in x, and x spells two sounds, /k/ and /s/. We read them as the c of the root and an "
          "s: luc + s. Wherever the s isn&rsquo;t there, the c shows again: <i>lucid</i>, <i>lucent</i>, "
          "<i>translucent</i>, <i>elucidate</i>. A speller who knows the root is <i>luc</i> knows why those words have a c "
          "and not a k or an s."], []),
        ("two", "Two lights",
         ["English has two words spelled <i>light</i>. One is this root&rsquo;s: brightness, a lamp, to light a fire. The "
          "other means not heavy. It comes from another root, <i>*legwh-</i>, which also gave <i>lung</i> (Etymonline, <i>*legwh-</i>). "
          "The two words have the same spelling by chance.",
          "So <i>lighten</i> is two words as well: to make brighter, and to make less heavy. The sentence says which. The "
          "word sum is the same, light + en, because each <i>light</i> is a base in its own right."], []),
    ],
    "students": ["light", "lighten", "lunar", "lucid", "translucent", "illuminate", "illustrate", "illustration"],
    "s_lead": "These words come from one old word that meant <i>light</i>.",
    "uc": "the headings and notes were checked against Watkins 2011, <i>leuk-</i>, on 30 November 2026, with the other sources named beside them. "
          "Watkins 2011 lists Greek <i>leukos</i> under the root, as Etymonline does; the 1985 edition did not. <i>Lynx</i> is under Marginal or debated, "
          "and Watkins 2011 still calls it more likely of obscure origin.",
    "label": "Root family: *leuk-",
    "desc": "The root *leuk-, light, and its family: illustrate, illuminate, lucid, translucent, lunar and light, with why illustrate has two l's and lucid has a c.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK]


# ------------------------------------------------------------------ *per-
# Made 19 November 2026, as a word study of experiment and experience. The word list follows the Indo-European Lexicon's
# entry (Pokorny's per- 2e, to dare, to risk, to try), fetched that day: fear, experience, experiment, expert, peril,
# perilous, parlous, empiric, pirate. Etymonline's own pages weren't reachable that day. The Middle English Dictionary's
# entry for experiment was. The marks (data/family_codes.json) follow very (per, closed: a short e) and here (pe, open: a
# long e with the vault), and the pair's two syllable breaks are the page's lesson.
PER_ROADS = [
    ("Latin <i>exper&imacr;r&imacr;</i>", "to try, to learn by trying", [("peri", "peri"), ("pert", "pert")]),
    ("Latin <i>per&imacr;culum</i>", "a trial; a danger", [("peril", "peril, parl")]),
    ("Greek <i>peira</i>, <i>peir&amacr;n</i>", "a trial, an attempt; to attempt", [("pir", "pir")]),
    ("Old English <i>f&aelig;r</i>, from Germanic", "danger, a sudden calamity", [("fear", "fear")]),
]
PER_CLUSTERS = [
    {"key": "peri", "label": "peri", "spells": ["peri"], "head": "try, test",
     "road": "Latin <i>exper&imacr;r&imacr;</i>, to try, to learn by trying: ex- and the verb&rsquo;s stem, <i>per&imacr;-</i>",
     "note": "The i is the stem&rsquo;s own vowel, and it stays in every word. It also decides how the e before it sounds: see "
             "<a href=\"#break-h\">Short e, long e</a>.",
     "groups": [
         [("experiment", ["ex-", "peri", "-ment"], "a test you set up, to find something out"),
          ("experimental", ["ex-", "peri", "-ment", "-al"], "done as a test; new and untried"),
          ("experimentation", ["ex-", "peri", "-ment", "-ation"], "the work of testing")],
         [("experience", ["ex-", "peri", "-ence"], "what you learn by living through things"),
          ("experienced", ["ex-", "peri", "-enc(e)", "-ed"], "having lived through it, and learned"),
          ("experiential", ["ex-", "peri", "-ent", "-ial"], "learned by doing: the c of -ence is a t again")],
     ]},
    {"key": "pert", "label": "pert", "spells": ["pert"], "head": "tried, tested",
     "road": "Latin <i>expertus</i>, tried, proved: the past form of <i>exper&imacr;r&imacr;</i> (Lewis and Short)",
     "note": "<i>Expert</i> is the Latin past form, as <i>collect</i> is from <i>lectus</i>.",
     "groups": [
         [("expert", ["ex-", "pert"], "someone tried and found skilled"), ("expertise", ["ex-", "pert", "-ise"], "the skill of an expert")],
     ]},
    {"key": "peril", "label": "peril, parl", "spells": ["peril", "parl"], "head": "a trial; a danger",
     "road": "Latin <i>per&imacr;culum</i>, a trial, a danger",
     "note": "Watkins 2011 lists <i>parlous</i> with <i>peril</i> under <i>per&imacr;culum</i>. It means risky, as in a parlous state of affairs.",
     "groups": [
         [("peril", None, "danger", "peril"), ("perilous", ["peril", "-ous"], "full of danger"),
          ("parlous", None, "risky, dangerous", "parl")],
     ]},
    {"key": "pir", "label": "pir", "spells": ["pir"], "head": "a trial; to try",
     "road": "Greek <i>peira</i>, a trial, an attempt, and <i>peir&amacr;n</i>, to attempt",
     "note": "<i>Pirate</i> and <i>empirical</i> have the same i. It is long in <i>pi</i>, an open syllable, and short in "
             "<i>pir</i>, a closed one.",
     "groups": [
         [("empirical", ["em-", "pir", "-ic", "-al"], "known by trying and looking, not from theory")],
         [("pirate", None, "one who attacks ships at sea", "pir")],
     ]},
    {"key": "fear", "label": "fear", "spells": ["fear"], "head": "danger, and the feeling it brings",
     "road": "Old English <i>f&aelig;r</i>, danger, a sudden calamity, from Germanic. English inherited it; it was not borrowed",
         "note": "Merriam-Webster says the Germanic word perhaps goes back to this root. It calls that the usual account in dictionaries, and says the first meaning of the Germanic word is uncertain.",
     "groups": [
         [("fear", None, "the feeling that danger is near", "fear"), ("fearful", ["fear", "-ful"], "full of fear")],
     ]},
]
PARTS.update({
    "ex-": "out; or thoroughly: Latin <i>ex</i>",
    "-ment": "the act, the means or the result of",
    "-ation": "the act or process of",
    "-ial": "having to do with",
    "-ise": "the state or skill of",
    "-ed": "already happened (<i>jumped</i>); or describing what was done (<i>experienced</i>)",
    "em-": "in: Greek <i>en</i>, spelled <i>em-</i> before p",
})
ROOT_PARTS.update({
    "peri": "try: Latin <i>exper&imacr;r&imacr;</i>, to try, to learn by trying",
    "pert": "tried: Latin <i>expertus</i>, the past form of <i>exper&imacr;r&imacr;</i>",
    "peril": "a trial, a danger: Latin <i>per&imacr;culum</i>",
    "pir": "a trial, an attempt: Greek <i>peira</i>",
    "fear": "danger; the feeling it brings: Old English <i>f&aelig;r</i>, danger",
})
SWALK = [   # the stress walk: (word, [(syllable, 1 main stress | 2 a lighter stress | 0 weak)], what changed)
    ("experiment", [("ex", 0), ("per", 1), ("i", 0), ("ment", 0)], "the noun: <i>per</i> takes the stress, and its e is short"),
    ("experimental", [("ex", 0), ("per", 2), ("i", 0), ("men", 1), ("tal", 0)], "the stress walks to <i>men</i>, and its weak e comes back full"),
    ("experimentation", [("ex", 0), ("per", 2), ("i", 0), ("men", 0), ("ta", 1), ("tion", 0)], "on again, to <i>ta</i>: <i>men</i> goes weak, and the t spells sh before <i>-ion</i>"),
    ("experience", [("ex", 0), ("pe", 1), ("ri", 0), ("ence", 0)], "<i>pe</i> takes the stress, and its e is long"),
    ("experiential", [("ex", 0), ("pe", 2), ("ri", 0), ("en", 1), ("tial", 0)], "the stress walks to <i>en</i>, the c is a t, and the t spells sh"),
    ("expert", [("ex", 1), ("pert", 0)], "the stress sits on the prefix, and <i>per</i> is an r unit, as in <i>her</i>"),
    ("expertise", [("ex", 2), ("per", 0), ("tise", 1)], "a French ending takes the stress, and keeps its French sound"),
]
SWALK_CSS = """<style>
.swalk{display:grid;gap:10px;margin:18px 0 6px}
.swalk .pwr{display:grid;grid-template-columns:minmax(9rem,max-content) 1fr;gap:4px 18px;align-items:end;padding:10px 14px;border:1px solid var(--line);border-radius:12px;background:var(--card)}
.swalk .pws{display:flex;align-items:flex-end;gap:2px;font-family:var(--display);line-height:1}
.swalk .pws span{padding:0 1px}
.swalk .pw0{font-size:1.15rem;color:var(--soft)}
.swalk .pw2{font-size:1.55rem;color:var(--ink)}
.swalk .pw1{font-size:2.2rem;color:var(--verb,#b5402f);font-weight:600;transform:translateY(-6px)}
.swalk .pwr p{grid-column:1/-1;margin:0;color:var(--soft);font-size:.95rem}
.swalk .pwd{color:var(--line);font-size:1.1rem}
.pwkey{color:var(--soft);font-size:.92rem;margin:0}
.ptime{list-style:none;margin:16px 0 4px;padding:0 0 0 18px;border-left:3px solid var(--line);display:grid;gap:14px}
.ptime li{position:relative}
.ptime li::before{content:"";position:absolute;left:-26px;top:.45em;width:13px;height:13px;border-radius:50%;background:var(--card);border:3px solid var(--modal,#3f6488)}
.ptime b{display:block}
.ptime .now::before{background:var(--modal,#3f6488)}
@media (max-width:560px){.swalk .pwr{grid-template-columns:1fr}}
</style>"""
def _swalk():
    rows = []
    for w, sy, why in SWALK:
        parts = '<span class="pwd">&middot;</span>'.join(f'<span class="pw{k}">{s}</span>' for s, k in sy)
        aria = "-".join(s.upper() if k == 1 else s for s, k in sy)
        rows.append(f'<div class="pwr"><span class="pww"><b>{w}</b></span><span class="pws" role="img" aria-label="{aria}">{parts}</span><p>{why}</p></div>')
    return (SWALK_CSS + '<div class="swalk">' + "".join(rows) + '</div><p class="pwkey">Large and red: the main stress. '
            'Middle: a lighter stress. Small and grey: weak, where the vowel is said quickly, often as the sound in the a of <i>about</i>.</p>')
PER_TIME = ('<ol class="ptime">'
    '<li><b>Proto-Indo-European <i>*per-</i></b>to try, to risk (Watkins 2011)</li>'
    '<li><b>Latin <i>exper&imacr;r&imacr;</i>, to try</b>Three words from one verb. <i>Exper&imacr;mentum</i>, an attempt, an experiment; '
    '<i>experientia</i>, a trial, a proof, experience; <i>expertus</i>, tried (Wiktionary; Lewis and Short)</li>'
    '<li><b>Middle English</b><i>Experiment</i> and <i>experience</i> both come through Old French (Wiktionary). '
    'The Middle English Dictionary gives <i>experiment</i> as a test, a proof, even a tried remedy for an illness</li>'
    '<li><b>English now</b>An <i>experiment</i> is a test you set up. <i>Experience</i> is what you have lived through</li>'
    '<li class="now"><b>French now</b>One word. <i>Exp&eacute;rience</i> means both an experiment and an experience (Wiktionary)</li>'
    '</ol>')
PER = {
    "slug": "per", "root": "*per-", "gloss": "to try, to risk", "kind": "a root family: a word study",
    "h1_s": "*per- means &lsquo;try&rsquo; or &lsquo;risk&rsquo;",
    "lead": "A Proto-Indo-European root meaning to try, to risk. Latin has <i>exper&imacr;r&imacr;</i>, to try, to learn by trying, "
            "and <i>per&imacr;culum</i>, a trial, a danger. Greek has <i>peira</i>, a trial. Old English has <i>f&aelig;r</i>, danger, "
            "the source of <i>fear</i> (Watkins 2011). De Vaan (2008, p. 446) reads the Latin words differently: he puts <i>exper&imacr;r&imacr;</i> and <i>per&imacr;culum</i> with <i>pari&omacr;</i>, to give birth, under a root meaning to provide. Two words in the family, <i>experiment</i> and <i>experience</i>, have the same "
            "letters up to the i and different sounds for the e. This page explains both.",
    "watkins": "per-4",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>per-</i>3, except where another source is named.",
    "drawn": ("experience", "experience, marked: ex + peri + ence, with the vault that makes the e long"),
    "sources": [WSRC("per-4"),
                ("Wiktionary, Latin <i>experior</i>: ex- + <i>*perior</i>, try; fourth conjugation", "https://en.wiktionary.com/wiki/experior"),
                ("Lewis and Short, <i>expertus</i>: from <i>experior</i>; tried, proved", "https://atlas.perseus.tufts.edu/dictionaries/entry/urn:cite2:scaife-viewer:dictionary-entries.atlas_v1:lat.ls.perseus-eng2-n17030"),
                ("Wiktionary, <i>experience</i>: Old French, from Latin <i>experientia</i>, from <i>experi&emacr;ns</i>, present participle of <i>exper&imacr;r&imacr;</i>", "https://en.wiktionary.com/wiki/experience"),
                ("Wiktionary, <i>experiment</i>: Old French <i>esperiment</i>, from Latin <i>exper&imacr;mentum</i>, from <i>experior</i>", "https://www.wikiwand.com/en/dictionary/experiment"),
                ("Wiktionary, French <i>exp&eacute;rience</i>: experiment, trial, test; experience", "https://en.wiktionary.com/wiki/exp%C3%A9rience"),
                ("Indo-European Lexicon, per- 2e (Linguistics Research Center, University of Texas at Austin), which follows Pokorny: the list this family is drawn from", "https://lrc.la.utexas.edu/lex/master/1493"),
                ("Middle English Dictionary, <i>experiment</i> (n.): a test, a proof, a remedy, a feat", "https://quod.lib.umich.edu/m/middle-english-dictionary/dictionary/MED14948"),
                ("Etymonline: <i>experiment</i>, <i>experience</i>, <i>expert</i>, <i>peril</i>, <i>empirical</i>, <i>pirate</i> and <i>fear</i>, each with its history", "https://www.etymonline.com/search?q=experiment"),
                ("Noam Chomsky and Morris Halle, <i>The Sound Pattern of English</i> (Harper &amp; Row, 1968). On vowels shortening three syllables from the end, and lengthening before i and a vowel", "../credits.html"),
                ("Geoffrey Chaucer, the Wife of Bath&rsquo;s Prologue, which opens on <i>experience</i> against the authority of books", "https://www.etymonline.com/search?q=experience")],
    "mw_sources": [
        ("Merriam-Webster, <i>fear</i>", "https://www.merriam-webster.com/dictionary/fear")],
    "roads": PER_ROADS, "clusters": PER_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("one", "Two words that were one",
         ["English took two nouns from one Latin verb, <i>exper&imacr;r&imacr;</i>, to try (Wiktionary). The history below is the "
          "<a href=\"../definitions.html#def-diachronic\">diachronic</a> view:"],
         [("experiment", "the test you set up"), ("experience", "what trying leaves you with")], PER_TIME),
        ("break", "Short e, long e: the letter after the i",
         ["Say them slowly: ex-<b>per</b>-i-ment, ex-<b>pe</b>-ri-ence. The letters match up to the i, but the e is short in one and "
          "spells its name in the other. The letter that decides it is the one after the i. In <i>experience</i> the i stands before a vowel, the e of <i>-ence</i>, and makes the e long across the r. The notation draws that vault. In "
          "<i>experiment</i> the i stands before the m of <i>-ment</i>, and nothing reaches back. Where the syllables break, "
          "ex-per-i-ment and ex-pe-ri-ence, follows from the sound. It describes the difference; it does not cause it. This is "
          "the synchronic view: what English does now.",
          "Underneath are two patterns that Chomsky and Halle set out in <i>The Sound Pattern of English</i>. A stressed vowel with "
          "two syllables after it tends to be short: <i>divine</i> but <i>divinity</i>, <i>serene</i> but <i>serenity</i>, "
          "<i>nation</i> but <i>national</i>. That is <i>experiment</i>. But a vowel before one consonant, then an i, then another vowel is usually long, even with two syllables after it. <i>Canada</i> but <i>Canadian</i>, <i>comedy</i> but "
          "<i>comedian</i>, <i>colony</i> but <i>colonial</i>. That is <i>experience</i>, where the i stands before the e of "
          "<i>-ence</i>.",
          "They are tendencies, not laws. <i>Obesity</i> keeps the long e of <i>obese</i>, and <i>Italian</i> has a short a where "
          "<i>Canadian</i> has a long one. Teach the i before a vowel, which the vault shows, and let the family carry the rest.",
          "Expect speech to vary here, too. Before an r is where it varies most: Merriam-Webster gives ik-SPER-i-ment, also "
          "ik-SPIR-i-ment. A learner who says the second has the same parts and the same spelling; mark what the learner says."],
         [("experiment", "the i before the m of -ment: a short e"), ("experience", "the i before a vowel makes the e long")]),
        ("i", "A note on the i, for the curious",
         ["Both words have an i after <i>per</i>, and it is the same i. Latin <i>exper&imacr;r&imacr;</i> is a fourth-conjugation verb (Wiktionary), "
          "and its stem ends in &imacr;. <i>Exper&imacr;mentum</i> is built on that verb. <i>Experientia</i> is built on its present "
          "participle, <i>experi&emacr;ns</i> (Wiktionary). <i>Expert</i> shows the root without the i: it comes from the past form <i>expertus</i> (Lewis and Short). "
          "So the root is <i>per</i>, and the i belongs to the verb&rsquo;s stem.",
          "The i has no meaning of its own. It marks the class of the verb. Linguists call a vowel like this a theme vowel. It is not "
          "a connecting vowel, like the o of <i>photograph</i>, which joins two parts. In English its only job is in the sound. "
          "Before the e of <i>-ence</i> it makes the e of <i>pe</i> long. Before the m of <i>-ment</i> it does not.",
          "None of this is needed to teach the family. The word sums on this page write the stem as one part, <i>peri</i>, because "
          "every word in that cluster keeps the i. A learner who knows ex + peri + ment and ex + peri + ence can read, spell and "
          "connect them. The i is a deeper point, here for anyone who wants it."], []),
        ("stress", "The stress walks, and the spelling holds",
         ["Add a suffix and the stress moves. Every vowel it leaves goes weak, and a weak vowel it lands on comes back full. The "
          "letters hold still while the sounds change, and that is why the spelling is a better guide to the family than the sound.",
          "<i>Experiential</i> has a t where <i>experience</i> has a c: <i>-ence</i> and <i>-ential</i>, as in <i>essence</i> and "
          "<i>essential</i>, <i>confidence</i> and <i>confidential</i>. Latin <i>experientia</i> has a t (Wiktionary). English <i>experience</i> has a c, and <i>experiential</i> keeps the t. There the t spells sh before <i>-ial</i>, as it does in <i>notation</i>."],
         [], _swalk()),
        ("sounds", "One spelling, three sounds",
         ["In the words from Latin the root is always spelled <i>per</i> (Watkins 2011), and its e spells three sounds. <i>Per</i> is closed and "
          "short in <i>experiment</i> and <i>peril</i>, open and long in <i>experience</i>, and an r unit in <i>expert</i>, as in "
          "<i>her</i>. The words from Greek do the same with their i (Watkins 2011): open and long in <i>pirate</i>, closed and short in "
          "<i>empirical</i>. Which syllable is stressed decides which sound the letter spells."],
         [("experiment", "per: short"), ("experience", "pe: long"), ("expert", "per: an r unit"), ("peril", "per: short"),
          ("pirate", "pi: long"), ("empirical", "pir: short")]),
        ("speller", "For the speller",
         ["The root is spelled per. The vowel is weak in <i>experiment</i> and hard to hear. <i>Expert</i> and "
          "<i>peril</i> have the same root, and the e is clear in both.",
          "The ending of <i>experiment</i> is spelled with an i. The i is the stem&rsquo;s vowel, and the same i is in <i>experience</i>: "
          "ex + peri + ment, ex + peri + ence.",
          "The ending of <i>experience</i> is spelled -ience, with an e. The noun comes from Latin&rsquo;s present participle, <i>experi&emacr;ns</i>, with an e "
          "(Wiktionary), as <i>patience</i> goes with <i>patient</i>. Where the stress falls on it, the t returns: <i>experiential</i>."], []),
    ],
    "students": ["experiment", "experience", "expert", "peril", "pirate", "fear"],
    "s_lead": "These words come from one old word that meant <i>try</i>, or <i>take a risk</i>.",
    "s_pair": [("experiment", "You try something, to find out."), ("experience", "What you learn by living and trying.")],
    "s_paras": ["Say them slowly: ex-<b>per</b>-i-ment, ex-<b>pe</b>-ri-ence.",
                "In <b>per</b>, the r closes the syllable, so the e is short.",
                "In <b>pe</b>, the syllable is open, so the e spells its name.",
                "Both words have an <b>i</b> after per. You can read them without knowing why it is there.",
                "A <b>pirate</b> was someone who tried an attack. <b>Fear</b> is what you feel when danger is near. Same old word."],
    "uc": "the headings and notes were checked against Watkins 2011, <i>per-</i>3, on 30 November 2026, with the other sources "
          "named beside them. Next: check the vault from the i to the e in <i>experience</i> and <i>experiential</i> against <i>here</i> and <i>serious</i>.",
    "label": "Root family: *per-",
    "desc": "A word study of experiment and experience: the root *per-, to try or risk, and its family (expert, peril, pirate, empirical, fear), with why the e is short in one and long in the other, how the stress moves, and the history of the two words.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK, PER]


# ------------------------------------------------------------------ sign
# Made 20 November 2026: the classic word of structured word inquiry, why sign keeps a g it doesn't say. A base family,
# since the root under Latin signum is debated (the Indo-European Lexicon and Watkins: *sekw-, to follow; de Vaan: *sek-,
# to cut; a 2025 study in the Journal of Latin Linguistics argues for follow). Clustered by what the g does. The marks
# follow the 12 November ruling (site_codes.py): the g in a cone where it is silent, said and closing the syllable where
# a Latin ending follows.
SIGN_ROADS = [
    ("Latin <i>signum</i>", "an identifying mark, a sign", [("silent", "sign")]),
    ("Latin <i>signum</i>, with a prefix", "a mark, a sign", [("silent", "design, assign, resign"), ("said", "designate")]),
    ("Latin <i>signum</i>, with an ending", "a mark, a sign", [("said", "signal, signature, signify")]),
    ("Latin <i>sigillum</i>, through Anglo-French", "a little sign: a seal", [("seal", "seal")]),
]
SIGN_CLUSTERS = [
    {"key": "silent", "label": "sign, g silent", "spells": ["sign"], "head": "the g kept but not said",
     "road": "<i>sign</i> at the end of a word, or with an English ending after it",
     "note": "The g sits in its cone: not said, but kept, because <i>signal</i> and <i>signature</i> say it. With the g silent, the i "
             "spells its name, as it does in <i>find</i> and <i>child</i>. The g is not said before English endings: <i>signs</i>, "
             "<i>signing</i>, <i>designer</i>, <i>assignment</i>.",
     "groups": [
         [("sign", ["sign"], "a mark that tells you something; to write your name"), ("signs", ["sign", "-s"], "more than one sign"),
          ("signing", ["sign", "-ing"], "writing your name; talking with your hands")],
         [("design", ["de-", "sign"], "mark out: a plan or a pattern, or to make one"), ("designer", ["de-", "sign", "-er"], "someone who designs")],
         [("assign", ["as-", "sign"], "mark to someone: give out a job"), ("assignment", ["as-", "sign", "-ment"], "a job given out")],
         [("resign", ["re-", "sign"], "unseal, sign back: give up a job"), ("consign", ["con-", "sign"], "seal with: hand over to be kept or sent")],
     ]},
    {"key": "said", "label": "sign, g said", "spells": ["sign"], "head": "the g said",
     "road": "<i>sign</i> before <i>-al</i>, <i>-ature</i>, <i>-ify</i> and <i>-ate</i>: the g closes the syllable, sig, and the i is short",
     "note": "Here the g is heard: sig-nal, sig-na-ture, sig-ni-fy. These are the words that keep the g in <i>sign</i>. Take it out of "
             "<i>sign</i> and the family no longer looks like one.",
     "groups": [
         [("signal", ["sign", "-al"], "a sign that sends a message: a light, a sound, a wave")],
         [("signature", ["sign", "-ature"], "your name, written by you"), ("signatory", ["sign", "-atory"], "someone who signs an agreement")],
         [("signify", ["sign", "-i", "-fy"], "make a sign: show, mean"), ("significant", ["sign", "-i", "-fic", "-ant"], "that makes a sign: full of meaning, important"),
          ("significance", ["sign", "-i", "-fic", "-ance"], "meaning, importance")],
         [("designate", ["de-", "sign", "-ate"], "mark out: name or choose for a job"), ("designation", ["de-", "sign", "-at(e)", "-ion"], "a name or a title given")],
         [("resignation", ["re-", "sign", "-ation"], "a giving up of a job; a calm acceptance of what can&rsquo;t be changed")],
         [("signet", ["sign", "-et"], "a small seal, often on a ring"), ("insignia", ["in-", "sign", "-ia"], "badges and marks of rank")],
     ]},
    {"key": "seal", "label": "seal, sig", "spells": ["seal", "sig"], "head": "a little sign",
     "road": "Latin <i>sigillum</i>, a seal, a diminutive of <i>signum</i> (Merriam-Webster, <i>seal</i>)",
     "note": "<i>Seal</i> has no g: it came through Anglo-French <i>seal</i>, <i>sel</i> (Merriam-Webster). "
             "<i>Sigil</i> keeps the g, soft before the i.",
     "groups": [
         [("seal", ["seal"], "a little sign pressed into wax; to close tight")],
         [("sigil", None, "a seal or a sign said to have power, in old books and stories", "sig")],
     ]},
]
PARTS.update({
    "-s": "more than one (<i>signs</i>); what he, she or it does (<i>she signs</i>); belonging to, in <i>its</i>; or an old ending that makes adverbs, in <i>always</i>, <i>towards</i> and <i>perhaps</i>",
    "-ing": "happening now (<i>she is signing</i>); or the doing of it (<i>signing is fun</i>)",
    "-ory": "having to do with; or a person or place that does it",
    "-et": "small",
    "-ia": "a condition (<i>dyslexia</i>); or things of one kind (<i>insignia</i>)",
    "-fic": "that makes or causes",
    "-fy": "make",
    "-i": "a connecting vowel, joining a base to an ending that starts with a consonant",
})
ROOT_PARTS.update({
    "sign": "a mark: Latin <i>signum</i>, an identifying mark",
    "seal": "a little sign: Latin <i>sigillum</i>, through Anglo-French <i>seal</i>",
    "sig": "a little sign: Latin <i>sigillum</i>",
})
SIGN = {
    "slug": "sign", "root": "sign", "gloss": "a mark", "kind": "a base family",
    "h1_s": "sign means &lsquo;a mark&rsquo;",
    "lead": "Latin <i>signum</i> meant an identifying mark, a sign. Watkins 2011 traces it to <i>*sekw-</i>, to follow: a "
            "&lsquo;standard that one follows&rsquo;. The spelling of <i>sign</i> keeps a letter it does not sound: the g, heard in "
            "<i>signal</i> and <i>signature</i>. It is the usual first example of English spelling keeping a part the same when its sound changes.",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>sekw-</i>1, except where another source is named.",
    "drawn": ("sign", "sign, marked: the g in its cone"),
    "sources": [WSRC("sekw-1", ": Latin <i>signum</i>, identifying mark"),
                ("Merriam-Webster, <i>seal</i>: Anglo-French <i>seal</i>, <i>sel</i>, from Latin <i>sigillum</i>, a diminutive of <i>signum</i>", "https://www.merriam-webster.com/dictionary/SEAL"),
                ("Indo-European Lexicon, seku̯- (Linguistics Research Center, University of Texas at Austin), which follows Pokorny: Latin <i>signum</i> under to follow", "https://lrc.la.utexas.edu/lex/master/1673"),
                ("Michiel de Vaan, <i>Etymological Dictionary of Latin and the other Italic Languages</i> (Brill, 2008), p. 563, <i>signum</i>: from *sek-, to cut, with Oscan words for a statue and a Marrucinian word for cut meat", ""),
                ("&ldquo;On the etymology of Latin <i>signum</i> and its Sabellic counterparts,&rdquo; <i>Journal of Latin Linguistics</i> (2025): for to follow, against to cut", "https://www.degruyterbrill.com/document/doi/10.1515/joll-2025-2004/html"),
                ("Etymonline: <i>sign</i>, <i>signal</i>, <i>signature</i>, <i>design</i>, <i>seal</i> and the rest", "https://www.etymonline.com/search?q=sign"),
                ("Edward Carney, <i>A Survey of English Spelling</i> (Routledge, 1994): the g of <i>sign</i> as an inert letter, pp. 41, 47, 247", "../credits.html"),
                ("Noam Chomsky and Morris Halle, <i>The Sound Pattern of English</i> (Harper &amp; Row, 1968), on <i>sign</i> and <i>signify</i>, <i>malign</i> and <i>malignant</i>", "../credits.html"),
                ("Melvyn Ramsden&rsquo;s Real Spelling and Pete Bowers&rsquo;s structured word inquiry, where <i>sign</i> is the classic first matrix", "../credits.html"),
                ("Ferdinand de Saussure, <i>Course in General Linguistics</i> (1916): the sign, the signifier and the signified", "../credits.html")],
    "roads": SIGN_ROADS, "clusters": SIGN_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("g", "Why sign keeps its g",
         ["Say <i>sign</i> and you don&rsquo;t hear a g. Say <i>signal</i> and you do. The spelling keeps the g in both, so the "
          "family looks like a family: sign, signal, signature, design, designate. Carney calls a letter like this inert: silent in "
          "one word, said in another (1994: 41). The notation draws it in a cone of silence, joined to neither the i nor the n. So it sits in the same place in every word of the family.",
          "The g also changes the i. When the g is silent, the i spells its name, as in <i>find</i> and <i>child</i>. When the g is "
          "said, it closes the syllable, sig, and the i is short. Venezky calls this kind of trade, a long vowel where a consonant is silent, a compensatory alternation.",
          "Chomsky and Halle used <i>sign</i> and <i>signify</i>, <i>malign</i> and <i>malignant</i>, and <i>paradigm</i> and <i>paradigmatic</i>. Their point: English spelling writes the part, not the sound. Melvyn Ramsden and Pete Bowers made "
          "<i>sign</i> the first word a class takes apart in structured word inquiry. This page follows that tradition."],
         [("sign", "the g in its cone, and a long i"), ("signal", "the g said: sig | nal"), ("design", "de + sign"), ("designate", "des | ig | nate: the g said")]),
        ("root", "The root under signum: follow or cut",
         ["Scholars disagree about the root under Latin <i>signum</i>. Pokorny, the Indo-European Lexicon and Watkins 2011 "
          "put it with <i>*sekw-</i>, to follow: a sign as a standard one follows. Michiel de Vaan&rsquo;s Latin dictionary "
          "(2008, p. 563) puts it with <i>*sek-</i>, to cut: a sign as a mark cut into something. His evidence is in Latin&rsquo;s neighbours: Oscan words for a statue, something carved, and a Marrucinian word for cut meat. A study in the <i>Journal of Latin "
          "Linguistics</i> (2025) argues for follow again, on the sounds of related words in Oscan.",
          "The family on this page does not depend on the answer: every word in it is built on <i>sign</i>, a mark. For that "
          "reason this page treats sign as a base, not a root. If follow is right, <i>sign</i> shares a root with <i>sequence</i>, "
          "<i>second</i> and <i>pursue</i> (Watkins 2011, <i>sekw-</i>1)."], []),
        ("follow", "The root *sekw-: to follow",
         ["Watkins (2011) lists <i>sign</i>, <i>designate</i>, <i>insignia</i> and <i>resign</i> under *sekw-, to follow, from Latin <i>signum</i>, "
          "&ldquo;standard that one follows&rdquo;. The same entry gives the follow words. "
          "From Latin <i>sequ&imacr;</i>, to follow, come <i>sequel</i>, <i>sequence</i>, <i>consequent</i>, <i>subsequent</i>, <i>execute</i>, <i>sue</i>, <i>suit</i> and <i>pursue</i>. "
          "<i>Second</i> is the one that follows. <i>Social</i> and <i>society</i> are from Latin <i>socius</i>, a companion, first a follower.",
          "If Watkins is right, a sign is a mark you follow, and the family of <i>sign</i> is cousin to <i>sequence</i>, <i>second</i> and <i>society</i>. "
          "De Vaan&rsquo;s cut reading (above) would undo that. This page keeps sign as a base for that reason, and shows the root as Watkins gives it."],
         [("sequence", ""), ("second", ""), ("social", "")]),
        ("saussure", "Signifier and signified",
         ["Ferdinand de Saussure built modern linguistics on this word. A linguistic sign, he said, has two sides, joined like the two sides of a sheet of paper. One is the <i>signifier</i>, the sound pattern; the other is the <i>signified</i>, the idea. His French "
          "words were <i>signifiant</i> and <i>signifi&eacute;</i>, the present and past forms of <i>signifier</i>, to signify.",
          "The notation marks the signifier: the sounds and the letters that spell them. The parts and the seams are where the "
          "signified shows through: <i>design</i> is de + sign, to mark out, whatever the g is doing."], []),
    ],
    "students": ["sign", "signal", "signature", "design", "assign", "seal"],
    "s_lead": "These words come from <b>sign</b>. It means a mark.",
    "s_pair": [("sign", "The g is silent."), ("signal", "The g is heard.")],
    "s_paras": ["Say them: <b>sign</b>, <b>sig</b>-nal.",
                "In <b>signal</b> you hear the g. In <b>sign</b> you don&rsquo;t, but it is still there.",
                "It stays so the words look like one family: sign, signal, signature, design.",
                "When the g is silent, the i spells its name: s<b>i</b>gn, like f<b>i</b>nd.",
                "A <b>seal</b> was a little sign pressed into wax. It lost its g long ago."],
    "uc": "the headings and notes were checked against Watkins 2011, <i>sekw-</i>1, and Merriam-Webster on 30 November 2026. "
          "The root is debated (see The root under signum). Next: the marks of <i>significant</i> and <i>signatory</i>.",
    "label": "Base family: sign",
    "desc": "The base sign, a mark, and its family: why sign keeps a g that signal and signature say, with design, assign, resign, designate, signify, significant and seal.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK, PER, SIGN]


# ------------------------------------------------------------------ *(s)teg-: protect (24 November 2026)
# Dante asked for a family around protect, built for intermediate readers and spellers: every affix on tect, and what each
# does to the sound. The root and its other roads (thatch, deck, tile, toga, stegosaurus) are here on the teacher's page; the
# word study (studies.py) stays with tect. Sources: the Indo-European Lexicon, (s)teg- (after Pokorny), and Etymonline's entry
# for the root; Allen and Greenough §15 for g before t becoming c in Latin.
STEG_ROADS = [
    ("Latin <i>tegere</i>, <i>t&emacr;ctus</i>", "to cover; covered", [("tect", "tect")]),
    ("Latin <i>t&#x0113;gula</i>, <i>toga</i>", "a tile; a covering, the Roman robe", [("teg", "tile, toga")]),
    ("Greek <i>stegein</i>, <i>stegos</i>", "to cover; a roof", [("steg", "steg")]),
    ("Old English <i>&thorn;eccan</i>; Middle Dutch <i>dec</i>", "to cover; a roof, a covering", [("thatch", "thatch, deck")]),
]
STEG_CLUSTERS = [
    {"key": "tect", "label": "tect", "spells": ["tect"], "head": "covered",
     "road": "Latin <i>t&emacr;ctus</i>, covered, the past form of <i>tegere</i> (latindictionary.io). With <i>pro-</i>, covered in front; with <i>de-</i>, uncovered",
     "note": "Every word here keeps tect, and the stress stays on it. What changes is the sound around the t. It is said in "
             "<i>protect</i>, spells sh with the i of <i>-ion</i>, and before <i>-ed</i> it ends a syllable: pro-tec-ted.",
     "groups": [
         [("protect", ["pro-", "tect"], "cover in front: keep safe"), ("protects", ["pro-", "tect", "-s"], "keeps safe"),
          ("protected", ["pro-", "tect", "-ed"], "kept safe"), ("protecting", ["pro-", "tect", "-ing"], "keeping safe")],
         [("protection", ["pro-", "tect", "-ion"], "the act of keeping safe; what keeps you safe"),
          ("protective", ["pro-", "tect", "-ive"], "that protects, or wants to"),
          ("protector", ["pro-", "tect", "-or"], "one who protects; a thing that protects"),
          ("protectors", ["pro-", "tect", "-or", "-s"], "more than one protector")],
         [("protectively", ["pro-", "tect", "-ive", "-ly"], "in a way that protects"),
          ("protectiveness", ["pro-", "tect", "-ive", "-ness"], "the state of being protective")],
         [("unprotected", ["un-", "pro-", "tect", "-ed"], "not protected"),
          ("overprotective", ["over-", "pro-", "tect", "-ive"], "protective, too much")],
         [("detect", ["de-", "tect"], "take the cover off: find out"), ("detected", ["de-", "tect", "-ed"], "found out"),
          ("detection", ["de-", "tect", "-ion"], "the finding out"), ("detective", ["de-", "tect", "-ive"], "one whose job is finding out"),
          ("detector", ["de-", "tect", "-or"], "a thing that finds: a smoke detector"),
          ("undetected", ["un-", "de-", "tect", "-ed"], "not found out")],
     ]},
    {"key": "teg", "label": "tile, toga", "spells": ["til", "tog"], "head": "a covering",
     "road": "Latin <i>t&#x0113;gula</i>, a tile, a word English has had since Old English (OED); Latin <i>toga</i>, a covering",
     "note": "A tile covers a roof, and a toga covers a Roman. Neither shows tect, and neither is built with a prefix.",
     "groups": [[("tile", None, "a flat piece of baked clay, first for covering a roof", "til"),
                 ("toga", None, "the robe a Roman citizen wore", "tog")]]},
    {"key": "steg", "label": "steg", "spells": ["steg"], "head": "a roof",
     "road": "Greek <i>stegein</i>, to cover (Watkins 2011), and <i>stegos</i>, a roof (Etymonline, <i>*(s)teg-</i>): the root with its s",
     "groups": [[("stegosaurus", None, "roofed lizard: a dinosaur named for the plates along its back", "steg")]]},
    {"key": "thatch", "label": "thatch, deck", "spells": ["thatch", "deck"], "head": "a cover, a roof",
     "road": "Old English <i>&thorn;eccan</i>, to cover, and Middle Dutch <i>dec</i>, a roof, a covering. These Germanic words have k where Latin has g (Watkins 2011, table of sound correspondences)",
     "groups": [[("thatch", None, "a roof of straw or reeds", "thatch"), ("deck", None, "the floor that covers a ship; any flat platform", "deck")]]},
]
PARTS.update({
    "-ature": "the act, or what comes of it. It is one part where English has no -ate verb (<i>signature</i>)",
    "-atory": "one who does it, or to do with it. It is one part where English has no -ate verb (<i>signatory</i>)",
    "over-": "too much (<i>overprotective</i>); or above, across (<i>overhead</i>): Old English <i>ofer</i>",
})
ROOT_PARTS.update({
    "tect": "covered: Latin <i>t&emacr;ctus</i>, the past form of <i>tegere</i>, to cover",
    "til": "a roof tile: Latin <i>t&#x0113;gula</i>",
    "tog": "a covering: Latin <i>toga</i>",
    "steg": "a roof: Greek <i>stegos</i>",
    "thatch": "a cover, a roof: Old English <i>&thorn;eccan</i>, to cover",
    "deck": "a roof, a covering: Middle Dutch <i>dec</i>",
})
STEG = {
    "slug": "steg", "root": "*(s)teg-", "gloss": "to cover", "kind": "a root family: a word study",
    "h1_s": "*(s)teg- means &lsquo;to cover&rsquo;",
    "lead": "A Proto-Indo-European root meaning to cover. Latin has <i>tegere</i>, to cover (Watkins 2011), with the past form "
            "<i>t&emacr;ctus</i>, covered (latindictionary.io). English has <i>protect</i> and <i>detect</i> from it, and builds on them with "
            "many common affixes: <i>protection</i>, <i>protective</i>, <i>protector</i>, <i>unprotected</i>, <i>overprotective</i>, "
            "<i>detective</i>. The part stays tect throughout. The sounds around it change.",
    "watkins": "(s)teg-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>(s)teg-</i>, except where another source is named.",
    "drawn": ("protection", "protection, marked: pro + tect + ion, with the t and the i of -ion spelling sh"),
    "sources": [WSRC("(s)teg-"), ("Watkins 2011, Table of Indo-European Sound Correspondences", "../credits.html"),
                ("Indo-European Lexicon, (s)teg- 1, after Pokorny", "https://lrc.la.utexas.edu/lex/master/1879"),
                ("Etymonline, <i>*(s)teg-</i>", "https://www.etymonline.com/word/*(s)teg-"),
                ("Allen and Greenough&rsquo;s <i>New Latin Grammar</i>, &sect;15.10: g before t became c (Dickinson College Commentaries)", "https://dcc.dickinson.edu/grammar/latin/phonetic-changes"),
                ("Latin <i>teg&#x014D;, tegere, t&#x0113;x&#x012B;, t&#x0113;ctus</i>: cover, protect (latindictionary.io)", "https://www.latindictionary.io/entry/36930")],
    "roads": STEG_ROADS, "clusters": STEG_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("teg", "teg and tect: g becomes c before t",
         ["Latin&rsquo;s verb was <i>tegere</i>, to cover, with a g (Watkins 2011). Its past form was <i>t&emacr;ctus</i>, covered, with a c (latindictionary.io). Before the "
          "t of the past form, a g became c. The two sounds, g and /k/, are made in the same place; /k/ is g without the voice. "
          "Allen and Greenough give the rule: g before t became c (&sect;15.10).",
          "The same change is in other families on this site. Latin <i>legere</i>, to gather, has the past form <i>lectus</i> "
          "(<i>Oxford Latin Dictionary</i>): <i>legend</i> beside <i>collect</i>. Latin <i>regere</i>, to rule or guide, has <i>rectus</i> "
          "(Watkins 2011, <i>reg-</i>1): <i>regent</i> beside <i>direct</i>. English borrowed the past forms, so the words built on them spell tect, lect and rect."],
         [("protect", "pro + tect: covered in front"), ("detect", "de + tect: the cover taken off"), ("collect", "col + lect: the same change in *leg-")]),
        ("sound", "One part, and the sounds around it",
         ["The spelling of tect never changes in this family. Three sounds next to it do.",
          "In <i>protect</i> the t is said. In <i>protection</i> it joins the i of <i>-ion</i>, and ti "
          "spells sh. The spelling keeps the t, so <i>protection</i> still shows <i>protect</i>.",
          "The ending -ed spells /t/ in <i>jumped</i> and /d/ in <i>played</i>. When the word ends in /t/ or /d/, -ed is a syllable of its own: "
          "pro-tec-ted, de-tec-ted.",
          "English words don&rsquo;t end in v, so -ive has an e that isn&rsquo;t said and doesn&rsquo;t make "
          "the i long. The e stays before <i>-ly</i> and <i>-ness</i>, which start with a consonant: <i>protectively</i>, "
          "<i>protectiveness</i>."],
         [("protect", "the t said"), ("protection", "ti spells sh"), ("protected", "-ed, a syllable of its own"), ("protective", "the e of -ive, silent")]),
        ("beat", "The beat stays on tect",
         ["Say them: pro-TECT, pro-TEC-tion, pro-TEC-tive, pro-TEC-tor, un-pro-TEC-ted, o-ver-pro-TEC-tive. The main stress "
          "doesn&rsquo;t move. Endings like <i>-ion</i> and <i>-ive</i> put the stress on the syllable just before them, and "
          "in this family that syllable is already tect.",
          "Compare <i>experiment</i> and <i>experimental</i> on the <a href=\"per.html\">*per- page</a>, where the beat moves and "
          "the vowels change. Here the vowels hold, so the family is a good first one for affixes. Learners can add part after "
          "part and hear the base stay put.",
          "The o of <i>pro-</i> is weak in all of them, close to the a of <i>about</i>. To hear it, say a word where "
          "<i>pro-</i> has the stress: <i>prologue</i>, <i>program</i>."], []),
        ("speller", "For the speller",
         ["<i>Protection</i> is spelled with a t because the t belongs to tect: tect + ion. The same is true of <i>act</i>, <i>action</i> and "
          "<i>collect</i>, <i>collection</i>.",
          "<i>Protector</i> and <i>detector</i> end in <i>-or</i>, as <i>actor</i>, <i>collector</i> and <i>conductor</i> do. "
          "It sounds like -er. All four have a base that ends in ct.",
          "<i>Overprotective</i> and <i>unprotected</i> are each written as one word: a prefix joins the base with no "
          "hyphen and no change to either part."], []),
    ],
    "students": ["protect", "protection", "protective", "protector", "unprotected", "detect"],
    "s_lead": "These words are built on <b>tect</b>. It means <i>covered</i>.",
    "s_pair": [("protect", "Cover in front: keep safe."), ("detect", "Take the cover off: find out.")],
    "s_paras": ["Say them: pro-<b>tect</b>, pro-<b>tec</b>-tion, pro-<b>tec</b>-tive.",
                "The beat stays on <b>tect</b> every time.",
                "In <b>protection</b>, the t and the i spell /sh/. The t stays in the spelling.",
                "<b>protect</b> ends in /t/, so <b>-ed</b> is a syllable of its own: pro-tec-ted.",
                "A <b>detective</b> takes the cover off: finds out what was covered up."],
    "uc": "the headings and notes were checked against Watkins 2011, <i>(s)teg-</i>, on 30 November 2026, with the other sources "
          "named beside them. Next: <i>integument</i>, and more words with <i>de-</i>.",
    "label": "Root family: *(s)teg-",
    "desc": "A word study of protect: the root *(s)teg-, to cover, and the family built on tect (protection, protective, protector, unprotected, overprotective, detect, detective), with what each affix does to the sound.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK, PER, SIGN, STEG]


# ------------------------------------------------------------------ form (25 November 2026)
# Dante asked for form: a family, a matrix and a word study for learners, with -ation and a Ukrainian cognate. -ation is
# written whole where English has no -ate verb (his option 2, 25 November 2026): in + form + ation, but educat(e) + ion.
# Sources: Etymonline (form, perform), Dictionary.com (inform, former), Wiktionary via kaikki.org (informate),
# affixes.org (-ation), Wiktionary (інформація).
import cognate
FORM_ROADS = [("Latin <i>forma</i>, through Old French <i>forme</i>", "form, shape, appearance", [("form", "form")])]
FORM_CLUSTERS = [
    {"key": "form", "label": "form", "spells": ["form"], "head": "a shape",
     "road": "Latin <i>forma</i>, form, shape, through Old French <i>forme</i> (Etymonline, <i>form</i>). De Vaan (2008, p. 233) calls its origin uncertain: perhaps from an older <i>*morma</i>, perhaps borrowed, like Greek <i>morph&emacr;</i>, from a third language. The verb <i>inform</i> is from Latin <i>inf&omacr;rm&amacr;re</i>, to shape, through Old French <i>enformer</i> (Dictionary.com, <i>inform</i>)",
     "note": "The part is form every time. Before -al, -ation and -ity, the beat moves off it (FOR-mal, for-MA-tion, for-MAL-i-ty), "
             "and its or goes weak, but the spelling holds.",
     "groups": [
         [("form", ["form"], "a shape; to give something its shape"), ("forms", ["form", "-s"], "more than one form; gives shape"),
          ("formed", ["form", "-ed"], "shaped"), ("forming", ["form", "-ing"], "shaping")],
         [("formal", ["form", "-al"], "keeping to the set form: proper, official"), ("formally", ["form", "-al", "-ly"], "in a formal way"),
          ("informal", ["in-", "form", "-al"], "not formal: relaxed"), ("formality", ["form", "-al", "-ity"], "a formal step; being formal")],
         [("formation", ["form", "-ation"], "the shaping of something; a shape made"), ("formative", ["form", "-ative"], "that shapes: a formative year")],
         [("inform", ["in-", "form"], "give shape to what someone knows: tell"), ("information", ["in-", "form", "-ation"], "what informs you: facts, knowledge"),
          ("informative", ["in-", "form", "-ative"], "full of information"), ("informant", ["in-", "form", "-ant"], "someone who gives information"),
          ("informer", ["in-", "form", "-er"], "someone who informs, often against others"), ("uninformed", ["un-", "in-", "form", "-ed"], "not informed")],
         [("misinform", ["mis-", "in-", "form"], "inform wrongly"), ("misinformation", ["mis-", "in-", "form", "-ation"], "wrong information"),
          ("disinformation", ["dis-", "in-", "form", "-ation"], "wrong information spread on purpose")],
         [("reform", ["re-", "form"], "shape again: change for the better"), ("reformer", ["re-", "form", "-er"], "someone who works for reform"),
          ("reformation", ["re-", "form", "-ation"], "a reforming; a great change")],
         [("transform", ["trans-", "form"], "change across: change the form completely"), ("transformation", ["trans-", "form", "-ation"], "a complete change"),
          ("transformer", ["trans-", "form", "-er"], "a thing that transforms, such as electric power")],
         [("conform", ["con-", "form"], "take the same form as the rest"), ("conformity", ["con-", "form", "-ity"], "the state of being the same as the rest"),
          ("deform", ["de-", "form"], "put out of shape"), ("deformity", ["de-", "form", "-ity"], "a shape that is out of the usual")],
         [("uniform", ["uni-", "form"], "one form: the same for everyone"), ("uniformity", ["uni-", "form", "-ity"], "the state of being all the same"),
          ("platform", ["plat", "form"], "a flat form: a raised, level floor")],
     ]},
]
PARTS.update({
    "in-": "into, in (<i>inform</i>, <i>induce</i>); or not (<i>informal</i>): two Latin prefixes, both spelled <i>in-</i>",
    "uni-": "one: Latin <i>&umacr;nus</i>",
    "-ative": "that does it, that tends to: written whole where English has no -ate verb (<i>informative</i>)",
})
ROOT_PARTS.update({
    "form": "form, shape: Latin <i>forma</i>, possibly from Greek <i>morph&emacr;</i> through Etruscan",
})
FORM = {
    "slug": "form", "root": "form", "gloss": "a shape", "kind": "a base family: a word study",
    "h1_s": "form means &lsquo;a shape&rsquo;",
    "lead": "Latin <i>forma</i> meant form, shape, appearance. Watkins 1985 gives it as possibly borrowed from Greek "
            "<i>morph&emacr;</i> through Etruscan. English took it through Old French (Etymonline). Latin also had "
            "<i>inf&omacr;rm&amacr;re</i>, to give shape to, used for shaping a mind: to train, to tell (Dictionary.com). So "
            "<i>inform</i> and <i>information</i> are form words, as <i>uniform</i> and <i>transform</i> are.",
    "cite": "Forms and meanings in the headings: Watkins 1985, <i>merph-</i>, except where another source is named.",
    "drawn": ("information", "information, marked: in + form + ation, with the i of -ion making the a long"),
    "sources": [WSRC("merph-", ": Latin <i>forma</i>, possibly from Greek <i>morph&emacr;</i> via Etruscan"),
                ("Etymonline, <i>form</i>", "https://www.etymonline.com/word/form"),
                ("Dictionary.com, <i>inform</i>", "https://www.dictionary.com/browse/inform"),
                ("Etymonline, <i>perform</i>", "https://www.etymonline.com/word/perform"),
                ("Dictionary.com, <i>former</i>", "https://www.dictionary.com/browse/former"),
                ("<i>informate</i> (kaikki.org)", "https://kaikki.org/dictionary/English/meaning/i/in/informate.html"),
                ("affixes.org, <i>-ation</i>", "https://www.affixes.org/-ation.html"),
                ("Wiktionary, <i>&#1110;&#1085;&#1092;&#1086;&#1088;&#1084;&#1072;&#1094;&#1110;&#1103;</i>", "https://kaweah.freedombox.rocks/kiwix/wiktionary_en_all_maxi_2023-04/%D1%96%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D1%96%D1%8F")],
    "roads": FORM_ROADS, "clusters": FORM_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("ation", "-ation as one part",
         ["<i>Education</i> is <i>educate</i> + <i>-ion</i>: English has the verb <i>educate</i>, so the sum shows it, with the e "
          "of -ate dropped. <i>Information</i> has no <i>informate</i> inside it. English has the verb <i>inform</i>, which came "
          "through Old French (Dictionary.com), and no verb <i>informate</i> in common use.",
          "So the site writes -ation whole where English has no -ate verb: in + form + ation, form + ation, trans + form + ation. "
          "English treats it as one suffix too: it builds <i>flirtation</i> and <i>starvation</i> on verbs that have no -ate "
          "form at all (affixes.org).",
          "We read -ation as three Latin pieces: the a of verbs like <i>inf&omacr;rm&amacr;re</i>, a t, and the noun ending. "
          "This reading is ours. <i>Informate</i> does exist as a rare word: Kaikki gives it as coined by Shoshana Zuboff in 1988, "
          "from <i>information</i> on the model of <i>automate</i>."],
         [("education", "educat(e) + ion: educate is a verb"), ("information", "in + form + ation: no informate"), ("formation", "form + ation")]),
        ("in", "Two prefixes spelled in-",
         ["<i>Inform</i> and <i>informal</i> start with the same letters and different prefixes. In <i>inform</i>, in- means "
          "in, into: to put a shape into a mind. In <i>informal</i>, in- means not: not formal. Latin had both (Watkins 2011, "
          "<i>en</i> and <i>ne</i>), and English spells both in-. The word&rsquo;s meaning tells you which one you have."],
         [("inform", "in + form: in, into"), ("informal", "in + form + al: not")]),
        ("cognate", "A cognate: information in Ukrainian",
         ["Ukrainian has the same word: <i lang=\"uk\">&#1110;&#1085;&#1092;&#1086;&#1088;&#1084;&#1072;&#1094;&#1110;&#1103;</i> "
          "(informatsiia). Both come from Latin <i>inf&omacr;rm&amacr;ti&omacr;</i> (Wiktionary). Laid side by side, the parts line up in "
          "the same order: in and &#1110;&#1085;, form and &#1092;&#1086;&#1088;&#1084;, ation and &#1072;&#1094;&#1110;.",
          "Two things differ. The t of -tion spells /sh/ in English, and the matching Ukrainian letter, &#1094;, spells /ts/. "
          "And Ukrainian ends with &#1103;, an ending that changes with the word&rsquo;s job in a sentence; English has none. "
          "Both languages stress the same syllable: in-for-MA-tion, &#1110;&#1085;-&#1092;&#1086;&#1088;-&#1052;&#1040;-&#1094;&#1110;-&#1103;.",
          "The two words are separate borrowings of one word, not words inherited side by side. This page uses cognate in "
          "the plain sense: words in two languages with one origin."], [], cognate.block()),
        ("lookalikes", "Look-alikes that aren&rsquo;t form",
         ["<i>Perform</i> looks like per + form and isn&rsquo;t. It is Old French <i>parfornir</i>, to carry out (par + fornir, the "
          "source of <i>furnish</i>), reshaped in Anglo-French under the influence of <i>forme</i> (Etymonline).",
          "The adjective <i>former</i>, earlier, is Old English <i>forma</i>, first, with -er (Dictionary.com). The noun "
          "<i>former</i>, one who forms, is form + er and belongs to the family. The two share a spelling and are different words."],
         [("perform", "par + fornir, reshaped"), ("former", "forma, first + er")]),
    ],
    "students": ["form", "inform", "information", "formal", "informal", "transform", "uniform"],
    "s_lead": "These words are built on <b>form</b>. It means <i>a shape</i>.",
    "s_pair": [("inform", "Put a shape into: tell."), ("information", "What informs you: facts.")],
    "s_paras": ["<b>in + form</b> means put a shape in. <b>in + form + al</b> means not formal.",
                "<b>information</b> is in + form + ation. There is no <i>informate</i> inside it.",
                "Say them: FORM, FOR-mal, for-MA-tion. The beat moves; the part stays <b>form</b>.",
                "Ukrainian has the same word: &#1110;&#1085;&#1092;&#1086;&#1088;&#1084;&#1072;&#1094;&#1110;&#1103;."],
    "uc": "the family follows Etymonline and Dictionary.com, read on 25 November 2026, and Watkins 1985, <i>merph-</i>, checked on 30 November 2026. Next: <i>formula</i> and "
          "<i>format</i>, and <i>-form</i> as a suffix (<i>cuneiform</i>).",
    "label": "Base family: form",
    "desc": "A word study of form, a shape: inform, information, formal, informal, transform, uniform and the rest, with -ation written whole where English has no -ate verb, and information beside Ukrainian.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK, PER, SIGN, STEG, FORM]


# ------------------------------------------------------------------ *aug-: author (28 November 2026)
# Dante asked for a family around author (authority, authorship and the rest), with its root. Sources: Etymonline
# (author: Latin auctor, "one who causes to grow", from augere, PIE *aug- (1) "to increase"; the th spelling from the
# early 1400s, on a Medieval Latin model that wrongly took the word for Greek), the Indo-European Lexicon (*aug-:
# author, authority, authorize, auction, augment, eke, wax, waist, nickname), and Upward and Davidson (2011): the h
# first appears in the 1500s (aucthor), and not until 1617 is it recorded as said (p. 160); a spelling pronunciation,
# as in anthem, theatre and throne (p. 192).
AUG_ROADS = [("Latin <i>aug&emacr;re</i>", "to increase", [("author", "author"), ("aug", "aug, auct")]),
             ("Old English <i>&emacr;acan</i>, <i>&emacr;aca</i> and <i>weaxan</i>", "to increase; an addition; to grow", [("eke", "eke, wax")])]
AUG_CLUSTERS = [
    {"key": "author", "label": "author", "spells": ["author"], "head": "one who makes something grow: a maker, a writer",
     "road": "Latin <i>auctor</i>, from <i>auge&omacr;</i>, to increase, to originate, through Old French <i>autor</i> (Wiktionary, <i>author</i>). The h is not in the Latin",
     "note": "The part is author every time. Before -ity the beat moves onto its second syllable (au-THOR-i-ty), and the au goes weak, but the spelling holds.",
     "groups": [
         [("author", ["author"], "someone who makes something; a writer"), ("authors", ["author", "-s"], "more than one author"),
          ("authored", ["author", "-ed"], "wrote"), ("coauthor", ["co-", "author"], "an author who writes with another")],
         [("authorship", ["author", "-ship"], "the fact of being the author: who wrote it")],
         [("authority", ["author", "-ity"], "the right to decide; someone whose word can be trusted"),
          ("authorities", ["author", "-ity>i", "-es"], "the people in charge")],
         [("authorize", ["author", "-ize"], "give the right to: allow officially"), ("authorized", ["author", "-iz(e)", "-ed"], "allowed officially"),
          ("unauthorized", ["un-", "author", "-iz(e)", "-ed"], "not allowed officially"),
          ("authorization", ["author", "-iz(e)", "-ation"], "official permission")],
     ]},
    {"key": "aug", "label": "aug, auct", "spells": ["aug", "auct"], "head": "increase",
     "road": "Latin <i>aug&emacr;re</i>, to increase, and its past form <i>auctus</i> (latindictionary.io)",
     "note": "The verb has g and the past form has c: <i>aug&emacr;re</i>, <i>auctus</i>. The same change is in <a href=\"steg.html\">*(s)teg-</a>.",
     "groups": [
         [("augment", ["aug", "-ment"], "make bigger; add to"), ("augmentation", ["aug", "-ment", "-ation"], "an increase")],
         [("auction", ["auct", "-ion"], "a sale where the price grows with each bid")],
     ]},
    {"key": "eke", "label": "eke, wax", "spells": ["eke", "wax"], "head": "grow, add to",
     "road": "Old English <i>&emacr;acan</i>, to increase, and <i>weaxan</i>, to grow. These came through Germanic, not through Latin",
     "note": "This <i>wax</i> is the one the moon does when it grows. The wax of a candle is a different word."
             " Merriam-Webster says <i>waist</i> is probably akin to Old English <i>weaxan</i>, to grow, and puts it no more strongly.",
     "groups": [
         [("eke", ["eke"], "add to, a little at a time: eke out"), ("wax", ["wax"], "grow, as the moon waxes")],
         [("waist", [], "the middle of the body"),
          ("nickname", [], "an added name: a form of <i>eke-name</i> (OED), from Old English <i>&emacr;aca</i>, an addition (Watkins 2011)")],
     ]},
]
for _k, _v in {"co-": "together, with: Latin <i>co-</i>, a form of <i>com-</i>",
               "-ship": "the state or role of being: Old English <i>-scipe</i>"}.items():
    PARTS.setdefault(_k, _v)
ROOT_PARTS.update({
    "author": "one who originates: Latin <i>auctor</i>, from <i>auge&omacr;</i>",
    "aug": "increase: Latin <i>aug&emacr;re</i>",
    "auct": "increased: Latin <i>auctus</i>, the past form of <i>aug&emacr;re</i>",
    "eke": "add to, increase: Old English <i>&emacr;acan</i>",
    "wax": "grow: Old English <i>weaxan</i>",
})
AUG = {
    "slug": "aug", "root": "*aug-", "gloss": "to increase", "kind": "a root family",
    "h1_s": "*aug- means &lsquo;to increase&rsquo;",
    "lead": "A Proto-Indo-European root meaning to increase. Latin has <i>aug&emacr;re</i>, to increase (Watkins 2011). Latin "
            "<i>auctor</i>, from that verb, came into English through Old French <i>autor</i> (Wiktionary, <i>author</i>), and "
            "English later added an h. Old English had <i>&emacr;acan</i>, to increase, and <i>weaxan</i>, to grow, the sources of "
            "<i>eke</i> and <i>wax</i> (Watkins 2011).",
    "watkins": "aug-1",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>aug-</i>, except where another source is named.",
    "drawn": ("authority", "authority, marked: author + ity, with the beat on thor and the au weak"),
    "sources": [WSRC("aug-1"),
                ("Wiktionary, <i>author</i>: Old French <i>autor</i>, from Latin <i>auctor</i>, from <i>auge&omacr;</i>; the h unetymological", "https://en.wiktionary.org/wiki/author"),
                ("latindictionary.io, <i>auge&omacr;, aug&emacr;re, aux&imacr;, auctus</i>", "https://www.latindictionary.io/entry/5578"),
                ("Etymonline, <i>author</i>", "https://www.etymonline.com/word/author"),
                ("Indo-European Lexicon, *aug-, after Pokorny", "https://lrc.la.utexas.edu/lex/master/0139"),
                ("Christopher Upward and George Davidson, <i>The History of English Spelling</i> (2011), pp. 160 and 192", "https://onlinelibrary.wiley.com/doi/book/10.1002/9781444342994")],
    "mw_sources": [
        ("Merriam-Webster, <i>waist</i>", "https://www.merriam-webster.com/dictionary/waist")],
    "roads": AUG_ROADS, "clusters": AUG_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("th", "The h in author",
         ["Latin wrote <i>auctor</i>, and French <i>autor</i>, with no h. English had <i>autour</i> and <i>autorite</i>. The h "
          "first appears in the 1500s, in forms such as <i>aucthor</i> (Upward and Davidson, p. 160). Writers copied a Medieval "
          "Latin spelling that wrongly took the word for Greek, mixing it up with <i>authentic</i> (Etymonline).",
          "For a while the h was only written. The first sign that anyone said it as th comes in 1617 (Upward and Davidson, "
          "p. 160). Today the h is said: the spelling changed the sound. <i>Anthem</i>, <i>theatre</i> and <i>throne</i> did "
          "the same (p. 192)."],
         [("author", "an h added later"), ("authority", "the same h")]),
        ("beat", "The beat moves in authority",
         ["Say them: AU-thor, AU-thor-ship, au-THOR-i-ty, AU-thor-ize. Most endings leave the beat on au. <i>-ity</i> puts it "
          "on the syllable just before it, so in <i>authority</i> it moves to thor, and the au goes weak.",
          "The spelling doesn&rsquo;t change: author is in every word. <i>Formality</i> on the <a href=\"form.html\">form page</a> "
          "does the same."],
         [("author", "AU-thor"), ("authority", "au-THOR-i-ty")]),
        ("grow", "An author makes something grow",
         ["Etymonline glosses <i>auctor</i> as one who causes to grow. A Latin <i>auctor</i> could be a founder, a maker or a "
          "leader, as well as a writer. Watkins 2011 lists <i>auction</i> under <i>aug&emacr;re</i>: at an auction the price "
          "increases with each bid.",
          "<i>Nickname</i> comes from the same root through Old English. Watkins 2011 gives Old English <i>&emacr;aca</i>, an addition. "
          "Middle English had <i>ekename</i>, an added name. <i>An ekename</i> was heard as <i>a nekename</i>, and the n moved (Indo-European "
          "Lexicon)."],
         [("auction", "auct + ion: an increase"), ("eke", "add to")]),
    ],
    "students": ["author", "authority", "authorize", "coauthor", "augment", "auction"],
    "s_lead": "These words are built on <b>author</b>. An author makes something grow.",
    "s_pair": [("author", "Someone who makes something: a writer."), ("authority", "The right to decide.")],
    "s_paras": ["Say them: AU-thor, au-THOR-i-ty. The beat moves; the part stays <b>author</b>.",
                "<b>co + author</b>: an author who writes with another.",
                "Long ago, <b>author</b> had no h. Writers added it later.",
                "An <b>auction</b> grows: the price goes up with each bid."],
    "uc": "the family follows Etymonline (<i>author</i>), the Indo-European Lexicon (*aug-) and Upward and Davidson, read on 28 "
          "November 2026. The headings were checked against Watkins 2011, <i>aug-</i>, on 30 November 2026. Next: <i>augur</i> and <i>inaugurate</i>, whose link to the root is less certain, and <i>auxiliary</i>.",
    "label": "Root family: *aug-",
    "desc": "A family of author: the root *aug-, to increase, and author, authority, authorship, authorize, coauthor, augment and auction, with the h that came into author in the 1500s and the beat that moves in authority.",
}


# ------------------------------------------------------------------ *skribh-: scribe and script (28 November 2026)
# Dante asked for the scribe and scribble family, a matrix for scribe that includes scribble, and its root. Sources:
# Etymonline (script: Latin scribere, PIE *skribh- "to cut, separate, sift"; "the original notion is of carving marks
# in stone, wood, etc."), the Indo-European Lexicon, (s)ker- 4, which files the family under *sker-, to cut;
# Merriam-Webster (scribble: Middle English scriblen, Medieval Latin scribillare, from scribere; 15th century), and
# Allen and Greenough, section 15.6: scriptus for scribtus, b unvoiced to p before t. scribble's sum is scrib(e)+b + le:
# the e of scribe drops and the b doubles before -le, so the matrix for scribe holds it.
SKRIBH_ROADS = [("Latin <i>scr&imacr;bere</i>", "to scratch, to incise, to write", [("scribe", "scribe")]),
                ("its past form <i>scr&imacr;ptus</i>", "written", [("script", "script")]),
                ("Old English <i>scr&imacr;fan</i>, from Latin <i>scr&imacr;bere</i>", "to set down a penance", [("shrive", "shrive")])]
SKRIBH_CLUSTERS = [
    {"key": "scribe", "label": "scribe", "spells": ["scribe"], "head": "write",
     "road": "Latin <i>scr&imacr;bere</i>, to scratch, to incise, to write. <i>Scribble</i> is from Medieval Latin <i>scr&imacr;bill&amacr;re</i> (Merriam-Webster, <i>scribble</i>)",
     "note": "The verbs keep scribe, with a long i and a silent e. Read against scribe, <i>scribble</i> shows two changes: the e is gone "
             "and the b is doubled, which keeps the i short. The matrix shows the parts; the joins are the lesson to work out.",
     "groups": [
         [("scribe", ["scribe"], "someone who writes things out by hand; to mark a line by scratching"), ("scribes", ["scribe", "-s"], "more than one scribe"),
          ("scribal", ["scrib(e)", "-al"], "having to do with scribes or copying by hand")],
         [("scribble", ["scrib(e)+b", "-le"], "write or draw quickly, in messy marks"),
          ("scribbler", ["scrib(e)+b", "-l(e)", "-er"], "someone who scribbles; in parts of Canada, a notebook (DCHP-2)")],
         [("describe", ["de-", "scribe"], "write down: tell what something is like"), ("described", ["de-", "scrib(e)", "-ed"], "told what it was like"),
          ("describing", ["de-", "scrib(e)", "-ing"], "telling what it is like"), ("describable", ["de-", "scrib(e)", "-able"], "able to be described"),
          ("indescribable", ["in-", "de-", "scrib(e)", "-able"], "too great or too strange to describe")],
         [("prescribe", ["pre-", "scribe"], "write before: set down what to do, as a doctor does"),
          ("proscribe", ["pro-", "scribe"], "write in public as forbidden: ban")],
         [("subscribe", ["sub-", "scribe"], "write under: sign up"), ("subscriber", ["sub-", "scrib(e)", "-er"], "someone who signs up")],
         [("inscribe", ["in-", "scribe"], "write in: cut words into stone or metal"), ("inscribed", ["in-", "scrib(e)", "-ed"], "cut in as words")],
         [("transcribe", ["tran-", "scribe"], "write across: copy out from one form into another"),
          ("transcriber", ["tran-", "scrib(e)", "-er"], "someone who transcribes"),
          ("circumscribe", ["circum-", "scribe"], "draw a line around: set limits to")],
     ]},
    {"key": "script", "label": "script", "spells": ["script"], "head": "written",
     "road": "Latin <i>scr&imacr;ptus</i>, written, the past form of <i>scr&imacr;bere</i> (Allen and Greenough, &sect;15.6)",
     "note": "The verb has b and the past form has p (Allen and Greenough, &sect;15.6). So the verbs have scribe and the nouns script: "
             "<i>describe</i>, <i>description</i>. In script the i is short: two consonants close it.",
     "groups": [
         [("script", ["script"], "writing; the words of a play"), ("scripts", ["script", "-s"], "more than one script"),
          ("scripted", ["script", "-ed"], "planned word for word"), ("unscripted", ["un-", "script", "-ed"], "not planned: made up on the spot")],
         [("scripture", ["script", "-ure"], "a holy writing")],
         [("description", ["de-", "script", "-ion"], "words that describe"), ("descriptive", ["de-", "script", "-ive"], "that describes")],
         [("prescription", ["pre-", "script", "-ion"], "a doctor&rsquo;s written order"), ("prescriptive", ["pre-", "script", "-ive"], "that sets down what to do")],
         [("subscription", ["sub-", "script", "-ion"], "a signing up"), ("subscript", ["sub-", "script"], "a small letter or number written low, as the 2 of H&#8322;O"),
          ("superscript", ["super-", "script"], "a small letter or number written high, as the 2 of x&sup2;")],
         [("inscription", ["in-", "script", "-ion"], "words cut into stone or metal")],
         [("transcript", ["tran-", "script"], "a written copy"), ("transcription", ["tran-", "script", "-ion"], "the act of copying out; a written copy")],
         [("conscript", ["con-", "script"], "someone written onto the list for the army"), ("conscription", ["con-", "script", "-ion"], "the writing of people onto that list")],
         [("manuscript", ["manu", "script"], "written by hand"), ("postscript", ["post-", "script"], "written after: the PS of a letter"),
          ("nondescript", ["non-", "de-", "script"], "hard to describe: plain")],
     ]},
    {"key": "shrive", "label": "shrive", "spells": ["shrive"], "head": "set down a penance",
     "road": "Old English <i>scr&imacr;fan</i>, to set down a penance, from Latin <i>scr&imacr;bere</i> (Etymonline, <i>script</i>)",
     "note": "Watkins 2011 lists <i>shrive</i> under <i>scr&imacr;bere</i>. The word is rare now.",
     "groups": [
         [("shrive", [], "hear someone&rsquo;s confession and set a penance: an old word", "")],
     ]},
]
for _k, _v in {"pre-": "before: Latin <i>prae</i>", "circum-": "around: from Latin <i>circus</i>, a ring", "post-": "after, behind: Latin <i>post</i>",
               "tran-": "across: Latin <i>trans</i>, its s dropped before the s of <i>scribe</i> and <i>script</i>",
               "super-": "above, over: Latin <i>super</i>",
               "non-": "not: Latin <i>n&omacr;n</i>", "-le": "a verb ending, as in <i>scribble</i>"}.items():
    PARTS.setdefault(_k, _v)
ROOT_PARTS.update({
    "scribe": "write: Latin <i>scrībere</i>",
    "script": "written: Latin <i>scrīptus</i>",
    "manu": "by hand: Latin <i>manus</i>, a hand",
})
SKRIBH = {
    "slug": "skribh", "root": "*skribh-", "gloss": "to cut, to separate, to sift", "kind": "a root family",
    "h1_s": "*skribh- means &lsquo;to cut&rsquo;",
    "lead": "A Proto-Indo-European root meaning to cut, separate, sift. Watkins 2011 gives it as an extension of <i>*sker-</i>, to cut. "
            "Latin <i>scr&imacr;bere</i> meant to scratch, to incise, to write (Watkins 2011). De Vaan (2008, p. 546) gives its oldest sense as to carve, and a Latvian relative, <i>skr&imacr;p&amacr;t</i>, to scratch, to scribble, to write down. In English the verbs keep scribe, and the nouns take script, from the past form <i>scr&imacr;ptus</i>. "
            "<i>Scribble</i> came from Medieval Latin <i>scr&imacr;bill&amacr;re</i> (Merriam-Webster). Etymonline: &ldquo;the original notion is of carving "
            "marks in stone, wood, etc.&rdquo;",
    "watkins": "skr&imacr;bh-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>skr&imacr;bh-</i>, except where another source is named.",
    "drawn": ("description", "description, marked: de + script + ion, with the t and the i of -ion spelling sh"),
    "sources": [WSRC("skr&imacr;bh-", ": an extension of <i>sker-</i>1"),
                ("Etymonline, <i>script</i>", "https://www.etymonline.com/word/script"),
                ("Indo-European Lexicon, (s)ker- 4, after Pokorny", "https://lrc.la.utexas.edu/lex/master/1742"),
                ("Merriam-Webster, <i>scribble</i>", "https://www.merriam-webster.com/dictionary/scribble"),
                ("Allen and Greenough&rsquo;s <i>New Latin Grammar</i>, &sect;15.6: scrīptus for scrībtus (Dickinson College Commentaries)", "https://dcc.dickinson.edu/node/26546")],
    "roads": SKRIBH_ROADS, "clusters": SKRIBH_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("bp", "scribe and script: b becomes p before t",
         ["Latin&rsquo;s verb was <i>scr&imacr;bere</i>, with a b (Watkins 2011). Its past form was <i>scrīptus</i>, with a p. Before the t, the b "
          "lost its voice: Allen and Greenough give <i>scrīptus</i> for <i>scrībtus</i> (&sect;15.6). b and p are made with the "
          "lips in the same way; p is b without the voice.",
          "English has both forms (Watkins 2011). The verbs have scribe and the nouns script: <i>describe</i> and <i>description</i>, "
          "<i>prescribe</i> and <i>prescription</i>, <i>subscribe</i> and <i>subscription</i>. The <a href=\"steg.html\">*(s)teg-</a> "
          "family has the same change with g and c: <i>tegere</i>, <i>tectus</i>."],
         [("describe", "de + scribe: the b"), ("description", "de + script + ion: the p")]),
        ("scribble", "scribble: scribe, the e dropped, the b doubled",
         ["<i>Scribble</i> came into English in the 1400s from Medieval Latin <i>scrībillāre</i>, built on <i>scrībere</i> "
          "(Merriam-Webster). English took it whole: no ordinary suffixing rule turns scribe into scribble.",
          "Read against scribe, though, its spelling shows two changes. The e is gone, and the b is doubled, which keeps the i "
          "short, as in <i>nibble</i> and <i>pebble</i>. The site writes the sum scrib(e) + b + le, so <i>scribble</i> sits in "
          "the scribe matrix with the rest of the family."],
         [("scribe", "the i long: a vault from the e"), ("scribble", "scrib(e) + b + le: the i short behind bb")]),
        ("trans", "transcribe: one s, not two",
         ["<i>Transcribe</i> is trans + scribe, but it has one s. Where trans- meets a part that starts with s, the two s&rsquo;s "
          "are written once: <i>transcribe</i>, <i>transcript</i>, <i>transcription</i>. The sum writes the prefix tran-, the "
          "form it takes here, as <i>collect</i> writes col- for com-."],
         [("transcribe", "tran + scribe"), ("transcript", "tran + script")]),
        ("cut", "Writing that was cut",
         ["The root meant to cut, and the first writing was cut: &ldquo;the original notion is of carving marks in stone, wood, "
          "etc.&rdquo; (Etymonline, <i>script</i>). The sense is still there. A woodworker&rsquo;s scribe is a pointed tool. To "
          "scribe a board is to mark a line on it by scratching (Indo-European Lexicon). "
          "An <i>inscription</i> is cut into stone.",
          "The Germanic and Celtic words for write come from <i>scrībere</i> too (Etymonline): German <i>schreiben</i> is one. "
          "Old English took it as <i>scrīfan</i>, to set down a penance, which gives the old word <i>shrive</i>."],
         [("scribe", "a writer, and a tool that scratches a line"), ("inscription", "words cut in")]),
        ("vowel", "Long i, short i",
         ["In <i>scribe</i> and <i>describe</i> the i spells its name: the silent e sends a vault back to it. In <i>script</i> "
          "and <i>description</i> two consonants follow the i, and it is short. The part changes its spelling, and the vowel "
          "changes with it."],
         [("describe", "a long i"), ("description", "a short i")]),
    ],
    "students": ["scribe", "scribble", "describe", "description", "script", "manuscript"],
    "s_lead": "These words are built on <b>scribe</b> and <b>script</b>. They mean <i>write</i>.",
    "s_pair": [("scribe", "Someone who writes by hand."), ("scribble", "Write in quick, messy marks.")],
    "s_paras": ["Long ago, writing meant cutting marks into wood or stone.",
                "<b>de + scribe</b>: write down what something is like.",
                "<b>describe</b> has a b. <b>description</b> has a p.",
                "<b>manu + script</b>: written by hand."],
    "uc": "the family follows Etymonline (<i>script</i>), the Indo-European Lexicon and Merriam-Webster, read on 28 November 2026, and Watkins 2011, <i>skr&imacr;bh-</i>, checked on 30 November 2026. "
          "Its words are placed on the steps where their patterns are taught (steps 6, 9, 13, 15, 16, 32, 37 and 42). Next: "
          "<i>ascribe</i>, where ad- loses its d, and <i>scrivener</i>.",
    "label": "Root family: *skribh-",
    "desc": "A family of scribe and script: the root *skribh-, to cut, and scribe, scribble, describe, prescribe, subscribe, transcribe, script, description, prescription, transcript, manuscript and the rest, with the b that becomes p before t, a matrix for each, and shrive.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK, PER, SIGN, STEG, FORM, AUG, SKRIBH]


# ------------------------------------------------------------------ *spek-: to look (29 November 2026)
# Dante asked where special sits and what it patterns with, then for a family around spec: special, species, spectacle.
# Read on 29 November 2026: Etymonline (especial, with special and species) and the Indo-European Lexicon (spek-), which
# lists species, spectacle, expect, auspice, despise, spy, spice, scope, skeptic and bishop under the root.
SPEK_ROADS = [("Latin <i>specere</i>, to look at, and <i>speci&emacr;s</i>, a sight, a form, a kind", "a look, a kind", [("spec", "spec"), ("spice", "spice")]),
              ("Latin <i>spect&amacr;re</i>, to look at, and <i>-spicere</i> after a prefix", "look at, watch", [("spect", "spect"), ("spic", "spic")]),
              ("Greek <i>skopein</i>, to see, and <i>skeptesthai</i>, to examine, with the p and k in the other order", "see, examine", [("scope", "scope")]),
              ("A Germanic word, through Old French <i>espier</i>", "watch", [("spy", "spy")])]
SPEK_CLUSTERS = [
    {"key": "spec", "label": "spec", "spells": ["spec"], "head": "a look, a kind",
     "road": "Latin <i>speci&emacr;s</i>, a seeing, a sight, a form (Watkins 2011), also a kind; <i>speci&amacr;lis</i>, belonging to a particular kind (Etymonline, <i>especial</i>)",
     "note": "What is special belongs to one kind. In <i>special</i> the c and the i spell "
             "one sound. In <i>specific</i> and <i>species</i> they spell two.",
     "groups": [
         [("special", ["spec", "-ial"], "of one particular kind; not ordinary"), ("specially", ["spec", "-ial", "-ly"], "for one particular purpose"),
          ("specialist", ["spec", "-ial", "-ist"], "someone who knows one kind of work well"),
          ("specialty", ["spec", "-ial", "-ty"], "the thing someone is known for"),
          ("specialize", ["spec", "-ial", "-ize"], "keep to one kind of work or study")],
         [("especially", [], "more than the rest: <i>special</i> with the e that Old French put before sp (Etymonline)", "")],
         [("species", ["spec", "-ies"], "a kind of living thing")],
         [("specific", ["spec", "-ific"], "exact; of one kind and no other"), ("specify", ["spec", "-ify"], "say exactly which"),
          ("specimen", ["spec", "-imen"], "one example to look at, taken to show the kind")],
     ]},
    {"key": "spect", "label": "spect", "spells": ["spect"], "head": "look at, watch",
     "road": "Latin <i>spect&amacr;re</i>, to look at, a frequentative of <i>specere</i> (Wiktionary, <i>exspect&omacr;</i>)",
     "note": "Every prefix joins spect without change, except one. After <i>ex-</i> the s is not written again: the x already "
             "ends in that sound. The sum shows it in brackets: ex + (s)pect."
             " Merriam-Webster says <i>retrospect</i> was probably made from retro- and the end of <i>prospect</i>. The sum retro + spect is our reading of the spelling.",
     "groups": [
         [("spectacle", ["spect", "-acle"], "something to look at: a show"), ("spectacles", ["spect", "-acle", "-s"], "glasses: things to look through"),
          ("spectator", ["spect", "-at(e)", "-or"], "someone who watches")],
         [("inspect", ["in-", "spect"], "look into: check closely"), ("inspector", ["in-", "spect", "-or"], "someone who inspects"),
          ("inspection", ["in-", "spect", "-ion"], "a close check")],
         [("respect", ["re-", "spect"], "look back at: think well of"), ("respectful", ["re-", "spect", "-ful"], "showing respect"),
          ("disrespect", ["dis-", "re-", "spect"], "a lack of respect")],
         [("expect", ["ex-", "(s)pect"], "look out for: think something will come"), ("expected", ["ex-", "(s)pect", "-ed"], "looked for"),
          ("unexpected", ["un-", "ex-", "(s)pect", "-ed"], "not looked for: a surprise"),
          ("expectation", ["ex-", "(s)pect", "-ation"], "what someone thinks will come")],
         [("suspect", ["su-", "spect"], "look at from under: think someone may have done it"),
          ("prospect", ["pro-", "spect"], "a look forward: what may come"),
          ("retrospect", ["retro-", "spect"], "a look back")],
     ]},
    {"key": "spic", "label": "spic", "spells": ["spic"], "head": "look",
     "road": "Latin <i>-spicere</i>, the form of <i>specere</i> after a prefix: <i>pr&omacr;spicere</i> is <i>pr&omacr;-</i> + <i>speci&omacr;</i> (Wiktionary, <i>pr&omacr;spici&omacr;</i>)",
     "note": "Before <i>-ion</i> and <i>-ious</i> the c and the i spell one sound, as they do in <i>special</i>."
             " Merriam-Webster gives <i>despicable</i> as Latin <i>d&emacr;spic&amacr;r&imacr;</i>, to despise, and takes it back no further, so the link to <i>-spicere</i> does not come from that entry.",
     "groups": [
         [("suspicion", ["su-", "spic", "-ion"], "a feeling that something is wrong"), ("suspicious", ["su-", "spic", "-ious"], "full of suspicion")],
         [("conspicuous", ["con-", "spic", "-uous"], "easy to see"), ("despicable", ["de-", "spic", "-able"], "fit to be looked down on")],
         [("auspicious", ["au", "spic", "-ious"], "promising well: from watching birds for signs")],
     ]},
    {"key": "scope", "label": "scope", "spells": ["scope", "skept"], "head": "look at, aim",
     "road": "Greek <i>skopein</i>, to see, and <i>skopos</i>, one who watches, a goal; <i>skeptesthai</i>, to examine. English <i>scope</i> came through Italian <i>scopo</i> (OED)",
     "note": "In these Greek words the p and the k of the root are in the other order: skep and skop. "
             "<i>Bishop</i> comes from the same Greek <i>skopos</i>.",
     "groups": [
         [("scope", ["scope"], "how far something reaches; a tool for looking")],
         [("telescope", ["tele", "scope"], "a tool for looking far"), ("microscope", ["micro", "scope"], "a tool for looking at small things"),
          ("microscopic", ["micro", "scop(e)", "-ic"], "too small to see without one"), ("periscope", ["peri-", "scope"], "a tool for looking around a corner")],
         [("skeptic", ["skept", "-ic"], "someone who looks into a claim before believing it")],
         [("bishop", [], "an overseer in a church", "")],
     ]},
    {"key": "spy", "label": "spy", "spells": ["spy"], "head": "watch without being seen",
     "road": "Old French <i>espier</i>, to watch, from a Germanic word",
     "note": "<i>Espionage</i> comes from the same Germanic word, through Italian <i>spione</i>, a spy. "
             "The y becomes i before <i>-es</i> and <i>-ed</i>, and stays before <i>-ing</i>.",
     "groups": [
         [("spy", ["spy"], "watch without being seen; someone who does"), ("spies", ["spy>i", "-es"], "more than one spy; watches without being seen"),
          ("spied", ["spy>i", "-ed"], "caught sight of"), ("spying", ["spy", "-ing"], "watching without being seen")],
     ]},
    {"key": "spice", "label": "spice", "spells": ["spice"], "head": "from <i>speci&emacr;s</i>, a kind",
     "road": "Old French <i>espice</i>, from Late Latin <i>speci&emacr;s</i> (Wiktionary, <i>spice</i>)",
     "note": "<i>Spice</i> and <i>species</i> are doublets: two English words from one Latin word (Wiktionary). The silent "
             "e marks the long i and keeps the c soft.",
     "groups": [
         [("spice", ["spice"], "a seed, bark or root used for flavour"), ("spices", ["spic(e)", "-es"], "more than one spice"),
          ("spicy", ["spic(e)", "-y"], "full of spice")],
     ]},
]
for _k, _v in {"-ies": "a noun ending, as in <i>species</i> and <i>series</i>", "-ific": "making",
               "-ify": "make", "-imen": "the result of an action", "-ist": "one who",
               "-acle": "a thing for, a thing that",
               "su-": "under, up from under: Latin <i>sub-</i>, its b dropped before sp",
               "retro-": "backward: Latin <i>retr&omacr;</i>", "-uous": "full of, given to", "peri-": "around: Greek <i>peri</i>"}.items():
    PARTS.setdefault(_k, _v)
ROOT_PARTS.update({
    "spec": "a sight, a form, a kind: Latin <i>speci&emacr;s</i>, from <i>specere</i>, to look at",
    "spect": "look at, watch: Latin <i>spect&amacr;re</i>",
    "spic": "look: Latin <i>-spicere</i>, the form of <i>specere</i> after a prefix",
    "scope": "see; a goal: Greek <i>skopein</i>, <i>skopos</i>",
    "skept": "examine: Greek <i>skeptesthai</i>",
    "spy": "watch: Old French <i>espier</i>, from a Germanic word",
    "spice": "a kind: Old French <i>espice</i>, from Late Latin <i>speci&emacr;s</i>",
    "au": "a bird: Latin <i>avis</i>",
    "tele": "far: Greek <i>t&emacr;le</i>",
    "micro": "small: Greek <i>m&imacr;kros</i>",
})
SPEK = {
    "slug": "spek", "root": "*spek-", "gloss": "to look, to observe", "kind": "a root family",
    "h1_s": "*spek- means &lsquo;to look&rsquo;",
    "lead": "A Proto-Indo-European root meaning to observe. Latin <i>specere</i> meant to look at, and Latin <i>speci&emacr;s</i> "
            "a seeing, a sight, a form (Watkins 2011), and also a kind (Etymonline). What is <i>special</i> belongs to one kind. "
            "Greek has the root with p and k in the other order, in <i>skopein</i>, to see (Watkins 2011). <i>Spy</i> comes "
            "through Old French from a Germanic word (Watkins 2011). <i>Spice</i> comes through Old French from <i>speci&emacr;s</i> (Wiktionary).",
    "watkins": "spek-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>spek-</i>, except where another source is named.",
    "drawn": ("special", "special, marked: spec + ial, with the c and the i spelling sh across the seam"),
    "sources": [WSRC("spek-"),
                ("Etymonline, <i>especial</i>, with <i>special</i> and <i>species</i>", "https://www.etymonline.com/word/especial"),
                ("Wiktionary, Latin <i>exspect&omacr;</i>: ex- + <i>spect&omacr;</i>, to look at, a frequentative of <i>speci&omacr;</i>", "https://en.wiktionary.org/wiki/exspecto"),
                ("Wiktionary, Latin <i>expect&omacr;</i>: an alternative form of <i>exspect&omacr;</i>", "https://en.wiktionary.com/wiki/expecto"),
                ("Wiktionary, Latin <i>pr&omacr;spici&omacr;</i>: <i>pr&omacr;-</i> + <i>speci&omacr;</i>", "https://en.wiktionary.org/wiki/prospicio"),
                ("Wiktionary, <i>spice</i>: Old French <i>espice</i>, from Late Latin <i>speci&emacr;s</i>; a doublet of <i>species</i>", "https://en.wiktionary.org/wiki/spice"),
                ("Indo-European Lexicon, spek&#785;-, after Pokorny", "https://lrc.la.utexas.edu/lex/master/1831")],
    "mw_sources": [
        ("Merriam-Webster, <i>retrospect</i>", "https://www.merriam-webster.com/dictionary/retrospect"),
        ("Merriam-Webster, <i>despicable</i>", "https://www.merriam-webster.com/dictionary/despicable")],
    "roads": SPEK_ROADS, "clusters": SPEK_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("ci", "special and specific: one sound or two",
         ["In <i>special</i> a vowel follows the <i>ci</i>, and the two letters spell one sound, the sh of <i>ship</i>. The c "
          "belongs to spec and the i to <i class=\"nw\">-ial</i>, so the sound is spelled across the seam. <i>Action</i> does the "
          "same with t and i.",
          "In <i>specific</i> a consonant follows, and the letters spell two sounds: the c is soft, and the i is short. The "
          "base is spelled the same in both.",
          "The letter comes from the base: <i>face</i> gives <i>facial</i>, and <i>part</i> gives <i>partial</i>. <i>Music</i> gives "
          "<i>musician</i>: the c keeps its spelling and changes its sound."],
         [("special", "spec + ial: ci, one sound"), ("specific", "spec + ific: c and i, two sounds")]),
        ("species", "A special species",
         ["<i>Special</i> comes from Latin <i>speci&amacr;lis</i>, belonging to a particular kind. It is the describing word made from "
          "<i>speci&emacr;s</i> (Etymonline, <i>especial</i>).",
          "Watkins 2011 gives Latin <i>speci&emacr;s</i> as a seeing, a sight, a form. Etymonline gives it also as a particular sort or kind.",
          "The first e differs. It is long in <i>species</i> and short in <i>special</i>. The <i>ci</i> differs too. Here "
          "<i>species</i> is marked with a soft c and a long e after it. Some speakers say sh, as in <i>special</i>."],
         [("species", "a long e; c and ie, two sounds"), ("special", "a short e; ci, one sound")]),
        ("expect", "expect: where the s went",
         ["<i>Expect</i> is ex + spect. Latin had both spellings, <i>exspect&omacr;</i> and <i>expect&omacr;</i> (Wiktionary). The x "
          "already ends in the sound of s, so English writes the s once. The sum puts the s in brackets, ex + (s)pect. The "
          "word walk shows the x taking it up.",
          "In <i>suspect</i> the prefix loses a letter instead. Watkins 2011 gives <i>sus-</i> as a form of <i>sub-</i>, up from under."],
         [("inspect", "in + spect"), ("expect", "ex + (s)pect")]),
        ("e", "especially: a French e",
         ["Old French put an e before Latin words that began with sp, st or sc (Etymonline). English took <i>especial</i> from "
          "that French and <i>special</i> from the Latin, and kept both. <i>Spy</i> and <i>espy</i>, both from Old French "
          "<i>espier</i>, are another pair (Watkins 2011)."],
         [("special", "no e"), ("especially", "with the French e")]),
    ],
    "students": ["special", "species", "inspect", "expect", "spectacle", "telescope"],
    "s_lead": "These words are built on <b>spec</b> and <b>spect</b>. They mean <i>look</i>.",
    "s_pair": [("species", "A kind of living thing."), ("special", "Of one kind. Not ordinary.")],
    "s_paras": ["A species is a kind. You can tell it by its look.",
                "<b>in + spect</b>: look into something closely.",
                "<b>ex + pect</b>: look out for what is coming.",
                "<b>tele + scope</b>: a tool for looking far."],
    "uc": "the headings and notes were checked against Watkins 2011, <i>spek-</i>, on 30 November 2026, with the other sources named beside them. Its marks "
          "use the green bar for <i>ci</i>, as for <i>ti</i>. Next: <i>aspect</i>, <i>spectrum</i>, <i>spectacular</i>, "
          "<i>despise</i> and <i>respite</i>.",
    "label": "Root family: *spek-",
    "desc": "A family of spec and spect: the root *spek-, to look, and special, species, specific, spectacle, inspect, respect, expect, suspicion, telescope, spy and spice, with the ci that spells sh across a seam and a matrix for each.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK, PER, SIGN, STEG, FORM, AUG, SKRIBH, SPEK]


# ------------------------------------------------------------------ *ghend-: to seize, take (30 November 2026)
# Dante asked for a family around *ghend- and the hend/hens pair. Sources read 30 November 2026: Etymonline (*ghend-, prey,
# surprise, get with beget and forget, apprentice with apprehend), the Indo-European Lexicon (ghend-), and Wiktionary
# (prehendo, comprehend; Old French prison via Kaikki). Every claim about a word's history below names one of them.
GHEND_ROADS = [("Latin <i>prehendere</i>, to grasp, and <i>prehensum</i>, grasped", "take hold of", [("hend", "hend"), ("hens", "hens")]),
               ("Old French <i>prendre</i>, to take, and <i>prise</i>, taken", "take, taken", [("prise", "prise"), ("prison", "prison")]),
               ("Latin <i>praeda</i>, booty", "booty, prey", [("pred", "pred")]),
               ("Old Norse <i>geta</i>, to obtain", "obtain, take", [("get", "get")])]
GHEND_CLUSTERS = [
    {"key": "hend", "label": "hend", "spells": ["hend"], "head": "take hold of",
     "road": "Latin <i>prehendere</i>, to grasp or seize: <i>prae-</i>, before, and <i>-hendere</i>, a form not found without a prefix (Wiktionary, <i>prehendo</i>)",
     "note": "The verbs end in hend. Each one has pre before the base, from Latin <i>prae-</i>, so <i>comprehend</i> has two prefixes: com and pre.",
     "groups": [
         [("comprehend", ["com-", "pre-", "hend"], "understand fully"), ("comprehends", ["com-", "pre-", "hend", "-s"], "understands fully")],
         [("apprehend", ["ap-", "pre-", "hend"], "arrest; also, understand"), ("reprehend", ["re-", "pre-", "hend"], "find fault with")],
     ]},
    {"key": "hens", "label": "hens", "spells": ["hens"], "head": "taken hold of",
     "road": "Latin <i>prehensum</i>, a form of <i>prehendere</i> (Wiktionary, <i>prehendo</i>)",
     "note": "Before <i>-ion</i>, <i>-ive</i>, <i>-ible</i> and <i>-ile</i> the base is hens. In <i>comprehension</i> the s and the i "
             "of <i>-ion</i> spell one sound.",
     "groups": [
         [("comprehension", ["com-", "pre-", "hens", "-ion"], "the act of understanding"), ("comprehensive", ["com-", "pre-", "hens", "-ive"], "including everything"),
          ("comprehensible", ["com-", "pre-", "hens", "-ible"], "able to be understood"),
          ("incomprehensible", ["in-", "com-", "pre-", "hens", "-ible"], "not able to be understood")],
         [("apprehension", ["ap-", "pre-", "hens", "-ion"], "worry about what may happen; an arrest"),
          ("apprehensive", ["ap-", "pre-", "hens", "-ive"], "worried about what may happen")],
         [("reprehensible", ["re-", "pre-", "hens", "-ible"], "deserving blame"), ("prehensile", ["pre-", "hens", "-ile"], "able to grip, as a monkey&rsquo;s tail can")],
     ]},
    {"key": "prise", "label": "prise", "spells": ["prise"], "head": "taken",
     "road": "Old French <i>prendre</i>, to take, from Latin <i>prehendere</i>; its form <i>prise</i>, taken (Indo-European Lexicon; Etymonline, <i>surprise</i>)",
     "note": "French shortened <i>prehendere</i> to <i>prendre</i>. Its form <i>prise</i> came into English in these words."
             " <i>Reprisal</i> is shown without a word sum. Merriam-Webster traces it through Medieval Latin and Old Italian to <i>riprendere</i>, to take back, from Latin <i>prehendere</i>, so it did not come by way of French <i>prise</i>.",
     "groups": [
         [("surprise", ["sur-", "prise"], "something unexpected; first, an unexpected attack"), ("surprised", ["sur-", "pris(e)", "-ed"], "caught by something unexpected"),
          ("surprising", ["sur-", "pris(e)", "-ing"], "unexpected")],
         [("comprise", ["com-", "prise"], "be made up of"), ("enterprise", ["enter-", "prise"], "a project taken on; a business"),
          ("reprisal", None, "an act of revenge", "pris")],
         [("prize", [], "something taken by force, such as a ship captured in war", ""),
          ("apprentice", [], "someone learning a trade: Old French <i>aprentis</i>, from <i>aprendre</i>, to learn", "")],
     ]},
    {"key": "prison", "label": "prison", "spells": ["prison"], "head": "a seizing",
     "road": "Old French <i>prison</i>, from Latin <i>prehensionem</i>, a seizing (Wiktionary, via Kaikki)",
     "note": "English also has the Latin form, in <i>prehension</i>. <i>Prison</i> is the same word through French.",
     "groups": [
         [("prison", ["prison"], "a building where people are held"), ("prisoner", ["prison", "-er"], "someone held in a prison"),
          ("imprison", ["im-", "prison"], "put in a prison")],
     ]},
    {"key": "pred", "label": "pred", "spells": ["pred"], "head": "booty, prey",
     "road": "Latin <i>praeda</i>, booty or game hunted, probably from earlier <i>praeheda</i>, something seized before (Etymonline, <i>prey</i>)",
     "note": "<i>Prey</i> came through Old French <i>preie</i>. The Latin spelling pred is in the longer words.",
     "groups": [
         [("prey", ["prey"], "an animal hunted for food"), ("preyed", ["prey", "-ed"], "hunted for food")],
         [("predator", ["pred", "-at(e)", "-or"], "an animal that hunts others for food"),
          ("predatory", ["pred", "-at(e)", "-ory"], "hunting others for food"), ("depredation", ["de-", "pred", "-ation"], "damage done by raiding")],
     ]},
    {"key": "get", "label": "get", "spells": ["get", "got"], "head": "obtain, take",
     "road": "Old Norse <i>geta</i>, to obtain, from Proto-Germanic <i>*getan</i> (Etymonline, <i>get</i>)",
     "note": "The same root came into English through the Germanic languages. Its first sound is g here and h in Latin <i>-hendere</i>."
             " <i>Get</i> itself came from Old Norse. <i>Forget</i> and <i>beget</i> did not: Merriam-Webster gives them as Old English <i>forgietan</i> and <i>begietan</i>, built on <i>gietan</i>, the Old English relative of the Norse verb.",
     "groups": [
         [("get", ["get"], "obtain; receive"), ("gets", ["get", "-s"], "obtains; receives"), ("getting", ["get+t", "-ing"], "obtaining; receiving")],
         [("forget", ["for-", "get"], "lose from memory"), ("forgetting", ["for-", "get+t", "-ing"], "losing from memory"),
          ("forgetful", ["for-", "get", "-ful"], "likely to forget"), ("unforgettable", ["un-", "for-", "get+t", "-able"], "impossible to forget")],
         [("beget", ["be-", "get"], "be the father of; cause")],
         [("got", ["got"], "obtained; received"), ("gotten", ["got+t", "-en"], "obtained; received"),
          ("forgot", ["for-", "got"], "lost from memory"), ("forgotten", ["for-", "got+t", "-en"], "lost from memory")],
     ]},
]
for _k, _v in {"ap-": "to, toward: Latin <i>ad-</i>, its d changed to p before p", "sur-": "over",
               "enter-": "between",
               "for-": "away; not"}.items():
    PARTS.setdefault(_k, _v)
ROOT_PARTS.update({
    "hend": "take hold of: Latin <i>-hendere</i>, in <i>prehendere</i>, to grasp",
    "hens": "taken hold of: Latin <i>prehensum</i>",
    "prise": "taken: French <i>prise</i>, from <i>prendre</i>, to take",
    "prison": "a seizing: Old French <i>prison</i>, from Latin <i>prehensionem</i>",
    "pred": "booty, prey: Latin <i>praeda</i>",
    "prey": "an animal hunted for food: Old French <i>preie</i>, from Latin <i>praeda</i>",
    "get": "obtain: Old Norse <i>geta</i>",
    "got": "obtained: the past form of <i>get</i>",
})
GHEND = {
    "slug": "ghend", "root": "*ghend-", "gloss": "to seize, to take", "kind": "a root family",
    "h1_s": "*ghend- means &lsquo;to seize, to take&rsquo;",
    "lead": "*ghend- is a reconstructed root meaning to seize or take (Etymonline; Indo-European Lexicon). Latin built "
            "<i>prehendere</i>, to grasp, from it. English has its forms hend and hens in <i>comprehend</i> and "
            "<i>comprehension</i>. Through French it has <i>surprise</i>, <i>prison</i> and <i>prey</i>. <i>Get</i> and "
            "<i>forget</i> came from the same root through Old Norse and Old English.",
    "watkins": "ghend-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>ghend-</i>, except where another source is named.",
    "drawn": ("comprehension", "comprehension, marked: com + pre + hens + ion, with the s and the i spelling one sound"),
    "sources": [WSRC("ghend-"),
                ("Etymonline, <i>*ghend-</i>", "https://www.etymonline.com/word/*ghend-"),
                ("Indo-European Lexicon, ghend-, after Pokorny", "https://lrc.la.utexas.edu/lex/master/0649"),
                ("Wiktionary, <i>prehendo</i>", "https://www.wiktionary.com/wiki/prehendo"),
                ("Wiktionary, <i>comprehend</i>", "https://en.wiktionary.org/wiki/comprehend"),
                ("Etymonline, <i>prey</i>", "https://www.etymonline.com/word/prey"),
                ("Etymonline, <i>surprise</i>", "https://www.etymonline.com/tw/word/surprise"),
                ("Etymonline, <i>get</i>, with <i>beget</i> and <i>forget</i>", "https://www.etymonline.com/tw/word/get"),
                ("Etymonline, <i>apprentice</i>, with <i>apprehend</i>", "https://www.etymonline.net/tw/word/apprentice"),
                ("Kaikki (from Wiktionary), Old French <i>prison</i>", "https://kaikki.org/dictionary/Old%20French/meaning/p/pr/prison.html")],
    "mw_sources": [
        ("Merriam-Webster, <i>reprisal</i>", "https://www.merriam-webster.com/dictionary/reprisal"),
        ("Merriam-Webster, <i>forget</i>", "https://www.merriam-webster.com/dictionary/forget"),
        ("Merriam-Webster, <i>beget</i>", "https://www.merriam-webster.com/dictionary/beget")],
    "roads": GHEND_ROADS, "clusters": GHEND_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("hendhens", "hend and hens",
         ["The verbs end in hend: <i>comprehend</i>, <i>apprehend</i>, <i>reprehend</i>. The longer words end in hens: "
          "<i>comprehension</i>, <i>comprehensive</i>, <i>apprehensive</i>.",
          "Hens comes from <i>prehensum</i>, a form of the Latin verb (Wiktionary, <i>prehendo</i>).",
          "Other families have the same pair of d and s: <i>extend</i> and <i>extension</i>, <i>suspend</i> and "
          "<i>suspension</i>. In each pair the verb has d and the longer word has s."],
         [("comprehend", "com + pre + hend"), ("comprehension", "com + pre + hens + ion"), ("extend", "ex + tend"), ("extension", "ex + tens + ion")]),
        ("getpair", "get and hend",
         ["<i>Get</i> was borrowed about 1200 from Old Norse <i>geta</i>. Old English had a related verb, which survives in "
          "<i>forget</i> and <i>beget</i> (Etymonline, <i>get</i>). Etymonline gives the same root for <i>get</i> and for "
          "Latin <i>prehendere</i>.",
          "Etymonline explains <i>forget</i> as for + get: losing one&rsquo;s grip on something, and so losing it from memory."],
         [("get", "get"), ("forget", "for + get")]),
        ("surprise", "surprise: first an attack",
         ["<i>Surprise</i> is sur, over, and prise, taken. In the late 1300s it meant an unexpected attack or capture. The "
          "sense of something unexpected dates from the 1590s (Etymonline, <i>surprise</i>)."],
         [("surprise", "sur + prise")]),
        ("prize", "Two words spelled prize",
         ["The <i>prize</i> in this family means something taken by force, such as a captured ship. Etymonline lists it "
          "under *ghend-, separately from the <i>prize</i> given as a reward."],
         [("prize", "taken by force")]),
    ],
    "students": ["comprehend", "comprehension", "surprise", "prison", "prey", "forget"],
    "s_lead": "These words are built on <b>hend</b> and <b>hens</b>. They mean <i>take hold of</i>.",
    "s_pair": [("comprehend", "Understand something fully."), ("comprehension", "Understanding.")],
    "s_paras": ["To comprehend an idea is to take hold of it.",
                "<b>sur + prise</b>: taken over by something unexpected.",
                "<b>for + get</b>: lose hold of something in memory."],
    "uc": "the family follows Etymonline, the Indo-European Lexicon and Wiktionary, read on 30 November 2026. The senses of "
          "<i>comprise</i>, <i>enterprise</i> and <i>reprisal</i> are ordinary dictionary senses. Their French forms are from "
          "the Indo-European Lexicon.",
    "label": "Root family: *ghend-",
    "desc": "A family of hend and hens: the root *ghend-, to seize, and comprehend, comprehension, apprehensive, prehensile, surprise, comprise, prison, prey, predator, get and forget, with a matrix for each spelling.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK, PER, SIGN, STEG, FORM, AUG, SKRIBH, SPEK, GHEND]


# ------------------------------------------------------------------ *gno-: to know (30 November 2026)
# Dante asked for a comprehensive family around *gno-. Sources read 30 November 2026: the Indo-European Lexicon (its
# English list for the root), Etymonline (known, acknowledge, acquaint), Wiktionary (could; narro; gnarus; ignoro) and
# Kaikki's copy of Wiktionary (nobilis). Each claim about a word's history names one of them.
GNO_ROADS = [("Old English <i>cnawan</i>, <i>cunnan</i>, <i>cuþ</i>", "know; be able; known", [("know", "know"), ("couth", "couth")]),
             ("Latin <i>cognoscere</i>, to get to know, and <i>cognitum</i>, known", "know", [("cogn", "cogn, cognit"), ("quaint", "quaint")]),
             ("Latin <i>noscere</i>, to know, with <i>notio</i>, <i>notitia</i> and <i>nobilis</i>, knowable, famous", "know; known", [("not", "not, notice"), ("noble", "noble")]),
             ("Latin <i>nota</i>, a mark, and <i>norma</i>, a carpenter&rsquo;s square: probably not from this root", "a mark; a rule", [("note", "note"), ("norm", "norm")]),
             ("Latin <i>gnarus</i>, knowing, with <i>narrare</i> and <i>ignorare</i>", "knowing; tell; not know", [("narr", "narr"), ("ignore", "ignore")]),
             ("Greek <i>gignōskein</i>, to come to know, and <i>gnōsis</i>", "know; knowledge", [("gnos", "gnos, gnost")])]
GNO_CLUSTERS = [
    {"key": "know", "label": "know", "spells": ["know", "knowledge"], "head": "know",
     "road": "Old English <i>cnawan</i>, from Proto-Germanic <i>*knew-</i> and the root *gno- (Etymonline, <i>known</i>)",
     "note": "The k of <i>know</i> is silent and joins the n in one unit. <i>Known</i> is know + n, the past participle ending, as in "
             "<i>seen</i> and <i>done</i>.",
     "groups": [
         [("know", ["know"], "be aware of; have learned"), ("knows", ["know", "-s"], "is aware of"), ("knew", ["knew"], "was aware of"),
          ("known", ["know", "-n"], "familiar to people"), ("knowing", ["know", "-ing"], "aware"), ("unknown", ["un-", "know", "-n"], "not known")],
         [("knowledge", ["knowledge"], "what someone knows"), ("knowledgeable", ["knowledge", "-able"], "knowing a lot"),
          ("acknowledge", [], "admit; say that something is true", "")],
     ]},
    {"key": "couth", "label": "couth", "spells": ["couth"], "head": "known",
     "road": "Old English <i>cuþ</i>, known, beside <i>cunnan</i>, to know how, be able (Indo-European Lexicon)",
     "note": "<i>Can</i> first meant to know how. <i>Uncouth</i> first meant unknown or strange.",
     "groups": [
         [("can", [], "be able to", ""), ("could", [], "was able to", ""), ("ken", [], "range of knowledge", "")],
         [("uncouth", ["un-", "couth"], "rude; first, unknown")],
     ]},
    {"key": "cogn", "label": "cogn, cognit", "spells": ["cogn", "cognit"], "head": "know",
     "road": "Latin <i>cognoscere</i>, to get to know, and <i>cognitum</i>, known; Latin wrote the root <i>gnoscere</i> or <i>noscere</i> (Indo-European Lexicon)",
     "note": "Here the g of the root is said: it ends one syllable and the n starts the next.",
     "groups": [
         [("cognition", ["cognit", "-ion"], "the act of knowing and thinking"), ("cognitive", ["cognit", "-ive"], "to do with knowing and thinking")],
         [("recognize", ["re-", "cogn", "-ize"], "know again: see who or what something is"),
          ("recognition", ["re-", "cognit", "-ion"], "the act of recognizing")],
         [("incognito", [], "with one&rsquo;s name hidden: from Italian", "")],
     ]},
    {"key": "quaint", "label": "quaint", "spells": ["quaint"], "head": "known",
     "road": "Old French <i>cointe</i> and <i>acointier</i>; Latin <i>accognitus</i>, acquainted with, from <i>cognitus</i> (Etymonline, <i>acquaint</i>; Indo-European Lexicon)",
     "note": "French wore <i>cognitus</i> down to <i>cointe</i>. English spells it with qu.",
     "groups": [
         [("quaint", ["quaint"], "charming and old-fashioned"), ("acquaint", ["ac-", "quaint"], "make familiar with"),
          ("acquaintance", ["ac-", "quaint", "-ance"], "a person one knows a little")],
     ]},
    {"key": "not", "label": "not, notice", "spells": ["not", "notice"], "head": "know",
     "road": "Latin <i>(g)noscere</i>, to get to know, with <i>notio</i> and <i>notitia</i> (Watkins 2011, <i>gn&omacr;-</i>)",
     "note": "Watkins lists <i>notice</i>, <i>notify</i>, <i>notion</i> and <i>notorious</i> under the root, from the Latin verb.",
     "groups": [
         [("notion", ["not", "-ion"], "an idea"), ("notice", ["notice"], "see; pay attention to"),
          ("noticeable", ["notice", "-able"], "easy to see")],
     ]},
    {"key": "note", "label": "note", "spells": ["note", "not"], "head": "a mark",
     "road": "Latin <i>nota</i>, a mark, note, sign. Watkins (2011, <i>gn&omacr;-</i>) says it is &ldquo;traditionally but improbably&rdquo; "
             "referred to the root. The Indo-European Lexicon lists it there. De Vaan (2008, p. 414) is firmer: <i>nota</i> cannot come from the root for know.",
     "note": "These words are on this page because they are often given as members of the family. The evidence for that is weak.",
     "groups": [
         [("note", ["note"], "a short written message"), ("notes", ["note", "-s"], "short written messages"),
          ("notable", ["not(e)", "-able"], "worth noticing"), ("notation", ["not(e)", "-at(e)", "-ion"], "a system of marks"),
          ("connote", ["con-", "note"], "suggest beyond the plain meaning")],
     ]},
    {"key": "noble", "label": "noble", "spells": ["noble"], "head": "known, famous",
     "road": "Latin <i>nobilis</i>, knowable, known, famous (Watkins 2011, <i>gn&omacr;-</i>; Wiktionary, <i>nobilis</i>, via Kaikki)",
     "note": "<i>Ignoble</i> is Latin <i>ignobilis</i>. After the prefix, the g of the root is written and said.",
     "groups": [
         [("noble", ["noble"], "of high rank; good and honourable"), ("ignoble", [], "not honourable", "")],
     ]},
    {"key": "norm", "label": "norm", "spells": ["norm"], "head": "a rule",
     "road": "Latin <i>norma</i>, a carpenter&rsquo;s square, a rule. Watkins (2011, <i>gn&omacr;-</i>) says it is &ldquo;traditionally but "
             "improbably&rdquo; referred to the root. The Indo-European Lexicon lists it there.",
     "note": "<i>Enormous</i> is e + norm + ous: out of the norm. Like <i>note</i>, these words are probably not from *gno-.",
     "groups": [
         [("norm", ["norm"], "what is usual"), ("normal", ["norm", "-al"], "usual; ordinary"),
          ("abnormal", ["ab-", "norm", "-al"], "not normal"), ("enormous", ["e-", "norm", "-ous"], "very large")],
     ]},
    {"key": "narr", "label": "narr", "spells": ["narr"], "head": "tell",
     "road": "Latin <i>narrare</i>, to tell, from <i>gnarus</i>, knowing, expert (Watkins 2011, <i>gn&omacr;-</i>; Wiktionary, <i>narro</i>)",
     "note": "To narrate is to make known. The g of <i>gnarus</i> was lost before Latin wrote <i>narrare</i>.",
     "groups": [
         [("narrate", ["narr", "-ate"], "tell a story"), ("narrator", ["narr", "-at(e)", "-or"], "the person who tells a story"),
          ("narrative", ["narr", "-at(e)", "-ive"], "told as a story"), ("narration", ["narr", "-at(e)", "-ion"], "the telling of a story")],
     ]},
    {"key": "ignore", "label": "ignore", "spells": ["ignore", "ignor"], "head": "not know",
     "road": "Latin <i>ignorare</i>, not to know, to disregard: <i>i-</i> for <i>in-</i>, not (Watkins 2011, <i>gn&omacr;-</i>)",
     "note": "<i>Ignore</i> now means pay no attention to. <i>Ignorant</i> keeps the older sense: not knowing.",
     "groups": [
         [("ignore", ["ignore"], "pay no attention to"), ("ignorant", ["ignor(e)", "-ant"], "not knowing"),
          ("ignorance", ["ignor(e)", "-ance"], "a lack of knowledge")],
     ]},
    {"key": "gnos", "label": "gnos, gnost", "spells": ["gnos", "gnost"], "head": "know",
     "road": "Greek <i>gignōskein</i>, to come to know, <i>gnōsis</i>, knowledge, <i>diagnōsis</i> and <i>prognōsis</i> (Indo-European Lexicon)",
     "note": "After a prefix the g is said: di | ag | no | sis.",
     "groups": [
         [("diagnosis", ["dia-", "gnos", "-is"], "naming an illness from its signs"), ("prognosis", ["pro-", "gnos", "-is"], "a forecast of how an illness will go")],
         [("diagnostic", ["dia-", "gnost", "-ic"], "used to find the cause"), ("agnostic", ["a-", "gnost", "-ic"], "not claiming to know")],
     ]},
]
for _k, _v in {"-is": "a noun ending, as in <i>diagnosis</i>", "-n": "the past participle ending after a vowel: <i>known</i>, <i>seen</i>"}.items():
    PARTS.setdefault(_k, _v)
for _k, _v in {
    "know": "be aware of: Old English <i>cnawan</i>",
    "knew": "was aware of: the past form of <i>know</i>",
    "knowledge": "what is known: Middle English <i>knowleche</i>",
    "couth": "known: Old English <i>cuþ</i>",
    "cogn": "know: Latin <i>cognoscere</i>, to get to know",
    "cognit": "known: from Latin <i>cognoscere</i>",
    "quaint": "known: Old French <i>cointe</i>, from Latin <i>cognitus</i>",
    "note": "a mark: Latin <i>nota</i>",
    "not": "know: from Latin <i>(g)n&omacr;scere</i>, to know",
    "notice": "notice: from Latin <i>(g)n&omacr;scere</i>, to know",
    "noble": "known, famous: Latin <i>n&omacr;bilis</i>",
    "norm": "a rule: Latin <i>norma</i>",
    "narr": "tell: Latin <i>narr&amacr;re</i>, from <i>gn&amacr;rus</i>, knowing",
    "ignore": "not know: Latin <i>ignorare</i>",
    "ignor": "not know: Latin <i>ignorare</i>",
    "gnos": "knowledge: Greek <i>gn&omacr;sis</i>",
    "gnost": "knowing: from Greek <i>gign&omacr;skein</i>, to know",
}.items():
    ROOT_PARTS.setdefault(_k, _v)
GNO = {
    "slug": "gno", "root": "*gno-", "gloss": "to know", "kind": "a root family",
    "h1_s": "*gno- means &lsquo;to know&rsquo;",
    "lead": "*gno- is a reconstructed root meaning to know (Watkins 2011). It came into English through Old English as <i>know</i> and "
            "<i>can</i>. Latin gave <i>cognition</i>, <i>notion</i>, <i>noble</i> and <i>narrate</i>. French gave <i>quaint</i>, and "
            "Greek gave <i>diagnosis</i>. <i>Note</i> and <i>norm</i> are often listed with them, but Watkins doubts the link.",
    "watkins": "gno-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>gn&omacr;-</i>, except where another source is named.",
    "drawn": ("recognition", "recognition, marked: re + cognit + ion, with the g of the root said"),
    "sources": [WSRC("gno-"),
                ("Indo-European Lexicon, g&#768;en-, g&#768;n&omacr;-, after Pokorny", "https://lrc.la.utexas.edu/lex/master/0567"),
                ("Etymonline, <i>known</i>", "https://www.etymonline.com/word/known"),
                ("Etymonline, <i>acknowledge</i>", "https://www.etymonline.com/word/acknowledge"),
                ("Etymonline, <i>acquaint</i>", "https://www.etymonline.com/word/acquaint"),
                ("Wiktionary, <i>could</i>", "https://en.wiktionary.com/wiki/could"),
                ("Wiktionary, <i>narro</i>", "https://www.wiktionary.com/wiki/narro"),
                ("Wiktionary, <i>gnarus</i>", "https://en.wiktionary.com/wiki/gnarus"),
                ("Wiktionary, <i>ignoro</i>", "https://www.wiktionary.com/wiki/ignoro"),
                ("Kaikki (from Wiktionary), <i>nobilis</i>", "https://kaikki.org/dictionary/All%20languages%20combined/meaning/n/no/nobilis.html")],
    "roads": GNO_ROADS, "clusters": GNO_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("g", "Where the g is said",
         ["Latin wrote the verb with or without its g: <i>(g)noscere</i> (Watkins 2011, <i>gn&omacr;-</i>).",
          "In English the g is written and said after a prefix: <i>cognition</i>, <i>ignore</i>, <i>diagnosis</i>, <i>agnostic</i>. "
          "The g ends one syllable and the n starts the next.",
          "Without a prefix the g is not written: <i>noble</i>, <i>notice</i>, <i>narrate</i>. This pattern is our own reading of the forms."],
         [("noble", "no g"), ("ignoble", "g after i-"), ("diagnosis", "g after dia-")]),
        ("kn", "know and cognition",
         ["<i>Know</i> comes from Old English <i>cnawan</i>, and through it from the root (Etymonline, <i>known</i>). <i>Cognition</i> "
          "comes from Latin <i>cognoscere</i>. The k of <i>know</i> stands where the g of <i>cognition</i> stands, before the n.",
          "In <i>know</i> the k is silent and joins the n in one unit (<a href=\"../steps/24.html\">step 24</a>). Etymonline calls "
          "the c of <i>acknowledge</i> unetymological. It suggests the c was kept to show the old sound of kn."],
         [("know", ""), ("acknowledge", "")]),
        ("could", "could: an l that was never said",
         ["<i>Could</i> comes from Old English <i>c&umacr;þe</i>, the past of <i>cunnan</i>, the verb that became <i>can</i>. The "
          "l was added in the early 1500s to match <i>should</i> and <i>would</i> (Wiktionary, <i>could</i>)."],
         [("can", ""), ("could", "")]),
        ("acquaint", "acquaint and quaint",
         ["<i>Acquaint</i> came from Old French <i>acointer</i>, to make known. That came from Latin <i>accognitus</i>, acquainted with, "
          "built on <i>cognitus</i>, known (Etymonline, <i>acquaint</i>). The Indo-European Lexicon lists Old French "
          "<i>cointe</i> and English <i>quaint</i> under the root."],
         [("acquaint", "ac + quaint"), ("quaint", "")]),
    ],
    "students": ["know", "knowledge", "recognize", "notice", "noble", "narrate"],
    "s_lead": "These words come from an old root that means <i>know</i>.",
    "s_pair": [("know", "Have learned something."), ("knowledge", "What you know.")],
    "s_paras": ["<b>re + cogn + ize</b>: know again.",
                "<b>narr + ate</b>: make something known by telling it.",
                "A <b>diagnosis</b> names an illness."],
    "uc": "the family follows the Indo-European Lexicon, Etymonline and Wiktionary, read on 30 November 2026. The meanings in the "
          "word lists are ordinary dictionary senses.",
    "label": "Root family: *gno-",
    "desc": "A family of know: the root *gno-, to know, and know, knowledge, can, could, uncouth, cognition, recognize, quaint, acquaint, note, notion, noble, norm, narrate, ignore and diagnosis, with a matrix for each spelling.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK, PER, SIGN, STEG, FORM, AUG, SKRIBH, SPEK, GHEND, GNO]


# ------------------------------------------------------------------ *skei-: to cut, split (30 November 2026)
# Dante asked for a family around science, with a matrix that has science in the middle, and thought science came from
# a root meaning to cut. Watkins 1985, skei-, confirms it: Latin scire, to know, from "to separate one thing from
# another", "discern". Other sources, read 30 November 2026: Merriam-Webster (nice), Dictionary.com (scissors, esquire).
# Ruled by Dante, 4 December 2026: in conscious and conscience, s, c and i spell /sh/ and take one green bond bar
# (g.sci), with the seam after the unit. Before that they were a silent s and the green unit ci. In science and
# rescind, sc spelling /s/ is a bonded unit (k.sc), as st is in glisten.
SKEI_ROADS = [
    ("Latin <i>sc&imacr;re</i>", "to know, from &lsquo;to separate one thing from another&rsquo;", [("sci", "sci"), ("nice", "nice")]),
    ("Latin <i>scindere</i>; Greek <i>skhizein</i>", "to split", [("scind", "scind"), ("schis", "schis")]),
    ("Old English <i>sc&emacr;adan</i>, <i>scinu</i>", "to separate; the shin, a piece cut off", [("shed", "shed, shin")]),
    ("Old Norse <i>sk&imacr;dh</i>", "a log, a stick, a snowshoe", [("ski", "ski")]),
    ("Latin <i>sc&umacr;tum</i>", "a shield, from &lsquo;a board&rsquo;", [("squire", "squire")]),
]
SKEI_CLUSTERS = [
    {"key": "sci", "label": "sci", "spells": ["sci"], "head": "know",
     "road": "Latin <i>sc&imacr;re</i>, to know, from an older sense: &lsquo;to separate one thing from another&rsquo;, &lsquo;discern&rsquo; (Watkins 2011, <i>skei-</i>)",
     "note": "Every word here keeps sci. The sounds change. In <i>science</i> the sc spells /s/ and the i is long. In "
             "<i>conscious</i> and <i>conscience</i>, s, c and i together spell /sh/."
             " Merriam-Webster is less sure of the step from cutting to knowing. It says <i>sc&imacr;re</i> perhaps goes back to a base meaning to cut open, and it calls the change of meaning questionable.",
     "groups": [
         [("science", ["sci", "-ence"], "knowledge of the world, found by watching, measuring and testing"),
          ("scientist", ["sci", "-ent", "-ist"], "a person who works in science"),
          ("scientific", ["sci", "-ent", "-ific"], "having to do with science, or done the way science is done")],
         [("conscience", ["con-", "sci", "-ence"], "the sense of what is right and wrong"),
          ("conscious", ["con-", "sci", "-ous"], "awake; aware"),
          ("consciousness", ["con-", "sci", "-ous", "-ness"], "the state of being aware"),
          ("unconscious", ["un-", "con-", "sci", "-ous"], "not awake; not aware"),
          ("subconscious", ["sub-", "con-", "sci", "-ous"], "below awareness")],
         [("omniscient", ["omni-", "sci", "-ent"], "knowing everything"),
          ("prescient", ["pre-", "sci", "-ent"], "knowing before: seeing what will happen")],
     ]},
    {"key": "nice", "label": "nice", "spells": ["nice"], "head": "not knowing",
     "road": "Latin <i>nescius</i>, not knowing, from <i>nesc&imacr;re</i>, not to know (Merriam-Webster, <i>nice</i>)",
     "note": "Watkins (2011) lists <i>nice</i> under this root, in brackets: from it, but not directly. In Middle English "
             "<i>nice</i> meant foolish (Merriam-Webster). Its spelling shows nothing of sci.",
     "groups": [[("nice", None, "pleasant; kind; at first, foolish", "nice")]]},
    {"key": "scind", "label": "scind", "spells": ["scind"], "head": "split",
     "road": "Latin <i>scindere</i>, to split (Watkins 2011)",
     "note": "As in <i>science</i>, the sc spells /s/.",
     "groups": [[("rescind", ["re-", "scind"], "cancel a rule, a law or an offer")]]},
    {"key": "schis", "label": "schis", "spells": ["schis"], "head": "split",
     "road": "Greek <i>skhizein</i>, to split (Watkins 2011)",
     "groups": [[("schism", None, "a split in a group over what it believes", "schis"),
                 ("schist", None, "a rock that splits into thin layers", "schis")]]},
    {"key": "shed", "label": "shed, shin", "spells": ["shed", "shin"], "head": "separate; a piece cut off",
     "road": "Old English <i>sc&emacr;adan</i>, to separate, and <i>scinu</i>, the shin, from &lsquo;a piece cut off&rsquo; (Watkins 2011)",
     "note": "This <i>shed</i> is the verb: a tree sheds its leaves. The <i>shed</i> for tools is another word.",
     "groups": [[("shed", None, "let something fall off: a dog sheds its fur", "shed"),
                 ("shin", None, "the front of the leg below the knee", "shin")]]},
    {"key": "ski", "label": "ski", "spells": ["ski"], "head": "a stick, a snowshoe",
     "road": "Old Norse <i>sk&imacr;dh</i>, a log, a stick, a snowshoe (Watkins 2011). English took <i>ski</i> from Norwegian in the 1700s (OED)",
     "note": "A ski is a split piece of wood. The i of <i>ski</i> spells /ee/.",
     "groups": [[("ski", ["ski"], "a long narrow runner for sliding on snow; to move on skis"),
                 ("skier", ["ski", "-er"], "one who skis")]]},
    {"key": "squire", "label": "squire", "spells": ["squire"], "head": "a shield",
     "road": "Latin <i>sc&umacr;tum</i>, a shield, from &lsquo;a board&rsquo; (Watkins 2011)",
     "note": "<i>Esquire</i> is from Latin <i>sc&umacr;t&amacr;rius</i>, a shield bearer (Dictionary.com, <i>esquire</i>). "
             "<i>Squire</i> is a shortened form (Watkins 2011 gives it in brackets).",
     "groups": [[("esquire", None, "a title of respect; at first, a knight&rsquo;s shield bearer", "squire"),
                 ("squire", None, "a young man who served a knight", "squire")]]},
]
SKEI_DEBATED = {"lead": DEBATED_LEAD, "clusters": [
    {"key": "sheath", "label": "sheath", "spells": ["sheath"], "head": "a split stick",
     "road": "Old English <i>sc&aelig;&thorn;</i>, a sheath",
     "why": "Watkins 2011 gives <i>sheath</i> as &lsquo;perhaps&rsquo; from the same Old English verb as <i>shed</i>, as a split stick.",
     "groups": [[("sheath", None, "a close cover for a blade", "sheath")]]},
]}
for _k, _v in {"omni-": "all: Latin <i>omnis</i>"}.items():
    PARTS.setdefault(_k, _v)
PART_SRC.setdefault("omni-", "op-1")
for _k, _v in {
    "sci": "know: Latin <i>sc&imacr;re</i>, to know",
    "nice": "not knowing: Latin <i>nescius</i>",
    "scind": "split: Latin <i>scindere</i>",
    "schis": "split: Greek <i>skhizein</i>",
    "shed": "separate: Old English <i>sc&emacr;adan</i>",
    "shin": "a piece cut off: Old English <i>scinu</i>",
    "ski": "a stick, a snowshoe: Old Norse <i>sk&imacr;dh</i>",
    "squire": "a shield bearer: from Latin <i>sc&umacr;tum</i>, a shield",
    "sheath": "a sheath: Old English <i>sc&aelig;&thorn;</i>",
}.items():
    ROOT_PARTS.setdefault(_k, _v)
ROOT_SRC.update({"nice": "Merriam-Webster, <i>nice</i>", "squire": W("skei-") + "; Dictionary.com, <i>esquire</i>"})
SKEI = {
    "slug": "skei", "root": "*skei-", "gloss": "to cut, to split", "kind": "a root family",
    "h1_s": "*skei- means &lsquo;to cut, to split&rsquo;",
    "lead": "*skei- is a reconstructed root meaning to cut, to split (Watkins 2011). Latin <i>sc&imacr;re</i>, to know, comes from it. "
            "Watkins traces that verb to an older sense: to separate one thing from another, to discern. English has <i>science</i>, "
            "<i>conscience</i> and <i>conscious</i> from <i>sc&imacr;re</i>, <i>schism</i> from Greek, <i>shed</i> and <i>shin</i> from "
            "Old English, and <i>ski</i> from Old Norse.",
    "watkins": "skei-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>skei-</i>, except where another source is named.",
    "drawn": ("science", "science, marked: sci + ence, with sc spelling /s/"),
    "sources": [WSRC("skei-"), WSRC("kae-id-", ": <i>scissors</i>, from Latin <i>caedere</i>"), WSRC("op-1", ": Latin <i>omnis</i>, all"),
                ("Merriam-Webster, <i>nice</i>: from Latin <i>nescius</i>, ignorant, from <i>nesc&imacr;re</i>, not to know", "https://www.merriam-webster.com/dictionary/nice"),
                ("Dictionary.com, <i>scissors</i>: the sc spelling by association with Latin <i>scindere</i>", "https://www.dictionary.com/browse/scissors"),
                ("Dictionary.com, <i>esquire</i>: Latin <i>sc&umacr;t&amacr;rius</i>, shield bearer", "https://dictionary.com/browse/esquire")],
    "mw_sources": [
        ("Merriam-Webster, <i>science</i>", "https://www.merriam-webster.com/dictionary/science"),
        ("Merriam-Webster, <i>conscience</i>", "https://www.merriam-webster.com/dictionary/conscience")],
    "roads": SKEI_ROADS, "clusters": SKEI_CLUSTERS, "debated": SKEI_DEBATED, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("sci", "One part, two sounds",
         ["In <i>science</i>, <i>scientist</i> and <i>scientific</i>, the sc spells /s/ and the i is long: sci-ence.",
          "In <i>conscious</i> and <i>conscience</i>, s, c and i together spell /sh/. The spelling keeps sci, so both words still show the part.",
          "Compare <i>special</i> and <i>suspicion</i> on the <a href=\"spek.html\">*spek- page</a>, where ci spells /sh/ before a vowel. "
          "Here an s comes before the ci. Marking that s as silent, joined to the /sh/, is our call."],
         [("science", "sc spells /s/"), ("conscious", "s, c and i spell /sh/")]),
        ("pair", "conscience and conscious",
         ["Both are con + sci + a suffix. <i>Conscience</i> ends in <i>-ence</i> and names a thing: the sense of right and wrong. "
          "<i>Conscious</i> ends in <i>-ous</i> and describes: awake, aware.",
          "Only the suffixes differ. <i>Science</i> and <i>conscience</i> both end in <i>-ence</i>."],
         [("conscience", "con + sci + ence"), ("conscious", "con + sci + ous")]),
        ("know", "Knowing as separating",
         ["Watkins (2011, <i>skei-</i>) traces Latin <i>sc&imacr;re</i>, to know, to the sense &lsquo;to separate one thing from another&rsquo;, "
          "&lsquo;discern&rsquo;. De Vaan (2008, p. 545) agrees in substance: <i>sc&imacr;re</i> belongs to a root meaning to cut, to incise, if to know grew out of to distinguish. "
          "Our reading: to know a thing, in this sense, is to tell it apart from other things.",
          "A word sum does something like that to a word. It cuts the word at its seams and names each part. See "
          "<a href=\"../art-and-science.html\">The art and science of legomorphics</a>."], []),
        ("scissors", "Looks related, but isn&rsquo;t: scissors",
         ["<i>Scissors</i> starts with sc and names a tool that cuts. Watkins (2011) puts it under another root, *kae-id-, to strike, "
          "through Latin <i>caedere</i>, to cut. It came into Middle English as <i>cisoures</i> and <i>sisoures</i>. The sc spelling "
          "came later, by association with Latin <i>scindere</i>, to split (Dictionary.com, <i>scissors</i>)."], []),
    ],
    "students": ["science", "scientist", "conscious", "conscience", "ski", "shed"],
    "s_lead": "These words are built on <b>sci</b>. It means <i>know</i>.",
    "s_pair": [("science", "What we know, and how we find it out."), ("conscious", "Awake, and aware of what is around you.")],
    "s_paras": ["Say them: <b>sci</b>-ence, <b>sci</b>-en-tist, con-<b>scious</b>.",
                "In <b>science</b>, s and c spell /s/.",
                "In <b>conscious</b>, s, c and i spell /sh/.",
                "<b>Conscience</b> ends in <b>-ence</b>, like <b>science</b>.",
                "<b>Omniscient</b> means knowing everything."],
    "uc": "the family follows Watkins 2011, <i>skei-</i>, read on 30 November 2026, with the other sources named beside them. "
          "The marks for sci in <i>conscious</i> and <i>conscience</i> are a first call, to be checked.",
    "label": "Root family: *skei-",
    "desc": "A family of science: the root *skei-, to cut, to split, and science, scientist, scientific, conscience, conscious, omniscient, prescient, nice, rescind, schism, shed, shin, ski and squire, with a matrix for sci.",
}


# ------------------------------------------------------------------ *ar-: to fit together (30 November 2026)
# Dante asked for a family around art; he took it to mean to put together. Watkins 1985, ar-, gives "to fit together".
# Groups II to IV of that entry (order, reason and read, rite) are marked there as variants or separate roots, so they
# are in the debated section. Other sources, read 30 November 2026: Merriam-Webster (inert, harmony, alarm).
AR_ROADS = [
    ("Latin <i>ars</i>, stem <i>art-</i>", "art, skill, craft", [("art", "art")]),
    ("Old English <i>earm</i>; Latin <i>arma</i>", "the arm; tools, weapons", [("arm", "arm")]),
    ("Greek <i>harmos</i>", "a joint, a shoulder", [("harmon", "harmon")]),
    ("Latin <i>artus</i>; Greek <i>arthron</i>", "a joint", [("joint", "article, arthr")]),
    ("Greek <i>aristos</i>", "best", [("aristo", "aristo")]),
]
AR_CLUSTERS = [
    {"key": "art", "label": "art", "spells": ["art"], "head": "art, skill, craft",
     "road": "Latin <i>ars</i>, stem <i>art-</i>, art, skill, craft (Watkins 2011)",
     "note": "Latin <i>ars</i> meant skill and craft as well as art. The part stays art in every word here, and the stress stays on it "
             "except in <i>artistic</i> and <i>artificial</i>.",
     "groups": [
         [("art", ["art"], "painting, drawing, music and other things made with skill"),
          ("artist", ["art", "-ist"], "one who makes art"),
          ("artistic", ["art", "-ist", "-ic"], "having to do with art; good at art")],
         [("artful", ["art", "-ful"], "clever, skilful; sometimes, sly"),
          ("artless", ["art", "-less"], "simple and honest; without skill")],
         [("artificial", ["art", "-i", "-fic", "-ial"], "made by people, not by nature")],
         [("artisan", None, "a skilled worker who makes things by hand", "art"),
          ("inert", [], "not moving; not acting: at first, without skill", "")],
     ]},
    {"key": "arm", "label": "arm", "spells": ["arm"], "head": "the arm; tools, weapons",
     "road": "Old English <i>earm</i>, the arm, and Latin <i>arma</i>, tools, arms (Watkins 2011). Both come from one form of the root",
     "note": "English has two words spelled arm. One is the arm you raise. The other is in <i>arms</i>, <i>army</i> and <i>disarm</i>: weapons."
             " Merriam-Webster says the arm of the body is usually claimed to come from the verb to fit, to join, and it lists forms in other languages that the claim does not explain well. It gives Latin <i>arma</i> from a presumed base of the same verb.",
     "groups": [
         [("arm", ["arm"], "the part of the body from the shoulder to the hand; to give weapons to"),
          ("armed", ["arm", "-ed"], "carrying weapons"), ("unarmed", ["un-", "arm", "-ed"], "without weapons"),
          ("disarm", ["dis-", "arm"], "take weapons away; make someone less angry")],
         [("army", None, "a large group of soldiers", "arm"),
          ("alarm", None, "a warning sound or signal; from Italian <i>all&rsquo;arme</i>, to arms!", "arm")],
     ]},
    {"key": "harmon", "label": "harmon", "spells": ["harmon"], "head": "a joint; agreement",
     "road": "Greek <i>harmonia</i>, a joint, harmony, from <i>harmos</i>, a joint (Merriam-Webster, <i>harmony</i>; Watkins 2011)",
     "note": "The o of harmon changes with the stress: a weak vowel in <i>harmony</i>, short in <i>harmonic</i>, long in <i>harmonious</i>.",
     "groups": [
         [("harmony", ["harmon", "-y"], "sounds or people that go well together"),
          ("harmonic", ["harmon", "-ic"], "having to do with harmony"),
          ("harmonious", ["harmon", "-ious"], "getting along well; pleasant to hear"),
          ("harmonize", ["harmon", "-ize"], "sing or play in harmony; make things agree"),
          ("disharmony", ["dis-", "harmon", "-y"], "a lack of agreement")],
     ]},
    {"key": "joint", "label": "article, arthr", "spells": ["artic", "arthr"], "head": "a joint",
     "road": "Latin <i>artus</i>, a joint, and Greek <i>arthron</i>, a joint (Watkins 2011)",
     "note": "An article is one item, joined to others: an article in a newspaper, the article <i>the</i>.",
     "groups": [[("article", None, "a piece of writing; one item of a set; the word <i>a</i>, <i>an</i> or <i>the</i>", "artic"),
                 ("arthritis", None, "a disease that makes the joints sore and stiff", "arthr"),
                 ("arthropod", None, "an animal with jointed legs, such as an insect, a spider or a crab", "arthr")]]},
    {"key": "aristo", "label": "aristo", "spells": ["aristo"], "head": "best",
     "road": "Greek <i>aristos</i>, best (Watkins 2011)",
     "groups": [[("aristocracy", None, "the families of highest rank in some countries", "aristo")]]},
]
AR_DEBATED = {"lead": DEBATED_LEAD + " Watkins (2011) lists each group below under *ar-, marked as a variant form of the root or as a separate root.",
              "clusters": [
    {"key": "order", "label": "order, ordin, orn", "spells": ["order", "ordin", "orn"], "head": "a row; to adorn",
     "road": "Latin <i>ordo</i>, order, at first a row of threads in a loom, and Latin <i>orn&amacr;re</i>, to adorn",
     "why": "Watkins 2011 gives these under *or-dh-: &lsquo;possibly&rsquo; a variant form of *ar-, or a separate root.",
     "groups": [[("order", ["order"], "the way things follow one another; a command"), ("disorder", ["dis-", "order"], "a lack of order"),
                 ("ordinary", ["ordin", "-ary"], "usual; in the normal order of things"),
                 ("coordinate", ["co-", "ordin", "-ate"], "make parts work together"),
                 ("subordinate", ["sub-", "ordin", "-ate"], "lower in order or rank")],
                [("ornament", None, "a decoration", "orn"), ("adorn", ["ad-", "orn"], "decorate")]]},
    {"key": "reason", "label": "rate, reason, read", "spells": ["rat", "reason", "read"], "head": "to consider; to advise",
     "road": "Latin <i>r&emacr;r&imacr;</i>, to consider, past form <i>ratus</i>, and Old English <i>r&aelig;dan</i>, to advise",
     "why": "Watkins 2011 gives these under *r&emacr;-, &lsquo;variant or separate root&rsquo;. If the link holds, <i>read</i> and <i>art</i> are related.",
     "groups": [[("rate", None, "an amount measured against something else", "rat"), ("ratio", None, "how one amount compares with another", "rat"),
                 ("reason", None, "a cause; the power to think", "reason")],
                [("read", None, "look at writing and take in its meaning; Old English <i>r&aelig;dan</i>, to advise", "read"),
                 ("riddle", None, "a puzzle in words", ""), ("kindred", None, "family; alike", ""), ("hatred", None, "strong dislike", "")]]},
    {"key": "rite", "label": "rite, arithm", "spells": ["rite", "arithm"], "head": "a custom; number",
     "road": "Latin <i>r&imacr;tus</i>, a rite, a custom, and Greek <i>arithmos</i>, number",
     "why": "Watkins 2011 gives these under *ri-, a variant of the root or a separate root.",
     "groups": [[("rite", None, "a ceremony done the same way each time", "rite"), ("arithmetic", None, "working with numbers", "arithm")]]},
]}
for _k, _v in {
    "art": "art, skill, craft: Latin <i>ars</i>, stem <i>art-</i>",
    "arm": "the arm; tools, weapons: Old English <i>earm</i>; Latin <i>arma</i>",
    "harmon": "a joint, agreement: Greek <i>harmonia</i>, from <i>harmos</i>, a joint",
    "artic": "a joint: Latin <i>artus</i>",
    "arthr": "a joint: Greek <i>arthron</i>",
    "aristo": "best: Greek <i>aristos</i>",
    "order": "a row, order: Latin <i>ordo</i>",
    "ordin": "order: Latin <i>ordo</i>, stem <i>ordin-</i>",
    "orn": "adorn: Latin <i>orn&amacr;re</i>",
    "rat": "considered: Latin <i>ratus</i>",
    "reason": "reason: from Latin <i>ratio</i>",
    "read": "advise, read: Old English <i>r&aelig;dan</i>",
    "rite": "a custom: Latin <i>r&imacr;tus</i>",
    "arithm": "number: Greek <i>arithmos</i>",
}.items():
    ROOT_PARTS.setdefault(_k, _v)
ROOT_SRC.update({"harmon": "Merriam-Webster, <i>harmony</i>; " + W("ar-")})
AR = {
    "slug": "ar", "root": "*ar-", "gloss": "to fit together", "kind": "a root family",
    "h1_s": "*ar- means &lsquo;to fit together&rsquo;",
    "lead": "*ar- is a reconstructed root meaning to fit together (Watkins 2011). Latin built <i>ars</i>, art, skill, craft, on it, "
            "and <i>arma</i>, tools and weapons. Greek built <i>harmos</i>, a joint, and <i>aristos</i>, best. Old English had "
            "<i>earm</i>, the arm. Watkins also lists <i>order</i>, <i>reason</i>, <i>read</i> and <i>rite</i> under forms of the root, "
            "each marked as possibly a separate root.",
    "watkins": "ar-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>ar-</i>, except where another source is named.",
    "drawn": ("artist", "artist, marked: art + ist"),
    "sources": [WSRC("ar-"), WSRC("kormo-", ": <i>harm</i>, a separate root meaning pain"), WSRC("dhe-1", ": <i>artifact</i> and <i>artifice</i> in the index"),
                ("Merriam-Webster, <i>inert</i>: Latin <i>iners</i>, unskilled, idle, from in- + <i>ars</i>, skill", "https://www.merriam-webster.com/dictionary/inert"),
                ("Merriam-Webster, <i>harmony</i>: Latin <i>harmonia</i>, from Greek, joint, harmony, from <i>harmos</i>, joint", "https://www.merriam-webster.com:443/dictionary/harmony"),
                ("Merriam-Webster, <i>alarm</i>: from Italian <i>all&rsquo;arme</i>, to arms!", "https://www.merriam-webster.com:443/dictionary/alarm")],
    "mw_sources": [
        ("Merriam-Webster, <i>arm</i>", "https://www.merriam-webster.com/dictionary/arm")],
    "roads": AR_ROADS, "clusters": AR_CLUSTERS, "debated": AR_DEBATED, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("arm", "Two arms, one root",
         ["The arm you raise is Old English <i>earm</i>. The arm in <i>arms</i>, <i>army</i> and <i>disarm</i> is Latin <i>arma</i>, "
          "tools, weapons. Watkins (2011) traces both to one form of the root, *ar(&#601;)-mo-.",
          "<i>Alarm</i> came from Italian <i>all&rsquo;arme</i>, to arms! (Merriam-Webster, <i>alarm</i>)."],
         [("arm", "the arm; to give weapons to"), ("disarm", "dis + arm"), ("alarm", "to arms!")]),
        ("inert", "inert: without art",
         ["<i>Inert</i> is from Latin <i>iners</i>, unskilled, idle, built from in-, not, and <i>ars</i>, skill (Merriam-Webster, <i>inert</i>). "
          "In <i>iners</i>, the a of <i>ars</i> is an e.",
          "<i>Artificial</i> is art + i + fic + ial: made by skill. Watkins (2011) indexes <i>artifact</i> and <i>artifice</i> under *dh&emacr;-, "
          "to set, put, the root of the fic."],
         [("artificial", "art + i + fic + ial")]),
        ("harm", "Looks related, but isn&rsquo;t: harm",
         ["<i>Harmony</i> starts with the letters of <i>harm</i>, but the two words are not related. Watkins (2011) puts <i>harm</i>, "
          "Old English <i>hearm</i>, under a separate root, *kormo-, pain.",
          "<i>Harmony</i> comes through Latin from Greek <i>harmonia</i>, a joint, harmony, from <i>harmos</i>, a joint (Merriam-Webster, <i>harmony</i>). "
          "So the parts are harmon + y, not harm + ony."],
         [("harmony", "harmon + y")]),
        ("fit", "Fitting together",
         ["Our reading: art, a joint, an arm at the shoulder and harmony all fit parts together. A word sum puts parts back together into a word. "
          "See <a href=\"../art-and-science.html\">The art and science of legomorphics</a>."], []),
    ],
    "students": ["art", "artist", "artistic", "harmony", "arm", "alarm"],
    "s_lead": "These words come from an old root that means <i>fit together</i>.",
    "s_pair": [("art", "Things made with skill."), ("harmony", "Sounds or people that fit together well.")],
    "s_paras": ["<b>art + ist</b>: one who makes art.",
                "<b>art + ist + ic</b>: having to do with art.",
                "<b>dis + arm</b>: take the weapons away.",
                "<b>harmon + y</b>: the parts fit together."],
    "uc": "the family follows Watkins 2011, <i>ar-</i>, read on 30 November 2026, with the other sources named beside them. "
          "Next: <i>articulate</i>, with a source for its history.",
    "label": "Root family: *ar-",
    "desc": "A family of art: the root *ar-, to fit together, and art, artist, artistic, artificial, inert, arm, army, disarm, alarm, harmony, harmonious, article, arthritis and aristocracy, with order, reason, read and rite as debated members.",
}
ROOTS = [LEG, HAP, DEUK, SEM, MED, LEUK, PER, SIGN, STEG, FORM, AUG, SKRIBH, SPEK, GHEND, GNO, SKEI, AR]


# ------------------------------------------------------------------ hope
# Made 2 December 2026, when Dante asked for a word flow for hope. A base family, as hap is. The history is from
# Etymonline (hope, read that day: Old English hopian and late Old English hopa, "a word of unknown origin", found only in
# the North Sea Germanic languages) and the Middle English Dictionary (hope n.1, from Old English hopa). Etymonline
# doesn't connect hope with hop, so the page doesn't either. The spelling lesson is the site's own: steps 9 and 15.
class LazyFlow:
    """A word flow drawn when the page is written, not when this file is read (matrix imports roots)."""
    def __init__(self, base, sums): self.base, self.sums = base, sums
    def __str__(self):
        import matrix
        return matrix.build(self.base, self.sums, label=self.base, up="../")


HOPE = {
    "slug": "hope", "root": "hope", "gloss": "to trust, to wish", "kind": "a base family",
    "h1_s": "hope: the e that stays and the e that goes",
    "lead": "To trust that something good will come, or to wish for it. Old English had the verb <i>hopian</i> and, late, the noun <i>hopa</i>. "
            "Etymonline calls it a word of unknown origin. It is found in the languages around the North Sea, such as Frisian and Dutch, "
            "and German borrowed it from them. Every word in the family is built on the one base, <b>hope</b>. Whether its silent e stays depends on what comes next.",
    "drawn": ("hope", "hope, marked: the e reaches back over the p to the o"),
    "sources": [("Etymonline: <i>hope</i> (v.) and (n.), and <i>hopeful</i>", "https://www.etymonline.com/word/hope"),
                ("Merriam-Webster, <i>unhopeful</i>: not hopeful", "https://www.merriam-webster.com/dictionary/unhopeful"),
                ("<i>Middle English Dictionary</i>, <i>h&omacr;pe</i> n.(1), from Old English <i>hopa</i>",
                 "https://quod.lib.umich.edu/m/middle-english-dictionary/dictionary/MED21163")],
    "flow_sub": "Every word in the family on one base. Tap parts to build a word, or tap a word to light its path. Before -ing and -ed the e drops, shown as hop(e).",
    "spell_h": "One base: the e stays or goes",
    "spell_sub": "The e of <b>hope</b> reaches back over the p and makes the o say its name (<a href=\"../steps/09.html\">step 9</a>). "
                 "Before an ending that starts with a vowel, the e drops and the ending&rsquo;s vowel takes over its job (<a href=\"../steps/15.html\">step 15</a>). "
                 "Before an ending that starts with a consonant, nothing could do the job, so the e stays.",
    "spell_drawn": [("hoping", "hop(e) + ing: the i reaches back"), ("hopeful", "hope + ful: the e stays"),
                    ("hopping", "hop + p + ing: no e, so the p doubles")],
    "fam_sub": "Each word with its parts and what it means, grouped by what comes after <i>hope</i>.",
    "branches": [
        ("On its own", "<b>hope</b>: the silent e marks the o as long.", [
            ("hope", ["hope"], "hope", "a wish or trust that something good will come; to wish for it"),
        ]),
        ("Before a vowel", "<b>hop(e)</b>: the e drops, and the vowel of the ending reaches back to the o.", [
            ("hoping", ["hop(e)", "ing"], "hope", "wishing, trusting"),
            ("hoped", ["hop(e)", "ed"], "hope", "wished, trusted"),
        ]),
        ("Before a consonant", "<b>hope</b>: the ending can&rsquo;t reach back, so the e stays and keeps its job.", [
            ("hopes", ["hope", "s"], "hope", "more than one hope; wishes"),
            ("hopeful", ["hope", "ful"], "hope", "full of hope"),
            ("hopefully", ["hope", "ful", "ly"], "hope", "in a hopeful way"),
            ("hopefulness", ["hope", "ful", "ness"], "hope", "the state of being hopeful"),
            ("unhopeful", ["un", "hope", "ful"], "hope", "not hopeful (Merriam-Webster)"),
            ("hopeless", ["hope", "less"], "hope", "without hope"),
            ("hopelessly", ["hope", "less", "ly"], "hope", "in a hopeless way"),
            ("hopelessness", ["hope", "less", "ness"], "hope", "the state of being without hope"),
        ]),
    ],
    # (id, heading, its paragraphs, words drawn under it as (word, caption))
    "extra": [
        ("hop", "Hope and hop",
         ["<i>Hop</i> has no e to drop. Its o is short, kept short by the p after it. Before -ing the p doubles, so the i "
          "can&rsquo;t reach the o: hop + p + ing. <i>Hope</i> drops its e instead: hop(e) + ing. <i>Hopping</i> and <i>hoping</i> differ by one "
          "letter, the second p. The word study <a href=\"../studies/hope.html\">Hop, hope</a> "
          "takes learners through it."],
         [("hopping", "hop + p + ing"), ("hoping", "hop(e) + ing")],
         LazyFlow("hop", [("hop", ["hop"]), ("hopper", ["hop+p", "-er"])])),
        ("ful", "Full and -ful",
         ["The suffix of <i>hopeful</i> is spelled with one l, though the word <i>full</i> has two. In <i>hopefully</i> the "
          "l of -ful meets the l of -ly at a seam, and both stay: hope + ful + ly."],
         [("hopefully", "hope + ful + ly")]),
    ],
    "students": ["hope", "hoping", "hopeful", "hopeless"],
    "s_lead": "These words come from <b>hope</b>. It means to wish for something good.",
    "s_pair": [("hoping", "The e is gone."), ("hopeful", "The e stays.")],
    "s_paras": ["<b>hop(e) + ing</b>: the i does the e&rsquo;s job.",
                "<b>hope + ful</b>: the f can&rsquo;t do it, so the e stays.",
                "<b>hop + p + ing</b> is a different word: <i>hopping</i>."],
    "uc": "made 2 December 2026. The history is from Etymonline and the Middle English Dictionary. Etymonline gives no link "
          "with <i>hop</i>, and the page claims none.",
    "label": "Base family: hope",
    "desc": "The base hope and its family: hoping, hoped, hopeful, unhopeful, hopefully, hopeless, hopelessness, and why the e stays in some and goes in others.",
}
ROOTS = ROOTS + [HOPE]

# ------------------------------------------------------------------ code
# Made 4 December 2026, when Dante asked whether there was a flow for code. A base family, as hope is. The history is
# from Etymonline (code, codicil) and Merriam-Webster (code, decode, encode, codify), all read that day. Etymonline
# reports de Vaan's Proto-Italic and Indo-European forms; de Vaan himself was not read, and Watkins 2011 has no root for
# code in our list, so the page says who says what and claims no more. Recode was left out: no entry for it was checked.
CODE = {
    "slug": "code", "root": "code", "gloss": "a set of laws; a set of signs", "kind": "a base family",
    "h1_s": "code: tree trunk, book, laws, signs",
    "lead": "A set of laws, and later a set of signs that stand for something else. English took <i>code</i> from French about 1300, "
            "for a book of laws. The French word came from Latin <i>codex</i>, earlier <i>caudex</i>: a tree trunk, then a book made of "
            "wooden tablets (Etymonline). The sense of a cipher or set of signals is from 1808, and the computer sense from 1946. "
            "Every word in the family is built on the one base, <b>code</b>. Whether its silent e stays depends on what comes next.",
    "drawn": ("code", "code, marked: the e reaches back over the d to the o"),
    "sources": [("Etymonline: <i>code</i> (n.) and (v.)", "https://www.etymonline.com/word/Code"),
                ("Etymonline: <i>codicil</i>", "https://www.etymonline.com/word/codicil"),
                ("Merriam-Webster, <i>code</i>: with <i>coder</i>, <i>codable</i> and <i>codeless</i>", "https://www.merriam-webster.com/dictionary/Coder"),
                ("Merriam-Webster, <i>decode</i>: first known use 1896", "https://www.merriam-webster.com/dictionary/decode"),
                ("Merriam-Webster, <i>encode</i>: first known use about 1919", "https://www.merriam-webster.com/dictionary/Encoders"),
                ("Merriam-Webster, <i>codify</i>: code + -ify, 1825", "https://www.merriam-webster.com/dictionary/codify")],
    "flow_sub": "Every word in the family on one base. Tap parts to build a word, or tap a word to light its path. Before a vowel the e drops, shown as cod(e).",
    "spell_h": "One base: the e stays or goes",
    "spell_sub": "The e of <b>code</b> reaches back over the d and makes the o say its name (<a href=\"../steps/09.html\">step 9</a>). "
                 "Before an ending that starts with a vowel, the e drops and the ending&rsquo;s vowel takes over its job (<a href=\"../steps/15.html\">step 15</a>). "
                 "Before an ending that starts with a consonant, the e stays. A prefix changes nothing: de + code, en + code.",
    "spell_drawn": [("coding", "cod(e) + ing: the i reaches back"), ("codes", "code + s: the e stays"),
                    ("decoder", "de + cod(e) + er")],
    "fam_sub": "Each word with its parts and what it means, grouped by what is joined to <i>code</i>.",
    "branches": [
        ("On its own", "<b>code</b>: the silent e marks the o as long.", [
            ("code", ["code"], "code", "a set of laws or rules; a set of signs that stand for letters, words or instructions; to put into such signs"),
        ]),
        ("Before a vowel", "<b>cod(e)</b>: the e drops, and the vowel of the ending reaches back to the o.", [
            ("coding", ["cod(e)", "ing"], "code", "putting into code; writing instructions for a computer"),
            ("coded", ["cod(e)", "ed"], "code", "put into code"),
            ("coder", ["cod(e)", "er"], "code", "one who codes"),
            ("codable", ["cod(e)", "able"], "code", "able to be coded (Merriam-Webster)"),
            ("codify", ["cod(e)", "ify"], "code", "to set rules or laws in order, as one body"),
        ]),
        ("Before a consonant", "<b>code</b>: the ending can&rsquo;t reach back, so the e stays and keeps its job.", [
            ("codes", ["code", "s"], "code", "more than one code; puts into code"),
            ("codeless", ["code", "less"], "code", "without a code (Merriam-Webster)"),
        ]),
        ("After a prefix", "<b>de-</b> undoes it and <b>en-</b> puts into it. The base keeps its spelling.", [
            ("decode", ["de", "code"], "code", "to turn a coded message back into plain words; to work out what written signs stand for"),
            ("decodes", ["de", "code", "s"], "code", "turns back from code"),
            ("decoded", ["de", "cod(e)", "ed"], "code", "turned back from code"),
            ("decoding", ["de", "cod(e)", "ing"], "code", "turning back from code"),
            ("decoder", ["de", "cod(e)", "er"], "code", "one who decodes, or a thing that does"),
            ("decodable", ["de", "cod(e)", "able"], "code", "able to be decoded; of a text, made of words a learner has the letters and sounds to read"),
            ("encode", ["en", "code"], "code", "to put into code"),
            ("encoded", ["en", "cod(e)", "ed"], "code", "put into code"),
            ("encoding", ["en", "cod(e)", "ing"], "code", "putting into code"),
            ("encoder", ["en", "cod(e)", "er"], "code", "one who encodes, or a thing that does"),
        ]),
    ],
    "extra": [
        ("codex", "Codex and codicil",
         ["Two words came straight from the Latin and are not built on the English base. A <i>codex</i> is an old book in "
          "manuscript. A <i>codicil</i> is a writing added to a will, from Latin <i>codicillus</i>, a small writing tablet "
          "(Etymonline). They show the older spelling of the family: <b>cod</b> with no e, and in <i>codicil</i> a short o."],
         []),
        ("codify", "Codify: the o can be short",
         ["Merriam-Webster gives <i>codify</i> two ways, first with the short o of <i>cod</i> and then with the long o of "
          "<i>code</i>. The spelling is the same either way: cod(e) + ify. It is drawn here without marks until one "
          "way of saying it is chosen."],
         []),
        ("pie", "Before Latin",
         ["Etymonline reports the reconstruction of Michiel de Vaan: Latin <i>caudex</i> from Proto-Italic <i>*kaud-ek-</i>, "
          "from an Indo-European root <i>*kehu-d-</i>, &ldquo;cleaved, separate&rdquo;. A tree trunk is wood that has been split. "
          "De Vaan&rsquo;s own dictionary was not read for this page. Watkins 2011 gives no root for <i>code</i> in the list this "
          "site uses, so the family is drawn on the English base."],
         []),
    ],
    "students": ["code", "coding", "codes", "decode"],
    "s_lead": "These words come from <b>code</b>. A code is a set of signs.",
    "s_pair": [("coding", "The e is gone."), ("codes", "The e stays.")],
    "s_paras": ["<b>cod(e) + ing</b>: the i does the e&rsquo;s job.",
                "<b>code + s</b>: the s can&rsquo;t do it, so the e stays.",
                "<b>de + code</b>: to decode is to work out the signs."],
    "uc": "made 4 December 2026. The history is from Etymonline and Merriam-Webster. The Indo-European root is de Vaan&rsquo;s, "
          "as Etymonline reports it, and has not been checked in his dictionary or in the Oxford English Dictionary.",
    "label": "Base family: code",
    "desc": "The base code and its family: codes, coded, coding, coder, decode, decoder, encode and codify, and why the e stays in some and goes in others.",
}
ROOTS = ROOTS + [CODE]


# ------------------------------------------------------------------ *sta-: to stand (2 December 2026)
# Dante asked for a flow for stand under *sta-. Watkins 1985, sta-, read that day, is the source for every group: II.1
# (Old English standan: stand, understand), II.5 (Old English stede: stead), I.3 (Latin stare, status, statuere:
# station, stature, statute, constant, distant, instant, substance, circumstance, constitute, institute, substitute,
# destitute, arrest, contrast, cost, obstacle, rest, superstition), II.8 (status: state, statistics), II.9 and II.10
# (stable, establish), III.1 (Latin sistere: assist, consist, exist, insist, persist, resist; Greek histanai: system,
# ecstasy), III.3 (post), IV.3 (restore, store) and VIII (steer, starboard). The spellings as bases (stand, stat, stant,
# stance, stitute, sist, stead) and the sums are ours. Latin stantem is the stem of stans, standing: our reading, from
# the forms Watkins gives (stare, status), is that stant and stance are that stem with -ant and -ance; we keep stant and
# stance whole as bases, so a learner sees one part, and note the -ant and -ance pairs of step 44.
STA_ROADS = [
    ("Old English <i>standan</i>", "to stand", [("stand", "stand")]),
    ("Old English <i>stede</i>", "a place", [("stead", "stead")]),
    ("Latin <i>st&amacr;re</i>, <i>status</i>", "to stand; a standing, a condition", [("stat", "stat, state"), ("stant", "stant, stance")]),
    ("Latin <i>statuere</i>", "to set up, to make stand", [("stitute", "stitute")]),
    ("Latin <i>sistere</i>", "to set, to stop, to stand", [("sist", "sist")]),
]
STA_CLUSTERS = [
    {"key": "stand", "label": "stand", "spells": ["stand"], "head": "to stand",
     "road": "Old English <i>standan</i>, to stand (Watkins 2011)",
     "note": "The English word itself. <i>Understand</i> was Old English <i>understandan</i>, to stand under: to know (Watkins 2011)."
             " <i>Standard</i> did not come down from <i>standan</i>. Merriam-Webster gives it as Anglo-French <i>estandard</i>, a banner, a word of Germanic origin that is akin to <i>standan</i>.",
     "groups": [
         [("stand", ["stand"], "be upright on your feet; put something upright"),
          ("standing", ["stand", "-ing"], "upright; staying in place"),
          ("standstill", ["stand", "still"], "a stop, with no movement")],
         [("understand", ["under-", "stand"], "know what something means"),
          ("understanding", ["under-", "stand", "-ing"], "the knowledge of what something means"),
          ("misunderstand", ["mis-", "under-", "stand"], "get the meaning wrong"),
          ("withstand", ["with-", "stand"], "stand up against; hold out against")],
         [("standard", None, "a level used to measure things; from Old French <i>estandard</i>, a rallying place", "stand")],
     ]},
    {"key": "stead", "label": "stead", "spells": ["stead"], "head": "a place",
     "road": "Old English <i>stede</i>, a place (Watkins 2011)",
     "note": "A stead is a place, a place where something stands. <i>Instead</i> is in + stead: in the place of.",
     "groups": [
         [("stead", ["stead"], "a place, a role: in her stead"),
          ("instead", ["in-", "stead"], "in place of something else"),
          ("steady", ["stead", "-y"], "firm in its place; not shaking"),
          ("unsteady", ["un-", "stead", "-y"], "not steady"),
          ("homestead", ["home", "stead"], "a house and its land")],
     ]},
    {"key": "stat", "label": "stat, state", "spells": ["stat", "state"], "head": "a standing; a condition",
     "road": "Latin <i>st&amacr;re</i>, to stand, its past form <i>status</i>, and <i>stat&umacr;ra</i>, height (Watkins 2011)",
     "note": "A station is a place where something stands. A state was first a condition, the way something stands.",
     "groups": [
         [("station", ["stat", "-ion"], "a place where something stops or stands"),
          ("stationary", ["stat", "-ion", "-ary"], "not moving"),
          ("stature", ["stat", "-ure"], "height; how much someone is looked up to"),
          ("statue", None, "a standing figure of stone, metal or wood", "stat"),
          ("statute", None, "a law that is set down", "stat")],
         [("state", ["state"], "how something is; a country, or a part of one"),
          ("statement", ["state", "-ment"], "something said or written"),
          ("estate", None, "a large piece of land with a house; everything a person owns", "state")],
     ]},
    {"key": "stant", "label": "stant, stance", "spells": ["stant", "stance"], "head": "standing",
     "road": "Latin <i>st&amacr;re</i>, to stand, with its forms <i>stans</i>, <i>stantis</i>, standing (Watkins 2011)",
     "note": "The same base with -ant or -ance, as on <a href=\"../steps/44.html\">step 44</a>: <i>distant</i> describes, <i>distance</i> names. "
             "In <i>distant</i> and <i>distance</i> the prefix <i>dis-</i> lost its s before the s of the base: di(s).",
     "groups": [
         [("distant", ["di-", "stant"], "far away"),
          ("distance", ["di-", "stance"], "how far it is from one place to another")],
         [("instant", ["in-", "stant"], "a very short time; happening at once"),
          ("instance", ["in-", "stance"], "an example")],
         [("constant", ["con-", "stant"], "staying the same; going on all the time"),
          ("substance", ["sub-", "stance"], "what a thing is made of"),
          ("circumstance", ["circum-", "stance"], "a fact about what is going on around something"),
          ("stance", ["stance"], "a way of standing; a view on something")],
     ]},
    {"key": "stitute", "label": "stitute", "spells": ["stitute"], "head": "to set up, to make stand",
     "road": "Latin <i>statuere</i>, to set up, to make stand, which after a prefix became <i>-stituere</i> (Watkins 2011)",
     "note": "After a prefix the a of the Latin verb became i: <i>statuere</i>, <i>constituere</i>. So the English part is stitute.",
     "groups": [
         [("institute", ["in-", "stitute"], "set up; a place set up for study"),
          ("institution", ["in-", "stitut(e)", "-ion"], "something set up, such as a school or a bank"),
          ("constitute", ["con-", "stitute"], "make up, form"),
          ("constitution", ["con-", "stitut(e)", "-ion"], "the laws that set up how a country works; how a body is made up"),
          ("substitute", ["sub-", "stitute"], "someone or something put in place of another"),
          ("destitute", ["de-", "stitute"], "without money or a home: at first, left alone")],
     ]},
    {"key": "sist", "label": "sist", "spells": ["sist"], "head": "to set, to stand",
     "road": "Latin <i>sistere</i>, to set, to stop, to stand (Watkins 2011)",
     "note": "In <i>exist</i> the x of ex- takes in the s of sist, as in <i>expect</i>: ex + (s)ist.",
     "groups": [
         [("assist", ["as-", "sist"], "help: at first, stand by"),
          ("assistant", ["as-", "sist", "-ant"], "a helper"),
          ("consist", ["con-", "sist"], "be made up of"),
          ("consistent", ["con-", "sist", "-ent"], "always the same")],
         [("insist", ["in-", "sist"], "say firmly; not give in"),
          ("persist", ["per-", "sist"], "keep going, though it is hard"),
          ("persistent", ["per-", "sist", "-ent"], "keeping on; not giving up"),
          ("resist", ["re-", "sist"], "stand against; push back"),
          ("resistance", ["re-", "sist", "-ance"], "a pushing back against something")],
         [("exist", ["ex-", "(s)ist"], "be; be real"),
          ("existence", ["ex-", "(s)ist", "-ence"], "the state of being real")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins 2011 lists all these under *sta-, through Latin, Greek and Old English",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part. <i>Astatine</i> is from Greek <i>astatos</i>, unstable: <i>a-</i>, not, and <i>statos</i>, standing (Etymonline). The element was named in 1947 because no form of it lasts. It is on the <a href=\"../elements.html\">table of the elements</a>."
             " Merriam-Webster says <i>stem</i> is probably akin to the Greek verb for setting and standing.",
     "groups": [
         [("stable", None, "steady, not likely to fall; a building for horses: Latin <i>stabilis</i>, <i>stabulum</i>", ""),
          ("establish", None, "set up firmly: from Latin <i>stabilis</i>", ""),
          ("obstacle", None, "something that stands in the way", ""),
          ("system", None, "parts set up to work together: from Greek", ""),
          ("static", None, "standing still, not changing: from Greek", "")],
         [("stool", None, "a seat with no back: Old English <i>st&omacr;l</i>", ""),
          ("stem", None, "the main stalk of a plant: Old English <i>stefn</i>", ""),
          ("steed", None, "a horse: Old English <i>st&emacr;da</i>", ""),
          ("astatine", None, "an element that has no lasting form", "stat")],
     ]},
]
STA_SURPRISE = [("cost, rest, arrest, contrast, obstacle and superstition", "listed under Latin <i>st&amacr;re</i>, to stand (Watkins 2011)"),
                ("post", "a post in the ground: Latin <i>postis</i>, that which stands before (Watkins 2011)"),
                ("restore", "Latin <i>restaur&amacr;re</i>, to restore, rebuild (Watkins 2011)"),
                ("steer and starboard", "Old English <i>st&imacr;eran</i>, to steer, and <i>st&emacr;or</i>, a steering (Watkins 2011)")]
for _k, _v in {
    "stand": "stand: Old English <i>standan</i>",
    "stead": "a place: Old English <i>stede</i>",
    "stat": "a standing: Latin <i>status</i>",
    "state": "a condition, a standing: Latin <i>status</i>",
    "stant": "standing: Latin <i>stans</i>, <i>stantis</i>",
    "stance": "a standing: from Latin <i>stans</i>, standing",
    "stitute": "set up, make stand: Latin <i>-stituere</i>, from <i>statuere</i>",
    "sist": "set, stand: Latin <i>sistere</i>",
}.items():
    ROOT_PARTS.setdefault(_k, _v)
for _k, _v in {"under-": "under, among", "with-": "against, back",
               "still": "not moving", "home": "the place where you live"}.items():
    PARTS.setdefault(_k, _v)
STA = {
    "slug": "sta", "root": "*sta-", "gloss": "to stand", "kind": "a root family",
    "h1_s": "*sta- means &lsquo;to stand&rsquo;",
    "lead": "*sta- is a reconstructed root meaning to stand, with words for a place or a thing that stands (Watkins 2011). "
            "English has it in its own word <i>stand</i>, and in <i>instead</i>, where a stead is a place. Latin built <i>st&amacr;re</i>, to stand, "
            "<i>statuere</i>, to set up, and <i>sistere</i>, to set: they give <i>station</i>, <i>distant</i>, <i>institute</i> and <i>assist</i>.",
    "watkins": "sta-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>st&amacr;-</i>.",
    "drawn": ("understand", "understand, marked: under + stand"),
    "sources": [WSRC("sta-"), ("Etymonline, <i>astatine</i>: Greek <i>astatos</i>, unstable, from <i>a-</i> and <i>statos</i>, and the root", "https://www.etymonline.com/word/astatine")],
    "mw_sources": [
        ("Merriam-Webster, <i>standard</i>", "https://www.merriam-webster.com/dictionary/standard"),
        ("Merriam-Webster, <i>stem</i>", "https://www.merriam-webster.com/dictionary/stem")],
    "roads": STA_ROADS, "clusters": STA_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("hidden", "Cost, rest, post and steer: the root worn down",
         ["Watkins (2011) puts these under *sta- too. The root is in them, but worn down or joined so it no longer looks like a part."] +
         ["<i>" + w + "</i>: " + why + "." for w, why in STA_SURPRISE], []),
        ("vowel", "One root, many vowels",
         ["The root has a long a in Latin <i>st&amacr;re</i> and a short a in <i>stand</i>. It has no vowel at all in <i>sistere</i>, "
          "where the st is doubled at the front: si + st. Watkins (2011) gives each of these as a form of the root. "
          "So <i>stand</i>, <i>state</i>, <i>assist</i> and <i>institute</i> share a root, though no one vowel runs through them."],
         [("stand", ""), ("state", ""), ("assist", "as + sist")]),
    ],
    "students": ["stand", "understand", "instead", "station", "distant", "assist"],
    "s_lead": "These words come from an old root that means <i>to stand</i>.",
    "s_pair": [("stand", "Be upright."), ("instead", "In the place of.")],
    "s_paras": ["<b>under + stand</b>: know what something means.",
                "<b>in + stead</b>: a stead is a place.",
                "<b>di(s) + stant</b>: standing apart, far away.",
                "<b>as + sist</b>: stand by someone and help."],
    "uc": "made 2 December 2026 from Watkins 2011, <i>st&amacr;-</i>. Next: sources beside Watkins for <i>statue</i>, <i>statute</i> and <i>estate</i>.",
    "label": "Root family: *sta-",
    "desc": "A family of stand: the root *sta-, to stand, and stand, understand, instead, steady, station, state, distant, instant, substance, institute, substitute, assist, exist and resist.",
}
ROOTS = ROOTS + [STA]


# ------------------------------------------------------------------ *gena-: to give birth (2 December 2026)
# Dante asked for a flow for nature and its root. Watkins 1985, gena-, read that day, is the source: 12 (Latin nasci,
# earlier gnasci, past participle natus, to be born: nature, nation, native, natal, innate, cognate), 3 (Latin genus,
# gener-, race, kind: gender, general, generate, generic, generous, degenerate), 1 and 2 (Old English cyn, kin; cyning,
# king; gecynd, kind, both the noun and the adjective; Old High German kind, child: kindergarten), 2d (Latin gens:
# gentle, genteel, gentile), 4 (genius, ingenious, engine), 7 (germ), 8 (genesis), 11 (pregnant). The spellings as
# bases and the sums are ours. -ure in nature follows the site's lecture and stature: nat + ure.
GENE_ROADS = [
    ("Latin <i>n&amacr;sc&imacr;</i>, <i>n&amacr;tus</i>", "to be born", [("nat", "nat, nate")]),
    ("Latin <i>genus</i>, <i>generis</i>", "race, kind", [("gener", "gener")]),
    ("Old English <i>cyn</i>, <i>gecynd</i>", "family, kin; origin, kind", [("kin", "kin, kind, king")]),
    ("Greek <i>-gen&emacr;s</i>", "born of", [("gen", "gen")]),
]
GENE_CLUSTERS = [
    {"key": "nat", "label": "nat, nate", "spells": ["nat", "nate"], "head": "born",
     "road": "Latin <i>n&amacr;sc&imacr;</i>, to be born, earlier <i>gn&amacr;sc&imacr;</i>, and its past form <i>n&amacr;tus</i>, born (Watkins 2011)",
     "note": "Nature is what a thing is born with: how it is from the start. A nation was first a people born of one stock, and a native is someone born in a place.",
     "groups": [
         [("nature", ["nat", "-ure"], "the world of plants, animals and land; what something is like from the start"),
          ("natural", ["nat", "-ur(e)", "-al"], "made by nature, not by people; as you would expect"),
          ("naturally", ["nat", "-ur(e)", "-al", "-ly"], "in a natural way; of course"),
          ("unnatural", ["un-", "nat", "-ur(e)", "-al"], "not natural; strange"),
          ("supernatural", ["super-", "nat", "-ur(e)", "-al"], "beyond what nature can explain"),
          ("naturalist", ["nat", "-ur(e)", "-al", "-ist"], "someone who studies plants and animals")],
         [("nation", ["nat", "-ion"], "a country and its people"),
          ("national", ["nat", "-ion", "-al"], "of a whole nation"),
          ("international", ["inter-", "nat", "-ion", "-al"], "between nations"),
          ("nationality", ["nat", "-ion", "-al", "-ity"], "the nation a person belongs to")],
         [("native", ["nat", "-ive"], "born in a place; someone born there"),
          ("natal", ["nat", "-al"], "to do with birth"),
          ("prenatal", ["pre-", "nat", "-al"], "before birth"),
          ("innate", ["in-", "nate"], "there from birth, not learned")],
     ]},
    {"key": "gener", "label": "gener", "spells": ["gener"], "head": "race, kind",
     "road": "Latin <i>genus</i>, race, kind, with the stem <i>gener-</i> (Watkins 2011)",
     "note": "A genus is a kind or a family. To generate is to bring a new one into being, and a generation is the people born at about one time.",
     "groups": [
         [("generate", ["gener", "-ate"], "make, bring into being"),
          ("generation", ["gener", "-at(e)", "-ion"], "the people born at about the same time; the making of something"),
          ("generator", ["gener", "-at(e)", "-or"], "a machine that makes power"),
          ("degenerate", ["de-", "gener", "-ate"], "become worse"),
          ("regenerate", ["re-", "gener", "-ate"], "grow again; make new")],
         [("general", ["gener", "-al"], "for most people or things; an army officer of high rank"),
          ("generally", ["gener", "-al", "-ly"], "most of the time"),
          ("generous", ["gener", "-ous"], "glad to give"),
          ("generic", ["gener", "-ic"], "of a whole kind; not a brand name")],
         [("gender", None, "being female, male or another identity; in grammar, a class of nouns. Through Old French <i>gendre</i>", "gener")],
     ]},
    {"key": "kin", "label": "kin, kind, king", "spells": ["kin", "kind", "king"], "head": "family; kind",
     "road": "Old English <i>cyn</i>, family, kin, and <i>gecynd</i>, origin, kind (Watkins 2011)",
     "note": "English kept its own words from the root. <i>Kind</i> is two words: a sort (what kind?) and gentle (be kind). Watkins traces both to the root. A king was first, by his account, a son of the royal kin.",
     "groups": [
         [("kin", ["kin"], "family"),
          ("kinship", ["kin", "-ship"], "the tie between family members; a close bond")],
         [("kind", ["kind"], "a sort or type; gentle and caring"),
          ("kindness", ["kind", "-ness"], "the act of being kind"),
          ("unkind", ["un-", "kind"], "not kind"),
          ("mankind", ["man", "kind"], "all people"),
          ("humankind", ["hum", "-an", "kind"], "all people")],
         [("king", ["king"], "a man who rules a country"),
          ("kingdom", ["king", "-dom"], "a country ruled by a king or queen")],
     ]},
    # 21 December 2026, Dante: once the elements' sources are tight, "let's integrate these into our existing families".
    {"key": "gen", "label": "gen", "spells": ["gen"], "head": "born of; in chemistry, maker",
     "road": "Greek <i>-gen&emacr;s</i>, born of, through French <i>-g&egrave;ne</i> (Etymonline, <i>-gen</i>)",
     "note": "Three gases end in <i>gen</i>. French chemists named them in the late 1700s: <i>oxygen</i> in 1777, <i>hydrogen</i> in 1787 and <i>nitrogen</i> in 1790 (Etymonline). "
             "They used <i>-g&egrave;ne</i> to mean a thing that produces, so hydrogen is the water-maker. Greek <i>-gen&emacr;s</i> meant born of, "
             "and Etymonline says the chemists&rsquo; sense probably comes from a misreading of it. The three are on the <a href=\"../elements.html\">table of the elements</a>.",
     "groups": [
         [("hydrogen", None, "the gas that makes water when it burns: Greek <i>hyd&omacr;r</i>, water", "gen"),
          ("oxygen", None, "the gas we breathe, once thought to make acids: Greek <i>oxys</i>, sharp, acid", "gen"),
          ("nitrogen", None, "the gas that makes up most of the air: Greek <i>nitron</i>, native soda", "gen")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins 2011 lists all these under *gena-",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part.",
     "groups": [
         [("gentle", None, "soft and kind: Latin <i>gens</i>, a clan", ""),
          ("genius", None, "a person of great skill; at first a spirit born with you", ""),
          ("engine", None, "a machine that makes things move: Latin <i>ingenium</i>, inborn skill", ""),
          ("genesis", None, "a beginning: from Greek", "")],
         [("germ", None, "a tiny living thing; a seed or bud: Latin <i>germen</i>, through French <i>germe</i> (OED)", ""),
          ("pregnant", None, "carrying a baby before birth: Latin <i>praegn&amacr;s</i>", ""),
          ("cognate", None, "born of the same family: Latin <i>co-</i> + <i>gn&amacr;tus</i>, which kept the g", ""),
          ("kindergarten", None, "a class before grade one: German <i>Kinder</i>, children, + <i>Garten</i>, garden", "")],
     ]},
]
for _k, _v in {"nat": "born: Latin <i>n&amacr;tus</i>", "nate": "born: Latin <i>n&amacr;tus</i>",
               "gener": "race, kind: Latin <i>genus</i>, <i>generis</i>", "kin": "family: Old English <i>cyn</i>", "gen": "born of; maker: Greek <i>-gen&emacr;s</i>",
               "kind": "a sort; gentle: Old English <i>gecynd</i>", "king": "a ruler: Old English <i>cyning</i>"}.items():
    ROOT_PARTS.setdefault(_k, _v)
for _k, _v in {"-ship": "the state of being", "-dom": "the state or place of", "man": "a person", "human": "a person", "inter-": "between"}.items():
    PARTS.setdefault(_k, _v)
GENE = {
    "slug": "gene", "root": "*gena-", "gloss": "to give birth", "kind": "a root family",
    "h1_s": "*gena- means &lsquo;to give birth&rsquo;",
    "lead": "*gena- is a reconstructed root meaning to give birth, beget, with words for families and kinds (Watkins 2011). "
            "Latin built <i>n&amacr;tus</i>, born, which gives <i>nature</i>, <i>nation</i> and <i>native</i>, and <i>genus</i>, a kind, "
            "which gives <i>general</i> and <i>generate</i>. English kept its own words from the root: <i>kin</i>, <i>kind</i> and <i>king</i>.",
    "watkins": "gena-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>gen&#601;-</i>.",
    "drawn": ("nature", "nature, marked: nat + ure"),
    "sources": [WSRC("gena-"),
                ("Etymonline, <i>-gen</i>: the ending of <i>hydrogen</i>, <i>oxygen</i> and <i>nitrogen</i>, from Greek <i>-gen&emacr;s</i> and the root", "https://www.etymonline.com/word/-gen"),
                ("Etymonline, <i>hydrogen</i>: coined in French in 1787; <i>oxygen</i>, 1777, and <i>nitrogen</i>, 1790, have their own entries", "https://www.etymonline.com/word/hydrogen")],
    "roads": GENE_ROADS, "clusters": GENE_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("g", "Nature, kind and the lost g",
         ["Latin first had <i>gn&amacr;sc&imacr;</i>, to be born, and lost the g: <i>n&amacr;sc&imacr;</i>, <i>n&amacr;tus</i>. "
          "The g is still there in <i>cognate</i>, co + gnatus, born together (Watkins 2011). So <i>nature</i> and <i>generate</i> "
          "share a root, though one starts with n and the other with g.",
          "In English the root&rsquo;s g became a k sound, which is why <i>kin</i> and <i>kind</i> start with k (Watkins 2011: Germanic <i>*kunjam</i>)."],
         [("nature", "nat + ure"), ("generate", "gener + ate"), ("kind", "")]),
    ],
    "students": ["nature", "natural", "nation", "native", "kind", "general"],
    "s_lead": "These words come from an old root that means <i>to be born</i>.",
    "s_pair": [("nature", "How a thing is from birth."), ("native", "Born in a place.")],
    "s_paras": ["<b>nat + ure</b>: nature.",
                "<b>nat + ur(e) + al</b>: the e drops before -al.",
                "<b>nat + ion</b>: a people born of one stock.",
                "<b>kind</b> is from the same root, with a k sound."],
    "uc": "made 2 December 2026 from Watkins 2011, <i>gen&#601;-</i>.",
    "label": "Root family: *gena-",
    "desc": "A family of nature: the root *gena-, to give birth, and nature, natural, nation, native, innate, generate, general, generous, kin, kind and king.",
}
ROOTS = ROOTS + [GENE]



# ------------------------------------------------------------------ 2 December 2026: seven root families and human
# Dante asked for families on the roots that reach the most words on the site (from the ranking of Watkins 2011 against
# the site's word list): *per-2, *sker-1 and *reg-, and the pointing, asking, counting and denying roots *to-, *kwo-,
# *oi-no- and *ne, because one and once are not decodable and the th- and wh- clusters mean something. The source for
# every group is the root's entry in Watkins 2011, read that day from the print text (its section numbers are given
# above each family). The spellings as bases and the sums are ours.

# *per-2, to lead, pass over. Watkins 2011, per-2: III.3 (Latin portare, to carry: portable, porter, export, import,
# important, report, sport, support, transport, deport), III.1b (Latin portus, harbour: port, passport, opportune),
# III.2 (Latin porta, gate: porch, portal), II.1a (Old English faran, to go on a journey: fare, warfare, wayfarer,
# welfare), II.3a (Old English ferian: ferry), III.1a (Old English ford), I.1 (Old Norse fjordhr: fjord).
PORT_ROADS = [
    ("Latin <i>port&amacr;re</i>", "to carry", [("port", "port")]),
    ("Latin <i>portus</i>, <i>porta</i>", "a harbour; a gate", [("port2", "port")]),
    ("Old English <i>faran</i>", "to travel", [("fare", "fare")]),
]
PORT_CLUSTERS = [
    {"key": "port", "label": "port: carry", "spells": ["port"], "head": "to carry",
     "road": "Latin <i>port&amacr;re</i>, to carry (Watkins 2011)",
     "note": "To export is to carry out, to import is to carry in, and to transport is to carry across. "
             "In <i>import</i> the prefix in- is spelled im- before the p, and in <i>support</i> sub- is spelled sup-, as on <a href=\"../steps/40.html\">step 40</a>.",
     "groups": [
         [("export", ["ex-", "port"], "send goods out to another country"),
          ("import", ["im-", "port"], "bring goods in from another country"),
          ("important", ["im-", "port", "-ant"], "mattering a lot"),
          ("importance", ["im-", "port", "-ance"], "the quality of mattering a lot")],
         [("report", ["re-", "port"], "tell about something that happened; a telling of it"),
          ("reporter", ["re-", "port", "-er"], "someone who gathers and tells the news"),
          ("support", ["sup-", "port"], "hold up; help"),
          ("supporter", ["sup-", "port", "-er"], "someone who helps or cheers for a person or team")],
         [("transport", ["trans-", "port"], "carry from one place to another"),
          ("deport", ["de-", "port"], "send someone out of a country"),
          ("portable", ["port", "-able"], "able to be carried"),
          ("porter", ["port", "-er"], "someone who carries bags")],
     ]},
    {"key": "port2", "label": "port: harbour, gate", "spells": ["port"], "head": "a harbour; a gate",
     "road": "Latin <i>portus</i>, harbour, and <i>porta</i>, gate (Watkins 2011)",
     "note": "The same spelling for two more Latin words from the root. A port is a harbour, where you pass through to land. A portal is a gate.",
     "groups": [
         [("port", ["port"], "a harbour; a town with one"),
          ("passport", ["pass", "port"], "a paper that lets you travel from one country to another"),
          ("portal", ["port", "-al"], "a doorway or gate")],
     ]},
    {"key": "fare", "label": "fare", "spells": ["fare"], "head": "to go, to get along",
     "road": "Old English <i>faran</i>, to travel, to get along (Watkins 2011)",
     "note": "English kept its own word from the root. To fare is to get along: how did you fare? A fare is what you pay for a trip.",
     "groups": [
         [("fare", ["fare"], "the money paid for a trip; to get along"),
          ("farewell", ["fare", "well"], "goodbye: go well"),
          ("welfare", ["wel(l)", "fare"], "health and happiness; help given to people in need"),
          ("warfare", ["war", "fare"], "the fighting of a war"),
          ("wayfarer", ["way", "far(e)", "-er"], "someone who travels on foot")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins 2011 lists all these under *per-2",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part."
             " Merriam-Webster builds Latin <i>opport&umacr;nus</i> on <i>portus</i>, harbour, and says its first sense was probably that of a wind blowing toward harbour.",
     "groups": [
         [("ford", None, "a shallow place to cross a river: Old English <i>ford</i>", ""),
          ("ferry", None, "a boat that carries people across water: Old English <i>ferian</i>, to transport", ""),
          ("fjord", None, "a long, narrow inlet of the sea: Norwegian <i>fiord</i> (OED), from Old Norse", "")],
         [("sport", None, "a game played for exercise or fun: short for <i>disport</i> (OED), which Watkins lists with Latin <i>port&amacr;re</i>", ""),
          ("porch", None, "a covered space at a door: Latin <i>porta</i>, gate", ""),
          ("opportunity", None, "a good chance: Latin <i>opport&umacr;nus</i>, from <i>portus</i>, harbour", "")],
     ]},
]
for _k, _v in {"port": "carry: Latin <i>port&amacr;re</i>; or a harbour, a gate: Latin <i>portus</i>, <i>porta</i>",
               "fare": "go, get along: Old English <i>faran</i>"}.items():
    ROOT_PARTS.setdefault(_k, _v)
for _k, _v in {"sup-": "under, up from under: Latin <i>sub-</i>, spelled <i>sup-</i> before p", "pass": "go by, go through",
               "well": "in a good way", "war": "fighting between countries or groups", "way": "a road or path"}.items():
    PARTS.setdefault(_k, _v)
PORT = {
    "slug": "port", "root": "*per-", "gloss": "to lead, to pass over", "kind": "a root family",
    "h1_s": "*per- means &lsquo;to lead, to pass over&rsquo;",
    "lead": "*per- is a reconstructed root meaning to lead, to pass over (Watkins 2011, <i>per-</i>2). Latin built <i>port&amacr;re</i>, to carry, "
            "which gives <i>export</i>, <i>import</i>, <i>report</i>, <i>support</i> and <i>transport</i>, and <i>portus</i>, a harbour, which gives <i>port</i>. "
            "English kept its own word from the root: <i>fare</i>, to go. Watkins numbers this root <i>per-</i>2. "
            "The *per- of <a href=\"per.html\">experiment</a> is a different root, <i>per-</i>3, to try.",
    "watkins": "per-2",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>per-</i>2.",
    "drawn": ("transport", "transport, marked: trans + port"),
    "sources": [WSRC("per-2")],
    "mw_sources": [
        ("Merriam-Webster, <i>opportune</i>", "https://www.merriam-webster.com/dictionary/opportune")],
    "roads": PORT_ROADS, "clusters": PORT_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("three", "One spelling, three Latin words",
         ["Watkins (2011) lists three Latin words from the root, all spelled port in English. "
          "They are <i>port&amacr;re</i>, to carry, <i>portus</i>, a harbour (first a passage), and <i>porta</i>, a gate. So <i>export</i> is carry out, a <i>port</i> is a harbour, "
          "and a <i>portal</i> is a gate. The meaning of port in a word comes from the word, not from the spelling.",
          "De Vaan (2008, p. 482) explains all three as crossing. <i>Porta</i> is what is crossed, <i>portus</i> a crossing, kin to English <i>ford</i> and Norse <i>fjord</i>. "
          "He takes <i>port&amacr;re</i>, to carry, from a word for a passage: to carry is to bring across."],
         [("export", "ex + port"), ("portal", "port + al")]),
    ],
    "students": ["port", "export", "import", "report", "support", "transport"],
    "s_lead": "These words come from an old root that means <i>to carry across</i>.",
    "s_pair": [("export", "Carry out."), ("import", "Carry in.")],
    "s_paras": ["<b>ex + port</b>: carry goods out.",
                "<b>im + port</b>: carry goods in.",
                "<b>trans + port</b>: carry across.",
                "<b>re + port</b>: carry the news back."],
    "uc": "made 2 December 2026 from Watkins 2011, <i>per-</i>2.",
    "label": "Root family: *per- (port)",
    "desc": "A family of port: the root *per-, to lead, to pass over, and export, import, important, report, support, transport, portable, port, passport, fare, farewell and welfare.",
}
ROOTS = ROOTS + [PORT]


# *sker-1, to cut. Watkins 2011, sker-1: I.1a (Old English sceran, to cut: shear), I.2b (Old English scearu, portion:
# share), I.4 (Old Norse skor, notch, tally: score), I.8a-c (Germanic *skurtaz: Old English scort, short; Old English
# scyrte, skirt, "cut piece": shirt; Old Norse skyrta, shirt: skirt), I.15 (Old English scora: shore), I.7 (shard),
# I.12 (Latin curtus, short: curt), I.10 (Latin caro, flesh: carnival), IV.1a (Old English scearp: sharp), IV.2
# (Old Norse skrap, skrapa: scrap, scrape), IV.4 (Old English scrybb: shrub).
SKER_ROADS = [
    ("Old English <i>sceran</i>, <i>scearu</i>", "to cut; a portion", [("share", "share, shear")]),
    ("Old English <i>scearp</i>", "sharp, cutting", [("sharp", "sharp")]),
    ("Old English <i>scort</i>, <i>scyrte</i>; Old Norse <i>skyrta</i>", "cut short; a cut piece", [("short", "short, shirt, skirt")]),
    ("Old Norse <i>skor</i>; Old English <i>scora</i>", "a notch; a shore", [("score", "score, shore")]),
]
SKER_CLUSTERS = [
    {"key": "share", "label": "share, shear", "spells": ["share", "shear", "shar"], "head": "to cut; a portion",
     "road": "Old English <i>sceran</i>, to cut, and <i>scearu</i>, a portion (Watkins 2011)",
     "note": "To shear is to cut. A share is a part cut off for someone.",
     "groups": [
         [("share", ["share"], "a part of something for one person; to give some of what you have"),
          ("shared", ["shar(e)", "-ed"], "given out in parts; used by more than one person"),
          ("sharing", ["shar(e)", "-ing"], "giving some of what you have to others"),
          ("shear", ["shear"], "cut with large blades"),
          ("shears", ["shear", "-s"], "large scissors")],
     ]},
    {"key": "sharp", "label": "sharp", "spells": ["sharp"], "head": "cutting",
     "road": "Old English <i>scearp</i>, sharp (Watkins 2011)",
     "note": "A sharp edge is one that cuts.",
     "groups": [
         [("sharp", ["sharp"], "having an edge or point that cuts well"),
          ("sharpen", ["sharp", "-en"], "make sharp"),
          ("sharpener", ["sharp", "-en", "-er"], "a tool that makes things sharp"),
          ("sharply", ["sharp", "-ly"], "in a sharp way; suddenly"),
          ("sharpness", ["sharp", "-ness"], "the quality of being sharp")],
     ]},
    {"key": "short", "label": "short, shirt, skirt", "spells": ["short", "shirt", "skirt"], "head": "cut short; a cut piece",
     "road": "Old English <i>scort</i>, cut, short, and <i>scyrte</i>, a cut piece; Old Norse <i>skyrta</i>, a shirt (Watkins 2011)",
     "note": "Short means cut off. A shirt and a skirt were each a cut piece of cloth. Watkins traces all three to one Germanic word.",
     "groups": [
         [("short", ["short"], "not long; not tall"),
          ("shorten", ["short", "-en"], "make shorter"),
          ("shortly", ["short", "-ly"], "soon; in a few words"),
          ("shortcut", ["short", "cut"], "a quicker way to get somewhere or do something"),
          ("shorts", ["short", "-s"], "short pants")],
         [("shirt", ["shirt"], "a piece of clothing for the top of the body"),
          ("undershirt", ["under-", "shirt"], "a shirt worn under another shirt"),
          ("skirt", ["skirt"], "a piece of clothing that hangs from the waist")],
     ]},
    {"key": "score", "label": "score, shore", "spells": ["score", "shore"], "head": "a notch; the edge of land",
     "road": "Old Norse <i>skor</i>, a notch, a tally; Old English <i>scora</i>, a shore (Watkins 2011)",
     "note": "A score was a notch cut to keep count. Watkins lists <i>shore</i>, the edge of the land, under the same root."
             " Merriam-Webster gives <i>shore</i> as Old English <i>scor</i> and says only &lsquo;perhaps&rsquo; for its link to <i>scieran</i>, to cut.",
     "groups": [
         [("score", ["score"], "the points in a game; to get a point"),
          ("scoreboard", ["score", "board"], "a board that shows the score"),
          ("underscore", ["under-", "score"], "draw a line under; show that something matters")],
         [("shore", ["shore"], "the land at the edge of a lake or sea"),
          ("seashore", ["sea", "shore"], "the land beside the sea"),
          ("ashore", ["a-", "shore"], "onto the shore")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins 2011 lists all these under *sker-1",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part.",
     "groups": [
         [("shard", None, "a sharp broken piece: Old English <i>sceard</i>, a cut", ""),
          ("scrap", None, "a small piece left over: Old Norse <i>skrap</i>", ""),
          ("scrape", None, "rub with something rough or sharp: Old Norse <i>skrapa</i>", ""),
          ("shrub", None, "a small bush: Old English <i>scrybb</i>", "")],
         [("curt", None, "short and rude: Latin <i>curtus</i>, short", ""),
          ("carnival", None, "a fair or festival: Italian <i>carnevale</i> (OED), from Latin <i>car&omacr;</i>, flesh", "")],
     ]},
]
for _k, _v in {"share": "a portion: Old English <i>scearu</i>", "shar": "a portion: <i>share</i> with its e dropped",
               "shear": "cut: Old English <i>sceran</i>", "sharp": "cutting: Old English <i>scearp</i>",
               "short": "cut short: Old English <i>scort</i>", "shirt": "a cut piece of cloth: Old English <i>scyrte</i>",
               "skirt": "a cut piece of cloth: Old Norse <i>skyrta</i>", "score": "a notch, a tally: Old Norse <i>skor</i>",
               "shore": "the edge of land: Old English <i>scora</i>"}.items():
    ROOT_PARTS.setdefault(_k, _v)
for _k, _v in {"cut": "a cutting; to cut", "board": "a flat piece of wood", "sea": "the salt water that covers much of the earth"}.items():
    PARTS.setdefault(_k, _v)
SKER = {
    "slug": "sker", "root": "*sker-", "gloss": "to cut", "kind": "a root family",
    "h1_s": "*sker- means &lsquo;to cut&rsquo;",
    "lead": "*sker- is a reconstructed root meaning to cut (Watkins 2011, <i>sker-</i>1). English kept many of its own words from it: "
            "<i>shear</i>, <i>share</i>, <i>sharp</i>, <i>short</i>, <i>shirt</i> and <i>skirt</i>. "
            "A share is a part cut off, and a shirt was a cut piece of cloth. Latin <i>curtus</i>, short, gives <i>curt</i>.",
    "watkins": "sker-1",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>sker-</i>1.",
    "drawn": ("sharpen", "sharpen, marked: sharp + en"),
    "sources": [WSRC("sker-1")],
    "mw_sources": [
        ("Merriam-Webster, <i>shore</i>", "https://www.merriam-webster.com/dictionary/shore")],
    "roads": SKER_ROADS, "clusters": SKER_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("shirt", "Shirt and skirt: one word, two spellings",
         ["Watkins (2011) gives Old English <i>scyrte</i> and Old Norse <i>skyrta</i> as one Germanic word, a cut piece. "
          "English kept both. The English one is spelled with sh and names the top; the Norse one keeps sk and names the bottom. "
          "<i>Short</i> is the same Germanic word again: cut."],
         [("shirt", ""), ("skirt", ""), ("short", "")]),
        ("sh", "Sh words that cut",
         ["Many of the family start with sh: share, shear, sharp, short, shirt, shore, shard. Watkins (2011) traces each to the root. "
          "The sh is the root&rsquo;s s and k sounds as English came to say them; <i>skirt</i>, from Norse, kept the sk. That reading of the sounds is ours, from the forms Watkins gives."],
         [("share", ""), ("sharp", "")]),
    ],
    "students": ["share", "sharp", "sharpen", "short", "shirt", "skirt"],
    "s_lead": "These words come from an old root that means <i>to cut</i>.",
    "s_pair": [("sharp", "It cuts well."), ("share", "A part cut off for you.")],
    "s_paras": ["<b>sharp + en</b>: make sharp.",
                "<b>short + en</b>: make short.",
                "A <b>shirt</b> and a <b>skirt</b> were cut pieces of cloth."],
    "uc": "made 2 December 2026 from Watkins 2011, <i>sker-</i>1.",
    "label": "Root family: *sker-",
    "desc": "A family of sharp: the root *sker-, to cut, and share, shear, sharp, sharpen, short, shorten, shirt, skirt, score and shore.",
}
ROOTS = ROOTS + [SKER]


# *reg-, to move in a straight line; to lead, rule. Watkins 2011, reg-: I.1 (Old English riht: right), I.2 (Latin
# regere, to lead straight, rule, past participle rectus, right, straight: correct, direct, erect, rectangle, region,
# address, alert, surge, source), II.1d (Old English rice and Old French riche: rich), II.2 (Latin rex, king: regal,
# reign, royal), III (Latin regula, straight piece of wood: rule, rail, regular), IV.1, IV.2 (rake, rack), IV.4
# (reckon), V.2 (reckless).
REG_ROADS = [
    ("Old English <i>riht</i>", "right, straight", [("right", "right")]),
    ("Latin <i>regere</i>, <i>r&emacr;ctus</i>", "to lead straight, to rule; straight", [("rect", "rect, reg")]),
    ("Latin <i>r&emacr;gula</i>", "a straight piece of wood", [("rule", "rule, rail")]),
    ("Old English <i>r&imacr;ce</i>, Old French <i>riche</i>", "strong, powerful; wealthy", [("rich", "rich")]),
]
REG_CLUSTERS = [
    {"key": "right", "label": "right", "spells": ["right"], "head": "straight, correct",
     "road": "Old English <i>riht</i>, right, just, correct, straight (Watkins 2011)",
     "note": "English kept its own word from the root. Something right is straight and true.",
     "groups": [
         [("right", ["right"], "correct; the side opposite left"),
          ("rightly", ["right", "-ly"], "in a right or fair way"),
          ("rightful", ["right", "-ful"], "fair; belonging by right"),
          ("upright", ["up", "right"], "standing straight up; honest"),
          ("copyright", ["copy", "right"], "the right to copy and sell a book, song or picture")],
     ]},
    {"key": "rect", "label": "rect, reg", "spells": ["rect", "reg"], "head": "straight; to lead, to rule",
     "road": "Latin <i>regere</i>, to lead straight, guide, rule, and its past form <i>r&emacr;ctus</i>, straight (Watkins 2011)",
     "note": "To correct something is to make it straight. To direct is to point the way. "
             "In <i>correct</i> the prefix con- is spelled cor- before the r, as on <a href=\"../steps/40.html\">step 40</a>.",
     "groups": [
         [("correct", ["cor-", "rect"], "right, with no mistakes; to fix a mistake"),
          ("correction", ["cor-", "rect", "-ion"], "a change that fixes a mistake"),
          ("correctly", ["cor-", "rect", "-ly"], "in a correct way"),
          ("incorrect", ["in-", "cor-", "rect"], "not correct; wrong")],
         [("direct", ["di-", "rect"], "straight, with no stops; to show the way"),
          ("direction", ["di-", "rect", "-ion"], "the way something faces or goes; an instruction"),
          ("director", ["di-", "rect", "-or"], "someone who directs a film, a play or a group"),
          ("directly", ["di-", "rect", "-ly"], "in a straight line; right away"),
          ("indirect", ["in-", "di-", "rect"], "not straight; going a longer way")],
         [("erect", ["e-", "rect"], "upright; to build"),
          ("rectangle", ["rect", "angle"], "a shape with four straight sides and four square corners"),
          ("region", ["reg", "-ion"], "a part of a country or of the world"),
          ("regional", ["reg", "-ion", "-al"], "of a region")],
     ]},
    {"key": "rule", "label": "rule, rail", "spells": ["rule", "rul", "rail"], "head": "a straight piece of wood",
     "road": "Latin <i>r&emacr;gula</i>, a straight piece of wood, a rod (Watkins 2011), through French <i>reule</i> (OED)",
     "note": "A ruler draws straight lines, and a ruler leads a country. Both are rule + er.",
     "groups": [
         [("rule", ["rule"], "a law or guide for what to do; to lead a country"),
          ("ruler", ["rul(e)", "-er"], "a straight strip for measuring and drawing lines; someone who rules"),
          ("ruling", ["rul(e)", "-ing"], "a decision by a judge; in charge"),
          ("unruly", ["un-", "rul(e)", "-y"], "hard to control")],
         [("rail", ["rail"], "a bar to hold or to run a train on"),
          ("railing", ["rail", "-ing"], "a fence of rails"),
          ("railway", ["rail", "way"], "a track for trains")],
     ]},
    {"key": "rich", "label": "rich", "spells": ["rich"], "head": "powerful; wealthy",
     "road": "Old English <i>r&imacr;ce</i>, strong, powerful, and Old French <i>riche</i>, wealthy (Watkins 2011)",
     "note": "Watkins traces <i>rich</i> to the root&rsquo;s word for a king. To be rich was first to be powerful.",
     "groups": [
         [("rich", ["rich"], "having a lot of money; full of something good"),
          ("riches", ["rich", "-es"], "wealth"),
          ("richly", ["rich", "-ly"], "in a rich way"),
          ("enrich", ["en-", "rich"], "make richer or better")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins 2011 lists all these under *reg-",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part."
             " Merriam-Webster traces <i>surge</i> to Latin <i>surgere</i>, in part directly and in part, it says probably, through a Middle French verb for casting anchor.",
     "groups": [
         [("royal", None, "of a king or queen: Latin <i>r&emacr;x</i>, king", ""),
          ("regal", None, "fit for a king: Latin <i>r&emacr;x</i>, king", ""),
          ("reign", None, "the time a king or queen rules: Latin <i>r&emacr;x</i>, king", "")],
         [("address", None, "where someone lives; to speak to: Latin <i>regere</i>", ""),
          ("source", None, "where something comes from: Latin <i>regere</i>", ""),
          ("surge", None, "a sudden rush forward: Watkins lists it under Latin <i>regere</i>; the OED calls the noun partly of unknown origin", ""),
          ("reckon", None, "think, count: Old English <i>gerecenian</i>, to put in order", "")],
     ]},
]
for _k, _v in {"right": "straight, correct: Old English <i>riht</i>", "rect": "straight: Latin <i>r&emacr;ctus</i>",
               "reg": "lead, rule: Latin <i>regere</i>", "rule": "a straight rod: Latin <i>r&emacr;gula</i>",
               "rul": "a straight rod: <i>rule</i> with its e dropped", "rail": "a bar: from Latin <i>r&emacr;gula</i>",
               "rich": "powerful, wealthy: Old English <i>r&imacr;ce</i>"}.items():
    ROOT_PARTS.setdefault(_k, _v)
for _k, _v in {"cor-": "with, together: Latin <i>con-</i>, spelled <i>cor-</i> before r", "up": "toward the top",
               "copy": "a thing made the same as another", "angle": "a corner"}.items():
    PARTS.setdefault(_k, _v)
REG = {
    "slug": "reg", "root": "*reg-", "gloss": "to move in a straight line; to rule", "kind": "a root family",
    "h1_s": "*reg- means &lsquo;to move in a straight line&rsquo;",
    "lead": "*reg- is a reconstructed root meaning to move in a straight line, with words for leading and ruling (Watkins 2011). "
            "English kept its own word <i>right</i>. Latin built <i>regere</i>, to lead straight, to rule, and <i>r&emacr;ctus</i>, straight, which give "
            "<i>correct</i> and <i>direct</i>. Latin <i>r&emacr;gula</i>, a straight rod, gives <i>rule</i> and <i>rail</i>, and <i>r&emacr;x</i> was a king.",
    "watkins": "reg-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>reg-</i>.",
    "drawn": ("direction", "direction, marked: di + rect + ion"),
    "sources": [WSRC("reg-")],
    "mw_sources": [
        ("Merriam-Webster, <i>surge</i>", "https://www.merriam-webster.com/dictionary/surge")],
    "roads": REG_ROADS, "clusters": REG_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("ruler", "A ruler and a ruler",
         ["Latin <i>r&emacr;gula</i> was a straight piece of wood (Watkins 2011). It gives <i>rule</i>. "
          "A ruler on a desk draws straight lines, and a ruler of a country leads it. Both are rul(e) + er, and both go back to a straight line."],
         [("ruler", "rul(e) + er")]),
        ("right", "Right and rect",
         ["Watkins (2011) gives English <i>right</i> and Latin <i>r&emacr;ctus</i>, straight, as forms of the same root. "
          "So <i>right</i>, <i>correct</i> and <i>direct</i> are kin, though one is spelled with igh and the others with ec."],
         [("right", ""), ("correct", "cor + rect")]),
    ],
    "students": ["right", "correct", "direct", "direction", "rule", "ruler"],
    "s_lead": "These words come from an old root that means <i>straight</i>.",
    "s_pair": [("ruler", "It draws straight lines."), ("correct", "Made straight; right.")],
    "s_paras": ["<b>cor + rect</b>: made right.",
                "<b>di + rect + ion</b>: the way to go.",
                "A <b>ruler</b> draws lines. A ruler also leads a country."],
    "uc": "made 2 December 2026 from Watkins 2011, <i>reg-</i>.",
    "label": "Root family: *reg-",
    "desc": "A family of right and rule: the root *reg-, to move in a straight line, and right, correct, direct, direction, region, rule, ruler, rail and rich.",
}
ROOTS = ROOTS + [REG]


# *to-, the pointing root. Watkins 2011, to-: 1a (Old English the: the), 2 (Old Norse tho: though), 3 (Old English
# thes: this, these, those), 4 (Old English thanne, thenne: than, then), 5 (thence), 6 (Old English thaer: there),
# 7 (thither), 8 to 10 (Old Norse their, theira, theim: they, their, them), 11 (Old English thaet: that), 12 (thus).
TO_ROADS = [
    ("Old English <i>th&emacr;</i>, <i>thes</i>, <i>th&aelig;t</i>", "the, this, that", [("this", "the, this, that")]),
    ("Old English <i>thanne</i>, <i>th&aelig;r</i>, <i>thus</i>", "then, than, there, thus", [("then", "then, than, there, thus")]),
    ("Old Norse <i>their</i>, <i>theim</i>, <i>theira</i>", "they, them, their", [("they", "they, them, their")]),
]
TO_CLUSTERS = [
    {"key": "this", "label": "the, this, that", "spells": ["th"], "head": "pointing at a thing",
     "road": "Old English <i>th&emacr;</i>, <i>thes</i> and <i>th&aelig;t</i> (Watkins 2011)",
     "note": "Words for pointing: this one, that one, the one.",
     "groups": [
         [("the", ["the"], "a word before a noun that means a certain one"),
          ("this", ["this"], "the one here"),
          ("that", ["that"], "the one there"),
          ("these", ["these"], "the ones here"),
          ("those", ["those"], "the ones there")],
     ]},
    {"key": "then", "label": "then, than, there, thus", "spells": ["th"], "head": "pointing at a time, a place, a way",
     "road": "Old English <i>thanne</i>, then, <i>th&aelig;r</i>, there, and <i>thus</i> (Watkins 2011)",
     "note": "The same pointing, at a time (then), a place (there) or a way (thus). <i>Than</i>, the word for comparing, and <i>then</i> go back to one Old English word, <i>thanne</i> (Watkins 2011).",
     "groups": [
         [("then", ["then"], "at that time; next"),
          ("than", ["than"], "a word for comparing: taller than"),
          ("there", ["there"], "in that place"),
          ("therefore", ["there", "fore"], "for that reason"),
          ("thus", ["thus"], "in this way; so")],
     ]},
    {"key": "they", "label": "they, them, their", "spells": ["th"], "head": "pointing at people",
     "road": "Old Norse <i>their</i>, <i>theim</i> and <i>theira</i>, and Old English <i>th&aelig;m</i> (Watkins 2011)",
     "note": "Watkins traces <i>they</i>, <i>them</i> and <i>their</i> to Old Norse.",
     "groups": [
         [("they", ["they"], "those people or things"),
          ("them", ["them"], "those people or things, after a doing word: I see them"),
          ("their", ["their"], "belonging to them"),
          ("theirs", ["their", "-s"], "the one belonging to them")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins 2011 lists these under *to-",
     "note": "Old words, now rare, and a Middle English one.",
     "groups": [
         [("though", None, "even if: from Old Norse <i>th&omacr;</i>", ""),
          ("thence", None, "from there: Middle English <i>thenne</i> + s (OED); Watkins gives Old English <i>thanon</i>", ""),
          ("thither", None, "to there: Old English <i>thider</i>", ""),
          ("lest", None, "so that not: Old English <i>&thorn;&#x233; l&#x1E3;s &thorn;e</i>, the less that, shortened (OED)", "")],
     ]},
]
for _k, _v in {"fore": "before, in front"}.items():
    PARTS.setdefault(_k, _v)
for _k, _v in {"the": "the: Old English <i>th&emacr;</i>", "this": "this: Old English <i>thes</i>", "these": "these: Old English <i>thes</i>",
               "those": "those: Old English <i>thes</i>", "that": "that: Old English <i>th&aelig;t</i>", "then": "then: Old English <i>thanne</i>",
               "than": "than: Old English <i>thanne</i>", "there": "there: Old English <i>th&aelig;r</i>", "thus": "thus: Old English <i>thus</i>",
               "they": "they: Old Norse <i>their</i>", "them": "them: Old Norse <i>theim</i>, Old English <i>th&aelig;m</i>",
               "their": "their: Old Norse <i>theira</i>"}.items():
    ROOT_PARTS.setdefault(_k, _v)
TO = {
    "slug": "to", "root": "*to-", "gloss": "that: a word for pointing", "kind": "a root family",
    "h1_s": "*to- is the root of &lsquo;that&rsquo;",
    "lead": "*to- is a reconstructed pointing word, a demonstrative pronoun (Watkins 2011). English has it in the th- words that point: "
            "<i>the</i>, <i>this</i>, <i>that</i>, <i>these</i>, <i>those</i>, <i>then</i>, <i>than</i>, <i>there</i> and <i>thus</i>. <i>Then</i> and <i>than</i> go back to one Old English word, <i>thanne</i> (Watkins 2011). "
            "<i>They</i>, <i>them</i> and <i>their</i> came in from Old Norse. Each one starts with th, where Watkins gives the root with t.",
    "watkins": "to-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>to-</i>.",
    "drawn": ("this", "this, marked: th + i + s"),
    "sources": [WSRC("to-")],
    "roads": TO_ROADS, "clusters": TO_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("wh", "There and where, then and when",
         ["The pointing words of this family pair up with the asking words of <a href=\"kwo.html\">*kwo-</a>. Watkins (2011) gives the Germanic forms side by side. "
          "They are <i>*th&emacr;r</i> and <i>*hwar-</i> (there, where), <i>*thana-</i> and <i>*hwan-</i> (then, when), <i>*thanana-</i> and <i>*hwanon</i> (thence, whence), "
          "<i>*that</i> and <i>*hwat</i> (that, what).",
          "Ask with wh, answer with th: Where? There. When? Then. What? That. The pairing is ours, from the forms Watkins gives."],
         [("there", ""), ("where", "")]),
    ],
    "students": ["the", "this", "that", "then", "there", "they"],
    "s_lead": "These words point. They all start with <b>th</b>.",
    "s_pair": [("this", "The one here."), ("that", "The one there.")],
    "s_paras": ["<b>Where?</b> There.",
                "<b>When?</b> Then.",
                "<b>What?</b> That."],
    "uc": "made 2 December 2026 from Watkins 2011, <i>to-</i>.",
    "label": "Root family: *to-",
    "desc": "A family of the th- words that point: the root *to-, that, and the, this, that, these, those, then, than, there, thus, they, them and their.",
}
ROOTS = ROOTS + [TO]


# *kwo-, the asking root. Watkins 2011, kwo-: 1a-h (Old English hwa, hwaet, hwy, hwilc, hu, hwanne, hwaer: who, whose,
# whom, what, why, which, how, when, where), 2a-b (Old English hwaether, aeghwaether: whether, neither, either), 7a
# (Latin quot: quote), 10 (Latin quantus: quantity), 11 (Latin qualis: quality).
KWO_ROADS = [
    ("Old English <i>hw&amacr;</i>, <i>hw&aelig;t</i>, <i>hw&aelig;r</i>", "who, what, where", [("wh", "wh")]),
    ("Old English <i>h&umacr;</i>", "how", [("how", "how")]),
    ("Latin <i>qu&amacr;lis</i>, <i>quantus</i>, <i>quot</i>", "of what kind, how great, how many", [("qu", "qu")]),
]
KWO_CLUSTERS = [
    {"key": "wh", "label": "wh", "spells": ["wh"], "head": "asking words",
     "road": "Old English <i>hw&amacr;</i>, who, <i>hw&aelig;t</i>, what, <i>hw&yacute;</i>, why, <i>hwilc</i>, which, <i>hwanne</i>, when, and <i>hw&aelig;r</i>, where (Watkins 2011)",
     "note": "Old English wrote these words with hw (Watkins 2011). English now writes wh.",
     "groups": [
         [("who", ["who"], "which person"),
          ("whose", ["whose"], "belonging to which person"),
          ("whom", ["whom"], "which person, after a doing word or a joining word: to whom"),
          ("whoever", ["who", "ever"], "any person who")],
         [("what", ["what"], "which thing"),
          ("whatever", ["what", "ever"], "anything at all that"),
          ("why", ["why"], "for what reason"),
          ("which", ["which"], "what one of a group")],
         [("when", ["when"], "at what time"),
          ("whenever", ["when", "ever"], "at any time that"),
          ("where", ["where"], "in what place"),
          ("wherever", ["wher(e)", "ever"], "in any place that"),
          ("somewhere", ["some", "where"], "in some place"),
          ("nowhere", ["no", "where"], "in no place")],
         [("whether", ["whether"], "if; which of two")],
     ]},
    {"key": "how", "label": "how", "spells": ["h"], "head": "in what way",
     "road": "Old English <i>h&umacr;</i>, how (Watkins 2011)",
     "note": "<i>How</i> is from the same root as <i>who</i> and <i>what</i>, with no w written.",
     "groups": [
         [("how", ["how"], "in what way"),
          ("however", ["how", "ever"], "in whatever way; but")],
     ]},
    {"key": "qu", "label": "qu", "spells": ["qu"], "head": "of what kind, how much",
     "road": "Latin <i>qu&amacr;lis</i>, of what kind, <i>quantus</i>, how great, and <i>quot</i>, how many (Watkins 2011)",
     "note": "Latin asked with qu where English asks with wh. Watkins gives both as the same root.",
     "groups": [
         [("quality", None, "how good something is; a feature", "qu"),
          ("quantity", None, "how much or how many", "qu"),
          ("quote", None, "repeat someone&rsquo;s exact words; a price given", "qu")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins 2011 lists these under *kwo-",
     "note": "<i>Either</i> and <i>neither</i> come from Old English words for which of two, like <i>whether</i>.",
     "groups": [
         [("either", None, "one or the other of two: Old English <i>&aelig;ghw&aelig;ther</i>", ""),
          ("neither", None, "not one and not the other: Old English, from <i>hw&aelig;ther</i>; the OED gives it as a changed form of <i>nauther</i>", "")],
     ]},
]
for _k, _v in {"ever": "at any time", "some": "a certain one, not named"}.items():
    PARTS.setdefault(_k, _v)
for _k, _v in {"who": "which person: Old English <i>hw&amacr;</i>", "whose": "of which person: Old English <i>hw&aelig;s</i>",
               "whom": "which person: Old English <i>hw&aelig;m</i>", "what": "which thing: Old English <i>hw&aelig;t</i>",
               "why": "for what reason: Old English <i>hw&yacute;</i>", "which": "what one: Old English <i>hwilc</i>",
               "when": "at what time: Old English <i>hwanne</i>", "whether": "which of two: Old English <i>hw&aelig;ther</i>",
               "how": "in what way: Old English <i>h&umacr;</i>"}.items():
    ROOT_PARTS.setdefault(_k, _v)
KWO = {
    "slug": "kwo", "root": "*kwo-", "gloss": "who, what: a word for asking", "kind": "a root family",
    "h1_s": "*kwo- is the root of &lsquo;who&rsquo; and &lsquo;what&rsquo;",
    "lead": "*kwo- is a reconstructed root for asking and joining words, the relative and question pronouns (Watkins 2011). "
            "English has it in the wh- words: <i>who</i>, <i>what</i>, <i>why</i>, <i>which</i>, <i>when</i>, <i>where</i> and <i>whether</i>, and in <i>how</i>. "
            "Latin had it with qu, which gives <i>quality</i> and <i>quantity</i>.",
    "watkins": "kwo-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>k<sup>w</sup>o-</i>.",
    "drawn": ("where", "where, marked: wh + er + e"),
    "sources": [WSRC("kwo-")],
    "roads": KWO_ROADS, "clusters": KWO_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("th", "Where and there, when and then",
         ["The asking words of this family pair up with the pointing words of <a href=\"to.html\">*to-</a>. Where goes with there, when with then, what with that. "
          "Watkins (2011) gives the Germanic forms of each pair side by side. Ask with wh, answer with th. The pairing is ours."],
         [("where", ""), ("there", "")]),
        ("who", "Who, whose and whom: w-h for &lsquo;h&rsquo; said as in hat",
         ["In <i>who</i>, <i>whose</i> and <i>whom</i> w-h spells &lsquo;h&rsquo; said as in <i>hat</i>, and in <i>how</i> no w is written at all. "
          "Old English had <i>hw&amacr;</i> and <i>h&umacr;</i> (Watkins 2011). The spelling keeps the family together: every asking word but one starts with wh."],
         [("who", "w-h for &lsquo;h&rsquo; said as in hat"), ("how", "")]),
    ],
    "students": ["who", "what", "why", "when", "where", "how"],
    "s_lead": "These words ask. Most of them start with <b>wh</b>.",
    "s_pair": [("where", "In what place?"), ("when", "At what time?")],
    "s_paras": ["<b>Where?</b> There.",
                "<b>When?</b> Then.",
                "<b>Who</b> starts with wh but says h."],
    "uc": "made 2 December 2026 from Watkins 2011, <i>k<sup>w</sup>o-</i>.",
    "label": "Root family: *kwo-",
    "desc": "A family of the wh- words that ask: the root *kwo-, who, what, and who, what, why, which, when, where, whether, how, quality and quantity.",
}
ROOTS = ROOTS + [KWO]


# *oi-no-, one. Watkins 2011, oi-no-: I.1a (Old English an, one: a, an, once, one, alone, atone, lone, lonely, none),
# I.1b (Old English endleofan, "one left (beyond ten)": eleven), I.2 (Latin unus, one: uni-, union, unite, unity,
# unicorn, universe), II.a (Old English aenig: any), II.b (Latin unicus: unique), II.c (Latin uncia, one twelfth of a
# unit: inch, ounce).
OINO_ROADS = [
    ("Old English <i>&amacr;n</i>", "one", [("one", "one, an")]),
    ("Old English <i>&aelig;nig</i>", "any", [("any", "any")]),
    ("Latin <i>&umacr;nus</i>", "one", [("uni", "un, uni")]),
    ("Latin <i>uncia</i>", "one twelfth", [("inch", "inch, ounce")]),
]
OINO_CLUSTERS = [
    {"key": "one", "label": "one, an", "spells": ["one", "on", "an"], "head": "one",
     "road": "Old English <i>&amacr;n</i>, one (Watkins 2011)",
     "note": "<i>One</i> and <i>once</i> start with &lsquo;w&rsquo; said as in <i>wet</i>, and no letter spells it. In <i>alone</i> and <i>lone</i> the o spells its name. "
             "<i>A</i> and <i>an</i> are the same Old English word, one.",
     "groups": [
         [("one", ["one"], "the number 1; a single thing"),
          ("once", ["once"], "one time; at one time in the past"),
          ("someone", ["some", "one"], "a person, not named"),
          ("anyone", ["any", "one"], "any person"),
          ("everyone", ["every", "one"], "every person")],
         [("an", ["an"], "one; a word before a noun that starts with a vowel sound"),
          ("alone", ["al", "one"], "with no one else"),
          ("lone", None, "the only one; by itself", "one"),
          ("lonely", None, "sad from being alone", "one"),
          ("atone", ["at", "one"], "make up for a wrong")],
     ]},
    {"key": "any", "label": "any", "spells": ["any"], "head": "any one",
     "road": "Old English <i>&aelig;nig</i>, one, anyone (Watkins 2011)",
     "note": "<i>Any</i> was first one, anyone. Its a spells &lsquo;e&rsquo; said as in <i>bed</i>.",
     "groups": [
         [("any", ["any"], "one or some, no matter which"),
          ("anybody", ["any", "body"], "any person"),
          ("anything", ["any", "thing"], "a thing, no matter which"),
          ("anywhere", ["any", "where"], "in any place")],
     ]},
    {"key": "uni", "label": "un, uni", "spells": ["uni", "un"], "head": "one",
     "road": "Latin <i>&umacr;nus</i>, one (Watkins 2011), written <i>oino</i> in Old Latin (de Vaan 2008, p. 642)",
     "note": "Latin&rsquo;s word for one. A union makes one out of many; a uniform is one form for everyone.",
     "groups": [
         [("union", ["un", "-ion"], "a joining into one; a group joined for a purpose"),
          ("unity", ["un", "-ity"], "the state of being one or together"),
          ("unite", None, "join into one", "un")],
         [("uniform", ["uni-", "form"], "clothes that are the same for everyone in a group; all the same"),
          ("unicorn", None, "an imaginary horse with one horn", "uni"),
          ("universe", None, "everything that exists", "uni"),
          ("unique", None, "the only one of its kind", "un")],
     ]},
    {"key": "inch", "label": "inch, ounce", "spells": ["inch", "ounce"], "head": "one twelfth",
     "road": "Latin <i>uncia</i>, one twelfth of a unit (Watkins 2011)",
     "note": "An inch is one twelfth of a foot. <i>Inch</i> and <i>ounce</i> are the same Latin word, <i>uncia</i>, a twelfth.",
     "groups": [
         [("inch", None, "a measure of length: one twelfth of a foot", "inch"),
          ("ounce", None, "a small measure of weight", "ounce")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins 2011 lists these under *oi-no-",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part.",
     "groups": [
         [("eleven", None, "the number 11: Old English <i>endleofan</i>, one left over after ten", ""),
          ("none", None, "not one: also under <a href=\"ne.html\">*ne</a>, not", "")],
     ]},
]
for _k, _v in {"one": "one: Old English <i>&amacr;n</i>", "on": "one: Old English <i>&amacr;n</i>", "an": "one: Old English <i>&amacr;n</i>",
               "any": "one, any: Old English <i>&aelig;nig</i>", "once": "one time: Old English <i>&amacr;n</i>", "un": "one: Latin <i>&umacr;nus</i>", "uni": "one: Latin <i>&umacr;nus</i>",
               "inch": "a twelfth: Latin <i>uncia</i>", "ounce": "a twelfth: Latin <i>uncia</i>"}.items():
    ROOT_PARTS.setdefault(_k, _v)
for _k, _v in {"every": "each one of a group", "body": "a person", "thing": "an object or idea", "where": "in what place",
               "al": "all: <i>all</i> written with one l, as in <i>also</i> and <i>always</i>", "at": "in or near a place; in a state",
               "-eum": "a place for: <i>museum</i>, at first a place of the Muses"}.items():
    PARTS.setdefault(_k, _v)
OINO = {
    "slug": "oino", "root": "*oi-no-", "gloss": "one", "kind": "a root family",
    "h1_s": "*oi-no- means &lsquo;one&rsquo;",
    "lead": "*oi-no- is a reconstructed root meaning one, unique (Watkins 2011). English kept its own words from it: "
            "<i>one</i>, <i>once</i>, <i>an</i>, <i>a</i>, <i>any</i>, <i>alone</i> and <i>eleven</i>. Latin <i>&umacr;nus</i>, one, gives <i>union</i>, "
            "<i>unity</i> and <i>uniform</i>, and Latin <i>uncia</i>, a twelfth, gives both <i>inch</i> and <i>ounce</i>.",
    "watkins": "oi-no-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>oi-no-</i>.",
    "drawn": ("one", "one: &lsquo;w&rsquo; said as in wet with no letter, and o for &lsquo;u&rsquo; said as in sun"),
    "sources": [WSRC("oi-no-")],
    "roads": OINO_ROADS, "clusters": OINO_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("one", "One and once: a spelling to learn, a family to see",
         ["<i>One</i> and <i>once</i> can&rsquo;t be sounded out: &lsquo;w&rsquo; said as in <i>wet</i> has no letter, and the o spells &lsquo;u&rsquo; said as in <i>sun</i>. "
          "The spelling keeps the family visible: <i>one</i>, <i>once</i>, <i>alone</i>, <i>lone</i>, <i>none</i>, <i>atone</i>. "
          "Watkins (2011) lists every one of them under Old English <i>&amacr;n</i>, one. In <i>alone</i>, <i>lone</i> and <i>atone</i> the o spells its name, as the silent e would lead a reader to expect."],
         [("one", ""), ("once", ""), ("alone", "")]),
        ("inch", "Inch and ounce",
         ["Latin <i>uncia</i> meant one twelfth of a unit (Watkins 2011). English has it twice: <i>inch</i>, a twelfth of a foot, and <i>ounce</i>. "
          "Both go back to the Latin word for one."],
         [("inch", ""), ("ounce", "")]),
    ],
    "students": ["one", "once", "someone", "anyone", "any", "union"],
    "s_lead": "These words come from an old root that means <i>one</i>.",
    "s_pair": [("one", "Say it: wun."), ("alone", "Say it: a-lone.")],
    "s_paras": ["<b>some + one</b>: a person.",
                "<b>any + one</b>: any person.",
                "<b>un + ion</b>: many made into one."],
    "uc": "made 2 December 2026 from Watkins 2011, <i>oi-no-</i>.",
    "label": "Root family: *oi-no-",
    "desc": "A family of one: the root *oi-no-, one, and one, once, someone, anyone, an, alone, any, anything, union, unity, uniform, inch and ounce.",
}
ROOTS = ROOTS + [OINO]


# *magh-, to be able, have power. Watkins 2011, magh-: 1 (Germanic *magan, to be able: may; dismay through Old French),
# 2 (Old English miht, power: might), 3 (Old English maegen, power: main), 4 (Greek mekhane, Doric makhana, device, "that
# which enables": machine, mechanic, mechanism), 5 (possibly, Old Persian magus, member of a priestly caste: magic,
# magus). Made 14 December 2026 when magic joined the Music presentation (Dante: go deep on the muse and mag- roots).
MAGH_ROADS = [
    ("Old English <i>magan</i>", "to be able", [("may", "may")]),
    ("Old English <i>miht</i>", "power", [("might", "might")]),
    ("Old English <i>m&aelig;gen</i>", "power", [("main", "main")]),
    ("Greek <i>m&emacr;khan&emacr;</i>", "a device: that which enables", [("mechan", "mechan")]),
    ("Old Persian <i>magu&scaron;</i>", "a priest; possibly &lsquo;mighty one&rsquo;", [("mag", "mag")]),
]
MAGH_CLUSTERS = [
    {"key": "may", "label": "may", "spells": ["may"], "head": "to be able",
     "road": "Old English <i>magan</i>, to be able (Watkins 2011)",
     "note": "<i>May</i> first meant to be able, to have the power to. <i>Dismay</i> came back into English through Old French <i>esmaier</i>, to frighten (Watkins 2011), so it has no word sum here."
             " Merriam-Webster gives <i>dismay</i> as Anglo-French <i>desmaier</i>, whose second part is of Germanic origin and akin to Old High German <i>magan</i>, to be able.",
     "groups": [[("may", ["may"], "be allowed to; be possible"), ("maybe", ["may", "be"], "it may be so; perhaps"),
                 ("dismay", None, "a sudden loss of courage", "may")]]},
    {"key": "might", "label": "might", "spells": ["might"], "head": "power",
     "road": "Old English <i>miht</i>, power (Watkins 2011)",
     "note": "<i>Might</i> is the noun: power, strength. The i-g-h spells the name of i, as in <i>night</i> and <i>light</i>.",
     "groups": [[("might", ["might"], "power, strength"), ("mighty", ["might", "-y"], "having great power"),
                 ("almighty", ["al", "might", "-y"], "having all power")]]},
    {"key": "main", "label": "main", "spells": ["main"], "head": "power",
     "road": "Old English <i>m&aelig;gen</i>, power (Watkins 2011)",
     "note": "<i>Main</i> began as a noun meaning power. The Old English g is gone from the sound, and a-i spells the name of a.",
     "groups": [[("main", ["main"], "chief; the most important"), ("mainly", ["main", "-ly"], "for the most part"),
                 ("mainland", ["main", "land"], "the chief body of land, not its islands")]]},
    {"key": "mechan", "label": "mechan", "spells": ["mechan"], "head": "a device",
     "road": "Greek <i>m&emacr;khan&emacr;</i>, in Doric <i>m&amacr;khan&amacr;</i>, a device: &lsquo;that which enables&rsquo; (Watkins 2011)",
     "note": "A machine is a thing that gives the power to do a job. <i>Mechanic</i> kept the Greek spelling: c-h spells &lsquo;k&rsquo; said as in <i>kit</i>. "
             "<i>Machine</i> is the same Greek word by way of French. Its c-h spells &lsquo;sh&rsquo; said as in <i>ship</i>, and its i spells the name of e. "
             "It is listed below without marks, because the site has not yet settled how to mark that French spelling."
             " Merriam-Webster is less sure than Watkins. It calls the Greek word of uncertain origin, says it is conventionally compared with this root, and reports one scholar who rejects the comparison.",
     "groups": [[("mechanic", ["mechan", "-ic"], "a person who fixes machines"), ("mechanical", ["mechan", "-ic", "-al"], "worked by a machine; of machines")]]},
    {"key": "mag", "label": "mag", "spells": ["mag"], "head": "a magos, a Persian priest",
     "road": "Greek <i>magos</i>, a word of Iranian origin, akin to Old Persian <i>magu&scaron;</i> (Merriam-Webster, <i>magic</i>). Watkins 2011 glosses <i>magu&scaron;</i> as a member of a priestly caste",
     "note": "Watkins (2011) puts <i>magic</i> and <i>magus</i> under this root with the word &lsquo;possibly&rsquo;: Old Persian <i>magu&scaron;</i> may have meant &lsquo;mighty one&rsquo;. "
             "Merriam-Webster traces <i>magic</i> to Greek <i>magik&emacr;</i>, from <i>magos</i>, a word of Iranian origin, and goes no further. "
             "So the link from <i>magic</i> to <i>might</i> is a maybe. The -ic and -ian of <i>magician</i> are the same parts as in <a href=\"men.html\">musician</a>, and the two bases are not related. The word sum here writes <i>magic</i> as mag + ic, because the -ic is the same part as in <i>heroic</i>. The <a href=\"../studies/music.html\">Music and magic</a> presentation keeps <i>magic</i> whole, because a learner meets it as one word and <i>mag</i> is no English word alone. Both are kept on purpose: the sum shows how the word is built, and the whole word is what is taught first. That choice is ours.",
     "groups": [[("magic", ["mag", "-ic"], "tricks that seem impossible; at first, the art of a magos"), ("magical", ["mag", "-ic", "-al"], "of magic; like magic"),
                 ("magically", ["mag", "-ic", "-al", "-ly"], "in a magical way"), ("magician", ["mag", "-ic", "-ian"], "a person who does magic"),
                 ("magicians", ["mag", "-ic", "-ian", "-s"], "more than one magician")]]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins (2011) lists <i>machine</i>, <i>mechanism</i> and <i>magus</i> under the root",
     "note": "These have no word sum and no marks here."
             " Merriam-Webster says <i>mechanism</i> was probably borrowed from New Latin <i>mechanismus</i>, which was made from the Greek word.",
     "groups": [[("machine", None, "a thing with moving parts that does a job: Greek, through French", ""),
                 ("machinery", None, "machines as a group; the working parts", ""),
                 ("mechanism", None, "the working parts of a machine", ""),
                 ("magus", None, "a Persian priest; the plural is <i>magi</i> (Merriam-Webster)", "")]]},
]
ROOT_PARTS.update({
    "may": "be able: Old English <i>magan</i>", "might": "power: Old English <i>miht</i>", "main": "power: Old English <i>m&aelig;gen</i>",
    "mechan": "a device: Greek <i>m&emacr;khan&emacr;</i>",
    "mag": "a magos, a Persian priest: Greek <i>magos</i>, from Old Persian <i>magu&scaron;</i>"})
for _k, _v in {"land": "ground; a country"}.items():
    PARTS.setdefault(_k, _v)
MAGH = {
    "slug": "magh", "root": "*magh-", "gloss": "to be able, to have power", "kind": "a root family",
    "h1_s": "*magh- means &lsquo;to be able, to have power&rsquo;",
    "lead": "*magh- is a reconstructed root meaning to be able, to have power (Watkins 2011). English kept three words of its own from it: "
            "<i>may</i>, <i>might</i> and <i>main</i>. Greek <i>m&emacr;khan&emacr;</i>, a device, gives <i>machine</i> and <i>mechanic</i>. "
            "Watkins adds <i>magic</i>, with the word &lsquo;possibly&rsquo;.",
    "watkins": "magh-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>magh-</i>.",
    "drawn": ("might", "might: i-g-h spells the name of i"),
    "sources": [WSRC("magh-"),
                ("Merriam-Webster, <i>magic</i> and <i>magus</i>, for the Greek and Old Persian forms", "https://www.merriam-webster.com/dictionary/magic")],
    "mw_sources": [
        ("Merriam-Webster, <i>dismay</i>", "https://www.merriam-webster.com/dictionary/dismay"),
        ("Merriam-Webster, <i>machine</i>", "https://www.merriam-webster.com/dictionary/machine"),
        ("Merriam-Webster, <i>mechanic</i>", "https://www.merriam-webster.com/dictionary/mechanic"),
        ("Merriam-Webster, <i>mechanism</i>", "https://www.merriam-webster.com/dictionary/mechanism")],
    "roads": MAGH_ROADS, "clusters": MAGH_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("magician", "Magic and music: two bases, the same two endings",
         ["<i>Magic</i> is mag + ic and <i>music</i> is mus + ic. The bases are not related: one names a Persian priest and the other a Greek goddess (Merriam-Webster). "
          "Both take -ian for the person, and in both the c of -ic and the i of -ian spell &lsquo;sh&rsquo; said as in <i>ship</i>. "
          "The <a href=\"../studies/music.html\">Music and magic</a> presentation takes learners through it."],
         [("magician", ""), ("musician", "")]),
    ],
    "students": ["may", "maybe", "might", "mighty", "main", "mechanic", "magic"],
    "s_lead": "These words come from an old root that means <i>to have power</i>.",
    "s_pair": [("might", "Say it: mite."), ("magic", "Say it: maj-ik.")],
    "s_paras": ["<b>may + be</b>: it may be so.",
                "<b>might + y</b>: full of power.",
                "<b>mag + ic</b>: at first, the art of a magos."],
    "uc": "made 14 December 2026 from Watkins 2011, <i>magh-</i>.",
    "label": "Root family: *magh-",
    "desc": "A family of power: the root *magh-, to be able, and may, maybe, might, mighty, main, machine, mechanic, and possibly magic and magician.",
}
ROOTS = ROOTS + [MAGH]


# *werg-, to do. Watkins 2011, werg-: I (Germanic *werkam, work: work, handiwork; bulwark, boulevard), I.2 (Greek
# ergon, work, action: erg, -urgy, allergy, energy, ergonomics, lethargy, liturgy, metallurgy, surgery, synergism),
# II (zero grade: wrought, from Old English wyrcan, to work; irk; wright, from Old English wryhta, maker), III (o-grade:
# organ, organon, from Greek organon, tool; orgy). Made 17 December 2026 (Dante: a family around the root of organ).
# Orgy is left off the page: learners read it.
# Dante, 17 December 2026: when -ed goes on a word that ends in e, the e drops and -ed is added: organiz(e) + ed, as
# with organiz(e) + er. The marks already put the seam before that e (l.i c.z + e> c.d), so the e belongs to -ed.
WERG_ROADS = [
    ("Old English <i>weorc</i>", "work", [("work", "work")]),
    ("Old English <i>wryhta</i>", "a maker", [("wright", "wright")]),
    ("Greek <i>ergon</i>", "work, action", [("erg", "erg")]),
    ("Greek <i>organon</i>", "a tool", [("organ", "organ")]),
]
WERG_CLUSTERS = [
    {"key": "work", "label": "work", "spells": ["work"], "head": "to do; what is done",
     "road": "Old English <i>weorc</i>, work (Watkins 2011)",
     "note": "After w, o-r spells the sound it has in <i>word</i> and <i>world</i>. The base keeps its spelling in every word built on it.",
     "groups": [[("work", ["work"], "to do a job; the job that is done"), ("works", ["work", "-s"], "does a job; things that were made"),
                 ("worker", ["work", "-er"], "a person who works"), ("working", ["work", "-ing"], "doing a job"),
                 ("rework", ["re-", "work"], "to work on a thing again"), ("homework", ["home", "work"], "school work done at home")]]},
    {"key": "wright", "label": "wright", "spells": ["wright"], "head": "a maker",
     "road": "Old English <i>wryhta</i>, a maker (Watkins 2011)",
     "note": "A wright is a person who makes things. A <i>playwright</i> makes plays, which is why the word is not spelled with <i>write</i>. "
             "<i>Wrought</i> is the old past form of <i>work</i> (Watkins 2011): wrought iron is iron that has been worked into shape.",
     "groups": [[("wright", ["wright"], "a maker, a builder"), ("playwright", ["play", "wright"], "a person who makes plays"),
                 ("shipwright", ["ship", "wright"], "a person who builds ships"), ("wrought", None, "worked into shape", "")]]},
    {"key": "erg", "label": "erg", "spells": ["erg"], "head": "work, action",
     "road": "Greek <i>ergon</i>, work, action (Watkins 2011)",
     "note": "Merriam-Webster gives <i>energy</i> as Greek <i>en</i>, in, and <i>ergon</i>, work. It lists -ergy as a combining form meaning work or effect, "
             "as in <i>synergy</i> and <i>allergy</i>. These words came whole from Greek and Latin, so they are shown here without a word sum.",
     "groups": [[("energy", None, "the power to do work", "erg"), ("energetic", None, "full of energy", "erg"),
                 ("allergy", None, "a strong effect of a food or a plant", "erg"), ("allergic", None, "having an allergy", "erg"),
                 ("synergy", None, "working together", "erg")]]},
    {"key": "organ", "label": "organ", "spells": ["organ"], "head": "a tool",
     "road": "Greek <i>organon</i>, a tool, an instrument (Watkins 2011; Merriam-Webster)",
     "note": "An organ was first a tool: a thing that does a job. The pipe organ is an instrument, and a heart or a lung is a part that does one job for the whole. "
             "To <i>organize</i> is to arrange parts so that each does its job. Merriam-Webster calls Greek <i>organon</i> akin to <i>ergon</i>, work. "
             "Before a vowel suffix the e of -ize drops: organiz(e) + ed, organiz(e) + er, organiz(e) + ation. In <i>organizer</i> the e of -er keeps the i saying its name.",
     "groups": [[("organ", ["organ"], "an instrument with pipes; a part that does one job"), ("organs", ["organ", "-s"], "more than one organ"),
                 ("organic", ["organ", "-ic"], "to do with living things"), ("organist", ["organ", "-ist"], "a person who plays the organ")],
                [("organize", ["organ", "-ize"], "to put in order"), ("organized", ["organ", "-iz(e)", "-ed"], "put in order"),
                 ("organizer", ["organ", "-iz(e)", "-er"], "a person who puts things in order"),
                 ("organization", ["organ", "-iz(e)", "-ation"], "a group set up to do a job; the way parts are arranged"),
                 ("reorganize", ["re-", "organ", "-ize"], "to put in order again"),
                 ("disorganized", ["dis-", "organ", "-iz(e)", "-ed"], "not in order")]]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins (2011) lists these under the root",
     "note": "These have no word sum and no marks here. In <i>surgery</i> and <i>metallurgy</i> the Greek <i>ergon</i> shows as u-r-g. "
             "<i>Argon</i> is Greek for idle: <i>a-</i>, without, and <i>ergon</i>, work, run together (Etymonline). The gas was named in 1894 because it reacts with almost nothing. "
             "It is on the <a href=\"../elements.html\">table of the elements</a>.",
     "groups": [[("handiwork", None, "a thing made by hand", ""), ("surgery", None, "work done by a surgeon", ""), ("argon", None, "a gas that reacts with almost nothing", ""),
                 ("metallurgy", None, "the working of metals", ""), ("bulwark", None, "a strong wall built for defence", ""),
                 ("irk", None, "to annoy", ""), ("organism", None, "a living thing", "")]]},
]
ROOT_PARTS.update({
    "work": "to do; what is done: Old English <i>weorc</i>", "wright": "a maker: Old English <i>wryhta</i>",
    "erg": "work, action: Greek <i>ergon</i>", "organ": "a tool, an instrument: Greek <i>organon</i>"})
for _k, _v in {"play": "a show acted on a stage; a game", "ship": "a large boat", "home": "the place where you live"}.items():
    PARTS.setdefault(_k, _v)
WERG = {
    "slug": "werg", "root": "*werg-", "gloss": "to do", "kind": "a root family",
    "h1_s": "*werg- means &lsquo;to do&rsquo;",
    "lead": "*werg- is a reconstructed root meaning to do (Watkins 2011). English kept <i>work</i> and <i>wright</i> from it. "
            "Greek <i>ergon</i>, work, gives <i>energy</i> and <i>allergy</i>, and Greek <i>organon</i>, a tool, gives <i>organ</i> and <i>organize</i>.",
    "watkins": "werg-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>werg-</i>.",
    "drawn": ("organize", "organize: organ + ize, with a silent e that gives the i its name"),
    "sources": [WSRC("werg-"),
                ("Merriam-Webster, <i>organ</i>, for the Greek form and its tie to <i>ergon</i>", "https://www.merriam-webster.com/dictionary/organ"),
                ("Merriam-Webster, <i>-ergy</i> and <i>energy</i>, for the Greek parts", "https://www.merriam-webster.com/dictionary/-ergy"),
                ("Etymonline, <i>argon</i>: Greek <i>argos</i>, idle, from <i>a-</i> and <i>ergon</i>, and the root", "https://www.etymonline.com/word/argon"),
                ("Indo-European Lexicon, Pokorny <i>u&#815;erg&#785;-</i>, which lists <i>playwright</i> among the English words", "https://lrc.la.utexas.edu/lex/master/2178")],
    "roads": WERG_ROADS, "clusters": WERG_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("playwright", "Playwright is spelled with wright",
         ["The second part of <i>playwright</i> is <i>wright</i>, a maker, as in <i>shipwright</i> (Watkins 2011, Old English <i>wryhta</i>). "
          "It sounds the same as <i>write</i> and has a different spelling because it is a different word. The w-r and the i-g-h are the old spelling of <i>wright</i>."],
         [("playwright", ""), ("write", "")]),
    ],
    "students": ["work", "worker", "homework", "playwright", "energy", "organ", "organize"],
    "s_lead": "These words come from an old root that means <i>to do</i>.",
    "s_pair": [("work", "Say it: werk."), ("organ", "Say it: or-gun.")],
    "s_paras": ["<b>work + er</b>: a person who works.",
                "<b>play + wright</b>: a maker of plays.",
                "<b>organ + ize</b>: to put in order."],
    "uc": "made 17 December 2026 from Watkins 2011, <i>werg-</i>.",
    "label": "Root family: *werg-",
    "desc": "A family of doing: the root *werg-, to do, and work, worker, homework, wright, playwright, energy, allergy, organ, organize and organization.",
}
ROOTS = ROOTS + [WERG]


# *ne, not. Watkins 2011, ne: 1a (Old English ne, not, and na, no: naught, naughty, neither, never, no, none, nor, not,
# nothing), 1b (Old Norse nei: nay), 2 (Latin ne-, nullus: annul, null, nice), 4 (Latin nihil: nil, annihilate), 7a
# (Latin neg-: neglect), 7b (Latin negare, to deny: deny, negate), 9 (the zero-grade *n-: Old English un-, Latin in-,
# Greek a-, an-).
NE_ROADS = [
    ("Old English <i>ne</i>, <i>n&amacr;</i>", "not; no", [("no", "no, not, n")]),
    ("Latin <i>neg&amacr;re</i>, <i>n&umacr;llus</i>", "to deny; none", [("neg", "neg, null"), ("ny", "ny")]),
    ("Latin <i>nihil</i>; <i>ne-uter</i>", "nothing; neither one", [("nihil", "nihil, nil"), ("neuter", "neuter, neutr")]),
    ("Old English <i>un-</i>, Latin <i>in-</i>, Greek <i>a-</i>", "not, as a prefix", [("un", "un-, in-")]),
]
NE_CLUSTERS = [
    {"key": "no", "label": "no, not, n", "spells": ["no", "n"], "head": "not; no",
     "road": "Old English <i>ne</i>, not, and <i>n&amacr;</i>, no (Watkins 2011)",
     "note": "English kept its own words from the root. Each starts with n.",
     "groups": [
         [("no", ["no"], "not any; the opposite of yes"),
          ("not", None, "a word that makes a statement say the opposite", "n"),
          ("nor", ["nor"], "and not"),
          ("never", ["never"], "not ever; at no time")],
         [("nothing", ["no", "thing"], "not anything"),
          ("nobody", ["no", "body"], "no person"),
          ("nowhere", ["no", "where"], "in no place"),
          ("none", None, "not one; not any", "n"),
          ("neither", None, "not one and not the other", "n")],
         [("naught", None, "nothing", "n"),
          ("naughty", ["naught", "-y"], "behaving badly")],
     ]},
    {"key": "neg", "label": "neg, null", "spells": ["neg", "null", "nul"], "head": "to deny; none",
     "road": "Latin <i>neg&amacr;re</i>, to deny, the prefix <i>neg-</i>, not, and <i>n&umacr;llus</i>, none (Watkins 2011)",
     "note": "Latin&rsquo;s words with the root. To neglect is not to choose, not to take care of: neg + lect, with the lect of <a href=\"leg.html\">collect</a>.",
     "groups": [
         [("negate", ["neg", "-ate"], "say that something is not so; cancel out"),
          ("negative", ["neg", "-at(e)", "-ive"], "saying no; less than zero"),
          ("negation", ["neg", "-at(e)", "-ion"], "a statement that something is not so"),
          ("neglect", ["neg", "lect"], "fail to take care of")],
         [("null", ["null"], "having no force; zero"),
          ("nullify", ["null", "-ify"], "make of no force"),
          ("annul", ["an-", "nul"], "cancel: make as if it never was")],
     ]},
    # built out 5 December 2026 (Dante: build out negation). deny, nil and neuter get their own bases; non- joins the
    # prefixes. Latin forms from the Indo-European Lexicon's page for the root and from Pokorny, pp. 756-758, both read
    # that day: Pokorny has ne-uter, nullus, non, neg[are] and the word-negation n- (Greek a-, Latin in-, Germanic un-).
    {"key": "ny", "label": "ny", "spells": ["ny"], "head": "say no",
     "road": "Latin <i>d&emacr;neg&amacr;re</i>, to deny, reject; Middle English <i>denyen</i> (Indo-European Lexicon)",
     "note": "The neg of <i>negate</i>, worn down to ny on the way into English. Before an ending the y changes to i.",
     "groups": [
         [("deny", ["de-", "ny"], "say that something is not true; say no to"),
          ("denied", ["de-", "ny>i", "-ed"], "said it was not true"),
          ("denial", ["de-", "ny>i", "-al"], "a statement that something is not true")],
     ]},
    {"key": "nihil", "label": "nihil, nil", "spells": ["nihil", "nil"], "head": "nothing",
     "road": "Latin <i>nihil</i>, <i>n&imacr;l</i>, nothing (Indo-European Lexicon); from <i>ne h&imacr;lum</i>, not a bit (de Vaan 2008, p. 285)",
     "note": "Latin&rsquo;s word for nothing, long and short.",
     "groups": [
         [("nil", ["nil"], "nothing; zero"),
          ("nihilism", ["nihil", "-ism"], "the belief that nothing has meaning or worth"),
          ("annihilate", ["an-", "nihil", "-ate"], "destroy completely: bring to nothing")],
     ]},
    {"key": "neuter", "label": "neuter, neutr", "spells": ["neuter", "neutr"], "head": "neither one",
     "road": "Latin <i>ne-uter</i> (Pokorny, p. 756)",
     "note": "Neither the one nor the other. Before -al the e of neuter is gone: neutr + al.",
     "groups": [
         [("neuter", ["neuter"], "neither one nor the other; of a word, neither masculine nor feminine"),
          ("neutral", ["neutr", "-al"], "not on either side"),
          ("neutrality", ["neutr", "-al", "-ity"], "the state of being on neither side")],
     ]},
    {"key": "un", "label": "un-, in-, non-", "spells": ["un", "in", "non", "il"], "head": "not, as a prefix",
     "road": "Old English <i>un-</i>, Latin <i>in-</i> and Greek <i>a-</i>, <i>an-</i>, all from the root (Watkins 2011)",
     "note": "The prefixes for not are the root too. Watkins (2011) gives Old English <i>un-</i>, Latin <i>in-</i> and Greek <i>a-</i> as one form of it.",
     "groups": [
         [("unkind", ["un-", "kind"], "not kind"),
          ("untrue", ["un-", "true"], "not true"),
          ("incorrect", ["in-", "cor-", "rect"], "not correct; wrong"),
          ("inhuman", ["in-", "hum", "-an"], "cruel; not human")],
         [("unhappy", ["un-", "hap+p", "-y"], "not happy"),
          ("unfair", ["un-", "fair"], "not fair"),
          ("illegal", ["il-", "leg", "-al"], "against the law: in- is il- before l")],
         [("nonsense", ["non-", "sense"], "words with no meaning"),
          ("nonstop", ["non-", "stop"], "without stopping")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "Watkins 2011 lists these under *ne",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part.",
     "groups": [
         [("nay", None, "no: Old Norse <i>nei</i>", ""),
          ("nice", None, "pleasant, kind: Latin, from <i>ne-</i>, not", "")],
     ]},
]
for _k, _v in {"no": "not; no: Old English <i>n&amacr;</i>", "nor": "and not: Old English",
               "never": "not ever: Old English", "naught": "nothing: Old English", "n": "not: Old English <i>ne</i>",
               "neg": "not; deny: Latin <i>neg-</i>, <i>neg&amacr;re</i>", "null": "none: Latin <i>n&umacr;llus</i>",
               "nul": "none: Latin <i>n&umacr;llus</i>", "ny": "say no: Latin <i>d&emacr;neg&amacr;re</i>, through French",
               "nihil": "nothing: Latin <i>nihil</i>", "nil": "nothing: Latin <i>n&imacr;l</i>",
               "neuter": "neither one: Latin <i>ne-uter</i>", "neutr": "neither one: Latin <i>ne-uter</i>"}.items():
    ROOT_PARTS.setdefault(_k, _v)
ROOT_SRC.update({k: "Indo-European Lexicon, <i>n&#277;, n&emacr;, nei</i>" for k in ("ny", "nihil", "nil")})
ROOT_SRC.update({k: "Pokorny, p. 756" for k in ("neuter", "neutr")})
for _k, _v in {"an-": "to, toward: ad- before n", "-ism": "a belief or a way of doing", "sense": "meaning; feeling", "stop": "come to an end",
               "fair": "just, right", "il-": "not: in- before l"}.items():
    PARTS.setdefault(_k, _v)
for _k, _v in {"true": "real, correct"}.items():
    PARTS.setdefault(_k, _v)
NE = {
    "slug": "ne", "root": "*ne", "gloss": "not", "kind": "a root family",
    "h1_s": "*ne means &lsquo;not&rsquo;",
    "lead": "*ne is a reconstructed root meaning not (Watkins 2011). English kept its own words from it, all starting with n: "
            "<i>no</i>, <i>not</i>, <i>nor</i>, <i>never</i>, <i>none</i>, <i>nothing</i> and <i>neither</i>. Latin had <i>neg&amacr;re</i>, to deny, and <i>n&umacr;llus</i>, none. "
            "The prefixes <i>un-</i> and <i>in-</i>, not, are the root too.",
    "watkins": "ne",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>ne</i>.",
    "drawn": ("nothing", "nothing, marked: no + thing"),
    "sources": [WSRC("ne"),
                ("Pokorny, <i>Indogermanisches etymologisches W&ouml;rterbuch</i> (Bern: Francke, 1959), pp. 756&ndash;758: n&#277;, n&emacr;, nei, the negation of a sentence, and n&#805;-, the negation of a word. Read in the University of Toronto scan", "https://archive.org/details/indogermanisches02pokouoft"),
                ("Indo-European Lexicon, n&#277;, n&emacr;, nei, after Pokorny: deny, negate, annul, null, nil, nihilism, annihilate, non-, un-, in-", "https://lrc.la.utexas.edu/lex/master/1355")],
    "roads": NE_ROADS, "clusters": NE_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("un", "Un- and in-: not, from the same root",
         ["Watkins (2011) lists a form of the root with no vowel, *n&#805;-, which gives Old English <i>un-</i>, Latin <i>in-</i> and Greek <i>a-</i> and <i>an-</i>. "
          "So the un- of <i>unkind</i> and the in- of <i>incorrect</i> are the same root as <i>no</i> and <i>not</i>. "
          "Only the Latin <i>in-</i> that means not is this root; the <i>in-</i> of <i>inform</i>, into, is a different one."],
         [("unkind", "un + kind"), ("incorrect", "in + cor + rect")]),
        ("one", "Not one: no meets one",
         ["Latin built two of its words for not with the word for one. De Vaan (2008, p. 403) takes <i>n&omacr;n</i>, not, from <i>*ne oinom</i>, not one. "
          "He takes <i>n&umacr;llus</i>, none, from <i>ne</i> + a small form of <i>oinos</i>, the old spelling of <i>&umacr;nus</i> (p. 642). "
          "English did the same with its own words: <i>none</i> is not one. So this family and <a href=\"oino.html\">*oi-no-</a> meet twice."],
         [("none", ""), ("null", "")]),
    ],
    "students": ["no", "not", "never", "nothing", "nobody", "unkind"],
    "s_lead": "These words come from an old root that means <i>not</i>.",
    "s_pair": [("no", "Not any."), ("nothing", "Not anything.")],
    "s_paras": ["<b>no + thing</b>: not a thing.",
                "<b>no + body</b>: not a person.",
                "<b>un + kind</b>: not kind. Un- is the same root."],
    "uc": "made 2 December 2026 from Watkins 2011, <i>ne</i>; built out 5 December 2026 from Pokorny (pp. 756&ndash;758) and the Indo-European Lexicon.",
    "label": "Root family: *ne",
    "desc": "A family of no and not: the root *ne, not, and no, not, nor, never, nothing, nobody, none, naughty, negative, neglect, and the prefixes un- and in-.",
}
ROOTS = ROOTS + [NE]


# human, a base family: hum + an (2 December 2026). Dante asked whether human is hum + an, putting it in a much larger
# family. The OED (human, adj., etymology, pasted by Dante that day) gives classical Latin humanus as "the same base as
# homin-, homo" + -anus, the -an suffix, "although the origin of the vocalism is unclear", and says human and humane split
# apart in meaning from the 18th century, not fixed until the end of the 19th. He agreed to: base hum, a person; -an and
# its form -ane; humus and humble as cousins through the root only. Watkins 2011, dhghem-, earth: 4 (Latin humus, earth:
# humble, humility, humus, exhume), 5a (Latin homo, human being, from *(dh)ghom-on-, "earthling"), 5b (Latin humanus,
# human, humane, "in part from dhghem-"). Dante's study of human was on hold until the link with humus was checked.
OED_HUMAN = ("<i>Oxford English Dictionary</i>, <i>human</i>, adj., etymology: Latin <i>h&umacr;m&amacr;nus</i>, from &ldquo;the same base as "
             "<i>homin-</i>, <i>hom&omacr;</i>&rdquo; + <i>-&amacr;nus</i>, the -an suffix; the vowel unexplained", "https://www.oed.com/dictionary/human_adj")
HUMAN = {
    "slug": "human", "root": "hum", "gloss": "a person", "kind": "a base family",
    "h1_s": "hum: a person",
    "lead": "<i>Human</i> is <b>hum</b> + an. Latin <i>h&umacr;m&amacr;nus</i> was built on the same base as <i>hom&omacr;</i>, a person, "
            "with the suffix <i>-&amacr;nus</i>, English -an (<i>Oxford English Dictionary</i>). It is the -an of <i>Roman</i> and <i>urban</i>. "
            "<i>Humane</i> is the same Latin word, spelled with -ane.",
    "watkins": "dhghem-",
    "drawn": ("human", "human, marked: hum + an, the a reaching back to the u"),
    "sources": [OED_HUMAN, WSRC("dhghem-", ": Latin <i>hom&omacr;</i>, <i>humus</i> and <i>h&umacr;m&amacr;nus</i>"),
                ("Michiel de Vaan, <i>Etymological Dictionary of Latin and the other Italic Languages</i> (Brill, 2008), pp. 287&ndash;288, <i>hom&omacr;</i>, and p. 292, <i>humus</i>: <i>hom&omacr;</i> an earthling; the explanation of <i>h&umacr;m&amacr;nus</i> unknown", "")],
    "flow_sub": "Every word in the family on one base. Tap parts to build a word, or tap a word to light its path.",
    "spell_h": "One base: hum, with -an or -ane",
    "spell_sub": "<b>Hum</b> is not a word on its own, so its vowel is set by what joins it. The a of -an reaches back over the m, "
                 "and the u spells its name: hu | man. In <i>humanity</i> the stress moves onto man and the a is short. In <i>humane</i> the silent e makes the a long.",
    "spell_drawn": [("human", "hum + an: the a reaches back to the u"), ("humanity", "hum + an + ity: the a is short"),
                    ("humane", "hum + ane: the silent e marks the a as long")],
    "fam_sub": "Each word with its parts and what it means, grouped by what joins <i>hum</i>.",
    "branches": [
        ("With -an", "<b>hum</b> + an: a person, or having to do with people.", [
            ("human", ["hum", "-an"], "hum", "a person; having to do with people"),
            ("humans", ["hum", "-an", "-s"], "hum", "people"),
            ("humanly", ["hum", "-an", "-ly"], "hum", "in a way a person can"),
            ("humanity", ["hum", "-an", "-ity"], "hum", "all people; the quality of being kind"),
        ]),
        ("With -ane", "<b>hum</b> + ane: kind to people and animals.", [
            ("humane", ["hum", "-ane"], "hum", "kind; causing as little pain as possible"),
            ("humanely", ["hum", "-ane", "-ly"], "hum", "in a humane way"),
        ]),
        ("With a prefix", "A prefix before <b>hum</b> + an.", [
            ("inhuman", ["in-", "hum", "-an"], "hum", "cruel; not human"),
            ("superhuman", ["super-", "hum", "-an"], "hum", "beyond what a person can do"),
            ("nonhuman", ["non-", "hum", "-an"], "hum", "not human"),
        ]),
        ("Joined to a word", "<b>hum</b> + an joined to another word.", [
            ("humankind", ["hum", "-an", "kind"], "hum", "all people"),
        ]),
    ],
    "extra": [
        ("an", "Human, Roman, urban: the -an family",
         ["The -an of <i>human</i> is Latin <i>-&amacr;nus</i>, of or belonging to (<i>Oxford English Dictionary</i>). "
          "It is the -an of <i>Roman</i>, <i>urban</i> and <i>Canadian</i>. Latin <i>urb&amacr;nus</i> gave both <i>urban</i> and <i>urbane</i>, "
          "and <i>h&umacr;m&amacr;nus</i> gave both <i>human</i> and <i>humane</i>.",
          "By the OED&rsquo;s account, <i>human</i> and <i>humane</i> were one word that split. The two meanings parted from the 18th century, "
          "and the split was not fixed until the end of the 19th. Stress on the second syllable went with the kind meaning, <i>humane</i>."],
         [("human", "hum + an"), ("humane", "hum + ane")]),
        ("earth", "Human, humus and humble: cousins",
         ["The OED gives <i>h&umacr;m&amacr;nus</i> the base of <i>hom&omacr;</i>, a person, and calls the origin of its vowel unclear. "
          "<i>Hom&omacr;</i> has an o, and <i>h&umacr;m&amacr;nus</i> a long u. It does not mention <i>humus</i>, earth.",
          "Watkins (2011) traces <i>hom&omacr;</i> itself to the root *dhghem-, earth, as an earthling. He lists <i>humus</i>, earth, and <i>humble</i> under the same root, "
          "and says <i>h&umacr;m&amacr;nus</i> is from it only &ldquo;in part&rdquo;. So <i>humble</i> and <i>humus</i> are cousins of <i>human</i> through the root, not members of this family. "
          "That is why <i>hum</i> here means a person, not earth.",
          "De Vaan (2008, pp. 287&ndash;288) agrees on <i>hom&omacr;</i>: an earthling, from the word for earth, with relatives in Old Latin <i>hem&omacr;nem</i>, Oscan <i>humuns</i>, men, "
          "Gothic <i>guma</i> and Lithuanian <i>&zcaron;mon&#279;s</i>, people. On <i>h&umacr;m&amacr;nus</i> he is blunter than the OED: its explanation is unknown. "
          "One proposal he reports takes it from an old word for earth, <i>*h&umacr;m</i>, which would make <i>hum</i> earth after all. He also notes the problems with it. "
          "This page keeps <i>hum</i> as a person, which every source accepts.",
          "So the long u in <i>human</i> is not a sign of a second part here. Every proposal de Vaan (2008) reports keeps it inside the earth root. They differ on which old form, and which sound change, gave Latin its long u. That reading of the proposals is ours."],
         [("humble", "")]),
        ("man", "Human has no man in it",
         ["<i>Human</i> ends in the letters m, a, n, but it isn&rsquo;t hu + man. It is hum + an (<i>Oxford English Dictionary</i>). "
          "The <i>man</i> of <i>woman</i> is the English word <i>man</i>, from a different root, <i>man-</i>1 (Watkins 2011). "
          "The <i>groom</i> of <i>bridegroom</i> is the earth root again: Old English <i>guma</i>, a man (Watkins 2011)."],
         [("human", "hum + an"), ("woman", "")]),
    ],
    "students": ["human", "humans", "humanity", "humane", "inhuman", "humankind"],
    "s_lead": "These words are built on <b>hum</b>. It means a person.",
    "s_pair": [("human", "A person."), ("humane", "Kind to people and animals.")],
    "s_paras": ["<b>hum + an</b>: human.",
                "<b>hum + an + ity</b>: all people.",
                "<b>hum + ane</b>: kind.",
                "<b>Human</b> has no <i>man</i> in it."],
    "uc": "made 2 December 2026, as hum + an the same day, from the OED&rsquo;s <i>human</i>, adj., and Watkins 2011, <i>dhghem-</i>. "
          "The origin of the long u is unexplained.",
    "label": "Base family: hum",
    "desc": "The base hum, a person, and its family: human, humans, humanly, humanity, humane, humanely, inhuman, superhuman, nonhuman and humankind, with the -an of Roman and urban.",
}
for _k, _v in {"hum": "a person: Latin <i>h&umacr;m&amacr;nus</i>, from the base of <i>hom&omacr;</i>"}.items():
    ROOT_PARTS.setdefault(_k, _v)
for _k, _v in {"-an": "of, belonging to: Latin <i>-&amacr;nus</i>, as in <i>Roman</i>, <i>urban</i>, <i>human</i>",
               "-ane": "of, belonging to: a form of <i>-an</i>, as in <i>humane</i>, <i>urbane</i>"}.items():
    PARTS.setdefault(_k, _v)
ROOT_SRC.setdefault("hum", "Oxford English Dictionary, <i>human</i>, adj.")
PART_SRC.setdefault("-an", "Oxford English Dictionary, <i>human</i>, adj."); PART_SRC.setdefault("-ane", "Oxford English Dictionary, <i>human</i>, adj.")
ROOTS = ROOTS + [HUMAN]

# Sources for the new families' parts (2 December 2026): each part's meaning is from its family's Watkins entry.
for _ks, _e in [("the this that these those then than there thus they them their", "to-"),
                ("who whose whom what why which when whether how", "kwo-"),
                ("no n nor never naught neg null", "ne"), ("one once on an any un uni inch ounce", "oi-no-"),
                ("right rect reg rule rul rail rich", "reg-"), ("share shar shear sharp short shirt skirt score shore", "sker-1"),
                ("port fare", "per-2")]:
    for _k in _ks.split(): ROOT_SRC.setdefault(_k, W(_e))
ROOT_SRC.setdefault("kind", W("gena-"))
PART_SRC.setdefault("sup-", "upo"); PART_SRC.setdefault("cor-", "kom")


# De Vaan (2008), read 3 December 2026 from the copy Dante attached: one source line per family, with pages.
DE_VAAN_SRC = {'leg': 'pp. 332, 337: <i>leg&omacr;</i>, to gather, to read; <i>l&emacr;x</i>, law, perhaps a collection of rules', 'deuk': 'p. 181: <i>d&umacr;c&omacr;</i>, from a root meaning to draw', 'sem': 'p. 564: <i>similis</i> and <i>simul</i>, with Gothic <i>simle</i>, once', 'med': 'pp. 368, 384: <i>medeor</i>, to heal, from to measure; <i>modus</i>', 'leuk': 'p. 355: <i>l&umacr;x</i>, light', 'per': 'p. 446: <i>exper&imacr;r&imacr;</i> and <i>per&imacr;culum</i> with <i>pari&omacr;</i>, under a root meaning to provide', 'steg': 'p. 608: <i>teg&omacr;</i>, to cover, and <i>toga</i>', 'aug': 'p. 61: <i>auge&omacr;</i>, to increase', 'skribh': 'p. 546: <i>scr&imacr;b&omacr;</i>, first to carve', 'spek': 'p. 578: <i>speci&omacr;</i>, to see', 'ghend': 'p. 487: <i>prehend&omacr;</i>, from <i>prae</i> + a root meaning to grab', 'gno': 'pp. 267, 413, 414: <i>gn&amacr;rus</i>, <i>n&omacr;sc&omacr;</i>; <i>nota</i> not from the root', 'skei': 'p. 545: <i>sci&omacr;</i>, to know, from a root meaning to cut, incise', 'ar': 'pp. 55, 56, 434, 519, 524: <i>ars</i>, <i>artus</i>, <i>ord&omacr;</i>, <i>reor</i>, <i>r&imacr;tus</i>', 'sta': 'p. 589: <i>st&omacr;</i>, to stand', 'gene': 'pp. 260, 400: <i>gign&omacr;</i>, <i>n&amacr;scor</i>', 'form': 'p. 233: <i>forma</i>, origin uncertain', 'port': 'p. 482: <i>porta</i>, <i>portus</i>, <i>port&omacr;</i>: crossed, a crossing', 'sker': 'pp. 94, 158: <i>car&omacr;</i>; <i>curtus</i>, cut off, kin to Old High German <i>sceran</i>', 'reg': 'pp. 517, 522: <i>reg&omacr;</i>, to stretch, direct; <i>r&emacr;x</i>, king', 'oino': 'p. 642: <i>&umacr;nus</i>, Old Latin <i>oino</i>; <i>uncia</i>; <i>n&umacr;llus</i>', 'ne': 'pp. 285, 403, 642: <i>n&omacr;n</i> from not one; <i>nihil</i> from not a bit; <i>n&umacr;llus</i>', 'kwo': 'p. 507: <i>qu&imacr;</i>, <i>quae</i>, <i>quod</i>', 'sign': 'p. 555: <i>sequor</i>, to follow'}
for _R in ROOTS:
    if _R["slug"] in DE_VAAN_SRC:
        _t = ('Michiel de Vaan, <i>Etymological Dictionary of Latin and the other Italic Languages</i> (Brill, 2008)' + ", " + DE_VAAN_SRC[_R["slug"]], "")
        if _t not in _R["sources"]: _R["sources"] = list(_R["sources"]) + [_t]

# The OED's free factsheets (2 December 2026). Dante asked to source the site from the OED; until his account is set up,
# each family's words were checked against the factsheet every OED entry shows without a subscription: how the word came
# into English (inherited, or borrowed from which language), its source words, and its earliest known use. The pages
# changed where the factsheet adds to or differs from them (scope, sport, nickname, carnival, surge, thence, lest and
# others); every family lists it as a source.
OED_FACTSHEETS = ("<i>Oxford English Dictionary</i>, factsheets: how each word came into English, and its earliest known use. Checked 2 December 2026", "https://www.oed.com/")
for _R in ROOTS:
    if OED_FACTSHEETS not in _R["sources"]: _R["sources"] = list(_R["sources"]) + [OED_FACTSHEETS]

# Merriam-Webster entries for the families above this line are held in "mw_sources", so that they list last.
for _R in ROOTS: _R["sources"] = list(_R["sources"]) + _R.pop("mw_sources", [])

def bold_root(word, spelling):
    i = word.find(spelling)
    return html.escape(word) if i < 0 else html.escape(word[:i]) + "<b>" + html.escape(spelling) + "</b>" + html.escape(word[i + len(spelling):])


# ------------------------------------------------------------------ the clusters
def part_key(p): return p.replace("(", "").replace(")", "").split("+")[0].split(">")[0]   # -ur(e) is -ure; scrib(e)+b is scribe; -ity>i is -ity
def part_kind(p, spells):
    if p.endswith("-"): return "pre"
    if p.startswith("-"): return "suf"
    return "root" if p in spells or part_key(p) in spells or part_key(p) + "e" in spells else "base"


def cluster_words(R):
    """Every (cluster, word, parts, meaning, the spelling to bold) on the page, in order."""
    out = []
    for c in R["clusters"] + R.get("debated", {}).get("clusters", []):
        for group in c["groups"]:
            for item in group:
                w, parts, mean = item[:3]
                bold = item[3] if len(item) > 3 else next((p for p in parts if p in c["spells"]), None)
                if bold is None:                   # a base with a join (scrib(e), scrib(e)+b): bold what the word shows; none for a word with no sum
                    bold = next((p.split("+")[0].split("(")[0] for p in parts if part_key(p) in c["spells"]), "")
                out.append((c, w, parts, mean, bold))
    return out


def old_note(R):
    """The first three sources, for a family without its own cite line."""
    return "Forms and meanings: " + ("; ".join(dict.fromkeys(re.split(r" \(|:|, which|, with|, after", re.sub(r"<[^>]+>", "", t))[0].strip()
                                                        for t, _ in R.get("sources", [])[:3])) or "see Sources below") + "."


def clusters_html(R):
    import tree                                                   # Dante's word tree, one of the views (5 December 2026)
    tree_blk = tree.block(R, cluster_words(R))
    tree_btn = '<button type="button" role="radio" aria-checked="false" data-v="tree">Word tree</button>' if tree_blk else ""
    """The roads in, the drill-down by spelling, and the glossary of parts, with the data the script reads."""
    words = cluster_words(R)
    carriers = {}                                                      # part -> the words that carry it
    for c, w, parts, mean, bold in words:
        for p in parts or []:
            carriers.setdefault(part_key(p), [])
            if w not in carriers[part_key(p)]: carriers[part_key(p)].append(w)
    import parts as PT                                                 # common affixes (un-, -ly, -ness) are glossed once, in parts.MEANS
    meaning = lambda k: R["parts"].get(k) or R["root_parts"].get(k) or PT.MEANS.get(k)
    missing = [k for k in carriers if not meaning(k)]
    assert not missing, f"parts with no meaning: {missing}"

    counts = {c["key"]: sum(len(g) for g in c["groups"]) for c in R["clusters"]}
    chip = lambda k, label: f'<a class="cchip" href="#c-{k}" data-c="{k}"><b>{label}</b></a>'
    roads = "".join(f'<tr><td>{src}</td><td>{mean}</td><td class="rchips">{"".join(chip(k, l) for k, l in spells)}</td></tr>'
                    for src, mean, spells in R["roads"])
    chips = "".join(f'<a class="cchip" href="#c-{c["key"]}" data-c="{c["key"]}" role="tab" aria-controls="c-{c["key"]}">'
                    f'<b>{c["label"]}</b><span>{counts[c["key"]]} word{"s" if counts[c["key"]] != 1 else ""}</span></a>' for c in R["clusters"])

    def wsum(c, w, parts, mean, bold):
        link = f'<a class="rw" href="{etym(w, R["slug"])}">{bold_root(w, bold)}</a>'
        if not parts:
            return (f'<div class="wsum" id="{doors.word_id(w)}"><span class="sum plainw">{link}</span>'
                    f'<span class="rm">{mean}</span></div>')
        btns = '<span class="pl"> + </span>'.join(
            f'<button type="button" class="part {part_kind(p, c["spells"])}" data-p="{html.escape(part_key(p))}">{PT.split_part(p)[1]}</button>'
            for p in parts)
        return (f'<div class="wsum" id="{doors.word_id(w)}"><span class="sum">{btns}<span class="to"> &rarr; </span>{link}</span>'
                f'<span class="rm">{mean}</span></div>')

    # Marginal or debated: the same word sums, their parts as plain text (the drill-down's script works on its own panels)
    deb = R.get("debated")
    def wsum_plain(c, w, parts, mean, bold):
        link = f'<a class="rw" href="{etym(w, R["slug"])}">{bold_root(w, bold)}</a>'
        if not parts:
            return f'<div class="wsum" id="{doors.word_id(w)}"><span class="sum plainw">{link}</span><span class="rm">{mean}</span></div>'
        ps = '<span class="pl"> + </span>'.join(f'<span class="part {part_kind(p, c["spells"])}">{html.escape(p.strip("-"))}</span>' for p in parts)
        return f'<div class="wsum" id="{doors.word_id(w)}"><span class="sum">{ps}<span class="to"> &rarr; </span>{link}</span><span class="rm">{mean}</span></div>'
    debated = ""
    if deb:
        blocks = "".join(
            f'<div class="dcl" id="c-{c["key"]}"><h3><b>{c["label"]}</b>: {c["head"]}</h3><p class="rh">{c["road"]}.</p><p class="cnote">{c["why"]}</p>'
            + "".join('<div class="cgroup">' + "".join(wsum_plain(c2, w, p, m, b) for c2, w, p, m, b in words if c2 is c and w in [it[0] for it in g]) + "</div>" for g in c["groups"])
            + "</div>" for c in deb["clusters"])
        debated = f"""<section class="about t-only debated" aria-labelledby="deb-h"><div class="wrap">
<h2 id="deb-h">Marginal or debated</h2>
<p class="sub">{deb["lead"]}</p>
{f'<p class="srcnote">{R["cite"]}</p>' if R.get("cite") else ""}
{blocks}
</div></section>
"""

    panels = []
    for c in R["clusters"]:
        groups = "".join('<div class="cgroup">' + "".join(wsum(c, w, p, m, b) for c2, w, p, m, b in words
                                                          if c2 is c and w in [it[0] for it in g]) + "</div>" for g in c["groups"])
        note = f'<p class="cnote">{c["note"]}</p>' if c.get("note") else ""
        import matrix                                                  # one matrix per base spelling (24 November 2026)
        csums = [(w, p) for c2, w, p, m, b in words if c2 is c and p]
        note += "".join(matrix.build(sp, csums, label=sp, up="../") for sp in c["spells"])
        panels.append(f'<section class="cpanel" id="c-{c["key"]}" data-c="{c["key"]}" role="tabpanel" aria-labelledby="c-{c["key"]}-h">'
                      f'<h3 id="c-{c["key"]}-h"><b>{c["label"]}</b>: {c["head"]}</h3><p class="rh">{c["road"]}.</p>{note}{groups}</section>')

    def gloss(keys, title):
        rows = "".join(f'<div class="pg" id="p-{re.sub(r"[^a-z]+", "", k)}"><dt>{html.escape(k)}</dt><dd>{meaning(k)}. '
                       + (f'<span class="psrc">{part_src(k, R)}.</span> ' if part_src(k, R) else "") +
                       f'<span class="pin">In {", ".join(carriers[k])}.</span></dd></div>' for k in keys)
        return f'<div class="pgcol"><h3>{title}</h3><dl class="pgloss">{rows}</dl></div>'
    ordered = list(carriers)
    pre = [k for k in ordered if k.endswith("-")]
    suf = [k for k in ordered if k.startswith("-")]
    base = [k for k in ordered if not k.endswith("-") and not k.startswith("-") and k in R["parts"]]
    roots = [k for k in ordered if k in R["root_parts"]]

    data = {"parts": {k: {"m": meaning(k), "s": part_src(k, R), "w": v} for k, v in carriers.items()},
            "ids": {w: doors.word_id(w) for c, w, *_ in words}}
    script_data = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    # The words come first and where they come from comes after them (1 January 2027: the learner's part of a page is on top
    # and the teacher's under it; 19 December 2026: "flows come first and what is said about them comes after").
    return f"""<section class="about cx" aria-labelledby="fam-h"><div class="wrap">
<h2 id="fam-h">The words, by spelling of the root</h2>
<p class="sub t-only">Each word is shown as a <a href="../definitions.html#def-word-sum">word sum</a>. The root&rsquo;s spelling is in red. Tap a part to see its meaning and the other words that have it. Each word links to its entry in Etymonline, the source for its history.</p>
{f'<p class="srcnote t-only">{R["cite"]}</p>' if R.get("cite") else ""}
<div class="mx-switch t-only" role="radiogroup" aria-label="View"><button type="button" role="radio" aria-checked="true" data-v="sums">Word sums</button><button type="button" role="radio" aria-checked="false" data-v="matrix">Flow and matrix</button>{tree_btn}</div>
<p class="sub mx-note t-only">The word flow is Dante Wetherow&rsquo;s, after the word matrix of Melvyn Ramsden and Pete Bowers. The base is in the middle; an arrow joins two parts only where they sit side by side in a word of the family. The Matrix button shows the same words in Ramsden&rsquo;s boxes, where any part can be tried with any other. Right to left gives a literal gloss, read from the last part back. <a href="../art-and-science.html">How sums, flows and matrices work</a>.</p>
{tree_blk}<nav class="cchips" role="tablist" aria-label="The root&rsquo;s spellings">{chips}</nav>
<div class="cpanels">{"".join(panels)}</div>
<div class="pcard" hidden aria-live="polite"></div>
<script type="application/json" id="cx-data">{script_data}</script>
</div></section>
{debated}<section class="about t-only" aria-labelledby="rd-h"><div class="wrap">
<h2 id="rd-h">Where the words come from</h2>
<p class="sub">{("The words came into English by " + doors.NUMBER[len(R["roads"])].lower() + " routes, and each route gave its own spellings.") if len(R["roads"]) > 1 else "The words came into English by one route, with one spelling."} This is the <a href="../definitions.html#def-diachronic">diachronic</a> view: how the words came to be.{" Choose a spelling to see its words." if len(R["clusters"]) > 1 else ""}</p>
<div class="roads-wrap"><table class="roads"><thead><tr><th>From</th><th>Meaning</th><th>Spellings in English</th></tr></thead><tbody>{roads}</tbody></table></div>
<p class="srcnote">{R.get("cite") or old_note(R)}</p>
</div></section>
<section class="about t-only" aria-labelledby="pt-h"><div class="wrap">
<h2 id="pt-h">The parts and their meanings</h2>
<p class="sub">Each part in the word sums above, with the words that have it.</p>
<div class="pgcols">{gloss(roots, "The root&rsquo;s spellings")}{gloss(pre, "Before the root")}{gloss(suf, "After the root")}{gloss(base, "Other roots") if base else ""}</div>
</div></section>
<script>{CX_JS}</script>
{matrix.JS}{tree.JS if tree_blk else ""}
"""


CX_JS = """
(function () {
  var cx = document.querySelector('.cx'); if (!cx) return;
  var data = JSON.parse(document.getElementById('cx-data').textContent);
  var panels = [].slice.call(cx.querySelectorAll('.cpanel'));
  var chips = [].slice.call(document.querySelectorAll('.cchip'));
  var card = cx.querySelector('.pcard');
  document.documentElement.classList.add('cx-on');
  function open(key, setHash) {
    if (!panels.some(function (p) { return p.dataset.c === key; })) return;
    panels.forEach(function (p) { p.classList.toggle('on', p.dataset.c === key); });
    chips.forEach(function (c) {
      var on = c.dataset.c === key;
      c.classList.toggle('on', on);
      if (c.getAttribute('role') === 'tab') c.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    card.hidden = true; clearSel();
    if (setHash) history.replaceState(null, '', '#c-' + key);
  }
  function clearSel() { [].forEach.call(cx.querySelectorAll('.part.sel'), function (b) { b.classList.remove('sel'); }); }
  function show(btn) {
    var key = btn.dataset.p, info = data.parts[key]; if (!info) return;
    var row = btn.closest('.wsum');
    var others = info.w.map(function (w) {
      return '<a href="#' + data.ids[w] + '" data-w="' + w + '">' + w + '</a>';
    }).join(', ');
    card.innerHTML = '<p><b>' + key + '</b> ' + info.m + '.' + (info.s ? ' <span class="psrc">' + info.s + '.</span>' : '') + '</p><p class="pin">In ' + others + '.</p>';
    row.parentNode.insertBefore(card, row.nextSibling);
    card.hidden = false; clearSel();
    [].forEach.call(cx.querySelectorAll('.part'), function (b) { if (b.dataset.p === key) b.classList.add('sel'); });
  }
  function goWord(id, scroll) {
    var el = document.getElementById(id); if (!el || !el.closest('.cpanel')) return false;
    open(el.closest('.cpanel').dataset.c, false);
    [].forEach.call(cx.querySelectorAll('.wsum.hit'), function (r) { r.classList.remove('hit'); });
    el.classList.add('hit');
    if (scroll) el.scrollIntoView({ block: 'center' });
    return true;
  }
  chips.forEach(function (c) {
    c.addEventListener('click', function (e) {
      e.preventDefault(); open(c.dataset.c, true);
      if (!c.closest('.cchips')) cx.scrollIntoView({ block: 'start' });
    });
  });
  cx.addEventListener('click', function (e) {
    var b = e.target.closest('.part'); if (b) { show(b); return; }
    var a = e.target.closest('.pcard a[data-w]');
    if (a) { e.preventDefault(); var id = data.ids[a.dataset.w]; history.replaceState(null, '', '#' + id); goWord(id, true); }
  });
  function fromHash(scroll) {
    var h = decodeURIComponent(location.hash.slice(1));
    if (h.indexOf('c-') === 0 && panels.some(function (p) { return p.dataset.c === h.slice(2); })) { open(h.slice(2), false); return; }
    if (h.indexOf('w-') === 0 && goWord(h, scroll)) return;
    if (!panels.some(function (p) { return p.classList.contains('on'); })) open(panels[0].dataset.c, false);
  }
  window.addEventListener('hashchange', function () { fromHash(true); });
  fromHash(true);
})();
"""


# ------------------------------------------------------------------ the pages
def write(OUT, page, header, footer, X):
    """Each family's page; returns the family's words, their links and the family's label, for the search."""
    (OUT / "roots").mkdir(exist_ok=True)
    found = []
    def drawn_row(items):
        return ('<div class="words rrow">' + "".join(
            f'<figure class="word">{X["svg_of"](it[0], 46, code=it[2] if len(it) > 2 else None, label=f"{it[0]}, marked")}<figcaption>{it[1]}</figcaption></figure>'
            for it in items) + "</div>") if items else ""
    import parts as PT
    sums = PT.collect(X)[0]
    for R in ROOTS:
        if R.get("clusters"):
            middle = clusters_html(R)
            for c, w, *_ in cluster_words(R):
                found.append((w, f"roots/{R['slug']}.html#{doors.word_id(w)}", R["label"]))
            spell_of = {w: bold for c, w, p, m, bold in cluster_words(R)}
        else:
            spell = drawn_row(R["spell_drawn"])
            cards = []
            for lang, head, words in R["branches"]:
                items = []
                for w, parts, sp, mean in words:
                    ws = PT.sum_buttons(sums[w]["parts"], root=R["root"]) if parts and w in sums else ""
                    items.append(f'<li id="{doors.word_id(w)}" data-w="{html.escape(w)}"><a class="rw" href="{etym(w, R["slug"])}">{bold_root(w, sp)}</a>'
                                 + (f'<span class="rs">{ws}</span>' if ws else "") + f'<span class="rm">{mean}</span></li>')
                    found.append((w, f"roots/{R['slug']}.html#{doors.word_id(w)}", R["label"]))
                cards.append(f'<section class="rbranch"><h3>{lang}</h3><p class="rh">{head}</p><ul>{"".join(items)}</ul></section>')
            import matrix                                              # a word flow for a base family too (1 December 2026, Dante: hap)
            fsums = matrix.branch_sums(R)
            flow = matrix.build(R["root"], fsums, label=R["root"], up="../")
            import tree                                                # the word tree beside the flow (5 December 2026)
            tb = tree.block(R, [])
            sw = ('<div class="mx-switch ft-switch t-only" role="radiogroup" aria-label="View"><button type="button" role="radio" aria-checked="true" data-v="matrix">Word flow</button>'
                  '<button type="button" role="radio" aria-checked="false" data-v="tree">Word tree</button></div>') if tb else ""
            flow = f"""<section class="about cx ftx" aria-labelledby="flow-h"><div class="wrap">
<h2 id="flow-h">The word flow</h2>
{sw}<p class="sub t-only mx-note">{R.get("flow_sub", "")}</p>
{tb}<div class="ft-flow">{flow}</div>{matrix.JS}{tree.JS if tb else ""}
</div></section>
""" if flow else ""
            middle = f"""<section class="about t-only" aria-labelledby="sp-h"><div class="wrap">
<h2 id="sp-h">{R["spell_h"]}</h2>
<p class="sub">{R["spell_sub"]}</p>
{spell}
</div></section>
{flow}<section class="about t-only" aria-labelledby="fam-h"><div class="wrap">
<h2 id="fam-h">The family</h2>
<p class="sub">{R["fam_sub"]}</p>
<div class="rbranches">{"".join(cards)}</div>
</div></section>
"""
            spell_of = {w: sp for _, _, words in R["branches"] for w, _, sp, _ in words}
        kids = "".join(f'<li>{bold_root(w, spell_of[w])}</li>' for w in R["students"])
        dw, dl = R["drawn"][:2]
        drawn = X["svg_of"](dw, 58, label=dl)
        import landing          # *leg- has legomorphic built up a layer at a time, as the home page had until 12 November 2026
        drawn_hero = landing.lego_block(X["LW"]) if R["slug"] == "leg" else drawn
        extra = "".join(f"""<section class="about t-only" aria-labelledby="{sid}-h"><div class="wrap">
<h2 id="{sid}-h">{head}</h2>
{"".join(f'<p class="sub">{t}</p>' for t in paras)}
{drawn_row(row)}{more[0] if more else ""}
</div></section>
""" for sid, head, paras, row, *more in R.get("extra", []))      # a fifth item is an illustration: a timeline, a stress walk
        # The learner's view can carry a marked pair and a few short lines (the *per- word study, 19 November 2026).
        s_more = ""
        if R.get("s_pair"):
            pair = "".join(f'<figure class="word">{X["svg_of"](w, 72, label=f"{w}, marked")}<figcaption>{c}</figcaption></figure>' for w, c in R["s_pair"])
            s_more = f'<div class="words rrow s-pair">{pair}</div>' + "".join(f'<p class="s-line">{x}</p>' for x in R.get("s_paras", []))
        srcs = "".join(f'<li><a href="{u}">{t}</a></li>' if u else f"<li>{t}</li>" for t, u in R["sources"])
        import studies                                    # a word study for this family links from here (20 November 2026)
        study_line = "".join(f'<p class="rstudy"><a class="btn" href="../{studies.link(s)}">Word study: {s["title"]}</a> <span class="t-only">a presentation for learners, built a piece at a time</span></p>\n'
                             for s in studies.for_page(f'roots/{R["slug"]}.html'))
        def fam_root_line(R):                            # the root, lower down and cited (22 December 2026)
            if R["kind"].startswith("a base family"): return f'An English base, <i>{R["root"]}</i>: {R["gloss"]}.'
            may = "which may have meant" if "may mean" in R["h1_s"] else "which meant"
            cite = f' ({W(R["watkins"])})' if R.get("watkins") else f' ({_why_roots.ROOT_SRC[R["slug"]]})'
            return f'From the root <i>{R["root"]}</i>, {may} {R["gloss"]}{cite}.'
        import lesson_path                               # a lesson path on top of the page (24 December 2026)
        lp = lesson_path.block(R, X, cluster_words) if R.get("lesson") else ""
        top = (f'<p class="fam-root t-only">{fam_root_line(R)} You teach the spellings and what they mean. The root is here so that the family can be checked, and nobody needs to learn it: <a href="../why-roots.html">what a root is, and why it is on this page</a>.</p>\n'
               f'<p class="lead t-only">{R["lead"]}</p>\n{"" if lp else study_line}<div class="door-word t-only">{drawn_hero}</div>')
        body = f"""{header(1)}
<main class="root-page">
<section class="hero"><div class="wrap">
<p class="eyebrow t-only">Parts &middot; {R["kind"]}</p>
<h1>{R["name"]}</h1>
<p class="fam-sp">{" &middot; ".join(f"<b>{x}</b>" for x in R["spell_line"].split(", "))}</p>
{top if not lp else study_line}
</div></section>
{lp}{'<div id="lp-whole">' if lp else ""}{f'<section class="about t-only"><div class="wrap">{top}</div></section>' if lp else ""}<section class="about s-only"><div class="wrap">
<p class="s-lead">{R["s_lead"]}</p>
<ul class="rkids">{kids}</ul>
{s_more}
</div></section>
{middle}{extra}<section class="about t-only" aria-labelledby="src-h"><div class="wrap prose">
<h2 id="src-h">Sources</h2>
<ul>{srcs}</ul>
<p>More on these writers and studies is on the <a href="../credits.html">Credits</a> page.</p>
{X["uc"](R["uc"])}
</div></section>{"</div>" if lp else ""}
</main>
{lesson_path.JS if lp else ""}{"" if R.get("clusters") else PT.pop_js("../")}
{footer(1)}"""
        (OUT / "roots" / f"{R['slug']}.html").write_text(page(f"{html.unescape(R['title'])} · Sounds and Words, Assembled", body, 1, R["desc"]), encoding="utf-8")
    return found


# ------------------------------------------------------------------ *ster-: to spread (5 December 2026)
# Dante asked for a flow for struct and its root. Read on 5 December 2026: Merriam-Webster (structure, destroy,
# destruction, construe, instrument), Wiktionary (struō) and the Indo-European Lexicon (ster-), which lists construct,
# instruct, instrument, obstruct, industry, destroy and structure under the root. Our Watkins list has *ster-² with
# destroy; the Watkins page was not reread for the other words, so they are cited to the sources that were.
# Pokorny's own entry was read the same day from the scan Dante supplied (Bern: Francke, 1959; University of Toronto
# copy, Internet Archive, part 3): pp. 1029-1031, ster-, stere- : stre-, steru- : streu-, "ausbreiten, ausstreuen".
# Under the extension streu- (p. 1030) he gives Latin struo, -ere (struxi, structum "mit analog. Gutt. nach Verben mit
# v aus gw"), "uebereinander breiten, schichten, aufbauen"; on p. 1031 Gothic straujan and Old English streowian,
# streaw. He lists no modern English words, so construct and the rest stay with the Lexicon and Merriam-Webster.
# Twin bases, as scribe and script: strue from struere, struct from its past form structus. The t marks the past form;
# the c is the stem's own consonant (struxī, structus). Dante agreed, 5 December 2026, to treat struct as one base.
for _k, _v in {"infra-": "below, under"}.items():
    PARTS.setdefault(_k, _v)
ROOT_PARTS.update({
    "strue": "build, heap up: Latin <i>struere</i>",
    "stru": "build, arrange: Latin <i>struere</i>",
    "struct": "built: Latin <i>structus</i>",
    "stroy": "pull down: Old French <i>destruire</i>, from Latin <i>d&emacr;struere</i>",
})
STER_ROADS = [("Latin <i>struere</i>", "to heap up, to build", [("strue", "strue")]),
              ("its past form <i>structus</i>", "built", [("struct", "struct")]),
              ("Old French <i>destruire</i>, from Latin <i>d&emacr;struere</i>", "to pull down", [("stroy", "stroy")])]
STER_CLUSTERS = [
    {"key": "strue", "label": "strue", "spells": ["strue", "stru"], "head": "build, arrange",
     "road": "Latin <i>struere</i>, to heap up, to build (Merriam-Webster, <i>structure</i>); <i>construere</i>, to construct (Merriam-Webster, <i>construe</i>); <i>instruere</i>, to arrange (Merriam-Webster, <i>instrument</i>)",
     "note": "The present form of the verb. To construe a sentence is to see how it is built. "
             "In <i>instrument</i> the base is stru, with no e: Latin <i>instr&umacr;mentum</i>, a thing made ready.",
     "groups": [
         [("construe", ["con-", "strue"], "work out how words are built into a meaning; take something a certain way"),
          ("construed", ["con-", "stru(e)", "-ed"], "taken a certain way"), ("construing", ["con-", "stru(e)", "-ing"], "taking it a certain way"),
          ("construable", ["con-", "stru(e)", "-able"], "able to be taken a certain way (Merriam-Webster)")],
         [("misconstrue", ["mis-", "con-", "strue"], "take the wrong meaning from"), ("misconstrued", ["mis-", "con-", "stru(e)", "-ed"], "taken the wrong way")],
         [("instrument", ["in-", "stru", "-ment"], "a tool; a thing made to play music"), ("instruments", ["in-", "stru", "-ment", "-s"], "more than one instrument"),
          ("instrumental", ["in-", "stru", "-ment", "-al"], "played on instruments; helping to make something happen")],
     ]},
    {"key": "struct", "label": "struct", "spells": ["struct"], "head": "built",
     "road": "Latin <i>structus</i>, built, the past form of <i>struere</i>; <i>structura</i>, a building (Merriam-Webster, <i>structure</i>)",
     "note": "The past form of the verb, with a t, as <i>script</i> has a t beside <i>scribe</i>. Most of the nouns and describing words "
             "are built on struct: <i>construe</i> and <i>construction</i>."
             " Merriam-Webster says <i>indestructible</i> is probably from Late Latin <i>ind&emacr;structibilis</i>.",
     "groups": [
         [("structure", ["struct", "-ure"], "something built; the way the parts fit together"), ("structures", ["struct", "-ure", "-s"], "more than one structure"),
          ("structural", ["struct", "-ur(e)", "-al"], "to do with how something is built"), ("structured", ["struct", "-ur(e)", "-ed"], "built in a planned way"),
          ("restructure", ["re-", "struct", "-ure"], "build again in a new way"), ("infrastructure", ["infra-", "struct", "-ure"], "the roads, pipes and wires a place runs on")],
         [("construct", ["con-", "struct"], "build: put parts together"), ("constructed", ["con-", "struct", "-ed"], "built"),
          ("construction", ["con-", "struct", "-ion"], "the work of building; a thing built"), ("constructive", ["con-", "struct", "-ive"], "helping to build, not to tear down"),
          ("reconstruct", ["re-", "con-", "struct"], "build again"), ("reconstruction", ["re-", "con-", "struct", "-ion"], "the work of building again"),
          ("deconstruct", ["de-", "con-", "struct"], "take apart to see how it was built")],
         [("instruct", ["in-", "struct"], "teach; tell how to do something"), ("instructed", ["in-", "struct", "-ed"], "taught; told what to do"),
          ("instruction", ["in-", "struct", "-ion"], "a lesson; a step to follow"), ("instructions", ["in-", "struct", "-ion", "-s"], "the steps to follow"),
          ("instructor", ["in-", "struct", "-or"], "a teacher"), ("instructive", ["in-", "struct", "-ive"], "that teaches something")],
         [("obstruct", ["ob-", "struct"], "build something in the way: block"), ("obstruction", ["ob-", "struct", "-ion"], "something in the way"),
          ("obstructive", ["ob-", "struct", "-ive"], "getting in the way")],
         [("destruction", ["de-", "struct", "-ion"], "the act of pulling down; ruin"), ("destructive", ["de-", "struct", "-ive"], "that pulls down or ruins"),
          ("indestructible", ["in-", "de-", "struct", "-ible"], "too strong to be destroyed")],
     ]},
    {"key": "stroy", "label": "stroy", "spells": ["stroy"], "head": "pull down",
     "road": "Old French <i>destruire</i>, from Latin <i>d&emacr;struere</i>, <i>d&emacr;-</i> + <i>struere</i>, to build (Merriam-Webster, <i>destroy</i>)",
     "note": "The verb came through French and lost the u; its noun, <i>destruction</i>, came from Latin and kept struct. "
             "So the verb is spelled one way and the noun another.",
     "groups": [
         [("destroy", ["de-", "stroy"], "pull down; ruin completely"), ("destroys", ["de-", "stroy", "-s"], "ruins completely"),
          ("destroyed", ["de-", "stroy", "-ed"], "ruined completely"), ("destroying", ["de-", "stroy", "-ing"], "ruining completely"),
          ("destroyer", ["de-", "stroy", "-er"], "one who destroys; a fast warship")],
     ]},
]
STER = {
    "slug": "ster", "root": "*ster-", "gloss": "to spread", "kind": "a root family",
    "h1_s": "*ster- means &lsquo;to spread&rsquo;",
    "lead": "A Proto-Indo-European root meaning to spread, to strew (Pokorny, pp. 1029&ndash;1031; Watkins 2011 numbers it <i>ster-</i>2). "
            "Latin built <i>struere</i> on a longer form of it, <i>streu-</i>: to spread one thing over another, to layer, to build up (Pokorny, p. 1030). "
            "English has the verb in two forms. <b>strue</b> is the present form, in <i>construe</i>. <b>struct</b> is the past form, "
            "<i>structus</i>, built, in <i>structure</i>, <i>construct</i> and <i>instruct</i>. A third spelling, <b>stroy</b>, came through French in <i>destroy</i>.",
    "watkins": "ster-2",
    "cite": "Forms and meanings in the headings: Merriam-Webster, except where another source is named.",
    "drawn": ("construction", "construction, marked: con + struct + ion, with the t and the i of -ion spelling sh"),
    "sources": [WSRC("ster-2", ": <i>destroy</i>, in the list this site uses"),
                ("Pokorny, <i>Indogermanisches etymologisches W&ouml;rterbuch</i> (Bern: Francke, 1959), pp. 1029&ndash;1031: ster-, to spread; streu-, Latin <i>stru&omacr;</i>. Read in the University of Toronto scan", "https://archive.org/details/indogermanisches03pokouoft"),
                ("Indo-European Lexicon, ster-, after Pokorny: construct, instruct, instrument, obstruct, industry, destroy, structure", "https://lrc.la.utexas.edu/lex/master/1898"),
                ("Merriam-Webster, <i>structure</i>: Latin <i>struere</i>, to heap up, build", "https://merriam-webster.com/dictionary/structure"),
                ("Merriam-Webster, <i>destroy</i>: Anglo-French <i>destrure</i>, Latin <i>d&emacr;struere</i>", "https://www.merriam-webster.com/dictionary/Destroy"),
                ("Merriam-Webster, <i>destruction</i>: Latin <i>d&emacr;structi&omacr;</i>", "https://merriam-webster.com/dictionary/destruction"),
                ("Merriam-Webster, <i>construe</i>: Late Latin <i>construere</i>", "https://merriam-webster.com/dictionary/construe"),
                ("Merriam-Webster, <i>instrument</i>: Latin <i>instr&umacr;mentum</i>, from <i>instruere</i>", "https://merriam-webster.com/dictionary/instrument"),
                ("Wiktionary, <i>stru&omacr;</i>: stru&omacr;, struere, str&umacr;x&imacr;, str&umacr;ctum", "https://en.wiktionary.org/wiki/struo"),
                ("Merriam-Webster, <i>indestructible</i>", "https://www.merriam-webster.com/dictionary/indestructible")],
    "roads": STER_ROADS, "clusters": STER_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("t", "strue and struct: the t of the past form",
         ["Latin made a past form, &lsquo;having been built&rsquo;, by adding a t: <i>structus</i> (Wiktionary, <i>stru&omacr;</i>). The same t is in "
          "<i>ductus</i> beside <i>d&umacr;cere</i> and <i>scr&imacr;ptus</i> beside <i>scr&imacr;bere</i>. That is why "
          "these families have twin bases: duce and duct, scribe and script, strue and struct.",
          "The c of struct is not in the root, which is <i>streu-</i>. It shows only in the past form and in "
          "<i>str&umacr;x&imacr;</i>, I built, where x is c + s (Wiktionary, <i>stru&omacr;</i>). Pokorny says Latin added "
          "it by analogy, on the pattern of other verbs that had such a consonant (p. 1030). "
          "English has no suffix -ct, so the site treats struct as one base."],
         [("construe", "con + strue: the present form"), ("construct", "con + struct: the past form")]),
        ("stroy", "destroy and destruction",
         ["<i>Destroy</i> came into English in the 1200s through Anglo-French, from a Latin verb altered in later speech "
          "(Merriam-Webster). French had worn struct down to stroy. "
          "<i>Destruction</i> came from Latin <i>d&emacr;structi&omacr;</i>, and kept struct (Merriam-Webster). "
          "The pair is spelled two ways because the two words took two roads."],
         [("destroy", "de + stroy"), ("destruction", "de + struct + ion")]),
        ("spread", "From spreading to building",
         ["The root meant to spread. English has it from its own Germanic side too. Pokorny lists Old English "
          "<i>str&emacr;owian</i>, to strew, and <i>str&emacr;aw</i>, straw (p. 1031). <i>Street</i>, a paved way, is "
          "from the same root through Latin (Indo-European Lexicon). <i>Industry</i> is from the same root, through Latin "
          "<i>industria</i>, hard work (Indo-European Lexicon); its parts are no longer easy to see."],
         []),
    ],
    "students": ["construct", "structure", "instruct", "destroy", "destruction"],
    "s_lead": "These words are built on <b>struct</b>. It means <i>built</i>.",
    "s_pair": [("construct", "Build: put parts together."), ("structure", "A thing that is built.")],
    "s_paras": ["<b>con + struct</b>: build with parts.",
                "<b>in + struct</b>: build in. To teach is to build in.",
                "<b>destroy</b> pulls down. <b>destruction</b> is the pulling down."],
    "uc": "made 5 December 2026 from Merriam-Webster, Wiktionary, the Indo-European Lexicon and Pokorny&rsquo;s entry. Watkins 2011 was not reread "
          "for this page beyond the list the site already uses.",
    "label": "Root family: *ster-",
    "desc": "A family of strue, struct and stroy: the root *ster-, to spread, and construe, instrument, structure, construct, construction, instruct, instruction, obstruct, destruction and destroy, with the t of the past form.",
}
ROOTS = ROOTS + [STER]


# ------------------------------------------------------------------ *weid-: to see (5 December 2026)
# Dante asked which roots would fill out Seeing and knowing, and said yes to this one. Read on 5 December 2026:
# Pokorny, pp. 1125-1127 (u(e)di-, "erblicken, sehen"; the perfect uoida, "habe gesehen, weiss", from which the sense
# "wissen" spread to other forms; Latin video, -ere, perfect vidi, participle visus; viso, "besuchen"; Old English
# witan, wat, witt, wis; Greek oida, eidon, eidos, idea, histor, historia), in the scan Dante supplied; and the
# Indo-European Lexicon's page for the root, which lists the English words. Our Watkins list has guide, idol and wise.
for _k, _v in {"-o": "an ending for a short name, as in <i>audio</i>", "tele-": "far, at a distance", "-ian": "a person who works with or belongs to",
               "-dom": "a state or a realm", "super-": "over, above", "inter-": "between", "pre-": "before"}.items():
    PARTS.setdefault(_k, _v)
ROOT_PARTS.update({
    "vide": "see: Latin <i>vid&emacr;re</i>", "vid": "see: Latin <i>vid&emacr;re</i>",
    "vise": "seen; look at: Latin <i>v&imacr;sus</i>", "vis": "seen: Latin <i>v&imacr;sus</i>", "visit": "go to see: Latin <i>v&imacr;sit&amacr;re</i>",
    "view": "a sight: Old French <i>vue</i>",
    "wit": "know; good sense: Old English <i>witan</i>, <i>witt</i>", "wise": "knowing: Old English <i>w&imacr;s</i>", "wis": "knowing: Old English <i>w&imacr;s</i>",
    "idea": "a form seen in the mind: Greek <i>id&eacute;a</i>", "ide": "a form seen in the mind: Greek <i>id&eacute;a</i>",
    "histor": "knowing, a finding out: Greek <i>h&iacute;st&omacr;r</i>, <i>histor&iacute;a</i>",
})
_LEXW = "Indo-European Lexicon, <i>u&#815;(e)id-</i>"
ROOT_SRC.update({k: "Pokorny, p. 1125" for k in ("vide", "vid", "vise", "vis")})
ROOT_SRC.update({k: "Pokorny, pp. 1126&ndash;1127" for k in ("wit", "wise", "wis", "idea", "ide", "histor")})
ROOT_SRC.update({k: _LEXW for k in ("view", "visit")})
WEID_ROADS = [("Latin <i>vid&emacr;re</i>", "to see", [("vide", "vide, vid")]),
              ("its past form <i>v&imacr;sus</i>", "seen", [("vise", "vise, vis, visit")]),
              ("Old French <i>vue</i>", "a sight", [("view", "view")]),
              ("Old English <i>witan</i>, <i>w&imacr;s</i>", "to know; knowing", [("wit", "wit"), ("wise", "wise, wis")]),
              ("Greek <i>id&eacute;a</i>, <i>histor&iacute;a</i>", "a form seen; a finding out", [("idea", "idea, ide"), ("histor", "histor")])]
WEID_CLUSTERS = [
    {"key": "vide", "label": "vide, vid", "spells": ["vide", "vid"], "head": "see",
     "road": "Latin <i>vide&omacr;</i>, <i>vid&emacr;re</i>, to see (Pokorny, p. 1125)",
     "note": "The present form of the Latin verb. To provide is to see ahead, and what is evident can be seen plainly. "
             "<i>Video</i> was made in 1934 from <i>vid&emacr;re</i> and -o, on the pattern of <i>audio</i> (Merriam-Webster). "
             "Its e is sounded: it is the vowel of the Latin verb, where the e of <i>provide</i> is a silent marker.",
     "groups": [
         [("provide", ["pro-", "vide"], "see ahead and get ready: give what is needed"), ("provided", ["pro-", "vid(e)", "-ed"], "gave what was needed"),
          ("provider", ["pro-", "vid(e)", "-er"], "one who provides")],
         [("evident", ["e-", "vid", "-ent"], "plain to see"), ("evidence", ["e-", "vid", "-ence"], "what shows that something is true")],
         # video (5 December 2026, Dante: should video be on vide?). Merriam-Webster: Latin videre, to see, + -o, as in audio; 1934.
         [("video", ["vide", "-o"], "moving pictures, recorded or sent"), ("videos", ["vide", "-o", "-s"], "more than one video")],
     ]},
    {"key": "vise", "label": "vise, vis, visit", "spells": ["vise", "vis", "visit"], "head": "seen",
     "road": "Latin <i>v&imacr;sus</i>, seen, the past form of <i>vid&emacr;re</i>; <i>v&imacr;s&omacr;</i>, to go to see (Pokorny, p. 1125)",
     "note": "The past form of the verb, with s where the present has d: <i>provide</i> and <i>provision</i>. To revise is to look at again.",
     "groups": [
         [("vision", ["vis", "-ion"], "sight; a thing seen in the mind"), ("visible", ["vis", "-ible"], "able to be seen"),
          ("invisible", ["in-", "vis", "-ible"], "not able to be seen"), ("television", ["tele-", "vis", "-ion"], "pictures sent from far away"),
          ("provision", ["pro-", "vis", "-ion"], "what is provided; a getting ready")],
         [("visit", ["visit"], "go to see"), ("visited", ["visit", "-ed"], "went to see"), ("visitor", ["visit", "-or"], "one who visits")],
         [("revise", ["re-", "vise"], "look at again and change"), ("revision", ["re-", "vis(e)", "-ion"], "a change made on a second look"),
          ("advise", ["ad-", "vise"], "tell someone how you see it"), ("adviser", ["ad-", "vis(e)", "-er"], "one who advises"),
          ("supervise", ["super-", "vise"], "watch over the work"), ("supervisor", ["super-", "vis(e)", "-or"], "one who watches over the work"),
          ("supervision", ["super-", "vis(e)", "-ion"], "the act of watching over"), ("improvise", ["im-", "pro-", "vise"], "make up on the spot, with nothing seen ahead")],
     ]},
    {"key": "view", "label": "view", "spells": ["view"], "head": "a sight",
     "road": "Old French <i>vue</i>, sight; Middle French <i>entrevue</i>, <i>revue</i> (Indo-European Lexicon)",
     "note": "The same Latin verb, worn down in French.",
     "groups": [
         [("view", ["view"], "what can be seen; look at"), ("views", ["view", "-s"], "more than one view; looks at"), ("viewer", ["view", "-er"], "one who looks"),
          ("review", ["re-", "view"], "look at again"), ("preview", ["pre-", "view"], "a look before"), ("interview", ["inter-", "view"], "a meeting to ask questions, face to face")],
     ]},
    {"key": "wit", "label": "wit", "spells": ["wit"], "head": "know",
     "road": "Old English <i>witan</i>, to know, and <i>witt</i>, understanding (Pokorny, pp. 1126&ndash;1127)",
     "note": "English&rsquo;s own word from the root. A witness is one who knows because they saw.",
     "groups": [
         [("wit", ["wit"], "quick good sense; a clever way with words"), ("wits", ["wit", "-s"], "the power to think"),
          ("witty", ["wit+t", "-y"], "clever and funny"), ("witness", ["wit", "-ness"], "one who saw it happen")],
     ]},
    {"key": "wise", "label": "wise, wis", "spells": ["wise", "wis"], "head": "knowing",
     "road": "Old English <i>w&imacr;s</i>, wise (Pokorny, p. 1127); Old English <i>w&imacr;sd&omacr;m</i> (Indo-European Lexicon)",
     "note": "In <i>wisdom</i> the e is gone and the i is short. It was joined in Old English, before the spelling rules of today.",
     "groups": [
         [("wise", ["wise"], "knowing what is true and right"), ("wisely", ["wise", "-ly"], "in a wise way"), ("unwise", ["un-", "wise"], "not wise"),
          ("wisdom", ["wis", "-dom"], "the state of being wise")],
     ]},
    {"key": "idea", "label": "idea, ide", "spells": ["idea", "ide"], "head": "a form seen in the mind",
     "road": "Greek <i>id&eacute;a</i>, outward form, look (Pokorny, p. 1127)",
     "note": "What the mind sees.",
     "groups": [
         [("idea", ["idea"], "a thought; a picture in the mind"), ("ideas", ["idea", "-s"], "more than one idea"), ("ideal", ["ide", "-al"], "the best that can be thought of")],
     ]},
    {"key": "histor", "label": "histor", "spells": ["histor"], "head": "knowing; a finding out",
     "road": "Greek <i>h&iacute;st&omacr;r</i>, knowing, a judge; <i>histor&iacute;a</i> (Pokorny, p. 1127)",
     "note": "A history is what has been found out. The one who knows is the one who has seen.",
     "groups": [
         [("history", ["histor", "-y"], "the story of what happened"), ("historic", ["histor", "-ic"], "important in history"),
          ("historical", ["histor", "-ic", "-al"], "to do with history"), ("historian", ["histor", "-ian"], "a person who studies history")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "The Indo-European Lexicon lists these under the root",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part.",
     "groups": [
         [("guide", None, "show the way: through Old French <i>guier</i>", ""),
          ("advice", None, "how someone sees it, told to help: Old French <i>avis</i>", ""),
          ("story", None, "a telling of what happened: Old French <i>estorie</i>, from <i>historia</i>", ""),
          ("envy", None, "wanting what another has: Latin <i>invidia</i>", ""),
          ("prudent", None, "careful, seeing ahead: Latin <i>pr&umacr;d&emacr;ns</i>", ""),
          ("wizard", None, "a wise one, a worker of magic: Middle English <i>wysard</i>", ""),
          ("idol", None, "an image that is worshipped: Greek <i>e&iacute;d&omacr;lon</i>", "")],
     ]},
]
WEID = {
    "slug": "weid", "root": "*weid-", "gloss": "to see", "kind": "a root family",
    "h1_s": "*weid- means &lsquo;to see&rsquo;",
    "lead": "A Proto-Indo-European root meaning to see, to catch sight of (Pokorny, pp. 1125&ndash;1127; Watkins 2011, <i>weid-</i>). "
            "One of its forms meant &lsquo;I have seen&rsquo;, and so &lsquo;I know&rsquo;. Pokorny says the sense of knowing spread from that form to others (p. 1125). "
            "So the family holds seeing and knowing together. Latin kept the seeing: <b>vide</b> and its past form <b>vis</b>, in <i>provide</i> and <i>vision</i>. "
            "English kept the knowing: <b>wit</b> and <b>wise</b>. Greek gave <b>idea</b>, a form seen in the mind, and <b>history</b>, a finding out.",
    "watkins": "weid-",
    "cite": "Forms and meanings in the headings: Pokorny, pp. 1125&ndash;1127, except where the Indo-European Lexicon is named.",
    "drawn": ("vision", "vision, marked: vis + ion, with the s and the i of -ion spelling zh"),
    "sources": [WSRC("weid-", ": <i>guide</i>, <i>idol</i>, <i>wise</i>, in the list this site uses"),
                ("Pokorny, <i>Indogermanisches etymologisches W&ouml;rterbuch</i> (Bern: Francke, 1959), pp. 1125&ndash;1127: u&#815;(e)di-, to catch sight of, to see; the perfect, &lsquo;have seen, know&rsquo;. Read in the University of Toronto scan", "https://archive.org/details/indogermanisches03pokouoft"),
                ("Merriam-Webster, <i>video</i>: Latin <i>vid&emacr;re</i>, to see, + -o, as in <i>audio</i>; 1934", "https://www.merriam-webster.com/dictionary/video"),
                ("Indo-European Lexicon, u&#815;(e)id-, after Pokorny: advise, evident, guide, history, idea, idol, improvise, prudent, view, vision, visit, wisdom, wit, wise, wizard", "https://lrc.la.utexas.edu/lex/master/2115")],
    "roads": WEID_ROADS, "clusters": WEID_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("know", "I have seen, so I know",
         ["Pokorny gives the root a form for a finished act: <i>u&#815;oida</i>, &lsquo;I have seen&rsquo;, and so &lsquo;I know&rsquo; (p. 1125). "
          "Greek <i>o&icirc;da</i>, I know, is that form, beside <i>e&icirc;don</i>, I saw. Old English <i>w&amacr;t</i>, I know, is the same form (p. 1126). "
          "So <i>wit</i> and <i>wise</i> are about knowing, and <i>vision</i> and <i>view</i> are about seeing, and they are one root."],
         [("wit", "wit: knowing"), ("vision", "vis + ion: seeing")]),
        ("ds", "vide and vis: d in the present, s in the past form",
         ["Latin <i>vid&emacr;re</i>, to see, has the past form <i>v&imacr;sus</i>, seen (Pokorny, p. 1125). English has both as bases. "
          "The verbs tend to have vide and the nouns vis: <i>provide</i> and <i>provision</i>. "
          "It is the pattern of scribe and script, and of strue and struct, with s in place of t."],
         [("provide", "pro + vide"), ("provision", "pro + vis + ion")]),
    ],
    "students": ["view", "visit", "vision", "wise", "wit"],
    "s_lead": "These words come from an old root that means <i>see</i>.",
    "s_pair": [("vision", "Sight: what you see."), ("wise", "Knowing: you have seen a lot.")],
    "s_paras": ["<b>re + view</b>: look again.",
                "<b>in + vis + ible</b>: not able to be seen.",
                "<b>wit + ness</b>: one who saw it."],
    "uc": "made 5 December 2026 from Pokorny (pp. 1125&ndash;1127) and the Indo-European Lexicon. Watkins 2011 was not reread for this page beyond the list the site already uses.",
    "label": "Root family: *weid-",
    "desc": "A family of seeing and knowing: the root *weid-, to see, and provide, evident, vision, visit, revise, advise, view, review, wit, witness, wise, wisdom, idea and history.",
}
ROOTS = ROOTS + [WEID]


# ------------------------------------------------------------------ *bher-: to carry (5 December 2026)
# Dante asked for this one and *dhe- together. Read on 5 December 2026 in the scan he supplied: Pokorny, pp. 128-132,
# bher-, "tragen, bringen"; p. 130, Latin fero, ferre, "tragen" ("wie gr. phero nur Praesenssystem": the present
# forms only), fertilis, -fer, fur, fors, fortuna. English words from the Indo-European Lexicon's page for the root.
# Our Watkins list has bear, birth, burden and euphoria. The doubling note is the site's own reading of the spelling.
for _k, _v in {"dif-": "apart: dis- before f", "of-": "toward, against: ob- before f", "suf-": "under, up from under: sub- before f",
               "meta-": "across, beyond", "day": "a day"}.items():
    PARTS.setdefault(_k, _v)
ROOT_PARTS.update({
    "fer": "carry, bring: Latin <i>ferre</i>", "fert": "bearing fruit: Latin <i>fertilis</i>",
    "bear": "carry; give birth: Old English <i>beran</i>", "birth": "a being born: Old English <i>gebyrd</i>",
    "phor": "carry: Greek <i>ph&eacute;rein</i>",
})
_LEXB = "Indo-European Lexicon, <i>bher-</i>"
ROOT_SRC.update({k: "Pokorny, p. 130" for k in ("fer", "fert")})
ROOT_SRC.update({k: _LEXB for k in ("bear", "birth", "phor")})
BHER_ROADS = [("Latin <i>ferre</i>", "to carry", [("fer", "fer"), ("fert", "fert")]),
              ("Old English <i>beran</i>", "to carry; to give birth", [("bear", "bear"), ("birth", "birth")]),
              ("Greek <i>ph&eacute;rein</i>", "to carry", [("phor", "phor")])]
BHER_CLUSTERS = [
    {"key": "fer", "label": "fer", "spells": ["fer"], "head": "carry, bring",
     "road": "Latin <i>fer&omacr;</i>, <i>ferre</i>, to carry (Pokorny, p. 130)",
     "note": "Each prefix says where the carrying goes: across, back, before, together, apart. "
             "The r doubles before -ed where the stress is on fer: <i>referred</i>, <i>preferred</i>. It stays single where the stress is "
             "earlier: <i>offered</i>, <i>suffered</i>, <i>reference</i>. That is the site&rsquo;s reading of the spelling."
             " <i>Defer</i> is two verbs in Merriam-Webster. To defer to someone is Latin <i>d&emacr;ferre</i>, de- and <i>ferre</i>. To defer a thing, to put it off, is Latin <i>differre</i>, the same verb as <i>differ</i>, so for that sense the sum de + fer is our reading of the spelling.",
     "groups": [
         [("transfer", ["trans-", "fer"], "carry across: move from one place to another"), ("refer", ["re-", "fer"], "carry back: send to, point to"),
          ("prefer", ["pre-", "fer"], "carry before: like better"), ("defer", ["de-", "fer"], "put off till later"),
          ("confer", ["con-", "fer"], "bring together: talk it over"), ("infer", ["in-", "fer"], "work out from what is known"),
          ("differ", ["dif-", "fer"], "be unlike"), ("offer", ["of-", "fer"], "hold out for someone to take"),
          ("suffer", ["suf-", "fer"], "bear pain or loss")],
         [("reference", ["re-", "fer", "-ence"], "a pointing to; a note of where to look"), ("preference", ["pre-", "fer", "-ence"], "what one likes better"),
          ("difference", ["dif-", "fer", "-ence"], "the way things are unlike"), ("different", ["dif-", "fer", "-ent"], "unlike"),
          ("conference", ["con-", "fer", "-ence"], "a meeting to talk things over")],
         [("referred", ["re-", "fer+r", "-ed"], "sent to; pointed to"), ("preferred", ["pre-", "fer+r", "-ed"], "liked better"),
          ("transferred", ["trans-", "fer+r", "-ed"], "moved across"), ("offered", ["of-", "fer", "-ed"], "held out to take"),
          ("suffered", ["suf-", "fer", "-ed"], "bore pain or loss")],
     ]},
    {"key": "fert", "label": "fert", "spells": ["fert"], "head": "bearing fruit",
     "road": "Latin <i>fertilis</i>, fruitful (Pokorny, p. 130)",
     "note": "What bears. Fertile ground bears a crop.",
     "groups": [
         [("fertile", ["fert", "-ile"], "able to bear crops or young"), ("fertilize", ["fert", "-il(e)", "-ize"], "make fertile"),
          ("fertilizer", ["fert", "-il(e)", "-iz(e)", "-er"], "what is added to soil to make it fertile")],
     ]},
    {"key": "bear", "label": "bear", "spells": ["bear"], "head": "carry; give birth",
     "road": "Old English <i>beran</i>, to bear, to give birth (Indo-European Lexicon)",
     "note": "English&rsquo;s own verb from the root. It means both to carry and to give birth, and so does the family.",
     "groups": [
         [("bear", ["bear"], "carry; put up with; give birth to"), ("bears", ["bear", "-s"], "carries; puts up with"),
          ("bearing", ["bear", "-ing"], "carrying"), ("bearer", ["bear", "-er"], "one who carries"),
          ("unbearable", ["un-", "bear", "-able"], "too hard to put up with")],
     ]},
    {"key": "birth", "label": "birth", "spells": ["birth"], "head": "a being born",
     "road": "Old Norse <i>byrth</i>, akin to Old English <i>beran</i>, to carry (Merriam-Webster, <i>birth</i>). The Indo-European Lexicon gives Old English <i>gebyrd</i>, birth",
     "note": "The carrying of a child, ended. <i>Born</i> and <i>burden</i> are the same Old English verb in other shapes.",
     "groups": [
         [("birth", ["birth"], "the start of a life"), ("births", ["birth", "-s"], "more than one birth"),
          ("birthday", ["birth", "day"], "the day of the year one was born"), ("rebirth", ["re-", "birth"], "a new start")],
     ]},
    {"key": "phor", "label": "phor", "spells": ["phor"], "head": "carry",
     "road": "Greek <i>ph&eacute;rein</i>, to carry; <i>metaph&eacute;rein</i>, to transfer (Indo-European Lexicon)",
     "note": "The Greek spelling, with ph. A metaphor carries a meaning across from one thing to another: it is <i>transfer</i> in Greek parts. <i>Phosphorus</i> is the light-bearer, and it is on the <a href=\"../elements.html\">table of the elements</a>.",
     "groups": [
         [("metaphor", ["meta-", "phor"], "a way of speaking of one thing as if it were another"),
          ("phosphorus", None, "an element that glows in the dark: Greek <i>ph&omacr;s</i>, light, and <i>phoros</i>, bearer (Etymonline)", "phor")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "The Indo-European Lexicon lists these under the root",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part."
             " Merriam-Webster says Latin <i>fort&umacr;na</i> is akin to <i>fors</i>, chance, and only perhaps to <i>ferre</i>.",
     "groups": [
         [("born", None, "brought into life: Old English <i>boren</i>, carried", ""),
          ("burden", None, "a load to carry: Old English <i>byr&eth;en</i>", ""),
          ("fortune", None, "luck; what chance brings: Latin <i>fort&umacr;na</i> (Pokorny, p. 130)", ""),
          ("euphoria", None, "a feeling of great happiness: Greek, bearing well", "")],
     ]},
]
BHER = {
    "slug": "bher", "root": "*bher-", "gloss": "to carry", "kind": "a root family",
    "h1_s": "*bher- means &lsquo;to carry&rsquo;",
    "lead": "A Proto-Indo-European root meaning to carry, to bring (Pokorny, pp. 128&ndash;132; Watkins 2011, <i>bher-</i>1). "
            "It also meant to bear a child, and English keeps both senses in one verb, <b>bear</b>, with <i>birth</i>, <i>born</i> and <i>burden</i>. "
            "Latin had <i>ferre</i>, to carry (Pokorny, p. 130). English has it as <b>fer</b> after a prefix: <i>transfer</i>, <i>refer</i>, <i>prefer</i>, <i>offer</i>, <i>differ</i>. "
            "Greek had the same verb, spelled with ph: <i>metaphor</i>.",
    "watkins": "bher-1",
    "cite": "Forms and meanings in the headings: Pokorny, p. 130, and the Indo-European Lexicon.",
    "drawn": ("transfer", "transfer, marked: trans + fer"),
    "sources": [("Etymonline, <i>phosphorus</i>: Greek <i>Ph&omacr;sphoros</i>, torchbearer, from <i>ph&omacr;s</i>, light, and <i>phoros</i>, bearer, and the root", "https://www.etymonline.com/word/phosphorus"),
                WSRC("bher-1", ": <i>bear</i>, <i>birth</i>, <i>burden</i>, <i>euphoria</i>, in the list this site uses"),
                ("Pokorny, <i>Indogermanisches etymologisches W&ouml;rterbuch</i> (Bern: Francke, 1959), pp. 128&ndash;132: bher-, to carry, to bring; p. 130, Latin <i>fer&omacr;</i>. Read in the University of Toronto scan", "https://archive.org/details/indogermanisches01pokouoft"),
                ("Indo-European Lexicon, bher-, after Pokorny: bear, birth, born, burden, confer, defer, differ, fertile, fortune, infer, metaphor, offer, prefer, refer, suffer, transfer", "https://lrc.la.utexas.edu/lex/master/0229"),
                ("Merriam-Webster, <i>defer</i>", "https://www.merriam-webster.com/dictionary/defer"),
                ("Merriam-Webster, <i>fortune</i>", "https://www.merriam-webster.com/dictionary/fortune"),
                ("Merriam-Webster, <i>birth</i>", "https://www.merriam-webster.com/dictionary/birth")],
    "roads": BHER_ROADS, "clusters": BHER_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("past", "fer has no past form of its own",
         ["Pokorny notes that Latin <i>fer&omacr;</i>, like its Greek twin, had only its present forms (p. 130). "
          "So this family has no second base beside fer, where <i>scribe</i> has <i>script</i> and <i>vide</i> has <i>vis</i>. "
          "The nouns are made with -ence on fer itself: <i>reference</i>, <i>difference</i>, <i>conference</i>."],
         [("refer", "re + fer"), ("reference", "re + fer + ence")]),
        ("two", "Carrying and giving birth",
         ["The root holds two senses, and so the family sits in two groups on the families page. "
          "<i>Bear</i> is to carry and to give birth. <i>Birth</i> and <i>born</i> are on the second sense, and <i>burden</i> on the first (Indo-European Lexicon)."],
         []),
    ],
    "students": ["bear", "birth", "offer", "differ", "transfer"],
    "s_lead": "These words come from an old root that means <i>carry</i>.",
    "s_pair": [("transfer", "Carry across."), ("offer", "Hold out to take.")],
    "s_paras": ["<b>trans + fer</b>: carry across.",
                "<b>re + fer</b>: carry back.",
                "<b>bear</b> and <b>birth</b> are the root in English."],
    "uc": "made 5 December 2026 from Pokorny (pp. 128&ndash;132) and the Indo-European Lexicon. Watkins 2011 was not reread for this page beyond the list the site already uses.",
    "label": "Root family: *bher-",
    "desc": "A family of carrying: the root *bher-, to carry, and transfer, refer, prefer, offer, differ, suffer, reference, difference, fertile, bear, birth, born and metaphor.",
}
ROOTS = ROOTS + [BHER]


# ------------------------------------------------------------------ *dhe-: to set, to put (5 December 2026)
# Read on 5 December 2026 in the scan: Pokorny, pp. 235-239, dhe-, "setzen, stellen, legen"; p. 236, "mit einer
# k-Erweiterung" Latin facio, -ere, feci, factum, "tun, machen", with facilis and facies, and Old English don. He adds
# that the ending of the weak past tense in Germanic is usually sought in this root. English words from the
# Indo-European Lexicon's page, which also gives the compound verbs efficio, perficio, deficio, inficio. Our Watkins
# list has deed, doom, face and theme.
for _k, _v in {"af-": "to, toward: ad- before f", "ef-": "out: ex- before f", "hypo-": "under", "syn-": "together, with",
               "-ient": "describes what something does: -ent after i", "-ult": "an ending found in <i>difficult</i>"}.items():
    PARTS.setdefault(_k, _v)
ROOT_PARTS.update({
    "do": "act, make: Old English <i>d&omacr;n</i>", "deed": "a thing done: Old English <i>d&#483;d</i>",
    "fact": "done, made: Latin <i>factum</i>", "face": "form, look: Latin <i>faci&emacr;s</i>",
    "fect": "done, made: Latin <i>-fectus</i>, the form of <i>factus</i> after a prefix",
    "fic": "do, make: Latin <i>-ficere</i>, the form of <i>facere</i> after a prefix", "fice": "do, make: Latin <i>-ficium</i>",
    "thes": "a putting, a setting down: Greek <i>th&eacute;sis</i>", "theme": "what is set down: Greek <i>th&eacute;ma</i>",
})
_LEXD = "Indo-European Lexicon, <i>dh&emacr;-</i>"
ROOT_SRC.update({k: "Pokorny, p. 236" for k in ("do", "fact", "face")})
ROOT_SRC.update({k: _LEXD for k in ("deed", "fect", "fic", "fice", "thes", "theme")})
DHE_ROADS = [("Old English <i>d&omacr;n</i>, <i>d&#483;d</i>", "to do; a deed", [("do", "do"), ("deed", "deed")]),
             ("Latin <i>facere</i>, past form <i>factum</i>", "to do, to make; made", [("fact", "fact"), ("face", "face")]),
             ("the same verb after a prefix: <i>-ficere</i>, <i>-fectus</i>", "to do, to make; made", [("fic", "fic, fice"), ("fect", "fect")]),
             ("Greek <i>th&eacute;sis</i>, <i>th&eacute;ma</i>", "a setting down", [("thes", "thes"), ("theme", "theme")])]
DHE_CLUSTERS = [
    {"key": "do", "label": "do", "spells": ["do"], "head": "act, make",
     "road": "Old English <i>d&omacr;n</i>, to do (Pokorny, p. 236)",
     "note": "English&rsquo;s own verb from the root. <i>Does</i> and <i>done</i> keep the spelling do and change the sound.",
     "groups": [
         [("do", ["do"], "act; carry out"), ("does", ["do", "-es"], "acts; carries out"), ("doing", ["do", "-ing"], "acting; carrying out"),
          ("done", None, "finished: do with the old ending -ne", "do"), ("undo", ["un-", "do"], "take back what was done"), ("redo", ["re-", "do"], "do again")],
     ]},
    {"key": "deed", "label": "deed", "spells": ["deed"], "head": "a thing done",
     "road": "Old English <i>d&#483;d</i>, a deed, an act (Indo-European Lexicon)",
     "note": "What has been done.",
     "groups": [
         [("deed", ["deed"], "a thing done"), ("deeds", ["deed", "-s"], "things done"), ("indeed", None, "in fact, truly: in + deed", "deed")],
     ]},
    {"key": "fact", "label": "fact", "spells": ["fact"], "head": "done, made",
     "road": "Latin <i>factum</i>, done, made, the past form of <i>facere</i> (Pokorny, p. 236)",
     "note": "A fact is a thing done, and so a thing that is so. A factory is where things are made.",
     "groups": [
         [("fact", ["fact"], "a thing that is true"), ("facts", ["fact", "-s"], "things that are true"),
          ("factor", ["fact", "-or"], "one of the things that brings a result about"), ("factory", ["fact", "-ory"], "a place where things are made"),
          ("manufacture", ["manu", "fact", "-ure"], "make in large numbers: at first, make by hand")],
     ]},
    {"key": "face", "label": "face", "spells": ["face"], "head": "form, look",
     "road": "Latin <i>faci&emacr;s</i>, look, appearance (Pokorny, p. 236)",
     "note": "The form a thing is made in, and so the front of the head. Watkins (2011) lists <i>face</i>, <i>facet</i>, <i>facial</i>, <i>deface</i> and <i>surface</i> under the root. "
             "The e of face keeps the c spelling the first sound of <i>city</i>. It drops before -ed, -ing and -et, where the suffix&rsquo;s own vowel does that job.",
     "groups": [
         [("face", ["face"], "the front of the head; the front of a thing"), ("faces", ["face", "-s"], "more than one face; turns toward"),
          ("faced", ["fac(e)", "-ed"], "turned toward; met"), ("facing", ["fac(e)", "-ing"], "turned toward"),
          ("faceless", ["face", "-less"], "with no face; not known by name"), ("facial", ["fac(e)", "-ial"], "of the face"),
          ("facet", ["fac(e)", "-et"], "one small flat side of a cut gem; one side of a matter")],
         [("surface", ["sur-", "face"], "the outside or top of a thing"), ("resurface", ["re-", "sur-", "face"], "come up again; put a new top on"),
          ("deface", ["de-", "face"], "spoil the look of"), ("interface", ["inter-", "face"], "the place where two things meet and work together")],
     ]},
    {"key": "fect", "label": "fect", "spells": ["fect"], "head": "done, made",
     "road": "Latin <i>-fectus</i>, as in <i>perfici&omacr;</i>, to carry out, and <i>&imacr;nfici&omacr;</i>, to work in (Indo-European Lexicon)",
     "note": "The past form after a prefix: fact turns to fect. What is perfect is done all the way through.",
     "groups": [
         [("perfect", ["per-", "fect"], "done all the way: with nothing wrong"), ("perfectly", ["per-", "fect", "-ly"], "in a perfect way"),
          ("perfection", ["per-", "fect", "-ion"], "the state of being perfect")],
         [("affect", ["af-", "fect"], "act on; make a change in"), ("affection", ["af-", "fect", "-ion"], "a fond feeling"),
          ("effect", ["ef-", "fect"], "what is brought about: a result"), ("effective", ["ef-", "fect", "-ive"], "bringing about what was wanted")],
         [("infect", ["in-", "fect"], "pass an illness into"), ("infection", ["in-", "fect", "-ion"], "an illness passed in"),
          ("defect", ["de-", "fect"], "a fault: something not done right"), ("defective", ["de-", "fect", "-ive"], "having a fault")],
     ]},
    {"key": "fic", "label": "fic, fice", "spells": ["fic", "fice"], "head": "do, make",
     "road": "Latin <i>-ficere</i>, as in <i>effici&omacr;</i>, to bring about, and <i>d&emacr;fici&omacr;</i>, to fail (Indo-European Lexicon)",
     "note": "The present form after a prefix: fac turns to fic. Before -ient the c and the i spell sh."
             " <i>Office</i> and <i>officer</i> are shown without a word sum. Merriam-Webster gives Latin <i>officium</i> as a contraction of <i>opificium</i>, from the word for work (<i>opus</i>) and <i>facere</i>, to make. So the fice is the root, and the first part is not the prefix of-."
             " Merriam-Webster says <i>difficult</i> is probably a back-formation from <i>difficulty</i>, so the sum dif + fic + ult is our reading of the spelling.",
     "groups": [
         [("efficient", ["ef-", "fic", "-ient"], "getting it done with little waste"), ("sufficient", ["suf-", "fic", "-ient"], "enough"),
          ("deficient", ["de-", "fic", "-ient"], "not having enough"), ("difficult", ["dif-", "fic", "-ult"], "hard to do")],
         [("office", None, "a place of work; a duty", "fice"), ("officer", None, "one who holds an office", "fic")],
     ]},
    {"key": "thes", "label": "thes", "spells": ["thes"], "head": "a setting down",
     "road": "Greek <i>t&iacute;th&emacr;mi</i>, to put, and <i>th&eacute;sis</i>, a laying down, a proposition (Indo-European Lexicon)",
     "note": "The Greek side of the root keeps the first sense, to put. A thesis is what someone sets down to argue for.",
     "groups": [
         [("thesis", ["thes", "-is"], "an idea set down to be argued for"), ("hypothesis", ["hypo-", "thes", "-is"], "an idea set under a test: a guess to be checked"),
          ("synthesis", ["syn-", "thes", "-is"], "a putting together")],
     ]},
    {"key": "theme", "label": "theme", "spells": ["theme"], "head": "what is set down",
     "road": "Greek <i>th&eacute;ma</i> (Watkins 2011; Indo-European Lexicon)",
     "note": "The subject set down to speak or write on.",
     "groups": [
         [("theme", ["theme"], "the main subject or idea"), ("themes", ["theme", "-s"], "main subjects or ideas")],
     ]},
    {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
     "road": "The Indo-European Lexicon lists these under the root",
     "note": "These have no word sum here: the root is in them, but it is hard to see as a part.",
     "groups": [
         [("doom", None, "a fate set down: Old English <i>d&omacr;m</i>, judgment", ""),
          ("feat", None, "a thing done that took skill: through French", ""),
          ("feature", None, "a part of the face; a thing that stands out: through French", ""),
          ("defeat", None, "beat; an undoing: through French", ""),
          ("benefit", None, "a good done: something that helps", ""),
          ("profit", None, "gain: what is made over the cost", ""),
          ("fashion", None, "the way a thing is made; the style of the day: through French", ""),
          ("affair", None, "a thing to be done; a matter: through French", "")],
     ]},
]
DHE = {
    "slug": "dhe", "root": "*dh&emacr;-", "gloss": "to set, to put", "kind": "a root family",
    "h1_s": "*dh&emacr;- means &lsquo;to set, to put&rsquo;",
    "lead": "A Proto-Indo-European root meaning to set, to put, to lay (Pokorny, pp. 235&ndash;239; Watkins 2011, <i>dh&emacr;-</i>). "
            "English has it as <b>do</b>, with <i>deed</i>, a thing done. Latin made a verb from it with a k added, <i>facere</i>, to do, to make (Pokorny, p. 236). "
            "That verb gave English four bases: <b>fact</b> and <b>face</b>, and after a prefix <b>fect</b> and <b>fic</b>, in <i>perfect</i> and <i>efficient</i>. "
            "Greek kept the sense of putting: a <i>thesis</i> and a <i>theme</i> are things set down.",
    "watkins": "dhē-",
    "cite": "Forms and meanings in the headings: Pokorny, p. 236, and the Indo-European Lexicon.",
    "drawn": ("perfect", "perfect, marked: per + fect"),
    "sources": [WSRC("dhē-", ": <i>deed</i>, <i>doom</i>, <i>face</i>, <i>theme</i>, in the list this site uses"),
                ("Pokorny, <i>Indogermanisches etymologisches W&ouml;rterbuch</i> (Bern: Francke, 1959), pp. 235&ndash;239: dh&emacr;-, to set, to put, to lay; p. 236, Latin <i>faci&omacr;</i>, Old English <i>d&omacr;n</i>. Read in the University of Toronto scan", "https://archive.org/details/indogermanisches01pokouoft"),
                ("Indo-European Lexicon, dh&emacr;-, after Pokorny: affect, deed, difficult, do, effect, efficient, face, fact, factory, infect, office, perfect, surface, theme, thesis; -fy, -dom", "https://lrc.la.utexas.edu/lex/master/0376"),
                ("Merriam-Webster, <i>office</i>", "https://www.merriam-webster.com/dictionary/office"),
                ("Merriam-Webster, <i>difficult</i>", "https://www.merriam-webster.com/dictionary/difficult")],
    "roads": DHE_ROADS, "clusters": DHE_CLUSTERS, "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [
        ("fic", "fact and fect, fac and fic",
         ["After a prefix the Latin verb changes its vowel. The plain verb is <i>facere</i>, <i>factum</i>. With a prefix it is "
          "<i>perficere</i>, <i>perfectum</i>; <i>efficere</i>; <i>d&emacr;ficere</i> (Indo-European Lexicon). "
          "So English has fact beside fect, and fic where one might look for fac: <i>fact</i> and <i>perfect</i>, <i>efficient</i> and <i>effect</i>."],
         [("fact", "fact: the plain past form"), ("perfect", "per + fect: after a prefix")]),
        ("endings", "Three endings from the same root",
         ["The Indo-European Lexicon lists three English endings under this root. <b>-fy</b>, to make, is the Latin verb again, through French: "
          "<i>simplify</i>, <i>notify</i>. <b>-fic</b> is in <i>terrific</i> and <i>specific</i>. <b>-dom</b>, a state, is the Old English "
          "<i>d&omacr;m</i> of <i>doom</i>: <i>freedom</i>, <i>kingdom</i>, <i>wisdom</i>.",
          "Pokorny adds that the past tense ending of the Germanic languages is usually traced to this root (p. 236). "
          "If so, the -ed of <i>jumped</i> began as a form of <i>did</i>. He gives it as the usual view, not as settled."],
         [("wisdom", "wis + dom")]),
    ],
    "students": ["do", "deed", "fact", "face", "perfect"],
    "s_lead": "These words come from an old root that means <i>put</i> or <i>do</i>.",
    "s_pair": [("fact", "A thing done: a thing that is true."), ("perfect", "Done all the way.")],
    "s_paras": ["<b>per + fect</b>: done right through.",
                "<b>in + fect</b>: an illness put in.",
                "<b>do</b> and <b>deed</b> are the root in English."],
    "uc": "made 5 December 2026 from Pokorny (pp. 235&ndash;239) and the Indo-European Lexicon. Watkins 2011 was not reread for this page beyond the list the site already uses.",
    "label": "Root family: *dh&emacr;-",
    "desc": "A family of doing and making: the root *dhe-, to set, to put, and do, deed, fact, factory, face, surface, perfect, affect, effect, infect, efficient, difficult, office, thesis and theme.",
}
ROOTS = ROOTS + [DHE]


# ------------------------------------------------------------------ seven more root families (5 December 2026)
# Dante: "Can we do the other PIE categories you suggested?" Each root's head and gloss was read on 5 December 2026 in
# the Pokorny scan he supplied (text layer of the page, checked against the Indo-European Lexicon's index): men-,
# "denken, geistig erregt sein", pp. 726-728; tong- (*teng-), "denken, fuehlen", p. 1088; dei-, "hell glaenzen,
# schimmern, scheinen", pp. 183-187; manu-s or monu-s, "Mann, Mensch", p. 700; bheu-, at first "wachsen, gedeihen",
# then "entstehen, werden, sein" and "wohnen", pp. 146-150; bha-, "sprechen", pp. 105-106; ei-, "gehen", pp. 293-297.
# The English words and the Latin, Greek and Old English forms are from the Lexicon's page for each root.
def _POK(vol, pages, what):
    return ("Pokorny, <i>Indogermanisches etymologisches W&ouml;rterbuch</i> (Bern: Francke, 1959), " + pages + ": " + what
            + ". Read in the University of Toronto scan", "https://archive.org/details/indogermanisches0%dpokouoft" % vol)
def _OTHER(items):
    return {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
            "road": "The Indo-European Lexicon lists these under the root",
            "note": "These have no word sum here: the root is in them, but it is hard to see as a part.", "groups": [items]}
def _LEX(root):
    return "Indo-European Lexicon, <i>" + root + "</i>"
for _k, _v in {"-ey": "an ending for a thing or a doing, as in <i>journey</i>", "-ine": "like, having to do with; in chemistry, the ending of <i>chlorine</i> and its column",
               "micro-": "small", "sym-": "together: syn- before p", "-eme": "a unit of language", "amb-": "around"}.items():
    PARTS.setdefault(_k, _v)
ROOT_PARTS.update({
    "mind": "thought, memory: Old English <i>gemynd</i>", "ment": "mind: Latin <i>m&emacr;ns</i>, <i>mentis</i>", "monit": "warned: Latin <i>mon&emacr;re</i>, <i>monitus</i>", "mus": "a Muse, a Greek goddess of song and the arts: Greek <i>Mousa</i>",
    "think": "have in mind: Old English <i>&thorn;encan</i>", "thought": "what is thought: Old English <i>&thorn;&omacr;ht</i>", "thank": "a kind thought: Old English <i>&thorn;anc</i>",
    "di": "day: Latin <i>di&emacr;s</i>", "journ": "a day: Old French, from Latin <i>diurnus</i>, of the day", "div": "of a god: Latin <i>d&imacr;vus</i>", "dei": "a god: Latin <i>deus</i>",
    "man": "a person: Old English <i>mann</i>",
    "be": "exist: Old English <i>b&emacr;on</i>", "build": "make a dwelling: Old English <i>byldan</i>", "fut": "about to be: Latin <i>fut&umacr;rus</i>", "phys": "nature, growth: Greek <i>ph&yacute;sis</i>",
    "fab": "a telling: Latin <i>f&amacr;bula</i>", "fame": "talk, report: Latin <i>f&amacr;ma</i>", "fam": "talk, report: Latin <i>f&amacr;ma</i>",
    "fate": "what was spoken: Latin <i>f&amacr;tum</i>", "fat": "what was spoken: Latin <i>f&amacr;tum</i>", "fant": "speaking: Latin <i>&imacr;nf&amacr;ns</i>, not able to speak",
    "fess": "admit, say openly: Latin <i>conf&imacr;t&emacr;r&imacr;</i>, <i>profit&emacr;r&imacr;</i>", "phone": "voice, sound: Greek <i>ph&omacr;n&emacr;</i>", "phon": "voice, sound: Greek <i>ph&omacr;n&emacr;</i>",
    "it": "gone; a going: Latin <i>&imacr;re</i>, <i>itum</i>",
})
for _ks, _r in [(("mind", "ment", "monit"), "men-"), (("think", "thought", "thank"), "tong-"), (("di", "journ", "div", "dei"), "dei-"), (("man",), "manu-s"),
                (("be", "build", "fut", "phys"), "bheu-"), (("fab", "fame", "fam", "fate", "fat", "fant", "fess", "phone", "phon"), "bh&amacr;-"), (("it",), "ei-")]:
    ROOT_SRC.update({k: _LEX(_r) for k in _ks})

MEN = {
    "slug": "men", "root": "*men-", "gloss": "to think", "kind": "a root family",
    "h1_s": "*men- means &lsquo;to think&rsquo;",
    "lead": "A Proto-Indo-European root meaning to think, to be stirred in mind (Pokorny, pp. 726&ndash;728; Watkins 2011, <i>men-</i>1). "
            "English kept its own word from it, <b>mind</b>. Latin had <i>m&emacr;ns</i>, mind, in <i>mental</i> and <i>mention</i>, and <i>mon&emacr;re</i>, to warn, to put in mind, in <i>monitor</i> (Indo-European Lexicon). "
            "Watkins also puts Greek <i>Mousa</i>, a Muse, here, and with it <b>music</b> and <b>museum</b>. That step is disputed. The note under <i>mus</i> gives the views.",
    "watkins": "men-1", "cite": "Forms and meanings in the headings: Indo-European Lexicon, <i>men-</i>.",
    "drawn": ("remind", "remind, marked: re + mind"),
    "sources": [WSRC("men-1", ": <i>mind</i>, <i>money</i>, <i>music</i>, in the list this site uses"), _POK(2, "pp. 726&ndash;728", "men-, to think, to be stirred in mind"),
                ("Indo-European Lexicon, men-, after Pokorny: comment, mental, mention, mind, monitor, monument, premonition, automatic, mania, music", "https://lrc.la.utexas.edu/lex/master/1282"),
                ("Merriam-Webster, <i>music</i>: Greek <i>mousik&emacr;</i>, an art of the Muses, from <i>Mousa</i>", "https://www.merriam-webster.com/dictionary/music"),
                ("Merriam-Webster, <i>museum</i>: Latin <i>Museum</i>, a place for learned occupation, from Greek <i>Mouseion</i>, of the Muses", "https://merriam-webster.com/dictionary/museum"),
                ("Merriam-Webster, <i>mosaic</i>: through Medieval Latin <i>musaicum</i>, from Latin <i>museum</i>", "https://www.merriam-webster.com/dictionary/Mosaic"),
                ("Merriam-Webster, <i>muse</i>: the verb is from French <i>muser</i> and has no link to the goddess; <i>amuse</i> is a- + <i>muser</i>", "https://www.merriam-webster.com/dictionary/muse"),
                ("Wiktionary, <i>&Mu;&omicron;&#8166;&sigma;&alpha;</i>: the origin is disputed; five proposals, with Beekes&rsquo;s views", "https://en.wiktionary.org/wiki/%CE%9C%CE%BF%E1%BF%A6%CF%83%CE%B1")],
    "roads": [("Old English <i>gemynd</i>", "mind, memory", [("mind", "mind")]), ("Latin <i>m&emacr;ns</i>, <i>mentis</i>", "mind", [("ment", "ment")]),
              ("Latin <i>mon&emacr;re</i>, <i>monitus</i>", "to warn, to put in mind", [("monit", "monit")]),
              ("Greek <i>Mousa</i>", "a Muse", [("mus", "mus")])],
    "clusters": [
        {"key": "mind", "label": "mind", "spells": ["mind"], "head": "thought, memory",
         "road": "Old English <i>gemynd</i>, mind, memory (Indo-European Lexicon)", "note": "English&rsquo;s own word from the root. To remind is to bring back to mind.",
         "groups": [[("mind", ["mind"], "the part of a person that thinks; take care about"), ("minds", ["mind", "-s"], "more than one mind"),
                     ("mindful", ["mind", "-ful"], "keeping it in mind"), ("mindless", ["mind", "-less"], "done without thought"),
                     ("remind", ["re-", "mind"], "bring back to mind"), ("reminder", ["re-", "mind", "-er"], "a thing that reminds")]]},
        {"key": "ment", "label": "ment", "spells": ["ment"], "head": "mind",
         "road": "Latin <i>m&emacr;ns</i>, <i>mentis</i>, mind; <i>menti&omacr;</i>, a mention; <i>commentus</i>, thought up (Indo-European Lexicon)",
         "note": "Here ment is the base. The ending -ment of <i>instrument</i> is a different part, a suffix.",
         "groups": [[("mental", ["ment", "-al"], "of the mind"), ("mentally", ["ment", "-al", "-ly"], "in the mind"),
                     ("mention", ["ment", "-ion"], "a few words that bring something to mind"), ("comment", ["com-", "ment"], "a thought said about something")]]},
        {"key": "monit", "label": "monit", "spells": ["monit"], "head": "warned",
         "road": "Latin <i>mone&omacr;</i>, <i>mon&emacr;re</i>, <i>monitus</i>, to warn (Indo-European Lexicon)", "note": "To warn is to put in mind.",
         "groups": [[("monitor", ["monit", "-or"], "one who watches and warns; a screen"), ("premonition", ["pre-", "monit", "-ion"], "a warning felt before")]]},
        {"key": "mus", "label": "mus", "spells": ["mus"], "head": "a Muse",
         "road": "Greek <i>Mousa</i>, a Muse; <i>mousik&emacr;</i>, an art of the Muses; <i>Mouseion</i>, a place of the Muses (Watkins 2011; Merriam-Webster)",
         "note": "The Muses were nine Greek goddesses of song, poetry and the arts and sciences (Merriam-Webster). <i>Music</i> was at first any art of theirs, "
                 "and a <i>museum</i> was a place given to them. Watkins (2011) derives <i>Mousa</i> from this root. Wiktionary&rsquo;s entry calls the origin disputed "
                 "and lists five proposals. It reports that Beekes finds a link to &lsquo;think&rsquo; the most appealing of them. He also allows a word borrowed from an older language. "
                 "Two look-alikes are not in the family. The verb <i>muse</i>, to think deeply, and <i>amuse</i> come from French <i>muser</i>, "
                 "and Merriam-Webster says the verb has no link to the goddess. The word sum here writes <i>music</i> as mus + ic, because the -ic is the same part as in <i>heroic</i>. The <a href=\"../studies/music.html\">Music and magic</a> presentation keeps <i>music</i> whole, because a learner meets it as one word and <i>mus</i> is no English word alone. Both are kept on purpose: the sum shows how the word is built, and the whole word is what is taught first. That choice is ours.",
         "groups": [[("music", ["mus", "-ic"], "sounds put together in time; at first, any art of the Muses"), ("musical", ["mus", "-ic", "-al"], "of music; a play with songs"),
                     ("musically", ["mus", "-ic", "-al", "-ly"], "in a musical way"), ("musician", ["mus", "-ic", "-ian"], "a person who plays or writes music"),
                     ("musicians", ["mus", "-ic", "-ian", "-s"], "more than one musician")],
                    [("museum", ["mus", "-eum"], "a place where things worth seeing are kept and shown; at first, a place of the Muses"),
                     ("museums", ["mus", "-eum", "-s"], "more than one museum")]]},
        _OTHER([("monument", None, "a thing built to keep someone in mind: Latin", ""), ("automatic", None, "working by itself: Greek <i>aut&oacute;matos</i>, self-acting", ""),
                ("mania", None, "a wild state of mind: Greek <i>man&iacute;a</i>", ""),
                ("mosaic", None, "a picture made of many small pieces: through Latin <i>museum</i> (Merriam-Webster)", ""),
                ("amnesia", None, "loss of memory: Greek", "")]),
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["mind", "remind", "mental", "mention", "comment"],
    "s_lead": "These words come from an old root that means <i>think</i>.",
    "s_pair": [("mind", "Where you think."), ("remind", "Bring back to mind.")],
    "s_paras": ["<b>re + mind</b>: back to mind.", "<b>ment + al</b>: of the mind.", "<b>mind + ful</b>: keeping it in mind."],
    "uc": "made 5 December 2026 from Pokorny (pp. 726&ndash;728) and the Indo-European Lexicon. The music words were added 9 December 2026 from Watkins and Merriam-Webster.",
    "label": "Root family: *men-", "desc": "A family of thinking: the root *men-, to think, and mind, remind, mindful, mental, mention, comment, monitor, music, musician and museum.",
}
TONG = {
    "slug": "tong", "root": "*tong-", "gloss": "to think, to feel", "kind": "a root family",
    "h1_s": "*tong- means &lsquo;to think, to feel&rsquo;",
    "lead": "A Proto-Indo-European root meaning to think, to feel (Pokorny, p. 1088; Watkins 2011, <i>tong-</i>). It is a Germanic family in English, with three bases. "
            "<b>think</b> is the verb, <b>thought</b> its past and its noun, and <b>thank</b> was at first a thought, then a kind thought (Indo-European Lexicon: Old English <i>&thorn;anc</i>, thought, thanks).",
    "watkins": "tong-", "cite": "Forms and meanings in the headings: Indo-European Lexicon, <i>tong-</i>.",
    "drawn": ("thoughtful", "thoughtful, marked: thought + ful"),
    "sources": [WSRC("tong-", ": <i>think</i>, <i>thought</i>, in the list this site uses"), _POK(3, "p. 1088", "tong- (*teng-), to think, to feel"),
                ("Indo-European Lexicon, tong-, after Pokorny: think, thought, thank, bethink, methinks", "https://lrc.la.utexas.edu/lex/master/2025")],
    "roads": [("Old English <i>&thorn;encan</i>, <i>&thorn;&omacr;ht</i>", "to think; thought", [("think", "think"), ("thought", "thought")]),
              ("Old English <i>&thorn;anc</i>", "thought; thanks", [("thank", "thank")])],
    "clusters": [
        {"key": "think", "label": "think", "spells": ["think"], "head": "have in mind",
         "road": "Old English <i>&thorn;encan</i>, to think (Indo-European Lexicon)", "note": "The verb.",
         "groups": [[("think", ["think"], "use the mind; have an idea"), ("thinks", ["think", "-s"], "uses the mind"), ("thinking", ["think", "-ing"], "using the mind"),
                     ("thinker", ["think", "-er"], "one who thinks"), ("rethink", ["re-", "think"], "think again")]]},
        {"key": "thought", "label": "thought", "spells": ["thought"], "head": "what is thought",
         "road": "Old English <i>&thorn;&omacr;hte</i>, thought, and <i>&thorn;&omacr;ht</i>, a thought (Indo-European Lexicon)",
         "note": "The past of <i>think</i> and its noun, with the vowel changed and gh for a sound English once had.",
         "groups": [[("thought", ["thought"], "an idea; did think"), ("thoughts", ["thought", "-s"], "ideas"),
                     ("thoughtful", ["thought", "-ful"], "full of thought; kind"), ("thoughtless", ["thought", "-less"], "without thought for others")]]},
        {"key": "thank", "label": "thank", "spells": ["thank"], "head": "a kind thought",
         "road": "Old English <i>&thorn;anc</i>, thought; thanks, gratitude (Indo-European Lexicon)", "note": "To thank is to say the kind thought.",
         "groups": [[("thank", ["thank"], "say you are glad of what was done"), ("thanks", ["thank", "-s"], "words of gladness for what was done"),
                     ("thanked", ["thank", "-ed"], "said thanks"), ("thankful", ["thank", "-ful"], "glad of what was done"), ("thankless", ["thank", "-less"], "bringing no thanks")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["think", "thought", "thank", "thankful", "thinking"],
    "s_lead": "These words come from an old root that means <i>think</i>.",
    "s_pair": [("think", "Use your mind."), ("thank", "Say a kind thought.")],
    "s_paras": ["<b>think + ing</b>.", "<b>thought + ful</b>: full of thought.", "<b>thank + ful</b>: full of thanks."],
    "uc": "made 5 December 2026 from Pokorny (p. 1088) and the Indo-European Lexicon.",
    "label": "Root family: *tong-", "desc": "A family of thinking: the root *tong-, to think, to feel, and think, thinker, rethink, thought, thoughtful, thank and thankful.",
}
DEI = {
    "slug": "dei", "root": "*dei-", "gloss": "to shine", "kind": "a root family",
    "h1_s": "*dei- means &lsquo;to shine&rsquo;",
    "lead": "A Proto-Indo-European root meaning to shine brightly (Pokorny, pp. 183&ndash;187). From the bright sky came words for day and words for a god. "
            "Latin <i>di&emacr;s</i>, day, is in <i>diary</i> and <i>dial</i>, and through French in <i>journal</i> and <i>journey</i>. "
            "Latin <i>deus</i>, a god, and <i>d&imacr;vus</i>, godlike, are in <i>deity</i> and <i>divine</i> (Indo-European Lexicon). "
            "The English word <i>day</i> is not in the Lexicon&rsquo;s list for this root.",
    "cite": "Forms and meanings in the headings: Indo-European Lexicon, <i>dei-</i>.",
    "drawn": ("journal", "journal, marked: journ + al"),
    "sources": [_POK(1, "pp. 183&ndash;187", "dei-, to shine brightly, to gleam"),
                ("Indo-European Lexicon, dei-, after Pokorny: adjourn, deity, dial, diary, divine, journal, journey, July, meridian, Tuesday, Zeus", "https://lrc.la.utexas.edu/lex/master/0322")],
    "roads": [("Latin <i>di&emacr;s</i>", "day", [("di", "di")]), ("Old French, from Latin <i>diurnus</i>", "of the day", [("journ", "journ")]),
              ("Latin <i>deus</i>, <i>d&imacr;vus</i>", "a god; godlike", [("div", "div"), ("dei", "dei")])],
    "clusters": [
        {"key": "di", "label": "di", "spells": ["di"], "head": "day",
         "road": "Latin <i>di&emacr;s</i>, day (Indo-European Lexicon)", "note": "A diary is kept by the day, and a dial at first showed the hour of the day.",
         "groups": [[("diary", ["di", "-ary"], "a book written in day by day"), ("dial", ["di", "-al"], "a face with marks to read a measure from")]]},
        {"key": "journ", "label": "journ", "spells": ["journ"], "head": "a day",
         "road": "Latin <i>diurnus</i>, during the day (Indo-European Lexicon), worn down in French",
         "note": "French turned di into j. A journey was a day&rsquo;s travel, and a journal a day&rsquo;s record.",
         "groups": [[("journal", ["journ", "-al"], "a record kept day by day"), ("journalist", ["journ", "-al", "-ist"], "one who writes the news"),
                     ("journey", ["journ", "-ey"], "a trip from one place to another"), ("adjourn", ["ad-", "journ"], "stop a meeting until another day")]]},
        {"key": "div", "label": "div", "spells": ["div"], "head": "of a god",
         "road": "Latin <i>d&imacr;vus</i>, godlike, divine (Indo-European Lexicon)", "note": "The gods were the bright ones.",
         "groups": [[("divine", ["div", "-ine"], "of a god; very good"), ("divinity", ["div", "-in(e)", "-ity"], "the state of being a god")]]},
        {"key": "dei", "label": "dei", "spells": ["dei"], "head": "a god",
         "road": "Latin <i>deus</i>, a god (Indo-European Lexicon)", "note": "The same root as div, in another Latin form.",
         "groups": [[("deity", ["dei", "-ty"], "a god")]]},
        _OTHER([("Tuesday", None, "the day of Tiw, an old god: Old English <i>T&imacr;wes-d&aelig;g</i>", ""), ("July", None, "the month named for Julius Caesar", ""),
                ("meridian", None, "the line of midday", ""), ("Zeus", None, "the chief Greek god", "")]),
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["diary", "journal", "journey", "divine"],
    "s_lead": "These words come from an old root that means <i>shine</i>. It gave words for <i>day</i>.",
    "s_pair": [("diary", "Written day by day."), ("journey", "At first, a day of travel.")],
    "s_paras": ["<b>di + ary</b>: of the day.", "<b>journ + al</b>: a day&rsquo;s record.", "<b>journ + ey</b>: a day&rsquo;s travel."],
    "uc": "made 5 December 2026 from Pokorny (pp. 183&ndash;187) and the Indo-European Lexicon. Watkins 2011 was not read for this page.",
    "label": "Root family: *dei-", "desc": "A family of the bright sky: the root *dei-, to shine, and diary, dial, journal, journey, adjourn, divine and deity.",
}
MANU = {
    "slug": "manu", "root": "*man-", "gloss": "a person", "kind": "a root family",
    "h1_s": "*man- means &lsquo;a person&rsquo;",
    "lead": "A Proto-Indo-European word for a person, a human being (Pokorny, p. 700). Old English <i>mann</i> meant a person of either sex, and <i>woman</i> is "
            "<i>w&imacr;f-man</i>, wife-person (Indo-European Lexicon). <i>Human</i> is not in this family: it is on the base hum, from another root.",
    "cite": "Forms and meanings in the headings: Indo-European Lexicon, <i>manu-s</i>.",
    "drawn": ("mankind", "mankind, marked: man + kind"),
    "sources": [_POK(2, "p. 700", "manu-s or monu-s, man, person"),
                ("Indo-European Lexicon, manu-s, after Pokorny: man, men, mankind, woman, women, yeoman, Norman, mannequin", "https://lrc.la.utexas.edu/lex/master/1224")],
    "roads": [("Old English <i>mann</i>", "a person", [("man", "man")])],
    "clusters": [
        {"key": "man", "label": "man", "spells": ["man"], "head": "a person",
         "road": "Old English <i>mann</i>, <i>monn</i>, man, person; <i>mann-cynn</i>, mankind; <i>w&imacr;f-man</i>, woman (Indo-European Lexicon)",
         "note": "In <i>woman</i> the first part, wife, has worn down to wo. <i>Men</i> and <i>women</i> change the vowel to show more than one.",
         "groups": [[("man", ["man"], "a grown male person; at first, any person"), ("men", None, "more than one man", "m"),
                     ("manly", ["man", "-ly"], "as a man is said to be"), ("manhood", ["man", "-hood"], "the state of being a man"),
                     ("mankind", ["man", "kind"], "all people")],
                    [("woman", None, "a grown female person: wife + man", "man"), ("women", None, "more than one woman", "m")]]},
        _OTHER([("yeoman", None, "a farmer who owned his land; a servant in a great house", ""), ("Norman", None, "a north-man: one of the people of Normandy", ""),
                ("mannequin", None, "a model of a person: Dutch, little man", "")]),
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["man", "men", "woman", "women", "mankind"],
    "s_lead": "These words come from an old word for <i>a person</i>.",
    "s_pair": [("man", "One."), ("men", "More than one.")],
    "s_paras": ["<b>man + kind</b>: all people.", "<b>woman</b> was once <i>wife-man</i>.", "<b>men</b> and <b>women</b> change a vowel."],
    "uc": "made 5 December 2026 from Pokorny (p. 700) and the Indo-European Lexicon. Watkins 2011 was not read for this page.",
    "label": "Root family: *man-", "desc": "A family of people: the root *man-, a person, and man, men, manly, manhood, mankind, woman and women.",
}
BHEU = {
    "slug": "bheu", "root": "*bheu-", "gloss": "to be, to grow", "kind": "a root family",
    "h1_s": "*bheu- means &lsquo;to be, to grow&rsquo;",
    "lead": "A Proto-Indo-European root. Pokorny gives its first sense as to grow, to thrive, and from that to come into being, to be, and to dwell (pp. 146&ndash;150; Watkins 2011, <i>bheu&#601;-</i>). "
            "English has all three. <b>be</b> is the being. <b>build</b> is the dwelling: Old English <i>byldan</i>, from <i>bold</i>, a house. "
            "Latin <i>fut&umacr;rus</i>, about to be, gave <i>future</i>, and Greek <i>ph&yacute;sis</i>, growth, nature, gave <i>physics</i> (Indo-European Lexicon).",
    "watkins": "bheuə-", "cite": "Forms and meanings in the headings: Indo-European Lexicon, <i>bheu-</i>.",
    "drawn": ("future", "future, marked: fut + ure, with the t and the u of -ure spelling ch"),
    "sources": [WSRC("bheuə-", ", in the list this site uses"), _POK(1, "pp. 146&ndash;150", "bheu-, at first to grow, to thrive; then to come to be, to be, to dwell"),
                ("Indo-European Lexicon, bheu-, after Pokorny: be, been, build, built, future, husband, neighbor, physics, physique, booth, bower", "https://lrc.la.utexas.edu/lex/master/0249")],
    "roads": [("Old English <i>b&emacr;on</i>", "to be", [("be", "be")]), ("Old English <i>byldan</i>", "to build", [("build", "build")]),
              ("Latin <i>fut&umacr;rus</i>", "about to be", [("fut", "fut")]), ("Greek <i>ph&yacute;sis</i>", "growth, nature", [("phys", "phys")])],
    "clusters": [
        {"key": "be", "label": "be", "spells": ["be"], "head": "exist",
         "road": "Old English <i>b&emacr;on</i>, to be (Indo-European Lexicon)", "note": "<i>Am</i>, <i>is</i>, <i>are</i> and <i>was</i> are from other roots. Only be, been and being are this one.",
         "groups": [[("be", ["be"], "exist; live"), ("been", ["be", "-en"], "has existed"), ("being", ["be", "-ing"], "existing; a living thing")]]},
        {"key": "build", "label": "build", "spells": ["build"], "head": "make a dwelling",
         "road": "Old English <i>byldan</i>, to build; <i>bold</i>, a house, a dwelling (Indo-European Lexicon)", "note": "To build was to make a place to be.",
         "groups": [[("build", ["build"], "make by putting parts together"), ("built", None, "made: the past of build", "buil"),
                     ("builder", ["build", "-er"], "one who builds"), ("building", ["build", "-ing"], "a thing built to be in"), ("rebuild", ["re-", "build"], "build again")]]},
        {"key": "fut", "label": "fut", "spells": ["fut"], "head": "about to be",
         "road": "Latin <i>fut&umacr;rus</i>, about to be (Indo-European Lexicon)", "note": "The time that is going to be.",
         "groups": [[("future", ["fut", "-ure"], "the time to come"), ("futures", ["fut", "-ure", "-s"], "times to come")]]},
        {"key": "phys", "label": "phys", "spells": ["phys"], "head": "nature, growth",
         "road": "Greek <i>ph&yacute;sis</i>, growth, nature; Latin <i>physica</i>, natural science (Indo-European Lexicon)", "note": "The Greek spelling, with ph and y. Nature is what grows.",
         "groups": [[("physics", ["phys", "-ic", "-s"], "the science of matter and force"), ("physical", ["phys", "-ic", "-al"], "of the body; of nature"),
                     ("physician", ["phys", "-ic", "-ian"], "a doctor")]]},
        _OTHER([("neighbour", None, "one who dwells near: Old English <i>n&emacr;ahgeb&umacr;r</i>, near-dweller", ""),
                ("husband", None, "at first, the master of a house: Old English <i>h&umacr;sbonda</i>", ""), ("booth", None, "a small shelter", "")]),
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["be", "been", "build", "built", "future"],
    "s_lead": "These words come from an old root that means <i>be</i> and <i>grow</i>.",
    "s_pair": [("be", "Exist."), ("build", "Make a place to be.")],
    "s_paras": ["<b>be + ing</b>.", "<b>build + er</b>: one who builds.", "<b>fut + ure</b>: the time that will be."],
    "uc": "made 5 December 2026 from Pokorny (pp. 146&ndash;150) and the Indo-European Lexicon.",
    "label": "Root family: *bheu-", "desc": "A family of being and growing: the root *bheu-, to be, to grow, and be, been, being, build, builder, building, future, physics and physical.",
}
BHA = {
    "slug": "bha", "root": "*bh&amacr;-", "gloss": "to speak", "kind": "a root family",
    "h1_s": "*bh&amacr;- means &lsquo;to speak&rsquo;",
    "lead": "A Proto-Indo-European root meaning to speak (Pokorny, pp. 105&ndash;106; Watkins 2011, <i>bh&amacr;-</i>2). Latin had <i>f&amacr;r&imacr;</i>, to speak, with <i>f&amacr;bula</i>, a telling, "
            "<i>f&amacr;ma</i>, talk, and <i>f&amacr;tum</i>, what was spoken. An <i>infant</i> is one who cannot yet speak. "
            "Greek had <i>ph&omacr;n&emacr;</i>, voice, which gives <i>phone</i>, <i>phonics</i> and <i>phoneme</i> (Indo-European Lexicon).",
    "watkins": "bhā-2", "cite": "Forms and meanings in the headings: Indo-European Lexicon, <i>bh&amacr;-</i>.",
    "drawn": ("phonics", "phonics, marked: phon(e) + ic + s"),
    "sources": [WSRC("bhā-2", ", in the list this site uses"), _POK(1, "pp. 105&ndash;106", "bh&amacr;-, to speak"),
                ("Indo-European Lexicon, bh&amacr;-, after Pokorny: confess, fable, fame, famous, fate, infant, phone, phoneme, phonetic, preface, profess, prophet, symphony", "https://lrc.la.utexas.edu/lex/master/0180"),
                ("Merriam-Webster, <i>phoneme</i>", "https://www.merriam-webster.com/dictionary/phoneme")],
    "roads": [("Latin <i>f&amacr;bula</i>, <i>f&amacr;ma</i>, <i>f&amacr;tum</i>", "a telling; talk; what was spoken", [("fab", "fab"), ("fame", "fame, fam"), ("fate", "fate, fat")]),
              ("Latin <i>&imacr;nf&amacr;ns</i>", "not able to speak", [("fant", "fant")]), ("Latin <i>conf&imacr;t&emacr;r&imacr;</i>, <i>profit&emacr;r&imacr;</i>", "to admit; to say openly", [("fess", "fess")]),
              ("Greek <i>ph&omacr;n&emacr;</i>", "voice", [("phone", "phone, phon")])],
    "clusters": [
        {"key": "fab", "label": "fab", "spells": ["fab"], "head": "a telling",
         "road": "Latin <i>f&amacr;bula</i>, a play, a fable, talk (Indo-European Lexicon)", "note": "A story that is told.",
         "groups": [[("fable", None, "a short story with a lesson", "fab"), ("fabulous", None, "as in a fable: too good to be true; very good", "fab")]]},
        {"key": "fame", "label": "fame, fam", "spells": ["fame", "fam"], "head": "talk, report",
         "road": "Latin <i>f&amacr;ma</i>, talk, report (Indo-European Lexicon)", "note": "Fame is being talked about.",
         "groups": [[("fame", ["fame"], "being known and talked about"), ("famous", ["fam(e)", "-ous"], "known by many"), ("infamous", ["in-", "fam(e)", "-ous"], "known for something bad")]]},
        {"key": "fate", "label": "fate, fat", "spells": ["fate", "fat"], "head": "what was spoken",
         "road": "Latin <i>f&amacr;tum</i>, fate, a divine utterance (Indo-European Lexicon)", "note": "What the gods have said will be.",
         "groups": [[("fate", ["fate"], "what is bound to happen"), ("fatal", ["fat(e)", "-al"], "causing death")]]},
        {"key": "fant", "label": "fant", "spells": ["fant"], "head": "speaking",
         "road": "Latin <i>&imacr;nf&amacr;ns</i>, <i>&imacr;nfantis</i>, not able to speak; an infant (Indo-European Lexicon)", "note": "In- here is not.",
         "groups": [[("infant", ["in-", "fant"], "a baby: one who cannot yet speak")]]},
        {"key": "fess", "label": "fess", "spells": ["fess"], "head": "admit, say openly",
         "road": "Latin <i>confiteor</i>, to admit, confess; <i>profiteor</i>, <i>professus</i>, to profess (Indo-European Lexicon)",
         "note": "To say it out. Before -ion the two s and the i spell sh.",
         "groups": [[("confess", ["con-", "fess"], "admit to a wrong"), ("confession", ["con-", "fess", "-ion"], "an admitting of a wrong"),
                     ("profess", ["pro-", "fess"], "say openly"), ("profession", ["pro-", "fess", "-ion"], "work that takes long training"),
                     ("professor", ["pro-", "fess", "-or"], "a teacher at a university")]]},
        {"key": "phone", "label": "phone, phon", "spells": ["phone", "phon"], "head": "voice, sound",
         "road": "Greek <i>ph&omacr;n&emacr;</i>, voice (Indo-European Lexicon)",
         "note": "The Greek spelling, with ph. Phonics is the teaching of the sounds, and a phoneme is one sound of a language."
                 " Merriam-Webster gives <i>phoneme</i> as French <i>phon&egrave;me</i>, from Greek <i>ph&omacr;n&emacr;ma</i>, which divides as <i>ph&omacr;n&emacr;-</i> and <i>-ma</i>. The sum phon(e) + eme is our reading of the spelling.",
         "groups": [[("phone", ["phone"], "a device for talking at a distance"), ("telephone", ["tele-", "phone"], "a phone: far voice"),
                     ("microphone", ["micro-", "phone"], "a device that picks up sound"), ("phonics", ["phon(e)", "-ic", "-s"], "teaching reading by the sounds letters spell"),
                     ("phoneme", ["phon(e)", "-eme"], "one sound of a language"), ("symphony", ["sym-", "phon(e)", "-y"], "a long work for an orchestra: sounds together")]]},
        _OTHER([("preface", None, "words said before: Latin <i>praef&amacr;r&imacr;</i>, to say beforehand", ""), ("prophet", None, "one who speaks for a god: Greek", ""),
                ("ban", None, "forbid by a spoken order: Old English <i>bannan</i>", "")]),
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["phone", "fable", "fame", "famous", "phonics"],
    "s_lead": "These words come from an old root that means <i>speak</i>.",
    "s_pair": [("phone", "Voice."), ("fable", "A story told.")],
    "s_paras": ["<b>tele + phone</b>: far voice.", "<b>fam(e) + ous</b>: talked about.", "<b>phon(e) + ic + s</b>: the sounds."],
    "uc": "made 5 December 2026 from Pokorny (pp. 105&ndash;106) and the Indo-European Lexicon.",
    "label": "Root family: *bh&amacr;-", "desc": "A family of speaking: the root *bha-, to speak, and fable, fame, famous, fate, infant, confess, profess, phone, phonics, phoneme and symphony.",
}
EI = {
    "slug": "ei", "root": "*ei-", "gloss": "to go", "kind": "a root family",
    "h1_s": "*ei- means &lsquo;to go&rsquo;",
    "lead": "A Proto-Indo-European root meaning to go (Pokorny, pp. 293&ndash;297; Watkins 2011, <i>ei-</i>). Latin had <i>&imacr;re</i>, to go, with the past form <i>itum</i>. "
            "English has it as <b>it</b> after a prefix: <i>exit</i>, a going out; <i>transit</i>, a going across; <i>initial</i>, at the going in (Indo-European Lexicon).",
    "watkins": "ei-", "cite": "Forms and meanings in the headings: Indo-European Lexicon, <i>ei-</i>.",
    "drawn": ("exit", "exit, marked: ex + it"),
    "sources": [WSRC("ei-", ", in the list this site uses"), _POK(1, "pp. 293&ndash;297", "ei-, to go"),
                ("Indo-European Lexicon, ei-, after Pokorny: ambition, circuit, exit, initial, initiate, issue, itinerary, perish, sudden, transit, transitive", "https://lrc.la.utexas.edu/lex/master/0452")],
    "roads": [("Latin <i>&imacr;re</i>, past form <i>itum</i>", "to go; gone", [("it", "it")])],
    "clusters": [
        {"key": "it", "label": "it", "spells": ["it"], "head": "gone; a going",
         "road": "Latin <i>e&omacr;</i>, <i>&imacr;re</i>, <i>itus</i>, to go; <i>exitus</i>, a going out; <i>initium</i>, a beginning; <i>ambitus</i>, a going round (Indo-European Lexicon)",
         "note": "Two letters, always after a prefix. Before -ion and -ial the t and the i spell sh.",
         "groups": [[("exit", ["ex-", "it"], "the way out; go out"), ("exits", ["ex-", "it", "-s"], "ways out; goes out"),
                     ("transit", ["trans-", "it"], "a going across"), ("transition", ["trans-", "it", "-ion"], "a change from one state to another"),
                     ("transitive", ["trans-", "it", "-ive"], "of a verb: passing its action over to an object")],
                    [("initial", ["in-", "it", "-ial"], "at the start; the first letter of a name"), ("initials", ["in-", "it", "-ial", "-s"], "the first letters of a name"),
                     ("ambition", ["amb-", "it", "-ion"], "a strong wish to get ahead: at first, a going round for votes"),
                     ("ambitious", ["amb-", "it", "-ious"], "having a strong wish to get ahead")]]},
        _OTHER([("circuit", None, "a going round: a path that comes back to its start", ""), ("issue", None, "a going out: what comes out", ""),
                ("perish", None, "go to ruin: die", ""), ("sudden", None, "coming up without warning", ""), ("itinerary", None, "the plan of a journey: Latin <i>iter</i>, a way", "")]),
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["exit", "transit", "initial"],
    "s_lead": "These words come from an old root that means <i>go</i>.",
    "s_pair": [("exit", "The way out."), ("transit", "A going across.")],
    "s_paras": ["<b>ex + it</b>: go out.", "<b>trans + it</b>: go across.", "<b>in + it + ial</b>: at the going in."],
    "uc": "made 5 December 2026 from Pokorny (pp. 293&ndash;297) and the Indo-European Lexicon.",
    "label": "Root family: *ei-", "desc": "A family of going: the root *ei-, to go, and exit, transit, transition, transitive, initial, ambition and ambitious.",
}
for _R in (MEN, TONG, DEI, MANU, BHEU, BHA, EI):
    _R.setdefault("extra", [])
ROOTS = ROOTS + [MEN, TONG, DEI, MANU, BHEU, BHA, EI]


# ------------------------------------------------------------------ *kent-, to prick (8 and 17 December 2026)
# Dante, 8 December: "Can you add the word concentrate to the word families built around the PIE for concentrate, which
# I think is related to center or centre?" The family was built that day on a branch from the Indo-European Lexicon and
# held for his review. On 17 December he asked again for a family around centre (concentric, concentrate), and the root
# was checked against Watkins 2011, kent-: "To prick, jab. 1. center; amniocentesis, dicentra, eccentric, from Greek
# kentein, to prick" (Pokorny kent- 567). Concentrate and concentric are from Merriam-Webster: com- + Latin centrum.
ROOT_PARTS.update({
    "centre": "the middle point: Latin <i>centrum</i>, from Greek <i>k&eacute;ntron</i>, a sharp point, the fixed point of a compass",
    "center": "the middle point: the American spelling of <i>centre</i>",
})
ROOT_SRC.update({k: _LEX("kent-") for k in ("centre", "center")})
KENT = {
    "slug": "kent", "root": "*kent-", "gloss": "to prick", "kind": "a root family",
    "h1_s": "*kent- means &lsquo;to prick&rsquo;",
    "lead": "*kent- is a reconstructed root meaning to prick, to jab (Watkins 2011). Greek had <i>kente&icirc;n</i>, to prick, "
            "and <i>k&eacute;ntron</i>, a sharp point (Indo-European Lexicon). That was the goad that pricks an ox, and the point of a compass, which pricks the middle of the circle it draws. "
            "Latin took <i>k&eacute;ntron</i> as <i>centrum</i>, and English has it as <b>centre</b>, spelled <b>center</b> in the United States. "
            "To <i>concentrate</i> is to bring things together at one centre.",
    "watkins": "kent-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>kent-</i>, and the Indo-European Lexicon, <i>k&#785;ent-</i>.",
    "drawn": ("concentrate", "concentrate, marked: con + centr + ate"),
    "sources": [WSRC("kent-"),
                ("Indo-European Lexicon, k&#785;ent-, to stab, to stick, after Pokorny: Greek <i>kente&omacr;</i>, <i>k&eacute;ntron</i>, <i>ekkentros</i>; Latin <i>centrum</i>; "
                 "English centre, center, eccentric, amniocentesis", "https://lrc.la.utexas.edu/lex/master/0921"),
                ("Merriam-Webster, <i>concentrate</i> and <i>concentric</i>: <i>com-</i> + Latin <i>centrum</i>, centre", "https://www.merriam-webster.com/dictionary/concentrate")],
    "roads": [("Greek <i>k&eacute;ntron</i>, through Latin <i>centrum</i>", "a sharp point; the centre of a circle", [("centre", "centre, center")])],
    "clusters": [
        {"key": "centre", "label": "centre", "spells": ["centre", "center", "centr"], "head": "the middle point",
         "road": "Latin <i>centrum</i>, the centre of a circle, from Greek <i>k&eacute;ntron</i>, a sharp point (Indo-European Lexicon)",
         "note": "Centre is the spelling of Britain and Canada, center of the United States. Before a vowel suffix the base is centr: the e drops, and the r stays with the t. "
                 "Merriam-Webster gives <i>concentrate</i> and <i>concentric</i> as <i>com-</i> + Latin <i>centrum</i>. Watkins (2011) lists <i>eccentric</i> under the root.",
         "groups": [[("centre", ["centre"], "the middle point of something; a place for one purpose", "centre"),
                     ("center", ["center"], "centre, in the American spelling", "center"),
                     ("centres", ["centre", "-s"], "more than one centre", "centre"),
                     ("central", ["centr(e)", "-al"], "in the middle; most important", "centr"),
                     ("centralize", ["centr(e)", "-al", "-ize"], "bring under control from one centre", "centr")],
                    [("concentric", ["con-", "centr(e)", "-ic"], "having the same centre", "centr"),
                     ("eccentric", ["ec-", "centr(e)", "-ic"], "odd, unusual: at first, out of centre", "centr")],
                    [("concentrate", ["con-", "centr(e)", "-ate"], "bring together at one centre; give all your attention to one thing", "centr"),
                     ("concentrates", ["con-", "centr(e)", "-ate", "-s"], "brings together at one centre", "centr"),
                     ("concentrated", ["con-", "centr(e)", "-at(e)", "-ed"], "brought together in one place; made stronger with the water taken out", "centr"),
                     ("concentrating", ["con-", "centr(e)", "-at(e)", "-ing"], "giving all your attention to one thing", "centr"),
                     ("concentration", ["con-", "centr(e)", "-at(e)", "-ion"], "close attention; how much of one thing is in a mixture", "centr")]]},
        _OTHER([("amniocentesis", None, "a test that draws fluid with a needle: Greek <i>k&eacute;nt&emacr;sis</i>, a pricking", "")]),
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["centre", "central", "concentrate", "concentration"],
    "s_lead": "These words come from an old root that means <i>prick</i>. The point of a compass pricks the centre of a circle.",
    "s_pair": [("centre", "The middle."), ("concentrate", "Bring together at one centre.")],
    "s_paras": ["<b>centr + al</b>: in the middle.", "<b>con + centr + ate</b>: bring to one centre.", "<b>con + centr + at + ion</b>: close attention."],
    "uc": "made 8 December 2026 from the Indo-European Lexicon and checked against Watkins 2011, <i>kent-</i>, on 17 December.",
    "label": "Root family: *kent-", "desc": "A family of pricking: the root *kent-, to prick, and centre, center, central, concentric, eccentric, concentrate and concentration.",
    "extra": [],
}
ROOTS = ROOTS + [KENT]


# *akw-a-, water. Watkins 2011, akw-a-: 1 (Germanic: ait; island, from Old English ig, ieg, island, "thing on the
# water"), 2 (Latin aqua, water: aqua, aquarelle, aquarium, aquatic, aqui-, ewer, gouache, aquamarine, aquatint,
# aquavit, aqueduct, sewer). Made 17 December 2026 (Dante: "family of aqua- aquarium, etc"). Merriam-Webster was read
# that day for island, aquarium, aquatic, aquifer, sewer and ewer. Aquamarine has no marks yet: the i of marine is
# said as in machine, which waits for a ruling, so it sits with the other spellings.
ROOT_PARTS.update({"aqua": "water: Latin <i>aqua</i>", "aqu": "water: Latin <i>aqua</i>", "aqui": "water: Latin <i>aqua</i>"})
for _k, _v in {"-arium": "a place for: <i>aquarium</i>, <i>planetarium</i>", "-atic": "having to do with: <i>aquatic</i>",
               "culture": "the growing or raising of something"}.items():
    PARTS.setdefault(_k, _v)
AKWA = {
    "slug": "akwa", "root": "*akw-&amacr;-", "gloss": "water", "kind": "a root family",
    "h1_s": "*akw-&amacr;- means &lsquo;water&rsquo;",
    "lead": "*akw-&amacr;- is a reconstructed root meaning water (Watkins 2011). Latin had it as <i>aqua</i>, water, and English built <b>aquarium</b>, <b>aquatic</b> and <b>aqueduct</b> on that. "
            "Old English had it as <i>&imacr;g</i>, a thing on the water, which is the first part of <i>island</i>.",
    "watkins": "akw-&amacr;-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>akw-&amacr;-</i>.",
    "drawn": ("aquatic", "aquatic, marked: aqu + atic"),
    "sources": [WSRC("akw-&amacr;-"),
                ("Merriam-Webster, <i>aquatic</i>: Latin <i>aqu&amacr;ticus</i>, from <i>aqua</i>, water, and <i>-&amacr;ticus</i>", "https://www.merriam-webster.com/dictionary/aquatic"),
                ("Merriam-Webster, <i>aquarium</i>: probably an alteration of <i>aquatic vivarium</i>", "https://www.merriam-webster.com/dictionary/aquarium"),
                ("Merriam-Webster, <i>aquifer</i>: French <i>aquif&egrave;re</i>, water-bearing, from <i>aqui-</i> and <i>-f&egrave;re</i>, bearing", "https://www.merriam-webster.com/dictionary/aquifer"),
                ("Merriam-Webster, <i>island</i>: Old English <i>&imacr;gland</i>; the s was added in the 1500s under the influence of <i>isle</i>", "https://www.merriam-webster.com/dictionary/island"),
                ("Merriam-Webster, <i>sewer</i>: Vulgar Latin <i>exaquare</i>, from Latin <i>ex-</i> and <i>aqua</i>", "https://www.merriam-webster.com/dictionary/sewer"),
                ("Merriam-Webster, <i>ewer</i>: Latin <i>aquarium</i>, a water source, from <i>aqua</i>", "https://www.merriam-webster.com/dictionary/ewer")],
    "roads": [("Latin <i>aqua</i>", "water", [("aqua", "aqua, aqu, aque, aqui")])],
    "clusters": [
        {"key": "aqua", "label": "aqua", "spells": ["aqua", "aque", "aqui", "aqu"], "head": "water",
         "road": "Latin <i>aqua</i>, water (Watkins 2011)",
         "note": "The base is aqua. Before a vowel suffix the last a drops: aqu(a) + atic, aqu(a) + arium. In a compound the a may stay or change to e or i: aquaculture, aqueduct, aquifer. "
                 "Merriam-Webster gives <i>aquatic</i> as Latin <i>aqua</i> and <i>-&amacr;ticus</i>. It gives <i>aquarium</i> as probably a reshaping of <i>aquatic vivarium</i>. "
                 "The word sum aqu(a) + arium is our reading of the spelling.",
         "groups": [[("aqua", ["aqua"], "a light blue-green colour; water, in science and on labels", "aqua"),
                     ("aquatic", ["aqu(a)", "-atic"], "living in water or done in water", "aqu"),
                     ("aquatics", ["aqu(a)", "-atic", "-s"], "sports done in water", "aqu"),
                     ("aquarium", ["aqu(a)", "-arium"], "a tank of water for fish; a building with many such tanks", "aqu"),
                     ("aquariums", ["aqu(a)", "-arium", "-s"], "more than one aquarium", "aqu")],
                    [("aquaculture", ["aqua", "culture"], "the raising of fish and water plants for food", "aqua"),
                     ("aqueduct", ["aque", "duct"], "a channel that leads water", "aque"),
                     ("aqueducts", ["aque", "duct", "-s"], "more than one aqueduct", "aque"),
                     ("aquifer", ["aqui", "fer"], "a layer of rock under the ground that holds water", "aqui"),
                     ("aquifers", ["aqui", "fer", "-s"], "more than one aquifer", "aqui")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (2011) lists these under the root",
         "note": "These have no word sum and no marks here. <i>Island</i> is Old English <i>&imacr;gland</i>, and its first part is the root. "
                 "The s was added in the 1500s by people who linked the word to <i>isle</i>, which comes from Latin <i>insula</i> (Merriam-Webster). "
                 "<i>Sewer</i> goes back to Latin <i>ex-</i> and <i>aqua</i>: a drain takes water out (Merriam-Webster). "
                 "<i>Ewer</i> is Latin <i>aquarium</i>, a water source, worn down in French (Merriam-Webster). <i>Aquamarine</i> is aqua and marine, sea water.",
         "groups": [[("island", None, "land with water all around it", ""), ("sewer", None, "a pipe under the ground that carries waste water away", ""),
                     ("ewer", None, "a large jug for water", ""), ("aquamarine", None, "a blue-green gem; its colour", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["aqua", "aquatic", "aquarium", "aqueduct"],
    "s_lead": "These words come from an old root that means <i>water</i>.",
    "s_pair": [("aquatic", "Living in water."), ("aquarium", "A tank of water for fish.")],
    "s_paras": ["<b>aqu + atic</b>: to do with water.", "<b>aqu + arium</b>: a place for water.", "<b>aque + duct</b>: a channel that leads water."],
    "uc": "made 17 December 2026 from Watkins 2011, <i>akw-&amacr;-</i>, and Merriam-Webster.",
    "label": "Root family: *akw-&amacr;-", "desc": "A family of water: the root *akw-a-, water, and aqua, aquatic, aquarium, aquaculture, aqueduct and aquifer, with island, sewer and ewer.",
    "extra": [],
}
ROOTS = ROOTS + [AKWA]


# *plek-, to plait. Watkins 2011, plek- (the list was read in the 1985 edition where the scan of 2011 is broken): 2
# (Latin -plex, -fold: duplex, multiplex), 3 (Latin plicare, to fold: ply, pliant, plait; apply, complicate, complice,
# deploy, display, employ, explicate, explicit, implicate, replicate, supplicate), 4 (Latin plectere, to plait: plexus,
# complex, perplex), 1 (Germanic: flax). Duplicate is under dwo- in 2011. Made 17 December 2026 (Dante asked which
# words have plic, then for the family). Merriam-Webster was read that day for ply, reply, imply and multiply.
# Simple and simplicity stay on the *sem- page. The -ple words (triple, multiple) are left off: where Watkins puts
# Latin -plus was not confirmed.
ROOT_PARTS.update({"plic": "fold: Latin <i>plic&amacr;re</i>, to fold", "ply": "fold: Latin <i>plic&amacr;re</i>, through French",
                   "ploy": "fold: Latin <i>plic&amacr;re</i>, through French", "plex": "plaited, folded: Latin <i>plectere</i> and <i>-plex</i>"})
for _k, _v in {"multi-": "many", "du": "two", "-it": "done or made so: <i>explicit</i>, <i>implicit</i>", "em-": "in: en- before p, b and m"}.items():
    PARTS.setdefault(_k, _v)
PLEK = {
    "slug": "plek", "root": "*plek-", "gloss": "to plait", "kind": "a root family",
    "h1_s": "*plek- means &lsquo;to plait&rsquo;",
    "lead": "*plek- is a reconstructed root meaning to plait, to fold strands over each other (Watkins 2011). Latin had <i>plic&amacr;re</i>, to fold, and <i>plectere</i>, to plait. "
            "English spells the first as <b>plic</b>, <b>ply</b> and <b>ploy</b>, and the second as <b>plex</b>. "
            "A thing that is <i>complicated</i> is folded together, and a thing that is <i>explicit</i> is folded out for all to see.",
    "watkins": "plek-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>plek-</i>.",
    "drawn": ("complicate", "complicate, marked: com + plic + ate"),
    "sources": [WSRC("plek-"),
                ("Merriam-Webster, <i>ply</i>: Latin <i>plicare</i>, to fold, bend, with a stem related to <i>plectere</i>, to plait", "https://www.merriam-webster.com/dictionary/ply"),
                ("Merriam-Webster, <i>reply</i>: Middle English <i>replien</i>, to fold back, to answer, from Latin <i>replic&amacr;re</i>", "https://www.merriam-webster.com/dictionary/reply"),
                ("Merriam-Webster, <i>imply</i>: Middle English <i>implien</i>, to enfold, matched to Medieval Latin <i>implic&amacr;re</i>", "https://www.merriam-webster.com/dictionary/imply"),
                ("Merriam-Webster, <i>multiply</i>: Latin <i>multiplicare</i>, from <i>multiplex</i>, multiple", "https://www.merriam-webster.com/dictionary/multiply"),
                ("Merriam-Webster, <i>deploy</i>", "https://www.merriam-webster.com/dictionary/deploy"),
                ("Merriam-Webster, <i>display</i>", "https://www.merriam-webster.com/dictionary/display"),
                ("Merriam-Webster, <i>accomplice</i>", "https://www.merriam-webster.com/dictionary/accomplice")],
    "roads": [("Latin <i>plic&amacr;re</i>", "to fold", [("plic", "plic"), ("ply", "ply"), ("ploy", "ploy")]),
              ("Latin <i>plectere</i>, <i>-plex</i>", "to plait; -fold", [("plex", "plex")])],
    "clusters": [
        {"key": "plic", "label": "plic", "spells": ["plic"], "head": "fold",
         "road": "Latin <i>plic&amacr;re</i>, to fold (Watkins 2011)",
         "note": "Plic is the spelling that came straight from Latin. Before a, the c is said as in <i>cat</i>: complicate, application. Before i, it is said as in <i>city</i>: explicit, implicit. "
                 "Each ply word has a plic word beside it: apply and application, imply and implication, multiply and multiplication, reply and replicate. "
                 "Watkins lists <i>duplicate</i> under the root for two. <i>Simplicity</i> is on the page for <a href=\"sem.html\">*sem-</a>, one.",
         "groups": [[("complicate", ["com-", "plic", "-ate"], "make hard to follow: fold together"),
                     ("complicated", ["com-", "plic", "-at(e)", "-ed"], "hard to follow, with many parts"),
                     ("complication", ["com-", "plic", "-at(e)", "-ion"], "a thing that makes a matter harder")],
                    [("explicit", ["ex-", "plic", "-it"], "said in full and clearly: folded out"),
                     ("implicit", ["im-", "plic", "-it"], "meant but not said: folded in"),
                     ("implication", ["im-", "plic", "-at(e)", "-ion"], "a thing that is meant but not said")],
                    [("application", ["ap-", "plic", "-at(e)", "-ion"], "a form that asks for something; a putting to use"),
                     ("applicant", ["ap-", "plic", "-ant"], "a person who applies"),
                     ("multiplication", ["multi-", "plic", "-at(e)", "-ion"], "the adding of a number to itself many times"),
                     ("replicate", ["re-", "plic", "-ate"], "do or make again in the same way"),
                     ("duplicate", ["du", "plic", "-ate"], "make a second copy: fold in two")]]},
        {"key": "ply", "label": "ply", "spells": ["ply"], "head": "fold",
         "road": "Latin <i>plic&amacr;re</i>, through French (Merriam-Webster, <i>ply</i>)",
         "note": "In French the c of <i>plic&amacr;re</i> was lost, and English spells what is left as ply. <i>Reply</i> first meant to fold back (Merriam-Webster). "
                 "<i>Plywood</i> is wood in folds, or layers."
                 " Merriam-Webster says <i>imply</i> was probably adapted from an Anglo-French verb to match Medieval Latin <i>implic&amacr;re</i>.",
         "groups": [[("ply", ["ply"], "a layer or fold, as in two-ply"), ("apply", ["ap-", "ply"], "put on; put to use; ask for"),
                     ("reply", ["re-", "ply"], "answer"), ("imply", ["im-", "ply"], "mean without saying"),
                     ("multiply", ["multi-", "ply"], "add a number to itself many times; grow in number")]]},
        {"key": "ploy", "label": "ploy", "spells": ["ploy"], "head": "fold",
         "road": "Latin <i>plic&amacr;re</i>, through French (Watkins 2011 lists <i>employ</i> and <i>deploy</i>)",
         "note": "Ploy is a second French spelling of the same Latin verb. To <i>deploy</i> is to unfold, to spread out."
                 " Merriam-Webster traces <i>deploy</i> to the same Old French verb as <i>display</i>, and it says only probably for that verb&rsquo;s link to folding.",
         "groups": [[("employ", ["em-", "ploy"], "give work to; use"), ("employer", ["em-", "ploy", "-er"], "a person or company that gives work"),
                     ("employment", ["em-", "ploy", "-ment"], "paid work"), ("deploy", ["de-", "ploy"], "spread out, ready for use")]]},
        {"key": "plex", "label": "plex", "spells": ["plex"], "head": "plaited; -fold",
         "road": "Latin <i>plectere</i>, to plait, and <i>-plex</i>, -fold (Watkins 2011)",
         "note": "A <i>complex</i> thing is plaited together. A <i>duplex</i> is twofold: a house for two homes.",
         "groups": [[("complex", ["com-", "plex"], "made of many parts that connect"), ("complexity", ["com-", "plex", "-ity"], "the state of being complex"),
                     ("perplex", ["per-", "plex"], "puzzle, mix up"), ("duplex", ["du", "plex"], "a house built as two homes")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins lists these under the root",
         "note": "These have no word sum and no marks here. <i>Display</i> is the same Latin verb again: to unfold. Its last part is spelled like the word <i>play</i>, which is not in this family."
                 " Merriam-Webster is less sure of the route for <i>display</i>. It says the French verb was probably made from des- and <i>pleier</i>, to fold, and that older books trace it to Latin <i>displic&amacr;re</i>."
                 " Merriam-Webster gives <i>accomplice</i> as Anglo-French, from <i>complice</i>, an associate, and says the origin of the a- at its front is unclear.",
         "groups": [[("display", None, "show; a show of things", ""), ("accomplice", None, "a partner in a crime", ""), ("pliant", None, "easy to bend", ""),
                     ("plait", None, "a braid; to braid", ""), ("flax", None, "a plant whose threads are woven into linen", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["apply", "reply", "multiply", "complicated", "complex"],
    "s_lead": "These words come from an old root that means <i>fold</i> or <i>braid</i>.",
    "s_pair": [("reply", "Fold back: answer."), ("complicated", "Folded together: hard to follow.")],
    "s_paras": ["<b>re + ply</b>: fold back, answer.", "<b>multi + ply</b>: many folds.", "<b>com + plic + at + ed</b>: folded together.", "<b>com + plex</b>: braided together."],
    "uc": "made 17 December 2026 from Watkins, <i>plek-</i>, in the 2011 and 1985 editions, and Merriam-Webster.",
    "label": "Root family: *plek-", "desc": "A family of folding: the root *plek-, to plait, and apply, reply, imply, multiply, complicate, explicit, application, employ, deploy, complex and perplex.",
    "extra": [],
}
ROOTS = ROOTS + [PLEK]


# *leubh-, to care, desire; love. Watkins 2011, leubh-: I (Old English leof, dear: lief, livelong), II.1 (Germanic
# *laubo: leave, permission, from Old English leaf; furlough; belief, from Old English geleafa), II.2 (believe, from
# Old English gelefan, belefan, "to hold dear", with be-, about), III (love, from Old English lufu; quodlibet;
# libido). Made 17 December 2026 (Dante: "family believe"). Libido is left off the page: learners read it.
ROOT_PARTS.update({"lieve": "hold dear, trust: Old English <i>bel&emacr;fan</i>", "lief": "trust, faith: Old English <i>gel&emacr;afa</i>",
                   "love": "love: Old English <i>lufu</i>"})
LEUBH = {
    "slug": "leubh", "root": "*leubh-", "gloss": "to care, to love", "kind": "a root family",
    "h1_s": "*leubh- means &lsquo;to care, to love&rsquo;",
    "lead": "*leubh- is a reconstructed root meaning to care, to desire, to love (Watkins 2011). Old English had it three ways: <i>lufu</i>, love; "
            "<i>gel&emacr;afa</i>, faith; and <i>bel&emacr;fan</i>, to hold dear, to trust. Those are <b>love</b>, <b>belief</b> and <b>believe</b>. "
            "To believe a person was first to hold that person dear.",
    "watkins": "leubh-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>leubh-</i>.",
    "drawn": ("believe", "believe, marked: be + lieve"),
    "sources": [WSRC("leubh-"),
                ("Merriam-Webster, <i>belief</i>", "https://www.merriam-webster.com/dictionary/belief")],
    "roads": [("Old English <i>bel&emacr;fan</i>, <i>gel&emacr;afa</i>", "to hold dear, to trust; faith", [("lieve", "lieve, lief")]),
              ("Old English <i>lufu</i>", "love", [("love", "love")])],
    "clusters": [
        {"key": "lieve", "label": "lieve, lief", "spells": ["lieve", "lief"], "head": "hold dear, trust",
         "road": "Old English <i>bel&emacr;fan</i>, to believe, and <i>gel&emacr;afa</i>, belief (Watkins 2011)",
         "note": "The doing word ends in v-e and the naming word ends in f: believe, belief. The same switch is in <i>prove</i> and <i>proof</i>, <i>grieve</i> and <i>grief</i>. "
                 "The letters i-e spell the name of e, as in <i>field</i>. English words don&rsquo;t end in v, so <i>believe</i> has an e after it. "
                 "Before a vowel suffix that e drops: believ(e) + ed, believ(e) + er, believ(e) + able. Watkins gives the be- of <i>believe</i> as &lsquo;about&rsquo;."
                 " Merriam-Webster says <i>belief</i> is probably an alteration of Old English <i>gel&emacr;afa</i>.",
         "groups": [[("believe", ["be-", "lieve"], "think that something is true; trust", "lieve"),
                     ("believes", ["be-", "lieve", "-s"], "thinks that something is true", "lieve"),
                     ("believed", ["be-", "liev(e)", "-ed"], "thought that something was true", "liev"),
                     ("believing", ["be-", "liev(e)", "-ing"], "thinking that something is true", "liev"),
                     ("believer", ["be-", "liev(e)", "-er"], "a person who believes", "liev")],
                    [("believable", ["be-", "liev(e)", "-able"], "easy to believe", "liev"),
                     ("unbelievable", ["un-", "be-", "liev(e)", "-able"], "too strange or too good to believe", "liev")],
                    [("belief", ["be-", "lief"], "a thing that a person holds to be true", "lief"),
                     ("beliefs", ["be-", "lief", "-s"], "more than one belief", "lief"),
                     ("disbelief", ["dis-", "be-", "lief"], "the feeling that a thing can&rsquo;t be true", "lief")]]},
        {"key": "love", "label": "love", "spells": ["love", "lov"], "head": "love",
         "road": "Old English <i>lufu</i>, love (Watkins 2011)",
         "note": "In <i>love</i> the o spells the sound of u in <i>cup</i>, as it does in <i>glove</i> and <i>above</i>. The e is there because English words don&rsquo;t end in v. "
                 "It drops before a vowel suffix: lov(e) + ed, lov(e) + ing. It stays before -ly, which starts with a consonant.",
         "groups": [[("love", ["love"], "care for very much; that feeling", "love"), ("loves", ["love", "-s"], "cares for very much", "love"),
                     ("loved", ["lov(e)", "-ed"], "cared for very much", "lov"), ("loving", ["lov(e)", "-ing"], "full of love", "lov"),
                     ("lovely", ["love", "-ly"], "very nice to see or to have", "love")],
                    [("lovable", ["lov(e)", "-able"], "easy to love", "lov"), ("beloved", ["be-", "lov(e)", "-ed"], "loved very much", "lov"),
                     ("unloved", ["un-", "lov(e)", "-ed"], "not loved", "lov")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (2011) lists these under the root",
         "note": "These have no word sum and no marks here. The <i>leave</i> that means permission, as in <i>on leave</i>, is from Old English <i>l&emacr;af</i>, permission. "
                 "It is a different word from the <i>leave</i> that means to go away, which Watkins lists under another root.",
         "groups": [[("leave", None, "permission to be away, as in on leave", ""), ("furlough", None, "time away from a job or from the army", ""),
                     ("livelong", None, "whole, as in all the livelong day", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["believe", "belief", "love", "lovely"],
    "s_lead": "These words come from an old root that means <i>care</i> and <i>love</i>.",
    "s_pair": [("believe", "Hold a thing to be true."), ("love", "Care for very much.")],
    "s_paras": ["<b>be + lieve</b>: trust that it is true.", "<b>be + lief</b>: a thing you hold to be true.", "<b>love + ly</b>: very nice."],
    "uc": "made 17 December 2026 from Watkins 2011, <i>leubh-</i>.",
    "label": "Root family: *leubh-", "desc": "A family of caring: the root *leubh-, to care, to love, and believe, belief, love and lovely.",
    "extra": [],
}
ROOTS = ROOTS + [LEUBH]


# *wel-, to turn, roll. Watkins 2011, wel-2 (wel-3 in the 1985 edition, where the list was read because the scan of
# 2011 is broken): 1 (waltz, welter), 3 (willow), 4 (walk), 5 (well, a spring), 7a (wallow), 7b (Latin volvere, to
# roll: vault, voluble, volume, volute; convolve, devolve, evolve, involve, revolve), 7d (valve), 9 (vale, valley), 11
# (helix). Made 17 December 2026 (Dante: "evolution family from its pie"). Merriam-Webster was read that day for
# evolve, revolution, volume and revolt.
ROOT_PARTS.update({"volve": "roll, turn: Latin <i>volvere</i>", "volute": "rolled: Latin <i>vol&umacr;tus</i>, from <i>volvere</i>"})
WEL = {
    "slug": "wel", "root": "*wel-", "gloss": "to turn, to roll", "kind": "a root family",
    "h1_s": "*wel- means &lsquo;to turn, to roll&rsquo;",
    "lead": "*wel- is a reconstructed root meaning to turn, to roll (Watkins 2011). Latin had <i>volvere</i>, to roll, and English has it as <b>volve</b> and <b>volut</b>. "
            "To <i>evolve</i> was to roll out, as a scroll is unrolled (Merriam-Webster). A <i>revolution</i> was a rolling back round to the start: the path of a planet, before it was a change of rulers (Merriam-Webster).",
    "watkins": "wel-2",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>wel-</i><sup>2</sup>.",
    "drawn": ("evolution", "evolution, marked: e + volut + ion"),
    "sources": [WSRC("wel-2"),
                ("Merriam-Webster, <i>evolve</i>: Latin <i>&emacr;volvere</i>, to roll out, unwind, from <i>&emacr;-</i> and <i>volvere</i>, to roll", "https://www.merriam-webster.com/dictionary/evolve"),
                ("Merriam-Webster, <i>revolution</i>: from Latin <i>revolvere</i>, to roll back to a starting point, to travel in a circle", "https://www.merriam-webster.com/dictionary/revolution"),
                ("Merriam-Webster, <i>volume</i>: Latin <i>volumen</i>, a roll, a scroll, from <i>volvere</i>, to roll", "https://www.merriam-webster.com/dictionary/volume"),
                ("Merriam-Webster, <i>revolt</i>: Italian <i>revoltare</i>, to turn over, going back to Latin <i>volvere</i>", "https://www.merriam-webster.com/dictionary/revolt"),
                ("Merriam-Webster, <i>walk</i>", "https://www.merriam-webster.com/dictionary/walk"),
                ("Merriam-Webster, <i>valve</i>", "https://www.merriam-webster.com/dictionary/valve"),
                ("Merriam-Webster, <i>well</i>", "https://www.merriam-webster.com/dictionary/well")],
    "roads": [("Latin <i>volvere</i>", "to roll", [("volve", "volve")]), ("Latin <i>vol&umacr;tus</i>", "rolled", [("volute", "volut")])],
    "clusters": [
        {"key": "volve", "label": "volve", "spells": ["volve", "volv"], "head": "roll, turn",
         "road": "Latin <i>volvere</i>, to roll (Watkins 2011)",
         "note": "English words don&rsquo;t end in v, so volve ends in e. That e drops before a vowel suffix: evolv(e) + ed, revolv(e) + ing. It stays before -ment. "
                 "To <i>involve</i> is to roll a thing in with others. To <i>revolve</i> is to roll round again.",
         "groups": [[("evolve", ["e-", "volve"], "change slowly over a long time: roll out", "volve"), ("evolves", ["e-", "volve", "-s"], "changes slowly over a long time", "volve"),
                     ("evolved", ["e-", "volv(e)", "-ed"], "changed slowly over a long time", "volv"), ("evolving", ["e-", "volv(e)", "-ing"], "changing slowly", "volv")],
                    [("revolve", ["re-", "volve"], "turn in a circle", "volve"), ("revolves", ["re-", "volve", "-s"], "turns in a circle", "volve"),
                     ("revolving", ["re-", "volv(e)", "-ing"], "turning in a circle", "volv")],
                    [("involve", ["in-", "volve"], "have as a part; bring a person into something", "volve"),
                     ("involved", ["in-", "volv(e)", "-ed"], "taking part; having many parts", "volv"),
                     ("involvement", ["in-", "volve", "-ment"], "the fact of taking part", "volve"),
                     ("devolve", ["de-", "volve"], "pass down to someone else", "volve")]]},
        {"key": "volute", "label": "volute, volut", "spells": ["volute", "volut"], "head": "rolled",
         "road": "Latin <i>vol&umacr;tus</i>, rolled, the form of <i>volvere</i> that takes endings such as -ion",
         "note": "The verbs end in volve and their nouns are built on volut: evolve and evolution, revolve and revolution. <i>Solve</i> and <i>solution</i> change the same way. "
                 "The e of volute drops before -ion and -ed. Before -ion the t spells the first sound of <i>ship</i>.",
         "groups": [[("volute", ["volute"], "a spiral, as on a shell or the top of a column", "volute")],
                    [("evolution", ["e-", "volut(e)", "-ion"], "slow change over a long time", "volut"),
                     ("evolutionary", ["e-", "volut(e)", "-ion", "-ary"], "having to do with slow change over time", "volut")],
                    [("revolution", ["re-", "volut(e)", "-ion"], "one full turn; a sudden change of rulers or of ways", "volut"),
                     ("revolutions", ["re-", "volut(e)", "-ion", "-s"], "full turns; sudden changes of rulers", "volut"),
                     ("revolutionary", ["re-", "volut(e)", "-ion", "-ary"], "bringing a great change", "volut")],
                    [("convoluted", ["con-", "volut(e)", "-ed"], "twisted and hard to follow: rolled together", "volut"),
                     ("convolution", ["con-", "volut(e)", "-ion"], "a twist or a fold", "volut")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins lists these under the root",
         "note": "These have no word sum and no marks here. A <i>volume</i> was first a roll of writing, a scroll (Merriam-Webster). A <i>revolt</i> is a turning over (Merriam-Webster). "
                 "The Old English words came down without Latin. To <i>walk</i> was to roll about, and a <i>well</i> is water that rolls up from the ground (Watkins). <i>Helix</i> is the Greek word for a spiral."
                 " Merriam-Webster is less sure about <i>walk</i>. It calls the Germanic verb of uncertain origin, and reports the link to a root for rolling as a proposal."
                 " Merriam-Webster says Latin <i>valva</i> perhaps goes back to the base of <i>volvere</i>. For <i>well</i> it gives a Germanic verb meaning to well up, to bubble, and it reports the link to rolling as a view that some hold and that one scholar it names disputes.",
         "groups": [[("volume", None, "a book; how loud a sound is; how much space a thing fills", ""), ("revolt", None, "rise up against rulers", ""),
                     ("vault", None, "an arched roof; to leap over", ""), ("valve", None, "a part that opens and shuts a pipe", "")],
                    [("walk", None, "go on foot", ""), ("wallow", None, "roll about in mud or water", ""), ("waltz", None, "a dance that turns", ""),
                     ("well", None, "a hole dug for water", ""), ("willow", None, "a tree with twigs that bend", ""), ("helix", None, "a spiral", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["evolve", "evolution", "revolve", "revolution", "involve"],
    "s_lead": "These words come from an old root that means <i>roll</i> and <i>turn</i>.",
    "s_pair": [("revolve", "Roll round again."), ("evolve", "Roll out: change slowly.")],
    "s_paras": ["<b>re + volve</b>: turn in a circle.", "<b>e + volve</b>: roll out.", "<b>e + volut + ion</b>: slow change.", "<b>re + volut + ion</b>: one full turn."],
    "uc": "made 17 December 2026 from Watkins, <i>wel-</i>, in the 2011 and 1985 editions, and Merriam-Webster.",
    "label": "Root family: *wel-", "desc": "A family of rolling: the root *wel-, to turn, to roll, and evolve, evolution, revolve, revolution and involve.",
    "extra": [],
}
ROOTS = ROOTS + [WEL]


# *plat-, to spread. Watkins 2011, plat-: 1 (Old Norse flatr: flat; flatter), 6 (Greek platus, flat, broad: piazza,
# place, plaice, plane tree, plate, plateau, platinum, platitude, platy-, plaza). Made 17 December 2026 (Dante: "place
# family"). Merriam-Webster was read that day for place, plate and platform. Platform is also on the *merph- page.
ROOT_PARTS.update({"place": "an open space: Latin <i>platea</i>, a broad street", "plate": "a flat thing: French <i>plate</i>, flat",
                   "plat": "flat: French <i>plat</i>"})
for _k, _v in {"fire": "what burns, with flame and heat", "inter-": "between, among"}.items():
    PARTS.setdefault(_k, _v)
PLAT = {
    "slug": "plat", "root": "*plat-", "gloss": "to spread", "kind": "a root family",
    "h1_s": "*plat- means &lsquo;to spread&rsquo;",
    "lead": "*plat- is a reconstructed root meaning to spread (Watkins 2011). Greek had <i>platus</i>, flat and broad. A broad street was a <i>plateia</i>, "
            "which Latin took as <i>platea</i> and French as <b>place</b>, an open space (Merriam-Webster). A <b>plate</b> is a flat thing, and <i>flat</i> itself is the same root by way of Old Norse.",
    "watkins": "plat-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>plat-</i>.",
    "drawn": ("replace", "replace, marked: re + place"),
    "sources": [("Etymonline, <i>platinum</i>: Spanish <i>platina</i>, from <i>plata</i>, silver; the tie of <i>plata</i> to Greek <i>platys</i>, flat, is given with a perhaps", "https://www.etymonline.com/word/platinum"),
                WSRC("plat-"),
                ("Merriam-Webster, <i>place</i>: Anglo-French, an open space, from Latin <i>platea</i>, a broad street, from a Greek word for broad, flat", "https://www.merriam-webster.com/dictionary/place"),
                ("Merriam-Webster, <i>plate</i>: Anglo-French, from an adjective meaning flat, probably from the Greek word for broad, flat", "https://www.merriam-webster.com/dictionary/plate"),
                ("Merriam-Webster, <i>platform</i>: Middle French <i>plate-forme</i>, literally flat form", "https://www.merriam-webster.com/dictionary/platform"),
                ("Merriam-Webster, <i>displace</i>", "https://www.merriam-webster.com/dictionary/displace"),
                ("Merriam-Webster, <i>flat</i>", "https://www.merriam-webster.com/dictionary/flat")],
    "roads": [("Greek <i>plateia</i>, Latin <i>platea</i>", "a broad street", [("place", "place")]),
              ("French <i>plat</i>, <i>plate</i>", "flat", [("plate", "plate, plat")])],
    "clusters": [
        {"key": "place", "label": "place", "spells": ["place", "plac"], "head": "an open space",
         "road": "Latin <i>platea</i>, a broad street, through French (Merriam-Webster; Watkins 2011)",
         "note": "The e of place does two jobs. It lets the a spell its name, and it keeps the c before it spelling the first sound of <i>city</i>. "
                 "Before -ed and -ing the e drops and the suffix&rsquo;s own e or i does both jobs: plac(e) + ed, plac(e) + ing. Before -ment it stays."
                 " Merriam-Webster says <i>displace</i> is probably from Middle French <i>desplacer</i>.",
         "groups": [[("place", ["place"], "a spot, a space; to put", "place"), ("places", ["place", "-s"], "spots; puts", "place"),
                     ("placed", ["plac(e)", "-ed"], "put", "plac"), ("placing", ["plac(e)", "-ing"], "putting", "plac"),
                     ("placement", ["place", "-ment"], "the putting of a thing where it goes", "place")],
                    [("replace", ["re-", "place"], "put back; put a new one where the old one was", "place"),
                     ("replaced", ["re-", "plac(e)", "-ed"], "put a new one where the old one was", "plac"),
                     ("replacement", ["re-", "place", "-ment"], "a new one that takes the place of the old", "place"),
                     ("misplace", ["mis-", "place"], "put in the wrong spot and lose", "place"),
                     ("displace", ["dis-", "place"], "push out of its place", "place")],
                    [("fireplace", ["fire", "place"], "the place for a fire, with a chimney above", "place"),
                     ("workplace", ["work", "place"], "the place where people work", "place")]]},
        {"key": "plate", "label": "plate, plat", "spells": ["plate", "plat"], "head": "flat",
         "road": "French <i>plat</i>, <i>plate</i>, flat (Merriam-Webster; Watkins 2011)",
         "note": "A plate is a flat thing. Merriam-Webster gives <i>platform</i> as French for a flat form."
                 " Merriam-Webster traces French <i>plat</i> to a Vulgar Latin word that it says is probably from Greek <i>platys</i>, broad, flat.",
         "groups": [[("plate", ["plate"], "a flat dish; a flat sheet of metal", "plate"), ("plates", ["plate", "-s"], "more than one plate", "plate"),
                     ("platform", ["plat", "form"], "a flat form: a raised, level floor", "plat")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (2011) lists these under the root",
         "note": "These have no word sum and no marks here. <i>Flat</i> came from Old Norse. <i>Plaza</i> is the Spanish form of <i>place</i> and <i>piazza</i> the Italian. <i>Platinum</i> is from Spanish <i>platina</i>, little silver, from <i>plata</i>, silver, a word that first meant a sheet of metal (Etymonline). It is on the <a href=\"../elements.html\">table of the elements</a>."
                 " Merriam-Webster says <i>flat</i> is probably akin to Greek <i>platys</i>.",
         "groups": [[("flat", None, "level, with no bumps", ""), ("plaza", None, "an open square in a town", ""), ("piazza", None, "an open square in an Italian town", ""),
                     ("plateau", None, "high, flat land", ""), ("platinum", None, "a silver-white metal", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["place", "replace", "plate", "platform"],
    "s_lead": "These words come from an old root that means <i>spread out flat</i>.",
    "s_pair": [("place", "A spot, an open space."), ("plate", "A flat dish.")],
    "s_paras": ["<b>re + place</b>: put back.", "<b>mis + place</b>: put in the wrong spot.", "<b>plat + form</b>: a flat form."],
    "uc": "made 17 December 2026 from Watkins 2011, <i>plat-</i>, and Merriam-Webster.",
    "label": "Root family: *plat-", "desc": "A family of flat things: the root *plat-, to spread, and place, replace, misplace, plate and platform.",
    "extra": [],
}
ROOTS = ROOTS + [PLAT]


# *pera-, to produce, procure. Watkins 2011, pera-1 (the list was read in the 1985 edition): a (Latin parare, to try to
# get, prepare, equip: parade, pare, parry; apparatus, apparel, emperor, imperative, imperial, parachute, parasol,
# prepare, rampart, repair, separate, sever, several), b (Latin parere, to get, beget, give birth: parent, repertory).
# The par of compare, pair and peer is Latin par, equal, which Watkins lists under pera-2. Made 17 December 2026
# (Dante: "par family", after the note on se- named par in separate and prepare). Merriam-Webster was read that day
# for separate.
ROOT_PARTS.update({"pare": "make ready: Latin <i>par&amacr;re</i>", "parent": "one who gives birth: Latin <i>par&emacr;ns</i>, from <i>parere</i>"})
PARTS.setdefault("grand", "one step further back in a family; great")
PERA = {
    "slug": "pera", "root": "*pera-", "gloss": "to produce, to get", "kind": "a root family",
    "h1_s": "*pera- means &lsquo;to produce, to get&rsquo;",
    "lead": "*pera- is a reconstructed root meaning to produce, to procure (Watkins 2011). Latin had <i>par&amacr;re</i>, to get ready, and <i>parere</i>, to give birth. "
            "English has the first as <b>pare</b>, in <i>prepare</i> and <i>separate</i>, and the second in <b>parent</b>. "
            "To <i>prepare</i> is to make ready before. To <i>separate</i> is to make ready apart (Merriam-Webster).",
    "watkins": "pera-1",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>per&#601;-</i><sup>1</sup>.",
    "drawn": ("prepare", "prepare, marked: pre + pare"),
    "sources": [WSRC("pera-1"),
                ("Merriam-Webster, <i>separate</i>: Latin <i>separare</i>, from <i>se-</i>, apart, and <i>parare</i>, to prepare, procure", "https://www.merriam-webster.com/dictionary/separate"),
                ("Merriam-Webster, <i>parent</i>", "https://www.merriam-webster.com/dictionary/parent")],
    "roads": [("Latin <i>par&amacr;re</i>", "to get ready", [("pare", "pare, par")]), ("Latin <i>parere</i>", "to give birth", [("parent", "parent")])],
    "clusters": [
        {"key": "pare", "label": "pare, par", "spells": ["pare", "par"], "head": "make ready",
         "road": "Latin <i>par&amacr;re</i>, to try to get, to prepare (Watkins 2011)",
         "note": "The e of pare drops before a vowel suffix: prepar(e) + ed, prepar(e) + ation, se + par(e) + ate. "
                 "In <i>prepare</i> the letters a-r-e spell the sound in <i>care</i>. In <i>separate</i> and <i>preparation</i> the beat moves and the a is weak. "
                 "The par of <i>compare</i> and <i>pair</i> is not in this family. It is Latin <i>p&amacr;r</i>, equal, which Watkins lists under another root.",
         "groups": [[("prepare", ["pre-", "pare"], "make ready ahead of time", "pare"), ("prepares", ["pre-", "pare", "-s"], "makes ready", "pare"),
                     ("prepared", ["pre-", "par(e)", "-ed"], "made ready", "par"), ("preparing", ["pre-", "par(e)", "-ing"], "making ready", "par"),
                     ("preparation", ["pre-", "par(e)", "-at(e)", "-ion"], "the work of making ready", "par")],
                    [("separate", ["se-", "par(e)", "-ate"], "set apart; apart", "par"), ("separated", ["se-", "par(e)", "-at(e)", "-ed"], "set apart", "par"),
                     ("separation", ["se-", "par(e)", "-at(e)", "-ion"], "a setting apart", "par")]]},
        {"key": "parent", "label": "parent", "spells": ["parent"], "head": "one who gives birth",
         "road": "Latin <i>par&emacr;ns</i>, a parent, from <i>parere</i>, to give birth (Watkins 2011)",
         "note": "In <i>parent</i> the beat is on the first part. In <i>parental</i> it moves to the second and the first a is weak."
                 " Merriam-Webster says <i>par&emacr;ns</i> is probably from a participle of <i>parere</i>.",
         "groups": [[("parent", ["parent"], "a mother or a father", "parent"), ("parents", ["parent", "-s"], "mothers and fathers", "parent"),
                     ("parental", ["parent", "-al"], "of a parent", "parent"), ("grandparent", ["grand", "parent"], "a parent of a parent", "parent")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins lists these under the root",
         "note": "These have no word sum and no marks here. In <i>repair</i> the Latin verb is spelled p-a-i-r, like the word <i>pair</i>, which is not in this family. "
                 "A <i>parachute</i> and a <i>parasol</i> make ready against a fall and against the sun.",
         "groups": [[("repair", None, "fix; make ready again", ""), ("parade", None, "a march put on for show", ""), ("apparatus", None, "the tools made ready for a job", ""),
                     ("parachute", None, "a cloth that slows a fall", ""), ("parasol", None, "a light umbrella for the sun", ""),
                     ("emperor", None, "a ruler of many lands", ""), ("several", None, "more than two, each apart from the others", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["prepare", "separate", "parent", "repair"],
    "s_lead": "These words come from an old root that means <i>make</i> or <i>get ready</i>.",
    "s_pair": [("prepare", "Make ready before."), ("separate", "Make ready apart.")],
    "s_paras": ["<b>pre + pare</b>: make ready before.", "<b>pre + par + at + ion</b>: the work of making ready.", "<b>se + par + ate</b>: set apart."],
    "uc": "made 17 December 2026 from Watkins, <i>per&#601;-</i><sup>1</sup>, in the 2011 and 1985 editions, and Merriam-Webster.",
    "label": "Root family: *pera-", "desc": "A family of making ready: the root *pera-, to produce, and prepare, preparation, separate, separation and parent.",
    "extra": [],
}
ROOTS = ROOTS + [PERA]


# *pera-, to grant, to allot: the second of the two roots Watkins spells this way. Watkins 2011, pera-2, read on 30 December
# 2026 as a fetched account of the online appendix and not as the page itself: suffixed par-ti-, Latin pars (stem part-), a
# share, part: parcel, parcener, parse, part, particle, partisan, partita, party, bipartite, compart, impart, participate,
# repartee; "possibly" suffixed par-tion-, Latin portio, a part: portion, proportion; "perhaps" Latin par, equal: pair, par,
# peer, compare. Etymonline, *pere- (2), read the same way, adds apart, apartment, depart, department, partner and others.
# Made 30 December 2026 (Dante sent the Etymonline page for *pere- and chose "Build the part family"; the first root has its
# family above). The port of transport is Latin portare, to carry, in the family "port".
# 30 December, later: checked against Merriam-Webster at Dante's request (fetched accounts of part, depart, impart,
# compartment, partial, apart, partner, portion, proportion, pare, pair). M-W traces the part words to Latin pars and gives no
# reconstructed root ("perhaps akin to" parare). It says portio is probably from the phrase pro ratione and does not link it
# to pars, so portion and proportion lost their word sums and sit in a cluster of their own, labelled as not certain.
W_REN["pera-2"] = "per&#601;-2"
ROOT_PARTS.update({"part": "a share: Latin <i>pars</i>, stem <i>part-</i>"})
PARTS.setdefault("counter", "against; matching")
PART = {
    "slug": "part", "root": "*pera-", "gloss": "to grant, to allot", "kind": "a root family",
    "h1_s": "*pera- means &lsquo;to grant, to allot&rsquo;",
    "lead": "*pera- is a reconstructed root meaning to grant, to allot (Watkins 2011). Latin had <i>pars</i>, a share, with the stem <i>part-</i>. "
            "English has it as <b>part</b>, in <i>depart</i>, <i>impart</i> and <i>department</i>, and Merriam-Webster traces each of those words to <i>pars</i>. "
            "The step from <i>pars</i> back to the root is Watkins&rsquo;s. Merriam-Webster names no root, and says only that <i>pars</i> is perhaps akin to Latin <i>par&amacr;re</i>, to prepare. "
            "<i>Portion</i> is often put here too, but the two dictionaries do not agree about it, so it is shown below as a word whose place is not certain. "
            "This is the second of two roots spelled *pera-. The first means to produce, and it has <a href=\"pera.html\">a family of its own</a>, with <i>prepare</i> and <i>parent</i>.",
    "watkins": "pera-2",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>per&#601;-</i><sup>2</sup>.",
    "drawn": ("department", "department, marked: de + part + ment"),
    "sources": [WSRC("pera-2"),
                ("Etymonline, <i>*pere-</i> (2), to grant, allot: the list of English words from the root, with <i>depart</i>, <i>department</i>, <i>apart</i> and <i>partner</i>", "https://www.etymonline.com/word/*pere-"),
                ("Merriam-Webster, <i>part</i>: from Latin <i>part-</i>, <i>pars</i>, perhaps akin to <i>par&amacr;re</i>. The entries for <i>depart</i>, <i>impart</i>, <i>compartment</i> and <i>partial</i> give the same source", "https://www.merriam-webster.com/dictionary/part"),
                ("Merriam-Webster, <i>portion</i>: Latin <i>porti&omacr;</i>, probably from the phrase <i>pr&omacr; rati&omacr;ne</i>", "https://www.merriam-webster.com/dictionary/portion"),
                ("Merriam-Webster, <i>partner</i>: an alteration of <i>parcener</i>", "https://www.merriam-webster.com/dictionary/partner")],
    "roads": [("Latin <i>pars</i>, <i>part-</i>", "a share, a part", [("part", "part")])],
    "clusters": [
        {"key": "part", "label": "part", "spells": ["part"], "head": "a share",
         "road": "Latin <i>pars</i>, stem <i>part-</i>, a share, a part (Watkins 2011)",
         "note": "Watkins lists <i>part</i> and <i>impart</i> under the root. <i>Depart</i> and <i>department</i> are on Etymonline&rsquo;s list for it. Merriam-Webster gives <i>depart</i> as de- and <i>partir</i>, to divide, and <i>impart</i> as in- and <i>part&imacr;re</i>, to divide. "
                 "In <i>departure</i> the t and the u spell one sound, as in <i>nature</i>. In <i>partial</i> the t and the i spell the sound of sh. "
                 "The port of <i>transport</i> and <i>report</i> is not in this family. It is Latin <i>port&amacr;re</i>, to carry, which has <a href=\"port.html\">a family of its own</a>.",
         "groups": [[("part", ["part"], "a piece of a whole; to divide", "part"), ("parts", ["part", "-s"], "pieces of a whole", "part"),
                     ("parted", ["part", "-ed"], "divided; went separate ways", "part"), ("parting", ["part", "-ing"], "a going apart", "part"),
                     ("partly", ["part", "-ly"], "in part, not wholly", "part")],
                    [("depart", ["de-", "part"], "go away", "part"), ("departs", ["de-", "part", "-s"], "goes away", "part"),
                     ("departed", ["de-", "part", "-ed"], "went away", "part"), ("departure", ["de-", "part", "-ure"], "a going away", "part"),
                     ("department", ["de-", "part", "-ment"], "one part of a larger body, such as a store or a school", "part")],
                    [("impart", ["im-", "part"], "give a share of; pass on", "part"), ("compartment", ["com-", "part", "-ment"], "one of the parts a space is divided into", "part"),
                     ("counterpart", ["counter", "part"], "the part that matches another", "part"), ("partial", ["part", "-ial"], "of a part only, not whole", "part")]]},
        {"key": "portion", "label": "portion", "spells": [""], "head": "a link that is not certain",
         "road": "Latin <i>porti&omacr;</i>, a part, a share: the two dictionaries disagree about where it comes from",
         "note": "These have no word sum and no marks here, because the sources do not agree. Watkins puts <i>porti&omacr;</i> under this root with the word <i>possibly</i>. "
                 "Merriam-Webster does not link it to <i>pars</i>. It says <i>porti&omacr;</i> probably grew out of the phrase <i>pr&omacr; rati&omacr;ne</i>, in proportion, which would put it with <i>ratio</i> and <i>reason</i>, "
                 "and it treats <i>proportion</i> as the Latin phrase <i>pr&omacr; porti&omacr;ne</i> run together into one word.",
         "groups": [[("portion", None, "a share of something", ""), ("proportion", None, "the size of one part set against another, or against the whole", "")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins and Etymonline list these under the root",
         "note": "These have no word sum and no marks here. Watkins lists <i>parcel</i>, <i>particle</i>, <i>party</i> and <i>participate</i>. Etymonline adds <i>apart</i>, <i>apartment</i> and <i>partner</i>. Merriam-Webster gives <i>apart</i> as Anglo-French <i>a part</i>, to one side, and <i>partner</i> as an alteration of <i>parcener</i>, so <i>partner</i> is not part and an ending. "
                 "Watkins also puts Latin <i>p&amacr;r</i>, equal, under this root with the word <i>perhaps</i>, which would bring in <i>pair</i>, <i>compare</i> and <i>peer</i>. That link is not certain, so those words are not shown as part of this family.",
         "groups": [[("parcel", None, "a small package; a part of something larger", ""), ("particle", None, "a very small part", ""), ("party", None, "the people on one side; a gathering", ""),
                     ("participate", None, "take part", ""), ("apart", None, "to one side; in pieces", ""), ("apartment", None, "a set of rooms set apart in a building", ""),
                     ("partner", None, "one who shares in something with another", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["part", "depart", "department", "partial"],
    "s_lead": "These words come from an old root that means <i>give a share</i>.",
    "s_pair": [("depart", "Part and go away."), ("department", "One part of a bigger thing.")],
    "s_paras": ["<b>de + part</b>: go away.", "<b>de + part + ment</b>: one part of a larger body.", "<b>part + ial</b>: of a part only."],
    "uc": "made 30 December 2026 from Watkins, <i>per&#601;-</i><sup>2</sup>, and Etymonline, <i>*pere-</i> (2), and checked the same day against Merriam-Webster. All three were read as a fetched account of the page, and the page itself was not seen.",
    "label": "Root family: *pera- (part)", "desc": "A family of sharing out: the root *pera-, to grant, to allot, and part, depart, department, impart, compartment and partial.",
    "extra": [],
}
ROOTS = ROOTS + [PART]


# *ger-, to gather. Watkins 2011, ger- (ger-1 in the 1985 edition, where the list was read): 1 (cram), 2 (Latin grex,
# stem greg-, herd, flock: gregarious; aggregate, congregate, egregious, segregate), 3 (Greek agora, marketplace:
# agora, agoraphobia, allegory, category, panegyric). Made 17 December 2026: Dante asked "is greg really a morpheme?"
# and then for the family. With one word on the site it could not be tested; with five it can. Merriam-Webster was
# read that day for segregate, congregate, aggregate, gregarious and egregious.
ROOT_PARTS.update({"greg": "a herd, a flock: Latin <i>grex</i>, <i>greg-</i>"})
PARTS.setdefault("ag-", "to, toward: Latin <i>ad-</i>, its d changed to g before g")
GER = {
    "slug": "ger", "root": "*ger-", "gloss": "to gather", "kind": "a root family",
    "h1_s": "*ger- means &lsquo;to gather&rsquo;",
    "lead": "*ger- is a reconstructed root meaning to gather (Watkins 2011). Latin had <i>grex</i>, a herd or flock, with the stem <i>greg-</i>. "
            "English has no word <i>greg</i>. The part shows only inside longer words, and each is about a group. To <b>congregate</b> is to flock together. "
            "To <b>segregate</b> is to set apart from the flock (Merriam-Webster).",
    "watkins": "ger-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>ger-</i>.",
    "drawn": ("congregate", "congregate, marked: con + greg + ate"),
    "sources": [WSRC("ger-"),
                ("Merriam-Webster, <i>congregate</i>: Latin <i>congregare</i>, from <i>com-</i> and <i>greg-</i>, <i>grex</i>, flock", "https://www.merriam-webster.com/dictionary/congregate"),
                ("Merriam-Webster, <i>segregate</i>: Latin <i>segregare</i>, from <i>se-</i>, apart, and <i>greg-</i>, <i>grex</i>, herd", "https://www.merriam-webster.com/dictionary/segregate"),
                ("Merriam-Webster, <i>aggregate</i>: Latin <i>aggreg&amacr;re</i>, from <i>ad-</i>, to, and a base meaning flock, herd, group", "https://www.merriam-webster.com/dictionary/aggregate"),
                ("Merriam-Webster, <i>gregarious</i>: Latin <i>gregarius</i>, of a flock or herd, from <i>greg-</i>, <i>grex</i>", "https://www.merriam-webster.com/dictionary/gregarious"),
                ("Merriam-Webster, <i>egregious</i>: Latin <i>egregius</i>, from <i>e-</i> and <i>greg-</i>, <i>grex</i>, herd; at first it meant outstanding", "https://www.merriam-webster.com/dictionary/egregious"),
                ("Merriam-Webster, <i>allegory</i>", "https://www.merriam-webster.com/dictionary/allegory"),
                ("Merriam-Webster, <i>agora</i>", "https://www.merriam-webster.com/dictionary/agora")],
    "roads": [("Latin <i>grex</i>, <i>greg-</i>", "a herd, a flock", [("greg", "greg")])],
    "clusters": [
        {"key": "greg", "label": "greg", "spells": ["greg"], "head": "a herd, a flock",
         "road": "Latin <i>grex</i>, stem <i>greg-</i>, a herd, a flock (Watkins 2011; Merriam-Webster)",
         "note": "Greg is a bound base: it never stands alone, and English makes no new words with it. It is counted as a part because it keeps one spelling and one sense across these words. "
                 "A learner can test that. Take the prefix off each word and ask what is left and what it adds. "
                 "The sense has drifted in <i>egregious</i>. It first meant standing out from the flock, outstanding, and now means very bad (Merriam-Webster). "
                 "<i>Gregarious</i> is greg with the endings of <i>-ary</i> and <i>-ous</i> run together, so it is shown without a word sum.",
         "groups": [[("congregate", ["con-", "greg", "-ate"], "come together in a group: flock together"),
                     ("congregation", ["con-", "greg", "-at(e)", "-ion"], "a group gathered, often for worship")],
                    [("segregate", ["se-", "greg", "-ate"], "set apart from the rest of a group"),
                     ("segregated", ["se-", "greg", "-at(e)", "-ed"], "set apart from the rest"),
                     ("segregation", ["se-", "greg", "-at(e)", "-ion"], "the setting apart of one group from another"),
                     ("desegregate", ["de-", "se-", "greg", "-ate"], "end the setting apart of groups")],
                    [("aggregate", ["ag-", "greg", "-ate"], "gather into one whole; a total"),
                     ("gregarious", None, "liking to be with others: of the flock", "greg"),
                     ("egregious", ["e-", "greg", "-ious"], "very bad in a way that stands out", "greg")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins lists these under the root",
         "note": "These have no word sum and no marks here. The Greek ones come from <i>agora</i>, the marketplace, where people gathered."
                 " Merriam-Webster is doubtful here. It calls the Greek verb behind <i>agora</i> of uncertain origin, and it calls the comparisons that would join it to Latin <i>grex</i>, a flock, &lsquo;extremely tenuous&rsquo;.",
         "groups": [[("category", None, "a class or group of things", ""), ("allegory", None, "a tale whose people and events stand for other things", ""),
                     ("cram", None, "stuff a space full", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["congregate", "segregate", "aggregate"],
    "s_lead": "These words come from an old root that means <i>gather</i>. Greg means a flock.",
    "s_pair": [("congregate", "Flock together."), ("segregate", "Set apart from the flock.")],
    "s_paras": ["<b>con + greg + ate</b>: flock together.", "<b>se + greg + ate</b>: set apart from the flock.", "<b>ag + greg + ate</b>: gather into one."],
    "uc": "made 17 December 2026 from Watkins, <i>ger-</i>, in the 2011 and 1985 editions, and Merriam-Webster.",
    "label": "Root family: *ger-", "desc": "A family of gathering: the root *ger-, to gather, and congregate, segregate, aggregate, gregarious and egregious.",
    "extra": [],
}
ROOTS = ROOTS + [GER]


# Three families built 17 December 2026 after the question "is greg really a morpheme?": the bound bases clude, cede
# and cret each had one word on the site (seclude, secede, secret), so none could be tested. Dante: "let's build those".
# *kleu-, possibly hook, peg. Watkins 1985, kleu-3, II (Latin claudere, to close, "to lock with a hook, bolt": clause,
# cloister, close, closure; conclude, exclude, include, occlude, preclude, recluse, seclude). The scan of the 2011
# edition is broken at this entry, so the page cites 1985.
ROOT_PARTS.update({"clude": "close, shut: Latin <i>claudere</i>", "clus": "closed, shut: Latin <i>clausus</i>, from <i>claudere</i>",
                   "close": "shut: Latin <i>clausus</i>, through French"})
KLEU = {
    "slug": "kleu", "root": "*kleu-", "gloss": "a hook, a peg", "kind": "a root family",
    "h1_s": "*kleu- may mean &lsquo;a hook, a peg&rsquo;",
    "lead": "*kleu- is a reconstructed root that may have meant a hook or a peg (Watkins 1985). Latin had <i>claudere</i>, to close, at first to lock with a hook or bolt. "
            "English has it as <b>clude</b> and <b>clus</b> after a prefix, and as <b>close</b> by way of French. To <i>include</i> is to shut in, and to <i>exclude</i> is to shut out.",
    "watkins": "kleu-3",
    "cite": "Forms and meanings in the headings: Watkins 1985, <i>kleu-</i><sup>3</sup>.",
    "drawn": ("include", "include, marked: in + clude"),
    "sources": [("Calvert Watkins, ed., <i>The American Heritage Dictionary of Indo-European Roots</i> (Houghton Mifflin, 1985), <i>kleu-</i><sup>3</sup>. The entry was read in this edition only", "../credits.html"),
                ("Merriam-Webster, <i>seclude</i>: Latin <i>secludere</i>, from <i>se-</i>, apart, and <i>claudere</i>, to close", "https://www.merriam-webster.com/dictionary/seclude"),
                ("Merriam-Webster, <i>enclose</i>", "https://www.merriam-webster.com/dictionary/enclose")],
    "roads": [("Latin <i>claudere</i>, past form <i>clausus</i>", "to close; closed", [("clude", "clude"), ("clus", "clus"), ("close", "close")])],
    "clusters": [
        {"key": "clude", "label": "clude", "spells": ["clude", "clud"], "head": "close, shut",
         "road": "Latin <i>claudere</i>, to close, after a prefix (Watkins 1985)",
         "note": "Clude is a bound base: it never stands alone. It keeps one spelling and one sense after each prefix, so a learner can test it. The words read as shut in, shut out, shut together, shut apart and shut before. "
                 "The e drops before a vowel suffix: includ(e) + ed, includ(e) + ing.",
         "groups": [[("include", ["in-", "clude"], "have as a part: shut in", "clude"), ("includes", ["in-", "clude", "-s"], "has as a part", "clude"),
                     ("included", ["in-", "clud(e)", "-ed"], "had as a part", "clud"), ("including", ["in-", "clud(e)", "-ing"], "having as a part", "clud")],
                    [("exclude", ["ex-", "clude"], "keep out: shut out", "clude"), ("excluded", ["ex-", "clud(e)", "-ed"], "kept out", "clud"),
                     ("conclude", ["con-", "clude"], "bring to an end; decide: shut together", "clude"), ("concluded", ["con-", "clud(e)", "-ed"], "brought to an end", "clud")],
                    [("seclude", ["se-", "clude"], "keep away from others: shut apart", "clude"), ("secluded", ["se-", "clud(e)", "-ed"], "away from others and hard to reach", "clud"),
                     ("preclude", ["pre-", "clude"], "make impossible ahead of time: shut before", "clude")]]},
        {"key": "clus", "label": "clus", "spells": ["clus"], "head": "closed, shut",
         "road": "Latin <i>clausus</i>, closed, the form of <i>claudere</i> that takes -ion",
         "note": "The verbs end in clude and their nouns are built on clus: include and inclusion, exclude and exclusion, conclude and conclusion. "
                 "Before -ion the s spells the sound in the middle of <i>vision</i>.",
         "groups": [[("inclusion", ["in-", "clus", "-ion"], "the act of taking in as a part", "clus"), ("exclusion", ["ex-", "clus", "-ion"], "the act of keeping out", "clus"),
                     ("conclusion", ["con-", "clus", "-ion"], "an end; what is decided", "clus")]]},
        {"key": "close", "label": "close", "spells": ["close", "clos"], "head": "shut",
         "road": "Latin <i>clausus</i>, closed, through French (Watkins 1985)",
         "note": "Close is the same Latin verb as a free word. The e drops before -ed: clos(e) + ed."
                 " Merriam-Webster says <i>enclose</i> is probably from Anglo-French <i>enclos</i>, the past form of <i>enclore</i>.",
         "groups": [[("close", ["close"], "shut", "close"), ("closed", ["clos(e)", "-ed"], "shut", "clos"),
                     ("enclose", ["en-", "close"], "shut in on all sides", "close"), ("disclose", ["dis-", "close"], "make known: un-shut", "close")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (1985) lists these under the root",
         "note": "These have no word sum and no marks here.",
         "groups": [[("clause", None, "a part of a sentence; a part of a contract", ""), ("closet", None, "a small closed room for clothes", ""),
                     ("cloister", None, "a closed walk in a monastery", ""), ("recluse", None, "a person who lives shut away", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["include", "exclude", "conclude", "close"],
    "s_lead": "These words come from an old root for a hook. Clude means <i>shut</i>.",
    "s_pair": [("include", "Shut in."), ("exclude", "Shut out.")],
    "s_paras": ["<b>in + clude</b>: shut in.", "<b>ex + clude</b>: shut out.", "<b>con + clus + ion</b>: an end."],
    "uc": "made 17 December 2026 from Watkins 1985, <i>kleu-</i><sup>3</sup>. The 2011 edition&rsquo;s entry was not read.",
    "label": "Root family: *kleu-", "desc": "A family of closing: the root *kleu-, a hook, and include, exclude, conclude, seclude, inclusion and close.",
    "extra": [],
}
ROOTS = ROOTS + [KLEU]

# *ked-, to go, yield. Watkins 2011, ked- (the list was read in the 1985 edition): 1 (Latin cedere, to go, withdraw,
# yield: cease, cede, cession; abscess, accede, access, ancestor, antecede, concede, concession, decease, exceed,
# intercede, precede, predecessor, proceed, recede, retrocede, secede, succeed), 2 (necessary).
ROOT_PARTS.update({"cede": "go, yield: Latin <i>c&emacr;dere</i>", "ceed": "go: Latin <i>c&emacr;dere</i>, through French",
                   "cess": "gone, a going: Latin <i>cessus</i>, from <i>c&emacr;dere</i>"})
PARTS.setdefault("suc-", "under, up from under: sub- before c")
KED = {
    "slug": "ked", "root": "*ked-", "gloss": "to go, to yield", "kind": "a root family",
    "h1_s": "*ked- means &lsquo;to go, to yield&rsquo;",
    "lead": "*ked- is a reconstructed root meaning to go, to yield (Watkins 2011). Latin had <i>c&emacr;dere</i>, to go, to withdraw, to give way. "
            "English spells it three ways: <b>cede</b>, <b>ceed</b> and <b>cess</b>. To <i>recede</i> is to go back, and to <i>precede</i> is to go before.",
    "watkins": "ked-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>ked-</i>.",
    "drawn": ("recede", "recede, marked: re + cede"),
    "sources": [WSRC("ked-"),
                ("Merriam-Webster, <i>secede</i>: Latin <i>secedere</i>, from <i>se-</i>, apart, and <i>cedere</i>, to go", "https://www.merriam-webster.com/dictionary/secede"),
                ("Merriam-Webster, <i>necessary</i>", "https://www.merriam-webster.com/dictionary/necessary")],
    "roads": [("Latin <i>c&emacr;dere</i>, past form <i>cessus</i>", "to go, to yield; gone", [("cede", "cede"), ("ceed", "ceed"), ("cess", "cess")])],
    "clusters": [
        {"key": "cede", "label": "cede", "spells": ["cede"], "head": "go, yield",
         "road": "Latin <i>c&emacr;dere</i>, to go, to yield (Watkins 2011)",
         "note": "Cede is a word, to give up land or a claim. After a prefix it keeps its spelling and its sense: go back, go before, go apart, go between. "
                 "The first c is nudged by the e after it and spells the first sound of <i>city</i>.",
         "groups": [[("cede", ["cede"], "give up to another", "cede"), ("recede", ["re-", "cede"], "go back", "cede"), ("precede", ["pre-", "cede"], "go before", "cede")],
                    [("concede", ["con-", "cede"], "give way; admit", "cede"), ("secede", ["se-", "cede"], "leave a union: go apart", "cede"),
                     ("intercede", ["inter-", "cede"], "step in to help: go between", "cede")]]},
        {"key": "ceed", "label": "ceed", "spells": ["ceed"], "head": "go",
         "road": "Latin <i>c&emacr;dere</i>, through French (Watkins 2011 lists <i>proceed</i>, <i>succeed</i> and <i>exceed</i>)",
         "note": "Three words spell the base c-e-e-d: proceed, succeed and exceed. The rest spell it c-e-d-e. Both spell the same sounds, so these three are learned as a set.",
         "groups": [[("proceed", ["pro-", "ceed"], "go forward", "ceed"), ("succeed", ["suc-", "ceed"], "do well; come next: go up from under", "ceed"),
                     ("exceed", ["ex-", "ceed"], "go past a limit: go out", "ceed")]]},
        {"key": "cess", "label": "cess", "spells": ["cess"], "head": "gone; a going",
         "road": "Latin <i>cessus</i>, the form of <i>c&emacr;dere</i> that makes nouns",
         "note": "The verbs have cede or ceed and their nouns have cess: proceed and process, succeed and success, exceed and excess, recede and recess.",
         "groups": [[("access", ["ac-", "cess"], "a way in: a going to", "cess"), ("process", ["pro-", "cess"], "a set of steps: a going forward", "cess"),
                     ("success", ["suc-", "cess"], "a good result", "cess")],
                    [("excess", ["ex-", "cess"], "more than is needed: a going out", "cess"), ("recess", ["re-", "cess"], "a break; a space set back", "cess")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins lists these under the root",
         "note": "These have no word sum and no marks here. An <i>ancestor</i> is one who went before."
                 " Merriam-Webster says Latin <i>necesse</i> is probably from ne-, not, and <i>c&emacr;dere</i>, to withdraw.",
         "groups": [[("cease", None, "stop", ""), ("ancestor", None, "a person in your family who lived long ago", ""),
                     ("necessary", None, "needed", ""), ("predecessor", None, "the person who had a job before", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["recede", "proceed", "succeed", "process", "success"],
    "s_lead": "These words come from an old root that means <i>go</i>.",
    "s_pair": [("recede", "Go back."), ("proceed", "Go forward.")],
    "s_paras": ["<b>re + cede</b>: go back.", "<b>pre + cede</b>: go before.", "<b>pro + ceed</b>: go forward.", "<b>pro + cess</b>: a going forward."],
    "uc": "made 17 December 2026 from Watkins, <i>ked-</i>, in the 2011 and 1985 editions.",
    "label": "Root family: *ked-", "desc": "A family of going: the root *ked-, to go, and recede, precede, proceed, succeed, exceed, process and success.",
    "extra": [],
}
ROOTS = ROOTS + [KED]

# *krei-, to sieve, discriminate, distinguish. Watkins 2011, krei- (the list was read in the 1985 edition): 1 (riddle,
# a sieve; garble), 2 (crime; discriminate), 3 (Latin cernere, past form certus, to sift, separate, decide: certain;
# concern, decree, discern, secern, secret), 4 (Greek krinein, to separate, decide, judge: crisis, critic, criterion).
ROOT_PARTS.update({"cret": "sifted, set apart: Latin <i>cr&emacr;tus</i>, from <i>cernere</i>", "cern": "sift, tell apart: Latin <i>cernere</i>"})
KREI = {
    "slug": "krei", "root": "*krei-", "gloss": "to sieve, to tell apart", "kind": "a root family",
    "h1_s": "*krei- means &lsquo;to sieve, to tell apart&rsquo;",
    "lead": "*krei- is a reconstructed root meaning to sieve, to tell one thing from another (Watkins 2011). Latin had <i>cernere</i>, to sift, to separate, to decide. "
            "English has it as <b>cern</b> and <b>cret</b>. A <i>secret</i> is a thing sifted apart from the rest (Merriam-Webster). To <i>discern</i> is to tell things apart.",
    "watkins": "krei-",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>krei-</i>.",
    "drawn": ("secret", "secret, marked: se + cret"),
    "sources": [WSRC("krei-"),
                ("Merriam-Webster, <i>secret</i>: Latin <i>secretus</i>, from <i>secernere</i>, to separate, from <i>se-</i>, apart, and <i>cernere</i>, to sift", "https://www.merriam-webster.com/dictionary/secret"),
                ("Merriam-Webster, <i>crime</i>", "https://www.merriam-webster.com/dictionary/crime")],
    "roads": [("Latin <i>cernere</i>, past form <i>cr&emacr;tus</i>", "to sift; sifted", [("cern", "cern"), ("cret", "cret")])],
    "clusters": [
        {"key": "cret", "label": "cret", "spells": ["cret"], "head": "sifted, set apart",
         "road": "Latin <i>s&emacr;cr&emacr;tus</i>, set apart (Merriam-Webster; Watkins 2011)",
         "note": "Cret is a bound base, and on this page it is in one word and the words built on it. That is thin: a learner has little to test it against. "
                 "It is shown as a part because <i>secret</i> is se- and a form of the same verb as <i>concern</i> and <i>discern</i>. A <i>secretary</i> was first a person trusted with secrets.",
         "groups": [[("secret", ["se-", "cret"], "a thing kept from others: sifted apart", "cret"), ("secrets", ["se-", "cret", "-s"], "things kept from others", "cret"),
                     ("secretly", ["se-", "cret", "-ly"], "without others knowing", "cret"), ("secretary", ["se-", "cret", "-ary"], "a person who keeps records and letters", "cret")]]},
        {"key": "cern", "label": "cern", "spells": ["cern"], "head": "sift, tell apart",
         "road": "Latin <i>cernere</i>, to sift, to separate, to decide (Watkins 2011)",
         "note": "Cern is a bound base. To <i>concern</i> was to sift together, and so to have to do with. To <i>discern</i> is to tell apart.",
         "groups": [[("concern", ["con-", "cern"], "have to do with; a worry", "cern"), ("concerned", ["con-", "cern", "-ed"], "worried; having to do with", "cern"),
                     ("discern", ["dis-", "cern"], "see or tell apart", "cern")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins lists these under the root",
         "note": "These have no word sum and no marks here. What is <i>certain</i> has been sifted and decided. The Greek words are from <i>kr&imacr;nein</i>, to separate, to judge."
                 " Merriam-Webster says Latin <i>cr&imacr;men</i> is probably formed on a stem of <i>cernere</i>.",
         "groups": [[("certain", None, "sure", ""), ("crisis", None, "a time when things must be decided", ""), ("critic", None, "a person who judges", ""),
                     ("crime", None, "an act against the law", ""), ("riddle", None, "a large sieve", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["secret", "concern", "discern"],
    "s_lead": "These words come from an old root that means <i>sift</i>.",
    "s_pair": [("secret", "Sifted apart from the rest."), ("discern", "Tell apart.")],
    "s_paras": ["<b>se + cret</b>: set apart.", "<b>con + cern</b>: have to do with.", "<b>dis + cern</b>: tell apart."],
    "uc": "made 17 December 2026 from Watkins, <i>krei-</i>, in the 2011 and 1985 editions, and Merriam-Webster.",
    "label": "Root family: *krei-", "desc": "A family of sifting: the root *krei-, to sieve, and secret, secretary, concern and discern.",
    "extra": [],
}
ROOTS = ROOTS + [KREI]


# *rep-, to snatch. Watkins 1985, rep- (the 2011 entry was not read): Latin rapere, to seize: rapacious, rapid, rapt,
# raven, ravin, ravish; erepsin, surreptitious. One more word in his list is left off the page: learners read it.
# Made 17 December 2026 (Dante: "Build in subreption", then "build around rept"). Merriam-Webster was read that day for
# subreption, surreptitious and rapid. Corrected the same evening: Watkins 1985 does list subreption, under rep-1, to
# creep, with reptile. Merriam-Webster gives it from subripere, to take away. The page shows both and follows Merriam-Webster.
ROOT_PARTS.update({"rap": "seize: Latin <i>rapere</i>", "rapt": "seized: Latin <i>raptus</i>, from <i>rapere</i>",
                   "rept": "seized: Latin <i>-reptus</i>, the form of <i>raptus</i> after a prefix"})
REP = {
    "slug": "rep", "root": "*rep-", "gloss": "to snatch", "kind": "a root family",
    "h1_s": "*rep- means &lsquo;to snatch&rsquo;",
    "lead": "*rep- is a reconstructed root meaning to snatch (Watkins 1985). Latin had <i>rapere</i>, to seize and carry off. "
            "English has it as <b>rap</b> in <i>rapid</i>, as <b>rapt</b>, and after a prefix as <b>rept</b>. "
            "A <i>subreption</i> was at first an act of stealing: a taking away unseen (Merriam-Webster).",
    "watkins": "rep-",
    "cite": "Forms and meanings in the headings: Watkins 1985, <i>rep-</i>.",
    "drawn": ("subreption", "subreption, marked: sub + rept + ion"),
    "sources": [("Calvert Watkins, ed., <i>The American Heritage Dictionary of Indo-European Roots</i> (Houghton Mifflin, 1985), <i>rep-</i>. The entry was read in this edition only", "../credits.html"),
                ("Merriam-Webster, <i>subreption</i>: Late Latin <i>subreptio</i>, from Latin, an act of stealing, from <i>subripere</i>, <i>surripere</i>, to take away secretly", "https://www.merriam-webster.com/dictionary/subreption"),
                ("Merriam-Webster, <i>surreptitious</i>: Latin <i>surripere</i>, to snatch secretly, from <i>sub-</i> and <i>rapere</i>, to seize", "https://www.merriam-webster.com/dictionary/surreptitious"),
                ("Merriam-Webster, <i>rapid</i>: Latin <i>rapidus</i>, swiftly moving, from <i>rapere</i>, to seize and carry off", "https://www.merriam-webster.com/dictionary/rapid")],
    "roads": [("Latin <i>rapere</i>, past form <i>raptus</i>", "to seize; seized", [("rap", "rap"), ("rapt", "rapt"), ("rept", "rept")])],
    "clusters": [
        {"key": "rept", "label": "rept", "spells": ["rept"], "head": "seized",
         "road": "Latin <i>subripere</i>, <i>surripere</i>, to take away unseen, past form <i>surreptus</i> (Merriam-Webster)",
         "note": "After a prefix the a of the Latin verb changed to e, so rapt shows as rept. <i>Subreption</i> is sub + rept + ion: a seizing from under. "
                 "Today it means a deliberate misstatement, or a conclusion drawn from one (Merriam-Webster). "
                 "The sources disagree about this word. Watkins (1985) lists <i>subreption</i> with <i>reptile</i>, under the root for creeping: a creeping under. "
                 "Merriam-Webster gives it from <i>subripere</i>, to take away. It is shown here after Merriam-Webster, and it is named on the <a href=\"repc.html\">reptile page</a> too. "
                 "In <i>surreptitious</i> the same sub- is written sur before r. That word is shown without a sum, since sur- on this site is the prefix for over. "
                 "Rept is a bound base with two words here, which is thin evidence for a part.",
         "groups": [[("subreption", ["sub-", "rept", "-ion"], "a deliberate misstatement; a conclusion drawn from one", "rept"),
                     ("surreptitious", None, "done so that no one sees: snatched from under", "rept")]]},
        {"key": "rap", "label": "rap", "spells": ["rap"], "head": "seize",
         "road": "Latin <i>rapidus</i>, swiftly moving, from <i>rapere</i> (Merriam-Webster)",
         "note": "Water that is rapid seizes and carries off what is in it.",
         "groups": [[("rapid", ["rap", "-id"], "very fast", "rap"), ("rapidly", ["rap", "-id", "-ly"], "very fast", "rap"),
                     ("rapids", ["rap", "-id", "-s"], "a stretch of fast, rough water", "rap")]]},
        {"key": "rapt", "label": "rapt", "spells": ["rapt"], "head": "seized",
         "road": "Latin <i>raptus</i>, seized (Watkins 1985 lists <i>rapt</i>)",
         "note": "To be rapt is to be seized by what you see or hear. The sum rapt + ure is our reading.",
         "groups": [[("rapt", ["rapt"], "so taken up with a thing that nothing else is noticed", "rapt"),
                     ("rapture", ["rapt", "-ure"], "great joy that carries a person away", "rapt")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (1985) lists these under the root",
         "note": "These have no word sum and no marks here.",
         "groups": [[("ravish", None, "seize and carry off; fill with delight", ""), ("rapacious", None, "greedy, taking by force", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["rapid", "rapidly"],
    "s_lead": "These words come from an old root that means <i>snatch</i>.",
    "s_pair": [("rapid", "Very fast."), ("rapt", "Seized by what you see.")],
    "s_paras": ["<b>rap + id</b>: fast.", "<b>rap + id + ly</b>: in a fast way."],
    "uc": "made 17 December 2026 from Watkins 1985, <i>rep-</i>, and Merriam-Webster. The 2011 edition&rsquo;s entry was not read.",
    "label": "Root family: *rep-", "desc": "A family of seizing: the root *rep-, to snatch, and rapid, rapt, rapture, subreption and surreptitious.",
    "extra": [],
}
ROOTS = ROOTS + [REP]


# *rep-, to creep, slink. Watkins 1985, rep-1: Latin repere, to creep: repent (the botany word), reptile; subreption.
# Made 17 December 2026 (Dante: "reptile, reptilian"). Merriam-Webster was read that day for reptile. The base is the
# whole word reptile: a part rept would clash with the rept of the snatch family, which has another meaning.
ROOT_PARTS.update({"reptile": "a creeping animal: Latin <i>r&emacr;pere</i>, to creep"})
REPC = {
    "slug": "repc", "root": "*rep-", "gloss": "to creep", "kind": "a root family",
    "h1_s": "*rep- means &lsquo;to creep&rsquo;",
    "lead": "This *rep- is a reconstructed root meaning to creep, to slink (Watkins 1985). Latin had <i>r&emacr;pere</i>, to crawl, and a <b>reptile</b> is a crawling animal (Merriam-Webster). "
            "It is a different root from the *rep- that means to snatch, which gives <i>rapid</i>.",
    "watkins": "rep-1",
    "cite": "Forms and meanings in the headings: Watkins 1985, <i>rep-</i><sup>1</sup>.",
    "drawn": ("reptile", "reptile, marked"),
    "sources": [("Calvert Watkins, ed., <i>The American Heritage Dictionary of Indo-European Roots</i> (Houghton Mifflin, 1985), <i>rep-</i><sup>1</sup>. The entry was read in this edition only", "../credits.html"),
                ("Merriam-Webster, <i>reptile</i>: from Latin <i>repere</i>, to crawl", "https://www.merriam-webster.com/dictionary/reptile"),
                ("Merriam-Webster, <i>subreption</i>: from Latin <i>subripere</i>, <i>surripere</i>, to take away secretly", "https://www.merriam-webster.com/dictionary/subreption")],
    "roads": [("Latin <i>r&emacr;pere</i>", "to creep, to crawl", [("reptile", "reptile, reptil")])],
    "clusters": [
        {"key": "reptile", "label": "reptile, reptil", "spells": ["reptile", "reptil"], "head": "a creeping animal",
         "road": "Latin <i>r&emacr;pere</i>, to crawl (Merriam-Webster; Watkins 1985)",
         "note": "The e of reptile drops before -ian: reptil(e) + ian. In <i>reptile</i> the i spells its name. In <i>reptilian</i> the beat moves onto it and it is short. "
                 "Watkins lists <i>subreption</i> under this root, as a creeping under. Merriam-Webster gives that word from a different verb, to take away, so it is on the <a href=\"rep.html\">page for snatching</a>. "
                 "The letters r-e-p-t are in both words, with two meanings.",
         "groups": [[("reptile", ["reptile"], "an animal with scales that lays eggs on land, such as a snake or a lizard", "reptile"),
                     ("reptiles", ["reptile", "-s"], "snakes, lizards, turtles and their kin", "reptile"),
                     ("reptilian", ["reptil(e)", "-ian"], "of reptiles; like a reptile", "reptil")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["reptile", "reptiles", "reptilian"],
    "s_lead": "These words come from an old root that means <i>creep</i>.",
    "s_pair": [("reptile", "A creeping animal with scales."), ("reptilian", "Like a reptile.")],
    "s_paras": ["<b>reptile + s</b>: more than one reptile.", "<b>reptil + ian</b>: like a reptile."],
    "uc": "made 17 December 2026 from Watkins 1985, <i>rep-</i><sup>1</sup>, and Merriam-Webster. The 2011 edition&rsquo;s entry was not read.",
    "label": "Root family: *rep-, to creep", "desc": "A family of creeping: the root *rep-, to creep, and reptile, reptiles and reptilian.",
    "extra": [],
}
ROOTS = ROOTS + [REPC]


# *wed-, water; wet. Watkins 2011, wed-1, read 21 December 2026 in the online appendix: Germanic *watar (water), *wed-
# (wet), *wat-skan (wash), *wintruz, the wet season (winter); Greek hudor (hydrant, hydro-, hydrous, anhydrous,
# clepsydra, dropsy); Latin unda, a wave (undulate, abound, inundate, redound, redundant, surround); the water animal
# (otter, nutria, Hydra); and two words for strong drink from Old Irish and Russian, which are left off the page:
# learners read it. Made the same day (Dante, on the roots the elements need: "Let's start with those two").
ROOT_PARTS.update({"water": "water: Old English <i>w&aelig;ter</i>", "wet": "wet: Old English <i>w&#483;t</i>",
                   "wash": "to wash: Old English <i>w&aelig;scan</i>", "winter": "the wet season: Old English <i>winter</i>",
                   "hydr": "water: Greek <i>hud&omacr;r</i>", "und": "a wave: Latin <i>unda</i>"})
for _k, _v in {"fall": "to drop down", "under": "below", "land": "ground", "dish": "a plate or bowl", "mid-": "middle", "-ant": "a thing or person that does"}.items():
    PARTS.setdefault(_k, _v)
WED = {
    "slug": "wed", "root": "*wed-", "gloss": "water; wet", "kind": "a root family",
    "h1_s": "*wed- means &lsquo;water&rsquo;",
    "lead": "*wed- is a reconstructed root meaning water or wet (Watkins 2011). English kept <i>water</i>, <i>wet</i>, <i>wash</i> and <i>winter</i> from it. "
            "Greek <i>hud&omacr;r</i>, water, gives <b>hydr</b> in <i>hydrant</i> and <i>hydrogen</i>, and Latin <i>unda</i>, a wave, gives <i>abundant</i> and <i>surround</i>.",
    "watkins": "wed-1",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>wed-</i>1.",
    "drawn": ("water", "water, marked"),
    "sources": [WSRC("wed-1"),
                ("Indo-European Lexicon, Pokorny <i>au&#815;(e)-</i>, <i>au&#815;ed-</i>, to wet, to flow; water: water, wet, wash, winter, otter, hydrant, abound, surround", "https://lrc.la.utexas.edu/lex/master/0136"),
                ("Etymonline, <i>hydrogen</i>: French <i>hydrog&egrave;ne</i>, 1787, from Greek <i>hydr-</i>, water, and the root", "https://www.etymonline.com/word/hydrogen"),
                ("Etymonline, <i>hydrargyrum</i>: Greek <i>hydrargyros</i>, quicksilver, from <i>hydor</i>, water, and <i>argyros</i>, silver", "https://www.etymonline.com/word/hydrargyrum"),
                ("Merriam-Webster, <i>wash</i>", "https://www.merriam-webster.com/dictionary/wash"),
                ("Merriam-Webster, <i>winter</i>", "https://www.merriam-webster.com/dictionary/winter")],
    "roads": [("Old English <i>w&aelig;ter</i>", "water", [("water", "water")]), ("Old English <i>w&#483;t</i>", "wet", [("wet", "wet")]),
              ("Old English <i>w&aelig;scan</i>", "to wash", [("wash", "wash")]), ("Old English <i>winter</i>", "the wet season", [("winter", "winter")]),
              ("Greek <i>hud&omacr;r</i>", "water", [("hydr", "hydr")]), ("Latin <i>unda</i>", "a wave", [("und", "und")])],
    "clusters": [
        {"key": "water", "label": "water", "spells": ["water"], "head": "water",
         "road": "Old English <i>w&aelig;ter</i>, water (Watkins 2011)",
         "note": "The base keeps its spelling in every word built on it. After w, the a spells the sound it has in <i>want</i> and <i>wash</i>.",
         "groups": [[("water", ["water"], "what rain, rivers and seas are made of"), ("waters", ["water", "-s"], "gives water to; seas or lakes"),
                     ("watered", ["water", "-ed"], "gave water to"), ("watery", ["water", "-y"], "full of water; thin"),
                     ("waterfall", ["water", "fall"], "a place where a river drops over a ledge"), ("underwater", ["under", "water"], "below the top of the water")]]},
        {"key": "wet", "label": "wet", "spells": ["wet"], "head": "wet",
         "road": "Old English <i>w&#483;t</i>, wet (Watkins 2011)",
         "note": "<i>Wet</i> and <i>water</i> are the same root with two vowels.",
         "groups": [[("wet", ["wet"], "covered with water"), ("wetland", ["wet", "land"], "low ground that holds water"), ("wetlands", ["wet", "land", "-s"], "more than one wetland")]]},
        {"key": "wash", "label": "wash", "spells": ["wash"], "head": "to wash",
         "road": "Old English <i>w&aelig;scan</i>, to wash (Watkins 2011)",
         "note": "To wash was at first to put in water. After sh, the plural and the he-she-it form take -es: <i>washes</i>."
                 " Merriam-Webster says <i>wash</i> is perhaps akin to Old English <i>w&aelig;ter</i>, water, and puts it no more strongly.",
         "groups": [[("wash", ["wash"], "to clean with water"), ("washes", ["wash", "-es"], "cleans with water"), ("washed", ["wash", "-ed"], "cleaned with water"),
                     ("washing", ["wash", "-ing"], "cleaning with water"), ("washer", ["wash", "-er"], "a machine that washes"),
                     ("dishwasher", ["dish", "wash", "-er"], "a machine that washes dishes")]]},
        {"key": "winter", "label": "winter", "spells": ["winter"], "head": "the wet season",
         "road": "Old English <i>winter</i>, from a Germanic word Watkins (2011) glosses as wet season",
         "note": "Winter is the wet season by its history. The n is part of the old form and is no prefix."
                 " Merriam-Webster says only &lsquo;perhaps&rsquo; for the link between <i>winter</i> and <i>water</i>.",
         "groups": [[("winter", ["winter"], "the coldest season"), ("winters", ["winter", "-s"], "more than one winter"),
                     ("midwinter", ["mid-", "winter"], "the middle of winter"), ("wintry", None, "like winter: the e of winter is dropped", "wint")]]},
        {"key": "hydr", "label": "hydr", "spells": ["hydr"], "head": "water",
         "road": "Greek <i>hud&omacr;r</i>, water (Watkins 2011)",
         "note": "The Greek spelling: h-y-d-r, with y for the vowel. A hydrant is a street pipe for water. <i>Hydrogen</i> is the water-maker, named in French in 1787 (Etymonline), "
                 "and it is in the <a href=\"gene.html\">*gena- family</a> too, for its <i>gen</i>. The symbol for mercury, Hg, is from <i>hydrargyrum</i>, Greek for liquid silver (Etymonline). "
                 "Both are on the <a href=\"../elements.html\">table of the elements</a>. In Canada <i>hydro</i> also means electricity, since so much of it is made with falling water; that note is ours.",
         "groups": [[("hydrant", ["hydr", "-ant"], "a pipe in the street that gives water for fires", "hydr"),
                     ("hydrate", ["hydr", "-ate"], "to give water to", "hydr"), ("dehydrate", ["de-", "hydr", "-ate"], "to take the water out of", "hydr"),
                     ("hydrogen", None, "the gas that makes water when it burns", "hydr"), ("hydroelectric", None, "making electricity from falling water", "hydr")]]},
        {"key": "und", "label": "und", "spells": ["und"], "head": "a wave",
         "road": "Latin <i>unda</i>, a wave (Watkins 2011)",
         "note": "These came whole from Latin and French, so they are shown without a word sum. To abound was to overflow, wave on wave. "
                 "<i>Surround</i> looks like sur + round, and Watkins lists it here: it is from the Latin for overflow, and its <i>ound</i> is the <i>ound</i> of <i>abound</i>.",
         "groups": [[("abundant", None, "more than enough", "und"), ("redundant", None, "more than is needed", "und"), ("inundate", None, "to flood", "und"),
                     ("undulate", None, "to move in waves", "und"), ("abound", None, "to be plentiful", ""), ("surround", None, "to be all around", "")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (2011) lists these under the root",
         "note": "These have no word sum and no marks here. An otter is the water animal: its name and Greek <i>Hydra</i>, the water serpent, are the same old word.",
         "groups": [[("otter", None, "an animal that lives in and by the water", ""), ("Hydra", None, "a water serpent in Greek myth", ""), ("dropsy", None, "an old name for a swelling with water", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["water", "wet", "wash", "washer", "winter", "waterfall", "hydrant"],
    "s_lead": "These words come from an old root that means <i>water</i>.",
    "s_pair": [("water", "What rain is made of."), ("wet", "Covered with water.")],
    "s_paras": ["<b>water + fall</b>: water that falls.", "<b>wash + er</b>: a thing that washes.", "<b>hydr + ant</b>: a pipe for water."],
    "uc": "made 21 December 2026 from Watkins 2011, <i>wed-</i>1.",
    "label": "Root family: *wed-", "desc": "A family of water: the root *wed-, water, and water, wet, wash, winter, otter, hydrant, hydrogen, abundant and surround.",
    "extra": [],
}
ROOTS = ROOTS + [WED]


# *ghel-, to shine. Watkins 2011, ghel-2, read 21 December 2026 in the online appendix: colours (yellow; Greek khloros:
# chloro-, chlorite), gold (gold, gild, guilder, gulden, gowan; Polish zloto: zloty; Old Iranian zarna-, golden:
# arsenic), bile (gall; Greek khole: choler, cholera, melancholy; Latin fel: felon), and a long list of Germanic words
# in gl- for which he gives no older form (gleam, glimpse, glint, glimmer, glitter, glisten, glass, glaze, glare, gloss,
# glance, glad, glee, glow, gloaming, glide, glib). Made the same day as *wed-, for gold, arsenic and chlorine.
ROOT_PARTS.update({"gold": "gold: Old English <i>gold</i>", "yellow": "yellow: Old English <i>geolu</i>",
                   "glass": "glass: Old English <i>gl&aelig;s</i>", "chlor": "greenish yellow: Greek <i>khl&omacr;ros</i>"})
for _k, _v in {"fish": "an animal that lives in water", "-en": "made of"}.items():
    PARTS.setdefault(_k, _v)
GHEL = {
    "slug": "ghel", "root": "*ghel-", "gloss": "to shine", "kind": "a root family",
    "h1_s": "*ghel- means &lsquo;to shine&rsquo;",
    "lead": "*ghel- is a reconstructed root meaning to shine, with words for colours, bright things and gold (Watkins 2011). "
            "English kept <i>gold</i>, <i>yellow</i> and <i>glass</i> from it, and a run of words for light that begin with g-l: <i>glow</i>, <i>gleam</i>, <i>glitter</i>. "
            "Greek <i>khl&omacr;ros</i>, greenish yellow, gives <b>chlor</b> in <i>chlorine</i>.",
    "watkins": "ghel-2",
    "cite": "Forms and meanings in the headings: Watkins 2011, <i>ghel-</i>2.",
    "drawn": ("gold", "gold, marked"),
    "sources": [WSRC("ghel-2"),
                ("Indo-European Lexicon, Pokorny <i>g&#785;hel-</i>, to shine, glow; gold, yellow: gold, gild, yellow, glass, gleam, glow, glad, chlorine, arsenic", "https://lrc.la.utexas.edu/lex/master/0637"),
                ("Etymonline, <i>gold</i>: Old English <i>gold</i>, from the root, after Watkins", "https://www.etymonline.com/word/gold"),
                ("Etymonline, <i>arsenic</i>: through Greek and Syriac from a Persian word meaning gold-coloured, and the root", "https://www.etymonline.com/word/arsenic"),
                ("Merriam-Webster, <i>arsenic</i>", "https://www.merriam-webster.com/dictionary/arsenic"),
                ("Merriam-Webster, <i>choler</i>", "https://www.merriam-webster.com/dictionary/choler")],
    "roads": [("Old English <i>gold</i>", "gold", [("gold", "gold")]), ("Old English <i>geolu</i>", "yellow", [("yellow", "yellow")]),
              ("Old English <i>gl&aelig;s</i>", "glass", [("glass", "glass")]), ("Greek <i>khl&omacr;ros</i>", "greenish yellow", [("chlor", "chlor")])],
    "clusters": [
        {"key": "gold", "label": "gold", "spells": ["gold"], "head": "gold",
         "road": "Old English <i>gold</i>, from a Germanic word for gold (Watkins 2011)",
         "note": "Gold is the shining metal, and the old o in it spells its name before l-d, as in <i>old</i> and <i>cold</i>. "
                 "<i>Gild</i> is the same word with another vowel: to gild is to cover with gold. Gold is on the <a href=\"../elements.html\">table of the elements</a>.",
         "groups": [[("gold", ["gold"], "a yellow metal that shines"), ("golden", ["gold", "-en"], "made of gold; the colour of gold"),
                     ("goldfish", ["gold", "fish"], "a small orange fish"), ("gild", None, "to cover with a thin coat of gold", ""), ("gilded", None, "covered with gold", "")]]},
        {"key": "yellow", "label": "yellow", "spells": ["yellow"], "head": "yellow",
         "road": "Old English <i>geolu</i>, yellow (Watkins 2011)",
         "note": "The root&rsquo;s g became a y sound at the front of this word in English.",
         "groups": [[("yellow", ["yellow"], "the colour of the sun and of gold"), ("yellows", ["yellow", "-s"], "turns yellow; kinds of yellow"),
                     ("yellowed", ["yellow", "-ed"], "turned yellow"), ("yellowish", ["yellow", "-ish"], "somewhat yellow")]]},
        {"key": "glass", "label": "glass", "spells": ["glass"], "head": "glass",
         "road": "Old English <i>gl&aelig;s</i>, glass (Watkins 2011)",
         "note": "Glass was named for its shine. To <i>glaze</i> is to fit with glass or to give a glassy coat; it is shown without a sum.",
         "groups": [[("glass", ["glass"], "a hard, clear material"), ("glasses", ["glass", "-es"], "more than one glass; lenses worn to see better"),
                     ("glassy", ["glass", "-y"], "smooth and shining like glass"), ("glaze", None, "a shining coat; to fit with glass", ""), ("glazed", None, "given a shining coat", "")]]},
        {"key": "gl", "label": "glow, gleam, glad", "spells": [""], "head": "words for light that begin with g-l",
         "road": "Old English <i>gl&omacr;wan</i>, to glow, <i>gl&#483;m</i>, a bright light, <i>gl&aelig;d</i>, shining, joyful (Watkins 2011)",
         "note": "Watkins lists these Germanic words under the root and gives no older form for any of them. They share g-l and a sense of light. "
                 "The g-l is no part with a meaning of its own on these pages, so none of them has a word sum from it. <i>Glad</i> first meant shining.",
         "groups": [[("glow", None, "to shine with heat", ""), ("gleam", None, "a faint light", ""), ("glimmer", None, "to shine faintly", ""),
                     ("glint", None, "a flash of light", ""), ("glitter", None, "to shine with many small flashes", ""), ("glisten", None, "to shine when wet or polished", "")],
                    [("glare", None, "a harsh light; an angry look", ""), ("glance", None, "a quick look", ""), ("glimpse", None, "a short sight of a thing", ""),
                     ("gloss", None, "a shine on a surface", ""), ("glad", None, "happy", ""), ("glee", None, "great delight", "")]]},
        {"key": "chlor", "label": "chlor", "spells": ["chlor"], "head": "greenish yellow",
         "road": "Greek <i>khl&omacr;ros</i>, greenish yellow (Watkins 2011)",
         "note": "The Greek spelling, with c-h for the k sound. <i>Chlorine</i> is a greenish yellow gas, and it is on the <a href=\"../elements.html\">table of the elements</a>. "
                 "<i>Chlorophyll</i> is the green of leaves.",
         "groups": [[("chlorine", ["chlor", "-ine"], "a greenish yellow gas, used to keep pool water clean", "chlor"),
                     ("chlorophyll", None, "what makes leaves green", "chlor")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (2011) lists these under the root",
         "note": "These have no word sum and no marks here. <i>Arsenic</i> came through Greek and Syriac from a Persian word meaning gold-coloured, for a yellow mineral (Etymonline); "
                 "it is on the <a href=\"../elements.html\">table of the elements</a>. <i>Gall</i> is bile, a yellow fluid, and Greek <i>khol&emacr;</i>, bile, is in <i>melancholy</i>. "
                 "The z&#322;oty is the money of Poland, from the Polish word for gold."
                 " Merriam-Webster says the Greek word for arsenic was probably borrowed from Aramaic, which took it from a Middle Iranian word built on the word for gold."
                 " Merriam-Webster calls Greek <i>chol&eacute;ra</i> of uncertain origin, and says it was ancient medical writers who linked it with <i>chol&emacr;</i>, bile.",
         "groups": [[("arsenic", None, "a poisonous element", ""), ("gall", None, "bile, a bitter yellow fluid", ""), ("melancholy", None, "a deep sadness: black bile, in Greek", ""),
                     ("cholera", None, "a disease of the gut", ""), ("zloty", None, "the money of Poland", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["gold", "golden", "goldfish", "yellow", "glass", "glow", "glad"],
    "s_lead": "These words come from an old root that means <i>to shine</i>.",
    "s_pair": [("gold", "A metal that shines."), ("yellow", "The colour of gold.")],
    "s_paras": ["<b>gold + en</b>: made of gold.", "<b>gold + fish</b>: a fish the colour of gold.", "<b>yellow + ish</b>: a bit yellow."],
    "uc": "made 21 December 2026 from Watkins 2011, <i>ghel-</i>2.",
    "label": "Root family: *ghel-", "desc": "A family of shining: the root *ghel-, to shine, and gold, golden, yellow, glass, glow, gleam, glad, chlorine and arsenic.",
    "extra": [],
}
ROOTS = ROOTS + [GHEL]


# Six roots the elements need (Dante's ruling, 21 December 2026: "build all six today"). Each is from Watkins 2011, read
# that day in the online appendix through a fetched account of the page, not the page itself: newo-, sawel-, gwere-1,
# ak-, ker-3 and arg-. What is said of an element's name is from the table of the elements (elements.py) and its sources.
W_REN.update({"sawel-": "s&amacr;wel-", "gwere-1": "gwer&#601;-1"})
ROOT_PARTS.update({
    "new": "new: Old English <i>n&imacr;we</i>", "nov": "new: Latin <i>novus</i>",
    "sun": "the sun: Old English <i>sunne</i>", "south": "the side of the sun: Old English <i>s&umacr;th</i>", "sol": "the sun: Latin <i>s&omacr;l</i>",
    "grav": "heavy: Latin <i>gravis</i>",
    "edge": "the sharp side: Old English <i>ecg</i>", "acid": "sharp, sour: Latin <i>ac&emacr;re</i>, to be sharp", "acu": "a needle: Latin <i>acus</i>",
    "hearth": "the floor of a fireplace: Old English <i>heorth</i>", "carbon": "coal, charcoal: Latin <i>carb&omacr;</i>",
    "argue": "to make clear: Latin <i>arguere</i>"})
for _k, _v in {"-ern": "toward; of that side", "set": "to go down", "born": "brought into life", "rise": "to come up"}.items():
    PARTS.setdefault(_k, _v)
_EL = "<a href=\"../elements.html\">table of the elements</a>"

NEWO = {
    "slug": "newo", "root": "*newo-", "gloss": "new", "kind": "a root family",
    "h1_s": "*newo- means &lsquo;new&rsquo;",
    "lead": "*newo- is a reconstructed root meaning new (Watkins 2011). English kept <i>new</i> from it. Latin <i>novus</i>, new, gives <b>nov</b> in <i>novel</i> and <i>renovate</i>, "
            "and Greek <i>neos</i>, new, gives <i>neon</i>, the name of a gas that was new when it was found.",
    "watkins": "newo-", "cite": "Forms and meanings in the headings: Watkins 2011, <i>newo-</i>.",
    "drawn": ("new", "new, marked"), "sources": [WSRC("newo-")],
    "roads": [("Old English <i>n&imacr;we</i>", "new", [("new", "new")]), ("Latin <i>novus</i>", "new", [("nov", "nov")])],
    "clusters": [
        {"key": "new", "label": "new", "spells": ["new"], "head": "new",
         "road": "Old English <i>n&emacr;owe</i>, <i>n&imacr;we</i>, new (Watkins 2011)",
         "note": "The base keeps its spelling in every word built on it. The letters e-w spell one sound, as in <i>few</i> and <i>grew</i>.",
         "groups": [[("new", ["new"], "just made; not known before"), ("newer", ["new", "-er"], "more new"), ("newest", ["new", "-est"], "most new"),
                     ("newly", ["new", "-ly"], "a short time ago"), ("renew", ["re-", "new"], "to make new again"), ("renewed", ["re-", "new", "-ed"], "made new again"),
                     ("newborn", ["new", "born"], "a baby just born")]]},
        {"key": "nov", "label": "nov", "spells": ["nov"], "head": "new",
         "road": "Latin <i>novus</i>, new (Watkins 2011)",
         "note": "A novel was a new kind of tale, and a novice is new to the work. To renovate is to make new again, which is what <i>renew</i> says with the English base. "
                 "These came whole from Latin and French, so only the two with plain seams have a word sum.",
         "groups": [[("renovate", ["re-", "nov", "-ate"], "to make a building like new", "nov"), ("innovate", ["in-", "nov", "-ate"], "to bring in a new way", "nov"),
                     ("novel", None, "a long made-up tale; new and unusual", "nov"), ("novelty", None, "a new thing; newness", "nov"),
                     ("novice", None, "a person new to a thing", "nov"), ("nova", None, "a star that flares up as if new", "nov")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Greek <i>neos</i>, new (Watkins 2011)",
         "note": f"These have no word sum and no marks here. <i>Neon</i> is Greek for a new thing, and it is on the {_EL}. The front part <i>neo-</i> means new in words such as <i>neonatal</i>, of a newborn; that example is ours.",
         "groups": [[("neon", None, "a gas that glows red in signs", ""), ("neonatal", None, "of a newborn baby", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["new", "newer", "newest", "newly", "renew", "newborn"],
    "s_lead": "These words come from an old root that means <i>new</i>.",
    "s_pair": [("new", "Just made.")],
    "s_paras": ["<b>re + new</b>: to make new again.", "<b>new + est</b>: the most new.", "<b>new + born</b>: just born."],
    "uc": "made 21 December 2026 from Watkins 2011, <i>newo-</i>.",
    "label": "Root family: *newo-", "desc": "A family of the new: the root *newo-, new, and new, renew, novel, novice, renovate, innovate and neon.",
    "extra": [],
}
SAWEL = {
    "slug": "sawel", "root": "*sāwel-", "gloss": "the sun", "kind": "a root family",
    "h1_s": "*s&amacr;wel- means &lsquo;the sun&rsquo;",
    "lead": "*s&amacr;wel- is a reconstructed root meaning the sun (Watkins 2011). English kept <i>sun</i> and <i>south</i> from it. Latin <i>s&omacr;l</i>, the sun, gives <b>sol</b> in <i>solar</i>, "
            "and Greek <i>h&emacr;lios</i>, the sun, gives <i>helium</i>, a gas first detected in the light of the sun.",
    "watkins": "sawel-", "cite": "Forms and meanings in the headings: Watkins 2011, <i>s&amacr;wel-</i>.",
    "drawn": ("sun", "sun, marked"), "sources": [WSRC("sawel-"),
                ("Merriam-Webster, <i>south</i>", "https://www.merriam-webster.com/dictionary/south")],
    "roads": [("Old English <i>sunne</i>", "the sun", [("sun", "sun")]), ("Old English <i>s&umacr;th</i>", "south", [("south", "south")]), ("Latin <i>s&omacr;l</i>", "the sun", [("sol", "sol")])],
    "clusters": [
        {"key": "sun", "label": "sun", "spells": ["sun"], "head": "the sun",
         "road": "Old English <i>sunne</i>, the sun (Watkins 2011)",
         "note": "The n doubles before -y, because the u is short: <i>sunny</i>. Sunday is the day of the sun.",
         "groups": [[("sun", ["sun"], "the star that lights the day"), ("sunny", None, "bright with sun: the n doubles", "sun"),
                     ("sunlight", None, "the light of the sun: sun and light", "sun"), ("sunset", ["sun", "set"], "when the sun goes down"),
                     ("sunrise", ["sun", "rise"], "when the sun comes up"), ("Sunday", ["sun", "day"], "the day of the sun")]]},
        {"key": "south", "label": "south", "spells": ["south"], "head": "south",
         "road": "Old English <i>s&umacr;th</i>, south (Watkins 2011)",
         "note": "South is the side where the sun stands at midday, seen from the north of the world; that reading of Watkins&rsquo;s entry is ours. The vowel of <i>southern</i> is short, though the spelling stays."
                 " Merriam-Webster says <i>south</i> is probably akin to Old English <i>sunne</i>, sun.",
         "groups": [[("south", ["south"], "the direction to the right of the sunrise"), ("southern", ["south", "-ern"], "of the south")]]},
        {"key": "sol", "label": "sol", "spells": ["sol"], "head": "the sun",
         "road": "Latin <i>s&omacr;l</i>, the sun (Watkins 2011)",
         "note": "A parasol keeps off the sun. The solstice is the day the sun stands highest or lowest in the year.",
         "groups": [[("solar", ["sol", "-ar"], "of the sun", "sol"), ("parasol", None, "a light umbrella for shade", "sol"), ("solstice", None, "the longest or the shortest day", "sol")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Greek <i>h&emacr;lios</i>, the sun (Watkins 2011)",
         "note": f"These have no word sum and no marks here. The s of the root became h in Greek. <i>Helium</i> is on the {_EL}. At perihelion a planet is nearest the sun.",
         "groups": [[("helium", None, "a very light gas", ""), ("perihelion", None, "the point of an orbit nearest the sun", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["sun", "sunny", "sunlight", "sunset", "sunrise", "Sunday", "south"],
    "s_lead": "These words come from an old root that means <i>the sun</i>.",
    "s_pair": [("sun", "The star that lights the day."), ("sunny", "Bright with sun.")],
    "s_paras": ["<b>sun + light</b>: the light of the sun.", "<b>sun + set</b>: the sun goes down.", "<b>sun + day</b>: the day of the sun."],
    "uc": "made 21 December 2026 from Watkins 2011, <i>s&amacr;wel-</i>.",
    "label": "Root family: *s&amacr;wel-", "desc": "A family of the sun: the root *sawel-, the sun, and sun, sunny, Sunday, south, solar, parasol and helium.",
    "extra": [],
}
GWERE = {
    "slug": "gwere", "root": "*gʷerə-", "gloss": "heavy", "kind": "a root family",
    "h1_s": "*g&#695;er&#601;- means &lsquo;heavy&rsquo;",
    "lead": "*g&#695;er&#601;- is a reconstructed root meaning heavy (Watkins 2011). Latin <i>gravis</i>, heavy, gives <b>grav</b> in <i>gravity</i> and <i>grave</i>, and <i>grief</i> through French. "
            "Greek <i>barus</i>, heavy, gives <i>barium</i> and <i>barometer</i>. No everyday English word came down from the root on the Germanic side except <i>quern</i>, a hand mill.",
    "watkins": "gwere-1", "cite": "Forms and meanings in the headings: Watkins 2011, <i>g&#695;er&#601;-</i>1.",
    "drawn": ("grave", "grave, marked"), "sources": [WSRC("gwere-1"),
                ("Merriam-Webster, <i>isobar</i>", "https://www.merriam-webster.com/dictionary/isobar")],
    "roads": [("Latin <i>gravis</i>", "heavy", [("grav", "grav")])],
    "clusters": [
        {"key": "grav", "label": "grav", "spells": ["grav"], "head": "heavy",
         "road": "Latin <i>gravis</i>, heavy (Watkins 2011)",
         "note": "<i>Grave</i> here is the describing word, serious. The grave that is dug is another word with another history. The final e of <i>grave</i> drops before -ity. "
                 "To aggravate was to make heavier.",
         "groups": [[("grave", None, "very serious", "grav"), ("gravity", ["grav", "-ity"], "the pull that gives things weight; seriousness", "grav"),
                     ("gravitate", None, "to be pulled toward", "grav"), ("aggravate", ["ag-", "grav", "-ate"], "to make worse", "grav")]]},
        {"key": "grief", "label": "grief, grieve", "spells": [""], "head": "a heavy heart",
         "road": "Latin <i>gravis</i>, through Old French (Watkins 2011)",
         "note": "The Latin word came through French, and its sounds changed on the way: the a is now i-e and the v is f at the end of <i>grief</i>. These are shown without a word sum from the root.",
         "groups": [[("grief", None, "deep sadness", ""), ("grieve", None, "to feel deep sadness", ""), ("grieved", None, "felt deep sadness", ""), ("grievance", None, "a complaint about a wrong", "")]]},
        {"key": "bar", "label": "bar", "spells": [""], "head": "heavy; weight",
         "road": "Greek <i>barus</i>, heavy, and <i>baros</i>, weight (Watkins 2011)",
         "note": f"The root&rsquo;s first sound became b in Greek. <i>Barium</i> was named for a heavy mineral, and it is on the {_EL}. A barometer measures the weight of the air, and a baritone is a deep, heavy voice."
                 " Merriam-Webster says <i>isobar</i> was probably borrowed from Greek <i>isobar&emacr;s</i>.",
         "groups": [[("barium", None, "a soft, heavy metal", "bar"), ("barometer", None, "a tool that measures the pressure of the air", "bar"),
                     ("baritone", None, "a deep singing voice", "bar"), ("isobar", None, "a line on a weather map joining places of equal pressure", "bar")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (2011) lists these under the root",
         "note": "These have no word sum and no marks here. A guru is weighty, from Sanskrit. A quern is a hand mill with a heavy stone. <i>Brute</i> is from Latin <i>br&umacr;tus</i>, heavy, and <i>brigade</i> came through Italian from a Celtic word for strife.",
         "groups": [[("guru", None, "a teacher who is looked up to", ""), ("quern", None, "a hand mill for grain", ""), ("brute", None, "a rough, strong creature", ""), ("brigade", None, "a large group of soldiers", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["grave", "gravity", "grief", "grieve"],
    "s_lead": "These words come from an old root that means <i>heavy</i>.",
    "s_pair": [("grave", "Very serious.")],
    "s_paras": ["<b>grav + ity</b>: what gives things weight.", "Grief is a heavy feeling."],
    "uc": "made 21 December 2026 from Watkins 2011, <i>g&#695;er&#601;-</i>1.",
    "label": "Root family: *g&#695;er&#601;-", "desc": "A family of weight: the root *gwere-, heavy, and grave, gravity, grief, grieve, aggravate, barium and barometer.",
    "extra": [],
}
AK = {
    "slug": "ak", "root": "*ak-", "gloss": "sharp", "kind": "a root family",
    "h1_s": "*ak- means &lsquo;sharp&rsquo;",
    "lead": "*ak- is a reconstructed root meaning sharp (Watkins 2011). English kept <i>edge</i> from it. Latin gives <i>acid</i>, sharp to the taste, and <b>acu</b>, a needle, in <i>acute</i>. "
            "Greek <i>oxus</i>, sharp or sour, gives the <i>oxy</i> of <i>oxygen</i>.",
    "watkins": "ak-", "cite": "Forms and meanings in the headings: Watkins 2011, <i>ak-</i>.",
    "drawn": ("edge", "edge, marked"), "sources": [WSRC("ak-"),
                ("Merriam-Webster, <i>acute</i>", "https://www.merriam-webster.com/dictionary/acute"),
                ("Merriam-Webster, <i>hammer</i>", "https://www.merriam-webster.com/dictionary/hammer")],
    "roads": [("Old English <i>ecg</i>", "the sharp side", [("edge", "edge")]), ("Latin <i>ac&emacr;re</i>", "to be sharp", [("acid", "acid")]), ("Latin <i>acus</i>", "a needle", [("acu", "acu")])],
    "clusters": [
        {"key": "edge", "label": "edge", "spells": ["edge"], "head": "the sharp side",
         "road": "Old English <i>ecg</i>, the sharp side of a blade (Watkins 2011)",
         "note": "The letters d-g-e spell one sound after a short vowel, as in <i>bridge</i>. The final e drops before -ed and -ing.",
         "groups": [[("edge", ["edge"], "the sharp side of a blade; the rim of a thing"), ("edges", ["edge", "-s"], "more than one edge"),
                     ("edged", None, "having an edge; moved slowly sideways: the e drops", "edg"), ("edging", None, "a border: the e drops", "edg")]]},
        {"key": "acid", "label": "acid", "spells": ["acid"], "head": "sharp to the taste",
         "road": "Latin <i>ac&emacr;re</i>, to be sharp (Watkins 2011)",
         "note": "An acid tastes sharp. The c spells s here because it stands before i.",
         "groups": [[("acid", ["acid"], "a sour substance, such as the juice of a lemon"), ("acids", ["acid", "-s"], "more than one acid"),
                     ("acidic", ["acid", "-ic"], "like an acid"), ("acidity", ["acid", "-ity"], "how acid a thing is")]]},
        {"key": "acu", "label": "acu", "spells": ["acu"], "head": "a needle",
         "road": "Latin <i>acus</i>, a needle (Watkins 2011)",
         "note": "An acute angle is a sharp one, and an acute pain is a sharp one. These came whole from Latin, so they are shown without a word sum."
                 " Merriam-Webster derives <i>acute</i> from Latin <i>ac&umacr;tus</i>, sharpened, from <i>acuere</i>, to sharpen, and treats <i>acus</i>, a needle, as a relative that was possibly formed on its own.",
         "groups": [[("acute", None, "sharp; less than a right angle", "acu"), ("acutely", None, "sharply", "acu"), ("acupuncture", None, "treatment with fine needles", "acu"), ("acumen", None, "sharpness of mind", "acu")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (2011) lists these under the root",
         "note": f"These have no word sum and no marks here. Latin <i>&amacr;cer</i>, sharp or bitter, is in <i>acrid</i>, <i>eager</i> and the <i>egar</i> of <i>vinegar</i>. Greek <i>akros</i>, topmost, is in <i>acrobat</i>, "
                 f"and Greek <i>oxus</i>, sharp or sour, is in <i>oxygen</i>, which is on the {_EL} and in the <a href=\"gene.html\">*gen&#601;- family</a> for its <i>gen</i>. "
                 "Watkins also lists <i>hammer</i> and <i>heaven</i> here, from an old word for a stone."
                 " Merriam-Webster says only perhaps for the link between <i>hammer</i> and the Slavic word for a stone and the Greek word for a point.",
         "groups": [[("oxygen", None, "the gas we breathe, once thought to make acids", ""), ("acrid", None, "sharp and bitter to smell", ""), ("eager", None, "keen", ""),
                     ("vinegar", None, "sour wine", ""), ("acrobat", None, "a performer who walks on tiptoe, high up", ""), ("acme", None, "the highest point", ""),
                     ("hammer", None, "a tool for hitting", ""), ("heaven", None, "the sky", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["edge", "edges", "acid", "acids", "acidic"],
    "s_lead": "These words come from an old root that means <i>sharp</i>.",
    "s_pair": [("edge", "The sharp side of a blade."), ("acid", "It tastes sharp.")],
    "s_paras": ["<b>edge + s</b>: more than one edge.", "<b>acid + ic</b>: like an acid."],
    "uc": "made 21 December 2026 from Watkins 2011, <i>ak-</i>.",
    "label": "Root family: *ak-", "desc": "A family of sharp things: the root *ak-, sharp, and edge, acid, acidic, acute, eager, vinegar, acrobat and oxygen.",
    "extra": [],
}
KER = {
    "slug": "ker", "root": "*ker-", "gloss": "heat; fire", "kind": "a root family",
    "h1_s": "*ker- means &lsquo;heat&rsquo; or &lsquo;fire&rsquo;",
    "lead": "*ker- is a reconstructed root meaning heat or fire (Watkins 2011, who has several roots spelled this way; this is the third). English kept <i>hearth</i> from it. "
            "Latin <i>carb&omacr;</i>, charcoal or an ember, gives <i>carbon</i>. It is a small family.",
    "watkins": "ker-3", "cite": "Forms and meanings in the headings: Watkins 2011, <i>ker-</i>3.",
    "drawn": ("carbon", "carbon, marked"), "sources": [WSRC("ker-3")],
    "roads": [("Old English <i>heorth</i>", "a hearth", [("hearth", "hearth")]), ("Latin <i>carb&omacr;</i>", "charcoal, an ember", [("carbon", "carbon")])],
    "clusters": [
        {"key": "hearth", "label": "hearth", "spells": ["hearth"], "head": "the floor of a fireplace",
         "road": "Old English <i>heorth</i>, a hearth (Watkins 2011)",
         "note": "The letters e-a-r spell the sound of <i>ar</i> here, as in <i>heart</i>. That likeness is in the spelling only: <i>heart</i> is from another root.",
         "groups": [[("hearth", ["hearth"], "the floor of a fireplace"), ("hearths", ["hearth", "-s"], "more than one hearth")]]},
        {"key": "carbon", "label": "carbon", "spells": ["carbon"], "head": "charcoal",
         "road": "Latin <i>carb&omacr;</i>, charcoal, an ember (Watkins 2011)",
         "note": f"Carbon is what charcoal is made of, and it is on the {_EL}. The words built on it here are ours to list; Watkins names <i>carbon</i> and <i>carbuncle</i>.",
         "groups": [[("carbon", ["carbon"], "the element in coal, charcoal and diamond"), ("carbonate", ["carbon", "-ate"], "to put bubbles of gas into a drink"),
                     ("carbonated", ["carbon", "-ate", "-ed"], "made fizzy"), ("carbonic", ["carbon", "-ic"], "of carbon")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Watkins (2011) lists these under the root",
         "note": "These have no word sum and no marks here. <i>Cremate</i> is from Latin <i>crem&amacr;re</i>, to burn. Watkins gives <i>ceramic</i>, from the Greek for potter&rsquo;s clay, with a &ldquo;possibly&rdquo;.",
         "groups": [[("cremate", None, "to burn to ashes", ""), ("ceramic", None, "made of baked clay: possibly of this root", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["hearth", "carbon", "carbonated"],
    "s_lead": "These words come from an old root that means <i>heat</i> or <i>fire</i>.",
    "s_pair": [("carbon", "What charcoal is made of.")],
    "s_paras": ["A hearth is where the fire burns.", "<b>carbon + ate + ed</b>: made fizzy."],
    "uc": "made 21 December 2026 from Watkins 2011, <i>ker-</i>3.",
    "label": "Root family: *ker- (heat)", "desc": "A family of fire: the root *ker-, heat or fire, and hearth, carbon, carbonated, cremate and, possibly, ceramic.",
    "extra": [],
}
ARG = {
    "slug": "arg", "root": "*arg-", "gloss": "to shine; white; silver", "kind": "a root family",
    "h1_s": "*arg- means &lsquo;to shine&rsquo;",
    "lead": "*arg- is a reconstructed root meaning to shine, with words for white things and for silver (Watkins 2011). Latin <i>argentum</i>, silver, gives the symbol Ag, and Latin <i>arguere</i>, to make clear, gives <i>argue</i>. "
            "The English word <i>silver</i> is not in this family; its history is uncertain.",
    "watkins": "arg-", "cite": "Forms and meanings in the headings: Watkins 2011, <i>arg-</i>.",
    "drawn": ("argue", "argue, marked"), "sources": [WSRC("arg-")],
    "roads": [("Latin <i>arguere</i>", "to make clear", [("argue", "argue")])],
    "clusters": [
        {"key": "argue", "label": "argue", "spells": ["argue"], "head": "to make clear",
         "road": "Latin <i>arguere</i>, to make clear, to show (Watkins 2011)",
         "note": "To argue was to make a thing shine, to make it clear. The final e drops before -ed, -ing and -ment: <i>argument</i> has no e after the u.",
         "groups": [[("argue", ["argue"], "to give reasons; to disagree aloud"), ("argues", ["argue", "-s"], "gives reasons"),
                     ("argued", None, "gave reasons: the e drops", "argu"), ("arguing", None, "giving reasons: the e drops", "argu"),
                     ("argument", None, "a set of reasons; a quarrel: the e drops", "argu")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Latin <i>argentum</i> and Greek <i>arguros</i>, silver (Watkins 2011)",
         "note": f"These have no word sum and no marks here. <i>Argent</i> is silver in the language of coats of arms. On the {_EL}, silver has the symbol Ag from <i>argentum</i>, "
                  "and mercury has Hg from <i>hydrargyrum</i>, water-silver, which puts it in the <a href=\"wed.html\">*wed- family</a> as well. <i>Argil</i> is a white clay.",
         "groups": [[("argent", None, "silver, on a coat of arms", ""), ("argentine", None, "silvery", ""), ("argil", None, "a white clay for pots", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["argue", "argues", "argued", "argument"],
    "s_lead": "These words come from an old root that means <i>to shine</i>.",
    "s_pair": [("argue", "To give reasons.")],
    "s_paras": ["To argue is to make a thing clear.", "An argument is a set of reasons."],
    "uc": "made 21 December 2026 from Watkins 2011, <i>arg-</i>.",
    "label": "Root family: *arg-", "desc": "A family of shining and silver: the root *arg-, to shine, and argue, argument, argent and the symbols Ag and Hg.",
    "extra": [],
}
ROOTS = ROOTS + [NEWO, SAWEL, GWERE, AK, KER, ARG]


# Flow (Dante, 22 December 2026: "Can we make flow, F-L-O-W, a word flow, family, and tree? And can we set it as the
# default view on the word flows rather than form?"). From Watkins 2011, pleu-, read that day in the online appendix
# through a fetched account of the page, not the page itself. Fluent, fluid and influence look and mean like flow, but
# Watkins files them under another root, bhleu-, so they are named on the page as not in this family.
ROOT_PARTS.update({
    "flow": "to move as water does: Old English <i>fl&omacr;wan</i>", "flood": "a great flow of water: Old English <i>fl&omacr;d</i>",
    "float": "to rest on water: Old English <i>flotian</i>", "fleet": "ships that sail together; or quick: Old English <i>fl&emacr;otan</i>, to float",
    "fly": "to move through the air: Old English <i>fl&emacr;ogan</i>", "flight": "a flying: Old English <i>flyht</i>"})
for _k, _v in {"air": "what we breathe", "work": "what is done", "chart": "a drawing that sets facts out", "light": "what lets us see", "gate": "a door in a wall or fence", "in": "inside, into"}.items():
    PARTS.setdefault(_k, _v)
PLEU = {
    "slug": "pleu", "root": "*pleu-", "gloss": "to flow", "kind": "a root family",
    "h1_s": "*pleu- means &lsquo;to flow&rsquo;",
    "lead": "*pleu- is a reconstructed root meaning to flow (Watkins 2011). Old English had four words from it that English still uses: <i>flow</i>, <i>flood</i>, <i>float</i> and <i>fleet</i>. "
            "A longer form of the root gives <i>fly</i> and <i>flight</i>, so a bird and a river move by words from one source. "
            "<i>Fluent</i>, <i>fluid</i> and <i>influence</i> are not in this family, although they look like <i>flow</i> and mean much the same: they are from Latin <i>fluere</i>, to flow, which Watkins 2011 puts under another root, <i>bhleu-</i>.",
    "watkins": "pleu-", "cite": "Forms and meanings in the headings: Watkins 2011, <i>pleu-</i>.",
    "drawn": ("flow", "flow, marked"), "sources": [WSRC("pleu-"), WSRC("bhleu-"),
                ("Merriam-Webster, <i>fly</i>", "https://www.merriam-webster.com/dictionary/fly"),
                ("Merriam-Webster, <i>fowl</i>", "https://www.merriam-webster.com/dictionary/fowl")],
    "roads": [("Old English <i>fl&omacr;wan</i>, <i>fl&omacr;d</i>, <i>flotian</i>, <i>fl&emacr;otan</i>", "to flow; a flood; to float", [("flow", "flow"), ("flood", "flood"), ("float", "float"), ("fleet", "fleet")]),
              ("Old English <i>fl&emacr;ogan</i>, <i>flyht</i>", "to fly; a flying", [("fly", "fly, flight")])],
    "clusters": [
        {"key": "flow", "label": "flow", "spells": ["flow"], "head": "to move as water does",
         "road": "Old English <i>fl&omacr;wan</i>, to flow (Watkins 2011)",
         "note": "The base keeps its spelling in every word built on it. The letters o-w spell one sound, as in <i>grow</i> and <i>snow</i>. "
                 "<i>Fluent</i>, <i>fluid</i>, <i>influence</i> and <i>flush</i> are not in this family: Watkins 2011 has them under <i>bhleu-</i>, to swell or well up, through Latin <i>fluere</i>.",
         "groups": [[("flow", ["flow"], "to move along as water does"), ("flows", ["flow", "-s"], "moves along as water does"), ("flowed", ["flow", "-ed"], "moved along as water does"),
                     ("flowing", ["flow", "-ing"], "moving along as water does")],
                    [("overflow", ["over-", "flow"], "to flow over the edge"), ("overflowing", ["over-", "flow", "-ing"], "flowing over the edge"),
                     ("inflow", ["in", "flow"], "what flows in"), ("outflow", ["out-", "flow"], "what flows out")],
                    [("airflow", ["air", "flow"], "the way air moves past a thing"), ("workflow", ["work", "flow"], "the order in which a job is done"),
                     ("flowchart", ["flow", "chart"], "a drawing of the steps in a job, joined by arrows")]]},
        {"key": "flood", "label": "flood", "spells": ["flood"], "head": "a great flow of water",
         "road": "Old English <i>fl&omacr;d</i>, a flood (Watkins 2011)",
         "note": "In <i>flood</i> the letters o-o spell the vowel of <i>cup</i>, as they do in <i>blood</i>.",
         "groups": [[("flood", ["flood"], "water that covers land that is dry at other times"), ("floods", ["flood", "-s"], "more than one flood"), ("flooded", ["flood", "-ed"], "covered with water"),
                     ("flooding", ["flood", "-ing"], "covering with water"), ("floodlight", ["flood", "light"], "a lamp that covers a wide place with light"),
                     ("floodgate", ["flood", "gate"], "a gate that holds water back")]]},
        {"key": "float", "label": "float", "spells": ["float"], "head": "to rest on water",
         "road": "Old English <i>flotian</i>, to float (Watkins 2011)",
         "note": "<i>Afloat</i> has the old prefix <i>a-</i>, on. <i>Flotsam</i> and <i>flotilla</i> are from this branch too, by way of French and Old Norse (Watkins 2011); they have no word sum here.",
         "groups": [[("float", ["float"], "to rest on water and not sink"), ("floats", ["float", "-s"], "rests on water"), ("floated", ["float", "-ed"], "rested on water"),
                     ("floating", ["float", "-ing"], "resting on water"), ("afloat", ["a-", "float"], "resting on water; not sunk")],
                    [("flotsam", None, "bits of a wrecked ship found on the water", "float"), ("flotilla", None, "a small group of ships", "float")]]},
        {"key": "fleet", "label": "fleet", "spells": ["fleet"], "head": "ships together; quick",
         "road": "Old English <i>fl&emacr;otan</i>, to float (Watkins 2011)",
         "note": "A fleet of ships is a set of things that float. <i>Fleeting</i> means passing quickly.",
         "groups": [[("fleet", ["fleet"], "a group of ships that sail together"), ("fleets", ["fleet", "-s"], "more than one fleet"), ("fleeting", ["fleet", "-ing"], "passing quickly")]]},
        {"key": "fly", "label": "fly, flight", "spells": ["fly", "flight"], "head": "to move through the air",
         "road": "Old English <i>fl&emacr;ogan</i>, to fly, and <i>flyht</i>, a flying, from a longer form of the root (Watkins 2011)",
         "note": "<i>Fly</i> and <i>flight</i> are two bases here, since neither is built from the other with a part that English still uses. "
                 "Watkins 2011 lists <i>flee</i>, <i>fledge</i> and <i>fowl</i> with them."
                 " Merriam-Webster says Old English <i>fl&emacr;ogan</i> is probably akin to <i>fl&omacr;wan</i>, to flow."
                 " Merriam-Webster says <i>fowl</i>, Old English <i>fugel</i>, is probably akin to <i>fl&emacr;ogan</i>.",
         "groups": [[("fly", ["fly"], "to move through the air"), ("flying", ["fly", "-ing"], "moving through the air")],
                    [("flight", ["flight"], "a trip through the air"), ("flights", ["flight", "-s"], "more than one flight")],
                    [("flee", None, "to run away", "fly"), ("fowl", None, "a bird, most often a farm bird", "fly")]]},
        {"key": "other", "label": "other spellings", "spells": [""], "head": "the root in other spellings",
         "road": "Latin <i>pluere</i>, to rain; Latin <i>pulm&omacr;</i> and Greek <i>pneum&omacr;n</i>, a lung, at first &lsquo;a floater&rsquo; (Watkins 2011)",
         "note": "These have no word sum and no marks here. Watkins 2011 gives the old word for a lung as &lsquo;floater&rsquo;.",
         "groups": [[("pluvial", None, "of rain", ""), ("pulmonary", None, "of the lungs", ""), ("pneumonia", None, "a sickness of the lungs", "")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "students": ["flow", "flowing", "overflow", "flood", "float", "fleet", "fly", "flight"],
    "s_lead": "These words come from an old root that means <i>to flow</i>.",
    "s_pair": [("flow", "To move as water does.")],
    "s_paras": ["<b>over + flow</b>: to flow over the edge.", "<b>flow + ing</b>: moving as water does.", "<b>flow + chart</b>: a drawing of steps and arrows."],
    "uc": "made 22 December 2026 from Watkins 2011, <i>pleu-</i>, read through a fetched account of the online appendix. I have not yet read it.",
    "label": "Root family: *pleu-", "desc": "A family of flowing: the root *pleu-, to flow, and flow, flood, float, fleet, fly and flight.",
    # the first lesson path (24 December 2026); see lesson_path.py. The sentences are ours, by hand, and unreviewed.
    "lesson": {"read": ["flow", "flood", "float", "fleet", "fly", "flight"],
               "sums": ["flowing", "overflow", "flooded", "afloat", "fleeting", "flying"],
               "build": [("flood + s", "floods"), ("float + ing", "floating"), ("flow + s", "flows")],
               "list": "family-pleu",
               "copy": ["Rivers flow to the sea.", "Corks float on water."],
               "frames": ["The ___ flows to the ___.", "A ___ can float, and a ___ cannot."],
               "check": [("flowed", "The water flowed down the hill."), ("flooding", "The creek is flooding the field."),
                         ("floated", "A leaf floated past the dock."), ("flights", "Both flights left on time.")]},
    "extra": [],
}
ROOTS = ROOTS + [PLEU]


# Penetr (Dante, 23 December 2026: "I don't want to just burry a labyrinth and make it impenetrable (let's build a word
# family for impenetrable)"). A base family. Watkins 2011 has no entry that lists penetrate (the part of the appendix
# from men- to plat- was read through a fetched account and does not have it), so the history is from Merriam-Webster
# and Etymonline, read 23 December 2026 through fetched accounts, and the page says the older root is a proposal.
ROOT_PARTS.update({"penetr": "to go into: Latin <i>penetr&amacr;re</i>, from <i>penitus</i>, deep within (Merriam-Webster)"})
PENETR = {
    "slug": "penetr", "root": "penetr", "gloss": "to go into, to get inside", "kind": "a base family",
    "h1_s": "penetr means &lsquo;to go into&rsquo;",
    "lead": "<i>Impenetrable</i> is <b>im</b> + <b>penetr</b> + <b>able</b>: not able to be gone into. The base is from Latin <i>penetr&amacr;re</i>, to put or get into, "
            "which Merriam-Webster derives from <i>penitus</i>, deep within, and links to <i>penus</i>, provisions. English has had <i>penetrate</i> since about 1530 (Merriam-Webster). "
            "<b>Penetr</b> is not a word on its own, so it always has an ending. Etymonline reports an older root meaning food, with the step from food to the inside of a house given as one scholar&rsquo;s proposal, so this page stops at the Latin.",
    "cite": "Forms and meanings in the headings: Merriam-Webster, <i>penetrate</i>, and Etymonline, <i>penetrate</i>.",
    "drawn": ("penetrate", "penetrate, marked: penetr + ate, the e reaching back over the t to the a"),
    "sources": [("Merriam-Webster, <i>penetrate</i>: Latin <i>penetratus</i>, from <i>penetrare</i>, from <i>penitus</i>, deep within; akin to <i>penus</i>, provisions; first known use about 1530", "https://www.merriam-webster.com/dictionary/Penetrate"),
                ("Etymonline: <i>penetrate</i>, with <i>penitus</i>, <i>penus</i> and the Penates", "https://www.etymonline.com/index.php?term=penetrate")],
    "roads": [("Latin <i>penetr&amacr;re</i>", "to put or get into", [("penetr", "penetr")])],
    "clusters": [
        {"key": "penetr", "label": "penetr", "spells": ["penetr"], "head": "to go into",
         "road": "Latin <i>penetr&amacr;re</i>, to put or get into (Merriam-Webster; Etymonline)",
         "note": "The base ends in two consonants, t and r, and takes -ate or -able. Before a vowel ending the e of -ate drops: penetr + at(e) + ion. "
                 "<i>Im-</i> is the Latin prefix for not, written with m before p. <i>Impenetrably</i> and <i>impenetrability</i> are built on <i>impenetrable</i>; they have no word sum here yet, because the page has not settled how -able joins -ly and -ity.",
         "groups": [[("penetrate", ["penetr", "-ate"], "to go into or through"), ("penetrates", ["penetr", "-ate", "-s"], "goes into or through"),
                     ("penetrated", ["penetr", "-at(e)", "-ed"], "went into or through"), ("penetrating", ["penetr", "-at(e)", "-ing"], "going into or through; sharp and clear, of a voice or a look")],
                    [("penetration", ["penetr", "-at(e)", "-ion"], "the act of going into or through"), ("penetrative", ["penetr", "-at(e)", "-ive"], "able to go deep")],
                    [("penetrable", ["penetr", "-able"], "able to be gone into or through"), ("impenetrable", ["im-", "penetr", "-able"], "not able to be gone into or through; not able to be understood")],
                    [("impenetrably", None, "in a way that cannot be gone into or understood", "penetr"), ("impenetrability", None, "the state of not letting anything in", "penetr")]]},
    ], "parts": PARTS, "root_parts": ROOT_PARTS,
    "extra": [],
    "students": ["penetrate", "penetrating", "penetration", "penetrable", "impenetrable"],
    "s_lead": "These words are built on <b>penetr</b>. It means to go into.",
    "s_pair": [("penetrate", "To go into or through.")],
    "s_paras": ["<b>penetr + ate</b>: to go into.", "<b>penetr + able</b>: able to be gone into.", "<b>im + penetr + able</b>: not able to be gone into."],
    "uc": "made 23 December 2026 from Merriam-Webster and Etymonline, read through fetched accounts. Watkins 2011 has no entry for it that we found. I have not yet read it.",
    "label": "Base family: penetr", "desc": "The base penetr, to go into, and its family: penetrate, penetration, penetrable and impenetrable.",
}
ROOTS = ROOTS + [PENETR]

# 30 December 2026. Every root family was checked against Merriam-Webster (briefs/06, research/mw-check-part1 to part11).
# Dante ruled "All four" on the first pass and "Yes, let's make those changes" on the second; negligible was left alone at
# his word ("My impulse is to leave that one alone"). The lead opened each entry that day and read it as a fetched account
# of a stored copy. The notes, roads and sources now sit in each family's clusters and sources.

# 21 December 2026 (Dante: "*akw-&amacr;- water ... there are things like this throughout the site"): a family's label
# is used in search results, breadcrumbs and card pages, some of which write it as plain text. So the label holds the
# letters themselves (ā, ē), where it used to hold their HTML names.
import html as _html_for_labels
for _R in ROOTS: _R["label"] = _html_for_labels.unescape(_R["label"])

# 22 December 2026 (Dante: "minimizing the pi rootness of them and maximizing the what do they mean ... highlight that
# as kind of the organizing piece"; ruled: meaning, then spellings, the root lower down and cited). Each family gets
# a name (its meaning), a line of spellings, a title ("Gather: leg, lect, lig") and a label for search results and
# card pages. The names are in why_roots.NAMES.
import why_roots as _why_roots
assert set(_why_roots.NAMES) == {r["slug"] for r in ROOTS}, ("family names", set(_why_roots.NAMES) ^ {r["slug"] for r in ROOTS})
for _R in ROOTS:
    _R["name"], _R["spell_line"] = _why_roots.NAMES[_R["slug"]]
    _R["title"] = f'{_R["name"]}: {_R["spell_line"]}'
    _R["label"] = f'Word family: {_R["name"]} ({_R["spell_line"]})'
