"""Marking codes for route words that had none in the deck tools, written for the site on 5 November 2026, for
the hap family's page (roots/hap.html), added 9 November 2026, and for step 28's new words and contrasts, added
10 November 2026.

Same code as legomorphic_words.py (see its docstring). Each line follows a word the tools already mark:
the analog is named in the comment. Words in UNMARKED are shown in plain letters until a marking is settled.
CALLS lists the places where these codes rest on a choice. They are in the manual's Marking calls tab under
"From the atlas site" (added 5 November 2026), with telephone and photograph, for a ruling; once ruled, change
the codes here to match and rebuild."""

SITE_CODES = {
    # step 10, 12 November 2026: the nudge from an e, i or y right after the c or g, as well as from a final e. Syllables
    # where the spoken word makes sense (ruled that day): closed for a short vowel (cit | y), open for a long one
    # (gi | ant, cy | cling); seams carry the parts (cycl + ing, ceil + ing). Centre, ceiling and giant are open calls
    "cent": "c.c s.e c.nt ; nudge 1>0",
    # the step 1 spelling list's check, 12 November 2026
    "sit": "c.s s.i c.t", "win": "c.w s.i c.n", "kid": "c.k s.i c.d",
    "city": "c.c s.i c.t | b.y ; nudge 1>0 ; says 3 ee",
    "cycling": "c.c l.y | c.c c.l + s.i k.ng ; nudge 1>0",
    "gentle": "c.g s.e c.n | c.t le ; nudge 1>0",
    "giant": "c.g l.i | b.a c.nt ; nudge 1>0 ; schwa 2",
    "gym": "c.g s.y c.m ; nudge 1>0",
    "centre": "c.c s.e c.n | c.t r.re ; nudge 1>0",
    "ceiling": "c.c t.ei | c.l + s.i k.ng ; nudge 1>0",
    # the legend: one word with a red, a green and a black bond bar (as speak for ea, much for ch, seeing for -ing)
    "teaching": "c.t t.ea g.ch + | s.i k.ng",   # teach | ing: the base is whole (rule 18a, 29 November 2026)
    # step 2: short vowels closed by one consonant (as am, it, in)
    "at": "s.a c.t", "an": "s.a c.n", "on": "s.o c.n", "up": "s.u c.p",
    # step 3: an open word spells its name (as no, go)
    "so": "c.s l.o",
    # step 4: one consonant closes it (as not, bed)
    "met": "c.m s.e c.t", "wet": "c.w s.e c.t", "got": "c.g s.o c.t",
    "hi": "c.h l.i", "him": "c.h s.i c.m", "hit": "c.h s.i c.t",
    # step 6 (as bed, and must for the nt cluster with nothing after it)
    "get": "c.g s.e c.t", "went": "c.w s.e c.nt",
    # step 9: the vault (as make, like)
    "time": "c.t l.i c.m e>", "home": "c.h l.o c.m e>", "name": "c.n l.a c.m e>",
    # step 10: the nice-nudge (as nice, page)
    "face": "c.f l.a c.c e> ; nudge 3>2", "place": "c.pl l.a c.c e> ; nudge 3>2",
    "age": "l.a c.g e> ; nudge 2>1", "huge": "c.h l.u c.g e> ; nudge 3>2",
    # step 11: vowel teams (as may, right)
    "day": "c.d t.ay", "night": "c.n t.igh c.t",
    # step 12: the r-controlled unit (as for, her, first, hurt)
    "or": "r.or", "car": "c.c r.ar", "bird": "c.b r.ir c.d", "turn": "c.t r.ur c.n",
    # step 13: a suffix at the seam (as dogs, going, goes)
    "gets": "c.g s.e c.t + c.s", "sees": "c.s t.ee + c.s",
    "doing": "c.d b.o + | s.i k.ng ; says 1 oo", "being": "c.b l.e + | s.i k.ng", "played": "c.pl t.ay + e0 c.d",
    # step 14: the box (as funny, pretty; a cluster box as the manual's helped)
    "help": "c.h s.e c.lp", "helped": "c.h s.e c.lp + e0 c.d ; box 2 ; bv 3>2",
    "sun": "c.s s.u c.n", "sunny": "c.s s.u x.nn + | b.y ; bv 3>2 ; says 3 ee", "happy": "c.h s.a x.pp + | b.y ; bv 3>2 ; says 3 ee",   # hap + y, as sunny
    # step 15: the e drops, its jobs move (as hoping, giving, jazy)
    "making": "c.m l.a | c.k + s.i k.ng ; vault 3>1", "having": "c.h s.a c.v + | s.i k.ng",
    "race": "c.r l.a c.c e> ; nudge 3>2", "racing": "c.r l.a | c.c + s.i k.ng ; vault 3>1 ; nudge 3>2",
    "ice": "l.i c.c e> ; nudge 2>1", "icy": "l.i | c.c + b.y ; vault 2>0 ; nudge 2>1 ; says 2 ee",
    # step 28: open and closed in longer words (as over, open, pony; seven and lemon for a short first vowel)
    "silent": "c.s l.i | c.l b.e c.nt ; schwa 3", "tiger": "c.t l.i | c.g r.er",
    "paper": "c.p l.a | c.p r.er",
    # music and basic are two parts, muse + ic and base + ic: the i took the dropped e's place, so it sends the vault (as making)
    "music": "c.m l.u | c.s + s.i c.c ; vault 3>1", "basic": "c.b l.a | c.s + s.i c.c ; vault 3>1",
    # its contrasts, 10 November 2026: robin as the role cards draw it (noun_codes.py), robot as music, river as never
    # and tiger, silly as middle and sunny without the seam
    "robin": "c.r s.o c.b | s.i c.n", "robot": "c.r l.o | c.b s.o c.t",
    "river": "c.r s.i c.v | r.er", "silly": "c.s s.i x.ll | b.y ; bv 3>2 ; says 3 ee",
    # step 32: consonant + le (as the table and bugle card, and little)
    "table": "c.t l.a | c.b le ; vault 3>1", "bugle": "c.b l.u | c.g le ; vault 3>1",
    "title": "c.t l.i | c.t le ; vault 3>1", "apple": "s.a x.pp | le ; bv 2>1", "middle": "c.m s.i x.dd | le ; bv 3>2",
    # step 16: long before two consonants (as old, find)
    # 21 December, for the six element roots. new and carbon are by analogy with dew and carpet; the other four copy
    # the code the rules already made for the word. All six are unreviewed.
    "new": "c.n t.ew", "carbon": "c.c r.ar | c.b b.o c.n ; schwa 3", "grave": "c.gr l.a c.v e>",
    "edge": "s.e x.dg e0 ; bv 2>1 ; nudge 2>1", "acid": "s.a c.c | s.i c.d ; nudge 2>1", "argue": "r.ar | c.g t.ue",
    # the rule-made code with the seam of the word sum added, as sunset has it: unreviewed
    "newest": "c.n t.ew + | b.e c.st ; schwa 2", "renewed": "c.r b.e + | c.n t.ew + e0 c.d ; schwa 1",
    "solar": "c.s l.o | c.l + r.ar", "sunlight": "c.s s.u c.n + | c.l t.igh c.t",
    # 21 December 2026, for the cat and kid seed: by analogy with sadder and saddest; not yet reviewed by Dante
    # 22 December 2026, for the flow family: flow is the rule-made code, kept by hand because the family page draws it
    "flow": "c.fl t.ow",
    # 23 December 2026, for the penetr family: by analogy with delegate; not yet reviewed by Dante
    "penetrate": "c.p s.e c.n | b.e | c.tr + l.a c.t e> ; schwa 3",
    "gladder": "c.gl s.a x.dd + | r.er ; bv 3>2", "gladdest": "c.gl s.a x.dd + | b.e c.st ; bv 3>2 ; schwa 3",
    "cold": "c.c l.o c.ld", "gold": "c.g l.o c.ld", "most": "c.m l.o c.st", "child": "g.ch l.i c.ld", "wild": "c.w l.i c.ld",
    # step 18: teams for the long vowels (as eat, say)
    "rain": "c.r t.ai c.n", "paid": "c.p t.ai c.d", "boat": "c.b t.oa c.t", "pie": "c.p t.ie",
    # step 19: the long u sound (as too, new, blue)
    "moon": "c.m t.oo c.n", "food": "c.f t.oo c.d", "grew": "c.gr t.ew", "true": "c.tr t.ue", "soup": "c.s t.ou c.p",
    # step 20: a team's second sound, marked alike (as look, head)
    "book": "c.b t.oo c.k ; says 1 ʊ", "bread": "c.br t.ea c.d ; cup 2",
    # step 21 (as saw)
    "law": "c.l t.aw",
    # step 22 (as the coin card)
    "coin": "c.c t.oi c.n", "point": "c.p t.oi c.nt", "boy": "c.b t.oy", "toy": "c.t t.oy",
    # step 24: silent letters join their unit (as know, write, and going's ng)
    "knee": "k.kn t.ee", "wrong": "k.wr s.o k.ng", "lamb": "c.l s.a k.mb", "climb": "c.cl l.i k.mb",
    # step 26: more r-controlled units (as the hair and hear card, before, are)
    "hair": "c.h r.air", "hear": "c.h r.ear", "more": "c.m r.or e0", "care": "c.c r.ar e0",
    # step 36: -y, -ly and y turns to i (as going's seam, funny, goes)
    "sadly": "c.s s.a c.d + | c.l b.y ; says 4 ee", "slowly": "c.sl t.ow + | c.l b.y ; says 3 ee",
    "happily": "c.h s.a x.pp + | b.i + | c.l b.y ; bv 3>2 ; schwa 3 ; says 5 ee", "happier": "c.h s.a x.pp + | b.i + | r.er ; bv 3>2 ; says 3 ee",
    "tried": "c.tr l.i + e0 c.d", "carries": "c.c b.a x.rr | b.i + e0 c.s ; bv 3>2 ; says 3 ee",
    # step 37: un- and re-, the seam before the root (as into; re- marked as be is)
    "undo": "s.u c.n + | c.d b.o ; says 3 oo", "untie": "s.u c.n + | c.t t.ie",
    "unhappy": "s.u c.n + | c.h s.a x.pp + | b.y ; bv 5>4 ; says 5 ee", "unlock": "s.u c.n + | c.l s.o k.ck",
    "redo": "c.r l.e + | c.d b.o ; says 3 oo", "replay": "c.r l.e + | c.pl t.ay",
    "refill": "c.r l.e + | c.f s.i k.ll", "reread": "c.r l.e + | c.r t.ea c.d",
    # step 46: ph as a black bond bar (as kn); photo as pony
    "photo": "k.ph l.o | c.t l.o", "phone": "k.ph l.o c.n e>", "graph": "c.gr s.a k.ph",
    "alphabet": "s.a c.l | k.ph b.a | c.b s.e c.t ; schwa 3",
    # the steps' contrasts, drawn on the step pages since 10 November 2026, each as the word named beside it
    "cost": "c.c s.o c.st", "mint": "c.m s.i c.nt",              # as must and went: short before two consonants
    "mind": "c.m l.i c.nd",                                       # as find and kind
    "bone": "c.b l.o c.n e>",                                     # as home
    "gone": "c.g s.o + c.n e0",                                   # a short o, as got, and an e in a cone: ruled 21 November; go + n since 30 November
    "due": "c.d t.ue", "dew": "c.d t.ew",                         # as blue and new
    "snow": "c.sn t.ow",                                          # as the noun cards draw it
    "knot": "k.kn s.o c.t", "wrap": "k.wr s.a c.p", "rap": "c.r s.a c.p",   # as know and write; rap as not
    # contrasts added to steps 4, 5, 9, 10 and 32 on 10 November 2026: closed words as not and bed, vaulted ones as make and page
    "sob": "c.s s.o c.b", "shed": "g.sh s.e c.d", "mad": "c.m s.a c.d", "dim": "c.d s.i c.m", "dime": "c.d l.i c.m e>",
    "cub": "c.c s.u c.b", "cube": "c.c l.u c.b e>", "cap": "c.c s.a c.p", "cape": "c.c l.a c.p e>",
    "rag": "c.r s.a c.g", "rage": "c.r l.a c.g e> ; nudge 3>2", "bubble": "c.b s.u x.bb | le ; bv 3>2",   # bubble as apple and middle
    "mode": "c.m l.o c.d e>",                                     # the *med- page's word, as home
    # the first spelling list (lists.py), 10 November 2026: says as gets, with the team marked alike though its sound
    # shifts; pay and lay as say; laid as paid; stay and stayed as play and played
    "says": "c.s t.ay + c.s", "pay": "c.p t.ay", "lay": "c.l t.ay", "laid": "c.l t.ai c.d",
    "stay": "c.st t.ay", "stayed": "c.st t.ay + e0 c.d",
    # the deck "A, E, I, O, U and typically Y" (aeiouy.py), 10 November 2026: y as a vowel takes the vowel's marks, so myth
    # as him, type as time, sky as my, key as they, baby as pony without the vault
    "myth": "c.m s.y g.th", "type": "c.t l.y c.p e>", "sky": "c.sk l.y", "key": "c.k t.ey", "baby": "c.b l.a | c.b b.y ; says 3 ee",
    "same": "c.s l.a c.m e>",                                     # the *sem- page's word, as name
    "duct": "c.d s.u c.ct",                                       # the *deuk- page's word; ct as the nt of went
    # the landing page: the notation's own name, and note to notation (as making and photo; creation as the create family deck)
    "legomorphic": "c.l s.e c.g + | l.o + | c.m r.or k.ph + | s.i c.c",   # leg + o + morph + ic since 10 November 2026; morph | ic by rule 18a: the base is whole (calls B5)
    "note": "c.n l.o c.t e>",                                    # as the sentence cards mark it
    "notate": "c.n l.o | c.t + l.a c.t e> ; vault 3>1",
    "notation": "c.n l.o | c.t + l.a | g.ti b.o c.n ; vault 3>1 ; vault 4>3 ; seam 4 ; schwa 5",
    # the hap family (roots/hap.html), 9 November 2026: hap doubles its p only before a vowel
    "happen": "c.h s.a x.pp + | b.e c.n ; bv 3>2 ; schwa 3",                  # as happy, with -en as the en of seven
    "hapless": "c.h s.a c.p + | c.l b.e k.ss ; schwa 4",                      # as hopeless, with no box: l can't reach back
    "mishap": "c.m s.i c.s + | c.h s.a c.p",                        # as unlock: s and h on either side of the seam
    "haphazard": "c.h s.a c.p + | c.h s.a c.z | r.ar c.d",          # p and h on either side of the seam; ar as in car
}

# Rulings that change a word the deck tools (legomorphic_words.py, the card decks) still mark the old way. The site
# takes these; the decks and printed cards keep their marks until they are rebuilt.
# 10 November 2026, step 28: a long first vowel in a one-part word has its long mark and no vault, since no letter
# causes it (open, even, as tiger and paper above); today and around take the seam their word sum cards give them.
SITE_RULED = {
    # a vowel unit saying one of its letters' short sounds carries the cup over that letter (13 November 2026)
    "head": "c.h t.ea c.d ; cup 1", "bread": "c.br t.ea c.d ; cup 2",
    # ruled 12 November 2026, following Carney and Venezky: the g of sign is an inert letter (Carney 1994: 41, 47, 247),
    # standing alone in a cone, joined to neither the i nor the n, so it keeps its place across the family and sounds in
    # signal; the i is long with no vault, as in find and child (Carney's rules I.11, I.12), its length going with the
    # g's silence (Venezky's compensatory alternation, quoted by Carney 1994: 22). In signal the g is said and closes
    # the syllable, and the i is short. Signature and designate wait on -ture and on des | ig | nate
    "sign": "c.s l.i z.g c.n",
    "signal": "c.s s.i c.g | c.n + b.a c.l ; schwa 4",
    "design": "c.d b.e + | c.s l.i z.g c.n ; schwa 1",
    # ruled 12 November 2026: seams at the joins of the parts (il + lustr + ate), syllables crossing them (il | lus | trate);
    # the u is weak, the stress being on il
    "illustrate": "s.i c.l + | c.l b.u c.s | c.tr + l.a c.t e> ; schwa 3",
    "open": "l.o | c.p b.e c.n ; schwa 2", "even": "l.e | c.v b.e c.n ; schwa 2",
    # the be- cluster in the dog and the man, 19 December 2026: be + as in before and because (c.b l.e +); low as in yellow,
    # yond as yes and around (c.nd), neath as each and teeth
    "below": "c.b l.e + | c.l t.ow", "beyond": "c.b l.e + | c.y s.o c.nd", "beneath": "c.b l.e + | c.n t.ea g.th",
    "today": "c.t b.o + | c.d t.ay ; schwa 1", "tomorrow": "c.t b.o + | c.m s.o x.rr | t.ow ; schwa 1",   # the dog and the man, 19 December 2026: to as in today, orrow as follow (c.f s.o x.ll | t.ow)
    "around": "b.a + | c.r t.ou c.nd ; schwa 0",
    # become and begin in the dog and the man, 19 December 2026: become + s as hopes and gets; be + came (came: c.c l.a c.m e>);
    # becoming as loving (the e drops, the seam closes the syllable); begins, wants and likes add + c.s to their base
    "becomes": "c.b l.e + | c.c b.o c.m e0 + c.s ; says 3 u", "became": "c.b l.e + | c.c l.a c.m e>",
    "becoming": "c.b l.e + | c.c b.o c.m + | s.i k.ng ; says 3 u", "begins": "c.b l.e | c.g s.i c.n + c.s",
    "wants": "c.w b.a c.nt + c.s ; says 1 ah", "likes": "c.l l.i c.k e> + c.s",
    # the a- cluster in the dog and the man, 19 December 2026: a + as in around; cross as loss, long as long, head as head
    "across": "b.a + | c.cr s.o k.ss ; schwa 0", "along": "b.a + | c.l s.o k.ng ; schwa 0", "ahead": "b.a + | c.h t.ea c.d ; schwa 0 ; cup 2",
}

# The affixes and roots placed on the steps (the manual's "Parts on the steps", 10 November 2026), each marked as it is
# said on its own and as the step's own words are: un as up, re as he, sub as bed, mode as home, duce as nice.
PART_CODES = {
    "scribe": "c.scr l.i c.b e>", "script": "c.scr s.i c.pt", "pect": "c.p s.e c.ct",
    "in-": "s.i c.n", "un-": "s.u c.n", "ad-": "s.a c.d", "ab-": "s.a c.b", "ob-": "s.o c.b", "im-": "s.i c.m", "il-": "s.i c.l",
    "en-": "s.e c.n", "ex-": "s.e c.x", "re-": "c.r l.e", "de-": "c.d l.e", "be-": "c.b l.e", "e-": "l.e",
    "sub-": "c.s s.u c.b", "dis-": "c.d s.i c.s", "mis-": "c.m s.i c.s", "con-": "c.c s.o c.n", "com-": "c.c s.o c.m",
    "hap": "c.h s.a c.p", "leg": "c.l s.e c.g", "mod": "c.m s.o c.d", "med": "c.m s.e c.d", "-th": "g.th",
    "duct": "c.d s.u c.ct", "lect": "c.l s.e c.ct", "trans-": "c.tr s.a c.ns", "-est": "s.e c.st", "-less": "c.l s.e k.ss", "-ness": "c.n s.e k.ss",
    "mode": "c.m l.o c.d e>", "note": "c.n l.o c.t e>", "-ate": "l.a c.t e>", "-ize": "l.i c.z e>",
    "duce": "c.d l.u c.c e> ; nudge 3>2", "-ance": "b.a c.n c.c e0 ; nudge 3>2", "-ence": "b.e c.n c.c e0 ; nudge 3>2",
    "-er": "r.er", "-or": "r.or", "-ar": "r.ar", "per-": "c.p r.er",
    "-s": "c.s", "-es": "b.e c.s ; schwa 0", "-ed": "e0 c.d", "-ing": "s.i k.ng",
    "a-": "b.a", "-able": "b.a | c.b le", "-ible": "b.i | c.b le", "ple": "c.p le", "-y": "b.y", "-ly": "c.l b.y",
    "graph": "c.gr s.a k.ph", "phone": "k.ph l.o c.n e>", "morph": "c.m r.or k.ph",
    "-ive": "s.i c.v e0",                                         # as give and live (step 8)
    # English affixes placed where their spelling arrives (3 December 2026)
    "-ish": "s.i g.sh", "-ship": "g.sh s.i c.p", "under-": "s.u c.n | c.d r.er", "over-": "l.o | c.v r.er",
    "-ful": "c.f b.u c.l ; says 1 ʊ", "-hood": "c.h t.oo c.d ; says 1 ʊ",
    "-ion": "s.a c.c | g.ti b.o c.n ; seam 2",                    # drawn inside action, as notation's ti (ruled 8 November 2026)
    # the parts on the eight steps added on 1 December 2026, each marked as it is in the step's own words
    "-ment": "c.m b.e c.nt ; schwa 1",
    "pro-": "c.pr l.o", "pre-": "c.pr l.e", "inter-": "s.i c.n | c.t r.er",
    "col-": "c.c s.o c.l", "cor-": "c.c r.or", "as-": "s.a c.s", "at-": "s.a c.t", "sup-": "c.s s.u c.p",
    "-ure": "r.ur e0", "-al": "b.a c.l ; schwa 0", "-ic": "s.i c.c", "-ent": "b.e c.nt ; schwa 0", "-ant": "b.a c.nt ; schwa 0",
    "-ity": "b.i | c.t b.y ; schwa 0 ; says 2 ee", "-ous": "t.ou c.s ; schwa 0",
    "tele": "c.t s.e c.l | b.e ; schwa 3", "photo": "k.ph l.o | c.t l.o", "scope": "c.sc l.o c.p e>",
}
# A part drawn inside a word, because its marks need a letter of the base: the word its code spells.
PART_WORD = {"-ion": "action"}

# A spelling that is two words, each with its own marking (from flsz_family.py; produce and conduct are drafts of
# 10 November 2026 for the *deuk- family: the verb's first vowel is weak, so bare, and the noun's is said in full).
VARIANTS = {
    "produce": [("c.pr b.o | c.d l.u c.c e> ; nudge 5>4 ; schwa 1", "to produce: the verb"), ("c.pr l.o | c.d l.u c.c e> ; nudge 5>4", "produce: the noun")],
    "conduct": [("c.c b.o c.n | c.d s.u c.ct ; schwa 1", "to conduct: the verb"), ("c.c s.o c.n | c.d s.u c.ct", "conduct: the noun")],
    # Weak and strong forms (21 November 2026): one spelling, said weakly in the flow of a sentence and fully when stressed
    # for emphasis, at the end of a phrase, or (the) before a vowel sound.
    "the": [("g.th b.e ; schwa 1", "the cat: said weakly, as most of the time"), ("g.th l.e", "the apple, or THE place to be: before a vowel sound, or stressed")],
    "a": [("b.a ; schwa 0", "a cat: said weakly"), ("l.a", "not A cat, the cat: stressed to make a point")],
    "to": [("c.t b.o ; schwa 1", "go to school: said weakly"), ("c.t b.o ; says 1 oo", "who is it to? at the end, or stressed")],
    "live": [("c.l l.i c.v e>", "a live show"), ("c.l s.i c.v e0", "we live here")],
}

# Shown in plain letters until their marking is settled, each with why and what comes next, for the step page's
# under-construction note (build_site.py).
CONTRACTION = ("The contractions aren't drawn here yet.", "draw them with the red apostrophe, as the verb-system cards do.")
FAMILY = ("*Act*, *create* and their families are marked in the family decks, which aren't on the site yet.", "bring their marking over from those decks.")
GREEK = ("Whether a seam goes between the parts of *telephone* (tele + phone) and *photograph* (photo + graph) is still being decided.", "decide, then draw them.")
# The contractions came off on 13 November 2026, drawn with the red apostrophe (contractions.py).
# Act, create and their families came off on 20 November 2026, marked by the rules in mark_check.py (creation as nation
# and education: the i of g.ti sends the vault). Dante confirmed the marks of action, creation and creator on 21 November.
# Telephone and photograph came off on 1 December 2026: Dante ruled a seam between the Greek parts (call B4).
UNMARKED = {}

# Words whose marking waits on Dante's ruling (the Marking calls in the manual, 11 November 2026). The word walk's Try it
# says so under Ours, so a learner's defensible mark isn't shown up by a call that isn't made yet. Take a word off once
# it's ruled.
# robin, robot and river came off on 12 November 2026: their syllables go where the spoken word makes sense, and seams
# carry the parts. Centre (-tre), ceiling (a nudge from the team ei) and giant (gi | ant) went on.
OPEN = {"silly", "produce", "conduct", "over", "pony", "photo", "said", "paid", "centre", "ceiling", "giant"}

# Choices these codes make that the manual and the cards do not settle outright.
CALLS = [
    ("silent", "the weak e of -lent is bare", "The silent card puts a short mark on it; the later rule leaves a weak vowel bare."),
    ("helped", "a box over lp and a blocked vault from the e of -ed", "Follows the manual's step 14, which names helped."),
    ("played, tried", "the e of -ed in a cone after the seam", "As goes and does treat the e of -es."),
    ("table, bugle, title", "a vault from le back to the long vowel", "As the final stable syllable card draws table and bugle."),
    ("redo, replay, refill, reread", "a long mark over the e of re-", "As be- is marked in before and because."),
    ("wrong", "a short mark over o, and ng as a black unit", "As going's ng."),
    ("climb", "a long mark and no vault before mb", "As find and kind."),
    ("photo", "a vault from the second o to the first", "As pony."),
    ("legomorphic", "seams after leg, after o and after morph, a short e, and a long o with no vault",
     "Seam after leg added 10 November 2026, at Dante's question. The o is the verb's ending for I, in Greek and Latin "
     "alike (leg-o, gather-I; Wiktionary), so it is a morpheme of its own; read instead as the linking o of biology, it still sits "
     "between seams. It is long because it ends its morpheme, as in go and going, so nothing after the seam sends it a "
     "vault. The seam between o and morph joins two Greek parts (Watkins 1985, merph-), which is still open for telephone and photograph. "
     "The e is short, as in Lego, so leg closes its syllable, as lem does in lemon."),
    ("notate", "note + ate: the e drops, and the a of ate sends a vault back to the o", "As making and photo."),
    ("notation", "notate + ion: ti as a green unit across a seam, the t black and the i red, with the vault sent from the i",
     "Ruled 8 November 2026: the t and i spell sh together, so their bar and circle are green, as for sh, and the letters "
     "keep their own colours, so the i is red, and it still makes the a long. Until then ti was a black unit, as the "
     "create family deck draws creation."),
    ("happy, happier, happily, unhappy", "a seam after the doubled p: hap + y, as sun + y",
     "Ruled 9 November 2026. Hap, chance or luck, isn't said on its own now, but its family shows the join: happen, "
     "hapless, mishap, haphazard. The double p alone doesn't show a seam, since rabbit and lesson double with nothing "
     "to join. Until then happy was drawn as an inherited double with no seam, as pretty is."),
    ("happen", "happ + en: a seam after the doubled p, and the e of -en bare",
     "As happy. Etymonline gives happen as hap with the verb-forming -n; the e is said weakly, as in seven."),
    ("hapless", "hap + less: one p and no box", "A consonant follows the seam, so nothing doubles. The e of -less is bare, as in hopeless."),
    ("mishap, haphazard", "s and h, and p and h, on either side of a seam, each with its own circle",
     "The seam splits what would otherwise read as sh and ph. The ar of hazard takes the r-controlled unit of car, "
     "though it spells the er sound: a unit's second sound is marked alike, as look's oo is."),
    ("gone", "a bare o and an e in a cone, as done",
     "Gone has the short o of got for most speakers, and done has the u of up. Both are marked as borrowing vowels at step 17, "
     "since the e sends no vault. A short mark on gone's o would be the other reading."),
    ("produce, conduct (the *deuk- page), drafts", "two markings each: the verb with a bare first vowel, the noun with a marked one",
     "Stress falls on the root in the verb (proDUCE, conDUCT) and on the prefix in the noun (PROduce, CONduct). With no "
     "stress mark, the weak vowel is the only sign. Ruled 10 November 2026: the noun produce has a long mark on its o and no vault, since "
     "a vault would name a cause the letters don't supply, and capitals show stress in captions. Some speakers say a short o, "
     "which would close the syllable instead (prod·uce). The ct of duct is one "
     "consonant cluster, as the nt of went."),
    # step 28's new words and contrasts, 10 November 2026
    ("robin", "a short o closed by b, and a short i in -in, with no vault",
     "As lemon and seven, and as the role cards draw robin. The i of -in is said lightly but still has the sound of "
     "the i in sit, so it takes a short mark, as in music and doing."),
    ("tiger, paper, open, even, robot, silent", "a long mark on the first vowel and no vault",
     "Changed 10 November 2026 at Dante's direction, after the noun produce: these are one part each, and no letter makes "
     "the first vowel long, so a vault would name a cause that isn't there. Until then each had a vault from the next vowel. "
     "Over, pony and photo still have that vault and wait for the same ruling."),
    ("music, basic", "a seam before ic, and a vault from the i to the long vowel",
     "Added 10 November 2026: muse + ic and base + ic. The i took the dropped e's place and its job, as in making. Music is "
     "from Greek mousike, of the Muses; basic is base + ic (Etymonline)."),
    ("robot", "a long first o, and a second o that is short",
     "One consonant between, and the first o spells its name. The second o is short, as in hot, "
     "for most speakers; said weakly, it would be bare."),
    ("river", "a short i closed by v, with no vault, and er as the r-controlled unit",
     "As seven and never: a short first vowel takes the consonant into its syllable (riv·er), and er is marked as in tiger."),
    ("silly", "a box over ll and a blocked vault from y, with no seam",
     "As middle. Silly comes from Old English gesælig, happy or fortunate (Etymonline), not from sill + y, so its double l "
     "is inherited, as the tt of pretty is. Happy has a seam and silly doesn't, though both once meant fortunate."),
]


# Sample words for the affixes on the steps (3 December 2026, Dante): words whose base is a word on its own, or close to
# one, where there is such a word. An affix with none (ad-, ob-, com-) has no samples. Only marked words are drawn.
PART_SAMPLES = {
    "in-": ["inhuman", "informal", "incorrect"], "un-": ["undo", "unzip", "unkind"], "ab-": ["abnormal"], "im-": ["import", "imprison"],
    "il-": ["illegal", "illogical"], "en-": ["enrich", "enjoy"], "ex-": ["export"], "re-": ["redo", "refill", "reheat"],
    "de-": ["deform", "deport"], "be-": ["beside", "become", "behind"], "sub-": ["subway", "subscribe"],
    "dis-": ["dislike", "disagree", "disarm"], "mis-": ["misuse", "mistake", "misinform"], "con-": ["conform", "consign"],
    "-th": ["tenth", "sixth", "growth", "warmth"], "-ish": ["selfish", "childish", "foolish"], "-ship": ["friendship", "kinship", "authorship"],
    "trans-": ["transform", "transport"], "-est": ["oldest", "kindest", "hottest"], "-less": ["useless", "hopeless", "careless"],
    "-ness": ["sadness", "kindness", "goodness"], "-ive": ["active", "productive"], "-ate": ["notate", "designate"],
    "-ize": ["authorize", "apologize"], "-ance": ["importance"], "-ence": ["existence"], "-er": ["rider", "owner", "ruler"],
    "-or": ["actor", "conductor", "collector"], "per-": ["perhaps"], "under-": ["understand", "underline", "underwater"],
    "-s": ["cats", "dogs", "helps"], "-es": ["boxes", "goes"], "-ed": ["armed", "hoped", "wanted"], "-ing": ["going", "being", "crying"],
    "-ful": ["helpful", "useful", "playful"], "-hood": ["childhood"], "over-": ["overlook", "overdo"], "a-": ["away", "around", "ashore"],
    "-ment": ["payment", "movement", "agreement"], "-able": ["readable", "washable", "fixable"], "-ible": ["flexible"],
    "-y": ["sunny", "icy", "funny"], "-ly": ["sadly", "kindly", "badly"], "pre-": ["prepaid"], "inter-": ["international"], "as-": ["assign"],
    "-ion": ["action", "creation", "notation"], "-ure": ["scripture", "pressure"], "-al": ["formal", "signal", "magical"], "-ic": ["artistic"],
    "-ent": ["different"], "-ant": ["important", "informant", "assistant"], "-ity": ["authority", "humanity", "formality"], "-ous": ["perilous"],
}
