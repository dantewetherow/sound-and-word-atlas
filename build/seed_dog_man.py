"""One seed, fully grown: a dog and his man, first called the dog and the man (19 December 2026, Dante Wetherow's design, given by voice and text).

He wrote the seed's landmark sentences himself ("The man. The dog ran. The man ran. The dog and the man ran. The dog
ran with the man ... Tomorrow, if they run more than today, the man and the dog will be happier than any man and any dog
has ever been because running makes men and dogs happy and maybe that will make them the happiest") and then set out
what the seed is for:
  - alternate the doers and flip the time word front and back, for repetition
  - every new word comes in by its sounds, so there is decoding at each step
  - take the verb through all its forms and the describing word through all its forms
  - take the sentence through questions, answers, not, all the modals, all the forms of be, the wh- words, and
    this, that, these, those, here, there, then
  - join two sentences, then because, if and so that, with no upper bound on how far it goes
  - meaning questions inside the drill; things to write; the teacher models what the learner can't yet decode
  - the grammar may run past the steps of the path; a learner can cycle the early passes
  - "maybe fluency isn't the goal. It's decoding", by sound and by word part, in context
It replaces the 1,080 generated simple sentences, which he took off the site the same day ("There's just way too much
risk for mom to have a wet mop"). Every line here is written out by hand, in passes ordered from the easiest sentences
to the hardest, as he asked. A star in the teacher table marks a sentence that is his.

Two of his wordings are changed: the dog is "it" where he wrote "he", so that "he" always means the man, and "have ever
been" stands where he wrote "has", since two things joined by and take have. He ruled on both the same day: "Your
grammatical corrections are good, please keep them." He also ruled that the splits are good, that a new word is shown
in the Legomorphic marks when it is sounded out, and that the passes not yet in (squeezed words, how many and how much,
was run, the man who ran) should be added.
"""
import re

# kinds of card: "w" a new word (its spelling units or its word sum over the word), "s" a sentence, "q" a question
# over its answer, "t" something to talk about, "c" a sentence and its other form to copy, "r" the prompt to write one like it
# (19 December 2026, Dante: "give the model and its alternation and prompt copy, then write your own with a new actor")
# A new word's card shows the word in its Legomorphic marks, and the letters come in one sound at a time. The first
# value is the word's split, kept for the teacher's table. Where it is a word sum (it has a +) the card shows it in
# grey above the marks. For a squeezed word, `of` names the words it is made from: the card shows those in their
# marks first, then the squeezed word (19 December 2026, Dante: "let the legomorphic notation carry it", "show all of
# the different words that are being contracted").
def W(units, word, note="", of=None):
    return {"k": "w", "s": (units, word), "n": note or "a new word", "sum": units if "+" in units else None, "of": of}
S = lambda text, note, star=False: {"k": "s", "s": text, "n": note, "star": star}
Q = lambda q, a, note, star=False: {"k": "q", "s": (q, a), "n": note, "star": star}
T = lambda text: {"k": "t", "s": text, "n": "talk about it"}
C = lambda model, turned: {"k": "c", "s": (model, turned), "n": "copy the sentence and its other form"}
OWN = {"k": "r", "s": "Write your own, with a new actor.", "n": "write one like it"}      # passes() puts the copy pair on this card too

PASSES = [
    # 19 December 2026, Dante: "Let's start it with a dog, a man. Then the first word is a, which is nice." The
    # kernel runs on a. The comes in the second pass, where his own first sentences sit, and one after it ("Could we
    # also add a dog, one dog, a man, one man ... one and a and an when it's necessary later on"). An waits for the
    # first describing word that begins with a vowel sound (unhappy).
    ("The kernel", "A doer and an action. The two doers swap places.", [
        W("a", "a"), W("d · o · g", "dog"), W("m · a · n", "man"), W("r · a · n", "ran"), W("a · n · d", "and"), W("w · i · th", "with"),
        S("A dog.", "a and a noun"), S("A man.", "the noun swapped"),
        S("A dog ran.", "doer and action"), S("A man ran.", "the doer swapped"),
        S("A dog and a man ran.", "and joins two doers"), S("A man and a dog ran.", "the two swap"),
        S("A dog ran with a man.", "the second doer moves into a with phrase"), S("A man ran with a dog.", "the two swap"),
        T("Who ran? Who ran with a dog?"), C("A dog ran with a man.", "A man ran with a dog."), OWN]),
    ("The dog, one dog", "The and one in the place of a.", [
        W("th · e", "the"),
        S("The dog.", "the: the one we know"), S("The man.", "the noun swapped", True),
        S("The dog ran.", "doer and action", True), S("The man ran.", "the doer swapped", True),
        S("The dog and the man ran.", "and joins two doers", True), S("The man and the dog ran.", "the two swap"),
        S("The dog ran with the man.", "the with phrase", True), S("The man ran with the dog.", "the two swap", True),
        S("The dog ran with a man.", "the for the one we know, a for a new one"), S("A dog ran with the man.", "the two swap"),
        W("one", "one"),
        S("One dog.", "one: a count"), S("One man.", "the noun swapped"),
        S("One dog ran.", "a doer with one"), S("One man ran.", "the doer swapped"),
        S("One dog ran with one man.", "one on both"), S("One man ran with a dog.", "one and a"),
        T("Is it a dog or the dog? How many men ran?"), C("The dog ran with the man.", "The man ran with the dog."), OWN]),
    ("A time word", "Today goes at the end, then at the front.", [
        W("to + day", "today"),
        S("The dog ran today.", "a time word at the end"), S("Today, the dog ran.", "the time word in front, with a comma"),
        S("The man ran today.", "the doer swapped"), S("Today, the man ran.", "in front again"),
        S("The man ran with the dog today.", "the with phrase and the time word", True), S("Today, the man ran with the dog.", "in front", True),
        S("Today, the dog and the man ran.", "two doers"), S("The dog and the man ran today.", "at the end"),
        T("When did the dog run?"), C("The man ran today.", "Today, the man ran."), OWN]),
    ("This, that, here, there, then", "Words that point.", [
        W("th · i · s", "this"), W("th · a · t", "that"),
        S("This dog ran.", "this points to the near one"), S("That man ran.", "that points to the far one"),
        S("This man ran with that dog.", "both"), S("That dog ran with this man.", "the two swap"),
        W("h · ere", "here"), W("th · ere", "there"),
        S("The dog ran here.", "here: this place"), S("The man ran there.", "there: that place"),
        S("The dog ran here and the man ran there.", "both places"),
        W("th · e · n", "then"),
        S("The dog ran. Then the man ran.", "then: next in time"), S("The man ran. Then the dog ran.", "the two swap"),
        W("dog + s", "dogs"), W("m · e · n", "men", "more than one man: the vowel changes"), W("th · e · se", "these"), W("th · o · se", "those"),
        S("These dogs ran.", "these: more than one, near"), S("Those men ran.", "those: more than one, far"),
        S("These men ran with those dogs.", "both"),
        S("One dog ran here. Those dogs ran there.", "one, then more than one"), S("A man ran. Then these men ran.", "a, then these"),
        T("Which dog ran? Point to this dog. Point to that dog."), C("This dog ran here.", "That dog ran there."), OWN]),
    # 19 December 2026, Dante: "I'd also like to work in a variety of forms like before, beyond, between, any other
    # morphological contractions of be plus ... a nice cluster of prepositions ... as a cluster with legomorphic
    # notation added to them." Seven be- words, each shown as be and its second part. Because joins them later.
    ("Before, behind, beside, between, below, beyond, beneath", "Place and time words that begin with be. Each is be and a second part.", [
        W("be + fore", "before"),
        S("The dog ran before the man.", "before: ahead of, in time or in place"), S("The man ran before the dog.", "the two swap"),
        W("be + hind", "behind"),
        S("The man ran behind the dog.", "behind: at the back of"), S("The dog ran behind the man.", "the two swap"),
        S("Behind the dog, the man ran.", "the phrase in front, with a comma"),
        W("be + side", "beside"),
        S("The dog ran beside the man.", "beside: at the side of"), S("The man ran beside the dog.", "the two swap"),
        W("be + tween", "between"),
        S("The dog ran between this man and that man.", "between: with one on each side"), S("The man ran between this dog and that dog.", "the doers swapped"),
        W("h · i · ll", "hill"), W("be + low", "below"),
        S("The dog ran below the hill.", "below: lower than"),
        W("be + yond", "beyond"),
        S("The man ran beyond the hill.", "beyond: on the far side of"), S("Beyond the hill, the dog ran with the man.", "the phrase in front"),
        W("tr · ee", "tree"), W("be + neath", "beneath"),
        S("The dog ran beneath the tree.", "beneath: under"), S("The man ran beneath that tree.", "the doer swapped, with that"),
        S("The dog ran before the man, beside the hill and beyond the tree.", "three phrases in a row"),
        T("Stand beside a friend. Stand behind a friend. Who is between you?"), C("The dog ran behind the man.", "The man ran behind the dog."), OWN]),
    # 19 December 2026, Dante: "I want to add the a- words." The sister cluster to the be- words. Five show as a and a
    # second part that is a word (a + cross). Above, about and among come in by their sounds, since bove, bout and
    # mong are not words a learner knows.
    ("Across, along, around, above, about, among, ahead, away", "Place words that begin with a.", [
        W("r · oa · d", "road"), W("a + cross", "across"),
        S("The dog ran across the road.", "across: from one side to the other"), S("The man ran across the road.", "the doer swapped"),
        W("a + long", "along"),
        S("The man ran along the road.", "along: following its length"), S("The dog ran along the road with the man.", "with the with phrase"),
        W("a + round", "around"),
        S("The dog ran around the tree.", "around: in a ring"), S("The man ran around the hill.", "the doer and the place swapped"),
        S("Around the tree, the dog ran.", "the phrase in front, with a comma"),
        W("a · b · o · ve", "above"),
        S("The dog ran above the road.", "above: higher than"), S("The man ran below the road.", "below, its other side"),
        W("a · b · ou · t", "about"),
        S("The dog ran about.", "about: here and there"), S("The dog ran about with the man.", "with the with phrase"),
        W("a · m · o · ng", "among"), W("tree + s", "trees"),
        S("The dog ran among the trees.", "among: in the middle of many"), S("The man ran among those dogs.", "the doer swapped, with those"),
        W("a + head", "ahead"),
        S("The dog ran ahead.", "ahead: in front"), S("The dog ran ahead of the man.", "of names who is behind"), S("The man ran ahead of the dog.", "the two swap"),
        W("a + way", "away"),
        S("The dog ran away.", "away: off from here"), S("The dog ran away. Then the man ran away.", "with then"),
        S("The dog ran ahead of the man, across the road and around the hill.", "three phrases in a row"),
        T("Walk around your chair. Who sits across from you? What is above you?"), C("The dog ran ahead of the man.", "The man ran ahead of the dog."), OWN]),
    ("Can, will, did", "A helper goes in front of the verb, and the verb goes back to run.", [
        W("r · u · n", "run"), W("c · a · n", "can"),
        S("The dog can run.", "can, and ran goes back to run"), S("The man can run.", "the doer swapped"),
        Q("Can the dog run?", "Yes, the dog can run.", "can moves to the front to ask"),
        W("w · i · ll", "will"),
        S("The man will run.", "will: time to come"),
        W("to + morrow", "tomorrow"),
        S("The dog will run tomorrow.", "a new time word at the end"), S("Tomorrow, the dog will run.", "in front"),
        Q("Will the man run tomorrow?", "Yes, the man will run tomorrow.", "will moves to the front"),
        W("d · i · d", "did"),
        S("The dog did run.", "did: it is so"),
        Q("Did the man run?", "Yes, the man did run.", "did moves to the front"),
        Q("Did the dog run with the man today?", "Yes, the dog ran with the man today.", "the answer goes back to ran"),
        T("Can a dog run? Can you run? Will you run tomorrow?"), C("The man will run.", "Will the man run?"), OWN]),
    ("Not", "Not goes after the helper.", [
        W("n · o · t", "not"),
        S("The man will not run.", "not after will"), S("The dog did not run.", "not after did"),
        W("can + not", "cannot", "can and not, written as one word"),
        S("The dog cannot run.", "not after can"),
        Q("Can the man run?", "No, the man cannot run.", "a question and its no"),
        Q("Will the dog run?", "No, the dog will not run.", "with will"),
        Q("Did the man run today?", "No, the man did not run today.", "with did"),
        S("The dog ran. The man did not run.", "one did and one did not"),
        T("Who did not run?"), C("The dog will run.", "The dog will not run."), OWN]),
    ("Could, should, would, may, might, must", "More helpers. Each says how sure, or how right, the action is.", [
        W("c · oul · d", "could"),
        S("The man could run.", "could: he was able to"), Q("Could the man run?", "Yes, the man could run.", "could moves to the front"),
        W("sh · oul · d", "should"),
        S("The dog should run.", "should: it is right to"), Q("Should the dog run?", "Yes, the dog should run.", "to the front", True),
        Q("Should the man run?", "Yes, the man should run.", "the doer swapped", True),
        W("w · oul · d", "would"),
        S("The man would run with the dog.", "would: he is willing"), Q("Would the man run with the dog?", "Yes, the man would run with the dog.", "to the front"),
        W("m · ay", "may"),
        S("The dog may run.", "may: it is allowed, or it is not sure"), Q("May the dog run?", "Yes, the dog may run.", "to the front"),
        W("m · igh · t", "might"),
        S("The man might run.", "might: it is not sure"),
        W("m · u · s · t", "must"),
        S("The dog must run.", "must: there is no choice"), Q("Must the dog run?", "Yes, the dog must run.", "to the front"),
        W("sh · a · ll", "shall"),
        Q("Shall the man run?", "The man shall run.", "shall: an older word for will"),
        S("The man could not run.", "not"), S("The dog should not run.", "the doer and the helper swapped"),
        S("The man might not run.", "with might"), S("The dog must not run there.", "with must and a place"),
        T("Should the dog run? Why? What must you do today?"), C("The man could run.", "Could the man run?"), OWN]),
    ("Runs, running", "The verb changes its own shape.", [
        W("run + s", "runs"),
        S("The dog runs.", "run + s: now, with one doer"), S("The man runs.", "the doer swapped"),
        S("The dog and the man run.", "two doers, so no -s"),
        W("n · ow", "now"),
        S("The dog runs now.", "now: at this time"),
        W("i · s", "is"), W("run + n + ing", "running"),
        S("The dog is running.", "run + n + ing, with is"), S("The man is running.", "the doer swapped"),
        W("are", "are"),
        S("The dog and the man are running.", "are for two", True),
        Q("Are the man and the dog running?", "Yes, the man and the dog are running.", "are moves to the front", True),
        Q("Is the dog running now?", "Yes, the dog is running now.", "is moves to the front"),
        W("w · a · s", "was"),
        S("The dog was running.", "was: before now"),
        W("w · ere", "were"),
        S("The dog and the man were running.", "were for two"),
        Q("Were the dog and the man running?", "Yes, the dog and the man were running.", "were moves to the front"),
        S("The dog is not running.", "not after is"), S("The man and the dog are not running.", "not after are"),
        W("b · e", "be"),
        S("The dog will be running tomorrow.", "will be"),
        T("What is the dog doing now? What will the man be doing tomorrow?"), C("The dog runs.", "The dog is running."), OWN]),
    ("Is, are, was, were, with happy", "The forms of be, with a describing word.", [
        W("h · a · pp · y", "happy"),
        S("The man is happy.", "is and a describing word"), S("The dog is happy.", "the doer swapped"),
        S("The man and the dog are happy.", "are for two"),
        Q("Is the man happy?", "Yes, the man is happy.", "is moves to the front"),
        Q("Are the dog and the man happy?", "Yes, the dog and the man are happy.", "are moves to the front"),
        S("The man was happy.", "was: before now"), S("The dog and the man were happy.", "were for two"),
        S("The man will be happy.", "will be"), S("The dog can be happy.", "can be"), S("The man should be happy.", "should be"),
        S("The man is not happy.", "not"), S("The dog was not happy.", "not after was"),
        # become, 19 December 2026 (Dante: "Add become to the be pass"): a be- word that does the work of is, with change in it
        W("be + come", "become"),
        S("The man will become happy.", "become: come to be"), S("The dog can become happy.", "with can"),
        W("become + s", "becomes"),
        S("The dog becomes happy.", "now, with one doer"),
        W("be + came", "became"),
        S("The man became happy.", "before now: the vowel changes"), S("The dog and the man became happy.", "two doers"),
        Q("Did the dog become happy?", "Yes, the dog became happy.", "did asks, and became goes back to become"),
        W("becom(e) + ing", "becoming", "become and -ing: the e drops"),
        S("The man is becoming happy.", "with is"),
        S("The happy man ran.", "the describing word moves in front of the doer"), S("The happy dog ran.", "the doer swapped"),
        S("The happy man ran with the happy dog.", "both"),
        T("Is the dog happy? How can you tell that a dog is happy?"), C("The dog is happy.", "The dog was happy."), OWN]),
    # 19 December 2026, Dante: "build the begin to run pass". A second verb joined by to: the seed had none.
    ("Begin to run", "One verb leads into another, joined by to.", [
        W("b · e · g · i · n", "begin"), W("t · o", "to"),
        S("The dog will begin to run.", "begin, then to, then the plain verb"), S("The man will begin to run.", "the doer swapped"),
        W("begin + s", "begins"),
        S("The dog begins to run.", "now, with one doer"), S("The man begins to run with the dog.", "with the with phrase"),
        W("b · e · g · a · n", "began"),
        S("The dog began to run.", "before now: the vowel changes"), S("Today, the man began to run.", "a time word in front"),
        Q("Did the dog begin to run?", "Yes, the dog began to run.", "did asks, and began goes back to begin"),
        S("The dog began running.", "running in place of to run"),
        W("w · a · nt", "want"), W("want + s", "wants"),
        S("The dog wants to run.", "want to"), S("The man wants to run with the dog.", "the doer swapped"),
        W("want + ed", "wanted"),
        S("The dog wanted to run.", "before now"), S("The man did not want to run.", "not, and wanted goes back to want"),
        Q("Did the man want to run?", "No, the man did not want to run.", "the question and its no"),
        W("l · i · ke", "like"), W("like + s", "likes"),
        S("The man and the dog like to run.", "like to, with two doers"), S("The dog likes to run.", "one doer, so like + s"), S("The man likes to run beside the dog.", "with a be- word"),
        W("tr · y", "try"), W("try + es", "tries", "try and -es: the y is written i"),
        S("The man will try to run.", "try to"), S("The dog tries to run ahead of the man.", "with an a- word"),
        W("try + ed", "tried", "try and -ed: the y is written i"),
        S("The man tried to run.", "before now"),
        S("The man wants to be happy.", "to be"), S("The dog wants to become happy.", "to become"),
        T("What do you want to do today? What do you like to do? What will you try to do?"), C("The dog runs.", "The dog wants to run."), OWN]),
    ("He, it, they, I, you, we", "Short words that stand for the doers.", [
        W("h · e", "he"),
        S("The man ran. He ran.", "he stands for the man"),
        W("i · t", "it"),
        S("The dog ran. It ran.", "it stands for the dog"),
        W("th · ey", "they"),
        S("The man and the dog ran. They ran.", "they stands for both"),
        W("h · i · m", "him"),
        S("The dog ran with the man. The dog ran with him.", "him after with"),
        S("The man ran with the dog. He ran with it.", "both stood for"),
        W("th · e · m", "them"),
        S("The man ran with them.", "them after with"),
        S("They ran today. Today, they ran.", "the time word, back and front"),
        Q("Did they run?", "Yes, they did run.", "the question and its answer"), S("They did not run.", "not"),
        Q("Are they happy?", "Yes, they are happy.", "with are"),
        W("I", "I"), W("a · m", "am"),
        S("I am happy.", "am goes with I"),
        W("y · ou", "you"),
        S("You are happy.", "are goes with you"),
        W("w · e", "we"),
        S("We are happy.", "are goes with we"),
        W("m · e", "me"), W("u · s", "us"),
        S("I ran with the dog. The dog ran with me.", "me after with"), S("We ran with them. They ran with us.", "us after with"),
        T("Who is he? Who are they? Are you happy today?"), C("The man ran with the dog.", "He ran with it."), OWN]),
    ("Squeezed words", "Two words written as one. The apostrophe stands where letters were left out.", [
        W("did + not", "didn't", of=["did", "not"]),
        S("The dog did not run. The dog didn't run.", "did and not, squeezed"),
        W("can + not", "can't", of=["can", "not"]),
        S("The man cannot run. The man can't run.", "cannot, squeezed"),
        W("will + not", "won't", "will and not, squeezed: the vowel changes", of=["will", "not"]),
        S("The dog will not run. The dog won't run.", "will not, squeezed"),
        W("is + not", "isn't", of=["is", "not"]), W("are + not", "aren't", of=["are", "not"]),
        S("The man isn't running.", "is not"), S("The dog and the man aren't running.", "are not"),
        W("was + not", "wasn't", of=["was", "not"]), W("were + not", "weren't", of=["were", "not"]),
        S("The dog wasn't happy.", "was not"), S("They weren't happy.", "were not"),
        W("could + not", "couldn't", of=["could", "not"]), W("should + not", "shouldn't", of=["should", "not"]), W("would + not", "wouldn't", of=["would", "not"]),
        S("The man couldn't run.", "could not"), S("The dog shouldn't run.", "should not"), S("The man wouldn't run.", "would not"),
        W("it + is", "it's", of=["it", "is"]),
        S("It is happy. It's happy.", "it and is, squeezed"),
        W("he + is", "he's", of=["he", "is"]),
        S("He is running. He's running.", "he and is"),
        W("they + are", "they're", of=["they", "are"]),
        S("They are running. They're running.", "they and are"),
        W("I + am", "I'm", of=["I", "am"]), W("we + are", "we're", of=["we", "are"]), W("you + are", "you're", of=["you", "are"]),
        S("I am happy. I'm happy.", "I and am"), S("We're happy. You're happy.", "we and are, you and are"),
        Q("Didn't the dog run?", "Yes, the dog did run.", "a question with not in it"),
        Q("Isn't the man happy?", "Yes, he is happy.", "with is"),
        T("Which two words are in didn't? Which letter is left out?"), C("The dog did not run.", "The dog didn't run."), OWN]),
    ("Who, what, when, where, which, whose", "Each asking word asks for one piece of the sentence.", [
        W("wh · o", "who"),
        Q("Who ran?", "The man ran.", "who asks for the doer"), Q("Who ran with the man?", "The dog ran with the man.", "the other doer"),
        Q("Who is happy?", "The dog is happy.", "who with is"), Q("Who should run?", "The man should run.", "who with should"),
        W("wh · a · t", "what"), W("d · o", "do"),
        Q("What did the dog do?", "The dog ran.", "what asks for the action"), Q("What will the man do tomorrow?", "The man will run tomorrow.", "with will"),
        W("wh · e · n", "when"),
        Q("When did they run?", "They ran today.", "when asks for the time"), Q("When will they run?", "They will run tomorrow.", "time to come"),
        W("wh · ere", "where"),
        Q("Where did the dog run?", "The dog ran here.", "where asks for the place"), Q("Where will the man run?", "The man will run there.", "with will"),
        Q("Where did the man run?", "The man ran behind the dog.", "a be- word answers where"),
        W("wh · i · ch", "which"),
        Q("Which dog ran?", "This dog ran.", "which asks, this points"), Q("Which man will run?", "That man will run.", "which asks, that points"),
        W("man + 's", "man's"), W("wh · o · se", "whose"),
        S("It is the man's dog.", "'s: the dog belongs with the man"), Q("Whose dog ran?", "The man's dog ran.", "whose asks who it belongs with"),
        T("Ask a who question. Ask a where question. Answer them."), C("Who ran?", "The man ran."), OWN]),
    ("Happy, happier, happiest, happily", "The describing word through its forms. The y is written i before an ending.", [
        W("happy + er", "happier"),
        S("The man is happier today.", "happy + er: more than before"),
        W("th · a · n", "than"),
        S("The dog is happier than the man.", "than sets one against the other"),
        Q("Is the man happier than the dog?", "No, the dog is happier.", "the question and its answer"),
        W("happy + est", "happiest"),
        S("The dog became happier.", "with became"),
        S("The dog is the happiest.", "happy + est: more than all others"), S("The happiest dog ran with the happiest man.", "in front of both doers"),
        W("happy + ly", "happily"),
        S("The man ran happily.", "happy + ly: how he ran"), S("The dog ran happily with the man.", "with the with phrase"),
        W("h · ow", "how"),
        Q("How did the man run?", "The man ran happily.", "how asks for the way it was done"), Q("How happy is the dog?", "The dog is the happiest.", "how with a describing word"),
        W("un + happy", "unhappy"),
        S("The man was unhappy.", "un + happy: not happy"), S("The man was unhappy. He ran. Now he is happy.", "three short sentences tell what changed"),
        W("a · n", "an", "an stands where a would, before a vowel sound"),
        S("A happy dog ran.", "a before happy"), S("An unhappy man ran.", "an before unhappy"),
        S("A happy dog ran with an unhappy man.", "a and an in one sentence"), S("An unhappy dog ran with a happy man.", "the two swap"),
        W("happy + ness", "happiness"),
        S("For the dog, a run is happiness.", "happy + ness: the thing itself. Run is a thing here."),
        T("Who is happier? What does it mean to be the happiest? Draw the happiest dog."), C("The dog is happy.", "The dog is happier."), OWN]),
    ("How many, how much", "Counting the doers, and asking for an amount.", [
        W("t · w · o", "two"),
        S("One dog ran.", "one"), S("Two dogs ran.", "two, and dog + s"), S("One man ran. Two men ran.", "man changes its vowel"),
        W("m · a · n · y", "many"),
        Q("How many dogs ran?", "Two dogs ran.", "how many asks for a number"), Q("How many men ran?", "One man ran.", "the doer swapped"),
        S("Many dogs ran with the man.", "many: a large number"),
        W("m · u · ch", "much"), W("l · o · t", "lot"),
        Q("How much did the dog run?", "The dog ran a lot.", "how much asks for an amount"),
        S("The man did not run much.", "much, with not"),
        Q("How much happier is the dog?", "The dog is much happier.", "much in front of happy + er"),
        T("How many dogs do you see? How much do you run?"), C("How many dogs ran?", "Two dogs ran."), OWN]),
    ("Has run, has been, could have", "Has and have look back from now.", [
        W("h · a · s", "has"),
        S("The dog has run.", "has and run: it is done"), S("The man has run.", "the doer swapped"),
        W("h · a · ve", "have"),
        S("The dog and the man have run.", "have for two"),
        Q("Has the dog run?", "Yes, it has run.", "has moves to the front"), Q("Have they run today?", "Yes, they have run today.", "have moves to the front"),
        Q("Have you run today?", "Yes, I have run today.", "have goes with you and I"),
        S("The dog has not run.", "not"),
        W("h · a · d", "had"),
        S("The man had run.", "had: before then"),
        W("b · ee · n", "been"),
        W("b · e · g · u · n", "begun"),
        S("The dog has begun to run.", "has and begun: the vowel changes again"), S("The man has become happy.", "has and become"),
        S("The dog has been running.", "has been, with running"), S("They have been running.", "have for they"), S("The man has been happy.", "has been, with a describing word"),
        S("The man could have run.", "could have: he was able to, and did not"), Q("Could the man have run?", "Yes, the man could have run.", "only could moves"),
        Q("Could they have run?", "Yes, they could have run.", "with they"),
        S("The man should have run.", "should have"), S("The dog would have run.", "would have"),
        S("They might have run.", "might have"), S("They must have run.", "must have"),
        T("Have you run today? What could you have done today?"), C("The dog ran.", "The dog has run."), OWN]),
    ("Ran the race, the race was run", "Run can take a thing. Then the thing can come first.", [
        W("r · a · ce", "race"),
        S("The man ran the race.", "a thing after the verb"), S("The dog ran the race.", "the doer swapped"),
        S("The man and the dog ran the race today.", "two doers and a time word"),
        S("The race was run.", "the thing comes first, with was and run"),
        S("The race was run today.", "a time word at the end"), S("Today, the race was run.", "in front"),
        W("b · y", "by"),
        S("The race was run by the man.", "by names the doer"), S("The race was run by the dog.", "the doer swapped"),
        S("The race was run by the man and the dog.", "two doers"),
        Q("Was the race run today?", "Yes, the race was run today.", "was moves to the front"),
        Q("Who ran the race?", "The man ran the race.", "who asks for the doer"),
        Q("Who was the race run by?", "The race was run by the man.", "who, with by at the end"),
        S("The race will be run tomorrow.", "will be run"), S("The race has been run.", "has been run"),
        W("be + ing", "being"),
        S("The race is being run now.", "is being run"), S("The race should be run.", "should be run"),
        S("The race could have been run.", "could have been run"),
        S("The race was not run. The race wasn't run.", "not, then squeezed"),
        T("Who ran the race? Is that the same as who the race was run by?"), C("The man ran the race.", "The race was run by the man."), OWN]),
    ("Two sentences joined", "And, but, so, because, however, so that.", [
        S("The man ran. The dog ran.", "two sentences"), S("The man ran and the dog ran.", "and joins them"),
        W("b · u · t", "but"),
        S("The man ran, but the dog did not run.", "but: one is not like the other"),
        W("s · o", "so"),
        S("The man ran, so the dog ran.", "so: what came of it"),
        W("how + ever", "however"),
        S("The man ran. However, the dog did not run.", "however: a longer word for but, in a new sentence"),
        S("The man was happy. The man ran.", "two sentences"),
        W("be + cause", "because"),
        S("The man ran because he was happy.", "because gives the reason"), S("Because he was happy, the man ran.", "the reason comes first, with a comma"),
        S("The man ran with the dog today because he was happy.", "with the with phrase and the time word", True),
        W("a · s", "as"), W("w · e · ll", "well"),
        S("The dog ran with the man today because it was happy as well.", "the doers swapped, with as well", True),
        W("wh · y", "why"),
        Q("Why did the man run?", "The man ran because he was happy.", "why asks and because answers"),
        S("Because the happy man and the happy dog ran today, they are happier.", "two doers, both described", True),
        S("The man and the dog ran so that they could be happy.", "so that: what they were after"),
        S("The man and the dog ran so that they could be the happiest.", "with happy + est", True),
        Q("Why did they run?", "They ran so that they could be the happiest.", "the question and its answer"),
        T("Why did the man run? Why did the dog run? Why do you run?"), C("The man was happy. The man ran.", "The man ran because he was happy."), OWN]),
    ("If", "One thing hangs on another.", [
        W("i · f", "if"),
        S("The dog runs if the man runs.", "if"), S("If the man runs, the dog runs.", "the if part comes first, with a comma"),
        S("If the man runs, the dog will run.", "will: what follows"), S("The dog will run if the man runs.", "the if part at the end"),
        S("If the man ran, the dog would run.", "not so now: ran and would"),
        S("If the man had run, the dog would have run.", "it did not happen: had run and would have"),
        S("If they run, they will be happy.", "with they and happy"),
        W("m · ore", "more"),
        S("They will be happier if they run more.", "more"),
        S("Tomorrow, they will run.", "a time word in front", True),
        S("Tomorrow, they will run more than they did today.", "than sets one day against the other"),
        S("They will be the happiest man and the happiest dog if they run more than they did today.", "all of it together", True),
        Q("Will they be happy if they run?", "Yes, they will be happy if they run.", "the question and its answer"),
        T("What will the dog do if the man runs? What will you do if it rains?"), C("If the man runs, the dog will run.", "The dog will run if the man runs."), OWN]),
    ("The man who ran", "A small sentence sits inside the big one and tells which man or which dog.", [
        S("The man ran. The man is happy.", "two sentences"),
        S("The man who ran is happy.", "who ran tells which man"),
        S("The dog that ran is happy.", "that, for the dog"),
        S("The man who ran with the dog is happy.", "with the with phrase"), S("The dog that ran with the man is happier.", "the doers swapped"),
        S("The dog ran with the man who is happy.", "the small sentence on the last noun"), S("The man ran with the dog that is happy.", "the two swap"),
        Q("Which man is happy?", "The man who ran is happy.", "which asks, and the small sentence answers"),
        Q("Which dog ran?", "The dog that is happy ran.", "the two swap"),
        S("The man who ran today will run tomorrow.", "two time words"),
        S("The man whose dog ran is happy.", "whose: the dog belongs with him"),
        S("This is the dog that the man ran with.", "the dog is not the doer of ran"),
        S("The man who ran the race is happier than the man who did not run.", "two small sentences, one on each man"),
        T("Which man is happy? How do you know which one?"), C("The man ran. The man is happy.", "The man who ran is happy."), OWN]),
    ("The longest sentences", "Everything joined.", [
        W("m · a · ke", "make"), W("make + s", "makes"),
        S("Running makes the man happy.", "running is the doer now"), S("Running makes men and dogs happy.", "men changes its vowel, dogs adds -s"),
        W("d · oe · s", "does"),
        Q("Does running make the man and the dog happy?", "Yes, running makes the man and the dog happy.", "does asks, and makes goes back to make"),
        Q("Does running make the man and the dog the happiest?", "It might.", "with happy + est", True),
        S("Being with the dog makes the man happy.", "being is the doer"),
        W("a · n · y", "any"), W("e · v · er", "ever"),
        S("The man will be happier than any man has ever been.", "than any, and has ever been"),
        S("The man and the dog will be happier than any man and any dog have ever been.", "two doers, so have"),
        S("Tomorrow, if they run more than today, the man and the dog will be happier than any man and any dog have ever been.", "the time word and the if part in front"),
        W("may + be", "maybe"),
        S("Maybe that will make them the happiest.", "maybe. That points back to the running."),
        S("Tomorrow, if they run more than today, the man and the dog will be happier than any man and any dog have ever been because running makes men and dogs happy and maybe that will make them the happiest.", "everything joined: 39 words", True),
        T("Does running make dogs happy? What makes you happy? What would make you the happiest?"), C("They ran today.", "Tomorrow, they will run more than they did today."), OWN]),
]

# Words that must not appear in anything a learner reads (18 December 2026, Dante: "Mom has a wet mop is uncomfortably
# graphic innuendo. Buns, mops, clams and tan bags are a problem", and the test is whether a grade 8 boy would snicker).
BANNED = {"bun", "mop", "clam", "bag", "box", "nut", "wet", "hot", "tan", "damp", "plum", "melon", "jug", "rod", "bed", "pet", "rub", "lap", "bum", "tit", "hump", "bang", "lick",
          "suck", "sack", "ball", "wood", "stiff", "moist", "hard", "tip", "tool", "peg", "nip", "hole", "gap", "slit", "lump", "bush", "muff", "beaver", "log", "yam", "fig", "pole",
          "stick", "wand", "hose", "pipe", "nail", "screw", "bone", "meat", "peach", "cherry", "cream", "juice", "knob", "shaft", "junk", "cock", "dick", "pussy", "kitty"}

def passes(P=None):
    """The passes as the drill runs them (19 December 2026, Dante: "the decoding of a specific word in legomorphic
    notation always precedes the sentence where it's added, and never too far in advance ... dog could always be
    followed by just the word dog with no legomorphic notation"). Within a pass the new-word cards are moved so that
    each comes straight before the first sentence that uses its word, in the order the words stand in that sentence,
    and each is followed by a card of the word alone in plain letters. The Write card carries the pair from the Copy
    card before it, so the model is in front of the learner ("let's put the model on the page with the write it prompt")."""
    out = []
    for title, about, cards in (P or PASSES):          # P: another seed's passes (seed_cat_kid.py, 21 December 2026)
        pool = {c["s"][1].lower(): c for c in cards if c["k"] == "w"}
        seq, pair = [], None
        for c in cards:
            if c["k"] == "w": continue
            if c["k"] in ("s", "q", "c"):
                for w in re.findall(r"[a-z']+", _text(c).lower()):
                    if w in pool:
                        nw = pool.pop(w)
                        seq += [nw, {"k": "s", "s": nw["s"][1], "n": "the word on its own, in plain letters", "alone": True}]
            if c["k"] == "c": pair = c["s"]
            seq.append(dict(c, s=pair, ask=c["s"]) if c["k"] == "r" and pair else c)
        assert not pool, f"{title}: new words that no sentence in the pass uses: {sorted(pool)}"
        out.append((title, about, seq))
    return out


_text = lambda c: " ".join(c["s"]) if isinstance(c["s"], tuple) else c["s"]


def check(P=None):
    """No banned word, and every word in a sentence has been brought in as a new word in this pass or an earlier one."""
    bad, known = [], set()
    for n, (title, _, cards) in enumerate(passes(P), 1):
        for c in cards:
            words = re.findall(r"[a-z']+", _text(c).lower().replace("\u2019", "'"))
            hit = [w for w in words if w in BANNED or (w.endswith("s") and w[:-1] in BANNED)]
            if hit: bad.append(f"pass {n}: banned word {hit[0]} in '{_text(c)}'")
            if c.get("ask"): continue
            if c["k"] == "w": known.add(c["s"][1].lower())
            elif c["k"] in ("s", "q", "c"):
                new = [w for w in words if w not in known and w not in FREE]
                if new: bad.append(f"pass {n}: {sorted(set(new))} not brought in before '{_text(c)}'")
    return bad


FREE = {"yes", "no", "for", "of", "in", "same", "see"}        # small words used in answers and frames without a card of their own


def counts(P=None):
    return {k: sum(1 for _, _, cs in (P or PASSES) for c in cs if c["k"] == k) for k in "wsqtcr"}       # the sentences as written, without the word-alone cards
