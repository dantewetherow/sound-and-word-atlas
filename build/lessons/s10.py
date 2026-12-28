"""Step 10: The nice-nudge.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'The nice-nudge',
    "band": 'Jobs across letters',
    "words_md": 'a final *e*: *nice, face, place, age, page, huge*; an *e*, *i* or *y* right after: *cent, cell, gem, gym*; contrast *rag/rage, hug/huge, rack/race, gum/gym, gum/gem, sent/cent, sell/cell*',
    "marks": 'nice-nudge, from a final *e* and from an *e*, *i* or *y* right after the *c* or *g*',
    "kernel_md": 'none',
    "carney": '*c* spells /s/ before *e* (rule C.8), p. 303; *g* spells /j/ before *e*, *i* and *y* (rules G.9 and G.12), pp. 326–327',
    "move": 'Look at the letter right after the *c* or *g*. An *e*, *i* or *y* nudges it soft: *c* spells /s/ and *g* spells /j/. Any other letter, or none, and it stays hard. The sentence to remember: *The gentle giant went to the gym by cycling to the city centre.* For *c* it nearly always holds. For *g* it usually does, but some old English words keep a hard *g* before *e* or *i*: *get*, *give*, *girl*, *begin*. Try soft first, then hard.',
    "research": 'Carney’s rules: *c* spells /s/ before *e* (C.8), p. 303, and before *i* (*city* is one of his examples), p. 304; *g* spells /j/ before *e* (G.9), p. 326, and before *i* and *y* (G.12), p. 327, except before a further *r* and a consonant (*girl*), with native words such as *get* and *give* keeping a hard *g*.',
    "parts": ['duce', '-ance', '-ence'],
    "parts_why": 'The final e nudges the c soft, as *nice*; in *duce* it sends the vault too.',
    "words": ['nice', 'face', 'place', 'age', 'page', 'huge', 'cent', 'cell', 'gem', 'gym'],
    "contrast_md": '*rag/rage, hug/huge, rack/race, gum/gym, gum/gem, sent/cent, sell/cell*',
    "more": {'pairs': [['wag', 'wage'], ['stag', 'stage'], ['lack', 'lace'], ['slick', 'slice'], ['track', 'trace']], 'words': ['ice', 'mice', 'rice', 'dice', 'space', 'twice', 'price', 'cage', 'gem', 'cell', 'fence', 'since', 'dance', 'stage', 'race', 'slice', 'spice', 'lace', 'prince']},
    "ufli": {'lessons': [60, 61, 117]},
    "spelling": {
        'principle': 'An <b>e</b>, <b>i</b> or <b>y</b> right after a <b>c</b> or <b>g</b> nudges it soft: c spells /s/, g spells /j/. <i>The gentle giant went to the gym by cycling to the city centre.</i>',
        'words': [('nice', '', 'That is nice.'), ('face', '', 'Wash your face.'), ('age', '', 'What is your age?'), ('page', '', 'Turn the page.'), ('cell', '', 'A bee lives in a cell.'), ('gym', '', 'We play in the gym.'), ('gem', '', 'The gem is red.'), ('cent', '', 'It costs one cent.')],
        'contrast': ('Hard before a, o and u; soft before e, i and y.', [('cat', 'cat', ''), ('cent', 'cent', ''), ('got', 'got', ''), ('gym', 'gym', '')]),
        'build': ['pl + a + ce', 'r + a + ge', 'c + e + ll', 'g + e + m', 'c + e + n + t', 'h + u + ge'],
        'use': [('The', 'gem or gum', 'is red.'), ('Wash your', 'face or fact', '.'), ('It costs one', 'cent or sent', '.'), ('Turn the', 'page or pack', '.')],
        'check': [('r + i + ce', 'rice'), ('sp + a + ce', 'space'), ('st + a + ge', 'stage'), ('g + e + t', 'get')],
        'notes': ['For c it nearly always holds (Carney&rsquo;s rule C.8, p. 303). For g it usually does, but some old English words keep a hard g before e or i: <i>get</i>, <i>give</i>, <i>girl</i>, <i>begin</i>. Try soft first, then hard.', 'The longer words in the sentence (<i>gentle</i>, <i>giant</i>, <i>cycling</i>, <i>city</i>, <i>centre</i>) are for the teacher to read aloud here. Learners read them from step 28.', 'The check ends with <i>get</i>, where the nudge doesn&rsquo;t take.'],
    },
    "spelling_check": {
        'feature': 'Is c spelled before e, i and y where it spells /s/, and g where it spells /j/?',
        'look': 'c or g before e, i or y',
        'taught': ['face', 'cent', 'gym'],
        'transfer': [('place', 'Find your place.', 'c before e'), ('huge', 'A huge dog ran by.', 'g before e'), ('ice', 'Ice is cold.', 'c before e'), ('cage', 'The bird is in a cage.', 'g before e')],
        'limit': [('give', 'Give it back.', 'g stays hard before i'), ('gift', 'A gift for you.', 'g stays hard before i')],
        'control': [('one', 'I have one hat.'), ('they', 'They ran home.'), ('said', 'She said yes.')],
        'invented': [],
    },
    "families": [('plat', 'place, plate')],
}
