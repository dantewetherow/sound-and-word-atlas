"""Step 26: More r-controlled units.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'More r-controlled units',
    "band": 'More units',
    "words_md": '*hair, hear, our, your, their, more, before, care, there, where*; contrast *were/there, are/care*',
    "marks": 'none: the red bar runs under three letters in *hair*. *Our* splits into the *ou* of *out* and an *r*.',
    "kernel_md": '*are, were*, beside *care* and *there*',
    "carney": '*or*, p. 181; *ear*, p. 190; *air*, and the *ere* of *there* and *where*, pp. 192–194; *ure*, p. 194',
    "words": ['hair', 'hear', 'our', 'your', 'their', 'more', 'before', 'care', 'there', 'where'],
    "contrast_md": '*were/there, are/care*',
    "more": {'pairs': [['stair', 'stare'], ['hair', 'hare'], ['fair', 'fare'], ['pair', 'pear'], ['hear', 'here'], ['flour', 'flower'], ['hour', 'our'], ['hear', 'hair']], 'words': ['air', 'chair', 'pair', 'ear', 'near', 'dear', 'fear', 'year', 'clear', 'sour', 'store', 'shore', 'score', 'wore', 'share', 'square', 'rare', 'stare', 'fair', 'four', 'flour']},
    "ufli": {'lessons': [78, 82, 112, 113]},
    "spelling": {
        'principle': 'More vowels change before <b>r</b>: <b>air</b>, <b>ear</b>, <b>ore</b>, <b>are</b>, <b>ere</b>. The vowel letters and the r work as one unit.',
        'words': [('hair', '', 'Brush your hair.'), ('hear', '', 'I can hear you.'), ('more', '', 'Can I have more?'), ('before', '', 'Wash before lunch.'), ('care', '', 'Take care.'), ('there', '', 'Put it there.'), ('where', '', 'Where is my hat?'), ('your', '', 'Is this your coat?')],
        'contrast': ('The same letters, different sounds.', [('were', 'were', ''), ('there', 'there', ''), ('are', 'are', ''), ('care', 'care', '')]),
        'build': ['h + air', 'h + ear', 'm + ore', 'c + are', 'th + ere', 'wh + ere'],
        'use': [('I can', 'hear or here', 'a bird.'), ('Put it over', 'there or their', '.'), ('I want', 'more or mare', '.'), ('Is that', 'your or you', 'dog?')],
        'check': [('ch + air', 'chair'), ('st + ore', 'store'), ('n + ear', 'near'), ('b + ear', 'bear')],
        'notes': ['<i>Here</i> goes with <i>there</i> and <i>where</i>, the place words. <i>Hear</i> has <i>ear</i> in it: a reminder, not a reason, since the two words aren&rsquo;t related.', 'The check ends with <i>bear</i>, where ear spells the sound of <i>air</i>.'],
    },
    "spelling_check": {
        'feature': 'Is each r-controlled unit spelled to fit its word: air, ear, ore, are, ere?',
        'look': 'the unit',
        'taught': ['hair', 'more', 'where'],
        'transfer': [('fair', 'That&rsquo;s not fair.', 'air'), ('shore', 'Walk on the shore.', 'ore'), ('dear', 'Dear Gran.', 'ear'), ('share', 'Share your toys.', 'are')],
        'limit': [('heart', 'My heart beats fast.', 'ear spells the sound of ar here')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('enough', 'I have enough.')],
        'invented': [(None, 'plore', 'ore at the end', 'plore, rhymes with more')],
    },
}
