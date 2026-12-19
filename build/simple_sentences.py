"""Simple sentences that grow like a crystal (18 December 2026, Dante): "I'm imagining a growing crystal where verb
types are different seeds. Mono syllabic CV, VC, and CVC words at the core. then prepositional frames before and after
the core. Growing the verb, Adjectives, etc to the limits of vc, vc, cvc words then cvcc words including ablauts. It
doesn't have to be perfect but it expands out with lots of examples of each type so readers get practice at each layer
of crystallization." And then: "Verb types, transitive, intransitive, ditransitive but yes actor plus action, actor
plus acted on. And we don't need to split hairs. She ran and she ran the team are both good."

Two things grow. The WORDS grow in layers: layer 1 is CV, VC and CVC words, layer 2 lets in words with two consonants
together (CVCC, CCVC), layer 3 adds word parts to both. The SENTENCE grows in shapes, the same six at every layer:
kernel, a phrase after, a phrase before, a describing word, a helper on the verb, two of these at once.

A seed is one verb in one frame: a doer only (ran), a doer and a thing (got the cup), or a doer, a receiver and a thing
(got the kid a cup). The same verb can be two seeds. Each seed lists the words that may fill each slot, chosen by hand
so that every swap makes sense and keeps to the giggle rule (nothing in or on a person or an animal). The build fills
only those slots, and check() holds layers 1 and 2 to their word shapes.

This first pass is ours and Dante has not read the sentences yet.
"""
import re

TYPES = {"i": ("Doer and action", "a doer and what it does"),
         "t": ("Doer, action and thing", "a doer, what it does, and the thing it is done to"),
         "d": ("Doer, action, receiver and thing", "a doer, what it does, who gets it, and the thing")}
LAYERS = [(1, "Short words", "Every word is two or three letters: a vowel with a consonant before it, after it, or both. A verb may add -s."),
          (2, "Two consonants together", "Words may now start or end with two consonants: frog, pond, held, swam."),
          (3, "Word parts", "The same seeds with endings: more than one doer, -ing with is, -ed, and -er on the describing word.")]
SHAPES = [("kernel", "The kernel"), ("after", "A phrase after"), ("before", "A phrase before"), ("adj", "A describing word"),
          ("help", "A helper on the verb"), ("two", "Two at once")]
PARTS = [("plural", "More than one doer"), ("ing", "-ing with is and are"), ("ed", "-ed for time gone by"), ("er", "-er on the describing word")]
ER = {"big": "bigger", "new": "newer", "sad": "sadder", "hot": "hotter", "fast": "faster", "glad": None, "soft": "softer",
      "flat": "flatter", "last": None, "best": None, "tan": None}


def S(layer, kind, forms, base, actors, after, before, adjs, objs=(), recips=(), ing=None, ed=None):
    return {"layer": layer, "kind": kind, "forms": forms, "base": base, "actors": actors, "after": after, "before": before, "adjs": adjs,
            "objs": list(objs), "recips": list(recips), "ing": ing, "ed": ed, "name": (forms[0] if forms else base)}


SEEDS = [
    # layer 1: CV, VC and CVC words
    S(1, "i", ["ran", "runs"], "run", ["The dog", "The cat", "The man"], ["in the mud", "in the sun", "to the van"], ["at six", "at ten"], ["big", "sad", "new"], ing="running"),
    S(1, "i", ["sat", "sits"], "sit", ["The hen", "The kid", "The pup"], ["on the mat", "on the rug", "in the sun"], ["at six", "at ten"], ["big", "sad", "new"], ing="sitting"),
    S(1, "i", ["hid"], None, ["The cat", "The kid", "The bug"], ["in the hut", "in the den", "in the van"], ["at six", "at ten"], ["big", "sad", "new"]),
    S(1, "i", ["hops"], "hop", ["The bug", "The kid", "The hen"], ["on the mat", "on the rug", "to the pen"], ["at six", "at ten"], ["big", "sad", "new"], ing="hopping", ed="hopped"),
    S(1, "i", ["naps"], "nap", ["The cat", "The pup", "The man"], ["on the mat", "on the rug", "in the sun"], ["at six", "at ten"], ["big", "sad", "new"], ing="napping", ed="napped"),
    S(1, "i", ["dug", "digs"], "dig", ["The dog", "The pig", "The kid"], ["in the mud", "in the pit", "in the sun"], ["at six", "at ten"], ["big", "sad", "new"], ing="digging"),
    S(1, "t", ["got", "gets"], "get", ["Dad", "Mom", "The kid"], ["on the bus", "in the van", "at the hut"], ["at six", "at ten"], ["big", "sad"], objs=["the cup", "a pen", "the map", "a hat"], ing="getting"),
    S(1, "t", ["cut", "cuts"], "cut", ["The man", "Dad", "The kid"], ["in the hut", "in the van", "on the bus"], ["at six", "at ten"], ["big", "sad"], objs=["the ham", "the net", "a tag", "the mat"], ing="cutting"),
    S(1, "t", ["had", "has"], None, ["The man", "The kid", "Mom"], ["in the van", "in the hut", "on the bus"], ["at six", "at ten"], ["big", "sad"], objs=["a map", "a hat", "a dog", "a cup"]),
    S(1, "t", ["fed"], None, ["Dad", "The kid", "The man"], ["in the pen", "in the hut", "in the sun"], ["at six", "at ten"], ["big", "sad"], objs=["the hen", "the pig", "the cat", "the pup"]),
    S(1, "t", ["dug", "digs"], "dig", ["The dog", "The man", "The kid"], ["in the mud", "in the sun"], ["at six", "at ten"], ["big", "sad", "new"], objs=["a pit", "a den"], ing="digging"),
    S(1, "d", ["got", "gets"], "get", ["Dad", "Mom", "The man"], ["on the bus", "in the van", "at the hut"], ["at six", "at ten"], ["big", "sad"], objs=["a cup", "a pen", "a hat", "a map"], recips=["the kid", "the pup", "Mom"], ing="getting"),
    # layer 2: two consonants together, with the verbs that change their vowel
    S(2, "i", ["swam", "swims"], "swim", ["The frog", "The duck", "The crab"], ["in the pond", "past the raft", "to the dock"], ["at dusk", "at camp"], ["fast", "glad", "last"], ing="swimming"),
    S(2, "i", ["sang", "sings"], "sing", ["The band", "The class", "The kid"], ["at camp", "in the tent", "on the bus"], ["at dusk", "at ten"], ["glad", "best", "last"], ing="singing"),
    S(2, "i", ["sank", "sinks"], "sink", ["The raft", "The sled", "The lamp"], ["in the pond", "in the sand", "at the dock"], ["at dusk", "at camp"], ["flat", "last", "best"], ing="sinking"),
    S(2, "i", ["jumps"], "jump", ["The frog", "The kid", "The dog"], ["in the pond", "on the sand", "past the tent"], ["at dusk", "at camp"], ["fast", "glad", "last"], ing="jumping", ed="jumped"),
    S(2, "i", ["slept"], None, ["The frog", "The duck", "The kid"], ["in the tent", "on the sand", "at camp"], ["at dusk", "at ten"], ["glad", "best", "last"]),
    S(2, "t", ["held", "holds"], "hold", ["Mom", "The kid", "The man"], ["at camp", "in the tent", "on the dock"], ["at dusk", "at ten"], ["glad", "last"], objs=["the lamp", "a flag", "the drum", "the gift"], ing="holding"),
    S(2, "t", ["sent", "sends"], "send", ["Dad", "The man", "The clerk"], ["to camp", "from the desk", "to the club"], ["at dusk", "at ten"], ["glad", "last"], objs=["a gift", "the map", "a flag", "the milk"], ing="sending"),
    S(2, "t", ["ran", "runs"], "run", ["The man", "Mom", "The clerk"], ["from a tent", "at the pond"], ["at dusk", "at ten"], ["glad", "last"], objs=["the camp", "the club", "the test"], ing="running"),
    S(2, "t", ["kept"], None, ["The kid", "Mom", "The man"], ["in the tent", "at camp", "on the desk"], ["at dusk", "at ten"], ["glad", "last"], objs=["the flag", "a lamp", "the drum", "the twig"]),
    S(2, "t", ["lifts"], "lift", ["The man", "Mom", "The kid"], ["at camp", "on the dock", "in the tent"], ["at dusk", "at ten"], ["glad", "last"], objs=["the sled", "a drum", "the raft", "the desk"], ing="lifting", ed="lifted"),
    S(2, "d", ["sent", "sends"], "send", ["Dad", "The man", "The clerk"], ["at camp", "from the desk"], ["at dusk", "at ten"], ["glad", "last"], objs=["a gift", "a map", "a drum"], recips=["the kid", "Mom", "the band"], ing="sending"),
    S(2, "d", ["lent", "lends"], "lend", ["Mom", "The kid", "The man"], ["at camp", "on the dock"], ["at dusk", "at ten"], ["glad", "last"], objs=["a lamp", "a tent", "a sled"], recips=["the man", "the kid", "Dad"], ing="lending"),
    S(2, "d", ["left"], None, ["Dad", "The kid", "The man"], ["at camp", "in the tent"], ["at dusk", "at ten"], ["glad", "last"], objs=["a gift", "a lamp", "a map"], recips=["Mom", "the band", "the kid"]),
]

# The innermost core (18 December 2026, Dante: "Is there a reason we are avoiding, CV in the first steps? I go, we go,
# she goes, he goes, I do, we do, she does, he does, etc?"). There was no reason. These come first in each shape of
# layer 1: the smallest words, with I, we, he, she and it as the doer. The verb changes with the doer (I go, she
# goes), so the sentences are written out by hand. No "do it" and no "goes in" with it: the grade 8 test.
CORE = [("kernel", "i", "go", ["I go.", "We go.", "You go.", "They go.", "He goes.", "She goes.", "It goes."]),
        ("kernel", "i", "do", ["I do.", "We do.", "You do.", "They do.", "He does.", "She does.", "It does."]),
        ("kernel", "t", "got it", ["I got it.", "We got it.", "He got it.", "She got it.", "They got it."]),
        ("kernel", "t", "did it", ["I did it.", "We did it.", "He did it.", "She did it.", "You did it."]),
        ("kernel", "t", "met", ["He met me.", "She met me.", "They met me.", "I met him.", "We met him."]),
        ("kernel", "d", "got me", ["Dad got me a hat.", "Mom got me a pen.", "He got me a map.", "She got me a cup.", "They got me a cap."]),
        ("after", "i", "go", ["I go up.", "We go in.", "He goes up.", "She goes in.", "It goes up.", "We go on.", "You go up.", "They go in."]),
        ("after", "i", "go to", ["I go to the den.", "We go to the bus.", "He goes to the van.", "She goes to the hut.", "They go to the pen.", "You go to the top."]),
        ("after", "i", "is", ["I am in.", "I am up.", "He is in.", "She is up.", "It is on.", "We are in.", "You are in.", "They are up."]),
        ("before", "i", "go", ["At six, I go.", "At ten, we go.", "At six, he goes.", "At ten, she goes.", "At six, they go."]),
        ("before", "i", "do", ["Yes, I do.", "No, I do not.", "Yes, he does.", "No, she does not.", "Yes, we do.", "No, they do not.", "So do I.", "So do we.", "So does he.", "So does she."]),
        ("help", "i", "go", ["I can go.", "We can go.", "He can go.", "You can go.", "She did go.", "I do not go.", "We do not go.", "He does not go.", "She does not go.", "They do not go."]),
        ("help", "i", "be", ["I can be up at six.", "We can be on the bus.", "He can be sad.", "She can be mad.", "It can be big.", "They can be in the van."]),
        ("two", "i", "go", ["At six, we go up.", "At ten, she goes in.", "At six, he can go.", "At ten, I do not go.", "At six, they go to the bus.", "No, we can not be up at ten."]),
        ("ing", "i", "go", ["I am going.", "We are going.", "He is going up.", "She is going in.", "They are going to the bus.", "You are going up."])]

_cap = lambda x: x[0].upper() + x[1:]
_low = lambda a: a[0].lower() + a[1:] if a.startswith("The ") else a
_pick = lambda xs, i: xs[i % len(xs)]


def _tail(seed, i):
    """What follows the verb: nothing, a thing, or a receiver and a thing. A receiver is never the doer."""
    if seed["kind"] == "i": return ""
    if seed["kind"] == "t": return " " + _pick(seed["objs"], i)
    return " " + _pick(seed["recips"], i) + " " + _pick(seed["objs"], i)


_ONE = {"kids": "kid", "men": "man", "clerks": "clerk", "bands": "band", "pups": "pup"}


def _ok(sent):
    """Drop a sentence where the receiver is also the doer (The kid lent the kid a tent)."""
    w = [_ONE.get(x, x) for x in re.findall(r"[a-z]+", sent.lower())]
    return not any(w.count(x) > 1 for x in ("mom", "dad", "kid", "man", "clerk", "band", "pup"))


def grow(seed):
    """{shape: [sentences]} for one seed, about six to a shape, each made by swapping one slot at a time."""
    A, F, n = seed["actors"], seed["forms"], 6
    com = [a for a in A if a.startswith("The ")]          # the doers that can take a describing word
    out = {"kernel": [f"{a} {f}{_tail(seed, i + j)}." for j, f in enumerate(F) for i, a in enumerate(A)],
           "after": [f"{_pick(A, i)} {_pick(F, i // len(A))}{_tail(seed, i)} {_pick(seed['after'], i)}." for i in range(n)],
           "before": [f"{_cap(_pick(seed['before'], i))}, {_low(_pick(A, i))} {_pick(F, i // len(A))}{_tail(seed, i)}." for i in range(n)],
           "adj": [f"The {_pick(seed['adjs'], i)} {_pick(com, i // len(seed['adjs']) + i).split()[1]} {_pick(F, i // 3)}{_tail(seed, i)}." for i in range(n)] if com else [],
           "help": [f"{_pick(A, i)} {h} {seed['base']}{_tail(seed, i)}." for i, h in enumerate(["can", "did", "did not", "can", "did not", "did"])] if seed["base"] else [],
           "two": [f"{_cap(_pick(seed['before'], i))}, the {_pick(seed['adjs'], i + 1)} {_pick(com, i).split()[1]} {_pick(F, i)}{_tail(seed, i)} {_pick(seed['after'], i + 1)}." for i in range(4)] if com else []}
    return {k: list(dict.fromkeys(s for s in v if _ok(s))) for k, v in out.items()}


def _pl(a):
    return "The men" if a == "The man" else a + ("es" if a.endswith(("ss", "x", "ch", "sh")) else "s")


def parts(seed):
    """{part: [sentences]} for layer 3: the same seed with endings."""
    A, F = seed["actors"], seed["forms"]
    com = [a for a in A if a.startswith("The ")]
    past = [f for f in F if not f.endswith("s") or f == seed["base"]]
    out = {"plural": [], "ing": [], "ed": [], "er": []}
    for i, a in enumerate(com):
        v = past[0] if past else seed["base"]
        out["plural"].append(f"{_pl(a)} {v}{_tail(seed, i)} {_pick(seed['after'], i)}.")
        if seed["base"] and past: out["plural"].append(f"{_pl(a)} {seed['base']}{_tail(seed, i + 1)}.")
    if seed["ing"]:
        for i, a in enumerate(A):
            out["ing"].append(f"{a} is {seed['ing']}{_tail(seed, i)} {_pick(seed['after'], i)}.")
        out["ing"] += [f"{_pl(a)} are {seed['ing']}{_tail(seed, i + 1)}." for i, a in enumerate(com[:2])]
    if seed["ed"]:
        out["ed"] = [f"{a} {seed['ed']}{_tail(seed, i)} {_pick(seed['after'], i)}." for i, a in enumerate(A)] + [f"{_cap(_pick(seed['before'], i))}, {_low(a)} {seed['ed']}{_tail(seed, i + 1)}." for i, a in enumerate(A[:2])]
    ers = [ER.get(x) for x in seed["adjs"] if ER.get(x)]
    out["er"] = [f"The {e} {_pick(com, i).split()[1]} {_pick(F, i)}{_tail(seed, i)} {_pick(seed['after'], i)}." for i, e in enumerate(ers)] if com else []
    return {k: list(dict.fromkeys(s for s in v if _ok(s))) for k, v in out.items()}


def cells():
    """Every cell in drill order: layer, then sentence shape, then verb type. [(layer, shape key, shape label, type key, verb, [sentences])]"""
    out = []
    for layer in (1, 2):
        grown = [(s, grow(s)) for s in SEEDS if s["layer"] == layer]
        for key, label in SHAPES:
            if layer == 1: out += [(1, key, label, kind, verb, sents) for k, kind, verb, sents in CORE if k == key]
            for kind in TYPES:
                out += [(layer, key, label, kind, s["name"], g[key]) for s, g in grown if s["kind"] == kind and g[key]]
    grown = [(s, parts(s)) for s in SEEDS]
    for key, label in PARTS:
        out += [(3, key, label, kind, verb, sents) for k, kind, verb, sents in CORE if k == key]
        for kind in TYPES:
            out += [(3, key, label, kind, s["name"], g[key]) for s, g in grown if s["kind"] == kind and g[key]]
    return out


_V = "aeiou"
_shape = lambda w: "".join("V" if c in _V else "C" for c in w)
# Words that must not appear in a sentence for learners (18 December 2026, Dante: "Mom has a wet mop is uncomfortably
# graphic innuendo. Buns, mops, clams and tan bags are a problem"). Body-slang and words that turn a plain sentence
# into a snicker once a person stands beside them. The build stops on any of them, in any form.
BANNED = {"bun", "mop", "clam", "bag", "box", "nut", "wet", "hot", "tan", "damp", "plum", "melon", "jug", "rod", "bed", "pet", "rub", "lap", "bum", "tit", "hump", "bang", "lick",
          "suck", "sack", "ball", "wood", "stiff", "moist", "hard", "tip", "tool", "peg", "nip", "hole", "gap", "slit", "lump", "bush", "muff", "beaver", "log", "yam", "fig", "pole", "stick", "wand", "hose", "pipe", "nail", "screw", "bone", "meat", "peach", "cherry", "cream", "juice", "knob", "shaft", "junk", "cock", "dick", "pussy", "kitty"}
FREE = {"the", "a", "i", "she", "goes", "does", "are", "you", "they"}      # the and a everywhere; the rest so that I go and she goes can sit side by side                    # in every sentence; not held to the word shapes
L1 = {"CV", "VC", "CVC"}
L2 = L1 | {"CVCC", "CCVC", "CCVCC"}


def check():
    """Layers 1 and 2 keep to their word shapes. A verb may add -s to a word of its layer (runs, swims)."""
    bad = []
    # A thing or a receiver is two words, a or the and a noun. A describing word on the thing a person has, gets or
    # holds is how "Mom has a wet mop" was made, so describing words go on the doer only.
    for s in SEEDS:
        bad += [f"{s['name']}: '{o}' must be a or the and one noun" for o in s["objs"] + s["recips"] if len(o.split()) > 2 or (len(o.split()) == 2 and o.split()[0] not in ("a", "the"))]
    for layer, key, _, _, verb, sents in cells():
        for s in sents:
            hit = [w for w in re.findall(r"[a-z]+", s.lower()) if w in BANNED or (w.endswith("s") and w[:-1] in BANNED)]
            if hit: bad.append(f"banned word {hit[0]} in '{s}'")
        if layer == 3: continue
        allowed = L1 if layer == 1 else L2
        for s in sents:
            for w in re.findall(r"[a-z]+", s.lower()):
                if w in FREE or _shape(w) in allowed or (w.endswith("s") and _shape(w[:-1]) in allowed): continue
                bad.append(f"layer {layer}, {verb}: {w} in '{s}'")
    return bad
