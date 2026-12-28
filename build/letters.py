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
uppercase and lowercase (Turnbull et al. 2010), and say plainly that the LMNOP point is a teacher's observation.

28 December 2026: Dante gave the observation in his own words, and the page now states it as his ("it is my observation that
this crowding makes one-to-one sound to symbol correspondence very difficult for many learners and that mismatches need careful
repeated correction and that this confusion is an unnecessary outcome of the speed and beats in the song")."""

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
    # The L, M, N, O, P stone shows the drawing from slide 11 of the first teacher presentation, "One letter, one beat"
    # (28 December 2026, Dante: "There is a beautiful illustration of this ... in the first teacher-facing presentations we made.
    # I think this presentation needs to be the one we build into this part of the path"; "Let's have lmnop be replaced by
    # this slide but let's add the tones when it plays and have the two versions play separately"). The drawing is read out
    # of the deck's own file here, so there is one copy of it and the stone cannot drift from the slide.
    import pathlib, re
    deck = (pathlib.Path(__file__).resolve().parent / "sessions" / "sounds-symbols-and-sentences.html").read_text(encoding="utf-8")
    ab = deck[deck.index('<svg class="ab-svg"'):]; ab = ab[:ab.index("</svg>") + 6]
    ab = re.sub(r'<path class="ab-pen top" data-s="1"[^>]*/>', "", ab, count=1)        # the slide draws the top wave twice, once for an earlier click
    assert ab.count('class="ab-pen') == 2 and ab.count("<circle") == 52
    ab_keys = "".join(re.findall(r"@keyframes ab(?:Top|Song)\{.*?\}\}", deck, flags=re.S)); assert ab_keys.count("@keyframes") == 2
    # the deck counts the line's dash on a length of 1000; here each step is a share of the line's true length (see deck_slide.LEN_JS)
    ab_keys = re.sub(r"stroke-dashoffset:([\d.]+)", lambda m: f"stroke-dashoffset:calc(var(--len, 1000px) * {float(m.group(1)) / 1000:.4f})", ab_keys)
    # the note of the scale under each vowel (27 December 2026, Dante: "can we put a scale note above or below each vowel?";
    # he chose the sung names do, re, mi over note letters, two of which, A and E, are vowels on the scale)
    NOTES = ["do", "re", "mi", "fa", "so", "la"]
    scale = "".join(f'<button type="button" class="sc" style="--s:{k}" aria-label="{c}, sung on {NOTES[k]}, hidden. Tap to show."><span class="sc-m" aria-hidden="true"></span><span class="sc-note" aria-hidden="true">{NOTES[k]}</span><span>{c}</span></button>'
                    for k, c in enumerate("AEIOU")) + f'<button type="button" class="sc sc-y" style="--s:4" aria-label="and typically Y, on the same note as U, in five tones, hidden. Tap to show."><span class="sc-m" aria-hidden="true"></span><span class="sc-note" aria-hidden="true">{NOTES[4]}</span><span><small>and typically</small> Y</span></button>'
    # The lesson path over the board (24 December 2026). Dante: the lesson matrix is the structure under the site and
    # each row gets stepping stones, built from the first row; the alphabet is Step 0, part 1. The stones, the scripts,
    # the choice of first letters (those of the words in steps 1 and 2) and the bar for moving on are ours and unread
    # by him. Piasta and Wagner 2010 is known from its abstract only, which the guide says.
    import lesson_path, lesson
    PATH0 = lesson_path.strip(*lesson.path_args("0.1"))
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
<p class="sub t-only gp-note">The graph paper is for showing how a letter is formed: where it starts, which way it goes, and where it sits. <i>Writing lines</i> adds a top line, a dashed middle line and a baseline on the grid. There is room below for the tails of g, j, p, q and y. Red is for the vowels, and green for sh, th and ch. The <i>Line</i> slider sets how thick the next strokes are. The eraser rubs out part of a stroke; Undo takes back the last thing drawn or erased. The circle under a consonant marks its sound. Under a vowel, the first tap gives the short sound and the cup. The second gives the long sound, which is the letter&rsquo;s name, and the long mark. A third tap clears it. Under y, the first tap is the consonant of <i>yes</i>, the second the vowel of <i>my</i> (<a href="steps/03.html">step 3</a>). X has one circle, though it spells two sounds, /k/ and /s/. The soft sounds of c and g come at <a href="steps/10.html">step 10</a>.</p>
</div></section>

<section class="about" id="lmnop" aria-labelledby="lm-h" data-lp-tool="lmnop"><div class="wrap">
<h2 id="lm-h">Elemeno: L, M, N, O, P</h2>
<p class="sub">The alphabet twice, with a circle under each letter for its beat. In the top row every letter has a beat of its own. In the lower row, as the song is usually sung, L and M share a beat and so do N and O, in the shaded part. Many learners hear one long word there, <i>elemeno</i>. Play each row by itself: a line runs through the circles and each beat sounds its note of the song.</p>
<style>{ab_keys}</style>
<div class="ab-stone">{ab}</div>
<p class="ab-btns"><button type="button" class="bt-play ab-play" data-row="top">Play: every letter on its own beat</button> <button type="button" class="bt-play ab-play" data-row="song">Play: as we usually sing it</button></p>
</div></section>

<section class="about" id="vowels" aria-labelledby="vw-h" data-lp-tool="vowels"><div class="wrap">
<h2 id="vw-h">A, E, I, O, U, and typically Y</h2>
<p class="sub">The vowels sung up a scale, a note each, with their names: the long sounds. Tap a step to show it. The word at the foot of each step is its note: do, re, mi, fa, so. A tap plays the note. Y stays on the note of U and takes five tones, for <i>and, typ, ic, ly, Y</i>: the first held, two quick ones, a longer one, and the last held. We say <i>typically</i>, not <i>sometimes</i>. About four in five y&rsquo;s in running English spell a vowel (<i>my, by, very, day, they</i>). Most of the rest are <i>you</i> and <i>your</i>. The deck <a href="sessions/typically-y.html">A, E, I, O, U and typically Y</a> has the count.</p>
<div class="sc-stairs">{scale}</div>
</div></section>

<section class="about t-only" aria-labelledby="why-h" data-lp-tool="why"><div class="wrap prose">
<h2 id="why-h">For teachers: why names, sounds and both cases</h2>
<h3>Names and sounds together</h3>
<p>In one study, preschoolers were taught letters for several weeks. Those taught the names and the sounds together learned the names better than those taught only sounds. They learned at least as many sounds. Letters whose names hold their sound (b, d, f, m) were the easiest. The study didn&rsquo;t follow the learners into reading (Piasta and Wagner 2010). The vowel names are their long sounds, so the alphabet song gives the long vowels. The sounds give the short ones. That is the first contrast on the path.</p>
<h3>Uppercase, then lowercase</h3>
<p>Among 461 preschoolers, a child who knew a letter&rsquo;s uppercase form was more than 16 times as likely to know its lowercase form. Lowercase letters that look like their capitals (c, o, s) were known best (Turnbull et al. 2010). Learners seem to reach lowercase through uppercase. We know of no study showing that teaching lowercase first gives better or longer-lasting results. The time to spend is on the letters whose two forms look least alike: a, b, d, e, g, h, q and r.</p>
<h3>Elemeno</h3>
<p>The crowding of L, M, N and O is my own observation from teaching, and I do not know of a study of it. In the song those four letters go by in two beats, so a learner hears one long word where there are four letters. In my experience that makes it very hard for many learners to match one letter name to one letter, and the mismatches need careful correction, many times over. The confusion comes from the speed and the beats of the song and from nothing in the letters, so it is one that teaching can avoid by giving each letter a beat of its own.</p>
<p class="sub">Shayne B. Piasta and Richard K. Wagner, &ldquo;Learning Letter Names and Sounds: Effects of Instruction, Letter Type, and Phonological Processing Skill,&rdquo; <i>Journal of Experimental Child Psychology</i> 105, no. 4 (2010): 324&ndash;344 (<a href="https://doi.org/10.1016/j.jecp.2009.12.008">doi</a>). Kandia Lewis Turnbull, Ryan P. Bowles, Lori E. Skibbe, Laura M. Justice and Alice K. Wiggins, &ldquo;Theoretical Explanations for Preschoolers&rsquo; Lowercase Alphabet Knowledge,&rdquo; <i>Journal of Speech, Language, and Hearing Research</i> 53, no. 6 (2010): 1757&ndash;1768 (<a href="https://doi.org/10.1044/1092-4388(2010/09-0093)">doi</a>).</p>
<p class="sub">Next on the path: <a href="steps/01.html">step 1</a>, <i>I</i> and <i>it</i>, open and closed.</p>
</div></section>
<script>(() => {{
  const board = document.querySelector('.lt-board');
  const show = (t, on) => {{ t.classList.toggle('on', on); const b = t.querySelector('.lt-box'); b.setAttribute('aria-pressed', on);
    b.setAttribute('aria-label', 'Letter ' + t.dataset.l.toUpperCase() + (on ? ', shown' : ', hidden. Tap to show.')); }};
  board.addEventListener('click', e => {{
    const box = e.target.closest('.lt-box'), dot = e.target.closest('.lt-dot'), beat = e.target.closest('.lt-beat');
    if (box) {{ const t = box.closest('.lt'); show(t, !t.classList.contains('on'));
      // W is three syllables, dou-ble-you, and the song gives it three tones in two beats: two quick and one of a full beat
      // (28 December 2026, Dante: "w should have three tones in about two beats")
      if (t.dataset.l === 'w') [[0, 0.22], [0.25, 0.22], [0.5, 0.5]].forEach(n => tone(SONG.w, n[1], n[0]));
      else if (t.dataset.l === 'y') {{ tone(SONG.y, 0.45); tone(SONG.y, 0.45, 0.5); }}     // Y carries the song's "and" as a second tone on its own note (28 December)
      else tone(SONG[t.dataset.l], 0.55); }}      // a tap plays the letter's note of the song
    if (beat) {{ const ts = [...beat.parentNode.querySelectorAll('.lt')]; const on = !ts.every(t => t.classList.contains('on')); ts.forEach(t => show(t, on)); }}
    if (dot) {{
      const t = dot.closest('.lt'), k = t.dataset.k, l = t.dataset.l;
      const states = k === 'v' ? ['', 'short', 'long'] : k === 'y' ? ['', 'cons', 'vowel'] : ['', 'sound'];
      const s = (+dot.dataset.state + 1) % states.length; dot.dataset.state = s; t.dataset.s = states[s];
      const words = {{ short: 'short ' + l, long: 'long ' + l, cons: 'y in yes', vowel: 'y in my', sound: 'its sound' }};
      t.querySelector('.lt-say').textContent = s ? words[states[s]] : '';
      t.dataset.say = s ? states[s] + '-' + l : '';
      tone(SONG[l], 0.16);                     // the circle plays the same note, cut short
    }}
  }});
  document.querySelectorAll('[data-case]').forEach(b => b.addEventListener('click', () => {{
    document.querySelectorAll('[data-case]').forEach(x => x.setAttribute('aria-checked', x === b));
    board.className = 'lt-board case-' + b.dataset.case; }}));
  document.querySelectorAll('[data-all]').forEach(b => b.addEventListener('click', () => {{
    const a = b.dataset.all, ts = board.querySelectorAll('.lt');
    if (a === 'clear') ts.forEach(t => {{ const d = t.querySelector('.lt-dot'); d.dataset.state = 0; t.dataset.s = ''; t.dataset.say = ''; t.querySelector('.lt-say').textContent = ''; }});
    else ts.forEach(t => show(t, a === 'show')); }}));
  // the alphabet song's tune in C, a note to a letter (27 December 2026, Dante: "tone sound in all cases that follow the alphabet
  // sound but it progresses by tap"): no voice, so the teacher and the learners say the names and the sounds
  const C4 = 261.63, D4 = 293.66, E4 = 329.63, F4 = 349.23, G4 = 392.00, A4 = 440.00;
  const SONG = {{a: C4, b: C4, c: G4, d: G4, e: A4, f: A4, g: G4, h: F4, i: F4, j: E4, k: E4, l: D4, m: D4, n: D4, o: D4, p: C4,
    q: G4, r: G4, s: F4, t: E4, u: E4, v: D4, w: G4, x: F4, y: E4, z: D4}};
  let ac = null;                      // one tone maker for the scale and the beats; nothing is recorded or sent anywhere
  const tone = (f, secs, at) => {{
    try {{ ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume();
      const t0 = ac.currentTime + (at || 0), o = ac.createOscillator(), g = ac.createGain();
      o.type = 'triangle'; o.frequency.value = f; g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(0.25, t0 + 0.02);
      g.gain.exponentialRampToValueAtTime(0.0001, t0 + secs); o.connect(g); g.connect(ac.destination); o.start(t0); o.stop(t0 + secs + 0.03);
    }} catch (err) {{}} }};
  const SCALE = [261.63, 293.66, 329.63, 349.23, 392.00, 440.00];      // do re mi fa so la, from middle C
  document.querySelector('.sc-stairs').addEventListener('click', e => {{ const b = e.target.closest('.sc'); if (!b) return;
    b.classList.toggle('on'); const f = SCALE[+b.style.getPropertyValue('--s')];
    // Y stays on U's note and takes a beat for each syllable of "and typically Y" (28 December 2026, Dante: "can we have y be a
    // beat that matches 'and typically y' made with the same tone as u?")
    // then, the same morning: "can we hold the first and the fifth beat annnd-typ-ic-ly-whyyyy": five beats, the first and last held
    if (b.classList.contains('sc-y')) {{ [[0, 0.75], [0.82, 0.12], [0.97, 0.16], [1.17, 0.3], [1.5, 1.1]].forEach    /* the lengths are measured from Dante's own singing of it (a recording he sent on 28 December): a held and, two quick beats for typ and ic, a longer ly, and Y held; read by Claude from the sound's level and pitch, the words not heard */(n => tone(f, n[1], n[0])); }} else tone(f, 0.7); }});
  // the two rows of the drawing play one at a time: the line is drawn through the row's circles, and each circle sounds the
  // note of the letter over it as the line reaches it. Where two letters share a circle (L M, and N O) they share the beat.
  const abc = 'abcdefghijklmnopqrstuvwxyz', svg = document.querySelector('.ab-stone svg'), plays = [...document.querySelectorAll('.ab-play')];
  plays.forEach(btn => btn.addEventListener('click', () => {{
    const top = btn.dataset.row === 'top', pen = svg.querySelector('.ab-pen.' + (top ? 'top' : 'song'));
    const dots = [...svg.querySelectorAll('circle')].filter(d => (+d.getAttribute('cy') < 200) === top)
      .map(d => [parseFloat(d.style.transitionDelay) || 0, (+d.getAttribute('cx') - 26) / 50]).sort((a, b) => a[0] - b[0]);
    const step = dots[1][0] - dots[0][0]; let end = 0;
    dots.forEach(d => {{ const at = d[0], k = d[1], f = k - Math.floor(k);
      if (Math.abs(f - 0.5) < 0.05) {{ tone(SONG[abc[Math.floor(k)]], step * 0.45, at); tone(SONG[abc[Math.ceil(k)]], step * 0.45, at + step / 2); }}
      else tone(SONG[abc[Math.round(k)]], step * 0.85, at);
      end = Math.max(end, at + step); }});
    pen.classList.remove('run'); void pen.getBoundingClientRect(); pen.classList.add('run');
    plays.forEach(x => {{ x.disabled = true; }}); setTimeout(() => plays.forEach(x => {{ x.disabled = false; }}), end * 1000);
  }}));
}})();</script>"""
    import deck_slide
    inner += deck_slide.LEN_JS + lesson_path.JS + PAD_JS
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
