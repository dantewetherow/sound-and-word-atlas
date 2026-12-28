"""Letters, names and sounds (13 November 2026): letters.html, before step 1 under Steps.

The alphabet as the song sings it, in its units (ABCD, EFG, HIJK, LMNOP, QRS, TUV, and W, X, Y and Z on one row since 27 December), as blank tiles a
teacher taps to reveal: a letter at a time, or a unit at a time, so learners can fill in the next letter or the next unit.
Uppercase, lowercase or both. Under each tile a sound circle: tap it once for the letter's sound, and on the vowels a
second time for the long sound (the cup turns to the long mark); y turns to a vowel. C and g have one circle, like b: their
soft sounds come at step 10 (Dante, 24 November 2026). X has one circle too.
The circles are cues for the teacher to say or sing the sounds; when recordings come, each state has its own clip name
(data-say), and a voice switch will play them.

Then two explanations: L, M, N, O, P crowded into the song's two beats against one beat each, and the vowels sung up a
scale. The teacher's notes cite what the research says about names and sounds (Piasta and Wagner 2010) and about
uppercase and lowercase (Turnbull et al. 2010), and say plainly that the LMNOP point is a teacher's observation."""

LINES = ["ABCD", "EFG", "HIJK", "LMNOP", "QRS", "TUV", "WXY&Z"]     # W, X, Y and Z on one row (27 December 2026), so the board is seven rows
VOWELS = set("AEIOU")


def _tile(ch):
    lo = ch.lower()
    kind = "v" if ch in VOWELS else "y" if ch == "Y" else "c"
    return (f'<div class="lt" data-k="{kind}" data-l="{lo}">'
            f'<button type="button" class="lt-box" aria-label="Letter {ch}, hidden. Tap to show." aria-pressed="false">'
            f'<span class="lt-mark" aria-hidden="true"></span>'
            f'<span class="lt-up">{ch}</span><span class="lt-lo">{lo}</span></button>'
            f'<button type="button" class="lt-dot" aria-label="Sound of {ch}" data-state="0"></button>'
            f'<span class="lt-say" aria-live="polite"></span></div>')


def write(door_page, door_head):
    rows = []
    for n, line in enumerate(LINES, 1):
        tiles = []
        for ch in line:
            tiles.append('<span class="lt-and" aria-hidden="true">and</span>' if ch == "&" else _tile(ch))
        rows.append(f'<div class="lt-row" data-row="{n}"><button type="button" class="lt-beat" aria-label="Show or hide this unit">'
                    f'<span aria-hidden="true">&#9679;</span></button>{"".join(tiles)}</div>')
    crowd = "".join(f'<span class="bt" style="--w:{w}" data-t="{t}">{c}</span>'
                    for c, w, t in [("H", 1, 0), ("I", 1, 1), ("J", 1, 2), ("K", 1, 3), ("L", .5, 4), ("M", .5, 4.5), ("N", .5, 5), ("O", .5, 5.5), ("P", 2, 6)])
    even = "".join(f'<span class="bt" style="--w:1" data-t="{t}">{c}</span>' for t, c in enumerate("HIJKLMNOP"))
    scale = "".join(f'<button type="button" class="sc" style="--s:{k}" aria-label="{c}, hidden. Tap to show."><span class="sc-m" aria-hidden="true"></span><span>{c}</span></button>'
                    for k, c in enumerate("AEIOU")) + '<button type="button" class="sc sc-y" style="--s:5" aria-label="and typically Y, hidden. Tap to show."><span class="sc-m" aria-hidden="true"></span><span><small>and typically</small> Y</span></button>'
    # The lesson path over the board (24 December 2026). Dante: the lesson matrix is the structure under the site and
    # each row gets stepping stones, built from the first row; the alphabet is Step 0, part 1. The stones, the scripts,
    # the choice of first letters (those of the words in steps 1 and 2) and the bar for moving on are ours and unread
    # by him. Piasta and Wagner 2010 is known from its abstract only, which the guide says.
    import lesson_path
    PATH0 = lesson_path.strip(
        """<h3>Step 0, part 1: the alphabet, in six stones</h3>
<p>This path is for a teacher whose learner does not yet know the letters and the sounds they spell. It has six stones, one to a screen: name the letters; give L, M, N, O and P a beat each; meet the vowels; give sounds for the first five letters; write them; and check. Every stone runs the same way: you show first, then the learners work with you, then they work on their own. Each stone brings up the one tool it needs, under these tabs.</p>
<p>Keep this step short. In a review of the studies of alphabet teaching, Piasta and Wagner report little sign that it carries over to reading or spelling unless something more is taught with it; we have read the <a href="https://consensus.app/papers/details/w:b24153b3-9687-47f6-b999-42d9464d9b76/">abstract</a> of that review and not the paper. So the path teaches sounds for the five letters that the words of Steps 1 and 2 need, and then moves on to those words. The other letters can be added a few at a time while the steps go on. That plan is ours, and no study has tested it. The reasons for teaching names with sounds, and capitals before small letters, are under this tab.</p>""",
        [("name", "1 Name the letters", "Name the letters", "Say each letter as it turns over.",
          "Press Hide all. Sing the first line of the alphabet song slowly, and tap the dot at the start of that line on the board so that its letters turn over as you reach them.",
          "Sing the song line by line with the learners and show each line as you come to it. Then point to letters out of order and have the learners name them.",
          "Each learner names the letters of one line as you point. Keep a note of the letters that are missed.", "", "board"),
         ("beat", "2 L, M, N, O, P", "L, M, N, O, P: a beat each", "L, M, N, O, P. One beat for each letter.",
          "Press Play both. The top row lights the letters as the song sings them, with L, M, N and O crowded into two beats. The bottom row gives every letter its own beat. Say the letters along with each row.",
          "Clap from H to P with the learners at one beat to a letter, and point to each letter on its beat.",
          "Each learner says L, M, N, O and P slowly while pointing to them, and then names the five out of order.", "", "lmnop"),
         ("vowels", "3 The vowels", "The vowels", "A, E, I, O, U, and typically Y.",
          "Tap each step of the scale as you sing that vowel&rsquo;s name, one note higher each time. Say that these letters are the vowels, and that the name of each one is its long sound.",
          "Sing up the scale with the learners. Then hide the steps again and ask which letter comes next before you tap it.",
          "Each learner names the vowels in order from memory. On the next stone they find the same letters on the alphabet board.", "", "vowels"),
         ("sound", "4 Sounds for five letters", "Sounds for five letters", "Say the name. Then say the sound.",
          "Take the five letters that the words of Steps 1 and 2 use: a, i, o, n and t. Tap the circle under a letter for its sound. Say the name of the letter, then the sound it spells, and for the three vowels give the short sound, as in <i>at</i>, <i>it</i> and <i>on</i>.",
          "Point to each of the five letters in turn. The learners say its name and then its sound. Change the order each time round.",
          "Each learner gives the sound for each of the five letters. At a later sitting add two or three more letters, and keep the first five in the mix.", "", "board"),
         ("write", "5 Write the letters", "Write the letters", "Write the letter. Say its sound.",
          "Use the graph paper beside the board and turn on Writing lines. Form one letter slowly, and say its sound as you write it.",
          "Write the letter again while the learners write it on paper, and have them say the sound as they write.",
          "Say a sound. The learners write the letter for it with no model in view. Look at each one, and show the letter again where a learner needs it.", "", "board"),
         ("check", "6 Check", "Check", "See a letter. Say its sound.",
          "Open the letter drill and show how it runs: a letter comes up and you say its sound.",
          "Run the drill once with the learners answering together.",
          "Run the drill with one learner at a time, shuffled. A learner who gives the sound for each letter taught, with no help, is ready for the next stone. Keep the missed letters for the next sitting.",
          '<p class="lp-next-links t-only"><a class="btn" href="letter-drill.html">Letter drill</a><a class="btn" href="vowels.html">Next: Step 0, part 2, the vowels</a><a class="btn" href="steps/01.html">Step 1</a></p>', "")],
        "The lesson, stone by stone", "why")
    inner = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="progressions.html">Steps</a> &middot; Step 0, part 1</p>
<h1>The alphabet</h1>
<p class="lead">The alphabet as the song sings it, one unit to a line. Tap a tile to show its letter, or the dot at the start of a line to show the whole unit. Tap the circle under a letter for its sound. Write on the graph paper beside it to show how each letter is formed.</p>
<p class="sub"><a href="letter-drill.html">Letter drill</a> <span class="t-only">one letter at a time: see it, say its sound</span></p>
</div></section>
{PATH0}
<section class="about letters-board" aria-labelledby="ab-h" data-lp-tool="board"><div class="wrap">
<h2 id="ab-h" class="t-only">The alphabet</h2>
<div class="lt-tools" role="group" aria-label="Board">
  <div class="seg" role="radiogroup" aria-label="Case">
    <button type="button" role="radio" aria-checked="true" data-case="up">ABC</button>
    <button type="button" role="radio" aria-checked="false" data-case="lo">abc</button>
    <button type="button" role="radio" aria-checked="false" data-case="both">Aa</button>
  </div>
  <button type="button" class="lt-all" data-all="show">Show all</button>
  <button type="button" class="lt-all" data-all="hide">Hide all</button>
  <button type="button" class="lt-all" data-all="clear">Clear the circles</button>
</div>
<div class="lt-stage">
<div class="lt-board case-up">{"".join(rows)}</div>
<div class="gp" role="group" aria-label="Graph paper for writing">
  <div class="gp-tools">
    <div class="seg" role="radiogroup" aria-label="Pen">
      <button type="button" role="radio" aria-checked="true" data-pen="ink"><span class="sw-i" style="background:var(--ink)"></span>Ink</button>
      <button type="button" role="radio" aria-checked="false" data-pen="verb"><span class="sw-i" style="background:var(--verb)"></span>Red</button>
      <button type="button" role="radio" aria-checked="false" data-pen="modal"><span class="sw-i" style="background:var(--modal)"></span>Blue</button>
      <button type="button" role="radio" aria-checked="false" data-pen="subject"><span class="sw-i" style="background:var(--subject)"></span>Green</button>
      <button type="button" role="radio" aria-checked="false" data-pen="erase"><span class="sw-i sw-erase"></span>Eraser</button>
    </div>
    <label class="gp-thick">Line <input type="range" min="2" max="28" step="1" value="6" aria-label="Line thickness"><span class="gp-dot" aria-hidden="true"></span></label>
    <button type="button" class="gp-lines" aria-pressed="false">Writing lines</button>
    <button type="button" class="gp-undo">Undo</button>
    <button type="button" class="gp-clear">Clear</button>
    <button type="button" class="gp-full">Full screen</button>
  </div>
  <div class="gp-sheet"><canvas class="gp-grid" aria-hidden="true"></canvas><canvas class="gp-ink" role="img" aria-label="Graph paper: write on it with a finger, a pen or the mouse"></canvas><div class="gp-ring" aria-hidden="true" hidden></div></div>
</div>
</div>
<p class="sub t-only">The graph paper is for showing how a letter is formed: where it starts, which way it goes, and where it sits. <i>Writing lines</i> adds a top line, a dashed middle line and a baseline on the grid. There is room below for the tails of g, j, p, q and y. Red is for the vowels, and green for sh, th and ch. The <i>Line</i> slider sets how thick the next strokes are. The eraser rubs out part of a stroke; Undo takes back the last thing drawn or erased. The circle under a consonant marks its sound. Under a vowel, the first tap gives the short sound and the cup. The second gives the long sound, which is the letter&rsquo;s name, and the long mark. A third tap clears it. Under y, the first tap is the consonant of <i>yes</i>, the second the vowel of <i>my</i> (<a href="steps/03.html">step 3</a>). X has one circle, though it spells two sounds, /k/ and /s/. The soft sounds of c and g come at <a href="steps/10.html">step 10</a>.</p>
</div></section>

<section class="about" id="lmnop" aria-labelledby="lm-h" data-lp-tool="lmnop"><div class="wrap">
<h2 id="lm-h">Elemeno: L, M, N, O, P</h2>
<p class="sub">The song gives H, I, J and K a beat each, then crowds L, M, N and O into two beats and holds P. Many learners hear one long word, <i>elemeno</i>. Give each letter its own beat while they learn it, and the letters come apart.</p>
<div class="bt-rows">
  <div class="bt-row" data-row="crowd"><p class="bt-l">As it&rsquo;s sung</p><div class="bt-track">{crowd}</div></div>
  <div class="bt-row" data-row="even"><p class="bt-l">A beat each</p><div class="bt-track">{even}</div></div>
</div>
<button type="button" class="bt-play">Play both</button>
</div></section>

<section class="about" id="vowels" aria-labelledby="vw-h" data-lp-tool="vowels"><div class="wrap">
<h2 id="vw-h">A, E, I, O, U, and typically Y</h2>
<p class="sub">The vowels sung up a scale, a note each, with their names: the long sounds. Tap a step to show it. We say <i>typically</i>, not <i>sometimes</i>. About four in five y&rsquo;s in running English spell a vowel (<i>my, by, very, day, they</i>). Most of the rest are <i>you</i> and <i>your</i>. The deck <a href="sessions/typically-y.html">A, E, I, O, U and typically Y</a> has the count.</p>
<div class="sc-stairs">{scale}</div>
</div></section>

<section class="about t-only" aria-labelledby="why-h" data-lp-tool="why"><div class="wrap prose">
<h2 id="why-h">For teachers: why names, sounds and both cases</h2>
<h3>Names and sounds together</h3>
<p>In one study, preschoolers were taught letters for several weeks. Those taught the names and the sounds together learned the names better than those taught only sounds. They learned at least as many sounds. Letters whose names hold their sound (b, d, f, m) were the easiest. The study didn&rsquo;t follow the learners into reading (Piasta and Wagner 2010). The vowel names are their long sounds, so the alphabet song gives the long vowels. The sounds give the short ones. That is the first contrast on the path.</p>
<h3>Uppercase, then lowercase</h3>
<p>Among 461 preschoolers, a child who knew a letter&rsquo;s uppercase form was more than 16 times as likely to know its lowercase form. Lowercase letters that look like their capitals (c, o, s) were known best (Turnbull et al. 2010). Learners seem to reach lowercase through uppercase. We know of no study showing that teaching lowercase first gives better or longer-lasting results. The time to spend is on the letters whose two forms look least alike: a, b, d, e, g, h, q and r.</p>
<h3>Elemeno</h3>
<p>The crowding of L, M, N, O and P is a teacher&rsquo;s observation, not a research finding. Slowing the song costs nothing.</p>
<p class="sub">Shayne B. Piasta and Richard K. Wagner, &ldquo;Learning Letter Names and Sounds: Effects of Instruction, Letter Type, and Phonological Processing Skill,&rdquo; <i>Journal of Experimental Child Psychology</i> 105, no. 4 (2010): 324&ndash;344 (<a href="https://doi.org/10.1016/j.jecp.2009.12.008">doi</a>). Kandia Lewis Turnbull, Ryan P. Bowles, Lori E. Skibbe, Laura M. Justice and Alice K. Wiggins, &ldquo;Theoretical Explanations for Preschoolers&rsquo; Lowercase Alphabet Knowledge,&rdquo; <i>Journal of Speech, Language, and Hearing Research</i> 53, no. 6 (2010): 1757&ndash;1768 (<a href="https://doi.org/10.1044/1092-4388(2010/09-0093)">doi</a>).</p>
<p class="sub">Next on the path: <a href="steps/01.html">step 1</a>, <i>I</i> and <i>it</i>, open and closed.</p>
</div></section>
<script>(() => {{
  const board = document.querySelector('.lt-board');
  const show = (t, on) => {{ t.classList.toggle('on', on); const b = t.querySelector('.lt-box'); b.setAttribute('aria-pressed', on);
    b.setAttribute('aria-label', 'Letter ' + t.dataset.l.toUpperCase() + (on ? ', shown' : ', hidden. Tap to show.')); }};
  board.addEventListener('click', e => {{
    const box = e.target.closest('.lt-box'), dot = e.target.closest('.lt-dot'), beat = e.target.closest('.lt-beat');
    if (box) {{ const t = box.closest('.lt'); show(t, !t.classList.contains('on')); }}
    if (beat) {{ const ts = [...beat.parentNode.querySelectorAll('.lt')]; const on = !ts.every(t => t.classList.contains('on')); ts.forEach(t => show(t, on)); }}
    if (dot) {{
      const t = dot.closest('.lt'), k = t.dataset.k, l = t.dataset.l;
      const states = k === 'v' ? ['', 'short', 'long'] : k === 'y' ? ['', 'cons', 'vowel'] : ['', 'sound'];
      const s = (+dot.dataset.state + 1) % states.length; dot.dataset.state = s; t.dataset.s = states[s];
      const words = {{ short: 'short ' + l, long: 'long ' + l, cons: 'y in yes', vowel: 'y in my', sound: 'its sound' }};
      t.querySelector('.lt-say').textContent = s ? words[states[s]] : '';
      t.dataset.say = s ? states[s] + '-' + l : '';
    }}
  }});
  document.querySelectorAll('[data-case]').forEach(b => b.addEventListener('click', () => {{
    document.querySelectorAll('[data-case]').forEach(x => x.setAttribute('aria-checked', x === b));
    board.className = 'lt-board case-' + b.dataset.case; }}));
  document.querySelectorAll('[data-all]').forEach(b => b.addEventListener('click', () => {{
    const a = b.dataset.all, ts = board.querySelectorAll('.lt');
    if (a === 'clear') ts.forEach(t => {{ const d = t.querySelector('.lt-dot'); d.dataset.state = 0; t.dataset.s = ''; t.dataset.say = ''; t.querySelector('.lt-say').textContent = ''; }});
    else ts.forEach(t => show(t, a === 'show')); }}));
  document.querySelector('.sc-stairs').addEventListener('click', e => {{ const b = e.target.closest('.sc'); if (b) b.classList.toggle('on'); }});
  const play = document.querySelector('.bt-play'), beat = 520, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  play.addEventListener('click', () => {{
    const all = [...document.querySelectorAll('.bt')]; all.forEach(x => x.classList.remove('hit'));
    if (still) {{ all.forEach(x => x.classList.add('hit')); return; }}
    play.disabled = true;
    document.querySelectorAll('.bt-row').forEach((row, k) => row.querySelectorAll('.bt').forEach(x =>
      setTimeout(() => x.classList.add('hit'), (k * 10 + +x.dataset.t) * beat)));
    setTimeout(() => {{ play.disabled = false; }}, 19 * beat);
  }});
}})();</script>"""
    inner += lesson_path.JS + PAD_JS
    door_page("letters", "The alphabet · Sounds and Words, Assembled",
              "The alphabet in the song's units, as tiles to turn over, with a sound circle under each letter; elemeno taken apart; the vowels up a scale.", inner)


# The graph paper (19 November 2026): a grid redrawn to fit the sheet in the page's own colours, and strokes kept as points so a
# resize, a theme change or Undo can redraw them. Writing lines sit on the grid: top line, dashed middle, baseline, a square for tails.
PAD_JS = """<script>(() => {
  const gp = document.querySelector('.gp'); if (!gp) return;
  const sheet = gp.querySelector('.gp-sheet'), grid = gp.querySelector('.gp-grid'), ink = gp.querySelector('.gp-ink');
  const CELL = 42, strokes = []; let pen = 'ink', lines = false, cur = null, W = 0, H = 0, dpr = 1;
  const css = n => getComputedStyle(document.documentElement).getPropertyValue('--' + n).trim() || '#888';
  function size() {
    const r = sheet.getBoundingClientRect(); dpr = window.devicePixelRatio || 1; W = r.width; H = r.height;
    for (const c of [grid, ink]) { c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); c.getContext('2d').setTransform(dpr, 0, 0, dpr, 0, 0); }
    drawGrid(); redraw();
  }
  function line(g, x1, y1, x2, y2) { g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.stroke(); }
  function drawGrid() {
    const g = grid.getContext('2d'), c = css('grid'), s = css('soft'); g.clearRect(0, 0, W, H);
    g.lineWidth = 1; g.strokeStyle = c; g.globalAlpha = 0.9;
    for (let x = CELL; x < W; x += CELL) line(g, Math.round(x) + 0.5, 0, Math.round(x) + 0.5, H);
    for (let y = CELL; y < H; y += CELL) line(g, 0, Math.round(y) + 0.5, W, Math.round(y) + 0.5);
    g.globalAlpha = 1;
    if (!lines) return;
    for (let top = CELL; top + 4 * CELL <= H; top += 6 * CELL) {      // a band of six squares: two up, two for the body, one for tails, one to breathe
      g.strokeStyle = s; g.lineWidth = 1.5; g.setLineDash([]); line(g, 0, top, W, top);
      g.setLineDash([8, 7]); line(g, 0, top + 2 * CELL, W, top + 2 * CELL);
      g.setLineDash([]); g.strokeStyle = css('modal'); g.lineWidth = 2.5; line(g, 0, top + 4 * CELL, W, top + 4 * CELL);
    }
    g.setLineDash([]);
  }
  function paint(g, st) {
    const p = st.pts, ink = st.pen === 'erase' ? '#000' : css(st.pen);   // the eraser cuts through the ink canvas only, so the grid stays
    g.globalCompositeOperation = st.pen === 'erase' ? 'destination-out' : 'source-over';
    g.strokeStyle = ink; g.fillStyle = ink; g.lineWidth = st.w; g.lineCap = 'round'; g.lineJoin = 'round';
    if (p.length === 1) { g.beginPath(); g.arc(p[0][0], p[0][1], st.w / 2, 0, 7); g.fill(); g.globalCompositeOperation = 'source-over'; return; }
    g.beginPath(); g.moveTo(p[0][0], p[0][1]);
    for (let i = 1; i < p.length - 1; i++) { const mx = (p[i][0] + p[i + 1][0]) / 2, my = (p[i][1] + p[i + 1][1]) / 2; g.quadraticCurveTo(p[i][0], p[i][1], mx, my); }
    const l = p[p.length - 1]; g.lineTo(l[0], l[1]); g.stroke(); g.globalCompositeOperation = 'source-over';
  }
  function redraw() { const g = ink.getContext('2d'); g.clearRect(0, 0, W, H); strokes.forEach(s => paint(g, s)); }
  const at = e => { const r = ink.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  // the line's thickness (4 December 2026, Dante): a slider sets it for the strokes drawn next; strokes already on the
  // paper keep theirs. It starts where it was fixed before, and the choice is remembered in this browser.
  let PW = Math.max(4, Math.round(CELL / 4.5));
  const thick = gp.querySelector('.gp-thick input'), dot = gp.querySelector('.gp-dot');
  if (thick) {
    try { const v = +localStorage.getItem('gp-line'); if (v >= +thick.min && v <= +thick.max) PW = v; } catch (e) {}
    const show = () => { thick.value = PW; if (dot) dot.style.width = dot.style.height = PW + 'px'; };
    thick.addEventListener('input', () => { PW = +thick.value; show(); try { localStorage.setItem('gp-line', PW); } catch (e) {} });
    show();
  }
  // the eraser's ring (24 November 2026): the size of the eraser, following the pointer, so its reach shows on a mouse,
  // a pen or a finger on a board; the mouse cursor hides while it shows
  const ring = gp.querySelector('.gp-ring'), EW = Math.round(CELL * 0.75);
  ring.style.width = ring.style.height = EW + 'px';
  const ringAt = e => { if (pen !== 'erase') { ring.hidden = true; return; } const [x, y] = at(e);
    ring.style.transform = `translate(${x - EW / 2}px, ${y - EW / 2}px)`; ring.hidden = false; };
  ink.addEventListener('pointermove', ringAt); ink.addEventListener('pointerdown', ringAt);
  ink.addEventListener('pointerleave', () => { ring.hidden = true; });
  ink.addEventListener('pointerup', e => { if (e.pointerType === 'touch') ring.hidden = true; });
  ink.addEventListener('pointerdown', e => { e.preventDefault(); ink.setPointerCapture(e.pointerId);
    cur = { pen, w: pen === 'erase' ? EW : PW, pts: [at(e)] }; strokes.push(cur); redraw(); });
  ink.addEventListener('pointermove', e => { if (!cur) return; const ev = e.getCoalescedEvents ? e.getCoalescedEvents() : [e];
    ev.forEach(x => cur.pts.push(at(x))); redraw(); });
  const end = () => { cur = null; }; ink.addEventListener('pointerup', end); ink.addEventListener('pointercancel', end);
  gp.querySelectorAll('[data-pen]').forEach(b => b.addEventListener('click', () => { pen = b.dataset.pen; ink.classList.toggle('erasing', pen === 'erase'); if (pen !== 'erase') ring.hidden = true;
    gp.querySelectorAll('[data-pen]').forEach(x => x.setAttribute('aria-checked', x === b)); }));
  gp.querySelector('.gp-lines').addEventListener('click', e => { lines = !lines; e.currentTarget.setAttribute('aria-pressed', lines); drawGrid(); });
  gp.querySelector('.gp-undo').addEventListener('click', () => { strokes.pop(); redraw(); });
  gp.querySelector('.gp-clear').addEventListener('click', () => { strokes.length = 0; redraw(); });
  const fb = gp.querySelector('.gp-full'), fsOn = () => document.fullscreenElement || document.webkitFullscreenElement;
  if (!(document.fullscreenEnabled || document.webkitFullscreenEnabled)) fb.hidden = true;
  fb.addEventListener('click', () => { try { if (fsOn()) (document.exitFullscreen || document.webkitExitFullscreen).call(document);
    else (gp.requestFullscreen || gp.webkitRequestFullscreen).call(gp); } catch (e) {} });
  const fsChange = () => { fb.textContent = fsOn() ? 'Exit full screen' : 'Full screen'; requestAnimationFrame(size); };
  document.addEventListener('fullscreenchange', fsChange); document.addEventListener('webkitfullscreenchange', fsChange);
  new ResizeObserver(size).observe(sheet);
  new MutationObserver(() => { drawGrid(); redraw(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => { drawGrid(); redraw(); });
})();</script>"""
