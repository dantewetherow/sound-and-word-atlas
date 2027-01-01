"""Step 5: Two letters, one sound.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Two letters, one sound',
    "band": 'Units',
    "words_md": '*the, she, this, that, with, much, such, which, quit, fox*; contrast *she/shed*',
    "marks": 'green bond bar under *th*, *sh* and *ch*; black bond bar under *wh*, a consonant unit',
    "kernel_md": 'none',
    "carney": '*h* as a helper (auxiliary) letter in *ch*, *sh* and *ph*, p. 39; *ch*, p. 226; *th*, p. 232; *sh*, p. 240; *wh*, p. 253',
    "parts": ['-th', '-ish', '-ship'],
    "parts_why": 'Two letters, one sound, as *with*. The *sh* of this step is in two suffixes: *-ish* and *-ship*.',
    "words": ['the', 'she', 'this', 'that', 'with', 'much', 'such', 'which', 'quit', 'fox'],    # quit, fox added 1 January 2027: the course is taught alone, so a taught word brings in each consonant (Dante: 'fill the missing consonants and spread them over steps 4 to 6')
    "contrast_md": '*she/shed*',
    "more": {'pairs': [['hut', 'shut'], ['hot', 'shot'], ['cop', 'chop'], ['cap', 'chap'], ['hip', 'chip'], ['pat', 'path'], ['wit', 'with'], ['tan', 'than'], ['sip', 'ship'], ['hop', 'shop'], ['cat', 'chat'], ['tin', 'thin'], ['bat', 'bath'], ['mat', 'math'], ['hip', 'whip'], ['hen', 'when'], ['mat', 'math', 'mash'], ['chip', 'ship', 'whip'], ['chop', 'shop']], 'words': ['fish', 'dish', 'wish', 'shed', 'shot', 'chin', 'chip', 'chop', 'rich', 'lunch', 'bench', 'thud', 'ship', 'shop', 'shut', 'rush', 'cash', 'math', 'path', 'bath', 'thin', 'chat', 'inch']},
    "ufli": {'lessons': [45, 46, 47, 48, 49, 50, 53]},
    "spelling": {
        'principle': 'Some sounds are spelled with two letters: <b>th</b>, <b>sh</b>, <b>ch</b>, <b>wh</b>. The two letters make one sound, under one circle.',
        'words': [('the', '', 'The sun is hot.'), ('she', '', 'She can read.'), ('this', '', 'This is my book.'), ('that', '', 'That dog is big.'), ('with', '', 'Come with me.'), ('much', '', 'Thank you so much.'), ('such', '', 'It was such fun.'), ('which', '', 'Which one is yours?')],
        'contrast': ('<i>She</i> is open and long. Add a d and it closes: <i>shed</i>.', [('she', 'she', ''), ('shed', 'shed', '')]),
        'build': ['th + e', 'sh + e', 'th + i + s', 'w + i + th', 'm + u + ch', 'wh + i + ch'],
        'use': [('Can I come', 'with or which', 'you?'), ('Thank you very', 'much or such', '!'), ('', 'She or The', 'is my sister.'), ('', 'Which or With', 'way is home?')],
        'check': [('sh + i + p', 'ship'), ('ch + i + n', 'chin'), ('th + i + n', 'thin'), ('mis + hap', 'mishap')],
        'notes': ['The h in th, sh and ch is a helper: it changes the letter before it instead of spelling its own sound (Carney, p. 39).', 'The th of <i>the</i>, <i>this</i> and <i>that</i> buzzes; the th of <i>thin</i> doesn&rsquo;t. The same spelling spells two sounds.', 'The check ends with <i>mishap</i>, where s and h meet across a seam and don&rsquo;t spell sh.'],
        'more_links': [('The hap family', 'roots/hap.html', 'why <i>mishap</i> has no sh')],
    },
    "spelling_check": {
        'feature': 'Is each two-letter sound spelled with both letters: th, sh, ch, wh?',
        'look': 'both letters of the pair',
        'taught': ['this', 'much', 'which'],
        'transfer': [('shop', 'We went to the shop.', 'sh'), ('chop', 'Chop the wood.', 'ch'), ('bath', 'Take a bath.', 'th'), ('whip', 'Whip the cream.', 'wh')],
        'limit': [('pothole', 'Drive round the pothole.', 't and h meet at a seam: no th')],
        'control': 'EARLY',
        'invented': [(None, 'shum', 'sh', 'shum, rhymes with gum'), (None, 'thip', 'th', 'thip, rhymes with ship')],
    },
    "tools": [('teams.html', 'Letter teams')],
}
