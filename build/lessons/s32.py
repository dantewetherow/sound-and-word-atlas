"""Step 32: Consonant + le.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Consonant + le',
    "band": 'Longer words',
    "words_md": '*table, bugle, title, little, apple, middle*; contrast *bugle/bubble, table/cable*',
    "marks": 'none: a red bond bar and one red circle under *le*',
    "kernel_md": 'none',
    "carney": '*le* is a vowel and a consonant with the letters switched, p. 129; a short vowel before *le* doubles (*bubble*, *bottle*; rule #D9), p. 124; *le* beside *al*, *el*, *il* and *ol*, p. 433',
    "parts": ['-able', '-ible', 'ple'],
    "parts_why": 'Consonant + le, as *table*.',
    "words": ['table', 'bugle', 'title', 'little', 'apple', 'middle'],
    "contrast_md": '*bugle/bubble, table/cable*',
    "more": {'pairs': [['scribe', 'scribble'], ['table', 'cable', 'fable', 'stable'], ['candle', 'handle'], ['middle', 'riddle', 'fiddle'], ['bubble', 'rubble']], 'words': ['cable', 'stable', 'fable', 'able', 'staple', 'rifle', 'cradle', 'needle', 'beetle', 'puzzle', 'pebble', 'simple', 'candle', 'handle', 'purple', 'turtle', 'paddle', 'bottle', 'bubble', 'jungle', 'uncle', 'circle', 'noble', 'single', 'double', 'trouble', 'couple']},
    "ufli": {'lessons': [75]},
    "spelling": {
        'principle': 'A final <b>le</b> is a syllable of its own. A short vowel before it needs two consonants to block the vault (<b>apple</b>); a long one has one (<b>table</b>).',
        'words': [('table', '', 'Set the table.'), ('title', '', 'Read the title.'), ('bugle', '', 'He played the bugle.'), ('little', '', 'A little bird sang.'), ('apple', '', 'Eat an apple.'), ('middle', '', 'Stand in the middle.'), ('bubble', '', 'Blow a bubble.')],
        'contrast': ('One consonant before le: long. Two: short.', [('title', 'title', ''), ('little', 'little', ''), ('table', 'table', ''), ('apple', 'apple', '')]),
        'build': ['ta + ble', 'ap + ple', 'lit + tle', 'ti + tle', 'bub + ble', 'mid + dle'],
        'use': [('She ate an', 'apple or able', '.'), ('A', 'little or title', 'puppy.'), ('Pop the', 'bubble or bugle', '.'), ('Write the', 'title or little', 'at the top.')],
        'check': [('bot + tle', 'bottle'), ('noo + dle', 'noodle'), ('cra + dle', 'cradle'), ('han + dle', 'handle')],
        'notes': ['The le is a vowel and a consonant with the letters switched round (Carney, p. 129). It takes one red circle.', 'The check ends with <i>handle</i>: n and d already make two consonants, so nothing doubles.'],
        'build_h': 'Say it in syllables',
    },
    "spelling_check": {
        'feature': 'Is the last syllable spelled le, with a double consonant after a short vowel and one after a long?',
        'look': 'le, and the consonant before it',
        'taught': ['apple', 'table', 'little'],
        'transfer': [('puddle', 'Jump in the puddle.', 'dd before le'), ('cable', 'A long cable.', 'one b: long a'), ('giggle', 'Don&rsquo;t giggle.', 'gg before le'), ('stable', 'The horse is in the stable.', 'one b: long a')],
        'limit': [('pickle', 'A sour pickle.', 'ck before le, not kk')],
        'control': [('friend', 'My friend is here.'), ('said', 'She said yes.'), ('one', 'I have one hat.')],
        'invented': [(None, 'zibble', 'bb after short i', 'zibble, rhymes with nibble'), (None, 'tople', 'one p after long o', 'tople, said toe-pul')],
    },
}
