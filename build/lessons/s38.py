"""Step 38: A suffix that starts with a consonant.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'A suffix that starts with a consonant',
    "band": 'Families',
    "words_md": '-ful: *hopeful, careful, useful, helpful*; -less: *hopeless, careless, useless*; -ness and -ment: *kindness, sadness, movement, payment*; -ship and -hood: *friendship, childhood*; y turns to i: *happiness, silliness, plentiful, penniless*; contrast *hoping/hopeful, caring/careful, using/useful, moving/movement*',
    "marks": 'none: the seam. The *e* stays, with its vault',
    "kernel_md": 'none',
    "carney": 'The *e* drops before an ending that begins with a vowel, p. 130; *i* before some endings (*happiness*), p. 136',
    "parts": ['-ful', '-less', '-ness', '-ment', '-ship', '-hood'],
    "parts_why": 'Back again, now joined to words. Each starts with a consonant, so the base keeps its *e*.',
    "words": ['hopeful', 'careful', 'useful', 'helpful', 'hopeless', 'careless', 'useless', 'kindness', 'sadness', 'movement', 'payment', 'friendship', 'childhood', 'happiness', 'silliness', 'plentiful', 'penniless'],
    "contrast_md": '*hoping/hopeful, caring/careful, using/useful, moving/movement*',
    "ufli": {'lessons': [], 'note': 'Not yet lined up with a UFLI lesson.'},
    "spelling": {
        'principle': 'A suffix that starts with a consonant changes nothing: <b>hope + ful</b> keeps its e. Only a final y still turns to i: <b>happy + ness</b> is <b>happiness</b>.',
        'words': [('hopeful', 'hope + ful', 'I am hopeful.'), ('careful', 'care + ful', 'Be careful.'), ('useful', 'use + ful', 'A map is useful.'), ('hopeless', 'hope + less', 'It is not hopeless.'), ('kindness', 'kind + ness', 'Thank you for your kindness.'), ('movement', 'move + ment', 'I saw a movement.'), ('friendship', 'friend + ship', 'Our friendship is strong.'), ('happiness', 'happy + ness', 'The pup is full of happiness.')],
        'contrast': ('A suffix that starts with a vowel drops the e. A suffix that starts with a consonant keeps it.', [('hoping', 'hop(e) + ing', ''), ('hopeful', 'hope + ful', ''), ('using', 'us(e) + ing', ''), ('useful', 'use + ful', '')]),
        'build': ['hope + ful', 'care + ful', 'use + less', 'kind + ness', 'move + ment', 'happy + ness'],
        'use': [('Be', 'careful or caring', 'with the glass.'), ('A map is', 'useful or using', '.'), ('The news is', 'hopeful or hoping', '.'), ('Thank you for your', 'kindness or kindly', '.')],
        'check': [('care + less', 'careless'), ('child + hood', 'childhood'), ('penny + less', 'penniless'), ('argue + ment', 'argument')],
        'notes': ['Carney: the e drops before an ending that begins with a vowel (p. 130). These endings begin with a consonant, so the base stays whole: <i>hope + ful</i>, <i>move + ment</i>.', 'A final y after a consonant still turns to i (step 36): <i>happiness</i>, <i>plentiful</i>, <i>penniless</i>.', '<i>-ful</i> has one l. The word <i>full</i> has two.', 'The check ends with <i>argument</i>, where the e drops before a consonant suffix. <i>Truly</i> does the same.'],
        'build_h': 'Join them',
        'more_links': [('Step 15', 'steps/15.html', 'the e drops'), ('Step 36', 'steps/36.html', 'y turns to i')],
    },
    "spelling_check": {
        'feature': 'Does the base keep its e before -ful, -less, -ness and -ment, and does a final y turn to i?',
        'look': 'the base kept whole',
        'taught': ['hopeful', 'movement', 'happiness'],
        'transfer': [('useless', 'A broken cup is useless.', 'use + less'), ('sadness', 'A day of sadness.', 'sad + ness'), ('helpful', 'Thank you for being helpful.', 'help + ful'), ('silliness', 'Enough silliness.', 'silly + ness')],
        'limit': [('truly', 'I am truly sorry.', 'the e of true drops')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [],
    },
}
