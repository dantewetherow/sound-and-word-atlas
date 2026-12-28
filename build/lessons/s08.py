"""Step 8: The e that keeps v off the end.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'The *e* that keeps *v* off the end',
    "band": 'Units',
    "words_md": '*have, has, had, give, live*',
    "marks": 'cone of silence',
    "kernel_md": '*have*',
    "carney": 'The *e* after *v* in *have* and *love*, p. 13; *ve* as the doubled *v*, p. 121; no final *v* (*nerve*, *serve*), p. 189; a final *v* only in short forms and slang (*gov*, *rev*), p. 231',
    "parts": ['-ive'],
    "parts_why": 'The e keeps v off the end and sends no vault, as *give*.',
    "words": ['have', 'has', 'had', 'give', 'live'],
    "contrast_md": '',
    "more": {'pairs': [['give', 'live']], 'words': ['solve', 'twelve', 'valve']},
    "ufli": {'lessons': [62], 'note': 'The nearest UFLI lesson is 62, where silent-e words that break the pattern come up.'},
    "spelling": {
        'principle': 'English words don&rsquo;t end in v. A silent <b>e</b> comes after it: <b>have</b>, <b>give</b>, <b>live</b>. The vowel stays short.',
        'words': [('have', '', 'I have a dog.'), ('give', '', 'Give me the ball.'), ('live', '', 'Where do you live?'), ('solve', '', 'Can you solve it?')],
        'contrast': ('The e is there for the v. <i>Had</i> ends in d and needs none; <i>have</i> ends in v and takes it.', [('had', 'had', ''), ('have', 'have', ''), ('did', 'did', ''), ('give', 'give', '')]),
        'build': ['hav, add e', 'giv, add e', 'liv, add e', 'solv, add e'],
        'use': [('We', 'have or had', 'two cats now.'), ('Please', 'give or live', 'it back.'), ('Where do you', 'live or give', '?'), ('Help me', 'solve or shelve', 'this.')],
        'check': [('sh + e + l + ve', 'shelve'), ('tw + e + l + ve', 'twelve'), ('r + e + v', 'rev')],
        'notes': ['The e in <i>have</i> and <i>give</i> is there for the v, not the vowel: the vowel stays short (Carney, p. 13). At step 9 the same e also sends a vault, in <i>gave</i> and <i>five</i>.', 'The check ends with <i>rev</i>: short forms and slang can end in v (<i>rev</i>, <i>gov</i>; Carney, p. 231).'],
        'build_h': 'Add the e',
        'more_links': [('Step 9', 'steps/09.html', 'the vault')],
    },
    "spelling_check": {
        'feature': 'Does a word that ends in a v sound end in ve?',
        'look': 've at the end',
        'taught': ['have', 'give', 'live'],
        'transfer': [('valve', 'Turn the valve.', ''), ('delve', 'Delve into the box.', '')],
        'limit': [('of', 'A cup of tea.', 'the v sound spelled f')],
        'control': [('one', 'I have one hat.'), ('they', 'They ran home.'), ('said', 'She said yes.')],
        'invented': [(None, 'relve', 've at the end', 'relv, rhymes with shelve'), (None, 'tive', 've at the end: not <i>tiv</i>', 'tiv, rhymes with give')],
    },
}
