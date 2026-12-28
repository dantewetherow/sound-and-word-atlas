"""Step 0, part 3: Consonant contrasts.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'Consonant contrasts',
    "href": 'contrasts.html',
    "contrast_md": '*voiced/unvoiced, stop/flow*',
    "scope": 'the consonants in pairs: voiced or unvoiced, stop or flow',
    "marks": 'sound circle',
    "studies": [('studies/voice.html', 'Voiced and unvoiced')],
    "path": {    # the lesson path: a guide for the teacher and the stones, each a learner line and a script (Show, Together, On their own)
        "label": 'The lesson, stone by stone',
        "guide_tools": 'why',       # the page section shown under the Guide tab
        "guide": """<h3>Step 0, part 3: consonant contrasts, in four stones</h3>
<p>This path is for a teacher who wants learners to feel how consonants differ before they meet them in words. Three questions sort the consonants: is the voice on, does the air stop, and where in the mouth is the sound made. Each question is a stone, and the fourth stone is a check. Every stone runs the same way: you show first, then the learners work with you, then they work on their own. The work is by ear and by feel, with a hand on the throat or in front of the lips.</p>
<p>The list below is for you. It shows where these contrasts come back in later steps, which is the reason for teaching them now.</p>""",
        "research": """<p>The three questions are the usual way of sorting consonants: by voice, by how the air moves, and by place in the mouth. Teaching them before the steps, the four stones and the bar for moving on are ours. We have not reviewed the research for this part, and no study has tested it. A list of the step where each consonant sound first arrives is not here yet, because the steps do not record it.</p>""",    # shown closed, under the guide
        "stones": [
            {"key": 'voice',
             "tab": '1 Voice on, voice off',
             "title": 'Voice on, voice off',
             "line": 'Hand on your throat. Which word starts with a shake?',
             "show": 'Put a hand on your throat. Say <i>sss</i> and then <i>zzz</i>, and say that the throat shakes for the second one. Then read the first pair, <i>pat</i> and <i>bat</i>, the same way.',
             "together": 'Read each pair. The learners say both words after you with a hand on the throat, and say which word starts with the voice on.',
             "alone": 'Say one word of a pair without pointing. Each learner says <i>on</i> or <i>off</i> for its first sound.',
             "tools": 'voice'},
            {"key": 'stop',
             "tab": '2 Stop or flow',
             "title": 'Stop or flow',
             "line": 'Hold sss. Now try to hold t.',
             "show": 'Hold <i>sss</i> for three seconds. Then try to hold <i>t</i>, and show that it is over at once. Say that some sounds flow and some stop.',
             "together": 'Go through the two rows with the learners. They hold each flow with you, and make each stop once with a hand in front of the lips to feel the puff of air.',
             "alone": 'Say a sound from either row. Each learner says <i>stop</i> or <i>flow</i>.',
             "tools": 'stop'},
            {"key": 'where',
             "tab": '3 Where in the mouth',
             "title": 'Where in the mouth',
             "line": 'Say each sound slowly. What moves?',
             "show": 'Say <i>p</i>, <i>t</i> and <i>k</i> slowly, and say what moves for each: both lips, the tongue behind the top teeth, the back of the tongue.',
             "together": 'Go down the rows of the grid. The learners make each sound with you and say what moved.',
             "alone": 'Say a sound. Each learner makes it and points to where it was made: lips, teeth, tongue or throat.',
             "tools": 'where'},
            {"key": 'check',
             "tab": '4 Check',
             "title": 'Check',
             "line": 'Hear two words. Are they the same?',
             "show": 'Say <i>pat</i> and <i>bat</i>, and say that they differ in the first sound. Say <i>pat</i> and <i>pat</i>, and say that they are the same.',
             "together": 'Say three more pairs from the first stone, some the same and some different, with the learners answering together.',
             "alone": 'Say eight pairs to one learner at a time, in a mixed order, with nothing on the screen. A learner who tells same from different on all eight is ready for Step 1. That bar is ours.',
             "extra": '<p class="lp-next-links t-only"><a class="btn" href="steps/01.html">Next: Step 1</a><a class="btn" href="studies/voice.html">The word study: Voiced and unvoiced</a></p>',
             "tools": ''},
        ],
    },
}
