"""Step 0, part 2: The vowels.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'The vowels',
    "href": 'vowels.html',
    "contrast_md": '*short/long*',
    "scope": 'a, e, i, o, u and y, short against long',
    "marks": 'short, long',
    "path": {    # the lesson path: a guide for the teacher and the stones, each a learner line and a script (Show, Together, On their own)
        "label": 'The lesson, stone by stone',
        "guide_tools": 'chart',       # the page section shown under the Guide tab
        "guide": """<h3>Step 0, part 2: the vowels, in three stones</h3>
<p>This path is for a teacher whose learner knows some letters and has not yet worked with the sounds inside a word. It has three stones: count the sounds in a word, hear a short vowel against a long one, and check. Under the script of the first stone there are two demonstrations: an open sound against a closed one, and the sounds in a whole line of print. Every stone runs the same way: you show first, then the learners work with you, then they work on their own. The work is by ear, so a learner does not need to read the words on the screen.</p>
<p>The chart below is for you and is not shown to learners. It has every vowel sound once, on a key word, with the step where its spelling arrives. English has more vowel sounds than vowel letters, so the letters work in teams and with <i>r</i>, and those spellings come step by step. None of them needs teaching before its step.</p>""",
        "research": """<p>Short against long is the one contrast taught here, because Step 1 starts from it. That choice, the stones and the bar for moving on are ours. The drawings in the two demonstrations under the first stone come from our presentation <a href="sessions/sounds-symbols-and-sentences.html">Sounds, Symbols and Sentences</a>. Sound circles go back to the Soviet psychologist Daniil Elkonin, who had learners push a counter into a box for each sound before they learned letters; that is as the presentation states it, and we have not read a source for it. We have not reviewed the research for this part, and no study has tested it.</p>""",    # shown closed, under the guide
        "stones": [
            {"key": 'sounds',
             "tab": '1 Sounds in a word',
             "title": 'Sounds in a word',
             "line": 'Say the word slowly. Count its sounds.',
             "show": 'Say <i>it</i> slowly and hold up a finger for each sound. Point to the circle under each letter as you say its sound again. A circle stands for one sound.',
             "together": 'Say <i>at</i> and <i>on</i> with the learners, a finger for each sound. Then say <i>cat</i> and ask how many circles it needs before you point to them.',
             "alone": 'Say a short word of two or three sounds that is not on the screen. Each learner says it slowly and holds up a finger for each sound.',
             "tools": 'circles',
             "demos": [    # stones until 1 January 2027; now under this stone's script, in Details only
                 {"title": 'Open and closed',
                 "show": 'Press Next under the drawing, one press at a time. Say the sound of <i>a</i> with your mouth open, then the sound of <i>b</i> with your lips closed, and point to the circle under each letter: high for the open sound and low for the closed one. Say that the open sounds are the vowels, and that their letters and circles are red.',
                 "together": 'Press on to <i>a banana</i>. Say it slowly with the learners, one sound at a time, with a hand going up for each open sound and down for each closed one. On the last press a line runs through the circles: follow it with the hand.',
                 "alone": 'Say <i>mama</i>, which is not on the screen. Each learner says it slowly and shows open or closed with a hand for each sound.',
                 "tool": 'banana'},
                 {"title": 'Sounds in a line',
                 "show": 'Press Next under the line, one press at a time. First the letters stand alone. Then a circle comes up for each sound: say the line slowly and touch each circle. The next presses bring the bars that join letters spelling one sound, then the colours, then a swoop under each beat.',
                 "together": 'Press Start again and say the line with the learners, a finger for each circle. Ask which letters share a circle, and which letter has none.',
                 "alone": 'Each learner takes one word of the line, such as <i>read</i>, says its sounds slowly, and tells you how many sounds and how many letters it has.',
                 "tool": 'line'}]},
            {"key": 'pairs',
             "tab": '2 Short and long',
             "title": 'Short and long',
             "line": 'Hear the short word. Then hear the long word.',
             "show": 'Press <i>a</i>. Read <i>mad</i>, then <i>made</i>. Say the short sound by itself, then the long one, and say that the long sound is the name of the letter. Point to the cup over the short vowel and the bar over the long one.',
             "together": 'Press each letter in turn and read its two words. The learners say each word after you, and then say which one has the long sound.',
             "alone": 'Say one word of a pair without pointing. Each learner says <i>short</i> or <i>long</i>. Mix the letters and the order.',
             "tools": 'pairs'},
            {"key": 'check',
             "tab": '3 Check',
             "title": 'Check',
             "line": 'Hear a word. Say short or long.',
             "show": 'Say <i>cub</i> and <i>cube</i>, and say which is short and which is long.',
             "together": 'Say three more words from the pairs with the learners answering together.',
             "alone": 'Say ten words from the pairs to one learner at a time, in a mixed order, with nothing on the screen. A learner who tells short from long on all ten is ready for Step 1. That bar is ours.',
             "extra": '<p class="lp-next-links t-only"><a class="btn" href="contrasts.html">Next: Step 0, part 3, consonant contrasts</a><a class="btn" href="steps/01.html">Step 1</a></p>',
             "tools": ''},
        ],
    },
}
