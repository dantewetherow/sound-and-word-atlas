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
     ["We will play if it is dry.", "I get wet when I swim.", "She ran home since it was late.", "Stop when the light is red.",
      "If you see the fox, yell.", "He sat still so the bird would stay.", "The dog will sit if you say so.",
      "When the bell rings, we go in."]),
    (6, "A long subject", "The clause comes before the main verb: it tells about the subject, or it is the subject.",
     ["The dog that ran is wet.", "The girl that has the kite is happy.", "The man that has the truck is late.",
      "To win the game would be fun.", "Swimming in the lake is fun.", "The frog that sat on the log went in.",
      "The cat that I fed is still with me.", "Running up the hill is hard at first."]),
    (7, "Two kinds at once", "Two of the earlier kinds in one sentence.",
     ["I hope to win when I play the game.", "I can see that the dog that ran is wet.", "We will stay if you want us to help.",
      "I wish that I had a dog that could swim.", "If the dog that ran gets wet, it will smell.",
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


LADDERS = [
    {"k": "The dog ran.",
     "main": [("The dog ran.", "the kernel"),
              ("The dog ran yesterday.", "a frame at the end: when"),
              ("Yesterday, the dog ran.", "the frame moved to the front"),
              ("Yesterday, the dog ran because it got off its leash.", "a reason clause at the end"),
              ("Yesterday, because it got off its leash, the dog ran.", "the clause moved to the front"),
              ("Yesterday, the dog that got off its leash ran.", "the clause now tells which dog"),
              ("Yesterday, the dog that got off its leash ran because the gate was open.", "a reason clause at the end again")],
     "sides": [("parts", 1, [("The dogs ran yesterday.", "dog + s"),
                             ("The dogs were running yesterday.", "run + ing, with were"),
                             ("The unleashed dogs were running yesterday.", "un + leash + ed"),
                             ("The unleashed dogs were running happily yesterday.", "happy + ly")]),
               ("time", 0, [("The dog runs.", "ran becomes runs: the vowel changes, for now"),
                            ("The dog has run.", "the third form, run, with has"),
                            ("The dogs have run.", "has becomes have, with dogs"),
                            ("The dog had run.", "has becomes had: before then")]),
               ("be", 0, _be('The dog', 'The dogs', 'run', 'running')),
               ("do", 0, _do('The dog', 'run', '', 'running', 'run', True)),
               ("ask", 0, _ask("Did", "the dog", "run", "", "The dog ran.", [
                   (("Which dog ran?", "That dog ran."), "which asks, that points"),
                   (("Where did the dog run?", "The dog ran there."), "where asks, there points"),
                   (("When did the dog run?", "The dog ran then."), "when asks, then points"),
                   (("Why did the dog run?", "The dog ran because it got off its leash."), "why asks, because answers")]))]},
    {"k": "The bird sings.",
     "main": [("The bird sings.", "the kernel"),
              ("The bird sings every day.", "a frame at the end: how often"),
              ("Every day, the bird sings.", "the frame moved to the front"),
              ("Every day, the bird sings when the sun is up.", "a time clause at the end"),
              ("Every day, when the sun is up, the bird sings.", "the clause moved to the front"),
              ("Every day, when the sun is up, the bird that sits by the gate sings.", "a clause that tells which bird")],
     "sides": [("parts", 1, [("The birds sing every day.", "bird + s, so sings loses its s"),
                             ("The birds are singing every day.", "sing + ing, with are"),
                             ("The birds are singing loudly every day.", "loud + ly")]),
               ("time", 0, [("The bird sang.", "sings becomes sang: the vowel changes, for time gone by"),
                            ("The bird has sung.", "the third form, sung, with has"),
                            ("The birds have sung.", "has becomes have, with birds"),
                            ("The bird had sung.", "has becomes had: before then")]),
               ("be", 0, _be('The bird', 'The birds', 'sing', 'singing')),
               ("do", 0, _do('The bird', 'sing', '', 'singing', 'sung')),
               ("ask", 0, _ask("Does", "the bird", "sing", "", "The bird sings.", [
                   (("Which bird sings?", "This bird sings."), "which asks, this points"),
                   (("Where does the bird sing?", "The bird sings there."), "where asks, there points"),
                   (("When does the bird sing?", "The bird sings then."), "when asks, then points")]))]},
    {"k": "The girl helps.",
     "main": [("The girl helps.", "the kernel"),
              ("The girl helps at home.", "a frame at the end: where"),
              ("At home, the girl helps.", "the frame moved to the front"),
              ("At home, the girl helps if she has time.", "a condition at the end"),
              ("At home, if she has time, the girl helps.", "the condition moved to the front"),
              ("At home, if she has time, the girl helps to feed the cat.", "to and a verb after helps"),
              ("At home, if she has time and she is not sleepy, the girl helps to feed the cat.", "the condition gets a second part")],
     "sides": [("parts", 1, [("The girls help at home.", "girl + s, so helps loses its s"),
                             ("The girls are helping at home.", "help + ing, with are"),
                             ("The girls are helpful at home.", "help + ful"),
                             ("The girls are unhelpful at home.", "un + help + ful")]),
               ("time", 0, [("The girl helped.", "help + ed, for time gone by: no vowel change"),
                            ("The girl has helped.", "the same form, helped, with has"),
                            ("The girls have helped.", "has becomes have, with girls"),
                            ("The girl had helped.", "has becomes had: before then")]),
               ("be", 0, _be('The girl', 'The girls', 'help', 'helping')),
               ("do", 0, _do('The girl', 'help', '', 'helping', 'helped')),
               ("ask", 0, _ask("Does", "the girl", "help", "", "The girl helps.", [
                   (("Who helps?", "The girl helps."), "who asks for the doer"),
                   (("Which girl helps?", "That girl helps."), "which asks, that points"),
                   (("Where does the girl help?", "The girl helps there."), "where asks, there points"),
                   (("When does the girl help?", "The girl helps then."), "when asks, then points")]))]},
    {"k": "Dad locks the gate.",
     "main": [("Dad locks the gate.", "the kernel"),
              ("Dad locks the gate at night.", "a frame at the end: when"),
              ("At night, Dad locks the gate.", "the frame moved to the front"),
              ("At night, Dad locks the gate before he goes to bed.", "a time clause at the end"),
              ("At night, before he goes to bed, Dad locks the gate.", "the clause moved to the front"),
              ("At night, before he goes to bed, Dad locks the gate that the dog can open.", "a clause that tells which gate"),
              ("At night, before he goes to bed, Dad locks the gate that the dog can open if it is not shut tight.", "a condition at the end")],
     "sides": [("parts", 0, [("Dad locked the gate.", "lock + ed in place of lock + s"),
                             ("Dad unlocked the gate.", "un + lock + ed"),
                             ("Dad was unlocking the gate.", "un + lock + ing, with was"),
                             ("Dad was unlocking the gates.", "gate + s")]),
               ("time", 0, [("Dad locked the gate.", "lock + ed, for time gone by: no vowel change"),
                            ("Dad has locked the gate.", "the same form, locked, with has"),
                            ("Dad had locked the gate.", "has becomes had: before then")]),
               ("be", 0, _be('Dad', None, 'lock', 'locking', ' the gate')),
               ("do", 0, _do('Dad', 'lock', ' the gate', 'locking', 'locked')),
               ("ask", 0, _ask("Does", "Dad", "lock", " the gate", "Dad locks the gate.", [
                   (("Who locks the gate?", "Dad locks the gate."), "who asks for the doer"),
                   (("What does Dad lock?", "Dad locks that gate."), "what asks, that points"),
                   (("Which gate does Dad lock?", "Dad locks this gate."), "which asks, this points"),
                   (("When does Dad lock the gate?", "Dad locks the gate then."), "when asks, then points")]))]},
    {"k": "She writes a note.",
     "main": [("She writes a note.", "the kernel"),
              ("She writes a note every day.", "a frame at the end: how often"),
              ("Every day, she writes a note.", "the frame moved to the front"),
              ("Every day, she writes a note when she gets home.", "a time clause at the end")],
     "sides": [("time", 0, [("She wrote a note.", "writes becomes wrote: the vowel changes, for time gone by"),
                            ("She has written a note.", "the third form, written, with has"),
                            ("They have written a note.", "has becomes have, with they"),
                            ("She had written a note.", "has becomes had: before then")]),
               ("be", 0, _be('She', 'They', 'write', 'writing', ' a note')),
               ("do", 0, _do('She', 'write', ' a note', 'writing', 'written')),
               ("ask", 0, _ask("Does", "she", "write", " a note", "She writes a note.", [
                   (("Who writes a note?", "She writes a note."), "who asks for the doer"),
                   (("What does she write?", "She writes that note."), "what asks, that points"),
                   (("When does she write a note?", "She writes a note then."), "when asks, then points")]))]},
    {"k": "The man speaks.",
     "main": [("The man speaks.", "the kernel"),
              ("The man speaks at lunch.", "a frame at the end: when"),
              ("At lunch, the man speaks.", "the frame moved to the front"),
              ("At lunch, the man speaks so we can plan the trip.", "a purpose clause at the end")],
     "sides": [("time", 0, [("The man spoke.", "speaks becomes spoke: the vowel changes, for time gone by"),
                            ("The man has spoken.", "the third form, spoken, with has"),
                            ("The men have spoken.", "has becomes have, with men"),
                            ("The man had spoken.", "has becomes had: before then")]),
               ("be", 0, _be('The man', 'The men', 'speak', 'speaking')),
               ("do", 0, _do('The man', 'speak', '', 'speaking', 'spoken')),
               ("ask", 0, _ask("Does", "the man", "speak", "", "The man speaks.", [
                   (("Who speaks?", "That man speaks."), "who asks, that points"),
                   (("Where does the man speak?", "The man speaks there."), "where asks, there points"),
                   (("When does the man speak?", "The man speaks then."), "when asks, then points")]))]},
    {"k": "The tree grows.",
     "main": [("The tree grows.", "the kernel"),
              ("The tree grows by the lake.", "a frame at the end: where"),
              ("By the lake, the tree grows.", "the frame moved to the front"),
              ("By the lake, the tree grows since it gets sun.", "a reason clause at the end")],
     "sides": [("time", 0, [("The tree grew.", "grows becomes grew: the vowel changes, for time gone by"),
                            ("The tree has grown.", "the third form, grown, with has"),
                            ("The trees have grown.", "has becomes have, with trees"),
                            ("The tree had grown.", "has becomes had: before then")]),
               ("be", 0, _be('The tree', 'The trees', 'grow', 'growing')),
               ("do", 0, _do('The tree', 'grow', '', 'growing', 'grown')),
               ("ask", 0, _ask("Does", "the tree", "grow", "", "The tree grows.", [
                   (("Which tree grows?", "This tree grows."), "which asks, this points"),
                   (("Where does the tree grow?", "The tree grows there."), "where asks, there points")]))]},
    {"k": "He takes the path.",
     "main": [("He takes the path.", "the kernel"),
              ("He takes the path at night.", "a frame at the end: when"),
              ("At night, he takes the path.", "the frame moved to the front"),
              ("At night, he takes the path that runs by the lake.", "a clause that tells which path")],
     "sides": [("time", 0, [("He took the path.", "takes becomes took: the vowel changes, for time gone by"),
                            ("He has taken the path.", "the third form, taken, with has"),
                            ("They have taken the path.", "has becomes have, with they"),
                            ("He had taken the path.", "has becomes had: before then")]),
               ("be", 0, _be('He', 'They', 'take', 'taking', ' the path')),
               ("do", 0, _do('He', 'take', ' the path', 'taking', 'taken')),
               ("ask", 0, _ask("Does", "he", "take", " the path", "He takes the path.", [
                   (("What does he take?", "He takes that path."), "what asks, that points"),
                   (("Which path does he take?", "He takes this path."), "which asks, this points"),
                   (("When does he take the path?", "He takes the path then."), "when asks, then points")]))]},
    {"k": "The cat eats the fish.",
     "main": [("The cat eats the fish.", "the kernel"),
              ("The cat eats the fish at night.", "a frame at the end: when"),
              ("At night, the cat eats the fish.", "the frame moved to the front"),
              ("At night, the cat eats the fish that sat by the dish.", "a clause that tells which fish")],
     "sides": [("time", 0, [("The cat ate the fish.", "eats becomes ate: the vowel changes, for time gone by"),
                            ("The cat has eaten the fish.", "the third form, eaten, with has"),
                            ("The cats have eaten the fish.", "has becomes have, with cats"),
                            ("The cat had eaten the fish.", "has becomes had: before then")]),
               ("be", 0, _be('The cat', 'The cats', 'eat', 'eating', ' the fish')),
               ("do", 0, _do('The cat', 'eat', ' the fish', 'eating', 'eaten')),
               ("ask", 0, _ask("Does", "the cat", "eat", " the fish", "The cat eats the fish.", [
                   (("What does the cat eat?", "The cat eats that fish."), "what asks, that points"),
                   (("Which cat eats the fish?", "This cat eats the fish."), "which asks, this points"),
                   (("When does the cat eat the fish?", "The cat eats the fish then."), "when asks, then points")]))]},
]
# A question for every clause of every Structure rung (18 December 2026, Dante: "Can we build a question and response
# for every clause or sentence?"; his answers: the Structure rungs, one question per clause, the question shown over
# its answer). The first question of a rung is answered by the whole rung, so the sentence is still read whole. Each
# further clause has its own question, answered by that clause alone. A rung's newest part is what its newest question
# asks for: a frame answers when or where, a because clause answers why, a that clause answers which.
# A moved frame or clause keeps its question: the answer is the same words in another order.
# kernel -> for each rung, [(question, answer or None for the whole rung)]
_w = lambda q: (q, None)
QA = {
    "The dog ran.": [
        [_w("What did the dog do?")], [_w("When did the dog run?")], [_w("When did the dog run?")],
        [_w("Did the dog run yesterday?"), ("Why did the dog run?", "Because it got off its leash.")],
        [_w("Did the dog run yesterday?"), ("Why did the dog run?", "Because it got off its leash.")],
        [_w("Did the dog run yesterday?"), ("Which dog ran?", "The dog that got off its leash.")],
        [_w("Did the dog run yesterday?"), ("Which dog ran?", "The dog that got off its leash."), ("Why did the dog run?", "Because the gate was open.")]],
    "The bird sings.": [
        [_w("What does the bird do?")], [_w("When does the bird sing?")], [_w("When does the bird sing?")],
        [_w("Does the bird sing every day?"), ("When does the bird sing?", "When the sun is up.")],
        [_w("Does the bird sing every day?"), ("When does the bird sing?", "When the sun is up.")],
        [_w("Does the bird sing every day?"), ("When does the bird sing?", "When the sun is up."), ("Which bird sings?", "The bird that sits by the gate.")]],
    "The girl helps.": [
        [_w("What does the girl do?")], [_w("Where does the girl help?")], [_w("Where does the girl help?")],
        [_w("Does the girl help at home?"), ("When does the girl help?", "If she has time.")],
        [_w("Does the girl help at home?"), ("When does the girl help?", "If she has time.")],
        [_w("Does the girl help at home?"), ("When does the girl help?", "If she has time."), ("What does the girl help to do?", "To feed the cat.")],
        [_w("Does the girl help at home?"), ("When does the girl help?", "If she has time and she is not sleepy."), ("What does the girl help to do?", "To feed the cat.")]],
    "Dad locks the gate.": [
        [_w("What does Dad do?")], [_w("When does Dad lock the gate?")], [_w("When does Dad lock the gate?")],
        [_w("Does Dad lock the gate at night?"), ("When does Dad lock the gate?", "Before he goes to bed.")],
        [_w("Does Dad lock the gate at night?"), ("When does Dad lock the gate?", "Before he goes to bed.")],
        [_w("Does Dad lock the gate at night?"), ("When does Dad lock the gate?", "Before he goes to bed."), ("Which gate does Dad lock?", "The gate that the dog can open.")],
        [_w("Does Dad lock the gate at night?"), ("When does Dad lock the gate?", "Before he goes to bed."), ("Which gate does Dad lock?", "The gate that the dog can open."),
         ("When can the dog open the gate?", "If it is not shut tight.")]],
    "She writes a note.": [
        [_w("What does she do?")], [_w("When does she write a note?")], [_w("When does she write a note?")],
        [_w("Does she write a note every day?"), ("When does she write a note?", "When she gets home.")]],
    "The man speaks.": [
        [_w("What does the man do?")], [_w("When does the man speak?")], [_w("When does the man speak?")],
        [_w("Does the man speak at lunch?"), ("Why does the man speak?", "So we can plan the trip.")]],
    "The tree grows.": [
        [_w("What does the tree do?")], [_w("Where does the tree grow?")], [_w("Where does the tree grow?")],
        [_w("Does the tree grow by the lake?"), ("Why does the tree grow?", "Since it gets sun.")]],
    "He takes the path.": [
        [_w("What does he do?")], [_w("When does he take the path?")], [_w("When does he take the path?")],
        [_w("Does he take the path at night?"), ("Which path does he take?", "The path that runs by the lake.")]],
    "The cat eats the fish.": [
        [_w("What does the cat do?")], [_w("When does the cat eat the fish?")], [_w("When does the cat eat the fish?")],
        [_w("Does the cat eat the fish at night?"), ("Which fish does the cat eat?", "The fish that sat by the dish.")]],
}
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
    LW = ladder_words()
    for lad in LADDERS:
        assert lad["main"][0][0] == lad["k"] and all(0 <= at < len(lad["main"]) and k in SIDES and all(c for _, c in rs) for k, at, rs in lad["sides"]), lad["k"]
    for lad in LADDERS:
        assert len(QA[lad["k"]]) == len(lad["main"]) and all(qs and qs[0][1] is None and all(a for _, a in qs[1:]) for qs in QA[lad["k"]]), lad["k"]
    L = [{"k": lad["k"], "m": [[sent, ch, [[q, a or sent] for q, a in qs]] for (sent, ch), qs in zip(lad["main"], QA[lad["k"]])], "sides": [{"key": k, "name": SIDES[k][0], "tag": SIDES[k][2], "at": at, "r": rs} for k, at, rs in lad["sides"]]} for lad in LADDERS]
    lchips = "".join(f'<button type="button" class="wd-chip" data-l="{i}" aria-pressed="false" title="Words up to step {need}"><b>{i + 1}</b><span>{html.escape(lad["k"])}</span></button>'
                     for i, (lad, (need, off)) in enumerate(zip(LADDERS, LW)))
    show = lambda sent: " &nbsp; ".join(html.escape(x) for x in sent) if isinstance(sent, tuple) else html.escape(sent)
    def ltable(i, lad, need, off):
        row = lambda lab, sent, ch: f'<tr><th scope="row">{lab}</th><td>{show(sent)}</td><td>{html.escape(ch)}</td></tr>'
        asks = lambda qs: "".join(f'<span class="sd-q">{html.escape(q)}' + (f' <i>{html.escape(a)}</i>' if a else "") + '</span>' for q, a in qs)
        body = "".join(f'<tr><th scope="row">{j}</th><td>{show(sent)}{asks(qs)}</td><td>{html.escape(ch)}</td></tr>' for j, ((sent, ch), qs) in enumerate(zip(lad["main"], QA[lad["k"]])))
        for k, at, rs in lad["sides"]:
            name, what, tag = SIDES[k]
            body += f'<tr class="sd-br"><td colspan="3">{name}, from rung {at}: {what}</td></tr>'
            body += "".join(row(f"{at}{chr(97 + j)}" if not tag else f"{tag}{j + 1}", sent, ch) for j, (sent, ch) in enumerate(rs))
        words = f"Words up to step {need}." + (f" Not on the path yet: {', '.join(off)}." if off else "")
        return (f'<h3 id="ladder-{i + 1}">Ladder {i + 1}: {html.escape(lad["k"])}</h3><p class="sub">{words}</p>'
                f'<div class="sd-tbl"><table><thead><tr><th scope="col">Rung</th><th scope="col">Sentence</th><th scope="col">The one change</th></tr></thead><tbody>{body}</tbody></table></div>')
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
<p class="sub">One short sentence grows a rung at a time. Each rung is the one before it with one change.</p>
<div class="wd-chips" role="group" aria-label="Ladders in the drill">{lchips}</div>
<div class="tm-set wd-set" role="group" aria-label="Ladder settings">
  {seg("rungs", "Rungs", [("main", "Structure"), ("parts", "Word parts"), ("time", "Time"), ("be", "Is, was, were"), ("do", "Do and not"), ("ask", "Ask and answer"), ("all", "All")])}
</div>
<div class="wd-go-row"><button type="button" class="tm-go sdl-go">Climb</button><span class="sdl-n" aria-live="polite"></span></div>
<p class="sub t-only"><i>Structure</i> climbs the main ladder: the words stay and the sentence is built up, with a frame, then a clause, then the clause moved. Each rung is shown under the question it answers, and a rung with two clauses has a question for each. The other three are side ladders that hold the structure still. <i>Word parts</i> adds endings and prefixes. <i>Time</i> moves the verb through its forms, then adds has, have and had. <i>Is, was, were</i> gives the verb -ing and runs through is, are, was and were. <i>Do and not</i> puts does and did in front of the verb, then adds not. <i>Ask and answer</i> shows a question over its answer, to read as a pair. The top bar names the change at each rung. Ladders run in order and the pace is by tap.</p>
</div></section>
<section class="about t-only" aria-labelledby="sd-l"><div class="wrap">
<h2 id="sd-l">The eight levels</h2>
<p class="sub">The levels are the revised Developmental Level scale (<a href="{SRC}">Covington, He, Brown, Naci and Brown 2006</a>), which revises a scale by Rosenberg and Abbeduto (1987). It sorts sentences by the order in which children come to say them. The names and descriptions in this table are our plain wording of the report&rsquo;s definitions, and the {nsent} sentences are ours.</p>
<div class="sd-tbl"><table><thead><tr><th scope="col">Level</th><th scope="col">Name here</th><th scope="col">What it is</th><th scope="col">One of its sentences</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="sub">The report says that only part of the order rests on what children have been seen to do. The rest was filled in by reasoning about grammar. So the order is a fair guide and has not been tested level by level.</p>
<h2 id="sd-lad">The ladders, rung by rung</h2>
<p class="sub">The {nrung} rungs are ours. A frame at the front takes a comma and a frame at the end doesn&rsquo;t, so the comma shows that something was moved forward. Each pair of rungs with the same words in two places, such as rungs 1 and 2, lets a teacher hear which order reads more smoothly. The scale above rates both the same.</p>
<p class="sub">Every Structure rung has a question for each of its clauses, shown in grey under the rung in the tables. The first question is answered by the whole sentence. Each further question is answered by one clause alone: <i>Why did the dog run?</i> <i>Because it got off its leash.</i> The part a rung adds is the part its new question asks for. A frame answers when or where, a because clause answers why, and a that clause answers which. When a frame or a clause moves, its question stays the same.</p>
<p class="sub">On a Time ladder the verb changes for time in one of two ways. In ladders 3 and 4 it takes -ed: <i>helps</i>, <i>helped</i>. In the others the vowel inside it changes: <i>sings</i>, <i>sang</i>, <i>sung</i>. Ladders 5 to 9 take one verb from each set on the page <a href="ablaut.html">What&rsquo;s that ablaut?</a> After has, have and had the verb is in its third form. After does and did it goes back to its first form: <i>The dog ran</i>, <i>Did the dog run?</i></p>
<p class="sub">The small verbs come in sets, and each ladder runs through them in the same order: has, have, had; is, are, was, were; does, did. <i>Is</i> can move to the front to ask a question. Other verbs need <i>does</i> or <i>did</i> to do it: <i>Is the bird singing?</i> and <i>Does the bird sing?</i></p>
<p class="sub">On a Do and not ladder, does or did stands in front of the verb and the verb goes back to its first form. It does three jobs. It gives the sentence weight: <i>The bird does sing</i>. It carries not: <i>The bird does not sing</i>, squeezed into <i>doesn&rsquo;t</i>. And it asks: <i>Doesn&rsquo;t the bird sing?</i> That question shows doubt, and the answer with weight settles it. The last two rungs show that is and has carry not themselves: <i>The bird is not singing</i>.</p>
<p class="sub">On an Ask and answer ladder each question word is answered by a pointing word that starts with t-h. <i>What</i> and <i>which</i> are answered by <i>that</i> and <i>this</i>, <i>where</i> by <i>there</i>, and <i>when</i> by <i>then</i>. <i>Who</i> is answered by the doer, and <i>why</i> by <i>because</i>. The pairing is an old one in English, and matching the words this way is our teaching choice.</p>
<p class="sub">The ladders use words from later steps than the levels do, since words with more parts come late in the path. Each ladder says the highest step it needs and lists any word the path doesn&rsquo;t teach yet.</p>
<p class="sub">A learner reads the kernel again on every rung, so a smooth reading near the top owes something to that practice. For a cold reading of one kind of sentence, use the levels.</p>
{ltables}
<h2>What this drill does and doesn&rsquo;t do</h2>
<p class="sub">It is a fluency drill. It gives practice at reading longer sentences smoothly, and the teacher judges the reading. It does not check that the sentence was understood. A learner can read <i>The dog that ran is wet</i> aloud and still not know which animal is wet. To check, ask who did what.</p>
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
<script type="application/json" class="sdl-data">{json.dumps(L, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>
<script type="application/json" class="sd-data">{json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>
{JS}"""
    door_page("sentence-drill", "Sentence drill · Sounds and Words, Assembled",
              "Sentences to read aloud in eight levels, from the simple sentence to two kinds of embedding, with easy words throughout.", inner)
    print(f"wrote sentence-drill.html | {len(LEVELS)} levels, {nsent} sentences, every word from steps 1 to 14 or a helper")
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
    let out = []; D.filter(d => chosen().includes(d.n)).forEach(d => d.s.forEach(s => out.push({ g: 'Level ' + d.n, o: d.n, h: 'Level ' + d.n + ': ' + d.t, s })));
    if (opt.order === 'mix') for (let k = out.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [out[k], out[j]] = [out[j], out[k]]; }
    return out;
  }
  function draw() {
    const it = deck[i];
    dr.querySelector('.tm-count').textContent = (i + 1) + ' of ' + deck.length;
    dr.querySelector('.wd-step').textContent = it.h;
    dr.querySelector('.tm-prog i').style.width = (100 * i / deck.length) + '%';
    card.innerHTML = Array.isArray(it.s) ? '<p class="sd-s">' + esc(it.s[0]) + '</p><p class="sd-s sd-a">' + esc(it.s[1]) + '</p>' : '<p class="sd-s">' + esc(it.s) + '</p>';
    card.classList.remove('in'); void card.offsetWidth; card.classList.add('in');
  }
  function next() { if (!end.hidden) return; if (!deck[i].again) words += txt(deck[i].s).split(/\\s+/).length; if (i + 1 >= deck.length) return finish(); i++; draw(); }
  function rate(r) {
    if (!end.hidden) return; const it = deck[i];
    const key = it.h + ' | ' + txt(it.s); marks[key] = { r, g: it.g, o: it.o, h: it.h, s: it.s }; mem[key] = marks[key]; keep();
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
      const row = (lab, r, k) => out.push({ lad: true, g, o: o + k, h: g + ' \u00b7 ' + lab + ': ' + r[1], s: r[0] });
      if (opt.rungs === 'main' || opt.rungs === 'all') l.m.forEach((r, j) => r[2].forEach((qa, k) => row('rung ' + j, [qa, k ? 'a question for the next clause' : r[1]], j + k / 10)));
      l.sides.forEach((sd, n) => { if (opt.rungs !== sd.key && opt.rungs !== 'all') return;
        if (opt.rungs !== 'all') row('rung ' + sd.at, l.m[sd.at], 100 * (n + 1) - 1);
        sd.r.forEach((r, j) => row(sd.tag ? sd.name.charAt(0).toLowerCase() + sd.name.slice(1) + ' ' + (j + 1) : 'rung ' + sd.at + String.fromCharCode(97 + j), r, 100 * (n + 1) + j)); }); });
    return out;
  }
  const lcount = () => { const n = rungs().length; lp.querySelector('.sdl-n').textContent = n ? n + ' cards' : 'Choose a ladder'; };
  opt.rungs = get('rungs', 'main'); if (opt.rungs === 'both') opt.rungs = 'all';
  lp.querySelectorAll('.seg button').forEach(b => { const set = v => { opt.rungs = v; put('rungs', v); lp.querySelectorAll('.seg button').forEach(x => x.setAttribute('aria-checked', x.dataset.rungs === v)); lcount(); };
    b.addEventListener('click', () => set(b.dataset.rungs)); if (b.dataset.rungs === opt.rungs) set(opt.rungs); });
  const lpick = ns => { lchips.forEach(c => c.setAttribute('aria-pressed', ns.includes(+c.dataset.l))); put('ladders', ns.join(',')); lcount(); };
  lchips.forEach(c => c.addEventListener('click', () => { c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') !== 'true'); put('ladders', lchosen().join(',')); lcount(); }));
  const lsaved = get('ladders', '0'); lpick(lsaved ? lsaved.split(',').map(Number) : []);
  const lm = location.hash.match(/^#climb-([0-9])$/); if (lm) lpick([+lm[1] - 1]);
  lp.querySelector('.sdl-go').addEventListener('click', e => { from = e.currentTarget; last = rungs; start(rungs()); });
  page.querySelector('.wd-tgo').addEventListener('click', () => start(Object.values(mem).filter(x => x.r !== 'g').sort((a, b) => a.o - b.o).map(x => ({ g: x.g, o: x.o, h: x.h, s: x.s }))));
  page.querySelector('.wd-tclear').addEventListener('click', () => { mem = {}; keep(); });
  tab();
  dr.querySelector('.wd-rate').addEventListener('click', e => { const b = e.target.closest('[data-rate]'); if (b) { e.stopPropagation(); rate(b.dataset.rate); } });
  dr.querySelector('.tm-close').addEventListener('click', e => { e.stopPropagation(); stop(); });
  dr.querySelector('.tm-done').addEventListener('click', e => { e.stopPropagation(); stop(); });
  dr.querySelector('.tm-again').addEventListener('click', e => { e.stopPropagation(); start(last ? last() : undefined); });
  dr.addEventListener('click', e => { if (e.target.closest('button')) return; if (beat) { paused = !paused; dr.classList.toggle('paused', paused); } else next(); });
  document.addEventListener('keydown', e => {
    if (dr.hidden) return;
    if (e.key === 'Escape') { stop(); return; }
    if (!end.hidden) return;
    if (e.key === '1') rate('r'); else if (e.key === '2') rate('y'); else if (e.key === '3') rate('g');
    else if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'Enter') { e.preventDefault(); next(); }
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
