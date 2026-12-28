"""Step 3: Open vowels spell their names.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Open vowels spell their names',
    "band": 'Sounds and syllables',
    "words_md": '*he, me, we, be, my, by, so, no, go*; contrast *go/do, so/to*',
    "marks": 'none',
    "kernel_md": '*be, go, do*',
    "carney": 'Long vowels can end an open syllable, p. 134; *be* beside *bee*, p. 133; long e, p. 155; long i, p. 151; long o, p. 171',
    "parts": ['re-', 'de-', 'be-', 'e-'],
    "parts_why": 'Open, so the vowel spells its name, as *he* and *me*.',
    "words": ['he', 'me', 'we', 'be', 'my', 'by', 'so', 'no', 'go'],
    "contrast_md": '*go/do, so/to*',
    "more": {'pairs': [['me', 'my'], ['be', 'by'], ['he', 'hi'], ['so', 'no', 'go'], ['we', 'me', 'be']], 'words': ['fly', 'sky', 'dry', 'cry', 'try', 'spy', 'fry', 'sly', 'hi', 'pro']},
    "ufli": {'lessons': [16, 17, 23, 28, 66, 68, 73], 'note': 'An open vowel spells its name from step 3, and y arrives as a vowel. UFLI teaches y as a consonant at lesson 30, and as the vowel of my at 73.'},
    "spelling": {
        'principle': 'At the end of a short word the vowel is open and spells its name: <b>he</b>, <b>so</b>. At the end, <b>y</b> spells the name of i: <b>my</b>.',
        'words': [('he', '', 'He can swim.'), ('me', '', 'Look at me.'), ('we', '', 'We are here.'), ('my', '', 'My cat is black.'), ('by', '', 'Sit by me.'), ('so', '', 'I am so glad.'), ('no', '', 'No, thank you.'), ('go', '', 'Go to bed.')],
        'contrast': ('Some open vowels borrow another sound: the o of <i>do</i> and <i>to</i> doesn&rsquo;t spell its name.', [('go', 'go', ''), ('do', 'do', ''), ('so', 'so', ''), ('to', 'to', '')]),
        'build': ['h + e', 'm + y', 's + o', 'w + e', 'b + y', 'n + o'],
        'use': [('Can', 'he or me', 'come too?'), ('This is', 'my or by', 'hat.'), ('I said', 'no or so', '.'), ('Let&rsquo;s', 'go or so', '!')],
        'check': [('sh + e', 'she'), ('fl + y', 'fly'), ('b + e', 'be'), ('d + o', 'do')],
        'notes': ['<i>Be</i> and <i>bee</i> sound the same. <i>Be</i> is a small word, so two letters will do; <i>bee</i> is a content word and takes three (Carney, p. 133).', 'The check ends with <i>do</i>, an open o that borrows a sound. That waits for step 17.'],
        'more_links': [('Step 17', 'steps/17.html', 'a vowel that borrows a sound')],
    },
    "spelling_check": {
        'feature': 'Does an open vowel at the end of a short word spell its name, with y at the end for i&rsquo;s name?',
        'look': 'the vowel open at the end',
        'taught': ['he', 'my', 'go'],
        'transfer': [('shy', 'He is shy.', 'y for i&rsquo;s name'), ('dry', 'My socks are dry.', 'y for i&rsquo;s name'), ('cry', 'Don&rsquo;t cry.', 'y for i&rsquo;s name'), ('sky', 'The sky is blue.', 'y for i&rsquo;s name')],
        'limit': [('to', 'Go to bed.', 'an open o that borrows another sound')],
        'control': [('the', 'The sun is up.'), ('you', 'I can see you.'), ('was', 'It was fun.')],
        'invented': [(None, 'zo', 'open o at the end', 'zo, rhymes with go'), (None, 'bly', 'y for i&rsquo;s name', 'bly, rhymes with fly')],
    },
}
