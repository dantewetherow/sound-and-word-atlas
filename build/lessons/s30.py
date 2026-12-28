"""Step 30: Weak vowels in longer words.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Weak vowels in longer words',
    "band": 'Longer words',
    "words_md": '*happiness, medicine, harmony, remedy, similar, agreement, government, management, development*; contrast *happy/happiness, agree/agreement, govern/government, manage/management, develop/development*',
    "marks": 'none: the schwa, now on more than one vowel in a word',
    "kernel_md": 'none',
    "carney": 'No vowel letter stands for the weak vowel alone, p. 203',
    "parts": ['-ment'],
    "parts_why": 'A suffix with a weak vowel, as *agreement*.',
    "words": ['happiness', 'medicine', 'harmony', 'remedy', 'similar', 'agreement', 'government', 'management', 'development'],
    "contrast_md": '*happy/happiness, agree/agreement, govern/government, manage/management, develop/development*',
    "more": {'pairs': [['pay', 'payment']], 'words': ['family', 'remember', 'company', 'holiday', 'customer', 'forgotten', 'happening']},
    "ufli": {'lessons': [], 'note': 'As step 29: no UFLI lesson is lined up with the weak vowel.'},
    "spelling": {
        'principle': 'A suffix can add a weak vowel to a word. The base keeps its spelling: <b>govern</b>, <b>govern + ment</b>.',
        'words': [('agreement', 'agree + ment', 'We made an agreement.'), ('government', 'govern + ment', 'The government made a new law.'), ('management', 'manage + ment', 'The store has new management.'), ('development', 'develop + ment', 'We read about a new development.'), ('happiness', 'hap + p + (y&rarr;i) + ness', 'Her happiness showed.'), ('medicine', '', 'Take your medicine.'), ('harmony', '', 'They sang in harmony.'), ('remedy', '', 'Rest is a good remedy.'), ('similar', '', 'The two hats are similar.')],
        'contrast': ('The suffix -ment has a weak vowel. The base keeps its spelling.', [('govern', 'govern', ''), ('government', 'govern + ment', ''), ('manage', 'manage', ''), ('management', 'manage + ment', '')]),
        'build': ['agree + ment', 'govern + ment', 'manage + ment', 'develop + ment', 'pay + ment', 'ship + ment'],
        'use': [('Take your', 'medicine or medical', '.'), ('Sign the', 'agreement or agreeing', '.'), ('They sang in', 'harmony or harmful', '.'), ('The two are', 'similar or simple', '.')],
        'check': [('punish + ment', 'punishment'), ('base + ment', 'basement'), ('excite + ment', 'excitement'), ('argue + ment', 'argument')],
        'notes': ['Carney notes that no vowel letter stands for the weak vowel alone (p. 203). A base the learner can already spell settles most of the letters.', 'The check ends with <i>argument</i>, where the e of <i>argue</i> drops before -ment. Most bases keep it: <i>basement</i>, <i>excitement</i>.'],
        'more_links': [('Step 29', 'steps/29.html', 'a weak vowel in a two-syllable word')],
    },
    "spelling_check": {
        'feature': 'Is the base spelled whole before -ment and -ness, and does each weak vowel have its own letter?',
        'look': 'the base kept',
        'taught': ['agreement', 'government', 'happiness'],
        'transfer': [('statement', 'Read the statement.', 'state + ment'), ('equipment', 'Pack the equipment.', 'equip + ment'), ('kindness', 'Thank you for your kindness.', 'kind + ness'), ('darkness', 'We sat in darkness.', 'dark + ness')],
        'limit': [('emptiness', 'The hall had an emptiness.', 'y turns to i: empt(y&rarr;i) + ness')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [('zarm + ment', 'zarmment', 'the base whole, then -ment', None), ('plim + ness', 'plimness', 'the base whole, then -ness', None)],
    },
}
