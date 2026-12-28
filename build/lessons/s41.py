"""Step 41: -ate, -or and -ive.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": '-ate, -or and -ive',
    "band": 'Words built from parts',
    "words_md": '-ate: *educate, illustrate, narrate*; -or: *collector, conductor, inspector*; -ive: *protective, detective, productive*; contrast *act/actor/active, protect/protector/protective, collect/collector/collective, educate/educator, narrate/narrator/narrative*',
    "marks": 'none: the seam before the suffix, and a vault from the suffix vowel where an *e* dropped',
    "kernel_md": 'none',
    "carney": '*-er* and *-or* for the one who does it, p. 426; *-ive*, a common Latinate suffix, p. 231; verbs in *-ate* keep the full vowel, p. 207',
    "words": ['educate', 'illustrate', 'narrate', 'collector', 'conductor', 'inspector', 'protective', 'detective', 'productive'],
    "contrast_md": '*act/actor/active, protect/protector/protective, collect/collector/collective, educate/educator, narrate/narrator/narrative*',
    "more": {'pairs': [['detect', 'detector', 'detective'], ['conduct', 'conductor'], ['inspect', 'inspector'], ['select', 'selective'], ['create', 'creator']], 'words': ['descriptive', 'prescriptive', 'actor', 'active', 'creator', 'educator', 'narrator', 'narrative', 'protector', 'collective', 'selective', 'detector']},
    "ufli": {'lessons': [120, 121], 'note': "UFLI's -ture is the path's -ure: the t belongs to the base."},
    "spelling": {
        'principle': 'Three suffixes join at a seam: <b>narr + ate</b>, <b>collect + or</b>, <b>protect + ive</b>. An e drops before a suffix that starts with a vowel.',
        'words': [('educate', 'e + duc + ate', 'Schools educate children.'), ('narrate', 'narr + ate', 'She will narrate the film.'), ('collector', 'col + lect + or', 'He is a stamp collector.'), ('conductor', 'con + duct + or', 'The conductor raised her arms.'), ('inspector', 'in + spect + or', 'The inspector checked the bus.'), ('protective', 'pro + tect + ive', 'Wear protective glasses.'), ('detective', 'de + tect + ive', 'The detective found a clue.'), ('productive', 'pro + duct + ive', 'We had a productive day.')],
        'contrast': ('One base, three endings. The e of -ate drops before -or and -ive.', [('narrate', 'narr + ate', ''), ('narrator', 'narr + at(e) + or', ''), ('narrative', 'narr + at(e) + ive', '')]),
        'build': ['protect + or', 'protect + ive', 'collect + or', 'collect + ive', 'educate + or', 'narrate + or'],
        'use': [('The', 'narr + at(e) + or', 'read the first line.'), ('A', 'de + tect + ive', 'looks for clues.'), ('The', 'con + duct + or', 'took our tickets.'), ('Wear', 'pro + tect + ive', 'gloves.')],
        'check': [('select + ive', 'selective'), ('create + ive', 'creative'), ('invent + or', 'inventor'), ('teach + er', 'teacher')],
        'notes': ['Carney: <i>-or</i> names the one who does it, beside <i>-er</i> (p. 426); <i>-ive</i> is a common Latinate suffix (p. 231).', 'The check ends with <i>teacher</i>: an English base takes <i>-er</i>.'],
        'more_links': [('Step 15', 'steps/15.html', 'the e drops, its jobs move'), ('Step 42', 'steps/42.html', 'act, actor, active')],
    },
    "spelling_check": {
        'feature': 'Is the base kept whole before -ate, -or and -ive, with the e of -ate dropped before a vowel?',
        'look': 'the base kept',
        'taught': ['collector', 'detective', 'narrate'],
        'transfer': [('director', 'The director called cut.', 'direct + or'), ('instructor', 'Our swim instructor is kind.', 'instruct + or'), ('attractive', 'An attractive garden.', 'attract + ive'), ('illustrator', 'The illustrator drew a fox.', 'il + lustr + at(e) + or')],
        'limit': [('runner', 'A fast runner.', 'an English base takes -er, and the n doubles')],
        'control': [('lemon', 'He cut a lemon.'), ('seven', 'I have seven cards.'), ('river', 'The river is cold.')],
        'invented': [('zect + or', 'zector', 'the base whole, then -or', None), ('plim + ive', 'plimive', 'the base whole, then -ive', None)],
    },
}
