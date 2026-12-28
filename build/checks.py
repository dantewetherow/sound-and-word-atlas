"""A generalization check for every spelling list (12 November 2026), in the shape of the first one ("the e drops", in
lists.py). Each check has five groups of words: taught (on the list), transfer (not on the list, same convention),
limit (where the convention stops), control (nothing to do with the lesson) and invented (made-up words, either said
aloud or with a printed base and an ending to add). A list's convention decides whether invented words can test it:
where the spelling of a sound can't be predicted (a borrowed vowel, a silent letter), there are none.

No word in a check is on its list's practice columns (the words, the Build it column or its own Check column), except
the taught words, which come from the list with the list's sentences. Control words come from a fixed set by level and
are words the lesson doesn't touch; they haven't been matched for frequency.

A step's check is in the step's file in lessons/ ("spelling_check", since 28 December 2026), its control words written
out there. The checks for say-pay-lay, hap and the families are in DATA below."""

import html

import lesson

# Control sets: words whose spelling the lesson doesn't touch, at about the level of the list.
EARLY = [("you", "I can see you."), ("of", "A cup of tea."), ("they", "They ran home.")]
MID = [("friend", "My friend is here."), ("people", "Many people came."), ("answer", "Say the answer.")]
LATE = [("lemon", "He cut a lemon."), ("seven", "I have seven cards."), ("river", "The river is cold.")]


# slug: (feature question, default look-for, taught words, transfer [(w, sentence, look)], limit [(w, sentence, look)],
#        controls, invented [(printed or None, answer, look, what to say)])
DATA = {
    "open-or-closed": lesson.spelling_check(1),
    "say-pay-lay": ("Is ay kept at the end and before s, turned to ai only in said, paid and laid and their family, and kept before -ed?", "ai before the bare d",
        ["said", "paid", "laid"],
        [("prepaid", "The card is prepaid.", "pre + pa(y&rarr;i) + d"), ("overpaid", "He was overpaid.", "over + pa(y&rarr;i) + d"),
         ("stays", "She stays home.", "ay kept before s"), ("tray", "Carry the tray.", "ay at the end: not <i>trai</i>")],
        [("sprayed", "She sprayed the plants.", "y kept before ed: not <i>spraid</i>"), ("obeyed", "The dog obeyed.", "y kept before ed")],
        LATE,
        [("zay + ed", "zayed", "y kept before ed", None), ("glay + s", "glays", "ay kept before s", None)]),
    "hap": ("Does the p double before a vowel and stay single before a consonant or at the end?", "pp before a vowel, one p otherwise",
        ["happy", "happen", "mishap"],
        [("happiest", "The happiest day.", "pp, and y to i"), ("happening", "What is happening?", "pp before en"),
         ("unhappiness", "Their unhappiness showed.", "un + hap + p + (y&rarr;i) + ness"), ("haphazard", "The pile was haphazard.", "one p before h")],
        [("mishaps", "There were two mishaps.", "one p: the s is a consonant")],
        LATE,
        [("hap + ish", "happish", "pp before a vowel", None), ("hap + ful", "hapful", "one p before a consonant", None)]),
    "this-that-then": lesson.spelling_check(35),
    **{f"step-{n:02d}": lesson.spelling_check(n) for n in lesson.LIST_ORDER},
    "family-leg": ("Is the base spelled the same in each word, leg, lect or lig, with the prefix kept whole?", "the base and prefix whole",
        ["collect", "select", "legible"],
        [("collector", "A stamp collector.", "col + lect + or"), ("elect", "We elect a leader.", "e + lect"), ("intellect", "A sharp intellect.", "intel + lect: two l&rsquo;s"),
         ("elegant", "An elegant dress.", "e + leg + ant")],
        [("ledge", "A narrow ledge.", "no leg base here")],
        LATE,
        [("pre + lect", "prelect", "lect kept whole", None)]),
    "family-deuk": ("Is the base spelled duce for the verb and duct before an ending, with the prefix kept whole?", "duce or duct",
        ["produce", "reduction", "conductor"],
        [("deduction", "A deduction from the price.", "de + duct + ion"), ("productive", "A productive day.", "pro + duct + ive"),
         ("educator", "A good educator.", "e + duc + at(e) + or"), ("reproduce", "Cells reproduce.", "re + pro + duce")],
        [("duck", "A duck swam.", "no duc base: duck is its own word")],
        LATE,
        [("ab + duce", "abduce", "duce for the verb", None)]),
    "family-pleu": ("Is each base, flow, flood, float, fleet, fly or flight, spelled the same when a part is added?", "the base whole",
        ["flow", "flood", "flight"],
        [("flowed", "The water flowed down the hill.", "flow + ed"), ("flooding", "The creek is flooding the field.", "flood + ing"),
         ("floated", "A leaf floated past the dock.", "float + ed"), ("flights", "Both flights left on time.", "flight + s")],
        [("floor", "Sweep the floor.", "no flow or flood base: floor is its own word")],
        LATE, []),
    "family-sem": ("Is the base spelled the same in each word, simil, semble or sim, with the prefix kept whole?", "the base and prefix whole",
        ["similar", "assemble", "resemble"],
        [("simile", "A simile compares two things.", "the base simil"), ("simulate", "Pilots simulate a flight.", "simul + ate"),
         ("simplicity", "I like its simplicity.", "sim + plic + ity"), ("similarly", "Do it similarly.", "simil + ar + ly")],
        [("simmer", "Let the soup simmer.", "no sim base: simmer is its own word")],
        LATE, []),
    "family-med": ("Is the base spelled mod or med in each word, with each prefix bringing its own letters?", "the base and prefixes whole",
        ["accommodate", "module", "medical"],
        [("commodious", "A commodious room.", "com + mod + ious"), ("medicinal", "A medicinal plant.", "the base med"), ("remodel", "Remodel the kitchen.", "re + model"),
         ("accommodating", "She was very accommodating.", "ac + com + mod(e) + at(e) + ing: two c&rsquo;s, two m&rsquo;s")],
        [("medal", "A gold medal.", "no med base: medal comes from metal")],
        LATE, []),
    "family-leuk": ("Is the base spelled lustr, lumin, luc, lun or light in each word, with il- before l doubling the l?", "the base and prefix whole",
        ["illustrate", "illuminate", "lunar"],
        [("illustrator", "The illustrator drew it.", "il + lustr + at(e) + or"), ("luminary", "A luminary of science.", "lumin + ary"),
         ("illuminating", "An illuminating talk.", "il + lumin + at(e) + ing"), ("lighthouse", "The lighthouse shone.", "light + house")],
        [("lightning", "Lightning flashed.", "no e: not <i>lightening</i>")],
        LATE, []),
}


def build(LISTS):
    """The checks, in the shape lists.write_check reads: items in a fixed mixed order, then the invented words."""
    by = {L["slug"]: L for L in LISTS}
    out, bad = {}, []
    for slug, (feature, look, taught, transfer, limit, control, invented) in DATA.items():
        L = by[slug]
        sent = {w: s for w, _, s in L["words"]}
        practised = {w for w, _, _ in L["words"]} | {a for _, a in L["check"]}
        bad += [(slug, w) for w, *_ in transfer + limit + control if w in practised]   # a word the list practises tests only the list
        bad += [(slug, w, "not taught") for w in taught if w not in sent]
        groups = {"taught": [(w, "taught", sent[w], look) for w in taught],
                  "transfer": [(w, "transfer", s, f or look) for w, s, f in transfer],
                  "limit": [(w, "limit", s, f) for w, s, f in limit],
                  "control": [(w, "control", s, "") for w, s in control]}
        items, order = [], ["transfer", "control", "taught", "limit"]
        while any(groups.values()):
            for g in order:
                if groups[g]: items.append(groups[g].pop(0))
        title = L["title"]
        n = len(items) + len(invented)
        if slug == "this-that-then":
            no_inv = " This list has no made-up words: a closed set takes no new words."
        else:
            no_inv = " This list has no made-up words: its convention doesn&rsquo;t predict one spelling for a word nobody has seen."
        out[slug] = {"no_inv": no_inv, "title": title, "feature": feature, "items": items, "invented": invented,
                     "desc": f"A check for the spelling list '{html.unescape(title)}': {n} words to dictate, before and after the lesson, with a scoring key."}
    assert not bad, bad
    return out
