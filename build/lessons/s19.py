"""Step 19: The long u sound.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'The long u sound',
    "band": 'Vowel teams',
    "words_md": '*too, moon, food, new, grew, blue, true, you, soup*; contrast *do/due/dew*',
    "marks": 'none',
    "kernel_md": 'none',
    "carney": 'Long u, p. 196; long u with a *y* sound before it (*cute*), p. 200',
    "words": ['too', 'moon', 'food', 'new', 'grew', 'blue', 'true', 'you', 'soup'],
    "contrast_md": '*do/due/dew*',
    "more": {'pairs': [['blew', 'blue'], ['flew', 'flu'], ['hot', 'hoot'], ['shot', 'shoot'], ['rot', 'root'], ['mod', 'mood'], ['hop', 'hoop'], ['cub', 'cube']], 'words': ['zoo', 'boot', 'cool', 'pool', 'room', 'spoon', 'roof', 'tooth', 'broom', 'noon', 'stew', 'chew', 'drew', 'few', 'glue', 'clue', 'group', 'youth', 'soon', 'blew', 'fruit', 'suit']},
    "ufli": {'lessons': [90, 91, 115]},
    "spelling": {
        'principle': 'The long u sound has many spellings: <b>oo</b>, <b>ew</b>, <b>ue</b>, <b>ou</b>. Learn each word with its spelling.',
        'words': [('too', '', 'Me too!'), ('moon', '', 'Look at the moon.'), ('food', '', 'We need food.'), ('new', '', 'I have new shoes.'), ('grew', '', 'The plant grew.'), ('blue', '', 'The sky is blue.'), ('true', '', 'Is it true?'), ('soup', '', 'Hot soup.')],
        'contrast': ('Three spellings, one sound.', [('do', 'do', ''), ('due', 'due', ''), ('dew', 'dew', '')]),
        'build': ['m + oo + n', 'n + ew', 'bl + ue', 's + ou + p', 'f + oo + d', 'gr + ew'],
        'use': [('The sky is', 'blue or blew', '.'), ('The wind', 'blew or blue', 'hard.'), ('I want', 'two or too', 'cookies.'), ('Can I come', 'too or two', '?')],
        'check': [('sp + oo + n', 'spoon'), ('fl + ew', 'flew'), ('gl + ue', 'glue'), ('b + oo + k', 'book')],
        'notes': ['<i>Blue</i> and <i>blew</i>, <i>too</i> and <i>two</i>: the sentence chooses the spelling.', 'The check ends with <i>book</i>, where oo spells its other sound. That is step 20.'],
    },
    "spelling_check": {
        'feature': 'Is long u spelled with a team the learner has met: oo, ew, ue, ou?',
        'look': 'a team for long u',
        'taught': ['moon', 'new', 'blue'],
        'transfer': [('room', 'Go to your room.', 'oo'), ('chew', 'Chew your food.', 'ew'), ('clue', 'Find the clue.', 'ue'), ('group', 'Join the group.', 'ou')],
        'limit': [('two', 'I have two cats.', 'tw: spelled by its family, <i>twin</i> and <i>twelve</i>')],
        'control': [('friend', 'My friend is here.'), ('said', 'She said yes.'), ('people', 'Many people came.')],
        'invented': [],
    },
    "families": [('leuk', 'lumin, luc')],
}
