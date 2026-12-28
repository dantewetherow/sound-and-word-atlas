"""Step 29: A weak vowel in a two-syllable word.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'A weak vowel in a two-syllable word',
    "band": 'Longer words',
    "words_md": 'the second vowel weak: *open, seven, lemon, human, bacon, moment, model, planet, ticket, pilot, silent, lesson, happen*; the first vowel weak: *away, ago, upon, today*; contrast *go/ago, way/away, lesson/lessen, medal/metal, pedal/petal*',
    "marks": 'the schwa: a small ə over a vowel said weakly. The vowel stays bare, with no long mark and no short mark',
    "kernel_md": 'none',
    "carney": 'No vowel letter stands for the weak vowel alone, p. 203',
    "parts": ['a-'],
    "parts_why": 'A weak vowel alone in its syllable, as *away* and *ago*.',
    "words": ['open', 'seven', 'lemon', 'human', 'bacon', 'moment', 'model', 'planet', 'ticket', 'pilot', 'silent', 'lesson', 'happen', 'away', 'ago', 'upon', 'today'],
    "contrast_md": '*go/ago, way/away, lesson/lessen, medal/metal, pedal/petal*',
    "more": {'pairs': [['pilot', 'pivot'], ['pocket', 'rocket'], ['jacket', 'packet', 'racket'], ['hidden', 'ridden'], ['garden', 'harden'], ['taken', 'token']], 'words': ['label', 'student', 'final', 'frozen', 'broken', 'camel', 'panel', 'salad', 'taken', 'given', 'hidden', 'kitten', 'button', 'cotton', 'sudden', 'garden', 'kitchen', 'chicken', 'wagon', 'melon', 'basket', 'pocket', 'jacket', 'rocket', 'woman', 'women', 'giant', 'centre']},
    "ufli": {'lessons': [], 'note': "We haven't found a UFLI lesson given to the weak vowel. Its words meet one from the first lessons with two-syllable words."},
    "spelling": {
        'principle': 'In many two-syllable words one vowel is said weakly. Its sound doesn&rsquo;t tell you the letter: <b>lesson</b>, <b>lessen</b>. Learn the letter with the word.',
        'words': [('human', '', 'The human hand has five fingers.'), ('bacon', '', 'Bacon sizzled in the pan.'), ('moment', '', 'Wait a moment.'), ('model', '', 'He built a model plane.'), ('planet', '', 'Earth is a planet.'), ('ticket', '', 'I lost my ticket.'), ('pilot', '', 'The pilot landed the plane.'), ('silent', '', 'The room was silent.'), ('away', '', 'Put the toys away.'), ('ago', '', 'It was long ago.')],
        'contrast': ('One sound, two letters: the o of <i>lesson</i> and the e of <i>lessen</i> are said alike.', [('lesson', 'lesson', ''), ('lessen', 'lessen', '')]),
        'build': ['hu + man', 'ba + con', 'mo + ment', 'mod + el', 'plan + et', 'a + way'],
        'use': [('Earth is a', 'planet or plant', '.'), ('Wait a', 'moment or model', '.'), ('Put your coat', 'away or way', '.'), ('The room went', 'silent or salad', '.')],
        'check': [('o + pen', 'open'), ('bas + ket', 'basket'), ('a + go', 'ago'), ('les + son', 'lesson')],
        'notes': ['Carney notes that no vowel letter stands for the weak vowel alone (p. 203). So the sound can&rsquo;t tell a speller which letter to write.', 'The check ends with <i>lesson</i>: ask which letter the weak vowel takes, and what the other word is.'],
        'build_h': 'Say it in syllables',
        'more_links': [('Step 28', 'steps/28.html', 'open and closed in longer words')],
    },
    "spelling_check": {
        'feature': 'Is the weak vowel spelled with the letter its word has, not the one it sounds like?',
        'look': 'the weak vowel&rsquo;s letter',
        'taught': ['human', 'planet', 'away'],
        'transfer': [('seven', 'I have seven cards.', 'e'), ('lemon', 'He cut a lemon.', 'o'), ('salad', 'Eat your salad.', 'a'), ('pencil', 'Sharpen your pencil.', 'i')],
        'limit': [('robot', 'The robot can walk.', 'both vowels are said in full: no weak vowel')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [],
    },
    "families": [('human', 'human')],
}
