"""Step 0, part 1: The alphabet.

What goes with this lesson, in one place (see build/lesson.py and REDESIGN.md, Phase 1)."""
LESSON = {
    "title": 'The alphabet',
    "href": 'letters.html',
    "contrast_md": '*name/sound*',
    "scope": 'the 26 letters, by name and by sound',
    "marks": 'sound circle',
    "path": {    # the lesson path: a guide for the teacher and the stones, each a learner line and a script (Show, Together, On their own)
        "label": 'The lesson, stone by stone',
        "guide_tools": 'why',       # the page section shown under the Guide tab
        "guide": """<h3>Step 0, part 1: the alphabet, in four stones</h3>
<p>This path is for a teacher whose learner does not yet know the letters and the sounds they spell. It has four stones, one to a screen: name the letters and give sounds for the first five; meet the vowels; write the letters; and check. Under the script of the first stone there is a demonstration of how the alphabet song crowds L, M, N and O into two beats, with practice at one beat to a letter. A tap on a letter plays its note of the alphabet song, so the song moves on one tap at a time and you and the learners say the names. Every stone runs the same way: you show first, then the learners work with you, then they work on their own. Each stone brings up the one tool it needs.</p>
<p>Keep this step short. The path teaches sounds for the five letters that the words of Steps 1 and 2 need, and then moves on to those words. The other letters can be added a few at a time while the steps go on.</p>""",
        "research": """<p>In a review of the studies of alphabet teaching, Piasta and Wagner report little sign that it carries over to reading or spelling unless something more is taught with it; we have read the <a href="https://consensus.app/papers/details/w:b24153b3-9687-47f6-b999-42d9464d9b76/">abstract</a> of that review and not the paper. That is the reason this step is short. The plan to teach sounds for five letters first and add the others while the steps go on is ours, and no study has tested it. The reasons for teaching names with sounds, and capitals before small letters, are in the section below.</p>""",    # shown closed, under the guide
        "stones": [
            {"key": 'name',
             "tab": '1 Names and sounds',
             "title": 'Names and sounds',
             "line": 'Say the name. Then say the sound.',
             "show": 'Press Hide all. Sing the first line of the alphabet song slowly and tap each tile as you reach it: the tile turns over and plays its note of the song. Then take the five letters that the words of Steps 1 and 2 use: a, i, o, n and t. Tap the circle under one of them, say the name of the letter, and then say the sound it spells. For the three vowels give the short sound, as in <i>at</i>, <i>it</i> and <i>on</i>.',
             "together": 'Sing the song line by line with the learners, one tap to a letter. Then point to the five letters in turn: the learners say the name and then the sound. Change the order each time round.',
             "alone": 'Each learner names the letters of one line as you point, and gives the sound for each of the five letters. Keep a note of what is missed. At a later sitting add two or three more letters, and keep the first five in the mix.',
             "tools": 'board',
             "demos": [    # a stone until 1 January 2027; now under this stone's script, in Details only
                 {"title": 'L, M, N, O, P',
                 "show": 'Press Play both. The top row lights the letters as the song sings them, with L, M, N and O crowded into two beats. The bottom row gives every letter its own beat. Say the letters along with each row.',
                 "together": 'Clap from H to P with the learners at one beat to a letter, and point to each letter on its beat.',
                 "alone": 'Each learner says L, M, N, O and P slowly while pointing to them, and then names the five out of order.',
                 "tool": 'lmnop'}]},
            {"key": 'vowels',
             "tab": '2 The vowels',
             "title": 'The vowels',
             "line": 'A, E, I, O, U, and typically Y.',
             "show": 'Tap each step of the scale as you sing that vowel&rsquo;s name, one note higher each time. Say that these letters are the vowels, and that the name of each one is its long sound.',
             "together": 'Sing up the scale with the learners. Then hide the steps again and ask which letter comes next before you tap it.',
             "alone": 'Each learner names the vowels in order from memory. Then they find the same letters on the alphabet board, on the first stone.',
             "tools": 'vowels'},
            {"key": 'write',
             "tab": '3 Write the letters',
             "title": 'Write the letters',
             "line": 'Write the letter. Say its sound.',
             "show": 'Use the graph paper beside the board and turn on Writing lines. Form one letter slowly, and say its sound as you write it.',
             "together": 'Write the letter again while the learners write it on paper, and have them say the sound as they write.',
             "alone": 'Say a sound. The learners write the letter for it with no model in view. Look at each one, and show the letter again where a learner needs it.',
             "tools": 'board'},
            {"key": 'check',
             "tab": '4 Check',
             "title": 'Check',
             "line": 'See a letter. Say its sound.',
             "show": 'Open the letter drill and show how it runs: a letter comes up and you say its sound.',
             "together": 'Run the drill once with the learners answering together.',
             "alone": 'Run the drill with one learner at a time, shuffled. A learner who gives the sound for each letter taught, with no help, is ready for the next stone. Keep the missed letters for the next sitting.',
             "extra": '<p class="lp-next-links"><a class="btn" href="letter-drill.html">Start the letter drill</a></p><p class="lp-next-links t-only"><a class="btn" href="vowels.html">Next: Step 0, part 2, the vowels</a><a class="btn" href="steps/01.html">Step 1</a></p>',
             "tools": ''},
        ],
    },
}
