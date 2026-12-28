"""Step 24: Silent letters join their unit.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Silent letters join their unit',
    "band": 'More units',
    "words_md": '*know, knee, knife, write, wrong, lamb, climb, two*; contrast *knot/not, wrap/rap, sign/signal*',
    "marks": 'none new: the black bond bar, named at step 5, goes under a consonant unit with a silent letter. A silent letter that is said aloud in another form of its word stands alone in a cone instead. So it keeps its place in both: the *g* of *sign*, said in *signal*',
    "kernel_md": 'none',
    "carney": '*kn* and *mb* as units, p. 41; inert and empty letters, pp. 41–42; the *w* of *wring*, p. 44',
    "words": ['know', 'knee', 'knife', 'write', 'wrong', 'lamb', 'climb', 'two'],
    "contrast_md": '*knot/not, wrap/rap, sign/signal*',
    "more": {'pairs': [['not', 'knot'], ['no', 'know'], ['new', 'knew'], ['rap', 'wrap'], ['right', 'write'], ['night', 'knight'], ['ring', 'wring'], ['climb', 'climber']], 'words': ['knock', 'knit', 'knot', 'kneel', 'wrist', 'wrap', 'wreck', 'wrote', 'thumb', 'comb', 'crumb', 'limb', 'knew', 'sign']},
    "ufli": {'lessons': [98]},
    "spelling": {
        'principle': 'Some letters are silent and join their unit: <b>kn</b> in <b>knee</b>, <b>wr</b> in <b>write</b>, <b>mb</b> in <b>lamb</b>. A silent letter that is said in another form of the word stands in a cone: the g of <b>sign</b>.',
        'words': [('know', '', 'I know the way.'), ('knee', '', 'I hurt my knee.'), ('knife', '', 'Use a knife and fork.'), ('write', '', 'Write your name.'), ('wrong', '', 'That&rsquo;s the wrong way.'), ('lamb', '', 'A baby lamb.'), ('climb', '', 'Climb the hill.'), ('two', '', 'I have two pets.')],
        'contrast': ('The g of <i>sign</i> is said in <i>signal</i>, so it gets a cone, not a bond.', [('knot', 'knot', ''), ('not', 'not', ''), ('sign', 'sign', ''), ('signal', 'sign + al', '')]),
        'build': ['kn + ee', 'wr + i + te', 'l + a + mb', 'cl + i + mb', 'kn + o + t', 'wr + a + p'],
        'use': [('Please', 'write or right', 'your name.'), ('I', 'know or no', 'the answer.'), ('Tie a', 'knot or not', '.'), ('I have', 'two or too', 'sisters.')],
        'check': [('kn + ee + l', 'kneel'), ('wr + i + st', 'wrist'), ('th + u + mb', 'thumb'), ('si + gn', 'sign')],
        'notes': ['Carney calls silent letters inert or empty (pp. 41&ndash;42). A letter is inert if it is said in another form of the word (<i>sign</i>, <i>signal</i>), and empty if it never is (<i>knife</i>). The notation bonds the empty ones and cones the inert.', 'The check ends with <i>sign</i>: ask the learner in which word the g is said.'],
    },
    "spelling_check": {
        'feature': 'Are kn, wr and mb spelled with their silent letter, and the g of <i>sign</i> kept in its family?',
        'look': 'the silent letter',
        'taught': ['knife', 'write', 'climb'],
        'transfer': [('knock', 'Knock on the door.', 'kn'), ('wreck', 'The ship was a wreck.', 'wr'), ('comb', 'Comb your hair.', 'mb'), ('design', 'Design a hat.', 'the g of sign')],
        'limit': [('nail', 'Hit the nail.', 'no k: most /n/ is n'), ('ring', 'The phone will ring.', 'no w: most /r/ is r')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [],
    },
    "studies": [('studies/sign.html', 'Sign')],
    "families": [('sign', 'sign'), ('gno', 'know, cogn')],
}
