"""Step 27: or and ar after w, and eer and oar.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'or and ar after w, and eer and oar',
    "band": 'More units',
    "words_md": 'after w: *work, word, world, worth, worm, war, warm*; eer: *deer, cheer, steer*; oar: *board, roar, soar*; contrast *fork/work, cord/word, car/war, farm/warm, deer/dear*',
    "marks": 'none: the red bar, as under *or* and *ar*',
    "kernel_md": 'none',
    "carney": 'pages not yet checked',
    "words": ['work', 'word', 'world', 'worth', 'worm', 'war', 'warm', 'deer', 'cheer', 'steer', 'board', 'roar', 'soar'],
    "contrast_md": '*fork/work, cord/word, car/war, farm/warm, deer/dear*',
    "ufli": {'lessons': [], 'note': 'Not yet lined up with a UFLI lesson.'},
    "spelling": {
        'principle': 'After <b>w</b>, <b>or</b> spells the sound of <i>her</i> and <b>ar</b> spells the sound of <i>for</i>: <b>work</b>, <b>warm</b>. <b>eer</b> and <b>oar</b> are two more r-controlled units: <b>deer</b>, <b>board</b>.',
        'words': [('work', '', 'We work hard.'), ('word', '', 'Spell the word.'), ('world', '', 'The world is round.'), ('warm', '', 'The soup is warm.'), ('war', '', 'The war ended.'), ('deer', '', 'A deer ran by.'), ('cheer', '', 'We cheer for the team.'), ('board', '', 'Write on the board.')],
        'contrast': ('After w the sound changes, and the spelling stays.', [('fork', 'fork', ''), ('work', 'work', ''), ('farm', 'farm', ''), ('warm', 'warm', '')]),
        'build': ['w + or + k', 'w + or + d', 'w + ar + m', 'd + eer', 'ch + eer', 'b + oar + d'],
        'use': [('We', 'work or walk', 'hard.'), ('The soup is', 'warm or worm', '.'), ('A', 'deer or dear', 'ran by.'), ('Write on the', 'board or bored', '.')],
        'check': [('w + or + th', 'worth'), ('st + eer', 'steer'), ('r + oar', 'roar'), ('w + or + n', 'worn')],
        'notes': ['The a of <i>was</i> and <i>want</i> also changes its sound after w (steps 17 and 21).', 'The check ends with <i>worn</i>, where or keeps its own sound after w.'],
        'more_links': [('Step 26', 'steps/26.html', 'more r-controlled units')],
    },
    "spelling_check": {
        'feature': 'Is the sound of <i>her</i> spelled or after w, and the sound of <i>for</i> spelled ar?',
        'look': 'or and ar after w',
        'taught': ['work', 'warm', 'deer'],
        'transfer': [('worse', 'This is worse.', 'or after w'), ('ward', 'The hospital ward.', 'ar after w'), ('peer', 'Peer into the box.', 'eer'), ('soar', 'Eagles soar.', 'oar')],
        'limit': [('wore', 'She wore a hat.', 'ore keeps its sound after w')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [],
    },
}
