"""Step 7: One analog, three words.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'One analog, three words',
    "band": 'Units',
    "words_md": '*would* → *could, should*',
    "marks": 'red bond bar',
    "kernel_md": '*would, could, should*',
    "carney": '*ou* for the vowel of *book* in *could*, *should* and *would*, p. 146; their empty *l*, p. 249; rule O.22, p. 346',
    "words": ['would', 'could', 'should'],
    "contrast_md": '',
    "more": {'pairs': [['would', 'could', 'should']], 'words': []},
    "ufli": {'lessons': [], 'note': 'No UFLI lesson teaches oul. The path reads would, could and should from a single analog.'},
    "spelling": {
        'principle': 'Learn one, spell three. <b>would</b>, <b>could</b> and <b>should</b> share <b>ould</b>: the ou spells the vowel of <i>book</i> and the l is silent.',
        'words': [('would', '', 'Would you like a snack?'), ('could', '', 'I could see the moon.'), ('should', '', 'You should rest.')],
        'contrast': ('The analog is the spelling, not the sound: <i>wood</i> sounds like <i>would</i> and is spelled another way.', [('would', 'would', ''), ('wood', 'wood', '')]),
        'build': ['w + ould', 'c + ould', 'sh + ould', 'would + n&rsquo;t', 'could + n&rsquo;t', 'should + n&rsquo;t'],
        'use': [('', 'Would or Wood', 'you help me?'), ('I', 'could or cold', 'not find it.'), ('We', 'should or shoulder', 'go now.'), ('The fire needs more', 'wood or would', '.')],
        'check': [('would + n&rsquo;t', 'wouldn&rsquo;t'), ('could + n&rsquo;t', 'couldn&rsquo;t'), ('should + n&rsquo;t', 'shouldn&rsquo;t'), ('sh + oulder', 'shoulder')],
        'notes': ['Three words, one spelling to learn. The l in ould is empty: it has no sound (Carney, p. 249), and nothing in the family brings it back, so it stays in the unit.', 'The check ends with <i>shoulder</i>, where ould spells its letters&rsquo; own sounds: the analog stops there.'],
        'build_h': 'Build it',
        'more_links': [('Step 34', 'steps/34.html', 'two words join: <i>wouldn&rsquo;t</i>')],
    },
    "spelling_check": {
        'feature': 'Is ould spelled the same in all three words, with its silent l?',
        'look': 'ould',
        'taught': ['would', 'could', 'should'],
        'transfer': [('should&rsquo;ve', 'You should&rsquo;ve seen it.', 'should + &rsquo;ve'), ('could&rsquo;ve', 'I could&rsquo;ve won.', 'could + &rsquo;ve'), ('would&rsquo;ve', 'It would&rsquo;ve been fun.', 'would + &rsquo;ve')],
        'limit': [('wood', 'Chop the wood.', 'the same sound, spelled oo'), ('mould', 'Mould grew on the bread.', 'ould spells /old/ here')],
        'control': [('you', 'I can see you.'), ('of', 'A cup of tea.'), ('they', 'They ran home.')],
        'invented': [(None, 'tould', 'ould, as in would', 'tood, rhymes with would')],
    },
}
