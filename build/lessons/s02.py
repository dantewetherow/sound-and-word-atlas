"""Step 2: Closed two-letter words.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Closed two-letter words',
    "band": 'Sounds and syllables',
    "words_md": '*at, an, am, as, on, up, us*',
    "marks": 'none',
    "kernel_md": '*am*',
    "carney": 'The short word rule: lexical words usually have at least three letters, and function words can have two, pp. 131–133; short a, p. 143; short u, p. 147; short o, p. 149; *s* for /z/, p. 238',
    "parts": ['un-', 'ad-', 'ab-', 'ob-', 'im-', 'il-', 'en-', 'ex-'],
    "parts_why": 'A short vowel closed by one consonant, as *at* and *up*.',
    "words": ['at', 'an', 'am', 'as', 'on', 'up', 'us'],
    "contrast_md": '',
    "more": {'pairs': [['at', 'it'], ['an', 'in', 'on'], ['as', 'is', 'us'], ['up', 'us'], ['am', 'an', 'at'], ['on', 'an'], ['top', 'tip', 'tap'], ['pot', 'pit', 'pat'], ['nut', 'not'], ['mat', 'pat', 'sat', 'fat'], ['map', 'tap', 'nap', 'sap'], ['mat', 'map', 'man'], ['fun', 'fan', 'fin'], ['sun', 'sum'], ['pin', 'pit'], ['top', 'mop', 'pop']], 'words': ['map', 'top', 'fun', 'sun', 'fan', 'pop', 'fat', 'tap', 'pin', 'pit', 'pat', 'nut', 'mat', 'nap', 'sip', 'pup', 'mop', 'tip', 'pot', 'pan', 'sum', 'tan']},
    "ufli": {'lessons': [1, 2, 3, 5, 6, 11, 12, 15, 21]},
    "spelling": {
        'principle': 'A short vowel needs a consonant after it. In a two-letter word that one consonant closes it: <b>at</b>, <b>on</b>, <b>up</b>.',
        'words': [('at', '', 'Look at me.'), ('an', '', 'I have an apple.'), ('am', '', 'I am six.'), ('as', '', 'Run as fast as you can.'), ('on', '', 'Turn on the light.'), ('up', '', 'Get up.'), ('us', '', 'Come with us.')],
        'contrast': ('The same two letters, open and closed: the o of <i>no</i> spells its name; in <i>on</i> it is short.', [('no', 'no', ''), ('on', 'on', '')]),
        'build': ['a, closed with t', 'a, closed with n', 'a, closed with m', 'o, closed with n', 'u, closed with p', 'u, closed with s'],
        'use': [('Look', 'at or an', 'the dog.'), ('I', 'am or an', 'seven.'), ('Get', 'up or us', 'now.'), ('Put it', 'on or an', 'the box.')],
        'check': [('o + x', 'ox'), ('i + f', 'if'), ('i + t', 'it'), ('o + f', 'of')],
        'notes': ['These are almost all small words. Carney&rsquo;s short word rule: words that carry meaning have at least three letters, and small words like these can have two (pp. 131&ndash;133). A content word with the same sounds adds a letter: <i>inn</i> beside <i>in</i>, <i>add</i> beside <i>ad</i>.', 'The check ends with <i>of</i>, where the idea stops: its o borrows the sound of <i>up</i> and its f spells /v/.'],
        'build_h': 'Close it',
        'listen': 'The s of <i>as</i> spells /z/; the s of <i>us</i> spells /s/. Either way it closes the word.',
        'more_links': [('Step 6', 'steps/06.html', 'closed words in the kernel')],
    },
    "spelling_check": {
        'feature': 'Does a short vowel in a small word get one consonant after it?',
        'look': 'short vowel, one consonant after',
        'taught': ['at', 'up', 'on'],
        'transfer': [('tub', 'A tub of water.', 'short u, closed by b'), ('in', 'Come in.', ''), ('cup', 'A cup of milk.', 'short u, closed by p'), ('mop', 'Mop the floor.', 'short o, closed by p')],
        'limit': [('add', 'Add one more.', 'a word that carries meaning takes at least three letters: not <i>ad</i>')],
        'control': [('the', 'The sun is up.'), ('you', 'I can see you.'), ('was', 'It was fun.')],
        'invented': [(None, 'og', 'short o, closed by g', 'og, rhymes with dog'), (None, 'ub', 'short u, closed by b', 'ub, rhymes with cub')],
    },
}
