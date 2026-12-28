"""Step 47: ough and augh.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'ough and augh',
    "band": 'One more unit',
    "words_md": 'the vowel of saw: *thought, bought, brought, fought, caught, taught, daughter*; long o: *though, dough*; the vowel of moon: *through*; two syllables: *thorough*; contrast *though/through/thought, through/thorough, bought/brought, taught/caught*',
    "marks": 'none: *ough* and *augh* are each one vowel unit, with one sound circle',
    "kernel_md": 'none',
    "carney": '*ough* as one unit in *fought*, p. 68; *bought, brought, fought, thought* and *caught, daughter, taught*, p. 184',
    "words": ['thought', 'bought', 'brought', 'fought', 'caught', 'taught', 'daughter', 'though', 'dough', 'through', 'thorough'],
    "contrast_md": '*though/through/thought, through/thorough, bought/brought, taught/caught*',
    "ufli": {'lessons': [116]},
    "spelling": {
        'principle': 'The letters <b>ough</b> and <b>augh</b> are each one unit. The unit spells one vowel sound, and the word tells you which: <b>thought</b>, <b>though</b>, <b>through</b>.',
        'words': [('thought', '', 'I thought about it.'), ('bought', '', 'We bought some bread.'), ('brought', '', 'She brought her lunch.'), ('fought', '', 'The cats fought over a toy.'), ('caught', '', 'He caught the ball.'), ('taught', '', 'My aunt taught me to swim.'), ('daughter', '', 'Her daughter is six.'), ('though', '', 'It was fun, though it rained.'), ('through', '', 'Walk through the gate.'), ('thorough', '', 'Do a thorough job.')],
        'contrast': ('One letter more each time, and a new sound each time.', [('though', 'though', ''), ('through', 'through', ''), ('thought', 'thought', ''), ('thorough', 'thorough', '')]),
        'build': ['th + ough', 'th + ough + t', 'th + r + ough', 'b + ough + t', 'c + augh + t', 't + augh + t'],
        'use': [('I', 'thought or though', 'it was Friday.'), ('We walked', 'through or thorough', 'the park.'), ('She', 'bought or brought', 'a gift at the store.'), ('He', 'caught or taught', 'a cold.')],
        'check': [('ough + t', 'ought'), ('s + ough + t', 'sought'), ('d + ough', 'dough'), ('t + ough', 'tough')],
        'notes': ['Carney treats <i>ough</i> as one unit in <i>fought</i> (p. 68). He lists <i>bought</i>, <i>brought</i>, <i>fought</i> and <i>thought</i> with <i>caught</i>, <i>daughter</i> and <i>taught</i> (p. 184).', 'A sentence to read and to write, from Dante Wetherow: <i>I thought it through, and though it was tough, I was thorough.</i>', 'The check ends with <i>tough</i>: there the unit is <i>ou</i>, and <i>gh</i> spells /f/, as at <a href="../steps/25.html">step 25</a>.'],
        'build_h': 'Build it from its units',
        'more_links': [('Step 25', 'steps/25.html', 'gh for /f/: laugh, rough, tough')],
    },
    "spelling_check": {
        'feature': 'Are ough and augh written whole, as one unit, in each word?',
        'look': 'the unit whole',
        'taught': ['thought', 'caught', 'through'],
        'transfer': [('thoughtful', 'That was a thoughtful gift.', 'ough'), ('naughty', 'The puppy was naughty.', 'augh'), ('although', 'I went, although it was late.', 'ough'), ('doughnut', 'She ate a doughnut.', 'ough')],
        'limit': [('cough', 'I have a cough.', 'ou, then gh for /f/')],
        'control': [('lemon', 'He cut a lemon.'), ('seven', 'I have seven cards.'), ('river', 'The river is cold.')],
        'invented': [],
    },
    "families": [('ked', 'cede, ceed, cess'), ('krei', 'cret, cern'), ('rep', 'rap, rapt, rept'), ('repc', 'reptile')],
}
