"""Step 4: One consonant closes it.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'One consonant closes it',
    "band": 'Sounds and syllables',
    "words_md": '*be/bed, me/met, we/wet, go/got, no/not, hi/him/hit, yes, run, lid, jam*; contrast *so/sob, no/yes*',
    "marks": 'none',
    "kernel_md": '*got*',
    "carney": 'Short vowels, p. 134; each short vowel, pp. 135–150',
    "parts": ['sub-', 'dis-', 'mis-', 'con-', 'com-', 'hap', 'leg', 'mod', 'med'],
    "parts_why": 'One consonant closes it, as *bed* and *not*.',
    "words": ['be', 'bed', 'me', 'met', 'we', 'wet', 'go', 'got', 'no', 'not', 'hi', 'him', 'hit', 'yes', 'run', 'lid', 'jam'],    # run, lid, jam added 1 January 2027: the course is taught alone, so a taught word brings in each consonant (Dante: 'fill the missing consonants and spread them over steps 4 to 6')
    "contrast_md": '*so/sob, no/yes*',
    "more": {'pairs': [['me', 'met'], ['we', 'wet'], ['he', 'hem'], ['hi', 'hit'], ['go', 'got'], ['no', 'not'], ['pat', 'pet', 'pit', 'pot'], ['tap', 'tip', 'top'], ['ten', 'tin', 'tan'], ['no', 'nod'], ['he', 'hen'], ['be', 'bet'], ['me', 'men'], ['we', 'web'], ['bag', 'beg', 'big', 'bug'], ['pan', 'pen', 'pin'], ['hat', 'hit', 'hot', 'hut'], ['red', 'bed', 'fed', 'led', 'wed'], ['cat', 'hat', 'rat', 'vat', 'bat'], ['dog', 'log', 'fog', 'jog'], ['kid', 'lid', 'rid', 'did'], ['box', 'fox', 'fix', 'six'], ['zip', 'lip', 'dip', 'rip', 'hip'], ['cut', 'cup', 'cub'], ['jam', 'ham', 'ram'], ['van', 'can', 'man'], ['quit', 'quiz']], 'words': ['cat', 'dog', 'sun', 'pig', 'box', 'fox', 'jam', 'men', 'yes', 'red', 'cut', 'cup', 'ten', 'kid', 'dad', 'ran', 'sad', 'bet', 'net', 'fed', 'pet', 'kit', 'lid', 'hen', 'nod']},
    "ufli": {'lessons': [10, 13, 14, 18, 19, 22, 24, 25, 26, 27, 29, 30, 31, 32, 33, 34], 'note': 'The rest of the single consonants are in place by this step. UFLI spends lessons 1 to 41 on single letters and short vowels.'},
    "spelling": {
        'principle': 'Add one consonant to an open word and it closes: the vowel goes short. <b>be</b>, <b>bed</b>; <b>go</b>, <b>got</b>.',
        'words': [('bed', '', 'Go to bed.'), ('met', '', 'We met at the park.'), ('wet', '', 'My socks are wet.'), ('got', '', 'I got a new hat.'), ('not', '', 'It is not hot.'), ('him', '', 'Give it to him.'), ('hit', '', 'She hit the ball.')],
        'contrast': ('Open, then closed: the vowel spells its name, then goes short.', [('be', 'be', ''), ('bed', 'bed', ''), ('no', 'no', ''), ('not', 'not', '')]),
        'build': ['be, closed with d', 'we, closed with t', 'go, closed with t', 'no, closed with t', 'hi, closed with m', 'me, closed with t'],
        'use': [('Is your hair', 'wet or met', '?'), ('Time for', 'bed or be', '.'), ('I am', 'not or got', 'sleepy.'), ('Throw it to', 'him or hit', '.')],
        'check': [('so + b', 'sob'), ('he + n', 'hen'), ('pi + n', 'pin'), ('no + t + e', 'note')],
        'notes': ['Every word here is an open word with one consonant added. The vowel letter stays the same; only its sound changes.', 'The check ends with <i>note</i>: a vault from a silent e after the consonant marks the o long again. That is step 9.'],
        'build_h': 'Close it',
        'more_links': [('Step 9', 'steps/09.html', 'the vault')],
    },
    "spelling_check": {
        'feature': 'Does adding one consonant close the word, so the vowel goes short?',
        'look': 'short vowel, closed by one consonant',
        'taught': ['bed', 'not', 'him'],
        'transfer': [('ten', 'I have ten toes.', ''), ('hop', 'Hop on one foot.', ''), ('lip', 'My lip hurts.', ''), ('mud', 'Mud on my boots.', '')],
        'limit': [('old', 'My dog is old.', 'closed, and the o still spells its name')],
        'control': 'EARLY',
        'invented': [(None, 'vot', 'short o, closed by t', 'vot, rhymes with hot'), (None, 'meb', 'short e, closed by b', 'meb, rhymes with web')],
    },
}
