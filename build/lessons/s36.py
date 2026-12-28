"""Step 36: -y, -ly and y turns to i.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": '-y, -ly and y turns to i',
    "band": 'Families',
    "words_md": '*sadly, slowly, happily, happier, tried, carries*; contrast *try/tried, play/played*',
    "marks": 'none: the seam',
    "kernel_md": 'none',
    "carney": '*-y* and *-ies* (*berry*, *berries*), p. 70; *carry*, *carried*, *carries*, p. 135; *i* before some endings (*happiness*), p. 136',
    "parts": ['-y', '-ly'],
    "parts_why": 'The suffixes of this step.',
    "words": ['sadly', 'slowly', 'happily', 'happier', 'tried', 'carries'],
    "contrast_md": '*try/tried, play/played*',
    "more": {'pairs': [['cry', 'cries'], ['baby', 'babies'], ['happy', 'happily'], ['key', 'keys'], ['spy', 'spies'], ['easy', 'easily'], ['sad', 'sadly'], ['day', 'days']], 'words': ['badly', 'softly', 'quickly', 'kindly', 'gladly', 'sweetly', 'loudly', 'easily', 'luckily', 'funnier', 'sunnier', 'easier', 'cried', 'dried', 'fried', 'spied', 'tries', 'babies']},
    "ufli": {'lessons': [100, 101, 110, 123]},
    "spelling": {
        'principle': 'A <b>y</b> at the end of a base turns to <b>i</b> before most suffixes when a consonant comes before it: <b>try</b>, <b>tried</b>. After a vowel it stays: <b>play</b>, <b>played</b>.',
        'words': [('sadly', 'sad + ly', 'He waved sadly.'), ('slowly', 'slow + ly', 'The snail moved slowly.'), ('happily', 'happ(y&rarr;i) + ly', 'They played happily.'), ('happier', 'happ(y&rarr;i) + er', 'She is happier now.'), ('tried', 'tr(y&rarr;i) + ed', 'I tried my best.'), ('carries', 'carr(y&rarr;i) + es', 'He carries the bag.'), ('cried', 'cr(y&rarr;i) + ed', 'The baby cried.'), ('babies', 'bab(y&rarr;i) + es', 'The babies slept.')],
        'contrast': ('After a consonant, y turns to i; after a vowel, it stays.', [('try', 'try', ''), ('tried', 'tr(y&rarr;i) + ed', ''), ('play', 'play', ''), ('played', 'play + ed', '')]),
        'build': ['try + ed', 'cry + es', 'happy + ly', 'baby + es', 'slow + ly', 'carry + ed'],
        'use': [('She', 'try', 'again yesterday.'), ('He', 'carry', 'the box every day.'), ('Walk', 'slow', '.'), ('We are', 'happy', 'than before.')],
        'check': [('fly + es', 'flies'), ('funny + er', 'funnier'), ('stay + ed', 'stayed'), ('dry + ing', 'drying')],
        'notes': ['The y turns to i because English rarely spells y in the middle of a word. It stays before <i>-ing</i> so that two i&rsquo;s don&rsquo;t meet (Carney, pp. 70, 135&ndash;136).', 'The check ends with <i>drying</i>, where the y stays.'],
        'more_links': [('The hap family', 'roots/hap.html', 'happy, happier, happily')],
    },
    "spelling_check": {
        'feature': 'Does y turn to i before a suffix after a consonant, and stay after a vowel or before -ing?',
        'look': 'y or i at the seam',
        'taught': ['tried', 'babies', 'happily'],
        'transfer': [('ponies', 'Two ponies ran.', 'y to i, then es'), ('busily', 'They worked busily.', 'y to i'), ('copied', 'She copied it.', 'y to i, then ed'), ('tidier', 'My room is tidier.', 'y to i, then er')],
        'limit': [('enjoyed', 'We enjoyed it.', 'y stays after a vowel'), ('crying', 'The baby is crying.', 'y stays before ing')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [('zuppy + es', 'zuppies', 'y to i', None), ('blay + ed', 'blayed', 'y stays after a vowel', None)],
    },
    "families": [('sker', 'share, sharp, short'), ('hap', 'hap')],
}
