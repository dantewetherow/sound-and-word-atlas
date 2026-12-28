"""Step 11: Vowel teams.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Vowel teams',
    "band": 'Jobs across letters',
    "words_md": '*may, day, see, been, might, night*',
    "marks": 'none',
    "kernel_md": '*may, might, been*',
    "carney": 'Long a, p. 164; long e, p. 155; *igh*, p. 154',
    "words": ['may', 'day', 'see', 'been', 'might', 'night'],
    "contrast_md": '',
    "more": {'pairs': [['met', 'meet'], ['fed', 'feed'], ['bet', 'beet'], ['ten', 'teen'], ['lit', 'light'], ['sit', 'sight'], ['fit', 'fight'], ['hi', 'high'], ['red', 'reed'], ['wed', 'weed']], 'words': ['say', 'pay', 'play', 'stay', 'tray', 'clay', 'bee', 'free', 'tree', 'three', 'green', 'sheep', 'feet', 'seed', 'way', 'keep', 'need', 'sleep', 'sweet', 'week', 'meet', 'high', 'light', 'right', 'bright', 'sight', 'tight', 'fight']},
    "ufli": {'lessons': [84, 85, 87], 'note': 'Ay, ee and igh arrive at step 11. UFLI begins vowel teams at lesson 84.'},
    "spelling": {
        'principle': 'Two vowel letters can spell one vowel sound together, as a team: <b>ay</b> in <b>day</b>, <b>ee</b> in <b>see</b>, <b>igh</b> in <b>night</b>.',
        'words': [('may', '', 'May I go?'), ('day', '', 'It is a sunny day.'), ('play', '', 'Let&rsquo;s play.'), ('see', '', 'I see a bird.'), ('tree', '', 'Climb the tree.'), ('been', '', 'Where have you been?'), ('might', '', 'It might rain.'), ('night', '', 'Good night.')],
        'contrast': ('A team spells the vowel&rsquo;s name; one vowel with a consonant after it is short.', [('may', 'may', ''), ('man', 'man', ''), ('see', 'see', ''), ('set', 'set', '')]),
        'build': ['d + ay', 's + ee', 'n + igh + t', 'pl + ay', 'tr + ee', 'l + igh + t'],
        'use': [('It is a sunny', 'day or did', '.'), ('Climb the', 'tree or try', '.'), ('Turn on the', 'light or lit', '.'), ('It', 'might or night', 'snow.')],
        'check': [('w + ay', 'way'), ('f + ee + t', 'feet'), ('r + igh + t', 'right'), ('s + ai + d', 'said')],
        'notes': ['<i>Been</i> is said with the vowel of <i>bin</i> in many places, and with the vowel of <i>bean</i> in others.', 'The check ends with <i>said</i>, where a team spells another sound. That is step 20.'],
        'more_links': [('Step 18', 'steps/18.html', 'teams for the long vowels')],
    },
    "spelling_check": {
        'feature': 'Is the vowel spelled with its team: ay at the end, ee, igh?',
        'look': 'the team',
        'taught': ['day', 'tree', 'night'],
        'transfer': [('clay', 'Make a pot of clay.', 'ay'), ('sleep', 'Go to sleep.', 'ee'), ('high', 'The kite is high.', 'igh'), ('green', 'Green grass.', 'ee')],
        'limit': [('they', 'They are here.', 'ey spells the sound of ay here')],
        'control': [('one', 'I have one hat.'), ('of', 'A cup of tea.'), ('could', 'I could see it.')],
        'invented': [(None, 'zay', 'ay at the end', 'zay, rhymes with day'), (None, 'gleep', 'a team for long e (<i>gleap</i> is fair too)', 'gleep, rhymes with sleep')],
    },
    "tools": [('teams.html', 'Letter teams')],
}
