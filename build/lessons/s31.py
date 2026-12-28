"""Step 31: A vowel that drops out, and -age and -ain.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'A vowel that drops out, and -age and -ain',
    "band": 'Longer words',
    "words_md": 'the vowel drops out: *every, different, family, interest, camera, several, chocolate*; -age: *village, message, cabbage*; -ain: *certain, mountain, captain*; contrast *ever/every, differ/different, age/village, rain/certain*',
    "marks": 'none: each syllable is marked as it is said slowly. The schwa goes over the *a* of *-age* and the *ai* of *-ain*',
    "kernel_md": 'none',
    "carney": 'pages not yet checked',
    "words": ['every', 'different', 'family', 'interest', 'camera', 'several', 'chocolate', 'village', 'message', 'cabbage', 'certain', 'mountain', 'captain'],
    "contrast_md": '*ever/every, differ/different, age/village, rain/certain*',
    "ufli": {'lessons': [], 'note': 'Not yet lined up with a UFLI lesson.'},
    "spelling": {
        'principle': 'Said quickly, some words lose a vowel sound, but the letter stays: <b>every</b>, <b>different</b>, <b>family</b>. Say the word slowly to spell it.',
        'words': [('every', '', 'I read every day.'), ('different', '', 'We like different games.'), ('family', '', 'My family is big.'), ('interest', '', 'The book held my interest.'), ('camera', '', 'Smile for the camera.'), ('several', '', 'I have several pens.'), ('village', '', 'The village is small.'), ('certain', '', 'I am certain.')],
        'contrast': ('Said slowly, the vowel is there.', [('ever', 'ever', ''), ('every', 'every', ''), ('differ', 'differ', ''), ('different', 'different', '')]),
        'build': ['ev + er + y', 'diff + er + ent', 'fam + i + ly', 'in + ter + est', 'cam + er + a', 'sev + er + al'],
        'use': [('I read', 'every or ever', 'day.'), ('We like', 'different or differ', 'games.'), ('The', 'mountain or fountain', 'is high.'), ('I am', 'certain or curtain', '.')],
        'check': [('choc + o + late', 'chocolate'), ('mess + age', 'message'), ('moun + tain', 'mountain'), ('bus + i + ness', 'business')],
        'notes': ['Spell these by saying every syllable: <i>ev-er-y</i>, <i>dif-fer-ent</i>, <i>choc-o-late</i>. The marks show the slow form.', 'In <i>-age</i> and <i>-ain</i> at the end of a longer word the vowel is weak: <i>village</i>, <i>message</i>; <i>certain</i>, <i>mountain</i>.', 'The check ends with <i>business</i>: it is <i>busy</i> + <i>ness</i>, said in two syllables, and its u spells short i. Learn it as a word.'],
        'build_h': 'Say it slowly',
        'more_links': [('Step 30', 'steps/30.html', 'weak vowels in longer words')],
    },
    "spelling_check": {
        'feature': 'Is every vowel letter there, even one that isn&rsquo;t said, and are -age and -ain spelled whole?',
        'look': 'every vowel letter',
        'taught': ['every', 'different', 'village'],
        'transfer': [('general', 'A general idea.', 'gen + er + al'), ('memory', 'A good memory.', 'mem + or + y'), ('cabbage', 'Chop the cabbage.', '-age'), ('captain', 'The captain spoke.', '-ain')],
        'limit': [('garage', 'Park in the garage.', '-age said another way')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [],
    },
}
