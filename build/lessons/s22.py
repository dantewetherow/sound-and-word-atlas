"""Step 22: The ouch and oil sounds.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'The ouch and oil sounds',
    "band": 'More units',
    "words_md": '*out, round, found, how, now, down, coin, point, boy, toy*; contrast *now/snow*',
    "marks": 'none: *ow* joins the teams with two sounds',
    "kernel_md": 'none',
    "carney": '*ou* and *ow*, p. 169; *oi* and *oy*, p. 202',
    "words": ['out', 'round', 'found', 'how', 'now', 'down', 'coin', 'point', 'boy', 'toy'],
    "contrast_md": '*now/snow*',
    "more": {'pairs': [['cow', 'crow'], ['owl', 'bowl'], ['brown', 'grown'], ['loud', 'load'], ['out', 'oat'], ['toy', 'toe'], ['boy', 'bow'], ['boil', 'bowl'], ['oil', 'owl']], 'words': ['cloud', 'loud', 'mouth', 'south', 'house', 'mouse', 'shout', 'sound', 'ground', 'count', 'town', 'crown', 'clown', 'flower', 'towel', 'oil', 'boil', 'soil', 'about', 'brown', 'cow', 'owl', 'joy', 'enjoy']},
    "ufli": {'lessons': [95, 96]},
    "spelling": {
        'principle': 'The sound of <b>ouch</b> is spelled <b>ou</b> or <b>ow</b>; the sound of <b>oil</b> is <b>oi</b> or <b>oy</b>. Inside a word, usually ou and oi; at the end, ow and oy.',
        'words': [('out', '', 'Go out.'), ('round', '', 'The ball is round.'), ('found', '', 'I found it!'), ('how', '', 'How are you?'), ('down', '', 'Sit down.'), ('coin', '', 'A shiny coin.'), ('boy', '', 'The boy ran.'), ('toy', '', 'My toy car.')],
        'contrast': ('<i>ow</i> can spell two sounds.', [('now', 'now', ''), ('snow', 'snow', '')]),
        'build': ['r + ou + nd', 'd + ow + n', 'c + oi + n', 'b + oy', 'p + oi + nt', 'c + ow'],
        'use': [('I', 'found or fond', 'my hat!'), ('Sit', 'down or done', '.'), ('Flip a', 'coin or corn', '.'), ('Which', 'toy or tie', 'do you want?')],
        'check': [('cl + ou + d', 'cloud'), ('c + ow', 'cow'), ('j + oi + n', 'join'), ('gr + ow', 'grow')],
        'notes': ['<i>Down</i> and <i>town</i> have ow inside a word; the inside-and-end tendency is a help, not a rule (Carney, pp. 169, 202).', 'The check ends with <i>grow</i>, where ow spells the long o.'],
    },
    "spelling_check": {
        'feature': 'Are ou and oi used inside a word, ow and oy at the end?',
        'look': 'the spelling for the place',
        'taught': ['found', 'coin', 'boy'],
        'transfer': [('shout', 'Don&rsquo;t shout.', 'ou inside'), ('soil', 'Plants grow in soil.', 'oi inside'), ('enjoy', 'Enjoy the show.', 'oy at the end'), ('now', 'Do it now.', 'ow at the end')],
        'limit': [('town', 'We drove to town.', 'ow inside this word')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [(None, 'zoy', 'oy at the end', 'zoy, rhymes with boy'), (None, 'ploud', 'ou inside', 'ploud, rhymes with cloud')],
    },
}
