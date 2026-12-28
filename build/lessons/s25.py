"""Step 25: More units with a silent letter.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'More units with a silent letter',
    "band": 'More units',
    "words_md": 'gu: *guess, guest, guide, guy, guard*; bu: *build, built, buy*; gh and gn: *ghost, gnaw, gnat*; sc: *scene, scent*; lf and lv: *half, halves, calf, calves*; gh for /f/: *laugh, enough, rough, tough*; a silent h, w or s: *hour, honest, answer, sword, whole, island*; contrast *guess/guest, guy/buy, build/built, half/halves, calf/calves, rough/tough, sent/scent/cent, seen/scene*',
    "marks": 'none: the black bond bar, as under *kn*',
    "kernel_md": 'none',
    "carney": '*bu* and *gu* as units in *buy* and *guy*, pp. 38 and 152; *ghost* and *tough*, p. 41; *sc* for /s/, as in *science*, p. 234; *half*, *calf*, *halve*, *calve*, p. 179',
    "words": ['guess', 'guest', 'guide', 'guy', 'guard', 'build', 'built', 'buy', 'ghost', 'gnaw', 'gnat', 'scene', 'scent', 'half', 'halves', 'calf', 'calves', 'laugh', 'enough', 'rough', 'tough', 'hour', 'honest', 'answer', 'sword', 'whole', 'island'],
    "contrast_md": '*guess/guest, guy/buy, build/built, half/halves, calf/calves, rough/tough, sent/scent/cent, seen/scene*',
    "more": {'pairs': [['guilt', 'built'], ['ghost', 'host'], ['calf', 'half'], ['guest', 'quest'], ['guard', 'card']], 'words': ['gnome', 'guilt', 'dialogue', 'catalogue']},
    "ufli": {'lessons': [118], 'note': "UFLI's lesson 118 has gn and gh. The path adds gu, bu, sc and the lf of half."},
    "spelling": {
        'principle': 'Some pairs of letters spell one sound, with one letter silent: <b>gu</b> in <b>guess</b>, <b>bu</b> in <b>build</b>, <b>gh</b> in <b>ghost</b>, <b>sc</b> in <b>scene</b>.',
        'words': [('guess', '', 'Guess the number.'), ('guest', '', 'A guest came for dinner.'), ('guide', '', 'The guide led the way.'), ('guard', '', 'A guard stood at the gate.'), ('build', '', 'Build a tower.'), ('buy', '', 'Buy some bread.'), ('ghost', '', 'The ghost was only a sheet.'), ('scene', '', 'The last scene was sad.'), ('half', '', 'Cut it in half.'), ('laugh', '', 'The joke made us laugh.')],
        'contrast': ('The u keeps the g of <i>guess</i> hard. Without it, the e would nudge the g soft, as in <i>gem</i>.', [('guess', 'guess', ''), ('gem', 'gem', '')]),
        'build': ['gu + e + ss', 'gu + e + st', 'gu + i + de', 'bu + i + ld', 'gh + o + st', 'sc + e + ne'],
        'use': [('Can you', 'guess or guest', 'the answer?'), ('We will', 'build or built', 'a fort.'), ('I will', 'buy or by', 'a ticket.'), ('Cut the apple in', 'half or have', '.')],
        'check': [('gu + i + lt', 'guilt'), ('bu + i + lt', 'built'), ('sc + e + nt', 'scent'), ('g + i + ft', 'gift')],
        'notes': ['Carney treats <i>gu</i> and <i>bu</i> as units in <i>guy</i> and <i>buy</i> (pp. 38 and 152). The u of <i>guest</i> keeps its g apart from the soft g of <i>gesture</i> (p. 46).', '<i>gh</i> spells /g/ at the start of <i>ghost</i> and /f/ at the end of <i>tough</i> (Carney, p. 41).', 'The check ends with <i>gift</i>, an old word whose g stays hard with no u.'],
        'more_links': [('Step 24', 'steps/24.html', 'silent letters join their unit'), ('Step 10', 'steps/10.html', 'the nice-nudge')],
    },
    "spelling_check": {
        'feature': 'Are gu, bu, gh and sc spelled with their silent letter?',
        'look': 'the silent letter',
        'taught': ['guess', 'build', 'ghost'],
        'transfer': [('guilty', 'He felt guilty.', 'gu'), ('guitar', 'She plays guitar.', 'gu'), ('builder', 'The builder fixed the roof.', 'bu'), ('science', 'We like science.', 'sc')],
        'limit': [('get', 'Get your coat.', 'no u: an old word with a hard g')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [],
    },
    "families": [('skei', 'sci')],
}
