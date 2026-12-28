"""Step 14: The box blocks the vault.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'The box blocks the vault',
    "band": 'Morphemes',
    "words_md": '*spell/spelling, get/getting, **help/helped, **sun/sunny, happy*',
    "marks": 'block box and blocked vault, where two consonants stop a reach, doubled or already there (*spelling*, *getting**, helped*)',
    "kernel_md": '*getting*',
    "carney": 'Doubling marks a short vowel, p. 114; *ck*, *tch* and *dge* as the doubled spellings (rule #D3), p. 121; *tch* as the doubled *ch*, p. 226',
    "words": ['spell', 'spelling', 'get', 'getting', 'help', 'helped', 'sun', 'sunny', 'happy'],
    "contrast_md": '',
    "more": {'pairs': [['run', 'running'], ['sit', 'sitting'], ['stop', 'stopped'], ['fun', 'funny'], ['sun', 'sunny'], ['big', 'bigger'], ['hot', 'hotter'], ['mud', 'muddy'], ['win', 'winning'], ['swim', 'swimming'], ['hop', 'hopped'], ['diner', 'dinner'], ['super', 'supper'], ['later', 'latter']], 'words': ['swimming', 'shopping', 'digging', 'hugging', 'clapping', 'hopped', 'dropped', 'clapped', 'batted', 'bunny', 'puppy', 'running', 'sitting', 'stopped', 'funny', 'bigger', 'cutting', 'winning', 'hopping', 'planned', 'muddy']},
    "ufli": {'lessons': [42, 44, 69, 70, 71, 74, 107, 108], 'note': 'The box marks a pair stopping a reach, at the seam or inside a word. UFLI teaches the doubled spellings at 42, 44 and 69 to 71, and doubling at the seam at 107 and 108.'},
    "spelling": {
        'principle': 'Two consonants between vowels block the vault, so the first vowel stays short. A short word doubles its last consonant to build the block: <b>get</b>, <b>getting</b>.',
        'words': [('spelling', 'spell + ing', 'We have spelling today.'), ('getting', 'get + t + ing', 'It is getting late.'), ('helped', 'help + ed', 'She helped me.'), ('sunny', 'sun + n + y', 'It is a sunny day.'), ('happy', 'hap + p + y', 'I am happy.'), ('hopping', 'hop + p + ing', 'The frog is hopping.'), ('running', 'run + n + ing', 'Stop running.'), ('sitting', 'sit + t + ing', 'We are sitting on the mat.')],
        'contrast': ('One consonant lets the vault through; two block it.', [('hoping', 'hop(e) + ing', ''), ('hopping', 'hop + p + ing', '')]),
        'build': ['get + ing', 'sun + y', 'hop + ing', 'run + ing', 'help + ed', 'spell + ing'],
        'use': [('We are', 'sit', 'on the mat.'), ('Look at the frog', 'hop', '.'), ('It is a', 'sun', 'day.'), ('She', 'help', 'me yesterday.')],
        'check': [('swim + ing', 'swimming'), ('fun + y', 'funny'), ('jump + ing', 'jumping'), ('fix + ing', 'fixing')],
        'notes': ['<i>Help</i> and <i>spell</i> already end in two consonants, so nothing doubles: the block is there already.', 'The check ends with <i>fixing</i>: x never doubles, because it already spells two sounds.'],
        'more_links': [('Step 15', 'steps/15.html', 'the e drops')],
    },
    "spelling_check": {
        'feature': 'Does a short word with one short vowel and one final consonant double it before a vowel suffix?',
        'look': 'the doubled consonant',
        'taught': ['getting', 'sunny', 'hopping'],
        'transfer': [('shopping', 'We went shopping.', 'pp'), ('batted', 'She batted the ball.', 'tt'), ('muddy', 'My boots are muddy.', 'dd'), ('bigger', 'My dog is bigger.', 'gg')],
        'limit': [('helper', 'She is a good helper.', 'no double: lp already blocks'), ('snowy', 'A snowy day.', 'w never doubles')],
        'control': [('one', 'I have one hat.'), ('they', 'They ran home.'), ('could', 'I could see it.')],
        'invented': [('zop + ing', 'zopping', 'pp', None), ('blim + y', 'blimmy', 'mm', None)],
    },
}
