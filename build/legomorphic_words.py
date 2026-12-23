"""Legomorphic Notation for every word in the ask-and-answer lines.

Each word is written once in a short code (W below), following the marking cards
(marking_cards.json) and the rules in the manual. The code expands to the same
letters-and-marks form the marking cards use, so the result can be dropped into the
marking-system page, and it is drawn here at the Sounds to Sentences deck's scale.

THE CODE, unit by unit, left to right
    c.st    consonants, one sound each (black letters, a black circle each); a vowel letter among them would stay red with
            its own black circle
    q.qu    qu, the pair that always comes together: a black bond bar under both letters and a black circle under each,
            since the q spells k and the u spells w (squirrel, equipment). The u stays red, as a vowel letter. The bar ties q to
            the u it never comes without, and tells a reader counting red letters that this u isn't the syllable's vowel;
            the two circles count its two sounds, as the path does (qu is k and w at step 4, as x is k and s). Where qu
            spells k alone (antique, conquer) it is k.qu: the bar and one circle, the u silent, as in buy (8 November 2026)
            The letter x (six, box) stays c.x, with one black circle, though it spells k and s: ruled 8 November 2026, since x
            isn't known to cause common reading or spelling errors. Sound-box guides count it as two sounds
    k.kn    a consonant unit: two letters, one sound (black bond bar, one circle); also a doubled spelling that nothing
            reaches toward (k.ll in will, k.ck in pick): the box waits for an ending. A vowel letter in the unit stays
            red, as the silent u of k.bu in buy does (8 November 2026)
    g.sh    sh, th, ch (green letters, green bond bar, one green circle). g.ti is the sh sound spelled ti (notation): a
            green bar and circle for the sound, with the t black and the i red, since the letters keep their own
            colours (8 November 2026). The same goes for g.ci (special), g.si (vision, mansion) and g.ssi (mission):
            two or three letters spelling one sound that none of them spells alone (Dante, 29 November 2026)
    x.ll    a pair in a block box (black bond bar, one circle): the vowel protector, boxed only where a vowel comes after
            it in the word and the box stops that vowel's reach (filling, hopping, edge). The bar stays when the box comes:
            the bar says the two letters spell one sound, and the box says a reach is stopped. A cluster takes 'box N' on
            the same terms and no bar, since each of its letters keeps a sound of its own (dusty, wanted)
    x.sh    sh or th in a block box (cashing, gather): green letters, green bar and one green circle inside the box;
            x.tch keeps its t black, its ch green and its green bar under all three, as g.tch does in catch (catching).
            With nothing after them they stay g.sh, g.th and g.tch
    s.a     a vowel that keeps its short sound (cup)
    l.o     a vowel that spells its name (bar)
    b.o     a bare vowel: it borrows another vowel's sound, or is unstressed (no cup, no bar)
    w.o     a vowel letter that spells two sounds, a consonant sound and then a vowel sound: the o of one
            (two circles under the one letter, black then red; no cup, no bar)
    t.ee    a vowel unit of two or more letters (red letters, red bond bar, one red circle). A silent h joins the vowel
            unit after it, black on the red bar (t.ho in honest, t.hou in hour): h is a breath shaped by the vowel that
            follows it, so where it isn't said it belongs with that vowel (ruled 13 November 2026)
    r.ar    an r-controlled unit (vowel red, r black, red bond bar, one red circle)
    le      the final -le unit (both letters red, red bond bar, one red circle)
    k.gu    gu where the u only keeps the g hard (guess, guide; dialogue is k.gu and a silent e), and k.gi, gi said j
            before a vowel (legion), whose i sends the vault as the i of g.ti does. The marking rules are gathered in
            mark_check.py (20 November 2026), which tests every code against them
    e0      a silent e in a cone of silence, with no vault
    z.g     a silent consonant letter standing alone in a cone of silence: black, no circle. The rule (ruled 12
            November 2026): a silent consonant is bonded into its unit by default (kn in knife, mb in lamb, wr in
            write); it takes a cone only when another form of the same word says it, an inert letter in Carney's sense
            (1994: 41), as the g of sign does in signal. Bonding it would split the unit in the other form; the cone
            keeps it in the same place in every form. Following Carney and Venezky. The k of know stays bonded,
            though Carney calls it inert because of acknowledge: there the /k/ is spelled ck across the prefix's seam
    e>      a silent e in a cone, with a vault back to the long vowel before it
    ap      the red apostrophe of a contraction, standing in for the vowel it drops, with no circle (don’t, as the
            marking card draws I’m)
    |       a syllable break (each syllable gets its own swoop)
    +       a morpheme seam
After a semicolon, by unit number (counting from 0, skipping | and +; a group such as c.nt is one unit):
    vault A>B     a vault from the sounded vowel in unit A back to the vowel in unit B. A may be a consonant unit that
                  holds a vowel letter, which sends the vault: the i of g.ti in notation, as the create family deck
                  draws creation (the t and i spell sh together, and the i still makes the a long). Only a letter
                  the spelling gives the job sends one (20 November 2026): a y, a vowel that takes a dropped e's place
                  across a seam (making, notate), or an i before another vowel (experience, notation), or an e doing the
                  same (simultaneous), or the silent e of -le across one consonant to a stressed vowel (table, cycle;
                  21 November 2026). A long vowel in an open syllable of one part with no such letter after it (over,
                  tiger) takes its long mark and no vault
    bv A>B       a vault from unit A that the box at unit B stops (bv A>B-C for a box over units B to C)
    nudge A>B     a nice-nudge from the vowel in unit A to the c or g in unit B (B may be a box, as the dg of nudge)
    box A         a block box around the cluster in unit A (box A-B for units A to B)
    seam N        a morpheme seam after letter N (counting letters from 0), for a seam inside a unit: notat + ion
                  puts the seam between the t and the i of g.ti
    schwa N       a weak vowel (21 November 2026): a small ə over unit N, one per unit, so over a team as a whole (the a
                  of about, the ou of famous). The symbol is Johann Andreas Schmeller's (1820s), now the IPA's
    says N oo     a vowel spelling another vowel's sound (21 November 2026): the sound, small, over unit N: oo over the o
                  From 23 December 2026 'says N oo' draws the wave: the oo of soon is a wavy bond bar under a team (set from the
                  pronouncing dictionary, wave_units) and one wave over a single letter (to, do, who). 'says N ʊ' on an oo team
                  draws nothing: the oo of book is unmarked.
                  of do, u over the o of come, o over the a of was, ee over the y of happy. After Romalda Spalding's
                  marking (The Writing Road to Reading, 1957), which numbers a phonogram's sounds; ours writes the sound
    cup N         the short mark over letter N inside a vowel unit, where the unit says that letter's short sound: the e
                  of head, bread and friend, the o of honest, the u of young (ruled 13 November 2026)

Run:  python3 legomorphic_words.py            checks every word and prints a summary
      python3 legomorphic_words.py --cards    writes legomorphic_words_cards.json (marking-cards form)
"""
# The ə and the borrowed sounds (21 November 2026) are hidden for now while they are checked (Dante, 23 November 2026):
# on the site a switch on the Notations page shows them; drawings without classes (cards, prints) leave them out.
SHOW_OVER = False
import math, json, sys, pathlib

W = {
 # ---- ELP list 1, Kindergarten
 "a": "b.a ; schwa 0", "and": "s.a c.nd", "I": "l.I", "is": "s.i c.s", "it": "s.i c.t", "the": "g.th b.e ; schwa 1", "to": "c.t b.o ; says 1 oo",
 "you": "c.y t.ou", "he": "c.h l.e", "she": "g.sh l.e", "was": "c.w b.a c.s ; says 1 u", "of": "b.o c.f ; says 0 u",
 # ---- list 2, CV
 "go": "c.g l.o", "me": "c.m l.e", "my": "c.m l.y", "we": "c.w l.e", "be": "c.b l.e", "no": "c.n l.o", "by": "c.b l.y",
 # ---- list 3
 "come": "c.c b.o c.m e0 ; says 1 u", "some": "c.s b.o c.m e0 ; says 1 u", "one": "w.o c.n e0", "put": "c.p b.u c.t ; says 1 ʊ", "said": "c.s t.ai c.d",
 "two": "k.tw b.o ; says 1 oo", "see": "c.s t.ee", "look": "c.l t.oo c.k ; says 1 ʊ", "why": "k.wh l.y", "try": "c.tr l.y",
 # ---- list 4, digraphs
 "that": "g.th s.a c.t", "this": "g.th s.i c.s", "with": "c.w s.i g.th", "then": "g.th s.e c.n", "when": "k.wh s.e c.n",
 "much": "c.m s.u g.ch", "wish": "c.w s.i g.sh", "pick": "c.p s.i k.ck", "which": "k.wh s.i g.ch",
 # ---- list 5
 "where": "k.wh r.er e0", "small": "c.sm b.a k.ll ; says 1 ah", "are": "r.ar e0", "have": "c.h s.a c.v e0", "into": "s.i c.n + | c.t b.o ; says 3 oo",
 "there": "g.th r.er e0", "they": "g.th t.ey", "want": "c.w b.a c.nt ; says 1 ah", "what": "k.wh b.a c.t ; says 1 u", "like": "c.l l.i c.k e>",
 "little": "c.l s.i x.tt | le ; bv 3>2", "play": "c.pl t.ay",
 # ---- list 6, long vowel with silent e
 "take": "c.t l.a c.k e>", "five": "c.f l.i c.v e>", "gave": "c.g l.a c.v e>", "made": "c.m l.a c.d e>", "these": "g.th l.e c.s e>",
 "those": "g.th l.o c.s e>", "use": "l.u c.s e>", "white": "k.wh l.i c.t e>", "write": "k.wr l.i c.t e>", "here": "c.h l.e c.r e>",
 "make": "c.m l.a c.k e>", "ate": "l.a c.t e>", "came": "c.c l.a c.m e>", "ride": "c.r l.i c.d e>",
 # ---- list 7
 "who": "k.wh b.o ; says 1 oo", "again": "b.a | c.g t.ai c.n ; schwa 0", "any": "b.a c.n | b.y ; says 0 e ; says 2 ee", "could": "c.c t.oul c.d ; says 1 ʊ", "would": "c.w t.oul c.d ; says 1 ʊ",
 "from": "c.fr b.o c.m ; says 1 u", "give": "c.g s.i c.v e0", "once": "w.o c.n c.c e0 ; nudge 3>2", "walk": "c.w t.al c.k", "were": "c.w r.er e0",
 "good": "c.g t.oo c.d ; says 1 ʊ", "her": "c.h r.er",
 # ---- list 8, r-controlled
 "over": "l.o | c.v r.er", "before": "c.b l.e + | c.f r.or e0", "first": "c.f r.ir c.st", "hurt": "c.h r.ur c.t",
 "for": "c.f r.or", "under": "s.u c.n | c.d r.er", "start": "c.st r.ar c.t",
 # ---- list 9
 "because": "c.b l.e + | c.c t.au c.s e0", "been": "c.b t.ee c.n ; seam 1", "both": "c.b l.o g.th", "buy": "k.bu l.y", "old": "l.o c.ld",
 "does": "c.d b.o + e0 c.s ; says 1 u", "goes": "c.g l.o + e0 c.s", "many": "c.m b.a c.n | b.y ; says 1 e ; says 3 ee", "pull": "c.p b.u k.ll ; says 1 ʊ", "their": "g.th r.eir",
 # ---- list 10, vowel teams
 "please": "c.pl t.ea c.s e0", "each": "t.ea g.ch", "eat": "t.ea c.t", "say": "c.s t.ay", "green": "c.gr t.ee c.n", "read": "c.r t.ea c.d",
 "right": "c.r t.igh c.t", "too": "c.t t.oo", "keep": "c.k t.ee c.p", "away": "b.a | c.w t.ay ; schwa 0", "blue": "c.bl t.ue",
 # ---- list 11, diphthongs
 "how": "c.h t.ow", "round": "c.r t.ou c.nd", "found": "c.f t.ou c.nd", "draw": "c.dr t.aw", "down": "c.d t.ow c.n", "brown": "c.br t.ow c.n",
 "new": "c.n t.ew", "now": "c.n t.ow", "our": "t.ou c.r", "out": "t.ou c.t", "saw": "c.s t.aw", "grow": "c.gr t.ow", "own": "t.ow c.n",
 "show": "g.sh t.ow", "know": "k.kn t.ow",
 # ---- list 12
 "around": "b.a | c.r t.ou c.nd ; schwa 0", "very": "c.v s.e c.r | b.y ; says 3 ee", "wash": "c.w b.a g.sh ; says 1 ah", "work": "c.w r.or c.k", "your": "c.y r.our",
 "done": "c.d b.o + c.n e0 ; says 1 u", "eight": "t.eigh c.t", "find": "c.f l.i c.nd", "kind": "c.k l.i c.nd", "laugh": "c.l t.au k.gh",
 "only": "l.o c.n | c.l b.y ; says 3 ee", "pretty": "c.pr b.e x.tt | b.y ; bv 3>2 ; says 1 i ; says 3 ee", "together": "c.t b.o | c.g s.e x.th | r.er ; bv 5>4 ; schwa 1", "warm": "c.w r.ar c.m",
 # ---- list 13, multisyllabic
 "every": "s.e c.v | r.er | b.y ; says 3 ee", "going": "c.g l.o + | s.i k.ng", "open": "l.o | c.p b.e c.n ; schwa 2", "always": "b.a c.l | c.w t.ay c.s ; says 0 ah",
 "better": "c.b s.e x.tt | r.er ; bv 3>2", "carry": "c.c b.a x.rr | b.y ; bv 3>2 ; says 3 ee", "funny": "c.f s.u x.nn + | b.y ; bv 3>2 ; says 3 ee",
 "yellow": "c.y s.e x.ll | t.ow", "today": "c.t b.o | c.d t.ay ; schwa 1", "myself": "c.m l.y + | c.s s.e c.lf", "never": "c.n s.e c.v | r.er",
 "seven": "c.s s.e c.v | b.e c.n ; schwa 3", "other": "b.o g.th | r.er ; says 0 u", "water": "c.w b.a c.t | r.er ; says 1 ah", "people": "c.p t.eo | c.p le",
 # ---- the operator forms that are not on the ELP lists, and not
 "am": "s.a c.m", "has": "c.h s.a c.s", "had": "c.h s.a c.d", "do": "c.d b.o ; says 1 oo", "did": "c.d s.i c.d", "can": "c.c s.a c.n",
 "will": "c.w s.i k.ll", "shall": "g.sh s.a k.ll", "should": "g.sh t.oul c.d ; says 1 ʊ", "may": "c.m t.ay", "might": "c.m t.igh c.t", "must": "c.m s.u c.st",
 "not": "c.n s.o c.t",
}

# Words that are marked for the key to the marks only. They are in none of the lines and none of the lists.
KEY_ONLY = {"nice": "c.n l.i c.c e> ; nudge 3>2"}
# Pieces drawn on their own with no syllable swoop, because they are a syllable in some words and not in others
# (the ed of played and wanted, the n't of can't and isn't). A tool that draws one adds it here.
NO_SWOOP = set()

def code_of(word):
    return W[word] if word in W else KEY_ONLY[word]

# Words whose marking rests on a choice the cards and the manual do not settle outright.
# word(s) -> (how it is marked here, what the choice is)
CHOICES = [
 ("I", "a long mark over I", "The manual's legend and step 1 give I the long mark. The older marking card for a and I shows no mark."),
 ("one, once", "two circles under the o, black and then red", "The o spells /w/ and then the short u sound. Rule 1 asks for a circle for each sound, so the o carries two. None of your cards shows two circles under a single letter, so this is rule 1 applied and not a mark you have drawn. With one circle the word shows two circles for three sounds."),
 ("use", "a single circle under the long u", "Long u spells its name, and your 44-sounds sheet counts it as a single vowel. Said slowly it is /y/ and then /oo/, the two sounds that take a circle each in you. New has the same question if you say it nyoo."),
 ("two", "a black bond bar under tw", "The silent w is joined to t as a consonant unit, like kn and wr. It could instead join the vowel."),
 ("goes, does", "a seam after go and do, then e in a cone, then s", "The manual says do + es and go + es. The e of -es is treated as a silent e. The alternative is an oe vowel unit."),
 ("want, myself", "no box around nt or lf", "A cluster takes the box only where a vowel comes after it in the word and the box stops that vowel's reach (wanted, selfish). Nothing follows nt in want or lf in myself, so they stay plain, as and and must do."),
 ("under", "no box and no blocked vault", "The n closes the first syllable and the d opens the second, as the p and k of napkin do on your card, which has no box. If nd is boxed, a blocked vault from the e follows."),
 ("better, pretty, funny, carry", "a blocked vault from the last vowel to the box", "As in getting and happy. Little has none, following its own marking card, and yellow has none because a vowel unit does not send."),
 ("over, open", "a long mark and no vault", "Ruled for step 28 on 10 November 2026 and held for every word on 20 November: no letter causes a long first vowel in a one-part word, so nothing sends a vault (tiger, silent, table, bacon). A vault needs a sender the spelling gives: a silent e, a y, a vowel that takes a dropped e's place (making), or an i before another vowel (experience, notation)."),
 ("here", "h, long e, r, and a silent e with a vault", "It follows the ELP's own long-vowel list. The alternative is an r-controlled unit with a cone, like there and where. Your r-controlled card marks hear as h + ear with two circles, so the two spellings of that word differ by a circle here."),
 ("there, where", "an er unit, then e in a cone", "By analogy with were in the manual. The unit spells the air sound, and no mark shows that."),
 ("our, your, their", "our and eir as r-controlled units of three letters", "As the cards do for air and ear."),
 ("into, myself", "a seam between the two words", "Seams are drawn for the endings -ing, -es and -y, and where two whole words join and both keep their meaning."),
 ("away, around, again, always, before, because, today, together; said", "no seam", "The first parts a-, al-, be- and to- no longer mean what the small words mean, and said changes its stem. If you want them, seams can go in after a-, al-, be- and to-. Ruled for before on 8 November 2026: be|fore takes a seam, as a compound bound by use."),
 ("into, myself", "nothing crosses the seam", "Into has two consonants before its o and no box, and myself has an e one consonant after the y and no vault. These seams join two whole words, and your ball page says that seam is a wall. The seam in funny is different: it stands before an ending, and your y-sender page has the y send across it and the nn stop it."),
 ("before, because", "a long mark over the e of be-", "Marked as be is marked on its own, as away and today keep the bare a and o of a and to. Said quickly this e is weak, so a bare e is also defensible. In because nothing sends a vault, since au is a unit. Ruled for before on 8 November 2026: be- ends an open syllable at a morpheme boundary, so its e keeps the long mark."),
 ("a, the, away, around, again, today, together, open, seven", "the unstressed vowel is bare", "A weak vowel takes no cup and no bar, as the e of chicken does on its card."),
 ("any, many, very, every, only, pretty, carry, funny", "final y is red and bare", "As in silly and pony on the cards."),
 ("buy", "the silent u is red, on the black bar of the bu unit, with one black circle", "Ruled 8 November 2026: a vowel letter stays red inside a unit, as the legend says vowel letters are red, and the bar and circle still say bu spells b. Until then the u was black, as your Session 1 slide drew it."),
 ("look, good, too; how, now, down, brown, grow, show, own, know; eat, read; said, again; been", "a vowel unit with a red bond bar and nothing more", "Units with two sounds are marked alike. The manual lists this as still to decide."),
 ("because, laugh, people", "au and eo as vowel units; gh as a consonant unit", "One-off spellings, marked by the general rule for units."),
 ("old, both, only, find, kind", "a long mark and no vault", "The vowel spells its name before two consonants, so nothing sends a vault."),
 ("find, kind, old, round, found", "no box around nd or ld", "Nothing follows nd or ld in these words, so nothing is boxed. In finding and older a vowel does follow, but the box protects a short vowel and these have none, so the family keeps no box, as rolling does."),
 ("water", "the syllable break is wat-er", "Other, any, many, very, seven and never keep the consonant with their short first vowel, and water is treated the same way because its a spells a short sound. The dictionary breaks it wa-ter."),
 ("every", "ev, er, y in three syllables", "Said carefully. In running speech the middle syllable is often dropped."),
 ("carry", "the a is bare", "Most Canadians say this a like the e of very, so it borrows, as in any and many. Said with the a of cat, it takes a cup."),
 ("was, is, has, does, goes, these, those, use, please, because, always; of", "s spelling /z/ and f spelling /v/ are unmarked", "The notation has no mark for a consonant letter borrowing another's sound."),
 ("funny", "a seam after the doubled n", "Fun + y is a live join, and your y-sender page puts the seam after the doubled letters. Pretty, carry and better get a box and no seam, as inherited doubles do on your medial-double page. Happy takes the seam, ruled 9 November 2026: hap is no longer said alone, but happen, hapless and mishap show the join."),
 ("little, yellow, better, pretty, funny, carry", "the doubled letters stay in the first syllable", "As chick|en and ball|oon on the cards. Your medial-double page writes rab·bit, which splits the pair."),
 ("never, seven, every, very", "a short mark, with no vault and no box", "A single consonant stands before the next vowel and the first vowel is still short, as your medial-v page describes. Nothing in the marks explains it."),
 ("from", "the o is bare", "Most Canadian speakers say it with the short u sound, so it borrows. Said with a short o, it would take a cup."),
 ("any, many, pretty", "the first vowel is bare", "Each borrows another vowel's short sound: the a spells short e, and the e of pretty spells short i. Your y-sender page lists pretty with a short e."),
 ("walk", "al as a vowel unit", "The silent l joins the vowel, as in could. Small and always keep a sounded l, so their a is bare."),
 ("put, pull; was, want, what, wash, water, small, always; of, some, come, one, once, done, does, other; to, do, who, two, into, today, together", "the vowel is bare", "Rule 7, decided on 6 October, applied word by word. Each of these borrows another vowel's sound."),
 ("please, because, one, once, are, were, there, where, before", "a silent e in a cone, with no vault", "Rules 4 and 7 name give, have, come, some and done. Every other silent e that makes no vowel long is marked the same way."),
 ("what, when, which, why, where, white, who", "wh as a black unit with one circle", "As kn and wr are marked. Green is kept for sh, th and ch. In who the unit spells /h/, and no mark shows that."),
 ("warm, work", "ar and or as r-controlled units", "After w, ar spells the or sound and or spells the er sound. No mark shows the change."),
]

VOWEL_KINDS = {"s", "l", "b", "w", "t", "r", "le"}
# A boxed unit that holds a green digraph: which of its letters are green. The t of tch stays black with no circle of its own,
# as the marking cards draw match, and the green bar runs under all three letters, as in catch; a boxed sh or th (cashing,
# gather) stays green all through.
GREEN_IN_BOX = {"tch": (1, 2), "sh": (0, 1), "th": (0, 1)}

_CMU = None
_VPH = {"AA", "AE", "AH", "AO", "AW", "AY", "EH", "ER", "EY", "IH", "IY", "OW", "OY", "UH", "UW"}
WAVE_NOT_FOUND = set()                                    # words with a vowel team whose sounds could not be lined up: no wave, listed by the build

def wave_units(word, units):
    """The vowel teams of a word that spell the oo of soon (ruled 23 December 2026: "a wave under every team with this
    sound"). The codes do not record which sound a team spells (oo is one unit in soon and in book), so the sound comes
    from the CMU pronouncing dictionary: the word's vowel units are lined up in order with its vowel sounds, and a team
    lined up with UW takes the wave. A y sound before it (few, cue) leaves the bar straight, unless the letter y spells
    that sound (you). A word the dictionary lacks, or whose vowels do not line up, gets no wave and is recorded."""
    global _CMU
    vu = [i for i, u in enumerate(units) if u["kind"] in VOWEL_KINDS]
    if not any(units[i]["kind"] == "t" for i in vu): return []
    if _CMU is None:
        import cmudict; _CMU = cmudict.dict()
    for pron in _CMU.get(word.lower(), []):
        ph = [x.rstrip("012") for x in pron]
        vp = [(x, ph[k - 1] if k else "") for k, x in enumerate(ph) if x in _VPH]
        if len(vp) != len(vu): continue
        return [i for i, (x, prev) in zip(vu, vp) if units[i]["kind"] == "t" and x == "UW"
                and (prev != "Y" or (i and units[i - 1]["text"].lower().endswith("y")))]
    WAVE_NOT_FOUND.add(word)
    return []

def wave_on(marks, u):
    """Put the wave on a unit: a team's own bond bar turns wavy, and a single letter gets one wave above it."""
    if u["kind"] == "t":
        for m in marks:
            if m["type"] == "blendbar" and m["from"] == u["cols"][0] and m["to"] == u["cols"][-1]: m["wave"] = True
    elif not any(m["type"] == "waveover" and m["cols"] == u["cols"] for m in marks):
        marks.append({"type": "waveover", "cols": u["cols"]})

def _wave(x1, x2, y, F, stroke, cls):
    """A wavy line from x1 to x2: the bond bar of a team that spells the oo of soon, or the mark over the o of to."""
    f = lambda v: f"{v:.1f}"
    n = max(2, round((x2 - x1) / (0.29 * F))); n += n % 2
    step = (x2 - x1) / n; amp = 0.085 * F
    d = f"M{f(x1)} {f(y)}" + "".join(f" q{f(step / 2)} {f(-amp if i % 2 == 0 else amp)} {f(step)} 0" for i in range(n))
    return f'<path{cls} d="{d}" fill="none" stroke="{stroke}" stroke-width="{f(0.05 * F)}" stroke-linecap="round"/>'

def parse(word):
    """Expand a word's code into units, letters and marks (marking-cards form, plus 'cone')."""
    main, *ann = [p.strip() for p in code_of(word).split(";")]
    letters, marks, units, sylls, col, start = [], [], [], [], 0, 0
    for tok in main.split():
        if tok == "|": sylls.append((start, col - 1)); start = col; continue
        if tok == "+": marks.append({"type": "seam", "after": col - 1}); continue
        if tok == "le": kind, s = "le", "le"
        elif tok in ("e0", "e>"): kind, s = tok, "e"
        elif tok == "ap": kind, s = "ap", "’"
        else:
            kind, _, s = tok.partition(".")
            assert kind in ("c", "k", "q", "g", "x", "s", "l", "b", "w", "t", "r", "z") and s, (word, tok)
        cols = list(range(col, col + len(s)))
        own = lambda ch: "vowel" if ch.lower() in "aeiou" else "consonant"   # a letter's own colour: vowel letters are red
        if kind == "c":
            for ch in s: letters.append({"ch": ch, "type": own(ch)})
            for c in cols: marks.append({"type": "dot", "cols": [c], "color": "consonant"})
        elif kind == "k":
            for ch in s: letters.append({"ch": ch, "type": own(ch)})
            marks += [{"type": "blendbar", "from": cols[0], "to": cols[-1], "color": "consonant"}, {"type": "dot", "cols": cols, "color": "consonant"}]
        elif kind == "q":                                    # qu: one unit, two sounds, so one bar and a circle under each letter
            assert s.lower() == "qu", (word, tok)
            for ch in s: letters.append({"ch": ch, "type": own(ch)})
            marks.append({"type": "blendbar", "from": cols[0], "to": cols[-1], "color": "consonant"})
            for c in cols: marks.append({"type": "dot", "cols": [c], "color": "consonant"})
        elif kind == "g":
            sl = s.lower()                                    # a capital at the start of a sentence: She, The (13 November 2026)
            assert sl in ("sh", "th", "ch", "tch", "ti", "ci", "si", "ssi", "tu", "su", "ssu", "sci"), (word, tok)   # tu and su: ruled 3 December 2026; sci (conscious): ruled 4 December 2026
            for ch in s: letters.append({"ch": ch, "type": "team" if sl in ("sh", "th", "ch") or (sl == "tch" and ch.lower() != "t") else own(ch)})
            marks += [{"type": "blendbar", "from": cols[0], "to": cols[-1], "color": "team"}, {"type": "dot", "cols": cols, "color": "team"}]
        elif kind == "x":                                    # the box adds to the bar, never replaces it: a green digraph gets its bar below
            for ch in s: letters.append({"ch": ch, "type": "consonant"})
            marks.append({"type": "block", "from": cols[0], "to": cols[-1]})
            if s not in GREEN_IN_BOX: marks.append({"type": "blendbar", "from": cols[0], "to": cols[-1], "color": "consonant"})
            marks.append({"type": "dot", "cols": cols, "color": "consonant"})
        elif kind in ("s", "l", "b"):
            assert len(s) == 1 and s.lower() in "aeiouy", (word, tok)
            letters.append({"ch": s, "type": "vowel"})
            if kind == "s": marks.append({"type": "breve", "col": col})
            if kind == "l": marks.append({"type": "macron", "col": col})
            marks.append({"type": "dot", "cols": cols, "color": "vowel"})
        elif kind == "w":                                    # one letter, two sounds: a circle for each, side by side under it
            assert len(s) == 1 and s.lower() in "aeiouy", (word, tok)
            letters.append({"ch": s, "type": "vowel"})
            marks += [{"type": "dot", "cols": cols, "color": "consonant", "dx": -0.13}, {"type": "dot", "cols": cols, "color": "vowel", "dx": 0.13}]
        elif kind in ("t", "le"):
            assert len(s) >= 2, (word, tok)
            # a silent h at the head of a vowel unit stays black, as the r of an r-controlled unit does (hour, honest)
            for k_, ch in enumerate(s): letters.append({"ch": ch, "type": "consonant" if (k_ == 0 and ch == "h" and kind == "t") else "vowel"})
            marks += [{"type": "blendbar", "from": cols[0], "to": cols[-1], "color": "vowel"}, {"type": "dot", "cols": cols, "color": "vowel"}]
        elif kind == "r":
            assert "r" in s and len(s) >= 2, (word, tok)
            for ch in s: letters.append({"ch": ch, "type": "consonant" if ch == "r" else "vowel"})
            marks += [{"type": "blendbar", "from": cols[0], "to": cols[-1], "color": "vowel"}, {"type": "dot", "cols": cols, "color": "vowel"}]
        elif kind == "z":                                    # silent consonant, alone in a cone: no circle, as e0 has none
            assert len(s) == 1 and s.lower() not in "aeiou", (word, tok)
            letters.append({"ch": s, "type": "consonant"}); marks.append({"type": "cone", "col": col})
        elif kind == "ap":                                   # red, like the vowel it stands in for; it has no sound, so no circle
            letters.append({"ch": "’", "type": "vowel"})
        elif kind == "e0":
            letters.append({"ch": "e", "type": "vowel"}); marks.append({"type": "cone", "col": col})
        elif kind == "e>":
            target = [u for u in units if u["kind"] == "l"]
            assert target, (word, "e> needs a long vowel before it")
            letters.append({"ch": "e", "type": "vowel"}); marks.append({"type": "vault", "from": target[-1]["cols"][0], "to": col})
        units.append({"kind": kind, "cols": cols, "text": s})
        col += len(s)
    sylls.append((start, col - 1))
    for a in ann:
        if a.startswith("says "):                           # a vowel spelling another vowel's sound: that sound, small, over it
            _, n_, snd = a.split(); u = units[int(n_)]
            assert u["kind"] in ("b", "t", "l") and snd.isalpha() and len(snd) <= 3, (word, a)   # l: a long vowel whose name is borrowed (elite, a call open 21 November)
            if snd == "oo":                                 # the oo of soon (ruled 23 December 2026): a wave, under a team or over one letter
                wave_on(marks, u); continue
            if snd == "ʊ" and u["text"] == "oo": continue  # the oo of book goes unmarked (ruled 23 December 2026)
            marks.append({"type": "over", "cols": u["cols"], "text": snd}); continue
        op, arg = a.split()
        src, _, dst = arg.partition(">")
        rng = lambda x: (units[int(x.split("-")[0])]["cols"][0], units[int(x.split("-")[-1])]["cols"][-1])
        if op == "vault":
            u = units[int(src)]
            send = u["cols"][-1] if u["kind"] == "le" else u["cols"][0] if u["kind"] in VOWEL_KINDS else next(   # le: from its e (table)
                (c for c, ch in zip(u["cols"], u["text"]) if u["kind"] in ("k", "g") and ch.lower() in "aeiouy"), None)
            assert send is not None and units[int(dst)]["kind"] == "l", (word, a)
            marks.append({"type": "vault", "from": units[int(dst)]["cols"][0], "to": send, "cone": False})
        elif op == "bv":                                  # a vowel, or a silent e in a cone, whose vault a box stops (funny, edge)
            assert units[int(src)]["kind"] in VOWEL_KINDS | {"e0"}, (word, a)
            su = units[int(src)]; f, t = rng(dst)
            marks.append({"type": "blockedvault", "from": su["cols"][-1] if su["kind"] == "le" else su["cols"][0], "blockFrom": f, "blockTo": t})
        elif op == "nudge":                               # to the c or g, which may sit inside a boxed unit (the dg of nudge)
            u = units[int(dst)]; cg = [c for c, ch in zip(u["cols"], u["text"]) if ch in "cg"]
            assert cg, (word, a)
            marks.append({"type": "nudge", "from": units[int(src)]["cols"][0], "to": cg[-1]})
        elif op == "box":
            f, t = rng(arg); marks.append({"type": "block", "from": f, "to": t})
        elif op == "seam":
            assert 0 <= int(arg) < col - 1, (word, a)
            marks.append({"type": "seam", "after": int(arg)})
        elif op == "schwa":                               # a weak vowel: ə over the whole unit
            u = units[int(arg)]
            assert u["kind"] in ("b", "t", "s", "l"), (word, a)
            marks.append({"type": "over", "cols": u["cols"], "text": "ə"})
        elif op == "cup":                                 # a vowel unit spelling the short sound of one of its letters: the cup over that letter
            c = int(arg); u = next(u for u in units if c in u["cols"])
            assert u["kind"] == "t" and letters[c]["ch"].lower() in "aeiouy", (word, a)
            marks.append({"type": "breve", "col": c})
        else: raise ValueError((word, a))
    for i in wave_units(word, units): wave_on(marks, units[i])   # teams that spell the oo of soon, found from the pronouncing dictionary
    if word not in NO_SWOOP:                              # endings that are a syllable in some words and not in others get none
        for a, b in sylls: marks.append({"type": "swoop", "from": a, "to": b})
    for u in units:                                       # a green digraph inside a block box keeps its green letters, bar and circle
        if u["kind"] == "x" and u["text"] in GREEN_IN_BOX:
            a, b = GREEN_IN_BOX[u["text"]]; c0 = u["cols"][0]
            for c in range(c0 + a, c0 + b + 1): letters[c]["type"] = "team"
            for m in marks:
                if m["type"] == "dot" and m["cols"] == u["cols"]: m["color"] = "team"
            marks.append({"type": "blendbar", "from": c0, "to": u["cols"][-1], "color": "team"})
    spelled = "".join(l["ch"] for l in letters)
    assert spelled == word, (word, spelled)
    n_sounds = sum(1 for m in marks if m["type"] == "dot")
    return {"word": word, "letters": letters, "marks": marks, "units": units, "syllables": sylls, "sounds": n_sounds}

def card_spec(word):
    p = parse(word)
    return {"letters": p["letters"], "marks": p["marks"]}

# ------------------------------------------------------------------ drawing, at the deck's scale
# Every measure is a multiple of the letter size F, taken from the word builds in Session 1
# (bond bar at +0.30 F under the baseline, circle at +0.56 F, swoop at +0.85 F, long mark at -0.91 F ...).
# The swoop came down from +0.73 F to +0.85 F on 7 November 2026, everywhere the notation is drawn, so it reads as a
# smile under the circles rather than a line hugging them; a word drawing grew from 2.36 F to 2.48 F tall to hold it.
# The vaults were trimmed on 8 November 2026: a vault sent from an i or j leaves above its dot (the i of notation's -ion
# touched it), and where a vowel takes a vault and sends one, the arrow lands right of centre and the next vault leaves
# left of it, so the two no longer meet (the a of notate and notation).
SWOOP, HEIGHT = 0.85, 2.48
INK, RED, GREEN, BLUE, QUIET = "var(--ink)", "var(--verb)", "var(--subject)", "var(--modal)", "var(--soft)"   # the cone is drawn in the soft text grey, which shows from the back of a room
# How far each Lexend letter's ink reaches left and right of its centre, as a share of the letter size (measured from the font).
INKX = {"a": (.285, .246), "b": (.252, .279), "c": (.236, .248), "d": (.286, .261), "e": (.262, .270), "f": (.165, .194), "g": (.293, .254),
        "h": (.235, .234), "i": (.076, .080), "j": (.164, .086), "k": (.221, .279), "l": (.063, .062), "m": (.398, .399), "n": (.235, .234),
        "o": (.276, .271), "p": (.253, .278), "q": (.284, .248), "r": (.139, .205), "s": (.208, .198), "t": (.176, .183), "u": (.240, .244),
        "v": (.271, .276), "w": (.384, .381), "x": (.281, .282), "y": (.290, .288), "z": (.195, .211), "I": (.176, .167),
        "C": (.293, .317), "S": (.265, .266),             # for Christmas and Santa Claus, measured the same way in Lexend 400
        "M": (.334, .334), "W": (.474, .474), "F": (.203, .251),   # for Monday, Wednesday and February (13 November 2026)
        "A": (.325, .325), "B": (.242, .292), "D": (.276, .326), "E": (.209, .232), "G": (.335, .340), "H": (.282, .282), "J": (.271, .271), "K": (.268, .331), "L": (.202, .234), "N": (.298, .298), "O": (.343, .343), "P": (.219, .272), "Q": (.343, .343), "R": (.249, .297), "T": (.253, .253), "U": (.282, .282), "V": (.334, .334), "X": (.319, .319), "Y": (.320, .320), "Z": (.270, .275),   # the rest of the capitals, for sentences on the builder (13 November 2026)
        "’": (.060, .060)}
BAR = 0.33          # the bond bar sits this far under the baseline, clear of the tails of g and y
FILL = {"consonant": INK, "vowel": RED, "team": GREEN}

CONE_FIT = True       # a cone stretches up to a tall letter and down to one that hangs (12 November 2026)

def slot(word):
    """Letter spacing as a share of the letter size: wider where the word has an m or a w, which are wide letters."""
    return 0.76 if any(ch in word for ch in "mw") else 0.67

FOCUS = {}      # word -> (first letter, last letter): draw the marks of that stretch only, the rest in plain letters


def _focus(p, a, b):
    """A copy of a parsed word with only one stretch marked (3 December 2026): an affix stands out from an unmarked base.
    A unit that straddles the edge comes whole (the ti of act + ion). The seam at the edge of the stretch is kept."""
    import copy
    p = copy.deepcopy(p)
    for u in p["units"]:
        if u["cols"][0] <= b and u["cols"][-1] >= a: a, b = min(a, u["cols"][0]), max(b, u["cols"][-1])
    for i, L in enumerate(p["letters"]):
        if not a <= i <= b: L["type"] = "consonant"
    def inside(m):
        if m["type"] == "seam": return m["after"] in (a - 1, b)
        pos = list(m.get("cols", [])) + [m[k] for k in ("col", "from", "to") if k in m]
        return bool(pos) and all(a <= c <= b for c in pos)
    p["marks"] = [m for m in p["marks"] if inside(m)]
    return p


def svg_word(word, F=80.0, x0=0.0, cls=True):
    """(markup, width, height) for one marked word. Layers carry classes nz1..nz9 so a strip can bring them in in order:
    1 circles, 2 circle colours, 3 swoops, 4 bond bars, 5 letters, 6 short and long marks, 7 boxes, 8 cones, vaults and nudges, 9 seams.
    With classes on, the word also carries a band (class wt) that stands in for its letters while only its sounds show."""
    p = parse(word)
    if word in FOCUS: p = _focus(p, *FOCUS[word])
    S, M, G = slot(word) * F, 0.30 * F, 0.22 * F
    B, H = 1.44 * F, HEIGHT * F
    seams = sorted(m["after"] for m in p["marks"] if m["type"] == "seam")
    n = len(p["letters"])
    room = [0.0] * n                                         # extra room after a letter
    for s in seams: room[s] += G
    for i, L in enumerate(p["letters"]):                     # an apostrophe takes half a slot, as in type, so its neighbours close in
        if L["ch"] == "’":
            if i: room[i - 1] -= 0.25 * S
            if i < n - 1: room[i] -= 0.25 * S
    box_ends = {m["to"] for m in p["marks"] if m["type"] == "block"}
    for m in p["marks"]:                                     # a cone must clear the letter before it (the m of come), and a box (the dg of nudge)
        c = m["col"] if m["type"] == "cone" else (m["to"] if m["type"] == "vault" and m.get("cone", True) else None)
        if c and (c - 1) not in seams:
            need = (INKX[p["letters"][c - 1]["ch"]][1] + 0.415 + (0.12 if (c - 1) in box_ends else 0)) * F
            if need > S: room[c - 1] += need - S
    shift = [sum(room[:i]) for i in range(n)]
    X = lambda i: x0 + M + S * (i + 0.5) + shift[i]
    mid = lambda cols: sum(X(c) for c in cols) / len(cols)
    width = 2 * M + S * n + sum(room[:n - 1])
    k = lambda n_: f' class="nz{n_}"' if cls else ""
    f = lambda v: f"{v:.1f}"
    out = []
    if cls:                                                  # a soft band where the letters will stand, for the click that shows the sounds alone
        x1 = X(0) - (INKX[p["letters"][0]["ch"]][0] + 0.05) * F
        x2 = X(n - 1) + (INKX[p["letters"][n - 1]["ch"]][1] + 0.05) * F
        out.append(f'<rect class="wt" x="{f(x1)}" y="{f(B - 0.56 * F)}" width="{f(x2 - x1)}" height="{f(0.56 * F)}" rx="{f(0.12 * F)}" fill="var(--line)"/>')
    # A vault leaves over a cup or a bar. It leaves over a borrowed sound (the ee over the y of quickly) only where that
    # sound is drawn: it is hidden for now (SHOW_OVER), so a y sends its vault from just over the y (28 November 2026).
    has_top = {m["col"] for m in p["marks"] if m["type"] in ("breve", "macron")} | {c for m in p["marks"] if m["type"] == "waveover" for c in m["cols"]} | ({c for m in p["marks"] if m["type"] == "over" for c in m["cols"]} if SHOW_OVER else set())
    def leaves(col):                                         # how far above the baseline a vault leaves its sender: over its cup or bar, over the dot of an i or j, or over the letter
        if col in has_top: return 1.10
        return 0.97 if p["letters"][col]["ch"] in "ij" else 0.74
    takes = {m["from"] for m in p["marks"] if m["type"] == "vault"}    # vowels a vault lands on
    sends = {m["to"] for m in p["marks"] if m["type"] == "vault"}      # and vowels that send one
    dots = [{"x": mid(m["cols"]) + m.get("dx", 0) * F, "lo": min(m["cols"]), "hi": max(m["cols"]), "color": m["color"]} for m in p["marks"] if m["type"] == "dot"]
    def arrow(x, y, dx, dy, size, sw, colour, layer, tip=False):
        """An arrowhead. tip: it ends an arc (a vault or a nudge), and carries the class tip so a walk can bring it in
        once its arc has finished drawing (28 November 2026)."""
        d = math.hypot(dx, dy) or 1; dx, dy = dx / d, dy / d; th = 0.5; c, s = math.cos(th), math.sin(th)
        a = (x + size * (-dx * c + dy * s), y + size * (-dx * s - dy * c)); b = (x + size * (-dx * c - dy * s), y + size * (dx * s - dy * c))
        kk = f' class="nz{layer} tip"' if (cls and tip) else k(layer)
        return f'<path{kk} d="M{f(a[0])} {f(a[1])} L{f(x)} {f(y)} L{f(b[0])} {f(b[1])}" fill="none" stroke="{colour}" stroke-width="{f(sw)}" stroke-linecap="round" stroke-linejoin="round"/>'
    for m in p["marks"]:                                    # boxes and seams sit behind the letters
        if m["type"] == "block":
            x1 = X(m["from"]) - max(0.30, INKX[p["letters"][m["from"]]["ch"]][0] + 0.075) * F     # the box clears the ink of a wide letter (the k of pick)
            x2 = X(m["to"]) + max(0.30, INKX[p["letters"][m["to"]]["ch"]][1] + 0.075) * F
            out.append(f'<rect{k(7)} x="{f(x1)}" y="{f(B - 0.84 * F)}" width="{f(x2 - x1)}" height="{f(0.96 * F)}" rx="{f(0.10 * F)}" fill="none" stroke="{BLUE}" stroke-width="{f(0.036 * F)}"/>')
        if m["type"] == "seam":
            x = (X(m["after"]) + X(m["after"] + 1)) / 2
            low = 0.38 if any(abs(d["x"] - x) < 0.15 * F for d in dots) else 0.46     # stop short of a circle under the seam (the ti of notation)
            out.append(f'<line{k(9)} x1="{f(x)}" y1="{f(B - 0.95 * F)}" x2="{f(x)}" y2="{f(B + low * F)}" stroke="{BLUE}" stroke-width="{f(0.03 * F)}" stroke-dasharray="{f(0.057 * F)} {f(0.057 * F)}"/>')
        if m["type"] in ("cone", "vault") and m.get("cone", True):
            col_ = m["col"] if m["type"] == "cone" else m["to"]
            ex, ch_ = X(col_), p["letters"][col_]["ch"]
            tall, hangs = CONE_FIT and ch_ in "bdfhklt", CONE_FIT and ch_ in "gjpqy"
            if tall or hangs:      # a tall letter stretches the cone up to its ascender; one that hangs down stretches it down to its tail
                cy, ry = (B - 0.40 * F, 0.52 * F) if tall else (B - 0.14 * F, 0.50 * F)
                out.append(f'<ellipse{k(8)} cx="{f(ex)}" cy="{f(cy)}" rx="{f(0.37 * F)}" ry="{f(ry)}" fill="none" stroke="{QUIET}" stroke-width="{f(0.038 * F)}" stroke-linecap="round" stroke-dasharray="{f(0.012 * F)} {f(0.078 * F)}"/>')
            else:
              out.append(f'<circle{k(8)} cx="{f(ex)}" cy="{f(B - 0.26 * F)}" r="{f(0.37 * F)}" fill="none" stroke="{QUIET}" stroke-width="{f(0.038 * F)}" stroke-linecap="round" stroke-dasharray="{f(0.012 * F)} {f(0.078 * F)}"/>')
    out.append(f'<g{k(5)} font-family="Lexend, system-ui, sans-serif" font-size="{f(F)}" font-weight="400" text-anchor="middle">'
               + "".join(f'<text x="{f(X(i))}" y="{f(B)}" fill="{FILL[L["type"]]}">{L["ch"]}</text>' for i, L in enumerate(p["letters"])) + "</g>")
    over_cols = {c for m in p["marks"] if m["type"] == "over" for c in m["cols"]}
    bar_cols = {m["col"] for m in p["marks"] if m["type"] == "macron"}
    for m in p["marks"]:
        t = m["type"]
        if t == "blendbar" and m.get("wave"):              # a team that spells the oo of soon: its bar is a wave
            out.append(_wave(X(m["from"]) - 0.257 * F, X(m["to"]) + 0.257 * F, B + BAR * F, F, FILL[m["color"]], k(4)))
        elif t == "waveover":                               # one letter that spells the oo of soon (to, do, who): a wave above it, always shown
            x = mid(m["cols"]); out.append(_wave(x - 0.29 * F, x + 0.29 * F, B - 0.88 * F, F, RED, k(6)))
        elif t == "blendbar":
            out.append(f'<line{k(4)} x1="{f(X(m["from"]) - 0.257 * F)}" y1="{f(B + BAR * F)}" x2="{f(X(m["to"]) + 0.257 * F)}" y2="{f(B + BAR * F)}" stroke="{FILL[m["color"]]}" stroke-width="{f(0.05 * F)}" stroke-linecap="round"/>')
        elif t == "macron":
            x = X(m["col"]); out.append(f'<line{k(6)} x1="{f(x - 0.279 * F)}" y1="{f(B - 0.91 * F)}" x2="{f(x + 0.279 * F)}" y2="{f(B - 0.91 * F)}" stroke="{RED}" stroke-width="{f(0.05 * F)}" stroke-linecap="round"/>')
        elif t == "over":                                   # ə or a borrowed sound, small and red, over the unit
            if not cls and not SHOW_OVER: continue          # hidden for now (23 November 2026): printed cards and plain drawings leave it out
            x = mid(m["cols"]); fs = 0.50 if m["text"] == "ə" else 0.40
            yy = 0.98 if any(p["letters"][c]["ch"] in "ijl" for c in m["cols"]) else 0.80   # clear the dot of an i, the top of an l
            if bar_cols & set(m["cols"]): yy = 1.16                    # a long vowel borrowing a sound (elite): the sound sits over its bar
            ko = ' class="nz6 ovr"' if cls else ""          # ovr: hidden on the site unless the reader switches it on
            out.append(f'<text{ko} x="{f(x)}" y="{f(B - yy * F)}" font-family="Lexend, system-ui, sans-serif" font-size="{f(fs * F)}" text-anchor="middle" fill="{RED}">{m["text"]}</text>')
        elif t == "breve":
            x = X(m["col"]); out.append(f'<path{k(6)} d="M{f(x - 0.257 * F)} {f(B - 0.975 * F)} Q{f(x)} {f(B - 0.775 * F)} {f(x + 0.257 * F)} {f(B - 0.975 * F)}" fill="none" stroke="{RED}" stroke-width="{f(0.05 * F)}" stroke-linecap="round"/>')
        elif t == "vault":
            xs, xt = X(m["to"]), X(m["from"])               # 'to' is the sender, 'from' the vowel made long
            if m["to"] in takes: xs -= 0.08 * F               # a vowel that takes a vault and sends one (the a of notation): the two ends part
            ys = B - 0.63 * F if m.get("cone", True) else B - leaves(m["to"]) * F
            ex, ey = xt + (0.16 if m["from"] in sends else 0.05) * F, B - 1.12 * F
            if m["from"] in over_cols: ex, ey = xt + 0.40 * F, B - 1.00 * F   # the vault lands beside the borrowed sound, not through it (elite)
            c1 = (xs - 0.04 * F, B - 1.40 * F); c2 = (ex + 0.41 * F, B - 1.40 * F)
            out.append(f'<path{k(8)} d="M{f(xs)} {f(ys)} C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(ex)} {f(ey)}" fill="none" stroke="{BLUE}" stroke-width="{f(0.043 * F)}" stroke-linecap="round"/>')
            out.append(arrow(ex, ey, ex - c2[0], ey - c2[1], 0.12 * F, 0.043 * F, BLUE, 8, tip=True))
        elif t == "blockedvault":
            kb = ' class="nz8 bvx"' if cls else ""          # bvx: the blocked vault can be hidden site-wide (the switch on the Notations page)
            xv, bx = X(m["from"]), (X(m["blockFrom"]) + X(m["blockTo"])) / 2
            ys = B - leaves(m["from"]) * F
            yx = B - 1.07 * F
            out.append(f'<path{kb} d="M{f(xv)} {f(ys)} Q{f((xv + bx) / 2 + 0.10 * F)} {f(B - 1.52 * F)} {f(bx + 0.07 * F)} {f(yx)}" fill="none" stroke="{BLUE}" stroke-width="{f(0.043 * F)}" stroke-linecap="round"/>')
            d = 0.08 * F
            out.append(f'<path{kb} d="M{f(bx - d)} {f(yx - d)} L{f(bx + d)} {f(yx + d)} M{f(bx + d)} {f(yx - d)} L{f(bx - d)} {f(yx + d)}" fill="none" stroke="{RED}" stroke-width="{f(0.05 * F)}" stroke-linecap="round"/>')
        elif t == "nudge":
            # Under the letters, from the vowel back to the c or g (tightened 28 November 2026). Where nothing hangs below the
            # baseline between its ends, it dips just under the letters. Where a letter's tail (g, y, p, q, j) or a bond bar
            # (the ei of ceiling, the dg of nudge) is in its way, it runs flatter, in the gap between the bar and the circles.
            sx, tx = X(m["from"]), X(m["to"]); d = 1 if sx > tx else -1
            lo_c, hi_c = min(m["from"], m["to"]), max(m["from"], m["to"])
            tails = any(p["letters"][c]["ch"] in "gypqj" for c in range(lo_c, hi_c + 1))
            barred = any(b["type"] == "blendbar" and b["from"] <= hi_c and b["to"] >= lo_c for b in p["marks"])
            a, b = sx - d * 0.07 * F, tx + d * 0.08 * F          # from under the vowel to under the c or g, clear of a cone
            if barred or tails:
                y0, yd = B + 0.405 * F, B + 0.475 * F
            else:
                y0, yd = B + 0.17 * F, B + 0.45 * F
            out.append(f'<path{k(8)} d="M{f(a)} {f(y0)} Q{f((a + b) / 2)} {f(yd)} {f(b)} {f(y0)}" fill="none" stroke="{BLUE}" stroke-width="{f(0.043 * F)}" stroke-linecap="round"/>')
            out.append(arrow(b, y0, b - (a + b) / 2, y0 - yd, (0.09 if barred or tails else 0.11) * F, 0.043 * F, BLUE, 8, tip=True))
    for d in dots:
        out.append(f'<circle{k(1)} cx="{f(d["x"])}" cy="{f(B + 0.56 * F)}" r="{f(0.072 * F)}" fill="{INK}"/>')
        if d["color"] != "consonant":
            out.append(f'<circle{k(2)} cx="{f(d["x"])}" cy="{f(B + 0.56 * F)}" r="{f(0.072 * F)}" fill="{FILL[d["color"]]}"/>')
    for m in p["marks"]:
        if m["type"] == "swoop":
            inside = [d for d in dots if d["lo"] >= m["from"] and d["hi"] <= m["to"]]
            assert inside, (word, "a syllable with no sound")
            xl, xr = min(d["x"] for d in inside) - 0.107 * F, max(d["x"] for d in inside) + 0.107 * F
            if len(inside) == 1: xl, xr = xl - 0.10 * F, xr + 0.10 * F
            out.append(f'<path{k(3)} d="M{f(xl)} {f(B + SWOOP * F)} Q{f((xl + xr) / 2)} {f(B + (SWOOP + 0.2) * F)} {f(xr)} {f(B + SWOOP * F)}" fill="none" stroke="{BLUE}" stroke-width="{f(0.046 * F)}" stroke-linecap="round"/>')
    return "".join(out), width, H

def svg_strip(words, F=80.0, gap=None, label=None, cls=True, extra_class="", css_height=None):
    """Several marked words in one SVG, side by side."""
    gap = 0.55 * F if gap is None else gap
    x, parts = 0.0, []
    for w in words:
        g, wd, H = svg_word(w, F, x, cls)
        parts.append(f'<g data-word="{w}">{g}</g>'); x += wd + gap
    width = x - gap if words else 0
    H = HEIGHT * F
    label = label or ("Marked: " + ", ".join(words))
    style = f' style="width:{width:.0f}px;max-width:100%;height:auto"' if css_height is None else f' style="height:{css_height}px;width:auto;max-width:100%"'
    klass = ("nz " + extra_class).strip()
    return f'<svg class="{klass}" viewBox="0 0 {width:.0f} {H:.0f}" role="img" aria-label="{label}"{style}>' + "".join(parts) + "</svg>", width, H

ONE_MARK = ("circle", "swoop", "short", "long", "bond", "r", "box", "cone", "vault", "nudge", "bv", "seam", "schwa", "says", "apostrophe", "wave")

def svg_one_mark(word, mark, F=58.0, label=None, css_height=None):
    """A word with one mark drawn and nothing else, for the legend: the letters in ink and only that mark's lines. The
    r-controlled unit keeps its red vowel and its one circle, as its definition says, and the red apostrophe stays red.
    The marks are told apart by the layers svg_word draws (circles, swoops, bars, short and long marks, boxes, the cone
    layer, seams) and, inside the cone layer, by shape and place: a cone is a ring, a vault arcs above the letters, a
    nudge runs under them."""
    import re
    assert mark in ONE_MARK, mark
    g, wd, H = svg_word(word, F, 0.0, cls=True)
    B = 1.44 * F
    num = r"-?\d+(?:\.\d+)?"
    letters = re.search(r'<g class="nz5".*?</g>', g, re.S).group(0)
    if mark == "apostrophe":
        letters = re.sub(r'fill="var\(--(?:verb|subject)\)">([^<’]+)<', r'fill="var(--ink)">\1<', letters)
    elif mark != "r":
        letters = re.sub(r'fill="var\(--(?:verb|subject)\)"', 'fill="var(--ink)"', letters)
    els = [e for e in re.findall(r"<[^>]+/>", g) if 'class="wt"' not in e]
    layer = lambda e: (re.search(r'class="(nz\d)\b', e) or [None, None])[1]
    ys = lambda e: [float(v) for v in re.findall(r"(?:y1|y2|cy)=\"(" + num + r")\"", e)] or \
                   [float(v) for v in re.findall(num + r"\s+(" + num + r")", (re.search(r' d="([^"]+)"', e) or [0, ""])[1])]
    above = lambda e: max(ys(e)) < B
    below = lambda e: min(ys(e)) > B
    test = {
        "circle": lambda e: layer(e) in ("nz1", "nz2"),
        "swoop": lambda e: layer(e) == "nz3",
        "short": lambda e: layer(e) == "nz6" and e.startswith("<path") and " q" not in e,
        "long": lambda e: layer(e) == "nz6" and e.startswith("<line"),
        "bond": lambda e: layer(e) == "nz4",
        "box": lambda e: layer(e) == "nz7",
        "cone": lambda e: layer(e) == "nz8" and e.startswith("<circle"),
        "vault": lambda e: layer(e) == "nz8" and e.startswith("<path") and above(e),
        "nudge": lambda e: layer(e) == "nz8" and e.startswith("<path") and below(e),
        "bv": lambda e: layer(e) == "nz8" and e.startswith("<path") and above(e),
        "seam": lambda e: layer(e) == "nz9",
        "apostrophe": lambda e: False,
        "wave": lambda e: layer(e) in ("nz4", "nz6") and e.startswith("<path") and " q" in e,
    }
    if mark in ("schwa", "says"):                     # the small text over a vowel: the ə, or the sound it borrows
        tx = re.findall(r'<text class="nz6(?: ovr)?"[^>]*>[^<]+</text>', g)
        keep = [t for t in tx if (t.endswith(">ə</text>")) == (mark == "schwa")]
        body = "".join(re.sub(r' class="nz\d[^"]*"', "", e) for e in keep) + re.sub(r' class="nz5"', "", letters)
        style = f' style="width:{wd:.0f}px;max-width:100%;height:auto"' if css_height is None else f' style="height:{css_height}px;width:auto;max-width:100%"'
        return f'<svg class="nz one-mark" viewBox="0 0 {wd:.0f} {H:.0f}" role="img" aria-label="{label or word}"{style}>' + body + "</svg>"
    if mark == "r":                                   # the red bar, and the one circle under it
        bars = [e for e in els if layer(e) == "nz4"]
        spans = [tuple(sorted(float(v) for v in re.findall(r'x[12]="(' + num + r')"', e))) for e in bars]
        def under(e):
            cx = re.search(r'cx="(' + num + r')"', e)
            return cx and any(a - 1 <= float(cx[1]) <= b + 1 for a, b in spans)
        keep = bars + [e for e in els if layer(e) in ("nz1", "nz2") and under(e)]
    else:
        keep = [e for e in els if test[mark](e)]
    body = "".join(re.sub(r' class="nz\d[^"]*"', "", e) for e in keep) + re.sub(r' class="nz5"', "", letters)
    label = label or f"{word}, with only its {mark} marks"
    style = f' style="width:{wd:.0f}px;max-width:100%;height:auto"' if css_height is None else f' style="height:{css_height}px;width:auto;max-width:100%"'
    return f'<svg class="nz one-mark" viewBox="0 0 {wd:.0f} {H:.0f}" role="img" aria-label="{label}"{style}>' + body + "</svg>"


def describe(word):
    """A plain-words account of a word's marks, for checking and for the manual."""
    p = parse(word); bits = []
    names = {"c": "", "k": "unit", "q": "qu, two sounds", "g": "green unit", "x": "boxed", "s": "short", "l": "long", "b": "bare", "w": "two sounds, two circles", "t": "vowel unit", "r": "r-unit", "le": "le unit", "e0": "cone", "z": "silent consonant, cone", "e>": "cone and vault", "ap": "red apostrophe"}
    for u in p["units"]:
        bits.append(u["text"] + (f" ({names[u['kind']]})" if names[u["kind"]] else ""))
    extra = [m["type"] for m in p["marks"] if m["type"] in ("blockedvault", "nudge", "seam")] + ["vault (no cone)" for m in p["marks"] if m["type"] == "vault" and m.get("cone") is False] \
            + ["cluster box" for m in p["marks"] if m["type"] == "block" and not any(u["kind"] == "x" and u["cols"][0] == m["from"] for u in p["units"])]
    return " · ".join(bits) + ("  [" + ", ".join(extra) + "]" if extra else ""), p["sounds"], len(p["syllables"])

if __name__ == "__main__":
    here = pathlib.Path(__file__).resolve().parent
    for w in W: parse(w); svg_word(w)
    if "--cards" in sys.argv:
        out = [{"word": w, **card_spec(w)} for w in W]
        (here / "legomorphic_words_cards.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote legomorphic_words_cards.json:", len(out), "words")
    else:
        print(len(W), "words marked")
        for w in W:
            d, s, y = describe(w); print(f"  {w:9s} {s} sounds, {y} syll.  {d}")
