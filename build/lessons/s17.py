"""Step 17: A vowel that borrows a sound.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'A vowel that borrows a sound',
    "band": 'Single vowels',
    "words_md": '*come, some, done, from, was, what, do, to, who, does*; contrast *home/come, bone/done/gone*',
    "marks": 'none: the borrowing vowel stays bare',
    "kernel_md": '*was, does, done, gone*',
    "carney": '*o* for *u* beside *m* and *n*, where pen strokes ran together (*come*), p. 69; *a* after *w* (*want*, *wash*, *what*, *was*), p. 150; *do*, *to* and *who*, p. 198',
    "words": ['come', 'some', 'done', 'from', 'was', 'what', 'do', 'to', 'who', 'does'],
    "contrast_md": '*home/come, bone/done/gone*',
    "more": {'pairs': [['some', 'sum'], ['son', 'sun'], ['none', 'nun'], ['stove', 'love'], ['cove', 'cover'], ['won', 'one']], 'words': ['glove', 'above', 'ton', 'once', 'other', 'mother', 'brother', 'nothing', 'month', 'front', 'oven', 'cover', 'wonder', 'move', 'love', 'son', 'won']},
    "ufli": {'lessons': [], 'note': "UFLI treats these as words learned by heart. The path reads them as a vowel borrowing another vowel's sound."},
    "spelling": {
        'principle': 'Some vowels borrow another vowel&rsquo;s sound: the o of <b>come</b> spells the u of <i>up</i>, and so does the a of <b>was</b>. Spell them by the word, not the sound.',
        'words': [('come', '', 'Come here.'), ('some', '', 'Have some juice.'), ('done', '', 'I am done.'), ('from', '', 'A card from Gran.'), ('was', '', 'It was fun.'), ('what', '', 'What is that?'), ('do', '', 'Do you want it?'), ('who', '', 'Who is there?')],
        'contrast': ('The same letters, a borrowed sound.', [('home', 'home', ''), ('come', 'come', ''), ('bone', 'bone', ''), ('done', 'done', '')]),
        'build': ['s + o + me', 'd + o + ne', 'fr + o + m', 'w + a + s', 'wh + a + t', 't + o'],
        'use': [('Can you', 'come or comb', 'over?'), ('I want', 'some or sum', 'milk.'), ('This is', 'from or form', 'my mom.'), ('', 'Who or How', 'ate my sandwich?')],
        'check': [('l + o + ve', 'love'), ('m + o + n + ey', 'money'), ('n + o + ne', 'none'), ('h + o + me', 'home')],
        'notes': ['Next to m and n, old handwriting ran u into its neighbours, so scribes wrote o instead: <i>come</i>, <i>some</i>, <i>money</i> (Carney, p. 69).', 'The check ends with <i>home</i>, which keeps o&rsquo;s own sound: the borrowing isn&rsquo;t a rule to apply to every o.'],
    },
    "spelling_check": {
        'feature': 'Are these words spelled by the word, not the sound: o for the u of <i>up</i>, a for the o of <i>on</i>?',
        'look': 'the borrowed vowel',
        'taught': ['come', 'was', 'some'],
        'transfer': [('month', 'A month has four weeks.', 'o for the u of up'), ('wonder', 'I wonder why.', 'o for the u of up'), ('ton', 'A ton of bricks.', 'o for the u of up'), ('watch', 'Watch the bird.', 'a after w')],
        'limit': [('hut', 'A small hut.', 'u stays u: not every such sound is o')],
        'control': [('friend', 'My friend is here.'), ('said', 'She said yes.'), ('people', 'Many people came.')],
        'invented': [],
    },
}
