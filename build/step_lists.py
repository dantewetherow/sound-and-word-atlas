"""A spelling list for every step and every family (12 November 2026), in the shape of the model lists in lists.py.

A step's list holds the step's words, or its pattern's commonest words where the step has few, each with a sentence; the
step's contrast; a column to build the words (from sounds, or from a sum where the step has parts); sentences to
complete; and a check of words that aren't on the list, the last of them where the step's idea stops. A family's list
takes its word sums from the family itself (roots.py), so they can't drift apart. The Carney references come from the
step (its file in lessons/), the family's sources from the family.

Steps 1, 15 and 35 already had lists (open-or-closed, the-e-drops, this-that-then), and the hap family had one: those
stay in lists.py and are counted in. Sentences are short and use words learners already say."""
import html, json, pathlib, re

import lesson

ROUTE = json.loads((pathlib.Path(__file__).parent / "data" / "route.json").read_text())
ROUTE["steps"] = lesson.steps()
STEPS = {s["n"]: s for s in ROUTE["steps"]}
HAVE = {1: "open-or-closed", 15: "the-e-drops", 35: "this-that-then"}      # steps whose list is a model in lists.py


def _md(s):
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", s or "")


def S(n, principle, words, contrast, build, use, check, notes, build_h="Build it", listen=None, more_links=()):
    st = STEPS[n]
    title = st["title"].replace("*", "")
    ws = [w for w, _, _ in words]
    return {
        "slug": f"step-{n:02d}", "group": "step", "n": n,
        "title": f"Step {n}: {title}", "kind": "A step&rsquo;s pattern",
        "principle": principle, "words": words, "contrast": contrast, "listen": listen, "build_h": build_h,
        "build": build, "use": use, "check": check, "notes": notes,
        "links": [(f"Step {n}", f"steps/{n:02d}.html", _md(st["title"]).lower() + ", on the path")] + list(more_links),
        "source": "Edward Carney, <i>A Survey of English Spelling</i> (1994): " + _md(st.get("carney", "")) + ".",
        "desc": html.unescape(f"A spelling list for step {n}, {title}: {', '.join(ws)}, with a contrast, words to build, sentences and a check."),
    }



def short_src(t):
    """A family source as a short name: Watkins 1985, aug-1; Wiktionary, author (the detail stays on the family page)."""
    t = t.replace("Calvert Watkins, ed., <i>The American Heritage Dictionary of Indo-European Roots</i> (Houghton Mifflin, 1985)", "Watkins 1985")
    t = t.replace("Calvert Watkins, <i>The American Heritage Dictionary of Indo-European Roots</i>, 3rd ed. (Houghton Mifflin Harcourt, 2011)", "Watkins 2011")
    return t.split(":")[0].split(" (Linguistics")[0]

L = []

L.append(S(2, "A short vowel needs a consonant after it. In a two-letter word that one consonant closes it: <b>at</b>, <b>on</b>, <b>up</b>.",
    [("at", "", "Look at me."), ("an", "", "I have an apple."), ("am", "", "I am six."), ("as", "", "Run as fast as you can."),
     ("on", "", "Turn on the light."), ("up", "", "Get up."), ("us", "", "Come with us.")],
    ("The same two letters, open and closed: the o of <i>no</i> spells its name; in <i>on</i> it is short.", [("no", "no", ""), ("on", "on", "")]),
    ["a, closed with t", "a, closed with n", "a, closed with m", "o, closed with n", "u, closed with p", "u, closed with s"],
    [("Look", "at or an", "the dog."), ("I", "am or an", "seven."), ("Get", "up or us", "now."), ("Put it", "on or an", "the box.")],
    [("o + x", "ox"), ("i + f", "if"), ("i + t", "it"), ("o + f", "of")],
    ["These are almost all small words. Carney&rsquo;s short word rule: words that carry meaning have at least three "
     "letters, and small words like these can have two (pp. 131&ndash;133). A content word with the same sounds adds a "
     "letter: <i>inn</i> beside <i>in</i>, <i>add</i> beside <i>ad</i>.",
     "The check ends with <i>of</i>, where the idea stops: its o borrows the sound of <i>up</i> and its f spells /v/."],
    build_h="Close it", listen="The s of <i>as</i> spells /z/; the s of <i>us</i> spells /s/. Either way it closes the word.",
    more_links=[("Step 6", "steps/06.html", "closed words in the kernel")]))

L.append(S(3, "At the end of a short word the vowel is open and spells its name: <b>he</b>, <b>so</b>. At the end, <b>y</b> spells the name of i: <b>my</b>.",
    [("he", "", "He can swim."), ("me", "", "Look at me."), ("we", "", "We are here."), ("my", "", "My cat is black."),
     ("by", "", "Sit by me."), ("so", "", "I am so glad."), ("no", "", "No, thank you."), ("go", "", "Go to bed.")],
    ("Some open vowels borrow another sound: the o of <i>do</i> and <i>to</i> doesn&rsquo;t spell its name.", [("go", "go", ""), ("do", "do", ""), ("so", "so", ""), ("to", "to", "")]),
    ["h + e", "m + y", "s + o", "w + e", "b + y", "n + o"],
    [("Can", "he or me", "come too?"), ("This is", "my or by", "hat."), ("I said", "no or so", "."), ("Let&rsquo;s", "go or so", "!")],
    [("sh + e", "she"), ("fl + y", "fly"), ("b + e", "be"), ("d + o", "do")],
    ["<i>Be</i> and <i>bee</i> sound the same. <i>Be</i> is a small word, so two letters will do; <i>bee</i> is a "
     "content word and takes three (Carney, p. 133).",
     "The check ends with <i>do</i>, an open o that borrows a sound. That waits for step 17."],
    more_links=[("Step 17", "steps/17.html", "a vowel that borrows a sound")]))

L.append(S(4, "Add one consonant to an open word and it closes: the vowel goes short. <b>be</b>, <b>bed</b>; <b>go</b>, <b>got</b>.",
    [("bed", "", "Go to bed."), ("met", "", "We met at the park."), ("wet", "", "My socks are wet."), ("got", "", "I got a new hat."),
     ("not", "", "It is not hot."), ("him", "", "Give it to him."), ("hit", "", "She hit the ball.")],
    ("Open, then closed: the vowel spells its name, then goes short.", [("be", "be", ""), ("bed", "bed", ""), ("no", "no", ""), ("not", "not", "")]),
    ["be, closed with d", "we, closed with t", "go, closed with t", "no, closed with t", "hi, closed with m", "me, closed with t"],
    [("Is your hair", "wet or met", "?"), ("Time for", "bed or be", "."), ("I am", "not or got", "sleepy."), ("Throw it to", "him or hit", ".")],
    [("so + b", "sob"), ("he + n", "hen"), ("pi + n", "pin"), ("no + t + e", "note")],
    ["Every word here is an open word with one consonant added. The vowel letter stays the same; only its sound changes.",
     "The check ends with <i>note</i>: a vault from a silent e after the consonant marks the o long again. That is "
     "step 9."],
    build_h="Close it", more_links=[("Step 9", "steps/09.html", "the vault")]))

L.append(S(5, "Some sounds are spelled with two letters: <b>th</b>, <b>sh</b>, <b>ch</b>, <b>wh</b>. The two letters make one sound, under one circle.",
    [("the", "", "The sun is hot."), ("she", "", "She can read."), ("this", "", "This is my book."), ("that", "", "That dog is big."),
     ("with", "", "Come with me."), ("much", "", "Thank you so much."), ("such", "", "It was such fun."), ("which", "", "Which one is yours?")],
    ("<i>She</i> is open and long. Add a d and it closes: <i>shed</i>.", [("she", "she", ""), ("shed", "shed", "")]),
    ["th + e", "sh + e", "th + i + s", "w + i + th", "m + u + ch", "wh + i + ch"],
    [("Can I come", "with or which", "you?"), ("Thank you very", "much or such", "!"), ("", "She or The", "is my sister."), ("", "Which or With", "way is home?")],
    [("sh + i + p", "ship"), ("ch + i + n", "chin"), ("th + i + n", "thin"), ("mis + hap", "mishap")],
    ["The h in th, sh and ch is a helper: it changes the letter before it instead of spelling its own sound (Carney, p. 39).",
     "The th of <i>the</i>, <i>this</i> and <i>that</i> buzzes; the th of <i>thin</i> doesn&rsquo;t. The same spelling spells two sounds.",
     "The check ends with <i>mishap</i>, where s and h meet across a seam and don&rsquo;t spell sh."],
    more_links=[("The hap family", "roots/hap.html", "why <i>mishap</i> has no sh")]))

L.append(S(6, "Most short words are closed: a short vowel with a consonant after it. At the end of a word, <b>l</b>, <b>s</b> and <b>f</b> often double after a short vowel: <b>will</b>, <b>spell</b>.",
    [("has", "", "She has a cat."), ("had", "", "We had fun."), ("did", "", "Did you see it?"), ("can", "", "I can swim."),
     ("will", "", "I will help."), ("must", "", "You must stop."), ("went", "", "He went home."), ("spell", "", "Can you spell it?")],
    ("After a short vowel at the end, l doubles: <i>will</i>, <i>spell</i>, <i>shall</i>. <i>Has</i> keeps one s, which spells /z/.", [("will", "will", ""), ("spell", "spell", ""), ("shall", "shall", ""), ("has", "has", "")]),
    ["w + i + ll", "sp + e + ll", "m + u + st", "w + e + nt", "c + a + n", "d + i + d"],
    [("We", "had or has", "lunch at noon."), ("You", "must or much", "wash your hands."), ("She", "went or want", "to the park."), ("I", "will or well", "be there.")],
    [("b + e + ll", "bell"), ("m + e + ss", "mess"), ("o + ff", "off"), ("b + u + s", "bus")],
    ["At the end of a word, doubled letters are mostly ff, ss and ll. Ck, tch and dge are doubled spellings too (Carney&rsquo;s rule #D5, p. 123).",
     "The check ends with <i>bus</i>, a short vowel with one s. A few words keep one: <i>bus</i>, <i>gas</i>, <i>yes</i>."],
    more_links=[("Step 14", "steps/14.html", "the box blocks the vault")]))

L.append(S(7, "Learn one, spell three. <b>would</b>, <b>could</b> and <b>should</b> share <b>ould</b>: the ou spells the vowel of <i>book</i> and the l is silent.",
    [("would", "", "Would you like a snack?"), ("could", "", "I could see the moon."), ("should", "", "You should rest.")],
    ("The analog is the spelling, not the sound: <i>wood</i> sounds like <i>would</i> and is spelled another way.", [("would", "would", ""), ("wood", "wood", "")]),
    ["w + ould", "c + ould", "sh + ould", "would + n&rsquo;t", "could + n&rsquo;t", "should + n&rsquo;t"],
    [("", "Would or Wood", "you help me?"), ("I", "could or cold", "not find it."), ("We", "should or shoulder", "go now."), ("The fire needs more", "wood or would", ".")],
    [("would + n&rsquo;t", "wouldn&rsquo;t"), ("could + n&rsquo;t", "couldn&rsquo;t"), ("should + n&rsquo;t", "shouldn&rsquo;t"), ("sh + oulder", "shoulder")],
    ["Three words, one spelling to learn. The l in ould is empty: it has no sound (Carney, p. 249), and nothing in the "
     "family brings it back, so it stays in the unit.",
     "The check ends with <i>shoulder</i>, where ould spells its letters&rsquo; own sounds: the analog stops there."],
    build_h="Build it", more_links=[("Step 34", "steps/34.html", "two words join: <i>wouldn&rsquo;t</i>")]))

L.append(S(8, "English words don&rsquo;t end in v. A silent <b>e</b> comes after it: <b>have</b>, <b>give</b>, <b>live</b>. The vowel stays short.",
    [("have", "", "I have a dog."), ("give", "", "Give me the ball."), ("live", "", "Where do you live?"), ("solve", "", "Can you solve it?")],
    ("The e is there for the v. <i>Had</i> ends in d and needs none; <i>have</i> ends in v and takes it.", [("had", "had", ""), ("have", "have", ""), ("did", "did", ""), ("give", "give", "")]),
    ["hav, add e", "giv, add e", "liv, add e", "solv, add e"],
    [("We", "have or had", "two cats now."), ("Please", "give or live", "it back."), ("Where do you", "live or give", "?"), ("Help me", "solve or shelve", "this.")],
    [("sh + e + l + ve", "shelve"), ("tw + e + l + ve", "twelve"), ("r + e + v", "rev")],
    ["The e in <i>have</i> and <i>give</i> is there for the v, not the vowel: the vowel stays short (Carney, p. 13). "
     "At step 9 the same e also sends a vault, in <i>gave</i> and <i>five</i>.",
     "The check ends with <i>rev</i>: short forms and slang can end in v (<i>rev</i>, <i>gov</i>; Carney, p. 231)."],
    build_h="Add the e", more_links=[("Step 9", "steps/09.html", "the vault")]))

L.append(S(9, "With a silent <b>e</b> at the end and one consonant before it, the vowel spells its name: <b>mad</b>, <b>made</b>.",
    [("make", "", "Let&rsquo;s make a cake."), ("like", "", "I like apples."), ("time", "", "What time is it?"), ("home", "", "Go home."),
     ("name", "", "What is your name?"), ("made", "", "I made it myself."), ("hope", "", "I hope it snows."), ("note", "", "Read the note.")],
    ("Add the e and the vowel spells its name.", [("mad", "mad", ""), ("made", "made", ""), ("hop", "hop", ""), ("hope", "hope", ""), ("cub", "cub", ""), ("cube", "cube", "")]),
    ["mad, add e", "dim, add e", "hop, add e", "not, add e", "cub, add e", "pin, add e"],
    [("I", "hope or hop", "you can come."), ("Write me a", "note or not", "."), ("Cut the cheese into a", "cube or cub", "."), ("I", "made or mad", "a card.")],
    [("t + a + p + e", "tape"), ("k + i + t + e", "kite"), ("r + o + b + e", "robe"), ("h + a + v + e", "have")],
    ["The vault goes over one consonant only. Two consonants block it: that is step 14.",
     "After v the e can do both jobs: <i>gave</i>, <i>five</i> and <i>save</i> have a vault. <i>Have</i> and <i>give</i> don&rsquo;t.",
     "The check ends with <i>have</i>: its e keeps v off the end. There is no vault, so the a is short (step 8)."],
    build_h="Add the e", more_links=[("Step 14", "steps/14.html", "the box blocks the vault")]))

L.append(S(10, "An <b>e</b>, <b>i</b> or <b>y</b> right after a <b>c</b> or <b>g</b> nudges it soft: c spells /s/, g spells /j/. <i>The gentle giant went to the gym by cycling to the city centre.</i>",
    [("nice", "", "That is nice."), ("face", "", "Wash your face."), ("age", "", "What is your age?"), ("page", "", "Turn the page."),
     ("cell", "", "A bee lives in a cell."), ("gym", "", "We play in the gym."), ("gem", "", "The gem is red."), ("cent", "", "It costs one cent.")],
    ("Hard before a, o and u; soft before e, i and y.", [("cat", "cat", ""), ("cent", "cent", ""), ("got", "got", ""), ("gym", "gym", "")]),
    ["pl + a + ce", "r + a + ge", "c + e + ll", "g + e + m", "c + e + n + t", "h + u + ge"],
    [("The", "gem or gum", "is red."), ("Wash your", "face or fact", "."), ("It costs one", "cent or sent", "."), ("Turn the", "page or pack", ".")],
    [("r + i + ce", "rice"), ("sp + a + ce", "space"), ("st + a + ge", "stage"), ("g + e + t", "get")],
    ["For c it nearly always holds (Carney&rsquo;s rule C.8, p. 303). For g it usually does, but some old English words "
     "keep a hard g before e or i: <i>get</i>, <i>give</i>, <i>girl</i>, <i>begin</i>. Try soft first, then hard.",
     "The longer words in the sentence (<i>gentle</i>, <i>giant</i>, <i>cycling</i>, <i>city</i>, <i>centre</i>) are for the teacher to read aloud here. Learners read them from step 28.",
     "The check ends with <i>get</i>, where the nudge doesn&rsquo;t take."]))

L.append(S(11, "Two vowel letters can spell one vowel sound together, as a team: <b>ay</b> in <b>day</b>, <b>ee</b> in <b>see</b>, <b>igh</b> in <b>night</b>.",
    [("may", "", "May I go?"), ("day", "", "It is a sunny day."), ("play", "", "Let&rsquo;s play."), ("see", "", "I see a bird."),
     ("tree", "", "Climb the tree."), ("been", "", "Where have you been?"), ("might", "", "It might rain."), ("night", "", "Good night.")],
    ("A team spells the vowel&rsquo;s name; one vowel with a consonant after it is short.", [("may", "may", ""), ("man", "man", ""), ("see", "see", ""), ("set", "set", "")]),
    ["d + ay", "s + ee", "n + igh + t", "pl + ay", "tr + ee", "l + igh + t"],
    [("It is a sunny", "day or did", "."), ("Climb the", "tree or try", "."), ("Turn on the", "light or lit", "."), ("It", "might or night", "snow.")],
    [("w + ay", "way"), ("f + ee + t", "feet"), ("r + igh + t", "right"), ("s + ai + d", "said")],
    ["<i>Been</i> is said with the vowel of <i>bin</i> in many places, and with the vowel of <i>bean</i> in others.",
     "The check ends with <i>said</i>, where a team spells another sound. That is step 20."],
    more_links=[("Step 18", "steps/18.html", "teams for the long vowels")]))

L.append(S(12, "When <b>r</b> follows a vowel it changes the vowel&rsquo;s sound. The vowel and the r work as one unit: <b>ar</b>, <b>or</b>, <b>er</b>, <b>ir</b>, <b>ur</b>.",
    [("car", "", "Get in the car."), ("for", "", "This is for you."), ("her", "", "I like her hat."), ("bird", "", "A bird can fly."),
     ("turn", "", "It&rsquo;s your turn."), ("are", "", "We are friends."), ("were", "", "They were late."), ("or", "", "Tea or milk?")],
    ("<i>er</i>, <i>ir</i> and <i>ur</i> spell the same sound.", [("her", "her", ""), ("bird", "bird", ""), ("turn", "turn", "")]),
    ["c + ar", "f + or", "h + er", "b + ir + d", "t + ur + n", "st + ar"],
    [("A", "bird or bed", "sat on the fence."), ("It&rsquo;s my", "turn or ten", "."), ("Is this", "for or far", "me?"), ("They", "were or where", "here.")],
    [("st + ar", "star"), ("sh + or + t", "short"), ("g + ir + l", "girl"), ("w + or + d", "word")],
    ["Three spellings for one sound (er, ir, ur) means these are learned word by word, by their families.",
     "The check ends with <i>word</i>: after a w, or spells the sound of <i>her</i>."],
    more_links=[("Step 26", "steps/26.html", "more r-controlled units")]))

L.append(S(13, "A suffix joins at the seam and the base keeps its spelling: <b>go + ing</b>, <b>play + ed</b>. <b>-ed</b> and <b>-s</b> keep one spelling whatever they sound like.",
    [("gets", "get + s", "He gets up early."), ("sees", "see + s", "She sees the bus."), ("going", "go + ing", "We are going home."),
     ("doing", "do + ing", "What are you doing?"), ("being", "be + ing", "Thank you for being kind."), ("played", "play + ed", "We played tag."),
     ("jumped", "jump + ed", "The frog jumped."), ("wanted", "want + ed", "I wanted a turn.")],
    ("<i>-ed</i> spells three sounds and is spelled one way.", [("played", "play + ed", ""), ("jumped", "jump + ed", ""), ("wanted", "want + ed", "")]),
    ["jump + ed", "play + s", "go + ing", "see + ing", "want + ed", "look + ing"],
    [("Yesterday we", "play", "outside."), ("She", "see", "the moon every night."), ("We are", "go", "to school."), ("He", "get", "the mail every day.")],
    [("look + ed", "looked"), ("fix + ed", "fixed"), ("rain + ing", "raining"), ("hop + ing", "hopping")],
    ["Learners who spell <i>jumped</i> as <i>jumpt</i> are spelling the sound. The seam shows the suffix: one spelling, "
     "three sounds (Carney, pp. 18&ndash;19).",
     "The check ends with <i>hopping</i>: a short word doubles its last letter before the suffix. That is step 14."],
    more_links=[("Step 14", "steps/14.html", "the box blocks the vault"), ("Parts dictionary", "parts.html", "the suffixes")]))

L.append(S(14, "Two consonants between vowels block the vault, so the first vowel stays short. A short word doubles its last consonant to build the block: <b>get</b>, <b>getting</b>.",
    [("spelling", "spell + ing", "We have spelling today."), ("getting", "get + t + ing", "It is getting late."), ("helped", "help + ed", "She helped me."),
     ("sunny", "sun + n + y", "It is a sunny day."), ("happy", "hap + p + y", "I am happy."), ("hopping", "hop + p + ing", "The frog is hopping."),
     ("running", "run + n + ing", "Stop running."), ("sitting", "sit + t + ing", "We are sitting on the mat.")],
    ("One consonant lets the vault through; two block it.", [("hoping", "hop(e) + ing", ""), ("hopping", "hop + p + ing", "")]),
    ["get + ing", "sun + y", "hop + ing", "run + ing", "help + ed", "spell + ing"],
    [("We are", "sit", "on the mat."), ("Look at the frog", "hop", "."), ("It is a", "sun", "day."), ("She", "help", "me yesterday.")],
    [("swim + ing", "swimming"), ("fun + y", "funny"), ("jump + ing", "jumping"), ("fix + ing", "fixing")],
    ["<i>Help</i> and <i>spell</i> already end in two consonants, so nothing doubles: the block is there already.",
     "The check ends with <i>fixing</i>: x never doubles, because it already spells two sounds."],
    more_links=[("Step 15", "steps/15.html", "the e drops")]))

L.append(S(27, "After <b>w</b>, <b>or</b> spells the sound of <i>her</i> and <b>ar</b> spells the sound of <i>for</i>: <b>work</b>, <b>warm</b>. <b>eer</b> and <b>oar</b> are two more r-controlled units: <b>deer</b>, <b>board</b>.",
    [("work", "", "We work hard."), ("word", "", "Spell the word."), ("world", "", "The world is round."), ("warm", "", "The soup is warm."),
     ("war", "", "The war ended."), ("deer", "", "A deer ran by."), ("cheer", "", "We cheer for the team."), ("board", "", "Write on the board.")],
    ("After w the sound changes, and the spelling stays.", [("fork", "fork", ""), ("work", "work", ""), ("farm", "farm", ""), ("warm", "warm", "")]),
    ["w + or + k", "w + or + d", "w + ar + m", "d + eer", "ch + eer", "b + oar + d"],
    [("We", "work or walk", "hard."), ("The soup is", "warm or worm", "."), ("A", "deer or dear", "ran by."), ("Write on the", "board or bored", ".")],
    [("w + or + th", "worth"), ("st + eer", "steer"), ("r + oar", "roar"), ("w + or + n", "worn")],
    ["The a of <i>was</i> and <i>want</i> also changes its sound after w (steps 17 and 21).",
     "The check ends with <i>worn</i>, where or keeps its own sound after w."],
    more_links=[("Step 26", "steps/26.html", "more r-controlled units")]))

L.append(S(28, "In a two-syllable word with one consonant between the vowels, try the first vowel long, then short: <b>ti-ger</b>, but <b>sev-en</b>. Keep the one that makes a word you know.",
    [("tiger", "", "The tiger is asleep."), ("paper", "", "Fold the paper."), ("robot", "", "The robot can walk."), ("seven", "", "I am seven."),
     ("lemon", "", "Squeeze the lemon."), ("robin", "", "A robin sang."), ("music", "", "Turn up the music."), ("river", "", "We swam in the river.")],
    ("The same pattern, different vowels: you have to try.", [("robot", "robot", ""), ("robin", "robin", ""), ("tiger", "tiger", ""), ("river", "river", "")]),
    ["ti + ger", "sev + en", "pa + per", "lem + on", "ro + bot", "riv + er"],
    [("A", "robin or robot", "built a nest."), ("I have", "seven or even", "pencils."), ("Write on the", "paper or pepper", "."), ("We fished in the", "river or rider", ".")],
    [("pi + lot", "pilot"), ("cab + in", "cabin"), ("ze + ro", "zero"), ("sil + ly", "silly")],
    ["Kearns (2020) counted words like these: the first vowel was long 47% of the time, short 25% and weak 21%. So try "
     "long first, but expect to try again.",
     "The check ends with <i>silly</i>, where a double consonant settles it: no trying needed."],
    build_h="Say it in syllables"))

L.append(S(29, "In many two-syllable words one vowel is said weakly. Its sound doesn&rsquo;t tell you the letter: <b>lesson</b>, <b>lessen</b>. Learn the letter with the word.",
    [("human", "", "The human hand has five fingers."), ("bacon", "", "Bacon sizzled in the pan."), ("moment", "", "Wait a moment."),
     ("model", "", "He built a model plane."), ("planet", "", "Earth is a planet."), ("ticket", "", "I lost my ticket."),
     ("pilot", "", "The pilot landed the plane."), ("silent", "", "The room was silent."), ("away", "", "Put the toys away."), ("ago", "", "It was long ago.")],
    ("One sound, two letters: the o of <i>lesson</i> and the e of <i>lessen</i> are said alike.", [("lesson", "lesson", ""), ("lessen", "lessen", "")]),
    ["hu + man", "ba + con", "mo + ment", "mod + el", "plan + et", "a + way"],
    [("Earth is a", "planet or plant", "."), ("Wait a", "moment or model", "."), ("Put your coat", "away or way", "."), ("The room went", "silent or salad", ".")],
    [("o + pen", "open"), ("bas + ket", "basket"), ("a + go", "ago"), ("les + son", "lesson")],
    ["Carney notes that no vowel letter stands for the weak vowel alone (p. 203). So the sound can&rsquo;t tell a speller which letter to write.",
     "The check ends with <i>lesson</i>: ask which letter the weak vowel takes, and what the other word is."],
    build_h="Say it in syllables", more_links=[("Step 28", "steps/28.html", "open and closed in longer words")]))

L.append(S(30, "A suffix can add a weak vowel to a word. The base keeps its spelling: <b>govern</b>, <b>govern + ment</b>.",
    [("agreement", "agree + ment", "We made an agreement."), ("government", "govern + ment", "The government made a new law."),
     ("management", "manage + ment", "The store has new management."), ("development", "develop + ment", "We read about a new development."),
     ("happiness", "hap + p + (y&rarr;i) + ness", "Her happiness showed."), ("medicine", "", "Take your medicine."),
     ("harmony", "", "They sang in harmony."), ("remedy", "", "Rest is a good remedy."),
     ("similar", "", "The two hats are similar.")],
    ("The suffix -ment has a weak vowel. The base keeps its spelling.", [("govern", "govern", ""), ("government", "govern + ment", ""), ("manage", "manage", ""), ("management", "manage + ment", "")]),
    ["agree + ment", "govern + ment", "manage + ment", "develop + ment", "pay + ment", "ship + ment"],
    [("Take your", "medicine or medical", "."), ("Sign the", "agreement or agreeing", "."), ("They sang in", "harmony or harmful", "."), ("The two are", "similar or simple", ".")],
    [("punish + ment", "punishment"), ("base + ment", "basement"), ("excite + ment", "excitement"), ("argue + ment", "argument")],
    ["Carney notes that no vowel letter stands for the weak vowel alone (p. 203). A base the learner can already spell settles most of the letters.",
     "The check ends with <i>argument</i>, where the e of <i>argue</i> drops before -ment. Most bases keep it: <i>basement</i>, <i>excitement</i>."],
    more_links=[("Step 29", "steps/29.html", "a weak vowel in a two-syllable word")]))

L.append(S(31, "Said quickly, some words lose a vowel sound, but the letter stays: <b>every</b>, <b>different</b>, <b>family</b>. Say the word slowly to spell it.",
    [("every", "", "I read every day."), ("different", "", "We like different games."), ("family", "", "My family is big."), ("interest", "", "The book held my interest."),
     ("camera", "", "Smile for the camera."), ("several", "", "I have several pens."), ("village", "", "The village is small."), ("certain", "", "I am certain.")],
    ("Said slowly, the vowel is there.", [("ever", "ever", ""), ("every", "every", ""), ("differ", "differ", ""), ("different", "different", "")]),
    ["ev + er + y", "diff + er + ent", "fam + i + ly", "in + ter + est", "cam + er + a", "sev + er + al"],
    [("I read", "every or ever", "day."), ("We like", "different or differ", "games."), ("The", "mountain or fountain", "is high."), ("I am", "certain or curtain", ".")],
    [("choc + o + late", "chocolate"), ("mess + age", "message"), ("moun + tain", "mountain"), ("bus + i + ness", "business")],
    ["Spell these by saying every syllable: <i>ev-er-y</i>, <i>dif-fer-ent</i>, <i>choc-o-late</i>. The marks show the slow form.",
     "In <i>-age</i> and <i>-ain</i> at the end of a longer word the vowel is weak: <i>village</i>, <i>message</i>; <i>certain</i>, <i>mountain</i>.",
     "The check ends with <i>business</i>: it is <i>busy</i> + <i>ness</i>, said in two syllables, and its u spells short i. Learn it as a word."],
    build_h="Say it slowly", more_links=[("Step 30", "steps/30.html", "weak vowels in longer words")]))

L.append(S(32, "A final <b>le</b> is a syllable of its own. A short vowel before it needs two consonants to block the vault (<b>apple</b>); a long one has one (<b>table</b>).",
    [("table", "", "Set the table."), ("title", "", "Read the title."), ("bugle", "", "He played the bugle."), ("little", "", "A little bird sang."),
     ("apple", "", "Eat an apple."), ("middle", "", "Stand in the middle."), ("bubble", "", "Blow a bubble.")],
    ("One consonant before le: long. Two: short.", [("title", "title", ""), ("little", "little", ""), ("table", "table", ""), ("apple", "apple", "")]),
    ["ta + ble", "ap + ple", "lit + tle", "ti + tle", "bub + ble", "mid + dle"],
    [("She ate an", "apple or able", "."), ("A", "little or title", "puppy."), ("Pop the", "bubble or bugle", "."), ("Write the", "title or little", "at the top.")],
    [("bot + tle", "bottle"), ("noo + dle", "noodle"), ("cra + dle", "cradle"), ("han + dle", "handle")],
    ["The le is a vowel and a consonant with the letters switched round (Carney, p. 129). It takes one red circle.",
     "The check ends with <i>handle</i>: n and d already make two consonants, so nothing doubles."],
    build_h="Say it in syllables"))

L.append(S(16, "Before <b>ld</b>, <b>nd</b> and a few other pairs, i and o often spell their names though nothing sends a vault: <b>find</b>, <b>old</b>.",
    [("old", "", "My dog is old."), ("cold", "", "It is cold outside."), ("both", "", "Both of us came."), ("most", "", "Most cats like milk."),
     ("find", "", "I can&rsquo;t find my shoe."), ("kind", "", "Be kind."), ("child", "", "The child is happy."), ("wild", "", "A wild horse ran.")],
    ("The same shape, a different sound: i is long before nd, short before nt.", [("mind", "mind", ""), ("mint", "mint", ""), ("most", "most", ""), ("cost", "cost", "")]),
    ["f + i + nd", "c + o + ld", "ch + i + ld", "m + o + st", "w + i + ld", "b + o + th"],
    [("Be", "kind or kid", "to others."), ("Wear a coat, it&rsquo;s", "cold or cot", "."), ("Can you", "find or fin", "it?"), ("", "Most or Must", "of the cake is gone.")],
    [("be + hind", "behind"), ("g + o + ld", "gold"), ("p + o + st", "post"), ("w + i + nd", "wind")],
    ["Carney lists these as long before nd, ld and lt (p. 129; rules I.11 and I.12, pp. 332&ndash;333). It is a "
     "tendency, not a rule: <i>cost</i> and <i>mint</i> are short.",
     "The check ends with <i>wind</i>, which is long in <i>wind the clock</i> and short in <i>the wind blows</i>."]))

L.append(S(17, "Some vowels borrow another vowel&rsquo;s sound: the o of <b>come</b> spells the u of <i>up</i>, and so does the a of <b>was</b>. Spell them by the word, not the sound.",
    [("come", "", "Come here."), ("some", "", "Have some juice."), ("done", "", "I am done."), ("from", "", "A card from Gran."),
     ("was", "", "It was fun."), ("what", "", "What is that?"), ("do", "", "Do you want it?"), ("who", "", "Who is there?")],
    ("The same letters, a borrowed sound.", [("home", "home", ""), ("come", "come", ""), ("bone", "bone", ""), ("done", "done", "")]),
    ["s + o + me", "d + o + ne", "fr + o + m", "w + a + s", "wh + a + t", "t + o"],
    [("Can you", "come or comb", "over?"), ("I want", "some or sum", "milk."), ("This is", "from or form", "my mom."), ("", "Who or How", "ate my sandwich?")],
    [("l + o + ve", "love"), ("m + o + n + ey", "money"), ("n + o + ne", "none"), ("h + o + me", "home")],
    ["Next to m and n, old handwriting ran u into its neighbours, so scribes wrote o instead: <i>come</i>, <i>some</i>, "
     "<i>money</i> (Carney, p. 69).",
     "The check ends with <i>home</i>, which keeps o&rsquo;s own sound: the borrowing isn&rsquo;t a rule to apply to every o."]))

L.append(S(18, "Long vowels have teams: <b>ai</b>, <b>ay</b>; <b>ea</b>, <b>ee</b>; <b>oa</b>, <b>ow</b>; <b>ie</b>, <b>igh</b>.",
    [("rain", "", "The rain stopped."), ("paid", "", "I paid for lunch."), ("eat", "", "Let&rsquo;s eat."), ("read", "", "I like to read."),
     ("boat", "", "We rode in a boat."), ("show", "", "Show me."), ("pie", "", "Have some pie."), ("they", "", "They are here.")],
    ("<i>ai</i> and <i>oa</i> inside a word; <i>ay</i> and <i>ow</i> at the end.", [("paid", "paid", ""), ("play", "play", ""), ("boat", "boat", ""), ("show", "show", "")]),
    ["r + ai + n", "b + oa + t", "sh + ow", "p + ie", "th + ey", "r + ea + d"],
    [("We sailed in a", "boat or bowl", "."), ("Please", "show or shoe", "me."), ("I", "read or red", "a book every night."), ("", "They or Then", "are my cousins.")],
    [("tr + ai + n", "train"), ("s + oa + p", "soap"), ("b + ea + ch", "beach"), ("eigh + t", "eight")],
    ["Where a team sits in a word helps decide it: ai and oa inside, ay and ow at the end. The spelling list "
     "<a href=\"say-pay-lay.html\">say, pay, lay</a> builds on that.",
     "The check ends with <i>eight</i>, where eigh spells the long a."],
    more_links=[("say, pay, lay", "lists/say-pay-lay.html", "ay at the end, ai inside")]))

L.append(S(19, "The long u sound has many spellings: <b>oo</b>, <b>ew</b>, <b>ue</b>, <b>ou</b>. Learn each word with its spelling.",
    [("too", "", "Me too!"), ("moon", "", "Look at the moon."), ("food", "", "We need food."), ("new", "", "I have new shoes."),
     ("grew", "", "The plant grew."), ("blue", "", "The sky is blue."), ("true", "", "Is it true?"), ("soup", "", "Hot soup.")],
    ("Three spellings, one sound.", [("do", "do", ""), ("due", "due", ""), ("dew", "dew", "")]),
    ["m + oo + n", "n + ew", "bl + ue", "s + ou + p", "f + oo + d", "gr + ew"],
    [("The sky is", "blue or blew", "."), ("The wind", "blew or blue", "hard."), ("I want", "two or too", "cookies."), ("Can I come", "too or two", "?")],
    [("sp + oo + n", "spoon"), ("fl + ew", "flew"), ("gl + ue", "glue"), ("b + oo + k", "book")],
    ["<i>Blue</i> and <i>blew</i>, <i>too</i> and <i>two</i>: the sentence chooses the spelling.",
     "The check ends with <i>book</i>, where oo spells its other sound. That is step 20."]))

L.append(S(20, "A team can spell a second sound: <b>oo</b> in <b>book</b>, not <i>moon</i>; <b>ea</b> in <b>head</b>, not <i>eat</i>.",
    [("look", "", "Look up."), ("good", "", "That was good."), ("book", "", "Read a book."), ("head", "", "My head hurts."),
     ("bread", "", "Bread and butter."), ("put", "", "Put it here."), ("pull", "", "Pull the rope."), ("said", "", "She said yes.")],
    ("A team can spell two sounds.", [("moon", "moon", ""), ("book", "book", ""), ("eat", "eat", ""), ("head", "head", "")]),
    ["l + oo + k", "h + ea + d", "br + ea + d", "p + u + t", "p + u + ll", "g + oo + d"],
    [("Wear a hat on your", "head or heed", "."), ("Can you", "pull or pool", "the wagon?"), ("Please", "put or putt", "it away."), ("What a good", "book or boot", "!")],
    [("f + oo + t", "foot"), ("br + ea + th", "breath"), ("p + u + sh", "push"), ("f + oo + d", "food")],
    ["<i>Said</i> keeps the spelling of <i>say</i> and shifts its vowel. The list <a href=\"say-pay-lay.html\">say, pay, lay</a> explains it.",
     "The check ends with <i>food</i>, where oo spells its first sound."],
    more_links=[("say, pay, lay", "lists/say-pay-lay.html", "why <i>said</i> has ai")]))

L.append(S(21, "The sound in <b>saw</b> is spelled <b>aw</b>, <b>au</b>, or <b>a</b> before l (<b>all</b>, <b>walk</b>). After a w, a often spells it too (<b>want</b>, <b>wash</b>).",
    [("saw", "", "I saw a fox."), ("draw", "", "Draw a cat."), ("all", "", "That&rsquo;s all."), ("small", "", "A small mouse."),
     ("walk", "", "Let&rsquo;s walk."), ("want", "", "I want a turn."), ("wash", "", "Wash your hands."), ("because", "", "I&rsquo;m late because I slept in.")],
    ("Before ll, a spells the sound of <i>saw</i>.", [("call", "call", ""), ("cat", "cat", ""), ("all", "all", ""), ("at", "at", "")]),
    ["s + aw", "dr + aw", "b + all", "t + alk", "w + a + nt", "sm + all"],
    [("I", "saw or sew", "a rainbow."), ("Let&rsquo;s", "walk or wake", "to school."), ("Can I", "draw or drew", "you a picture?"), ("The bug is very", "small or smell", ".")],
    [("cr + aw + l", "crawl"), ("t + all", "tall"), ("t + alk", "talk"), ("sh + all", "shall")],
    ["The l in <i>walk</i> and <i>talk</i> is silent and joins the unit; nothing in the family says it (Carney, pp. 181&ndash;184).",
     "The check ends with <i>shall</i>, where a before ll is short."]))

L.append(S(22, "The sound of <b>ouch</b> is spelled <b>ou</b> or <b>ow</b>; the sound of <b>oil</b> is <b>oi</b> or <b>oy</b>. Inside a word, usually ou and oi; at the end, ow and oy.",
    [("out", "", "Go out."), ("round", "", "The ball is round."), ("found", "", "I found it!"), ("how", "", "How are you?"),
     ("down", "", "Sit down."), ("coin", "", "A shiny coin."), ("boy", "", "The boy ran."), ("toy", "", "My toy car.")],
    ("<i>ow</i> can spell two sounds.", [("now", "now", ""), ("snow", "snow", "")]),
    ["r + ou + nd", "d + ow + n", "c + oi + n", "b + oy", "p + oi + nt", "c + ow"],
    [("I", "found or fond", "my hat!"), ("Sit", "down or done", "."), ("Flip a", "coin or corn", "."), ("Which", "toy or tie", "do you want?")],
    [("cl + ou + d", "cloud"), ("c + ow", "cow"), ("j + oi + n", "join"), ("gr + ow", "grow")],
    ["<i>Down</i> and <i>town</i> have ow inside a word; the inside-and-end tendency is a help, not a rule (Carney, pp. 169, 202).",
     "The check ends with <i>grow</i>, where ow spells the long o."]))

L.append(S(23, "Some teams spell a second sound. <b>ou</b> spells the u of <i>up</i> in <b>young</b>. <b>ie</b>, <b>ei</b> and a final <b>ey</b> spell long e in <b>field</b>, <b>either</b> and <b>key</b>.",
    [("young", "", "The pup is young."), ("touch", "", "Do not touch the stove."), ("country", "", "Canada is a big country."), ("field", "", "We ran in the field."),
     ("piece", "", "Have a piece of pie."), ("chief", "", "The fire chief came."), ("either", "", "Pick either one."), ("ceiling", "", "Look up at the ceiling."), ("key", "", "The key is on the hook."), ("hockey", "", "We play hockey.")],
    ("The same team, two sounds.", [("out", "out", ""), ("touch", "touch", ""), ("pie", "pie", ""), ("piece", "piece", "")]),
    ["y + ou + ng", "t + ou + ch", "f + ie + ld", "ch + ie + f", "p + ie + ce", "k + ey"],
    [("The pup is", "young or long", "."), ("We ran in the", "field or filled", "."), ("Have a", "piece or peace", "of pie."), ("Do not", "touch or teach", "it.")],
    [("th + ie + f", "thief"), ("c + ou + s + i + n", "cousin"), ("n + ei + th + er", "neither"), ("v + ie + w", "view")],
    ["Each of these teams has a commoner sound: <i>ou</i> in <i>out</i>, <i>ie</i> in <i>pie</i>. Try the common sound first, then the second.",
     "After c, long e is spelled ei: <i>ceiling</i>, <i>receive</i>.",
     "At the end of a word ey spells long e: <i>key</i>, <i>hockey</i>, <i>money</i>. In <i>they</i> it spells long a (step 18).",
     "The check ends with <i>view</i>, where ie and w together spell the sound of <i>you</i>. Learn it as a word."],
    more_links=[("Step 20", "steps/20.html", "a team&rsquo;s second sound")]))

L.append(S(24, "Some letters are silent and join their unit: <b>kn</b> in <b>knee</b>, <b>wr</b> in <b>write</b>, <b>mb</b> in <b>lamb</b>. A silent letter that is said in another form of the word stands in a cone: the g of <b>sign</b>.",
    [("know", "", "I know the way."), ("knee", "", "I hurt my knee."), ("knife", "", "Use a knife and fork."), ("write", "", "Write your name."),
     ("wrong", "", "That&rsquo;s the wrong way."), ("lamb", "", "A baby lamb."), ("climb", "", "Climb the hill."), ("two", "", "I have two pets.")],
    ("The g of <i>sign</i> is said in <i>signal</i>, so it gets a cone, not a bond.", [("knot", "knot", ""), ("not", "not", ""), ("sign", "sign", ""), ("signal", "sign + al", "")]),
    ["kn + ee", "wr + i + te", "l + a + mb", "cl + i + mb", "kn + o + t", "wr + a + p"],
    [("Please", "write or right", "your name."), ("I", "know or no", "the answer."), ("Tie a", "knot or not", "."), ("I have", "two or too", "sisters.")],
    [("kn + ee + l", "kneel"), ("wr + i + st", "wrist"), ("th + u + mb", "thumb"), ("si + gn", "sign")],
    ["Carney calls silent letters inert or empty (pp. 41&ndash;42). A letter is inert if it is said in another form of the word "
     "(<i>sign</i>, <i>signal</i>), and empty if it never is (<i>knife</i>). The notation bonds the empty ones and cones the inert.",
     "The check ends with <i>sign</i>: ask the learner in which word the g is said."]))

L.append(S(25, "Some pairs of letters spell one sound, with one letter silent: <b>gu</b> in <b>guess</b>, <b>bu</b> in <b>build</b>, <b>gh</b> in <b>ghost</b>, <b>sc</b> in <b>scene</b>.",
    [("guess", "", "Guess the number."), ("guest", "", "A guest came for dinner."), ("guide", "", "The guide led the way."), ("guard", "", "A guard stood at the gate."),
     ("build", "", "Build a tower."), ("buy", "", "Buy some bread."), ("ghost", "", "The ghost was only a sheet."), ("scene", "", "The last scene was sad."),
     ("half", "", "Cut it in half."), ("laugh", "", "The joke made us laugh.")],
    ("The u keeps the g of <i>guess</i> hard. Without it, the e would nudge the g soft, as in <i>gem</i>.", [("guess", "guess", ""), ("gem", "gem", "")]),
    ["gu + e + ss", "gu + e + st", "gu + i + de", "bu + i + ld", "gh + o + st", "sc + e + ne"],
    [("Can you", "guess or guest", "the answer?"), ("We will", "build or built", "a fort."), ("I will", "buy or by", "a ticket."), ("Cut the apple in", "half or have", ".")],
    [("gu + i + lt", "guilt"), ("bu + i + lt", "built"), ("sc + e + nt", "scent"), ("g + i + ft", "gift")],
    ["Carney treats <i>gu</i> and <i>bu</i> as units in <i>guy</i> and <i>buy</i> (pp. 38 and 152). The u of <i>guest</i> keeps its g apart from the soft g of <i>gesture</i> (p. 46).",
     "<i>gh</i> spells /g/ at the start of <i>ghost</i> and /f/ at the end of <i>tough</i> (Carney, p. 41).",
     "The check ends with <i>gift</i>, an old word whose g stays hard with no u."],
    more_links=[("Step 24", "steps/24.html", "silent letters join their unit"), ("Step 10", "steps/10.html", "the nice-nudge")]))

L.append(S(26, "More vowels change before <b>r</b>: <b>air</b>, <b>ear</b>, <b>ore</b>, <b>are</b>, <b>ere</b>. The vowel letters and the r work as one unit.",
    [("hair", "", "Brush your hair."), ("hear", "", "I can hear you."), ("more", "", "Can I have more?"), ("before", "", "Wash before lunch."),
     ("care", "", "Take care."), ("there", "", "Put it there."), ("where", "", "Where is my hat?"), ("your", "", "Is this your coat?")],
    ("The same letters, different sounds.", [("were", "were", ""), ("there", "there", ""), ("are", "are", ""), ("care", "care", "")]),
    ["h + air", "h + ear", "m + ore", "c + are", "th + ere", "wh + ere"],
    [("I can", "hear or here", "a bird."), ("Put it over", "there or their", "."), ("I want", "more or mare", "."), ("Is that", "your or you", "dog?")],
    [("ch + air", "chair"), ("st + ore", "store"), ("n + ear", "near"), ("b + ear", "bear")],
    ["<i>Here</i> goes with <i>there</i> and <i>where</i>, the place words. <i>Hear</i> has <i>ear</i> in it: a "
     "reminder, not a reason, since the two words aren&rsquo;t related.", "The check ends with <i>bear</i>, where ear spells the sound of <i>air</i>."]))

L.append(S(33, "Two words can join into one, and each keeps its spelling: <b>in + side</b> is <b>inside</b>, <b>sun + set</b> is <b>sunset</b>.",
    [("into", "in + to", "Jump into the pool."), ("inside", "in + side", "Come inside."), ("outside", "out + side", "Play outside."),
     ("myself", "my + self", "I did it myself."), ("cannot", "can + not", "I cannot see it."), ("sunset", "sun + set", "We saw the sunset."),
     ("bedroom", "bed + room", "My bedroom is small."), ("something", "some + thing", "I hear something.")],
    ("<i>Cannot</i> joins two words whole. <i>Can&rsquo;t</i> leaves letters out, and an apostrophe marks the gap.", [("cannot", "can + not", ""), ("can&rsquo;t", "can + not", "")]),
    ["in + to", "out + side", "my + self", "sun + set", "bed + room", "some + thing"],
    [("Jump", "in to", "the pool."), ("I did it", "my self", "."), ("We play", "out side", "at lunch."), ("I hear", "some thing", ".")],
    [("up + on", "upon"), ("with + out", "without"), ("birth + day", "birthday"), ("all + ways", "always")],
    ["Each word keeps its spelling when two join: a part is spelled the same wherever it goes (Carney, p. 18). So a learner "
     "who can spell <i>some</i> and <i>thing</i> can spell <i>something</i>.",
     "The check ends with <i>always</i>, where the idea stops: <i>all</i> loses an l, as it does in <i>also</i>, <i>almost</i> and <i>already</i>."],
    build_h="Join them", more_links=[("Step 34", "steps/34.html", "two words join and letters drop")]))

L.append(S(34, "Two words can join into one, with an apostrophe where letters are left out: <b>I + am</b> is <b>I&rsquo;m</b>, <b>do + not</b> is <b>don&rsquo;t</b>.",
    [("I&rsquo;m", "I + am", "I&rsquo;m here."), ("it&rsquo;s", "it + is", "It&rsquo;s late."), ("isn&rsquo;t", "is + not", "It isn&rsquo;t fair."),
     ("don&rsquo;t", "do + not", "Don&rsquo;t run."), ("can&rsquo;t", "can + not", "I can&rsquo;t see."), ("we&rsquo;re", "we + are", "We&rsquo;re ready.")],
    ("<i>It&rsquo;s</i> is <i>it is</i>; <i>its</i> means belonging to it.", [("it&rsquo;s", "it + is", ""), ("its", "its", "")]),
    ["I + am", "it + is", "do + not", "is + not", "we + are", "can + not"],
    [("", "it is", "raining."), ("I", "do not", "know."), ("She", "is not", "home."), ("", "we are", "late!")],
    [("you + are", "you&rsquo;re"), ("did + not", "didn&rsquo;t"), ("he + is", "he&rsquo;s"), ("will + not", "won&rsquo;t")],
    ["The apostrophe stands where letters were left out: one mark, wherever the gap is (Carney, p. 50).",
     "The apostrophe has a second job, belonging: <i>Sam&rsquo;s hat</i>, <i>the dog&rsquo;s bed</i>. No letters are left out there. <i>Its</i>, meaning belonging to it, takes none.",
     "The check ends with <i>won&rsquo;t</i>, which changes its first word: <i>will</i> becomes <i>wo</i>. Learn it as a word."],
    build_h="Join them", more_links=[("Step 7", "steps/07.html", "would, could, should")]))

L.append(S(36, "A <b>y</b> at the end of a base turns to <b>i</b> before most suffixes when a consonant comes before it: <b>try</b>, <b>tried</b>. After a vowel it stays: <b>play</b>, <b>played</b>.",
    [("sadly", "sad + ly", "He waved sadly."), ("slowly", "slow + ly", "The snail moved slowly."), ("happily", "happ(y&rarr;i) + ly", "They played happily."),
     ("happier", "happ(y&rarr;i) + er", "She is happier now."), ("tried", "tr(y&rarr;i) + ed", "I tried my best."), ("carries", "carr(y&rarr;i) + es", "He carries the bag."),
     ("cried", "cr(y&rarr;i) + ed", "The baby cried."), ("babies", "bab(y&rarr;i) + es", "The babies slept.")],
    ("After a consonant, y turns to i; after a vowel, it stays.", [("try", "try", ""), ("tried", "tr(y&rarr;i) + ed", ""), ("play", "play", ""), ("played", "play + ed", "")]),
    ["try + ed", "cry + es", "happy + ly", "baby + es", "slow + ly", "carry + ed"],
    [("She", "try", "again yesterday."), ("He", "carry", "the box every day."), ("Walk", "slow", "."), ("We are", "happy", "than before.")],
    [("fly + es", "flies"), ("funny + er", "funnier"), ("stay + ed", "stayed"), ("dry + ing", "drying")],
    ["The y turns to i because English rarely spells y in the middle of a word. It stays before <i>-ing</i> so that "
     "two i&rsquo;s don&rsquo;t meet (Carney, pp. 70, 135&ndash;136).",
     "The check ends with <i>drying</i>, where the y stays."],
    more_links=[("The hap family", "roots/hap.html", "happy, happier, happily")]))

L.append(S(37, "<b>un-</b> and <b>re-</b> join at the front, and neither the prefix nor the base changes: <b>un + do</b>, <b>re + fill</b>.",
    [("undo", "un + do", "Undo the knot."), ("untie", "un + tie", "Untie your shoes."), ("unhappy", "un + hap + p + y", "He felt unhappy."),
     ("unlock", "un + lock", "Unlock the door."), ("redo", "re + do", "Redo the page."), ("replay", "re + play", "Replay the song."),
     ("refill", "re + fill", "Refill my cup."), ("reread", "re + read", "Reread the story.")],
    ("The prefix joins before the base; the base keeps its spelling.", [("happy", "hap + p + y", ""), ("unhappy", "un + hap + p + y", ""), ("play", "play", ""), ("replay", "re + play", "")]),
    ["un + do", "re + do", "un + lock", "re + fill", "un + tie", "re + read"],
    [("Please", "un + tie", "your shoes."), ("Let&rsquo;s", "re + play", "the game."), ("Can you", "re + fill", "the jug?"), ("I am", "un + happy", "about it.")],
    [("un + kind", "unkind"), ("re + build", "rebuild"), ("un + pack", "unpack"), ("re + enter", "re-enter")],
    ["Nothing drops or doubles at the front of a word in these. The prefix and the base each keep their letters. "
     "That is why <i>unnatural</i> has two n&rsquo;s.",
     "The check ends with <i>re-enter</i>, where the hyphen keeps two e&rsquo;s apart (Carney, p. 48)."]))

L.append(S(38, "A suffix that starts with a consonant changes nothing: <b>hope + ful</b> keeps its e. Only a final y still turns to i: <b>happy + ness</b> is <b>happiness</b>.",
    [("hopeful", "hope + ful", "I am hopeful."), ("careful", "care + ful", "Be careful."), ("useful", "use + ful", "A map is useful."), ("hopeless", "hope + less", "It is not hopeless."),
     ("kindness", "kind + ness", "Thank you for your kindness."), ("movement", "move + ment", "I saw a movement."), ("friendship", "friend + ship", "Our friendship is strong."),
     ("happiness", "happy + ness", "The pup is full of happiness.")],
    ("A suffix that starts with a vowel drops the e. A suffix that starts with a consonant keeps it.", [("hoping", "hop(e) + ing", ""), ("hopeful", "hope + ful", ""), ("using", "us(e) + ing", ""), ("useful", "use + ful", "")]),
    ["hope + ful", "care + ful", "use + less", "kind + ness", "move + ment", "happy + ness"],
    [("Be", "careful or caring", "with the glass."), ("A map is", "useful or using", "."), ("The news is", "hopeful or hoping", "."), ("Thank you for your", "kindness or kindly", ".")],
    [("care + less", "careless"), ("child + hood", "childhood"), ("penny + less", "penniless"), ("argue + ment", "argument")],
    ["Carney: the e drops before an ending that begins with a vowel (p. 130). These endings begin with a consonant, so the base stays whole: <i>hope + ful</i>, <i>move + ment</i>.",
     "A final y after a consonant still turns to i (step 36): <i>happiness</i>, <i>plentiful</i>, <i>penniless</i>.",
     "<i>-ful</i> has one l. The word <i>full</i> has two.",
     "The check ends with <i>argument</i>, where the e drops before a consonant suffix. <i>Truly</i> does the same."],
    build_h="Join them", more_links=[("Step 15", "steps/15.html", "the e drops"), ("Step 36", "steps/36.html", "y turns to i")]))

L.append(S(39, "The prefixes <b>pro-</b>, <b>in-</b> and <b>de-</b> join the front of a base, and neither one changes: <b>pro + tect</b>, <b>in + spect</b>, <b>de + scribe</b>.",
    [("protect", "pro + tect", "Helmets protect your head."), ("produce", "pro + duce", "Farms produce food."), ("describe", "de + scribe", "Describe your pet."),
     ("design", "de + sign", "Design a poster."), ("inform", "in + form", "Please inform the class."), ("inspect", "in + spect", "Inspect the bike first."),
     ("conduct", "con + duct", "She will conduct the band."), ("extend", "ex + tend", "Extend your arm."), ("subscribe", "sub + scribe", "Subscribe to the magazine."),
     ("transform", "trans + form", "Heat can transform ice.")],
    ("One base, four prefixes. The base keeps its spelling.", [("describe", "de + scribe", ""), ("inscribe", "in + scribe", ""), ("subscribe", "sub + scribe", ""), ("prescribe", "pre + scribe", "")]),
    ["pro + tect", "de + tect", "in + form", "con + form", "trans + form", "pre + scribe"],
    [("A helmet will", "pro + tect", "you."), ("Please", "de + scribe", "the picture."), ("Seeds", "trans + form", "into plants."), ("Bees", "pro + duce", "honey.")],
    [("in + duce", "induce"), ("con + sist", "consist"), ("sub + tract", "subtract"), ("ex + pect", "expect")],
    ["Carney lists the Latinate prefixes ad-, com-, e(x)-, in-, ob-, per- and sub- (p. 119).",
     "What the bases mean is on the family pages: <i>tect</i>, <i>scribe</i>, <i>duce</i> and <i>form</i> each have one.",
     "The check ends with <i>expect</i>: after ex, the base <i>spect</i> loses its s."],
    more_links=[("The *skribh- family", "roots/skribh.html", "scribe, script"), ("The *steg- family", "roots/steg.html", "protect, detect"), ("The *deuk- family", "roots/deuk.html", "produce, conduct")]))

L.append(S(40, "Some prefixes change their last letter to match the base: <b>com</b> becomes <b>col</b> in <b>col + lect</b> (Carney, p. 207). That is why the letter is doubled.",
    [("collect", "col + lect", "Collect the papers."), ("connect", "con + nect", "Connect the dots."), ("command", "com + mand", "The dog knows that command."),
     ("assign", "as + sign", "Assign each one a seat."), ("attend", "at + tend", "We attend the same school."), ("arrive", "ar + rive", "The bus will arrive soon."),
     ("approve", "ap + prove", "Did they approve the plan?"), ("announce", "an + nounce", "Announce the winner."), ("elect", "e + lect", "We elect a leader."),
     ("suspect", "su + spect", "I suspect the cat did it.")],
    ("One base, three prefixes. In <i>collect</i> the prefix has changed to match the base.", [("select", "se + lect", ""), ("elect", "e + lect", ""), ("collect", "col + lect", "")]),
    ["col + lect", "con + nect", "as + sign", "at + tend", "ar + rive", "ap + prove"],
    [("We", "col + lect", "shells."), ("The train will", "ar + rive", "at noon."), ("Please", "at + tend", "the meeting."), ("They", "e + lect", "a new mayor.")],
    [("af + fect", "affect"), ("of + fend", "offend"), ("il + legal", "illegal"), ("tran + scribe", "transcribe")],
    ["Carney: a Latinate prefix often takes the first consonant of the stem, as in <i>approve</i>, <i>affect</i>, <i>announce</i> and <i>illegal</i> (p. 119). "
     "His words for <i>com-</i> include <i>command</i>, <i>connect</i> and <i>collect</i>, and for <i>ad-</i>, <i>arrive</i>, <i>assign</i> and <i>attend</i> (p. 207).",
     "A prefix can lose a letter instead: <i>e + lect</i>, <i>su + spect</i>. Those two are this site&rsquo;s word sums.",
     "The check ends with <i>transcribe</i>: <i>trans</i> gives up its s before the s of <i>scribe</i>."],
    more_links=[("The *leg- family", "roots/leg.html", "collect, select, elect"), ("Step 39", "steps/39.html", "prefixes that keep their spelling")]))

L.append(S(42, "A base from Latin keeps its spelling through its family (Watkins 2011 lists <i>act</i> under <i>ag-</i>): <b>act</b>, <b>act + ion</b>, <b>act + or</b>. It&rsquo;s <b>-ion</b>, not <i>-tion</i>: the t belongs to <i>act</i>.",
    [("act", "act", "Act it out."), ("action", "act + ion", "Lights, camera, action!"), ("actor", "act + or", "She is an actor."),
     ("active", "act + ive", "Stay active."), ("react", "re + act", "How did he react?"), ("create", "create", "Create a picture."),
     ("creation", "creat(e) + ion", "What a creation!"), ("creator", "creat(e) + or", "Meet the creator of the game.")],
    ("The suffix is <i>-ion</i>; the t comes with the base.", [("act", "act", ""), ("action", "act + ion", ""), ("create", "create", ""), ("creation", "creat(e) + ion", "")]),
    ["act + ion", "act + or", "act + ive", "re + act", "create + ion", "create + or"],
    [("The", "act + or", "took a bow."), ("Watch the", "act + ion", "!"), ("Let&rsquo;s", "create", "a story."), ("He", "re + act + ed", "fast.")],
    [("direct + ion", "direction"), ("invent + or", "inventor"), ("educate + ion", "education"), ("act + ual", "actual")],
    ["If <i>-tion</i> is spelled as one suffix, the base cannot be seen. With <i>-ion</i>, <i>action</i> is <i>act</i> + <i>ion</i> and "
     "the t was there all along.",
     "The check ends with <i>actual</i>, where the t of act spells /ch/: the base keeps its spelling, not its sound."],
    more_links=[("Parts dictionary", "parts-lessons.html", "it&rsquo;s -ion, not -tion"), ("The *deuk- family", "roots/deuk.html", "produce, production")]))

L.append(S(41, "Three suffixes join at a seam: <b>narr + ate</b>, <b>collect + or</b>, <b>protect + ive</b>. An e drops before a suffix that starts with a vowel.",
    [("educate", "e + duc + ate", "Schools educate children."), ("narrate", "narr + ate", "She will narrate the film."), ("collector", "col + lect + or", "He is a stamp collector."),
     ("conductor", "con + duct + or", "The conductor raised her arms."), ("inspector", "in + spect + or", "The inspector checked the bus."),
     ("protective", "pro + tect + ive", "Wear protective glasses."), ("detective", "de + tect + ive", "The detective found a clue."),
     ("productive", "pro + duct + ive", "We had a productive day.")],
    ("One base, three endings. The e of -ate drops before -or and -ive.", [("narrate", "narr + ate", ""), ("narrator", "narr + at(e) + or", ""), ("narrative", "narr + at(e) + ive", "")]),
    ["protect + or", "protect + ive", "collect + or", "collect + ive", "educate + or", "narrate + or"],
    [("The", "narr + at(e) + or", "read the first line."), ("A", "de + tect + ive", "looks for clues."), ("The", "con + duct + or", "took our tickets."), ("Wear", "pro + tect + ive", "gloves.")],
    [("select + ive", "selective"), ("create + ive", "creative"), ("invent + or", "inventor"), ("teach + er", "teacher")],
    ["Carney: <i>-or</i> names the one who does it, beside <i>-er</i> (p. 426); <i>-ive</i> is a common Latinate suffix (p. 231).",
     "The check ends with <i>teacher</i>: an English base takes <i>-er</i>."],
    more_links=[("Step 15", "steps/15.html", "the e drops, its jobs move"), ("Step 42", "steps/42.html", "act, actor, active")]))

L.append(S(43, "Before <b>u</b>, t can spell /ch/ and s can spell /sh/ or /zh/: <b>nature</b>, <b>sure</b>, <b>measure</b>. <b>gi</b> spells /j/ in <b>region</b>, and <b>i</b> spells /y/ in <b>million</b>.",
    [("nature", "nat + ure", "We walk in nature."), ("lecture", "lect + ure", "The lecture was short."), ("picture", "", "Draw a picture."), ("future", "", "Plan for the future."), ("sure", "", "Are you sure?"),
     ("measure", "", "Measure the table."), ("usual", "", "We sat in the usual spot."), ("region", "", "This region is dry."), ("million", "", "A million stars.")],
    ("The base keeps its spelling, and the sound of t or s changes.", [("act", "act", ""), ("actual", "actual", ""), ("please", "please", ""), ("pleasure", "pleasure", "")]),
    ["n + a + t + ure", "p + i + c + t + ure", "m + ea + s + ure", "r + e + gi + on", "m + i + ll + i + on", "u + s + u + al"],
    [("Draw a", "picture or pitcher", "."), ("Are you", "sure or shore", "?"), ("A", "million or melon", "stars."), ("We walk in", "nature or native", ".")],
    [("f + a + c + t + u + al", "factual"), ("tr + ea + s + ure", "treasure"), ("o + p + i + n + i + on", "opinion"), ("s + u + g + ar", "sugar")],
    ["The t or s and the u share a green bond bar, as ti and si do. In <i>nature</i> and <i>lecture</i> the seam is inside it: <i>nat + ure</i>, <i>lect + ure</i>. Carney: <i>-ure</i> is in many common nouns (p. 206).",
     "These sit beside ti, ci and si (step 42). <i>Actual</i> keeps the t of <i>act</i>, and <i>pleasure</i> keeps the s of <i>please</i>.",
     "The check ends with <i>sugar</i>, where s spells /sh/ at the start of a word, as it does in <i>sure</i>."],
    more_links=[("Step 42", "steps/42.html", "ti, ci and si")]))

L.append(S(44, "These suffixes join at a seam, and most have a weak vowel: <b>form + al</b>, <b>art + ist + ic</b>, <b>legend + ary</b>, <b>ignor(e) + ant</b>.",
    [("formal", "form + al", "It was a formal dinner."), ("normal", "norm + al", "It was a normal day."), ("medical", "med + ic + al", "She works at a medical clinic."),
     ("logical", "log + ic + al", "That is a logical answer."), ("artistic", "art + ist + ic", "He is very artistic."), ("harmonic", "harmon + ic", "The song has a harmonic part."),
     ("significant", "sign + i + fic + ant", "It was a significant day."), ("legendary", "leg + end + ary", "A legendary hero."), ("ignorance", "ignor(e) + ance", "Ignorance is no excuse."),
     ("experience", "ex + peri + ence", "The trip was a good experience.")],
    ("The same base with -ant and -ance, or -ent and -ence. The vowel letter stays the same in both.", [("ignorant", "ignor(e) + ant", ""), ("ignorance", "ignor(e) + ance", ""), ("intelligent", "intel + lig + ent", ""), ("intelligence", "intel + lig + ence", "")]),
    ["form + al", "norm + al", "logic + al", "artist + ic", "legend + ary", "ignore + ance"],
    [("Wear", "form + al", "clothes."), ("That is a", "log + ic + al", "plan."), ("The hero was", "leg + end + ary", "."), ("Her drawing is", "art + ist + ic", ".")],
    [("music + al", "musical"), ("comic + al", "comical"), ("hero + ic", "heroic"), ("differ + ent", "different")],
    ["Carney: <i>-al</i> is an adjective ending (p. 207). The vowel of <i>-ant</i> and <i>-ent</i>, and of <i>-ance</i> and <i>-ence</i>, is reduced, which he calls a notorious source of misspellings (p. 422). For <i>-ary</i>, see p. 431.",
     "The check ends with <i>different</i>: nothing in its sound says e, not a."],
    more_links=[("The *leg- family", "roots/leg.html", "legend, intelligent"), ("Step 30", "steps/30.html", "weak vowels in longer words")]))

L.append(S(45, "More suffixes join at a seam: <b>read + able</b>, <b>leg + ible</b>, <b>author + ity</b>, <b>peril + ous</b>, <b>harmon + ize</b>.",
    [("readable", "read + able", "Her writing is readable."), ("washable", "wash + able", "The paint is washable."), ("possible", "poss + ible", "Is it possible?"), ("legible", "leg + ible", "Make your writing legible."), ("eligible", "e + lig + ible", "She is eligible to vote."),
     ("authority", "author + ity", "The principal has authority."), ("similarity", "simil + ar + ity", "I see a similarity."), ("enormous", "e + norm + ous", "An enormous whale."),
     ("luminous", "lumin + ous", "The dial is luminous."), ("perilous", "peril + ous", "A perilous climb."), ("recognize", "re + cogn + ize", "Do you recognize me?"),
     ("harmonize", "harmon + ize", "The two voices harmonize.")],
    ("Take <b>-able</b> off and a word is left: <i>wash</i>. Take <b>-ible</b> off and usually there isn&rsquo;t one: <i>poss</i>, <i>terr</i>.", [("wash", "wash", ""), ("washable", "wash + able", ""), ("possible", "poss + ible", ""), ("terrible", "terr + ible", "")]),
    ["read + able", "wash + able", "leg + ible", "author + ity", "peril + ous", "apology + ize"],
    [("Is your writing", "leg + ible", "?"), ("The path was", "peril + ous", "."), ("I", "re + cogn + ize", "that song."), ("An", "e + norm + ous", "wave hit the beach.")],
    [("danger + ous", "dangerous"), ("real + ity", "reality"), ("fix + able", "fixable"), ("flex + ible", "flexible")],
    ["Carney has a section on <i>-able</i> and <i>-ible</i> (p. 424), and one on <i>-ous</i> joined to a stem that isn&rsquo;t a word alone (p. 440).",
     "Carney: <i>-able</i> is the suffix still making new words, and it is fairly safe after a stem that is an English verb (p. 424). Our reading of that: a base that is a word alone, a free base, usually takes <i>-able</i>. A bound base, one that isn&rsquo;t a word alone, usually takes <i>-ible</i>.",
     "The check ends with <i>flexible</i>, where the pattern breaks: <i>flex</i> is a word, and it takes <i>-ible</i>. <i>Capable</i> breaks it the other way."],
    more_links=[("The *leg- family", "roots/leg.html", "legible, eligible"), ("Step 32", "steps/32.html", "consonant + le: -able")]))

L.append(S(46, "Words from Greek spell /f/ with <b>ph</b>, and are built from Greek parts: <b>photo</b> (light), <b>phone</b> (sound), <b>graph</b> (writing) (Watkins 2011: <i>bh&amacr;-</i>1, <i>bh&amacr;-</i>2, <i>gerbh-</i>).",
    [("photo", "photo", "Take a photo."), ("phone", "phone", "Answer the phone."), ("graph", "graph", "Read the graph."),
     ("telephone", "tele + phone", "The telephone rang."), ("photograph", "photo + graph", "A photograph of my dog."),
     ("alphabet", "alpha + bet", "Sing the alphabet."), ("photographer", "photo + graph + er", "The photographer smiled.")],
    ("<i>ph</i> in <i>phone</i>, from Greek (Watkins 2011); <i>f</i> in <i>fun</i>.", [("phone", "phone", ""), ("fun", "fun", "")]),
    ["tele + phone", "photo + graph", "photo + graph + er", "auto + graph", "para + graph", "micro + phone"],
    [("The", "photo + graph + er", "took our picture."), ("Pick up the", "tele + phone", "."), ("Say the", "alpha + bet", "."), ("Draw a", "graph", "of the results.")],
    [("graph + ic", "graphic"), ("micro + phone", "microphone"), ("para + graph", "paragraph"), ("f + i + sh", "fish")],
    ["<i>Alphabet</i> is named for the first two Greek letters, alpha and beta. Words from Greek keep ph for /f/ (Carney, p. 228).",
     "The check ends with <i>fish</i>: an English word, so its /f/ is f."],
    build_h="Build it", more_links=[("The *sem- family", "roots/sem.html", "homophone, homograph")]))


# ------------------------------------------------------------------ the families
def _sums(slug):
    """Each word of a family (not its debated words), with its parts as a sum, from roots.py."""
    import roots
    R = next(r for r in roots.ROOTS if r["slug"] == slug)
    out = {}
    for c in R["clusters"]:
        for g in c["groups"]:
            for w, parts, *_ in g:
                out[w] = " + ".join(p.strip("-") for p in parts) if parts else ""
    return R, out


def F(slug, principle, words, contrast, build, use, check, notes):
    R, sums = _sums(slug)
    for w, _ in words:
        assert w in sums, (slug, w)                         # a family's list holds the family's own words
    rows = [(w, sums[w], sent) for w, sent in words]
    cw = [(w, sums.get(w, ""), "") for w in contrast[1]]
    return {
        "slug": f"family-{slug}", "group": "family", "root": R["title"],
        "title": f"{R['name']} ({R['spell_line']}): " + ", ".join(w for w, _ in words[:4]), "kind": "One root, many words",
        "principle": principle, "words": rows, "contrast": (contrast[0], cw), "listen": None, "build_h": "Build it",
        "build": build, "use": use, "check": check, "notes": notes,
        "links": [(f"The family page, {R['title']}", f"roots/{slug}.html", "every word, how they came into English, and the lessons")],
        "source": "; ".join((f'<a href="{u}">{short_src(t)}</a>' if u else short_src(t)) for t, u in R["sources"][:2]) + ".",
        "desc": f"A spelling list for the family {R['title']}: " + ", ".join(w for w, _ in words) + ".",
    }


L.append(S(47, "The letters <b>ough</b> and <b>augh</b> are each one unit. The unit spells one vowel sound, and the word tells you which: <b>thought</b>, <b>though</b>, <b>through</b>.",
    [("thought", "", "I thought about it."), ("bought", "", "We bought some bread."), ("brought", "", "She brought her lunch."), ("fought", "", "The cats fought over a toy."),
     ("caught", "", "He caught the ball."), ("taught", "", "My aunt taught me to swim."), ("daughter", "", "Her daughter is six."), ("though", "", "It was fun, though it rained."),
     ("through", "", "Walk through the gate."), ("thorough", "", "Do a thorough job.")],
    ("One letter more each time, and a new sound each time.", [("though", "though", ""), ("through", "through", ""), ("thought", "thought", ""), ("thorough", "thorough", "")]),
    ["th + ough", "th + ough + t", "th + r + ough", "b + ough + t", "c + augh + t", "t + augh + t"],
    [("I", "thought or though", "it was Friday."), ("We walked", "through or thorough", "the park."), ("She", "bought or brought", "a gift at the store."), ("He", "caught or taught", "a cold.")],
    [("ough + t", "ought"), ("s + ough + t", "sought"), ("d + ough", "dough"), ("t + ough", "tough")],
    ["Carney treats <i>ough</i> as one unit in <i>fought</i> (p. 68). He lists <i>bought</i>, <i>brought</i>, <i>fought</i> and <i>thought</i> with <i>caught</i>, <i>daughter</i> and <i>taught</i> (p. 184).",
     "A sentence to read and to write, from Dante Wetherow: <i>I thought it through, and though it was tough, I was thorough.</i>",
     "The check ends with <i>tough</i>: there the unit is <i>ou</i>, and <i>gh</i> spells /f/, as at <a href=\"../steps/25.html\">step 25</a>."],
    build_h="Build it from its units", more_links=[("Step 25", "steps/25.html", "gh for /f/: laugh, rough, tough")]))

L.append(F("leg", "One root, three spellings: <b>leg</b> (<i>legend</i>), <b>lect</b> (<i>collect</i>) and <b>lig</b> (<i>eligible</i>). Each means to gather, to choose or to read.",
    [("legend", "We read a legend about a dragon."), ("legible", "Make your writing legible."), ("collect", "I collect stamps."), ("select", "Select a book."),
     ("election", "The class held an election."), ("lecture", "The scientist gave a lecture."), ("eligible", "Who is eligible to play?"), ("intelligent", "Dogs are intelligent.")],
    ("The base keeps its spelling when <i>-ion</i> joins: lect + ion.", ["collect", "collection", "select", "selection"]),
    ["col + lect + ion", "se + lect + ive", "e + lect + or", "il + leg + ible", "neg + lect", "dia + logue"],
    [("I keep my rocks in a", "col + lect + ion", "."), ("Please", "se + lect", "a colour."), ("Who won the", "e + lect + ion", "?"), ("Neat writing is", "leg + ible", ".")],
    [("re + col + lect", "recollect"), ("neg + lect + ful", "neglectful"), ("dia + lect", "dialect"), ("log + ic", "logic")],
    ["Collect has two l&rsquo;s because the prefix <i>con-</i> became <i>col-</i> before the l of lect. Each part brings its own.",
     "The check ends with <i>logic</i>: the same root, from Greek, spelled log (Watkins 2011)."]))

L.append(F("deuk", "One root, to lead, with two spellings: <b>duce</b> for the verb (<i>produce</i>) and <b>duct</b> before an ending (<i>production</i>).",
    [("produce", "Farms produce food."), ("product", "This product is new."), ("production", "The school play was a big production."), ("reduce", "Reduce your speed."),
     ("reduction", "The price had a reduction."), ("introduce", "Introduce your friend."), ("introduction", "Read the introduction."), ("conductor", "The conductor waved.")],
    ("<i>duce</i> for the verb, <i>duct</i> before <i>-ion</i>.", ["reduce", "reduction", "introduce", "introduction"]),
    ["pro + duce", "pro + duct + ion", "re + duce", "re + duct + ion", "con + duct + or", "e + duc + ate"],
    [("Bees", "pro + duce", "honey."), ("Read the", "intro + duct + ion", "first."), ("The", "con + duct + or", "led the band."), ("We need to", "re + duce", "waste.")],
    [("de + duct", "deduct"), ("pro + duc(e) + er", "producer"), ("e + duc + at(e) + ion", "education"), ("con + duct", "conduct")],
    ["The verb drops its e before <i>-er</i> (<i>producer</i>) and takes <i>duct</i> before <i>-ion</i> (<i>production</i>).",
     "The check ends with <i>conduct</i>, a noun and a verb with one spelling: CONduct, conDUCT. The stress moves; the spelling doesn&rsquo;t."]))

# Flow (*pleu-), 24 December 2026: the list for the first lesson path (lesson_path.py). Sentences ours, by hand, unreviewed.
L.append(F("pleu", "Six bases from one old root that meant to flow: <b>flow</b>, <b>flood</b>, <b>float</b>, <b>fleet</b>, <b>fly</b> and <b>flight</b>. Each base keeps its spelling when a part is added.",
    [("flow", "Rivers flow to the sea."), ("flowing", "The creek is flowing fast."), ("overflow", "The tub will overflow."), ("flood", "A flood came after the rain."),
     ("float", "Corks float on water."), ("fleet", "The fleet sails at dawn."), ("fly", "Geese fly south in the fall."), ("flight", "The flight was late.")],
    ("Each base has its own vowel spelling: <i>ow</i>, <i>oo</i>, <i>oa</i>, <i>ee</i>.", ["flow", "flood", "float", "fleet"]),
    ["flow + ing", "over + flow", "flood + ed", "a + float", "fleet + ing", "fly + ing"],
    [("The creek is", "flow + ing", "fast."), ("The sink may", "over + flow", "."), ("The street", "flood + ed", "last spring."), ("The raft stayed", "a + float", ".")],
    [("flow + s", "flows"), ("flood + s", "floods"), ("float + ing", "floating"), ("fleet + s", "fleets")],
    ["Each base keeps its spelling when a part is added, and the added part keeps its own.",
     "The separate check page uses words that are not in the list, built on the same bases."]))

L.append(F("sem", "<b>*sem-</b> means one, as one, together (Watkins 2011). Its Latin spellings are <b>simil</b> (like), <b>semble</b> (together) and <b>sim</b> (<i>simple</i>); its Greek one is <b>homo</b> (the same).",
    [("similar", "Your hats are similar."), ("similarity", "There is a similarity between them."), ("assemble", "Assemble the robot."), ("resemble", "You resemble your dad."),
     ("resemblance", "I see the resemblance."), ("simple", "The game is simple."), ("homophone", "<i>Two</i> and <i>too</i> are homophones."), ("assimilate", "Some prefixes assimilate to the letter after them.")],
    ("<i>as-</i> before s doubles the s: as + semble, as + simil + ate.", ["assemble", "resemble"]),
    ["as + semble", "re + semble", "simil + ar + ity", "dis + simil + ar", "homo + phone", "as + simil + ate"],
    [("Your bikes look", "simil + ar", "."), ("Let&rsquo;s", "as + semble", "the puzzle."), ("Twins", "re + semble", "each other."), ("It&rsquo;s a", "sim + ple", "recipe.")],
    [("en + semble", "ensemble"), ("simul + at(e) + ion", "simulation"), ("homo + graph", "homograph"), ("homo + nym", "homonym")],
    ["<i>Assimilate</i> names the very thing its spelling shows: <i>ad-</i> became <i>as-</i> to match the s after it.",
     "The check ends with <i>homonym</i>: Greek <i>homo</i>, the same, with <i>nym</i>, a name (Watkins 2011). <i>Same</i>, from Old Norse, and <i>some</i>, from Old English, have no parts to build."]))

L.append(F("med", "<b>*med-</b> means to measure, to take fitting steps. Its spellings are <b>mod</b> (a measure, a manner: <i>mode</i>, <i>accommodate</i>) and <b>med</b> (to treat: <i>medical</i>).",
    [("mode", "Put the phone in quiet mode."), ("model", "We built a model plane."), ("modern", "A modern house."), ("module", "Finish the first module."),
     ("medical", "She needs medical help."), ("medicine", "Take your medicine."), ("accommodate", "The cabin can accommodate six people."), ("accommodation", "We found accommodation by the lake.")],
    ("Two c&rsquo;s and two m&rsquo;s: ac + com + mod(e). Each prefix brings its own.", ["accommodate", "accommodation"]),
    ["ac + com + mod + ate", "mod + ule", "med + ic + al", "com + mod + ity", "com + mode", "med + ic + ate"],
    [("Can the van", "ac + com + mod + ate", "us all?"), ("See a doctor for", "med + ic + al", "help."), ("We finished the last", "mod + ule", "."), ("Switch to night", "mode", ".")],
    [("mod(e) + al", "modal"), ("med + ic + at(e) + ion", "medication"), ("mod + ul(e) + ate", "modulate"), ("mod + ul(e) + ar", "modular")],
    ["<i>Accommodate</i> is one of the most misspelled words in English. Its sum fixes it: ac + com + mod + ate, so two c&rsquo;s and two m&rsquo;s.",
     "The check ends with <i>modular</i>: the e of <i>module</i> drops before <i>-ar</i>, as it does before <i>-ate</i>. English&rsquo;s own word from the root, <i>must</i>, has no parts to build."]))

L.append(F("leuk", "<b>*leuk-</b> means light. Its Latin spellings are <b>lustr</b> (<i>illustrate</i>), <b>lumin</b> (<i>illuminate</i>), <b>luc</b> (<i>lucid</i>) and <b>lun</b> (<i>lunar</i>). Old English gave <b>light</b> (Watkins 2011).",
    [("illustrate", "Illustrate your story."), ("illustration", "Look at the illustration."), ("illuminate", "Lamps illuminate the street."), ("lucid", "Give a lucid answer."),
     ("translucent", "The glass is translucent."), ("lunar", "We watched a lunar eclipse."), ("light", "Turn on the light."), ("lighten", "Lighten the colour.")],
    ("Two l&rsquo;s in both: il + lustr, il + lumin.", ["illustrate", "illuminate"]),
    ["il + lustr + ate", "il + lustr + at(e) + ion", "il + lumin + ate", "trans + luc + ent", "il + lustr + ious", "light + en"],
    [("Can you", "il + lustr + ate", "the poem?"), ("A", "lun + ar", "rover drove on the moon."), ("Candles", "il + lumin + ate", "the room."), ("Frosted glass is", "trans + luc + ent", ".")],
    [("lumin + ous", "luminous"), ("e + luc + id + ate", "elucidate"), ("il + lumin + at(e) + ion", "illumination"), ("light + en + ing", "lightening")],
    ["In <i>illustrate</i> the prefix is <i>in-</i>, in, into, written <i>il-</i> before l; in <i>illegal</i> it means not. Two prefixes, spelled alike.",
     "The check ends with <i>lightening</i>, making lighter. <i>Lightning</i>, the flash, is the same family with no e. The <i>light</i> that means not heavy sounds the same and comes from another root."]))

L.append(F("per", "<b>*per-</b> means to try, to risk. Its Latin spellings are <b>peri</b> (<i>experiment</i>, <i>experience</i>), <b>pert</b> (<i>expert</i>) and <b>peril</b>. Its Greek spelling is <b>pir</b> (<i>empirical</i>). Old English gave <b>fear</b> (Watkins 2011).",
    [("experiment", "We did an experiment with ice."), ("experimental", "The plane is experimental."), ("experience", "Camp was a good experience."),
     ("experienced", "He is an experienced pilot."), ("expert", "Ask an expert."), ("expertise", "We need her expertise."),
     ("perilous", "The path up the hill was perilous."), ("empirical", "Science needs empirical tests.")],
    ("One spelling, two sounds: <i>per</i> is closed in experiment, <i>pe</i> is open in experience.", ["experiment", "experience"]),
    ["ex + peri + ment", "ex + peri + ence", "ex + pert", "peril + ous", "ex + peri + ment + al", "em + pir + ic + al"],
    [("We set up an", "ex + peri + ment", "with magnets."), ("Ask an", "ex + pert", "."), ("Crossing the ice was", "peril + ous", "."), ("Travel is a great", "ex + peri + ence", ".")],
    [("ex + peri + ment + ation", "experimentation"), ("ex + peri + ent + ial", "experiential"), ("ex + pert + ise", "expertise"), ("fear + ful", "fearful")],
    ["<i>Experiential</i> has a t where <i>experience</i> has a c: <i>-ence</i> and <i>-ential</i>, as in <i>essence</i> and <i>essential</i>.",
     "The check ends with <i>fearful</i>: the same root, from Old English (Watkins 2011)."]))

L.append(F("sign", "<b>sign</b> means a mark. Its g is silent in <i>sign</i>, <i>design</i> and <i>assign</i>, and said in <i>signal</i>, <i>signature</i> and <i>signify</i>. The spelling keeps it everywhere, so the family stays in view.",
    [("sign", "The sign says stop."), ("signal", "Wait for the signal."), ("signature", "Write your signature here."), ("design", "Design a flag."),
     ("designer", "She is a designer."), ("assign", "I will assign the jobs."), ("assignment", "Hand in your assignment."),
     ("resign", "He will resign from the team."), ("signify", "What does a red light signify?"), ("significant", "It was a significant day.")],
    ("The g is silent in <i>sign</i> and said in <i>signal</i>: the i is long in one and short in the other.", ["sign", "signal"]),
    ["sign + al", "sign + ature", "de + sign", "de + sign + er", "as + sign + ment", "sign + i + fy"],
    [("Stop at the", "sign", "."), ("The ship sent a", "sign + al", "."), ("Please", "de + sign", "a poster."), ("Your", "sign + ature", "goes at the bottom.")],
    [("de + sign + ate", "designate"), ("re + sign + ation", "resignation"), ("sign + i + fic + ance", "significance"), ("con + sign", "consign")],
    ["<i>Assign</i> has two s&rsquo;s because the prefix <i>ad-</i> became <i>as-</i> before the s of sign. Each part brings its own.",
     "<i>Seal</i> has no g: it came through Anglo-French <i>seal</i> from Latin <i>sigillum</i>, a little sign (Merriam-Webster)."]))

L.append(F("steg", "<b>tect</b> means covered. <i>Protect</i> is to cover in front; <i>detect</i>, to take the cover off. Every ending and prefix joins tect without changing it; what changes is the sound around the t.",
    [("protect", "A fence can protect the garden."), ("protection", "The roof gives protection from the rain."), ("protective", "The lab has protective glasses."),
     ("protector", "A screen protector keeps the glass safe."), ("protected", "The seeds are protected from the frost."), ("unprotected", "The plants were left unprotected."),
     ("overprotective", "The rule felt overprotective."), ("detect", "Can you detect the smell of smoke?"), ("detective", "The case was solved by a detective."),
     ("detector", "The smoke detector beeped.")],
    ("The t is said in <i>protect</i>. In <i>protection</i> it joins the i of -ion, and ti spells sh.", ["protect", "protection"]),
    ["pro + tect + ion", "pro + tect + ive", "pro + tect + or", "un + pro + tect + ed", "de + tect + ive", "pro + tect + ive + ly"],
    [("The fence gives", "pro + tect + ion", "from the wind."), ("The smoke", "de + tect + or", "beeped."), ("The seeds were left", "un + pro + tect + ed", "."),
     ("The case was solved by a", "de + tect + ive", ".")],
    [("over + pro + tect + ive", "overprotective"), ("pro + tect + ive + ness", "protectiveness"), ("de + tect + ion", "detection"), ("un + de + tect + ed", "undetected")],
    ["Before a t, Latin&rsquo;s g became c: <i>tegere</i>, to cover, and <i>t&emacr;ctus</i>, covered (Allen and Greenough, &sect;15.10). English borrowed the past form, so the part is tect.",
     "After /t/ or /d/, -ed is a syllable of its own: pro-tec-ted. -ive keeps its e before -ly and -ness: <i>protectively</i>, <i>protectiveness</i>."]))

L.append(F("form", "<b>form</b> means a shape. <i>Inform</i> is to put a shape into a mind: to tell. Every word here keeps form, even where the beat moves off it.",
    [("form", "Fill in the form."), ("inform", "The sign will inform you of the rules."), ("information", "The map has information about the park."),
     ("formal", "The letter was formal."), ("informal", "The party was informal."), ("transform", "Heat can transform ice into water."),
     ("uniform", "The team has a blue uniform."), ("reform", "The town will reform its rules."), ("platform", "The train stops at the platform."),
     ("formation", "The geese flew in a V formation.")],
    ("In <i>inform</i>, in- means into. In <i>informal</i>, in- means not.", ["inform", "informal"]),
    ["in + form", "in + form + ation", "in + form + al", "trans + form", "uni + form", "form + al + ity"],
    [("The map gives", "in + form + ation", "about the park."), ("Heat can", "trans + form", "ice into water."), ("The team has a blue", "uni + form", "."),
     ("The party was", "in + form + al", ".")],
    [("mis + in + form + ation", "misinformation"), ("re + form + er", "reformer"), ("con + form + ity", "conformity"), ("in + form + ative", "informative")],
    ["English has no <i>informate</i>, so -ation is written whole: in + form + ation. <i>Education</i> keeps <i>educate</i> inside it: educat(e) + ion.",
     "<i>Perform</i> and the adjective <i>former</i> look like form words and aren&rsquo;t: the family page explains."]))

L.append(F("aug", "<b>author</b> comes from Latin <i>auctor</i>, from <i>auge&omacr;</i>, to increase (Wiktionary). Every word here keeps author, even where the beat moves off its first syllable.",
    [("author", "We read a book by a famous author."), ("authority", "The town has the authority to close the road."),
     ("authorize", "Only the office can authorize a trip."), ("authorship", "The authorship of the poem is unknown."),
     ("coauthor", "The book was written with a coauthor."), ("authorized", "Only authorized cars can park here."),
     ("unauthorized", "No unauthorized cars may park in the lot."), ("authorization", "The trip needs authorization from the school."),
     ("augment", "Lamps augment the sunlight in the room."), ("auction", "The old desk sold at an auction.")],
    ("Say AU-thor, then au-THOR-i-ty. The beat moves; the part stays author.", ["author", "authority"]),
    ["co + author", "author + ity", "author + ize", "author + ship", "un + author + iz(e) + ed", "aug + ment"],
    [("The town has the", "author + ity", "to close the road."), ("We read a book by a famous", "author", "."),
     ("Only", "author + iz(e) + ed", "cars can park here."), ("The old desk sold at an", "auct + ion", ".")],
    [("author + iz(e) + ation", "authorization"), ("aug + ment + ation", "augmentation"), ("co + author + s", "coauthors"), ("author + ship", "authorship")],
    ["The h of <i>author</i> came in the 1500s, and the first sign it was said is from 1617 (Upward and Davidson, p. 160).",
     "Before -ity the beat moves: au-THOR-i-ty. The spelling of author holds."]))

L.append(F("spek", "<b>spec</b> and <b>spect</b> mean look. Before a vowel, <i>ci</i> spells one sound: <i>special</i>. Before a consonant it spells two: <i>specific</i>.",
    [("special", "Today is a special day."), ("species", "This species of frog lives in trees."),
     ("specific", "Give one specific example."), ("spectacle", "The fireworks were a spectacle."),
     ("inspect", "Inspect the bike before the ride."), ("respect", "We respect the rules of the game."),
     ("expect", "We expect rain by noon."), ("suspicion", "The open gate raised suspicion."),
     ("telescope", "The telescope showed the rings of Saturn."), ("spice", "Cinnamon is a spice.")],
    ("<i>special</i>: ci spells one sound. <i>specific</i>: c and i spell two.", ["special", "specific"]),
    ["spec + ial", "spec + ific", "in + spect + ion", "ex + (s)pect", "su + spic + ion", "tele + scope"],
    [("The museum has a", "spec + imen", "of every beetle."), ("The", "in + spect + or", "checked each seat belt."),
     ("The storm was", "un + ex + (s)pect + ed", "."), ("A", "micro + scope", "shows what the eye can&rsquo;t.")],
    [("spec + ial + ist", "specialist"), ("re + spect + ful", "respectful"), ("su + spic + ious", "suspicious"), ("ex + (s)pect + ation", "expectation")],
    ["<i>Expect</i> is ex + spect with one s: the x already ends in that sound.",
     "In <i>special</i> and <i>suspicion</i> the seam falls between the c and the i, as it falls between t and i in <i>action</i>."]))

L.append(F("gno", "These words come from a root meaning <b>know</b>. After a prefix its g is written and said: <i>cognition</i>, <i>diagnosis</i>. Without one it is not written: <i>noble</i>.",
    [("know", "I know the way home."), ("knowledge", "Reading adds to your knowledge."),
     ("acknowledge", "Please acknowledge the email."), ("recognize", "I didn&rsquo;t recognize the song."),
     ("notice", "Did you notice the new sign?"), ("notion", "She had a notion to bake bread."),
     ("noble", "The knight did a noble deed."), ("normal", "Today was a normal day."),
     ("narrate", "Who will narrate the play?"), ("ignore", "Ignore the noise and keep reading.")],
    ("<i>noble</i>: no g. <i>ignoble</i>: the g comes back after the prefix.", ["noble", "ignoble"]),
    ["know + n", "re + cogn + ize", "not(e) + able", "narr + at(e) + or", "ab + norm + al", "dia + gnos + is"],
    [("The book was", "un + know + n", "to me."), ("Our", "ac + quaint + ance", "lives next door."),
     ("The doctor made a", "dia + gnos + is", "."), ("The whale was", "e + norm + ous", ".")],
    [("re + cognit + ion", "recognition"), ("narr + at(e) + ive", "narrative"), ("ignor(e) + ance", "ignorance"), ("know + ledge + able", "knowledgeable")],
    ["The k of <i>know</i> is silent and joins the n in one unit.",
     "<i>Could</i> has an l that was never said. It was added to match <i>should</i> and <i>would</i>."]))

L.append(F("skei", "<b>sci</b> means know. In <i>science</i>, s and c spell /s/. In <i>conscious</i>, s, c and i spell /sh/.",
    [("science", "We did a science test today."), ("scientist", "The scientist looked at the cells."),
     ("scientific", "She wrote a scientific report."), ("conscience", "His conscience told him to say sorry."),
     ("conscious", "Is the patient conscious yet?"), ("unconscious", "The fish seemed unconscious, then swam off."),
     ("omniscient", "The narrator of the book is omniscient."), ("prescient", "Her warning about the storm was prescient."),
     ("ski", "We ski down the small hill."), ("rescind", "The club may rescind the new rule.")],
    ("<i>science</i>: s and c spell /s/. <i>conscious</i>: s, c and i spell /sh/.", ["science", "conscious"]),
    ["sci + ence", "sci + ent + ist", "con + sci + ous", "con + sci + ence", "omni + sci + ent", "re + scind"],
    [("The", "sci + ent + ist", "checked the water."), ("Be", "con + sci + ous", "of the step."),
     ("She", "re + scind + ed", "the offer."), ("The", "ski + er", "raced down the slope.")],
    [("sci + ent + ific", "scientific"), ("con + sci + ous + ness", "consciousness"), ("sub + con + sci + ous", "subconscious"), ("pre + sci + ent", "prescient")],
    ["<i>Conscience</i> and <i>conscious</i> share con + sci. Only the suffixes differ: -ence and -ous.",
     "Watkins (2011, <i>skei-</i>) traces Latin <i>sc&imacr;re</i>, to know, to an older sense: to separate one thing from another."]))

L.append(F("ar", "<b>art</b> means skill or craft. It comes from a root meaning <b>fit together</b>, as do <b>arm</b> and <b>harmon</b>.",
    [("art", "We hung our art in the hall."), ("artist", "The artist mixed blue and yellow."),
     ("artistic", "He has an artistic eye."), ("artful", "The fox made an artful escape."),
     ("artificial", "The flowers on the table are artificial."), ("arm", "Raise your arm to ask a question."),
     ("disarm", "A smile can disarm an angry friend."), ("harmony", "The choir sang in harmony."),
     ("harmonious", "The garden is calm and harmonious."), ("harmonize", "The two singers harmonize well.")],
    ("<i>harmony</i>: a weak o. <i>harmonious</i>: a long o. Same part, harmon.", ["harmony", "harmonious"]),
    ["art + ist", "art + ist + ic", "art + less", "dis + arm", "harmon + y", "harmon + ize"],
    [("The", "art + ist", "signed the painting."), ("The guards were", "un + arm + ed", "."),
     ("The band played in", "harmon + y", "."), ("That plant is", "art + i + fic + ial", ".")],
    [("art + ful", "artful"), ("un + arm + ed", "unarmed"), ("dis + harmon + y", "disharmony"), ("harmon + ic", "harmonic")],
    ["<i>Harmony</i> is harmon + y, not harm + ony. <i>Harm</i> is from another root (Watkins 1985, <i>kormo-</i>; Watkins 2011 lists <i>harmony</i> under <i>ar-</i>).",
     "The arm you raise and the arm in <i>army</i> come from one form of the root (Watkins 2011)."]))

L.append(F("ghend", "<b>hend</b> and <b>hens</b> mean take hold of. The verbs have <b>hend</b>. Before <i>-ion</i>, <i>-ive</i> and <i>-ible</i> the base is <b>hens</b>.",
    [("comprehend", "Read it twice to comprehend it."), ("comprehension", "The test checks reading comprehension."),
     ("apprehensive", "He felt apprehensive before the race."), ("comprehensive", "The guide is comprehensive."),
     ("surprise", "The party was a surprise."), ("comprise", "Ten chapters comprise the book."),
     ("prison", "The old prison is now a museum."), ("prey", "The hawk watched its prey."),
     ("predator", "The fox is a predator."), ("forget", "Don&rsquo;t forget your lunch.")],
    ("<i>comprehend</i>: hend in the verb. <i>comprehension</i>: hens before -ion.", ["comprehend", "comprehension"]),
    ["com + pre + hend", "com + pre + hens + ion", "sur + prise", "pred + at(e) + or", "for + get + t + ing", "prison + er"],
    [("The class was", "ap + pre + hens + ive", "about the test."), ("The owl is a", "pred + at(e) + or", "."),
     ("I", "for + got", "my hat."), ("The map is", "com + pre + hens + ive", ".")],
    [("re + pre + hens + ible", "reprehensible"), ("in + com + pre + hens + ible", "incomprehensible"),
     ("un + for + get + t + able", "unforgettable"), ("im + prison", "imprison")],
    ["<i>Comprehend</i> has two prefixes before its base: com and pre.",
     "The verb has d and the longer word has s: comprehend, comprehension; extend, extension."]))

L.append(F("skribh", "<b>scribe</b> and <b>script</b> mean write. The verbs keep scribe and the nouns take script: Latin&rsquo;s b became p before t (Allen and Greenough, &sect;15.6).",
    [("scribe", "Long ago, books were copied by a scribe."), ("scribble", "Please don&rsquo;t scribble on the desk."),
     ("describe", "Describe the weather today."), ("description", "Write a description of your room."),
     ("prescribe", "Rules prescribe how the game is played."), ("prescription", "The pharmacy filled the prescription."),
     ("subscribe", "Click here to subscribe to the newsletter."), ("subscription", "The magazine comes with a subscription."),
     ("script", "The play has a long script."), ("manuscript", "The old manuscript was written by hand.")],
    ("<i>describe</i> has a b; <i>description</i> has a p.", ["describe", "description"]),
    ["de + scribe", "de + script + ion", "pre + script + ion", "sub + scribe", "manu + script", "scrib(e) + b + le"],
    [("Write a", "de + script + ion", "of your room."), ("The pharmacy filled the", "pre + script + ion", "."),
     ("Please don&rsquo;t", "scrib(e) + b + le", "on the desk."), ("The old", "manu + script", "was written by hand.")],
    [("in + script + ion", "inscription"), ("sub + script + ion", "subscription"), ("de + script + ive", "descriptive"), ("non + de + script", "nondescript")],
    ["Latin&rsquo;s b became p before t: <i>scr&imacr;bere</i>, <i>scr&imacr;ptus</i> (Allen and Greenough, &sect;15.6). So the verbs have scribe and the nouns script.",
     "English took <i>scribble</i> whole. Read against scribe, the e is gone and the b is doubled, which keeps the i short."]))

STEP_LISTS = L
