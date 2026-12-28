"""Step 28: Open and closed in longer words.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Open and closed in longer words',
    "band": 'Longer words',
    "words_md": 'one part, long: *tiger, paper, robot, super, later*; one part, short: *robin, visit, habit, cabin*; two parts: *music, basic*; contrast *even/seven, diner/dinner, super/supper, later/latter*',
    "marks": "none. A long first vowel has its long mark and no vault. A short one takes the consonant into its syllable (*sev·en*). A weak one stays bare, as in the contrast *even* and *seven*; step 29 is given to it. Where a suffix took a dropped *e*'s place, its vowel sends the vault: *mus(e) + ic*",
    "kernel_md": 'none',
    "carney": 'In a vowel-consonant-vowel run the first vowel is often short, and hard to predict without stress, p. 275; open syllables, p. 134',
    "move": 'Try the first vowel long, then short, then weak. Keep the one that makes a word you know, then mark it.',
    "research": 'Kearns (2020); his example word for this pattern is *tiger*. With one consonant between two vowels, the first vowel of a two-syllable word is long 47% of the time, short 25% and weak 21%. In longer words it is long only 19% of the time. The vowel matters: *u* is usually long (84%), and *e* is long only 18% of the time and weak 60%.',
    "words": ['tiger', 'paper', 'robot', 'super', 'later', 'robin', 'visit', 'habit', 'cabin', 'music', 'basic'],
    "contrast_md": '*even/seven, diner/dinner, super/supper, later/latter*',
    "parts": ['over-'],
    "parts_why": '*over-* opens with a long *o*, as *open* does.',
    "more": {'pairs': [['hoping', 'hopping'], ['robin', 'robot']], 'words': ['baby', 'lady', 'spider', 'hotel', 'zero', 'tulip', 'unit', 'cabin', 'visit', 'habit', 'rapid', 'exit', 'limit', 'finish', 'punish', 'solid', 'topic', 'comic', 'magic', 'valid', 'acid', 'tennis', 'city']},
    "ufli": {'lessons': [66, 67, 68]},
    "spelling": {
        'principle': 'In a two-syllable word with one consonant between the vowels, try the first vowel long, then short: <b>ti-ger</b>, but <b>sev-en</b>. Keep the one that makes a word you know.',
        'words': [('tiger', '', 'The tiger is asleep.'), ('paper', '', 'Fold the paper.'), ('robot', '', 'The robot can walk.'), ('seven', '', 'I am seven.'), ('lemon', '', 'Squeeze the lemon.'), ('robin', '', 'A robin sang.'), ('music', '', 'Turn up the music.'), ('river', '', 'We swam in the river.')],
        'contrast': ('The same pattern, different vowels: you have to try.', [('robot', 'robot', ''), ('robin', 'robin', ''), ('tiger', 'tiger', ''), ('river', 'river', '')]),
        'build': ['ti + ger', 'sev + en', 'pa + per', 'lem + on', 'ro + bot', 'riv + er'],
        'use': [('A', 'robin or robot', 'built a nest.'), ('I have', 'seven or even', 'pencils.'), ('Write on the', 'paper or pepper', '.'), ('We fished in the', 'river or rider', '.')],
        'check': [('pi + lot', 'pilot'), ('cab + in', 'cabin'), ('ze + ro', 'zero'), ('sil + ly', 'silly')],
        'notes': ['Kearns (2020) counted words like these: the first vowel was long 47% of the time, short 25% and weak 21%. So try long first, but expect to try again.', 'The check ends with <i>silly</i>, where a double consonant settles it: no trying needed.'],
        'build_h': 'Say it in syllables',
    },
    "spelling_check": {
        'feature': 'Is each syllable spelled as it is said: open for a long first vowel, closed for a short one?',
        'look': 'the first syllable',
        'taught': ['tiger', 'seven', 'robot'],
        'transfer': [('baby', 'The baby is asleep.', 'open: ba + by'), ('pupil', 'A new pupil.', 'open: pu + pil'), ('salad', 'Eat your salad.', 'closed: sal + ad'), ('comet', 'A bright comet.', 'closed: com + et')],
        'limit': [('rabbit', 'A rabbit hops.', 'a double consonant settles it: rab + bit')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [(None, 'tibon', 'open first syllable: one b', 'tibon, said tie-bon'), (None, 'vemit', 'closed first syllable', 'vemit, said vem-it')],
    },
    "notes": [('syllables.html', 'Where a syllable swoop ends')],
}
