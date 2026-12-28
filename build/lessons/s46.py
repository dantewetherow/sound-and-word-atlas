"""Step 46: Greek parts: ph, ch for /k/, ps and y.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Greek parts: ph, ch for /k/, ps and y',
    "band": 'Words built from parts',
    "words_md": 'ph: *photo, phone, graph, telephone, photograph, alphabet*; ch for /k/: *echo, anchor, chemistry, technology*; ps and eu: *psychology, eucalyptus*; two Greek parts: *biology, geology, microscope, telescope*; y inside a word: *myth, gym, type*; contrast *photograph/autograph/paragraph, biology/geology/ecology, microscope/telescope/periscope, telephone/telescope/telegraph*',
    "marks": 'none: the black bond bar under *ph*, *ps* and the *ch* of *echo*',
    "kernel_md": 'none',
    "carney": '*ph* in words from Greek, p. 228; *ch* for /k/, nearly all in words from Greek, pp. 219–220; *ps*, p. 237; *eu*, p. 201; *ch* for /k/ and *y* for a short i as signs of a Greek word, p. 102; words from Greek, pp. 96–101',
    "parts": ['graph', 'phone', 'morph', 'tele', 'photo', 'scope'],
    "parts_why": 'Parts that join to each other: tele + phone, photo + graph, tele + scope. *ph* is one unit.',
    "words": ['photo', 'phone', 'graph', 'telephone', 'photograph', 'alphabet', 'echo', 'anchor', 'chemistry', 'technology', 'psychology', 'eucalyptus', 'biology', 'geology', 'microscope', 'telescope', 'myth', 'gym', 'type'],
    "contrast_md": '*photograph/autograph/paragraph, biology/geology/ecology, microscope/telescope/periscope, telephone/telescope/telegraph*',
    "more": {'pairs': [['photo', 'photograph'], ['graph', 'graphic'], ['phone', 'telephone'], ['graph', 'paragraph'], ['graph', 'autograph'], ['echo', 'echoes']], 'words': ['graphic', 'paragraph', 'autograph', 'elephant', 'dolphin', 'trophy', 'ache', 'chronic', 'ecology', 'periscope', 'telegraph', 'homophone', 'homograph', 'sphere', 'nephew']},
    "ufli": {'lessons': [50, 118], 'note': 'UFLI teaches ph with the first digraphs and ch for /k/ at lesson 118. The path keeps both for step 46.'},
    "spelling": {
        'principle': 'Words from Greek spell /f/ with <b>ph</b>, and are built from Greek parts: <b>photo</b> (light), <b>phone</b> (sound), <b>graph</b> (writing) (Watkins 2011: <i>bh&amacr;-</i>1, <i>bh&amacr;-</i>2, <i>gerbh-</i>).',
        'words': [('photo', 'photo', 'Take a photo.'), ('phone', 'phone', 'Answer the phone.'), ('graph', 'graph', 'Read the graph.'), ('telephone', 'tele + phone', 'The telephone rang.'), ('photograph', 'photo + graph', 'A photograph of my dog.'), ('alphabet', 'alpha + bet', 'Sing the alphabet.'), ('photographer', 'photo + graph + er', 'The photographer smiled.')],
        'contrast': ('<i>ph</i> in <i>phone</i>, from Greek (Watkins 2011); <i>f</i> in <i>fun</i>.', [('phone', 'phone', ''), ('fun', 'fun', '')]),
        'build': ['tele + phone', 'photo + graph', 'photo + graph + er', 'auto + graph', 'para + graph', 'micro + phone'],
        'use': [('The', 'photo + graph + er', 'took our picture.'), ('Pick up the', 'tele + phone', '.'), ('Say the', 'alpha + bet', '.'), ('Draw a', 'graph', 'of the results.')],
        'check': [('graph + ic', 'graphic'), ('micro + phone', 'microphone'), ('para + graph', 'paragraph'), ('f + i + sh', 'fish')],
        'notes': ['<i>Alphabet</i> is named for the first two Greek letters, alpha and beta. Words from Greek keep ph for /f/ (Carney, p. 228).', 'The check ends with <i>fish</i>: an English word, so its /f/ is f.'],
        'build_h': 'Build it',
        'more_links': [('The *sem- family', 'roots/sem.html', 'homophone, homograph')],
    },
    "spelling_check": {
        'feature': 'Whether /f/ is spelled ph in words like photo and graph, and the parts kept whole',
        'look': 'ph, and the parts whole',
        'taught': ['telephone', 'photograph', 'alphabet'],
        'transfer': [('phonics', 'We learn phonics.', 'phon + ics'), ('phrase', 'Say the phrase.', 'ph'), ('dolphin', 'A dolphin swam.', 'ph'), ('sphere', 'A sphere is round.', 'ph')],
        'limit': [('laugh', 'Don&rsquo;t laugh.', 'gh for /f/ in an English word')],
        'control': [('lemon', 'He cut a lemon.'), ('seven', 'I have seven cards.'), ('river', 'The river is cold.')],
        'invented': [],
    },
}
