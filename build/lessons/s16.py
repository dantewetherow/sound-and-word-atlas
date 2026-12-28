"""Step 16: Long before two consonants.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Long before two consonants',
    "band": 'Single vowels',
    "words_md": '*old, cold, both, most, only, find, kind, child, wild*; contrast *most/cost, mind/mint*',
    "marks": 'none: the long mark with no vault',
    "kernel_md": 'none',
    "carney": 'Long vowels before *nd*, *ld* and *lt* (*find*, *cold*, *bolt*), p. 129; *old*, *olt* and *oll* words, p. 175; *find*, *kind*, *child* and *wild* (rules I.11 and I.12), pp. 332–333',
    "words": ['old', 'cold', 'both', 'most', 'only', 'find', 'kind', 'child', 'wild'],
    "contrast_md": '*most/cost, mind/mint*',
    "more": {'pairs': [['find', 'fin'], ['child', 'chill'], ['kind', 'kid'], ['wild', 'will'], ['cold', 'cod'], ['host', 'lost'], ['bold', 'bond'], ['roll', 'doll'], ['hold', 'held']], 'words': ['bold', 'fold', 'gold', 'told', 'scold', 'sold', 'colt', 'bolt', 'host', 'post', 'mild', 'mind', 'blind', 'grind', 'behind', 'hold']},
    "ufli": {'lessons': [72]},
    "spelling": {
        'principle': 'Before <b>ld</b>, <b>nd</b> and a few other pairs, i and o often spell their names though nothing sends a vault: <b>find</b>, <b>old</b>.',
        'words': [('old', '', 'My dog is old.'), ('cold', '', 'It is cold outside.'), ('both', '', 'Both of us came.'), ('most', '', 'Most cats like milk.'), ('find', '', 'I can&rsquo;t find my shoe.'), ('kind', '', 'Be kind.'), ('child', '', 'The child is happy.'), ('wild', '', 'A wild horse ran.')],
        'contrast': ('The same shape, a different sound: i is long before nd, short before nt.', [('mind', 'mind', ''), ('mint', 'mint', ''), ('most', 'most', ''), ('cost', 'cost', '')]),
        'build': ['f + i + nd', 'c + o + ld', 'ch + i + ld', 'm + o + st', 'w + i + ld', 'b + o + th'],
        'use': [('Be', 'kind or kid', 'to others.'), ('Wear a coat, it&rsquo;s', 'cold or cot', '.'), ('Can you', 'find or fin', 'it?'), ('', 'Most or Must', 'of the cake is gone.')],
        'check': [('be + hind', 'behind'), ('g + o + ld', 'gold'), ('p + o + st', 'post'), ('w + i + nd', 'wind')],
        'notes': ['Carney lists these as long before nd, ld and lt (p. 129; rules I.11 and I.12, pp. 332&ndash;333). It is a tendency, not a rule: <i>cost</i> and <i>mint</i> are short.', 'The check ends with <i>wind</i>, which is long in <i>wind the clock</i> and short in <i>the wind blows</i>.'],
    },
    "spelling_check": {
        'feature': 'Do i and o spell their names before nd, ld and st in these words, with no e?',
        'look': 'long i or o, and no e',
        'taught': ['find', 'cold', 'most'],
        'transfer': [('blind', 'The mouse is blind.', ''), ('mild', 'A mild day.', ''), ('host', 'Who is the host?', ''), ('fold', 'Fold the paper.', '')],
        'limit': [('cost', 'How much does it cost?', 'short o before st')],
        'control': [('friend', 'My friend is here.'), ('said', 'She said yes.'), ('one', 'I have one hat.')],
        'invented': [(None, 'zind', 'long i before nd, no e', 'zind, rhymes with kind'), (None, 'plold', 'long o before ld, no e', 'plold, rhymes with cold')],
    },
}
