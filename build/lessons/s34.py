"""Step 34: Two words join and letters drop.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Two words join and letters drop',
    "band": 'Families',
    "words_md": '*I’m, it’s, isn’t, don’t, can’t, won’t, we’re*',
    "marks": 'red apostrophe for the letters left out',
    "kernel_md": '*I’m, isn’t, don’t, can’t, won’t*',
    "carney": 'The apostrophe, p. 50',
    "words": ['I’m', 'it’s', 'isn’t', 'don’t', 'can’t', 'won’t', 'we’re'],
    "contrast_md": '',
    "more": {'pairs': [['its', 'it’s'], ['were', 'we’re'], ['well', 'we’ll'], ['shell', 'she’ll'], ['your', 'you’re'], ['there', 'they’re']], 'words': ['he’s', 'she’s', 'that’s', 'what’s', 'aren’t', 'didn’t', 'hasn’t', 'haven’t', 'wasn’t', 'couldn’t', 'shouldn’t', 'wouldn’t', 'I’ll', 'I’ve', 'we’ve', 'you’re', 'they’re', 'let’s']},
    "ufli": {'lessons': [], 'note': 'No UFLI lesson teaches contractions.'},
    "spelling": {
        'principle': 'Two words can join into one, with an apostrophe where letters are left out: <b>I + am</b> is <b>I&rsquo;m</b>, <b>do + not</b> is <b>don&rsquo;t</b>.',
        'words': [('I&rsquo;m', 'I + am', 'I&rsquo;m here.'), ('it&rsquo;s', 'it + is', 'It&rsquo;s late.'), ('isn&rsquo;t', 'is + not', 'It isn&rsquo;t fair.'), ('don&rsquo;t', 'do + not', 'Don&rsquo;t run.'), ('can&rsquo;t', 'can + not', 'I can&rsquo;t see.'), ('we&rsquo;re', 'we + are', 'We&rsquo;re ready.')],
        'contrast': ('<i>It&rsquo;s</i> is <i>it is</i>; <i>its</i> means belonging to it.', [('it&rsquo;s', 'it + is', ''), ('its', 'its', '')]),
        'build': ['I + am', 'it + is', 'do + not', 'is + not', 'we + are', 'can + not'],
        'use': [('', 'it is', 'raining.'), ('I', 'do not', 'know.'), ('She', 'is not', 'home.'), ('', 'we are', 'late!')],
        'check': [('you + are', 'you&rsquo;re'), ('did + not', 'didn&rsquo;t'), ('he + is', 'he&rsquo;s'), ('will + not', 'won&rsquo;t')],
        'notes': ['The apostrophe stands where letters were left out: one mark, wherever the gap is (Carney, p. 50).', 'The apostrophe has a second job, belonging: <i>Sam&rsquo;s hat</i>, <i>the dog&rsquo;s bed</i>. No letters are left out there. <i>Its</i>, meaning belonging to it, takes none.', 'The check ends with <i>won&rsquo;t</i>, which changes its first word: <i>will</i> becomes <i>wo</i>. Learn it as a word.'],
        'build_h': 'Join them',
        'more_links': [('Step 7', 'steps/07.html', 'would, could, should')],
    },
    "spelling_check": {
        'feature': 'Is the apostrophe where the letters were left out?',
        'look': 'the apostrophe in the gap',
        'taught': ['don&rsquo;t', 'isn&rsquo;t', 'we&rsquo;re'],
        'transfer': [('they&rsquo;re', 'They&rsquo;re late.', 'they + are'), ('hasn&rsquo;t', 'He hasn&rsquo;t come.', 'has + not'), ('I&rsquo;ll', 'I&rsquo;ll help.', 'I + will'), ('wasn&rsquo;t', 'It wasn&rsquo;t me.', 'was + not')],
        'limit': [('its', 'The dog wagged its tail.', 'no apostrophe: belonging, not <i>it is</i>')],
        'control': [('friend', 'My friend is here.'), ('people', 'Many people came.'), ('answer', 'Say the answer.')],
        'invented': [],
    },
}
