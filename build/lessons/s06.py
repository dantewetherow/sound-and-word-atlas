"""Step 6: Closed words in the kernel.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Closed words in the kernel',
    "band": 'Units',
    "words_md": '*has, had, did, can, will, shall, must, get, went, spell, kid, van, zip*',
    "marks": 'black bond bar on doubled endings (*will*, *spell*); the box comes with endings at step 14',
    "kernel_md": '*has, had, did, can, will, shall, must, get, went*',
    "carney": 'At the end of a word, doubling is largely limited to *ff*, *ss*, *ll*, *ck*, *tch* and *dge* (rule #D5), p. 123; *add*, *egg* and the short word rule, pp. 123, 131',
    "parts": ['duct', 'lect', 'script', 'trans-', '-est', '-less', '-ness'],
    "parts_why": 'Closed, with two consonants after the vowel, as *must* and *spell*.',
    "words": ['has', 'had', 'did', 'can', 'will', 'shall', 'must', 'get', 'went', 'spell', 'kid', 'van', 'zip'],    # kid, van, zip added 1 January 2027: the course is taught alone, so a taught word brings in each consonant (Dante: 'fill the missing consonants and spread them over steps 4 to 6')
    "contrast_md": '',
    "more": {'pairs': [['top', 'stop'], ['pot', 'spot'], ['sip', 'slip'], ['lip', 'flip'], ['tap', 'trap'], ['rag', 'drag'], ['lack', 'black'], ['sell', 'spell'], ['pack', 'peck', 'pick', 'puck'], ['bill', 'bell'], ['fill', 'fell'], ['miss', 'mess', 'moss'], ['pack', 'peck', 'pick'], ['lack', 'lick', 'lock', 'luck']], 'words': ['doll', 'fill', 'hill', 'shell', 'smell', 'spill', 'still', 'well', 'yell', 'pass', 'boss', 'dress', 'script', 'stop', 'step', 'spot', 'plan', 'club', 'drop', 'trip', 'flag', 'frog', 'grab', 'sled', 'slip', 'snap', 'swim', 'spin', 'crab', 'clap', 'skip', 'sell', 'miss', 'kick', 'pick', 'back', 'black', 'duck', 'truck', 'neck', 'clock']},
    "ufli": {'lessons': [35, 36, 37, 38, 39, 40, 41, 42, 44, 69], 'note': 'Ll and ss arrive with kernel words (will, spell), with ck and tch beside them. UFLI practises clusters in its review lessons, 35 to 41.'},
    "spelling": {
        'principle': 'Most short words are closed: a short vowel with a consonant after it. At the end of a word, <b>l</b>, <b>s</b> and <b>f</b> often double after a short vowel: <b>will</b>, <b>spell</b>.',
        'words': [('has', '', 'She has a cat.'), ('had', '', 'We had fun.'), ('did', '', 'Did you see it?'), ('can', '', 'I can swim.'), ('will', '', 'I will help.'), ('must', '', 'You must stop.'), ('went', '', 'He went home.'), ('spell', '', 'Can you spell it?')],
        'contrast': ('After a short vowel at the end, l doubles: <i>will</i>, <i>spell</i>, <i>shall</i>. <i>Has</i> keeps one s, which spells /z/.', [('will', 'will', ''), ('spell', 'spell', ''), ('shall', 'shall', ''), ('has', 'has', '')]),
        'build': ['w + i + ll', 'sp + e + ll', 'm + u + st', 'w + e + nt', 'c + a + n', 'd + i + d'],
        'use': [('We', 'had or has', 'lunch at noon.'), ('You', 'must or much', 'wash your hands.'), ('She', 'went or want', 'to the park.'), ('I', 'will or well', 'be there.')],
        'check': [('b + e + ll', 'bell'), ('m + e + ss', 'mess'), ('o + ff', 'off'), ('b + u + s', 'bus')],
        'notes': ['At the end of a word, doubled letters are mostly ff, ss and ll. Ck, tch and dge are doubled spellings too (Carney&rsquo;s rule #D5, p. 123).', 'The check ends with <i>bus</i>, a short vowel with one s. A few words keep one: <i>bus</i>, <i>gas</i>, <i>yes</i>.'],
        'more_links': [('Step 14', 'steps/14.html', 'the box blocks the vault')],
    },
    "spelling_check": {
        'feature': 'Does a short vowel get a consonant after it, with l, s and f doubled at the end?',
        'look': 'll, ss or ff at the end',
        'taught': ['will', 'spell', 'went'],
        'transfer': [('hill', 'Run up the hill.', 'll'), ('kiss', 'Give Gran a kiss.', 'ss'), ('cliff', 'Stand back from the cliff.', 'ff'), ('fell', 'He fell down.', 'll')],
        'limit': [('gas', 'The car needs gas.', 'one s: a few short words keep one'), ('if', 'Ask if you can.', 'one f: a small word')],
        'control': 'EARLY',
        'invented': [(None, 'zell', 'll after short e', 'zell, rhymes with bell'), (None, 'miff', 'ff after short i', 'miff, rhymes with cliff')],
    },
    "studies": [('studies/phonesthemes.html', 'Sound and meaning')],
}
