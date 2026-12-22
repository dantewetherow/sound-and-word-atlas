"""Sentence drill (18 December 2026): sentence-drill.html, under Drills.

Dante asked whether a drill of sentences, from the simplest to the most complex, would start any differently from the
word drill, and then: "Let's try to build a fluency drill. What are the eight levels?" The word drill orders by the
spelling step of the word and keeps the sentence easy. This drill orders by the structure of the sentence and keeps
the words easy: every word is from steps 1 to 14, or one of a few helpers, so the structure is what gets harder.

The eight levels are the revised Developmental Level scale (Covington, He, Brown, Naci and Brown 2006, a revision of
Rosenberg and Abbeduto 1987): level 0, the simple sentence, up to level 7, two kinds of embedding in one sentence. The
report was read in full on 18 December 2026. The sentences are ours, written to each level's definition.

It is a fluency drill: the learner reads the sentence aloud and the teacher rates the reading. Nothing here checks
that the sentence was understood, and the page says so. Ratings are kept in this tab only (sessionStorage): no names,
nothing leaves the browser."""
import html, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
SRC = "https://www.ai.uga.edu/sites/default/files/inline-files/caspr/2006-01-Covington.pdf"

# (level, name for the chip, what the level is, for teachers, the sentences)
LEVELS = [
    (0, "Simple sentences", "One clause: a statement or a question, with or without a helping verb.",
     ["The dog ran.", "A cat sat on the mat.", "Is the van late?", "She can swim well.", "The men will play a game.",
      "He has a red kite.", "Did the frog jump?", "We must get home.", "This is going to be fun."]),
    (1, "To and -ing, same doer", "The verb is followed by to and a verb, or by an -ing word, and the same one does both.",
     ["I like to swim.", "We will try to win.", "He will try to ride the bike.", "The men like playing a game.",
      "She will stop running.", "I need to feed the cat.", "They keep singing.", "We hope to see the lake."]),
    (2, "Joined with and, but, or", "Two things, two actions or two sentences joined as equals.",
     ["The cat and the dog ran.", "He can jump and kick.", "The sky is dark and wet.", "We can stay or we can go.",
      "The pig and the hen like corn.", "She fed the cat and I fed the dog.", "The path is short but hard.",
      "I sat, but she went home."]),
    (3, "A clause after the verb", "A clause sits after the main verb: it tells about the object, or it is the thing seen, hoped or wished.",
     ["I see the dog that ran.", "She has a cat that can jump.", "I can see that it is late.", "We hope that it will be hot.",
      "Do you see what I see?", "I wish that I had a kite.", "It is fun to ride a bike.", "He fed the pig that sat by the gate."]),
    (4, "A second doer, and comparing", "The second verb has its own doer, or two things are compared with than.",
     ["I want him to stay.", "We need her to help.", "I see the dog running.", "He made me jump.",
      "The dog is bigger than the cat.", "The sun is hotter than the fire.", "I want the cat fed.", "We like the gate shut."]),
    (5, "If, when, since, so", "A clause that says when, why or on what condition is added to the sentence.",
     ["We will play if it is dry.", "I kick when I swim.", "She ran home since it was late.", "Stop when the light is red.",
      "If you see the fox, yell.", "He sat still so the bird would stay.", "The dog will sit if you say so.",
      "When the bell rings, we go in."]),
    (6, "A long subject", "The clause comes before the main verb: it tells about the subject, or it is the subject.",
     ["The dog that ran is big.", "The girl that has the kite is happy.", "The man that has the truck is late.",
      "To win the game would be fun.", "Swimming in the lake is fun.", "The frog that sat on the log went in.",
      "The cat that I fed is still with me.", "Running up the hill is hard at first."]),
    (7, "Two kinds at once", "Two of the earlier kinds in one sentence.",
     ["I hope to win when I play the game.", "I can see that the dog that ran is big.", "We will stay if you want us to help.",
      "I wish that I had a dog that could swim.", "If the dog that ran gets sad, it will stop.",
      "I went home to feed the pig that I like.", "The man that has the truck will help if we need it.",
      "I like to sit by the fire when it is dark."]),
]
# words the sentences may use beyond steps 1 to 14: the word drill's helpers, and a few more that sentences can't do without
HELPERS = {"and", "but", "was", "they", "what", "want"}


# Ladders (18 December 2026, Dante): "We could build ladders and sub ladders so that what start as simple sentences
# grow with the addition of morphological complexity as well as syntactic complexity, including conditionals and
# subordinate clauses of increasing length and morphological density." His frames: "Yesterday, the dog ran" and "The
# dog ran yesterday", then "Yesterday, the dog ran because it got off of its leash."
# The rule that keeps length, structure and word parts apart is the one his contrasts already follow: each rung is the
# rung before it with one change, and the rung names that change. The main ladder changes the structure and holds the
# words. The word-part ladder branches off one rung, holds the structure and adds parts to the words.
# A frame at the front takes a comma and a frame at the end doesn't.
# Since later on 18 December a ladder has up to three side ladders (Dante: "Just the ladders for now and let's make
# sure we treat questions and responses as contrast sets. We could build in wh- queries and th- pointers in systematic
# sets. Have, has, had etc would be great"; and before that, "treatment of common ablaut forms"):
#   parts  the structure stays and the words gain endings and prefixes
#   time   the verb moves through its forms: by a vowel change (ablaut) or by -ed, then with has, have and had
#   ask    a question and its answer, read as a pair: does or did, then a wh- word answered by a th- word
# Ladders 5 to 9 take one verb from each set on the ablaut page (ablaut.py SETS), so the vowel patterns are covered
# in order. A rung's sentence is a string, or a (question, answer) pair.
# {"k": kernel, "main": [(sentence, the one change)], "sides": [(key, the rung it branches from, [(sentence, change)])]}
def _ask(aux, subj, base, rest, kernel, pairs):
    """The yes-or-no pair for a kernel, then the wh- and th- pairs given."""
    first = (f"{aux} {subj} {base}{rest}?", f"Yes, {kernel[0].lower() if not kernel.startswith(('Dad', 'I ')) else kernel[0]}{kernel[1:]}")
    why = {"Does": f"does asks, and the s moves onto it", "Did": f"did asks, and the verb goes back to {base}"}[aux]
    return [(first, why)] + pairs


def _be(sg, pl, base, ing, rest=""):
    """Is, are, was, were with the -ing form (Dante, 18 December 2026: "Is, was, were, has...etc."), then is moved to
    the front to ask. pl is None for a subject with no plural here."""
    low = lambda x: x if x.startswith(("Dad", "I ")) else x[0].lower() + x[1:]
    r = [(f"{sg} is {ing}{rest}.", f"{base} + ing, with is: going on now")]
    if pl: r.append((f"{pl} are {ing}{rest}.", f"is becomes are, with {pl.split()[-1].lower()}"))
    r.append((f"{sg} was {ing}{rest}.", (f"are becomes was, with {sg.split()[-1].lower()} again: going on then" if pl else "is becomes was: going on then")))
    if pl: r.append((f"{pl} were {ing}{rest}.", f"was becomes were, with {pl.split()[-1].lower()}"))
    r.append(((f"Is {low(sg)} {ing}{rest}?", f"Yes, {low(sg)} is {ing}{rest}."), "is moves to the front to ask: no does"))
    return r


def _do(S, base, rest, ing, third, past_first=False):
    """Does and did standing in front of the verb (Dante, 18 December 2026: "Can we also add do support and do
    emphatics and not versions?"): for weight, to carry not, and to ask in doubt. Then not after is and has, which
    need no does. A kernel in the past runs the did set first."""
    low = S if S.startswith(("Dad", "I ")) else S[0].lower() + S[1:]
    def block(d, dnt, first):
        return [(f"{S} {d} {base}{rest}.", first),
                (f"{S} {d} not {base}{rest}.", f"not comes after {d}"),
                (f"{S} {dnt} {base}{rest}.", f"{d} + not, squeezed into {dnt}"),
                ((f"{dnt.capitalize()} {low} {base}{rest}?", f"{S} {d} {base}{rest}."), f"{dnt} asks in doubt, and {d} answers with weight")]
    does = lambda lead: block("does", "doesn’t", lead)
    did = lambda lead: block("did", "didn’t", lead)
    if past_first:
        r = did(f"did stands in front, for weight, and the verb goes back to {base}") + does("did becomes does: now")
    else:
        r = does("does stands in front, for weight, and takes the s") + did(f"does becomes did: time gone by, and the verb stays {base}")
    return r + [(f"{S} is not {ing}{rest}.", "with is, not needs no does"), (f"{S} has not {third}{rest}.", "with has, not needs no does")]


# Easiest to hardest (18 December 2026, Dante: "How can we build and ensure movement from easiest to hardest on the
# ladders?" and then "Yes, can we add look at Brown's order in full and look for updates in the literature? A good
# fluency drill from easiest to hardest with the grammar demonstrated but not taught overtly would be helpful").
# Every ladder is now built from one set of parts by _lad, so all nine climb the same way:
#   rungs 0 to 2   level 0: the kernel, a frame at the end, the frame at the front
#   rungs 3 to 9   the framed sentence with ONE kind added, in the order of the published levels: 1 (to and a verb),
#                  2 (and), 3 (a clause after the verb), 4 (a second verb with its own doer), 5 (a when, why or if
#                  clause, at the end and then at the front), 6 (a that clause on the subject)
#   rungs 10, 11   level 7: two kinds at once, then three
# The kinds do not pile up before level 7, so each rung can be given its level, and the build refuses a ladder whose
# levels go down. Subjects are common nouns (the cook, the nurse, the fox) because a name or she can't take a that clause.
# Side ladders run in the order of Brown's fourteen morphemes where his list covers them (plural 4, irregular past 5,
# regular past 9, third person 10 and 11, the helping verb be 12), then questions, then does with not. Brown's list
# was read on the ASHA page that gives it from Brown 1973; the book itself was not read.
SIDE_ORDER = ["parts", "time", "be", "ask", "do"]
WH = ["does", "did", "who", "what", "which", "where", "when", "why"]      # yes or no first, then the thing, then the place and time, then the reason
_w = lambda q: (q, None)
_cap = lambda x: x[0].upper() + x[1:]
_an = lambda w: ("an " if w[0] in "aeiou" else "a ") + w


def _lad(S, pl, v, base, ing, third, obj, past, frame, fkind, to, also, see, sub, subq, rel, sub2=None, parts=None, time=None, wh=()):
    s, noun, F, Fc = S[0].lower() + S[1:], S.split()[-1], frame, _cap(frame)
    Aux, aux, saux = ("Did", "did", "did") if past else ("Does", "does", "do")
    fq = {"when": "When", "how often": "When", "where": "Where"}[fkind]
    sub2 = sub2 or sub
    K, vp = f"{S} {v}{obj}.", f"{v}{obj}"
    thing = also.startswith(("and the ", "and a "))
    main = [(K, "the kernel", 0),
            (f"{S} {vp} {F}.", f"a frame at the end: {fkind}", 0),
            (f"{Fc}, {s} {vp}.", "the frame moved to the front", 0),
            (f"{Fc}, {s} {to[0]} {base}{obj}.", f"{to[0].split()[0]} to and the verb: one doer for both", 1),
            (f"{Fc}, {s} {vp} {also}.", "a second thing joined with and" if thing else "a second verb joined with and", 2),
            (f"{Fc}, {see[0]} that {s} {vp}.", "the sentence sits after another verb, with that", 3),
            (f"{Fc}, {see[0]} {s} {base}{obj}.", f"that drops out and the verb goes back to {base}", 4),
            (f"{Fc}, {s} {vp} {sub}.", f"{_an(sub.split()[0])} clause at the end", 5),
            (f"{Fc}, {sub}, {s} {vp}.", "the clause moved to the front", 5),
            (f"{Fc}, {s} {rel} {vp}.", f"a that clause tells which {noun}", 6),
            (f"{Fc}, {s} {rel} {vp} {sub2}.", f"two kinds: the that clause and {_an(sub2.split()[0])} clause", 7),
            (f"{Fc}, {see[0]} that {s} {rel} {vp} {sub2}.", "three kinds: all of it sits after another verb", 7)]
    do_q, yn = f"What {aux} {s} do?", f"{Aux} {s} {base}{obj} {F}?"
    which = (f"Which {noun} {vp}?", f"{S} {rel}.")
    why = lambda c: (f"{subq if c is sub else {'because': 'Why', 'since': 'Why', 'so': 'Why'}.get(c.split()[0], 'When')} {aux} {s} {base}{obj}?", _cap(c) + ".")
    qa = [[_w(do_q)], [_w(f"{fq} {aux} {s} {base}{obj}?")], [_w(f"{fq} {aux} {s} {base}{obj}?")],
          [_w(f"What {aux} {s} {to[1]} to do?")],
          [_w(f"What {aux} {s} do {F}?")],
          [_w(f"What {saux} we {see[1]} {F}?"), (do_q, K)],
          [_w(f"What {saux} we {see[1]} {s} do?")],
          [_w(yn), why(sub)], [_w(yn), why(sub)],
          [_w(yn), which],
          [_w(yn), which, why(sub2)],
          [_w(f"What {saux} we {see[1]}?"), which, why(sub2)]]
    sides = {"time": time, "be": _be(S, pl, base, ing, obj), "do": _do(S, base, obj, ing, third, past),
             "ask": _ask(Aux, s, base, obj, K, list(wh))}
    if parts: sides["parts"] = parts
    return {"k": K, "main": [(a, b) for a, b, _ in main], "lv": [c for *_, c in main], "qa": qa,
            "sides": [(k, 1 if k == "parts" else 0, sides[k]) for k in SIDE_ORDER if sides.get(k)]}


def _time(S, pl, past, third, irregular, now=None):
    """The verb through its forms. An ablaut verb changes its vowel; the others take -ed."""
    n = pl.split()[-1].lower()
    first = (f"{S} {past}.", f"the vowel changes, for time gone by: {past.split()[0]}" if irregular else f"-ed in place of -s, for time gone by: no vowel change")
    if now: first = (f"{S} {now}.", f"the vowel changes and -s is added, for now: {now.split()[0]}")
    return [first, (f"{S} has {third}.", f"the {'third' if irregular else 'same'} form, {third.split()[0]}, with has"),
            (f"{pl} have {third}.", f"has becomes have, with {n}"), (f"{S} had {third}.", "has becomes had: before then")]


LADDERS = [
    _lad("The dog", "The dogs", "ran", "run", "running", "run", "", True, "yesterday", "when", ("wanted to", "want"), "and hid", ("we saw", "see"),
         "because it got off its leash", "Why", "that got off its leash", "because the gate was open",
         parts=[("The dogs ran yesterday.", "dog + s"), ("The dogs were running yesterday.", "run + ing, with were"),
                ("The unleashed dogs were running yesterday.", "un + leash + ed"), ("The unleashed dogs were running happily yesterday.", "happy + ly")],
         time=_time("The dog", "The dogs", "ran", "run", True, now="runs"),
         wh=[(("Which dog ran?", "That dog ran."), "which asks, that points"), (("Where did the dog run?", "The dog ran there."), "where asks, there points"),
             (("When did the dog run?", "The dog ran then."), "when asks, then points"), (("Why did the dog run?", "The dog ran because it got off its leash."), "why asks, because answers")]),
    _lad("The bird", "The birds", "sings", "sing", "singing", "sung", "", False, "every day", "how often", ("likes to", "like"), "and hops", ("we hear", "hear"),
         "when the sun is up", "When", "that sits by the gate",
         parts=[("The birds sing every day.", "bird + s, so sings loses its s"), ("The birds are singing every day.", "sing + ing, with are"),
                ("The birds are singing loudly every day.", "loud + ly")],
         time=_time("The bird", "The birds", "sang", "sung", True),
         wh=[(("Which bird sings?", "This bird sings."), "which asks, this points"), (("Where does the bird sing?", "The bird sings there."), "where asks, there points"),
             (("When does the bird sing?", "The bird sings then."), "when asks, then points")]),
    _lad("The girl", "The girls", "helps", "help", "helping", "helped", "", False, "at home", "where", ("likes to", "like"), "and plays", ("we see", "see"),
         "if she has time", "When", "that has time", "if we need her",
         parts=[("The girls help at home.", "girl + s, so helps loses its s"), ("The girls are helping at home.", "help + ing, with are"),
                ("The girls are helpful at home.", "help + ful"), ("The girls are unhelpful at home.", "un + help + ful")],
         time=_time("The girl", "The girls", "helped", "helped", False),
         wh=[(("Who helps?", "The girl helps."), "who asks for the doer"), (("Which girl helps?", "That girl helps."), "which asks, that points"),
             (("Where does the girl help?", "The girl helps there."), "where asks, there points"), (("When does the girl help?", "The girl helps then."), "when asks, then points")]),
    _lad("The cook", "The cooks", "locks", "lock", "locking", "locked", " the gate", False, "at night", "when", ("needs to", "need"), "and the shed", ("we see", "see"),
         "before we go home", "When", "that has the key",
         parts=[("The cook locks the gates at night.", "gate + s"), ("The cook locked the gates at night.", "lock + ed in place of lock + s"),
                ("The cook unlocked the gates at night.", "un + lock + ed"), ("The cook was unlocking the gates at night.", "un + lock + ing, with was")],
         time=_time("The cook", "The cooks", "locked the gate", "locked the gate", False),
         wh=[(("Who locks the gate?", "The cook locks the gate."), "who asks for the doer"), (("What does the cook lock?", "The cook locks that gate."), "what asks, that points"),
             (("Which gate does the cook lock?", "The cook locks this gate."), "which asks, this points"), (("When does the cook lock the gate?", "The cook locks the gate then."), "when asks, then points")]),
    _lad("The nurse", "The nurses", "writes", "write", "writing", "written", " a note", False, "every day", "how often", ("likes to", "like"), "and a card", ("we see", "see"),
         "if there is time", "When", "that sits by me",
         time=_time("The nurse", "The nurses", "wrote a note", "written a note", True),
         wh=[(("Who writes a note?", "The nurse writes a note."), "who asks for the doer"), (("What does the nurse write?", "The nurse writes that note."), "what asks, that points"),
             (("When does the nurse write a note?", "The nurse writes a note then."), "when asks, then points")]),
    _lad("The man", "The men", "speaks", "speak", "speaking", "spoken", "", False, "at lunch", "when", ("likes to", "like"), "and nods", ("we hear", "hear"),
         "because we need a plan", "Why", "that has the map",
         time=_time("The man", "The men", "spoke", "spoken", True),
         wh=[(("Who speaks?", "That man speaks."), "who asks, that points"), (("Where does the man speak?", "The man speaks there."), "where asks, there points"),
             (("When does the man speak?", "The man speaks then."), "when asks, then points")]),
    _lad("The tree", "The trees", "grows", "grow", "growing", "grown", "", False, "by the lake", "where", ("begins to", "begin"), "and gets tall", ("we see", "see"),
         "since it gets sun", "Why", "that gets sun", "since the soil is wet",
         time=_time("The tree", "The trees", "grew", "grown", True),
         wh=[(("Which tree grows?", "This tree grows."), "which asks, this points"), (("Where does the tree grow?", "The tree grows there."), "where asks, there points")]),
    _lad("The fox", "The foxes", "takes", "take", "taking", "taken", " the path", False, "at night", "when", ("likes to", "like"), "and goes home", ("we see", "see"),
         "if the gate is shut", "When", "that lives on the hill",
         time=_time("The fox", "The foxes", "took the path", "taken the path", True),
         wh=[(("What does the fox take?", "The fox takes that path."), "what asks, that points"), (("Which path does the fox take?", "The fox takes this path."), "which asks, this points"),
             (("When does the fox take the path?", "The fox takes the path then."), "when asks, then points")]),
    _lad("The cat", "The cats", "eats", "eat", "eating", "eaten", " the fish", False, "at night", "when", ("likes to", "like"), "and naps", ("we see", "see"),
         "when it gets dark", "When", "that sits by the dish",
         time=_time("The cat", "The cats", "ate the fish", "eaten the fish", True),
         wh=[(("What does the cat eat?", "The cat eats that fish."), "what asks, that points"), (("Which cat eats the fish?", "This cat eats the fish."), "which asks, this points"),
             (("When does the cat eat the fish?", "The cat eats the fish then."), "when asks, then points")]),
]
QA = {lad["k"]: lad["qa"] for lad in LADDERS}

_NOT_PARTS = {"is", "was", "has", "his", "its", "this", "us", "yes", "does", "gets", "bed", "red", "fed", "shed", "sing", "sings", "thing", "bring", "only", "grass", "glass", "under", "until"}


def parts_count(sent):
    """Endings and prefixes in a sentence, by a plain rule: -s, -ed, -ing, -ly, -ful and un- each count one.
    It is rough (a changed vowel counts nothing) and is only used to see that a Word parts ladder never loses parts."""
    n = 0
    for w in re.findall(r"[a-z]+", sent.lower()):
        if w in _NOT_PARTS or len(w) < 4: continue
        if w.startswith("un") and len(w) > 5: n, w = n + 1, w[2:]
        for suf in ("ly", "ful", "ing", "ed", "s"):
            if w.endswith(suf) and len(w) > len(suf) + 2 and not w.endswith("ss"): n += 1; break
    return n


def check_order():
    """The build refuses a ladder that goes from harder to easier by the measures it can count."""
    bad = []
    for lad in LADDERS:
        k = lad["k"]
        if any(b < a for a, b in zip(lad["lv"], lad["lv"][1:])): bad.append(f"{k}: the levels go down: {lad['lv']}")
        keys = [x for x, _, _ in lad["sides"]]
        if keys != [x for x in SIDE_ORDER if x in keys]: bad.append(f"{k}: side ladders out of order: {keys}")
        for key, _, rs in lad["sides"]:
            if key == "parts":
                c = [parts_count(s) for s, _ in rs]
                if any(b < a for a, b in zip(c, c[1:])): bad.append(f"{k}: word parts go down: {c}")
            if key == "ask":
                r = [WH.index(s[0].split()[0].lower()) for s, _ in rs]
                if any(b < a for a, b in zip(r, r[1:])): bad.append(f"{k}: question words out of order: {[s[0].split()[0] for s, _ in rs]}")
    return bad
SIDES = {"parts": ("Word parts", "the structure stays and the words gain parts", ""),
         "time": ("Time", "the sentence stays and the verb moves through its forms", "T"),
         "be": ("Is, are, was, were", "the verb takes -ing and a form of be", "B"),
         "do": ("Do and not", "does and did stand in front of the verb, for weight and to carry not", "D"),
         "ask": ("Ask and answer", "a question and its answer, read as a pair", "Q")}
LADDER_HELPERS = {"a", "of", "off", "his", "were", "who", "why", "where", "there", "then", "those", "these"}       # small words the path doesn't list


def ladder_words():
    """For each ladder: the highest step its words need, and the words the path doesn't teach yet. A word with an
    ending or a prefix is looked up by its base (dogs, running, unlocked, happily); an added part needs step 13 at least."""
    mw = json.loads((HERE / "data" / "more_words.json").read_text(encoding="utf-8"))
    ds = json.loads((HERE / "data" / "drill_sentences.json").read_text(encoding="utf-8"))
    free = set(HELPERS) | LADDER_HELPERS | {w.lower() for w in ds["helpers"]}
    V = {}
    for st in json.loads((HERE / "data" / "route.json").read_text(encoding="utf-8"))["steps"]:
        ws = list(st.get("words", []))
        for v in (mw.get(str(st["n"])) or {}).values():
            if isinstance(v, list):
                for x in v: ws += x if isinstance(x, list) else [x]
        for w in ws: V.setdefault(w.lower(), st["n"])

    def step(w):
        if w in free: return 0
        if w in V: return V[w]
        stems = [w]
        for pre in ("un", "re"):
            if w.startswith(pre): stems.append(w[len(pre):])
        for x in list(stems):
            for suf in ("s", "es", "ed", "d", "ing", "ly", "ful", "er"):
                if x.endswith(suf) and len(x) > len(suf) + 1:
                    b = x[:-len(suf)]
                    stems += [b, b + "e"] + ([b[:-1]] if len(b) > 2 and b[-1] == b[-2] else []) + ([b[:-1] + "y"] if b.endswith("i") else [])
        hit = [V[x] for x in stems[1:] if x in V] + [0 for x in stems[1:] if x in free]
        return max(13, min(hit)) if hit else None

    import ablaut
    for w in ablaut.CODES: V.setdefault(w.lower(), 29)      # the ablaut page sits at step 29
    out = []
    for lad in LADDERS:
        need, off = 0, []
        for sent, _ in lad["main"] + [r for _, _, rs in lad["sides"] for r in rs] + [((q, a or ""), "") for qs in QA[lad["k"]] for q, a in qs]:
            for w in re.findall(r"[a-z’']+", (" ".join(sent) if isinstance(sent, tuple) else sent).lower()):
                n = step(w)
                if n is None: off.append(w) if w not in off else None
                else: need = max(need, n)
        out.append((need, off))
    return out


def check(X):
    """Every word of every sentence is from steps 1 to 14 or a helper; every sentence is twelve words or fewer."""
    mw = json.loads((HERE / "data" / "more_words.json").read_text(encoding="utf-8"))
    ds = json.loads((HERE / "data" / "drill_sentences.json").read_text(encoding="utf-8"))
    known = set(HELPERS) | {w.lower() for w in ds["helpers"]}
    for st in json.loads((HERE / "data" / "route.json").read_text(encoding="utf-8"))["steps"]:
        if st["n"] > 14: continue
        ws = list(st.get("words", []))
        for v in (mw.get(str(st["n"])) or {}).values():
            if isinstance(v, list):
                for x in v: ws += x if isinstance(x, list) else [x]
        known |= {w.lower() for w in ws}
    bad = []
    for n, _, _, ss in LEVELS:
        for s in ss:
            ws = re.findall(r"[a-z’']+", s.lower())
            if len(ws) > 12: bad.append((n, s, f"{len(ws)} words"))
            for w in ws:
                if w not in known: bad.append((n, s, f"“{w}” is not in steps 1 to 14"))
    return bad


def write(door_page, X):
    bad = check(X)
    assert not bad, "sentence drill: " + "; ".join(f"level {n}: {s} ({why})" for n, s, why in bad)
    D = [{"n": n, "t": t, "s": ss} for n, t, _, ss in LEVELS]
    import seed_dog_man as SD
    sbad = SD.check()
    assert not sbad, "sentence drill, the dog and the man: " + "; ".join(sbad[:12])
    # 21 December 2026 (Dante, on the rulings sheet: "A short menu of checked words"; then "a cat and a kid"): the reader
    # can change the actors, the action and the describing word by choosing a second set, written out in seed_cat_kid.py
    import seed_cat_kid as SC
    cbad = SD.check(SC.PASSES)
    assert not cbad, "sentence drill, a cat and a kid: " + "; ".join(cbad[:12])
    SEEDS = [("dog", "A man and a dog", None), ("cat", SC.NAME, SC.PASSES)]
    gdata = lambda P: [{"n": n, "t": title, "c": [dict({"k": c["k"], "s": list(c["s"]) if isinstance(c["s"], tuple) else c["s"], "n": c["n"]}, **({"sum": c["sum"], "of": c["of"]} if c["k"] == "w" else {"ask": c["ask"]} if c.get("ask") else {})) for c in cards]}
         for n, (title, _, cards) in enumerate(SD.passes(P), 1)]
    G = {k: gdata(P) for k, _, P in SEEDS}
    gcnt, ccnt = SD.counts(), SD.counts(SC.PASSES)
    gchips = "".join(f'<div class="wd-chips sdg-chips" role="group" aria-label="Passes in the drill, {name.lower()}" data-seed="{k}"{"" if k == "dog" else " hidden"}>' + "".join(
        f'<button type="button" class="wd-chip" data-g="{n}" aria-pressed="false" title="{html.escape(d)}"><b>{n}</b><span>{html.escape(title)}</span></button>'
        for n, (title, d, _) in enumerate(SD.passes(P), 1)) + "</div>" for k, name, P in SEEDS)
    def gtable(n, title, d, cards, pre=""):
        kind = {"w": "New word", "s": "Read", "q": "Ask and answer", "t": "Talk", "c": "Copy", "r": "Write"}
        def cell(c):
            if c["k"] == "w": return f'{html.escape(c["s"][0])} <b>{html.escape(c["s"][1])}</b>'
            if c.get("ask"): return f'{html.escape(c["s"][0])}<br>{html.escape(c["s"][1])}<br><i>{html.escape(c["ask"])}</i>'
            if c["k"] in "qc": return f'{html.escape(c["s"][0])}<br>{html.escape(c["s"][1])}'
            return html.escape(c["s"])
        body = "".join(f'<tr><th scope="row">{kind[c["k"]]}</th><td>{cell(c)}{" &#9733;" if c.get("star") else ""}</td><td>{html.escape(c["n"])}</td></tr>' for c in cards)
        return (f'<h3 id="pass-{pre}{n}">Pass {n}: {html.escape(title)}</h3><p class="sub">{html.escape(d)}</p>'
                f'<div class="sd-scroll"><table class="tm-tbl sd-tbl sd-gtbl"><thead><tr><th scope="col">Card</th><th scope="col">What the learner sees</th><th scope="col">What is new</th></tr></thead><tbody>{body}</tbody></table></div>')
    gtables = "".join(gtable(n, *x) for n, x in enumerate(SD.passes(), 1))
    ctables = "".join(gtable(n, *x, pre="c-") for n, x in enumerate(SD.passes(SC.PASSES), 1))
    LW = ladder_words()
    for lad in LADDERS:
        assert lad["main"][0][0] == lad["k"] and all(0 <= at < len(lad["main"]) and k in SIDES and all(c for _, c in rs) for k, at, rs in lad["sides"]), lad["k"]
    order = check_order()
    assert not order, "sentence drill, easiest to hardest: " + "; ".join(order)
    for lad in LADDERS:
        assert len(QA[lad["k"]]) == len(lad["main"]) and all(qs and qs[0][1] is None and all(a for _, a in qs[1:]) for qs in QA[lad["k"]]), lad["k"]
    L = [{"k": lad["k"], "m": [[sent, ch, [[q, a or sent] for q, a in qs]] for (sent, ch), qs in zip(lad["main"], QA[lad["k"]])], "sides": [{"key": k, "name": SIDES[k][0], "tag": SIDES[k][2], "at": at, "r": rs} for k, at, rs in lad["sides"]]} for lad in LADDERS]
    lchips = "".join(f'<button type="button" class="wd-chip" data-l="{i}" aria-pressed="false" title="Words up to step {need}"><b>{i + 1}</b><span>{html.escape(lad["k"])}</span></button>'
                     for i, (lad, (need, off)) in enumerate(zip(LADDERS, LW)))
    show = lambda sent: " &nbsp; ".join(html.escape(x) for x in sent) if isinstance(sent, tuple) else html.escape(sent)
    def ltable(i, lad, need, off):
        nw = lambda sent: len(re.findall(r"[A-Za-z’']+", " ".join(sent) if isinstance(sent, tuple) else sent))
        row = lambda lab, sent, ch, m="": f'<tr><th scope="row">{lab}</th><td>{show(sent)}</td><td>{m}</td><td>{nw(sent)}</td><td>{html.escape(ch)}</td></tr>'
        asks = lambda qs: "".join(f'<span class="sd-q">{html.escape(q)}' + (f' <i>{html.escape(a)}</i>' if a else "") + '</span>' for q, a in qs)
        body = "".join(f'<tr><th scope="row">{j}</th><td>{show(sent)}{asks(qs)}</td><td>{lv}</td><td>{nw(sent)}</td><td>{html.escape(ch)}</td></tr>' for j, ((sent, ch), qs, lv) in enumerate(zip(lad["main"], QA[lad["k"]], lad["lv"])))
        for k, at, rs in lad["sides"]:
            name, what, tag = SIDES[k]
            body += f'<tr class="sd-br"><td colspan="5">{name}, from rung {at}: {what}</td></tr>'
            body += "".join(row(f"{at}{chr(97 + j)}" if not tag else f"{tag}{j + 1}", sent, ch, f"{parts_count(sent)} parts" if k == "parts" else "") for j, (sent, ch) in enumerate(rs))
        words = f"Words up to step {need}." + (f" Not on the path yet: {', '.join(off)}." if off else "")
        return (f'<h3 id="ladder-{i + 1}">Ladder {i + 1}: {html.escape(lad["k"])}</h3><p class="sub">{words}</p>'
                f'<div class="sd-tbl"><table><thead><tr><th scope="col">Rung</th><th scope="col">Sentence</th><th scope="col">Level</th><th scope="col">Words</th><th scope="col">What changes</th></tr></thead><tbody>{body}</tbody></table></div>')
    ltables = "".join(ltable(i, lad, *lw) for i, (lad, lw) in enumerate(zip(LADDERS, LW)))
    nrung = sum(len(lad["main"]) + sum(len(rs) for _, _, rs in lad["sides"]) for lad in LADDERS)
    chips = "".join(f'<button type="button" class="wd-chip" data-n="{n}" aria-pressed="false" title="{html.escape(d)}"><b>{n}</b><span>{html.escape(t)}</span></button>'
                    for n, t, d, _ in LEVELS)
    seg = lambda key, label, opts: (f'<div class="wd-opt"><span class="wd-lab" aria-hidden="true">{label}</span><div class="seg" role="radiogroup" aria-label="{label}">' + "".join(
        f'<button type="button" role="radio" aria-checked="false" data-{key}="{v}">{t}</button>' for v, t in opts) + "</div></div>")
    rows = "".join(f'<tr><th scope="row">{n}</th><td>{html.escape(t)}</td><td>{html.escape(d)}</td><td><i>{html.escape(ss[0])}</i></td></tr>' for n, t, d, ss in LEVELS)
    nsent = sum(len(ss) for *_, ss in LEVELS)
    inner = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="progressions.html">Steps</a> &middot; Sentence drill</p>
<h1>Sentence drill</h1>
<p class="lead">Sentences to read aloud, from the simplest kind to the most built-up. The words stay easy. The sentence is what gets harder.</p>
</div></section>
<section class="about sdg" aria-labelledby="sdg-h"><div class="wrap">
<h2 id="sdg-h">A man and a dog</h2>
<p class="sub">Two doers, one action and one describing word, grown from single sounds to the longest sentence. Each new word comes in by its sounds first.</p>
<div class="tm-set wd-set" role="group" aria-label="The set of words">
  {seg("seed", "Words", [("dog", "A man and a dog: run, happy"), ("cat", "A cat and a kid: sit, glad")])}
</div>
{gchips}
<div class="tm-set wd-set" role="group" aria-label="Settings for the passes">
  {seg("cards", "Cards", [("all", "All"), ("read", "Words and sentences"), ("ask", "Questions"), ("talk", "Talk and write")])}
</div>
<div class="wd-go-row"><button type="button" class="tm-go sdg-go">Drill</button><span class="sdg-n" aria-live="polite"></span></div>
<p class="sub t-only"><i>Words</i> changes the two doers, the action and the describing word together. Each set was written out and read line by line, and no other words can be put in. There are {len(SD.PASSES)} passes for a man and a dog and {len(SC.PASSES)} for a cat and a kid, in order from the easiest sentences to the hardest. Pick one pass or several. A learner who is still decoding <i>dog</i> and <i>man</i> can stay in the first passes and come round them again. The later passes are there for the teacher to read aloud, trace and talk about. The learner takes over more of the reading on each visit.</p>
<p class="sub t-only">A new word is decoded just before the first sentence that uses it, and then shown once on its own in plain letters. It comes up as its marks alone. Tap, or press Space, and the letters come in one sound at a time. A silent <i>e</i> comes in with the vowel it makes long. A word built from parts has its word sum in grey above. A squeezed word shows the two words it is made from, then itself. A question sits over its answer. A <i>Talk</i> card asks about the meaning. A <i>Copy</i> card gives a sentence and its other form to copy. The <i>Write</i> card shows the same pair and asks for one like it with a new actor. <i>Again</i> brings a card back later in the run.</p>
</div></section>
<section class="about sd" aria-labelledby="sd-h"><div class="wrap">
<h2 id="sd-h">Levels</h2>
<div class="wd-quick" role="group" aria-label="Choose levels"><button type="button" data-pick="0-2">Levels 0 to 2</button><button type="button" data-pick="3-5">3 to 5</button><button type="button" data-pick="6-7">6 and 7</button><button type="button" data-pick="0-7">All</button><button type="button" data-pick="">None</button></div>
<div class="wd-chips" role="group" aria-label="Levels in the drill">{chips}</div>
<div class="tm-set wd-set" role="group" aria-label="Drill settings">
  {seg("order", "Order", [("in", "Simplest first"), ("mix", "Shuffled")])}
  {seg("pace", "Pace", [("0", "By tap"), ("5000", "5 s"), ("8000", "8 s")])}
</div>
<div class="wd-go-row"><button type="button" class="tm-go sd-go">Drill</button><span class="wd-n" aria-live="polite"></span></div>
<div class="wd-tab" hidden><p class="wd-tsum"></p><div class="wd-tleft wd-left"></div><p><button type="button" class="wd-tgo">Drill the ones still to practise</button> <button type="button" class="wd-tclear">Clear this tab</button></p></div>
<p class="sub t-only">Choose the levels, then <b>Drill</b>. The learner reads each sentence aloud. <b>Again</b>, <b>Nearly</b> and <b>Got it</b> are the teacher&rsquo;s call on the reading (keys 1, 2, 3). A sentence rated Again comes back after a few cards. The end screen gives the time and the words read a minute, which includes the time taken to rate.</p>
<p class="sub t-only">The ratings are remembered in this tab until it is closed. They aren&rsquo;t saved anywhere else, and the drill takes no names.</p>
</div></section>
<section class="about sdl" aria-labelledby="sdl-h"><div class="wrap">
<h2 id="sdl-h">Ladders</h2>
<p class="sub">One short sentence grows a rung at a time, from the easiest kind to the hardest.</p>
<div class="wd-chips" role="group" aria-label="Ladders in the drill">{lchips}</div>
<div class="tm-set wd-set" role="group" aria-label="Ladder settings">
  {seg("rungs", "Rungs", [("main", "Structure"), ("parts", "Word parts"), ("time", "Time"), ("be", "Is, was, were"), ("ask", "Ask and answer"), ("do", "Do and not"), ("all", "All")])}
  {seg("labels", "Labels", [("off", "Off"), ("on", "On")])}
</div>
<div class="wd-go-row"><button type="button" class="tm-go sdl-go">Climb</button><span class="sdl-n" aria-live="polite"></span></div>
<p class="sub t-only"><i>Structure</i> climbs the main ladder through the eight levels in order. Each rung is shown under the question it answers, and a rung with two clauses has a question for each. The others are side ladders that hold the structure still. <i>Word parts</i> adds endings and prefixes. <i>Time</i> moves the verb through its forms, then adds has, have and had. <i>Is, was, were</i> gives the verb -ing and runs through is, are, was and were. <i>Ask and answer</i> shows a question over its answer, to read as a pair. <i>Do and not</i> puts does and did in front of the verb, then adds not. Ladders run in order and the pace is by tap.</p>
<p class="sub t-only">With <i>Labels</i> off, the top bar gives only the ladder and the rung. The learner reads the sentences and meets the grammar by using it. Nothing on the card names it. Turn them on to see what changes at each rung.</p>
</div></section>
<section class="about t-only" aria-labelledby="sd-l"><div class="wrap">
<h2 id="sd-l">The eight levels</h2>
<p class="sub">The levels are the revised Developmental Level scale (<a href="{SRC}">Covington, He, Brown, Naci and Brown 2006</a>), which revises a scale by Rosenberg and Abbeduto (1987). It sorts sentences by the order in which children come to say them. The names and descriptions in this table are our plain wording of the report&rsquo;s definitions, and the {nsent} sentences are ours.</p>
<div class="sd-tbl"><table><thead><tr><th scope="col">Level</th><th scope="col">Name here</th><th scope="col">What it is</th><th scope="col">One of its sentences</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="sub">The report says that only part of the order rests on what children have been seen to do. The rest was filled in by reasoning about grammar. So the order is a fair guide and has not been tested level by level.</p>
<h2 id="sd-simple">A man and a dog, pass by pass</h2>
<p class="sub">This part is Dante Wetherow&rsquo;s design. He wrote the sentences marked with a star and set out what the passes should do. The other lines fill in the steps between his, and are ours. He has not yet read every one.</p>
<p class="sub">A seed is two doers, one verb and one describing word: <i>a dog</i>, <i>a man</i>, <i>run</i> and <i>happy</i>. The passes take that one seed through the core of English grammar. The doers swap places and pieces move to the front and the back, so the same words come round many times. Every sentence is about the same run, so the meaning carries from card to card.</p>
<p class="sub">The aim is decoding in context, by sound and by word part. The grammar goes well past the early steps of the path, and that is meant. Nothing here tests how fast a learner reads.</p>
<p class="sub">There are {gcnt["w"]} new words, {gcnt["s"]} sentences, {gcnt["q"]} questions with answers, {gcnt["t"]} things to talk about and {gcnt["c"]} pairs to copy, each with a prompt to write one like it. The build checks that every word in a sentence has had its own card first. It also stops on a list of words that could be taken the wrong way.</p>
<p class="sub">A new word&rsquo;s card shows the word in the marks used on the rest of the pages, drawn from its Word walk. <i>Man&rsquo;s</i> has no marks yet and shows in plain letters. In two places his first wording was changed, and he kept the changes. The dog is <i>it</i>, so that <i>he</i> always means the man. And two doers joined by <i>and</i> take <i>have ever been</i>.</p>
<p class="sub">The research on rereading, on a teacher&rsquo;s model and on keeping meaning in the practice applies here too. It is set out for the levels above. No study we found tests one seed grown this way.</p>
{gtables}
<h2 id="sd-cat">A cat and a kid, pass by pass</h2>
<p class="sub">This second set is ours, written on 21 December 2026 after Dante chose its words: <i>a cat</i>, <i>a kid</i>, <i>sit</i> and <i>glad</i>. He has not yet read its lines. It follows the passes of a man and a dog, with five differences. The kid is <i>she</i>, so <i>she</i>, <i>her</i> and <i>she&rsquo;s</i> come in where the first set has <i>he</i>, <i>him</i> and <i>he&rsquo;s</i>. <i>Sit</i> and <i>glad</i> both double their last letter before an ending that begins with a vowel: <i>sitting</i>, <i>gladder</i>, <i>gladdest</i>. <i>Sit</i> does not go with <i>about</i>, <i>ahead</i> or <i>away</i>, so those three are left out. <i>Sit</i> takes no thing, so there is no pass like the one on the race. And <i>glad</i> has no form with <i>un-</i>, so <i>sad</i> stands across from it and the card for <i>an</i> is left out.</p>
<p class="sub">There are {ccnt["w"]} new words, {ccnt["s"]} sentences, {ccnt["q"]} questions with answers, {ccnt["t"]} things to talk about and {ccnt["c"]} pairs to copy. <i>Kid&rsquo;s</i> has no marks yet and shows in plain letters.</p>
{ctables}
<h2 id="sd-lad">The ladders, rung by rung</h2>
<p class="sub">The {nrung} rungs are ours. A frame at the front takes a comma and a frame at the end doesn&rsquo;t, so the comma shows that something was moved forward. Each pair of rungs with the same words in two places, such as rungs 1 and 2, lets a teacher hear which order reads more smoothly. The scale above rates both the same.</p>
<h3 id="sd-order">How the rungs are ordered from easiest to hardest</h3>
<p class="sub">Every Structure ladder climbs the same twelve rungs. Rungs 0 to 2 are level 0: the kernel, then a frame at the end, then the frame at the front. Rungs 3 to 9 take the framed sentence and add one kind of structure each, in the order of the levels from 1 to 6. The kinds do not pile up, so a rung can be shorter than the one before it and still sit higher. Rungs 10 and 11 are level 7, with two kinds and then three.</p>
<p class="sub">The tables give each rung its level and its number of words. A Word parts rung also gets a count of its endings and prefixes, made by a plain rule. The build stops if the levels of a ladder go down, or if the parts of a Word parts ladder go down. It also stops if the side ladders or the question words are out of order. Whether a rung is harder to read aloud has not been tested with learners.</p>
<p class="sub">The side ladders follow the order in which children come to use the small pieces of English grammar. Roger Brown followed three children and found that they mastered fourteen of these pieces in nearly the same order. The <a href="https://www.asha.org/practice-portal/clinical-topics/late-language-emergence/grammatical-morphemes-in-order-of-acquisition/">American Speech-Language-Hearing Association lists the order</a> from his 1973 book. First come -ing, <i>in</i>, <i>on</i>, plural -s, the irregular past and possessive &rsquo;s. Then come <i>is</i> as the main verb, <i>a</i> and <i>the</i>, past -ed and third person -s. Last come <i>does</i> and <i>has</i>, <i>is</i> as a helping verb, and the squeezed forms such as <i>it&rsquo;s</i>. We read the list on that page and did not read the book.</p>
<p class="sub">So the plural comes first on a Word parts ladder, and -ed comes after it. The Time ladders come before the ladder for is, are, was and were as helping verbs. Possessive &rsquo;s, <i>in</i>, <i>on</i>, <i>a</i> and <i>the</i> are in the sentences and are not drilled as contrasts.</p>
<p class="sub">A study of 21 more children found much the same order (<a href="https://consensus.app/papers/details/w:f9d7b5b4-ab2f-4ff6-82a8-80fecaba7f69/">de Villiers and de Villiers 1973</a>). Both studies found that the order followed how complex a piece is in meaning and grammar, and did not follow how often parents said it. A later study of three children found a low match with Brown&rsquo;s order (<a href="https://consensus.app/papers/details/w:d1223314-749b-40eb-a0cd-35fb53ced613/">James and Khan 1982</a>). The order is a tendency across children. One child may not follow it.</p>
<p class="sub">Learners of English as a second language show an order of their own. A pooling of twelve studies with 924 learners found that five things explain most of it (<a href="https://consensus.app/papers/details/w:209a4eda-fa27-42aa-bfd9-0a73e4a62cbd/">Goldschneider and DeKeyser 2001</a>). They are how easy a piece is to hear, how complex its meaning is, and how regular it is. The kind of word and how often it is heard count too. Later studies find that the first language shifts the order. Turkish learners were weakest on third person -s, <i>a</i> and <i>the</i>, and the irregular past, which Turkish lacks (<a href="https://consensus.app/papers/details/w:95e73e5c-1551-4c2c-9b13-e69085b63c64/">Akba&#351; and colleagues 2021</a>). The order holds for groups and may mean little for one learner (<a href="https://consensus.app/papers/details/w:597dc461-7b56-49a5-a1a2-85a46a12b07c/">Lowie and Verspoor 2015</a>).</p>
<p class="sub">Questions have their own order. Children as young as two turn <i>is</i> and <i>can</i> to the front without trouble. They make more mistakes when a question needs <i>does</i> or <i>did</i> (<a href="https://consensus.app/papers/details/w:7f9ab70d-d9ca-4b2a-a608-39215e82dea1/">Santelmann and colleagues 2002</a>; <a href="https://consensus.app/papers/details/w:785b46ca-9af9-45da-80a3-bfd6750e3f5f/">Rowland 2006</a>). Yes or no questions come out right more often than wh- questions, and <i>what</i> more often than <i>why</i> (<a href="https://consensus.app/papers/details/w:5edb3bef-bc93-48aa-a68d-1c1270801817/">Pozzan and Valian 2016</a>). Questions with not draw extra mistakes such as <i>What does she doesn&rsquo;t want?</i> (<a href="https://consensus.app/papers/details/w:aaeecedb-885d-45e7-b6c3-506fda9787d0/">Ambridge and Rowland 2009</a>).</p>
<p class="sub">So the question with <i>is</i> sits on the earlier ladder. Ask and answer runs yes or no, then who, what and which, then where and when, then why. Do and not comes last. These papers were read as abstracts. They report what children say. Using their order for reading aloud is our choice, and no study we found has tested it.</p>
<h3 id="sd-notes">Notes on the ladders</h3>
<p class="sub">Every Structure rung has a question for each of its clauses, shown in grey under the rung in the tables. The first question is answered by the whole sentence. Each further question is answered by one clause alone: <i>Why did the dog run?</i> <i>Because it got off its leash.</i> The part a rung adds is the part its new question asks for. A frame answers when or where, a because clause answers why, and a that clause answers which. When a frame or a clause moves, its question stays the same.</p>
<p class="sub">On a Time ladder the verb changes for time in one of two ways. In ladders 3 and 4 it takes -ed: <i>helps</i>, <i>helped</i>. In the others the vowel inside it changes: <i>sings</i>, <i>sang</i>, <i>sung</i>. Ladders 5 to 9 take one verb from each set on the page <a href="ablaut.html">What&rsquo;s that ablaut?</a> After has, have and had the verb is in its third form. After does and did it goes back to its first form: <i>The dog ran</i>, <i>Did the dog run?</i></p>
<p class="sub">The small verbs come in sets, and each ladder runs through them in the same order: has, have, had; is, are, was, were; does, did. <i>Is</i> can move to the front to ask a question. Other verbs need <i>does</i> or <i>did</i> to do it: <i>Is the bird singing?</i> and <i>Does the bird sing?</i></p>
<p class="sub">Rungs 5 and 6 of a Structure ladder are a pair. After <i>we see that</i> the verb keeps its ending: <i>we see that the girl helps</i>. Without <i>that</i> it goes back to its first form: <i>we see the girl help</i>.</p>
<p class="sub">On a Do and not ladder, does or did stands in front of the verb and the verb goes back to its first form. It does three jobs. It gives the sentence weight: <i>The bird does sing</i>. It carries not: <i>The bird does not sing</i>, squeezed into <i>doesn&rsquo;t</i>. And it asks: <i>Doesn&rsquo;t the bird sing?</i> That question shows doubt, and the answer with weight settles it. The last two rungs show that is and has carry not themselves: <i>The bird is not singing</i>.</p>
<p class="sub">On an Ask and answer ladder each question word is answered by a pointing word that starts with t-h. <i>What</i> and <i>which</i> are answered by <i>that</i> and <i>this</i>, <i>where</i> by <i>there</i>, and <i>when</i> by <i>then</i>. <i>Who</i> is answered by the doer, and <i>why</i> by <i>because</i>. The pairing is an old one in English, and matching the words this way is our teaching choice.</p>
<p class="sub">The ladders use words from later steps than the levels do, since words with more parts come late in the path. Each ladder says the highest step it needs and lists any word the path doesn&rsquo;t teach yet.</p>
<p class="sub">A learner reads the kernel again on every rung, so a smooth reading near the top owes something to that practice. For a cold reading of one kind of sentence, use the levels.</p>
{ltables}
<h2>What this drill does and doesn&rsquo;t do</h2>
<p class="sub">It is a fluency drill. It gives practice at reading longer sentences smoothly, and the teacher judges the reading. It does not check that the sentence was understood. A learner can read <i>The dog that ran is big</i> aloud and still not know which animal is big. To check, ask who did what.</p>
<p class="sub">Every word is from steps 1 to 14 of the path, or one of a few helpers ({", ".join(sorted(HELPERS))}). No sentence is longer than twelve words. That keeps the words from being the hard part.</p>
<p class="sub">The expected gain is small. A review of 40 studies of teaching sentence structure found small gains in understanding what is read (<a href="https://consensus.app/papers/details/w:ebe1715f-0b2f-4cdc-9ee5-e3ff07192934/">Park and colleagues 2026</a>, read as an abstract). Those studies taught structure and asked about meaning. Reading aloud by level, as here, was not what they tested.</p>
</div></section>
<div class="tm-drill wd-drill sd-drill" hidden role="dialog" aria-modal="true" aria-label="Sentence drill" tabindex="-1">
  <div class="tm-dbar"><span class="tm-count" aria-live="polite"></span><span class="wd-step"></span><span class="tm-clock"></span><button type="button" class="tm-close" aria-label="Stop the drill">&times;</button></div>
  <div class="tm-prog"><i></i></div>
  <div class="tm-card sd-card"></div>
  <div class="wd-rate" role="group" aria-label="How well was it read?"><button type="button" data-rate="r" class="wd-r">Again <kbd>1</kbd></button><button type="button" data-rate="y" class="wd-y">Nearly <kbd>2</kbd></button><button type="button" data-rate="g" class="wd-g">Got it <kbd>3</kbd></button></div>
  <div class="tm-end" hidden><p class="tm-sum"></p><div class="wd-left"></div><button type="button" class="tm-again">Again</button> <button type="button" class="tm-done">Done</button></div>
</div>
<script type="application/json" class="sdg-data">{json.dumps(G, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>
<script type="application/json" class="sdl-data">{json.dumps(L, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>
<script type="application/json" class="sd-data">{json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>
{JS}"""
    door_page("sentence-drill", "Sentence drill · Sounds and Words, Assembled",
              "Sentences to read aloud in eight levels, from the simple sentence to two kinds of embedding, with easy words throughout.", inner)
    print(f"wrote sentence-drill.html | {len(LEVELS)} levels, {nsent} sentences, every word from steps 1 to 14 or a helper")
    print(f"sentence drill, the dog and the man | {len(SD.PASSES)} passes, " + ", ".join(f"{v} {k}" for k, v in gcnt.items()))
    print(f"sentence drill ladders | {len(LADDERS)} ladders, {nrung} rungs | " + "; ".join(f"{lad['k']} step {need}" + (f" (off the path: {', '.join(off)})" if off else "") for lad, (need, off) in zip(LADDERS, LW)))


JS = """<script>(() => {
  const page = document.querySelector('.sd'); if (!page) return;
  const D = JSON.parse(document.querySelector('.sd-data').textContent);
  const chips = [...page.querySelectorAll('.wd-chip')];
  const get = (k, d) => { try { return localStorage.getItem('sdrill:' + k) || d; } catch (e) { return d; } };
  const put = (k, v) => { try { localStorage.setItem('sdrill:' + k, v); } catch (e) {} };
  const opt = { order: get('order', 'in'), pace: get('pace', '0') };
  const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]);
  const txt = s => Array.isArray(s) ? s.join(' ') : s;
  const mmss = ms => { const s = Math.round(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const chosen = () => chips.filter(c => c.getAttribute('aria-pressed') === 'true').map(c => +c.dataset.n);
  const count = () => { const n = D.filter(d => chosen().includes(d.n)).reduce((a, d) => a + d.s.length, 0); page.querySelector('.wd-n').textContent = n ? n + ' sentences' : 'Choose a level'; };
  const pick = ns => { chips.forEach(c => c.setAttribute('aria-pressed', ns.includes(+c.dataset.n))); put('levels', ns.join(',')); count(); };
  chips.forEach(c => c.addEventListener('click', () => { c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') !== 'true'); put('levels', chosen().join(',')); count(); }));
  page.querySelectorAll('[data-pick]').forEach(b => b.addEventListener('click', () => { const [a, z] = b.dataset.pick.split('-').map(Number); pick(b.dataset.pick === '' ? [] : D.map(d => d.n).filter(n => n >= a && n <= z)); }));
  page.querySelectorAll('.seg').forEach(g => { const btns = [...g.querySelectorAll('button')], key = Object.keys(btns[0].dataset)[0];
    const set = v => { opt[key] = v; put(key, v); btns.forEach(b => b.setAttribute('aria-checked', b.dataset[key] === v)); };
    btns.forEach(b => b.addEventListener('click', () => set(b.dataset[key]))); set(opt[key]); });
  const saved = get('levels', '0'); pick(saved ? saved.split(',').map(Number) : []);
  const m = location.hash.match(/^#level-(\\d)$/); if (m) pick([+m[1]]);

  const dr = document.querySelector('.sd-drill'), card = dr.querySelector('.sd-card'), end = dr.querySelector('.tm-end'), clock = dr.querySelector('.tm-clock');
  let deck = [], i = 0, t0 = 0, tick = null, beat = null, paused = false, marks = {}, mem = {}, words = 0;
  try { mem = JSON.parse(sessionStorage.getItem('sdrill:marks') || '{}'); } catch (e) { mem = {}; }
  const keep = () => { try { sessionStorage.setItem('sdrill:marks', JSON.stringify(mem)); } catch (e) {} tab(); };
  const left = all => { const by = {}, ord = {}; all.filter(x => x.r !== 'g').forEach(x => { (by[x.g] = by[x.g] || []).push('<span class="wd-' + x.r + '">' + esc(txt(x.s)) + '</span>'); ord[x.g] = x.o; });
    return Object.keys(by).sort((a, b) => ord[a] - ord[b]).map(g => '<p><b>' + esc(g) + '</b> ' + by[g].join(' ') + '</p>').join(''); };
  const tally = all => 'Got it: ' + all.filter(x => x.r === 'g').length + '. Nearly: ' + all.filter(x => x.r === 'y').length + '. Again: ' + all.filter(x => x.r === 'r').length + '.';
  function tab() {
    const box = page.querySelector('.wd-tab'), all = Object.values(mem);
    if (!all.length) { box.hidden = true; return; }
    box.hidden = false; box.querySelector('.wd-tsum').textContent = 'In this tab so far. ' + tally(all);
    const l = left(all); box.querySelector('.wd-tleft').innerHTML = l; box.querySelector('.wd-tgo').hidden = !l;
  }
  function items() {
    let out = []; D.filter(d => chosen().includes(d.n)).forEach(d => d.s.forEach(s => out.push({ g: 'Level ' + d.n, o: d.n, h: 'Level ' + d.n + ': ' + d.t, b: 'Level ' + d.n, s })));
    if (opt.order === 'mix') for (let k = out.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [out[k], out[j]] = [out[j], out[k]]; }
    return out;
  }
  // A new word in its marks, from its Word walk file (19 December 2026, Dante: "let the legomorphic notation carry
  // it ... maybe all the dots and swoops and vaults are there first, and then the first letter"). The marks show at
  // once and the letters come in one sound at a time, on a tap, Space or the right arrow. A silent e that sends a
  // vault comes in with the vowel it makes long. A squeezed word shows the words it is made from, then itself.
  const wcache = {}; let drawn = 0, more = null;
  const form = w => wcache[w] || (wcache[w] = fetch('walk/w-' + w.toLowerCase().replace(/[\u2019']/g, '_').replace(/[^a-z0-9_]+/g, '-').replace(/^-|-$/g, '') + '.json')
    .then(r => r.ok ? r.json() : null).then(r => r && r.forms && r.forms[0] || null).catch(() => { delete wcache[w]; return null; }));
  const svgOf = (f, w) => '<svg viewBox="0 0 ' + f.W + ' ' + f.H + '" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + esc(w) + ', marked">' + f.svg + '</svg>';
  function sounds(f, n) {                    // the letters of each sound, by their place in the word
    const d = (f.try && f.try.d) || [], g = d.map(([a, z]) => { const o = []; for (let k = a; k <= z; k++) o.push(k); return o; }), at = k => g.findIndex(x => x.includes(k));
    ((f.try && f.try.v) || []).forEach(([e, v]) => { if (at(e) < 0 && at(v) >= 0) g[at(v)].push(e); });
    for (let k = 0; k < n; k++) if (at(k) < 0) { let j = k - 1; while (j >= 0 && at(j) < 0) j--; (g[j >= 0 ? at(j) : 0] || (g[0] = [])).push(k); }
    return g.filter(x => x.length);
  }
  async function word(it, gen) {
    const box = card.querySelector('.sd-w'), w = it.s[1], plain = () => { box.textContent = w; box.classList.add('sd-plain'); };
    const [f, ...of] = await Promise.all([form(w)].concat((it.of || []).map(form)));
    if (gen !== drawn) return;
    if (!f) return plain();
    const whole = () => { box.innerHTML = svgOf(f, w); box.classList.remove('sd-pair'); };
    if (it.of && of.every(Boolean)) {         // the words it is squeezed from, then the squeezed word
      box.classList.add('sd-pair'); box.innerHTML = of.map((x, k) => svgOf(x, it.of[k])).join('');
      more = () => { whole(); box.classList.remove('in'); void box.offsetWidth; box.classList.add('in'); more = null; };
      return;
    }
    whole();
    const ts = [...box.querySelectorAll('g.nz5 > text')], g = sounds(f, ts.length); let k = 0;
    if (!g.length) return;
    ts.forEach(x => x.classList.add('sd-hid'));
    more = () => { g[k].forEach(j => ts[j] && ts[j].classList.remove('sd-hid')); if (++k >= g.length) more = null; };
  }
  function draw() {
    const it = deck[i], gen = ++drawn; more = null;
    dr.querySelector('.tm-count').textContent = (i + 1) + ' of ' + deck.length;
    dr.querySelector('.wd-step').textContent = opt.labels === 'on' ? it.h : (it.b || it.h);
    dr.querySelector('.tm-prog i').style.width = (100 * i / deck.length) + '%';
    const lines = Array.isArray(it.s) ? it.s : [it.s];
    card.innerHTML = it.w ? (it.sum ? '<p class="sd-s sd-u">' + esc(it.sum) + '</p>' : '') + '<div class="sd-s sd-w"></div>'
      : (it.tag ? '<p class="sd-tag">' + it.tag + '</p>' : '') + lines.map((x, k) => '<p class="sd-s' + (it.tag && !it.two ? ' sd-t' : k && !it.two ? ' sd-a' : '') + '">' + esc(x) + '</p>').join('') + (it.ask ? '<p class="sd-s sd-t sd-ask">' + esc(it.ask) + '</p>' : '');
    if (it.w) word(it, gen);
    card.classList.remove('in'); void card.offsetWidth; card.classList.add('in');
  }
  function next() { if (!end.hidden) return; if (!deck[i].again) words += txt(deck[i].s).split(/\\s+/).length; if (i + 1 >= deck.length) return finish(); i++; draw(); }
  function rate(r) {
    if (!end.hidden) return; const it = deck[i];
    const key = it.h + ' | ' + txt(it.s); marks[key] = { r, g: it.g, o: it.o, h: it.h, b: it.b, s: it.s, tag: it.tag, w: it.w, two: it.two, sum: it.sum, of: it.of, ask: it.ask }; mem[key] = marks[key]; keep();
    if (r !== 'g') deck.splice(Math.min(deck.length, i + (r === 'r' ? 4 : 9)), 0, Object.assign({}, it, { again: true }));
    next();
  }
  function back() { if (!end.hidden || i === 0) return; i--; draw(); }
  const stopBeat = () => { clearInterval(beat); beat = null; };
  function finish() {
    stopBeat(); clearInterval(tick); const ms = Date.now() - t0, all = Object.values(marks);
    let t = deck.length + (deck.length === 1 ? ' card' : ' cards') + ' in ' + mmss(ms) + ': ' + words + ' words, ' + Math.round(words / (ms / 60000)) + ' a minute.';
    if (all.length) t += ' ' + tally(all);
    end.querySelector('.tm-sum').textContent = t;
    const l = left(all); end.querySelector('.wd-left').innerHTML = l ? '<p>Still to practise:</p>' + l : '';
    card.innerHTML = ''; dr.classList.add('ended'); end.hidden = false; end.querySelector('.tm-again').focus();
  }
  function start(only) {
    deck = Array.isArray(only) ? only : items(); if (!deck.length) return;
    i = 0; words = 0; paused = false; marks = {}; dr.classList.remove('ended', 'paused'); end.hidden = true; dr.hidden = false; document.body.classList.add('tm-on');
    t0 = Date.now(); clearInterval(tick); tick = setInterval(() => { clock.textContent = mmss(Date.now() - t0); }, 250); clock.textContent = '0:00';
    draw(); stopBeat(); if (+opt.pace && !deck[0].lad) beat = setInterval(() => { if (!paused) next(); }, +opt.pace); dr.focus({ preventScroll: true });
  }
  let from = null;
  function stop() { stopBeat(); clearInterval(tick); dr.hidden = true; document.body.classList.remove('tm-on'); (from || page.querySelector('.sd-go')).focus(); }
  page.querySelector('.sd-go').addEventListener('click', e => { from = e.currentTarget; last = null; start(); });
  // ladders: one kernel grown a rung at a time, in order; the top bar names the one change at each rung
  const lp = document.querySelector('.sdl'), L = JSON.parse(document.querySelector('.sdl-data').textContent), lchips = [...lp.querySelectorAll('.wd-chip')];
  let last = null;
  const lchosen = () => lchips.filter(c => c.getAttribute('aria-pressed') === 'true').map(c => +c.dataset.l);
  function rungs() {
    const out = [];
    lchosen().forEach(i => { const l = L[i], g = l.k.replace(/[.]$/, ''), o = 100 + i * 1000;
      const row = (lab, r, k) => out.push({ lad: true, g, o: o + k, h: g + ' \u00b7 ' + lab + ': ' + r[1], b: g + ' \u00b7 ' + lab, s: r[0] });
      if (opt.rungs === 'main' || opt.rungs === 'all') l.m.forEach((r, j) => r[2].forEach((qa, k) => row('rung ' + j, [qa, k ? 'a question for the next clause' : r[1]], j + k / 10)));
      l.sides.forEach((sd, n) => { if (opt.rungs !== sd.key && opt.rungs !== 'all') return;
        if (opt.rungs !== 'all') row('rung ' + sd.at, l.m[sd.at], 100 * (n + 1) - 1);
        sd.r.forEach((r, j) => row(sd.tag ? sd.name.charAt(0).toLowerCase() + sd.name.slice(1) + ' ' + (j + 1) : 'rung ' + sd.at + String.fromCharCode(97 + j), r, 100 * (n + 1) + j)); }); });
    return out;
  }
  const lcount = () => { const n = rungs().length; lp.querySelector('.sdl-n').textContent = n ? n + ' cards' : 'Choose a ladder'; };
  opt.rungs = get('rungs', 'main'); if (opt.rungs === 'both') opt.rungs = 'all';
  opt.labels = get('labels', 'off');
  lp.querySelectorAll('.seg').forEach(g => { const btns = [...g.querySelectorAll('button')], key = Object.keys(btns[0].dataset)[0];
    const set = v => { opt[key] = v; put(key, v); btns.forEach(b => b.setAttribute('aria-checked', b.dataset[key] === v)); lcount(); };
    btns.forEach(b => b.addEventListener('click', () => set(b.dataset[key]))); set(opt[key]); });
  const lpick = ns => { lchips.forEach(c => c.setAttribute('aria-pressed', ns.includes(+c.dataset.l))); put('ladders', ns.join(',')); lcount(); };
  lchips.forEach(c => c.addEventListener('click', () => { c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') !== 'true'); put('ladders', lchosen().join(',')); lcount(); }));
  const lsaved = get('ladders', '0'); lpick(lsaved ? lsaved.split(',').map(Number) : []);
  const lm = location.hash.match(/^#climb-([0-9])$/); if (lm) lpick([+lm[1] - 1]);
  lp.querySelector('.sdl-go').addEventListener('click', e => { from = e.currentTarget; last = rungs; start(rungs()); });
  // the dog and the man: one seed in passes; a card is a new word, a sentence, a question over its answer, or a talk or write card
  const gp = document.querySelector('.sdg'), GA = JSON.parse(document.querySelector('.sdg-data').textContent), gchips = [...gp.querySelectorAll('.wd-chip')];
  // (21 December 2026) the Words menu picks the set: a man and a dog, or a cat and a kid. Each set has its own passes.
  const SEEDN = { dog: 'A man and a dog', cat: 'A cat and a kid' }, seedOf = c => c.parentElement.dataset.seed, pkey = () => opt.seed === 'dog' ? 'passes' : 'passes-' + opt.seed;
  const gchosen = () => gchips.filter(c => seedOf(c) === opt.seed && c.getAttribute('aria-pressed') === 'true').map(c => +c.dataset.g);
  const gseed = () => { gp.querySelectorAll('.sdg-chips').forEach(d => { d.hidden = d.dataset.seed !== opt.seed; }); gp.querySelector('h2').textContent = SEEDN[opt.seed]; };
  const GK = { w: 'read', s: 'read', q: 'ask', t: 'talk', c: 'talk', r: 'talk' }, GT = { t: 'Talk', c: 'Copy', r: 'Write' };
  function grown() {
    const out = [], ls = gchosen(), G = GA[opt.seed], base = opt.seed === 'dog' ? 50000 : 80000;
    G.forEach(p => { if (!ls.includes(p.n)) return;
      p.c.forEach((c, j) => { if (opt.cards !== 'all' && opt.cards !== GK[c.k]) return;
        out.push({ lad: true, g: 'Pass ' + p.n, o: base + p.n * 100 + j, h: 'Pass ' + p.n + ' \u00b7 ' + p.t + ' \u00b7 ' + c.n, b: 'Pass ' + p.n + ' \u00b7 ' + p.t, s: c.s, tag: GT[c.k], w: c.k === 'w', two: c.k === 'c' || !!c.ask, sum: c.sum, of: c.of, ask: c.ask }); }); });
    return out;
  }
  const gcount = () => { const n = grown().length; gp.querySelector('.sdg-n').textContent = n ? n + ' cards' : 'Choose a pass'; };
  opt.cards = get('cards', 'all'); opt.seed = get('seed', 'dog'); if (!GA[opt.seed]) opt.seed = 'dog';
  gp.querySelectorAll('.seg').forEach(g => { const btns = [...g.querySelectorAll('button')], key = Object.keys(btns[0].dataset)[0];
    const set = v => { opt[key] = v; put(key, v); btns.forEach(b => b.setAttribute('aria-checked', b.dataset[key] === v)); if (key === 'seed') gseed(); gcount(); };
    btns.forEach(b => b.addEventListener('click', () => set(b.dataset[key]))); set(opt[key]); });
  gchips.forEach(c => c.addEventListener('click', () => { c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') !== 'true'); put(pkey(), gchosen().join(',')); gcount(); }));
  gchips.forEach(c => { const k = seedOf(c) === 'dog' ? 'passes' : 'passes-' + seedOf(c); c.setAttribute('aria-pressed', get(k, '1').split(',').filter(Boolean).map(Number).includes(+c.dataset.g)); }); gseed(); gcount();
  gp.querySelector('.sdg-go').addEventListener('click', e => { from = e.currentTarget; last = grown; start(grown()); });
  page.querySelector('.wd-tgo').addEventListener('click', () => start(Object.values(mem).filter(x => x.r !== 'g').sort((a, b) => a.o - b.o).map(x => ({ g: x.g, o: x.o, h: x.h, b: x.b, s: x.s, tag: x.tag, w: x.w, two: x.two, sum: x.sum, of: x.of, ask: x.ask }))));
  page.querySelector('.wd-tclear').addEventListener('click', () => { mem = {}; keep(); });
  tab();
  dr.querySelector('.wd-rate').addEventListener('click', e => { const b = e.target.closest('[data-rate]'); if (b) { e.stopPropagation(); rate(b.dataset.rate); } });
  dr.querySelector('.tm-close').addEventListener('click', e => { e.stopPropagation(); stop(); });
  dr.querySelector('.tm-done').addEventListener('click', e => { e.stopPropagation(); stop(); });
  dr.querySelector('.tm-again').addEventListener('click', e => { e.stopPropagation(); start(last ? last() : undefined); });
  dr.addEventListener('click', e => { if (e.target.closest('button')) return; if (more) more(); else if (beat) { paused = !paused; dr.classList.toggle('paused', paused); } else next(); });
  document.addEventListener('keydown', e => {
    if (dr.hidden) return;
    if (e.key === 'Escape') { stop(); return; }
    if (!end.hidden) return;
    if (e.key === '1') rate('r'); else if (e.key === '2') rate('y'); else if (e.key === '3') rate('g');
    else if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'Enter') { e.preventDefault(); if (more) more(); else next(); }
    else if (e.key === 'ArrowLeft') back();
  });
})();</script>"""

# These styles are also in build/site.css (the pages read that file); kept here beside the page they belong to.
CSS = """
.sd-card .sd-s { margin: 0 auto; max-width: 92vw; text-align: center; font-family: var(--body); font-size: clamp(2rem, min(6vw, 11vh), 6rem); line-height: 1.2; color: var(--ink); text-wrap: balance; }
.sd .wd-chips { grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); }
.sd-tbl { overflow-x: auto; }
.sd-tbl table { border-collapse: collapse; width: 100%; max-width: 980px; font-size: 0.95rem; }
.sd-tbl th, .sd-tbl td { text-align: left; vertical-align: top; padding: 8px 12px 8px 0; border-bottom: 1px solid var(--line); }
.sd-tbl thead th { font-weight: 500; color: var(--soft); }
.sd-card { gap: 2vh; }
.sd-tbl .sd-q { display: block; color: var(--soft); font-size: 0.9rem; margin-top: 2px; }
/* the Rungs toggle has six choices: it takes the whole row, each button as wide as its label, and wraps on a phone (18 December 2026) */
/* the dog and the man: pass chips, the card toggle on its own row, and the three extra kinds of card (19 December 2026) */
.sdg .wd-set { grid-template-columns: minmax(0, 1fr); }
.sdg .wd-set .seg { flex-wrap: wrap; width: fit-content; max-width: 100%; }
.sdg .wd-set .seg button { flex: 1 1 auto; white-space: nowrap; padding: 8px 16px; }
.sdg .wd-chips { grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); }
.sdg .sdg-chips[hidden] { display: none; }
.sd-gtbl th[scope="row"] { white-space: nowrap; font-weight: 400; color: var(--soft); }
.sd-card .sd-u { color: var(--soft); letter-spacing: .04em; }
.sd-card .sd-w { min-height: min(30vh, 42vw); }
.sd-card .sd-w svg { display: block; margin: 0 auto; height: min(30vh, 42vw); width: auto; max-width: 90vw; }
.sd-card .sd-w g.nz5 > text { transition: opacity .3s ease; }
.sd-card .sd-w text.sd-hid { opacity: 0; }
.sd-card .sd-w.sd-pair { display: flex; justify-content: center; align-items: center; gap: 3vw; flex-wrap: wrap; }
.sd-card .sd-w.sd-pair svg { height: min(24vh, 30vw); max-width: 44vw; margin: 0; }
.sd-card .sd-w.in { animation: sdw .35s ease; }
@keyframes sdw { from { opacity: 0; transform: scale(.96); } to { opacity: 1; transform: none; } }
@media (prefers-reduced-motion: reduce) { .sd-card .sd-w g.nz5 > text { transition: none; } .sd-card .sd-w.in { animation: none; } }
.sd-card .sd-t { font-size: clamp(1.5rem, min(4.2vw, 8vh), 3.6rem); }
.sd-card .sd-ask { color: var(--soft); margin-top: 1vh; }
.sd-card .sd-tag { margin: 0; font: 600 clamp(.9rem, 1.6vw, 1.3rem)/1 var(--ui, var(--body)); letter-spacing: .12em; text-transform: uppercase; color: var(--soft); }
.sdl .wd-set { grid-template-columns: minmax(0, 1fr); }
.sdl .wd-set .seg { flex-wrap: wrap; width: fit-content; max-width: 100%; }
.sdl .wd-set .seg button { flex: 1 1 auto; white-space: nowrap; padding: 8px 16px; }
.sd-drill { grid-template-columns: minmax(0, 1fr); }
.sd-drill .wd-step { flex: 1 1 0; }
.sd-drill .tm-count { white-space: nowrap; }
@media (max-width: 560px) { .sd-drill .wd-rate { gap: 6px; padding-inline: 8px; } .sd-drill .wd-rate button { min-width: 0; flex: 1 1 0; padding: 12px 6px; } .sd-drill .wd-rate kbd { display: none; } }
.sd-card .sd-a { color: var(--soft); }
.sd-tbl .sd-br td { color: var(--soft); font-style: italic; padding-top: 14px; }
.sdl .wd-chips { grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); }
.sd-drill .wd-step { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0; }
"""
