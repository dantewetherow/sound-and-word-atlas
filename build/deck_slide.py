"""Slides of the first teacher presentation, lifted onto lesson pages (28 December 2026).

Dante: "There is a beautiful illustration of this that you built in the first teacher-facing presentations we made ... How do
we tie in presentations along the path?" The rule he agreed to: a presentation belongs to a stone and is that stone's tool,
shown on the page, so Board view has it and nobody jumps away to a deck. He then asked for parts of that first presentation
to be pulled out: "One letter, one beat" (the alphabet page, in letters.py), the banana slide (the vowels page, in path.py),
and, in this file, three more:

  line()     slide 9, "From symbols to sounds": one line of print, a circle for each sound, bars, colours and swoops, a press
             at a time. On the vowels page, as the stone "Sounds in a line".
  modals()   slide 12, "Should, would, could, shall": the four words with their marks, and each as a statement and a question.
             On step 7, where oul is taught.
  knot()     slide 13, "Watch the o": no, not, note, knot, knotted, knotting, one word at a time. On steps 9 and 14, the vault
             and the block.

Everything is read out of the deck's own file, sessions/sounds-symbols-and-sentences.html, when the site is built: the
drawings, the captions and, for "Watch the o", the deck's own script that draws it. So there is one copy of each, and a
lesson page cannot drift from the slide. The styles a lifted slide needs are in site.css under ".ds".

Steps 1 to 47 have no stones yet, so on a step page a lifted slide is a section under the step's words. It becomes a stone
when the step gets its lesson path."""
import pathlib, re

DECK = (pathlib.Path(__file__).resolve().parent / "sessions" / "sounds-symbols-and-sentences.html").read_text(encoding="utf-8")


def _slide(label):
    a = DECK.index(f'aria-label="{label}"'); a = DECK.rindex("<section", 0, a)
    return DECK[a:DECK.index("</section>", a)]


def _svg(slide, cls):
    a = slide.index(f'class="{cls}"'); a = slide.rindex("<svg", 0, a)
    return slide[a:slide.index("</svg>", a) + 6]


def line():
    """Slide 9 as a drawing stepped by a Next button. Its captions were written for teachers, so they show in Details only."""
    s = _slide("From symbols to sounds"); caps = re.findall(r'<p class="sc-cap" data-s="(\d)">(.*?)</p>', s, flags=re.S)
    assert [k for k, _ in caps] == list("01234"), caps
    return ('<div class="ds ds-step" data-steps="01234">' + _svg(s, "cl-svg")
            + "".join(f'<p class="ds-cap t-only" data-s="{k}">{t}</p>' for k, t in caps)
            + '<p class="ab-btns"><button type="button" class="bt-play ds-next">Next</button> <button type="button" class="bt-play ds-again">Start again</button></p></div>')


def modals():
    """Slide 12: the drawing, the slide's note to the teacher (Details only) and its three statement and question pairs."""
    s = _slide("Should, would, could, shall")
    note = re.search(r'<p class="bbb-p">(.*?)</p>', s, flags=re.S).group(1); qs = re.search(r'<div class="qs">.*?</div>', s, flags=re.S).group(0)
    return (f'<section class="ds-sec" aria-labelledby="ds-modals-h"><h2 id="ds-modals-h">Count the sounds: should, would, could, shall</h2>'
            f'<div class="ds">{_svg(s, "modals-svg")}{qs}<p class="sub t-only">{note} This drawing is from our presentation '
            f'<a href="../sessions/sounds-symbols-and-sentences.html">Sounds, Symbols and Sentences</a>.</p></div></section>')


def knot():
    """Slide 13, with the deck's own script that draws it: tap a word and its marks are drawn on the same letters."""
    s = _slide("Watch the o"); js = DECK[DECK.rindex("<script"):]
    a = js.index("var knotBuilder = null;"); js = js[a:js.index("/* ----------", a)]
    cap = '<p class="build-cap" id="knotCap" aria-live="polite"></p>'; pills = re.search(r'<div class="pills".*?</div>', s, flags=re.S).group(0)
    assert cap in s and pills.count("<button") == 6
    return (f'<section class="ds-sec" aria-labelledby="ds-knot-h"><h2 id="ds-knot-h">Watch the <i>o</i>: no, not, note, knot, knotted, knotting</h2>'
            f'<div class="ds">{_svg(s, "knotsvg")}{cap}{pills}<p class="sub t-only">Tap a word. This drawing is from our presentation '
            f'<a href="../sessions/sounds-symbols-and-sentences.html">Sounds, Symbols and Sentences</a>.</p></div>'
            f'<script>(function(){{ {js} }})();</script></section>')


STEP = {7: modals, 9: knot, 14: knot}          # the steps that carry a lifted slide


def for_step(n):
    return STEP[n]() if n in STEP else ""


# The deck draws its lines with a dash as long as the line, counted on a made-up length of 1000 (the pathLength attribute). Some
# browsers do not apply that made-up length to the dash, and then the line shows in several places at once and runs out of step
# with the beats (28 December 2026, Dante, on his iPad: "The scrolling runs at multiple places through the alphabet at once").
# So on a lesson page each such line is measured and its true length is given to the styles as --len.
LEN_JS = """<script>(function () {
  [].forEach.call(document.querySelectorAll('.ab-stone path[pathLength], .sc-stone path[pathLength], .ds path[pathLength]'), function (p) {
    try { var n = p.getTotalLength(); if (n > 0) { p.style.setProperty('--len', n + 'px'); p.removeAttribute('pathLength'); } } catch (e) {}
  });
})();</script>"""

# every drawing marked ds-step: a press of Next shows the parts marked for that step and hides the rest
STEP_JS = """<script>(function () {
  [].forEach.call(document.querySelectorAll('.ds-step'), function (box) {
    var order = box.getAttribute('data-steps').split(''), at = 0, next = box.querySelector('.ds-next');
    function draw() { var s = order[at];
      [].forEach.call(box.querySelectorAll('[data-s]'), function (el) { var on = el.getAttribute('data-s').indexOf(s) >= 0;
        if (el.classList.contains('ds-cap')) el.hidden = !on; else el.classList.toggle('off', !on); });
      next.disabled = at === order.length - 1; }
    next.addEventListener('click', function () { if (at < order.length - 1) { at++; draw(); } });
    box.querySelector('.ds-again').addEventListener('click', function () { at = 0; draw(); });
    draw();
  });
})();</script>"""
