"""Step 39: Latin prefixes that keep their spelling.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Latin prefixes that keep their spelling',
    "band": 'Words built from parts',
    "words_md": '*protect, produce, describe, design, inform, inspect, conduct, extend, disagree, prepaid, subscribe, transform*; contrast *describe/inscribe/subscribe/prescribe, inform/conform/transform, produce/induce/deduce, inspect/prospect*',
    "marks": 'none: the seam after the prefix',
    "kernel_md": 'none',
    "carney": 'Latinate prefixes: *ad-, com-, e(x)-, in-, ob-, per-, sub-*, p. 119',
    "parts": ['pro-', 'pre-', 'inter-'],
    "parts_why": 'A prefix that joins with no change to it or to the base, as *pro + tect*.',
    "words": ['protect', 'produce', 'describe', 'design', 'inform', 'inspect', 'conduct', 'extend', 'disagree', 'prepaid', 'subscribe', 'transform'],
    "contrast_md": '*describe/inscribe/subscribe/prescribe, inform/conform/transform, produce/induce/deduce, inspect/prospect*',
    "more": {'pairs': [['protect', 'detect'], ['inform', 'deform'], ['extend', 'pretend'], ['disagree', 'agree'], ['dislike', 'like'], ['prepaid', 'paid']], 'words': ['postscript', 'detect', 'select', 'prospect', 'conform', 'deform', 'induce', 'deduce', 'inscribe', 'prescribe', 'expect', 'discount', 'disorder', 'dislike', 'subway', 'pretend', 'export']},
    "ufli": {'lessons': [104, 105], 'note': 'UFLI teaches pre- and dis-. The path adds pro-, de-, in-, con-, ex-, sub- and trans-.'},
    "spelling": {
        'principle': 'The prefixes <b>pro-</b>, <b>in-</b> and <b>de-</b> join the front of a base, and neither one changes: <b>pro + tect</b>, <b>in + spect</b>, <b>de + scribe</b>.',
        'words': [('protect', 'pro + tect', 'Helmets protect your head.'), ('produce', 'pro + duce', 'Farms produce food.'), ('describe', 'de + scribe', 'Describe your pet.'), ('design', 'de + sign', 'Design a poster.'), ('inform', 'in + form', 'Please inform the class.'), ('inspect', 'in + spect', 'Inspect the bike first.'), ('conduct', 'con + duct', 'She will conduct the band.'), ('extend', 'ex + tend', 'Extend your arm.'), ('subscribe', 'sub + scribe', 'Subscribe to the magazine.'), ('transform', 'trans + form', 'Heat can transform ice.')],
        'contrast': ('One base, four prefixes. The base keeps its spelling.', [('describe', 'de + scribe', ''), ('inscribe', 'in + scribe', ''), ('subscribe', 'sub + scribe', ''), ('prescribe', 'pre + scribe', '')]),
        'build': ['pro + tect', 'de + tect', 'in + form', 'con + form', 'trans + form', 'pre + scribe'],
        'use': [('A helmet will', 'pro + tect', 'you.'), ('Please', 'de + scribe', 'the picture.'), ('Seeds', 'trans + form', 'into plants.'), ('Bees', 'pro + duce', 'honey.')],
        'check': [('in + duce', 'induce'), ('con + sist', 'consist'), ('sub + tract', 'subtract'), ('ex + pect', 'expect')],
        'notes': ['Carney lists the Latinate prefixes ad-, com-, e(x)-, in-, ob-, per- and sub- (p. 119).', 'What the bases mean is on the family pages: <i>tect</i>, <i>scribe</i>, <i>duce</i> and <i>form</i> each have one.', 'The check ends with <i>expect</i>: after ex, the base <i>spect</i> loses its s.'],
        'more_links': [('The *skribh- family', 'roots/skribh.html', 'scribe, script'), ('The *steg- family', 'roots/steg.html', 'protect, detect'), ('The *deuk- family', 'roots/deuk.html', 'produce, conduct')],
    },
    "spelling_check": {
        'feature': 'Do the prefix and the base both keep their spelling?',
        'look': 'prefix and base both whole',
        'taught': ['protect', 'describe', 'inform'],
        'transfer': [('deduce', 'Can you deduce the answer?', 'de + duce'), ('prospect', 'Rain is a likely prospect.', 'pro + spect'), ('perform', 'They perform on stage.', 'per + form'), ('export', 'They export wheat.', 'ex + port')],
        'limit': [('collect', 'Collect the papers.', 'col + lect: the prefix changes to match the base')],
        'control': [('lemon', 'He cut a lemon.'), ('seven', 'I have seven cards.'), ('river', 'The river is cold.')],
        'invented': [('pro + zect', 'prozect', 'prefix and base both whole', None), ('sub + plim', 'subplim', 'prefix and base both whole', None)],
    },
    "studies": [('studies/form.html', 'Form')],
    "families": [('form', 'form'), ('sta', 'stand, stant, sist'), ('gene', 'nat, gener, kin')],
}
