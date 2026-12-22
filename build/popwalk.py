"""A word walk that pops up over a step page (28 November 2026). Dante asked for every marked word on the steps to open
in a walk, as words do in the gym. Tap or click a word (or focus it and press Enter) and it walks: the plain word, the
letters and bars, the sound circles, the vowel marks, the jobs, the syllables, then the parts.

It is the gym's walk (gym_template.html), lifted out so a step page can use it. The drawings are the Word walk's own
(docs/walk/<id>.json, written by walk.py), fetched when a word is tapped, so nothing is drawn twice. The styles are in
site.css under .pwalk."""

DIALOG = """<dialog class="pwalk" aria-label="Word walk">
<div class="top"><h2>Walk the word</h2><button type="button" class="x">Close</button></div>
<div class="wstage" role="img" tabindex="0"></div>
<p class="gcap" aria-live="polite"></p>
<div class="nav"><button type="button" class="back">Back</button><span class="dots"></span><button type="button" class="next">Next</button></div>
<div class="pw-find" aria-label="Find this word on the site"></div>
<p class="more"><a class="open">Try it on the Word walk page</a></p>
</dialog>"""

SCRIPT = """<script>(() => {
  const dlg = document.querySelector('dialog.pwalk'); if (!dlg || !dlg.showModal || window.__pwalk) return;
  window.__pwalk = 1;                                    // one pop-up a page, however many scripts bring it
  const css = document.querySelector('link[rel="stylesheet"][href*="site.css"]');
  const up = document.body.dataset.up || (css ? css.getAttribute('href').replace(/site\\.css.*$/, '') : '../');
  const wstage = dlg.querySelector('.wstage'), wcap = dlg.querySelector('.gcap'), wdots = dlg.querySelector('.dots');
  let wsteps = [], wstep = 0;
  const it = x => '<i>' + x.replace(/[<&]/g, '') + '</i>';
  const and = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  function plan(f) {
    const S = [], beats = n => n + (n === 1 ? ' beat' : ' beats');
    const vowels = [f.short.length ? 'a cup for short ' + and(f.short.map(it)) : '', f.long.length ? 'a bar for long ' + and(f.long.map(it)) : ''].filter(Boolean).join('; ');
    S.push({ show: [5], plain: true, cap: 'The word as it\\u2019s written.' });
    S.push({ show: [5, 4], cap: f.bars.length ? 'The letters. A bar joins letters that work together: ' + and(f.bars.map(it)) + '.' : 'The letters, each on its own.' });
    S.push({ show: [1, 2], cap: 'A circle for each sound: ' + f.sounds + '. Red is a vowel sound.' });
    if (vowels) S.push({ show: [6], cap: 'The vowels: ' + vowels + '.' });
    if (f.jobs.length) S.push({ show: [7, 8], cap: 'Letters doing jobs: ' + and(f.jobs) + '.' });
    S.push({ show: [3], cap: 'Put the sounds together: ' + beats(f.sylls.length) + ', ' + f.sylls.map(it).join(' \\u00b7 ') + '.' });
    if (f.parts.length > 1) S.push({ show: [9], cap: 'The parts: ' + f.parts.map(it).join(' + ') + '.' });
    return S;
  }
  // A word with parts is built first (28 November 2026): its base walked, each join with what changes struck through
  // and the part added beside it, then the word's own walk. Each step carries its drawing (d).
  let curD = null, cur = null;
  function buildPlan(f) {
    const own = plan(f).map(s => Object.assign(s, { d: f }));
    if (!f.build) return own;
    const S = [];
    f.build.forEach(b => {
      if (b.kind === 'walk') { const p = plan(b).map(s => Object.assign(s, { d: b })); p[0].cap = 'Start with ' + it(b.w) + '. ' + p[0].cap; S.push(...p); }
      else S.push({ show: [], d: b, cap: b.kind === 'join' ? b.cap : it(b.w) + '.' });
    });
    own.shift();                                    // the seams came in with the joins, so they stay on from here
    own[0].cap = 'Now ' + it(cur.w) + '. ' + own[0].cap; own[0].show = own[0].show.concat([9]);
    if (own.length > 1 && own[own.length - 1].show[0] === 9) own.pop();
    if (f.sumtxt) own[own.length - 1].cap += ' The parts: ' + f.sumtxt + '.';
    return S.concat(own);
  }
  function setD(d) {
    wstage.innerHTML = `<svg viewBox="0 0 ${d.W} ${d.H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${d.svg}</svg>`;
    wstage.querySelectorAll('line.nz4').forEach(l => { l.setAttribute('pathLength', '1'); l.classList.add('dr'); });
    curD = d; wstage.getBoundingClientRect();
  }
  function wapply() {
    if (wsteps[wstep].d !== curD) setD(wsteps[wstep].d);
    let s0 = wstep; while (s0 > 0 && wsteps[s0 - 1].d === wsteps[wstep].d) s0--;      // the marks shown so far on this drawing
    const shown = new Set(); wsteps.slice(s0, wstep + 1).forEach(x => x.show.forEach(n => shown.add(n)));
    const layer = el => +((el.getAttribute('class') || '').match(/nz(\\d)/) || [])[1];
    const els = [...wstage.querySelectorAll('[class*="nz"]')], fresh = els.filter(el => shown.has(layer(el)) && !el.classList.contains('on'));
    const mid = el => { const b = el.getBBox(); return b.x + b.width / 2; };
    const pts = fresh.flatMap(el => el.tagName === 'g' ? [...el.querySelectorAll('text')].map(t => +t.getAttribute('x')) : [mid(el)]);
    const lo = Math.min(...pts), span = Math.max(...pts) - lo || 1, at = x => (0.8 * (x - lo) / span).toFixed(2) + 's';
    els.forEach(el => {
      const on = shown.has(layer(el));
      if (on && fresh.includes(el)) {
        if (el.tagName === 'g') { const ts = [...el.querySelectorAll('text')]; ts.forEach(t => { t.style.transition = 'none'; t.style.opacity = '0'; }); el.getBBox();
          requestAnimationFrame(() => ts.forEach(t => { t.style.transition = 'opacity .4s ease ' + at(+t.getAttribute('x')); t.style.opacity = '1'; })); }
        else if (el.classList.contains('tip') && el.previousElementSibling) el.style.transitionDelay = (parseFloat(el.previousElementSibling.style.transitionDelay || '0') + 0.8).toFixed(2) + 's';   // an arrowhead waits for its arc
        else el.style.transitionDelay = layer(el) === 4 ? (parseFloat(at(mid(el))) + 0.25).toFixed(2) + 's' : at(mid(el));
      }
      el.classList.toggle('on', on);
    });
    wstage.classList.toggle('plain', !!wsteps[wstep].plain);
    wcap.innerHTML = wsteps[wstep].cap;
    wdots.innerHTML = wsteps.map((_, i) => '<i class="' + (i === wstep ? 'now' : i < wstep ? 'done' : '') + '"></i>').join('');
    dlg.querySelector('.back').disabled = wstep === 0; dlg.querySelector('.next').disabled = wstep >= wsteps.length - 1;
  }
  const cache = {};
  async function walk(fig) {
    const id = fig.dataset.walk, k = +(fig.dataset.form || 0), word = fig.dataset.w || '';
    let rec = cache[id];
    if (!rec) { try { rec = cache[id] = await (await fetch(up + 'walk/' + id + '.json')).json(); } catch (e) { return; } }
    const f = (rec.forms || [])[k] || (rec.forms || [])[0]; if (!f) return;
    cur = rec; wstage.setAttribute('aria-label', 'The word ' + rec.w);
    dlg.querySelector('.top h2').textContent = 'Walk the word' + (f.gloss ? ' (' + f.gloss + ')' : '');
    dlg.querySelector('.open').href = up + 'walk.html?w=' + encodeURIComponent(rec.w);
    // the dictionary and the word's pages, one click away (29 November 2026)
    const esc = x => String(x).replace(/[<&"]/g, ''), dot = ' \u00b7 ';
    // Find this word (1 December 2026, Dante: the links were there but too small to see): its steps, its spelling
    // lists, its family, flow, studies and collections, and its parts, each as a button in a labelled row.
    const kind = l => l.g === 'list' ? 'Spelling' : /^Step /.test(l.t) ? 'On the path' : (l.g || /^(Word study|Word family|Root family|Base family|Collections)/.test(l.t)) ? 'Family and study' : 'Lists and cards';
    const rows = {}; (rec.where || []).forEach(l => { (rows[kind(l)] = rows[kind(l)] || []).push(`<a href="${up}${l.u}">${esc(l.t.replace(/^Spelling list: /, ''))}</a>`); });
    // the word's root (2 December 2026): Watkins 2011; the family page if the site has one, else the dictionary entry
    if ((rec.root || []).length) rows['Root (Watkins 2011)'] = rec.root.map(r => `<span class="rt">${esc(r.r)}, ${esc(r.m)}</span>` + (r.f ? `<a href="${up}${r.u}">The family page</a>` : `<a href="${r.u}" rel="noopener">${esc(rec.w)} in the dictionary</a>`));
    if ((rec.sum || []).length) rows['Parts'] = rec.sum.map(s => s.u ? `<a href="${up}${s.u}">${esc(s.k)}</a>` : `<span>${esc(s.k)}</span>`);
    dlg.querySelector('.pw-find').innerHTML = ['On the path', 'Spelling', 'Family and study', 'Root (Watkins 2011)', 'Parts', 'Lists and cards'].filter(k => rows[k])
      .map(k => `<p><b>${k}</b>${rows[k].join('')}</p>`).join('');
    wsteps = buildPlan(f); wstep = 0; curD = null; if (!dlg.open) dlg.showModal(); setD(wsteps[0].d); wstage.focus({ preventScroll: true }); requestAnimationFrame(wapply);
  }
  const wnext = d => { const n = Math.max(0, Math.min(wsteps.length - 1, wstep + d)); if (n !== wstep) { wstep = n; wapply(); } };
  // Swipe left for the next step, right to go back, as in the gym. Sideways locks the page; up or down scrolls as usual.
  let sx = null, sy = null, lx = null, swiped = false, axis = null;
  dlg.addEventListener('touchstart', e => { if (e.touches.length > 1 || e.target.closest('button, a')) { sx = null; return; } const t = e.touches[0]; sx = lx = t.clientX; sy = t.clientY; swiped = false; axis = null; }, { passive: true });
  dlg.addEventListener('touchmove', e => { if (sx === null) return; if (e.touches.length > 1) { sx = null; axis = null; return; }
    const t = e.touches[0], dx = t.clientX - sx, dy = t.clientY - sy; lx = t.clientX;
    if (!axis && Math.max(Math.abs(dx), Math.abs(dy)) > 8) axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
    if (axis === 'x' && e.cancelable) e.preventDefault(); }, { passive: false });
  dlg.addEventListener('touchend', e => { if (sx === null) return; const t = e.changedTouches[0], dx = (t ? t.clientX : lx) - sx; sx = null;
    if (axis === 'x' && Math.abs(dx) > 40) { swiped = true; wnext(dx < 0 ? 1 : -1); } axis = null; });
  dlg.addEventListener('touchcancel', () => { sx = null; axis = null; });
  wstage.addEventListener('click', () => { if (swiped) { swiped = false; return; } wnext(1); });
  dlg.addEventListener('keydown', e => { if (e.target.closest('button, a')) return;
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'Enter') { e.preventDefault(); wnext(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); wnext(-1); } });
  dlg.querySelector('.next').onclick = () => wnext(1);
  dlg.querySelector('.back').onclick = () => wnext(-1);
  dlg.querySelector('.x').onclick = () => dlg.close();
  dlg.addEventListener('click', e => { if (e.target !== dlg) return; const r = dlg.getBoundingClientRect();     // a tap on the dimmed page behind closes it
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) dlg.close(); });
  document.addEventListener('click', e => { const f = e.target.closest('[data-walk]'); if (f && !e.target.closest('a')) walk(f); });
  document.addEventListener('keydown', e => { const f = e.target.closest && e.target.closest('[data-walk]'); if (f && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); walk(f); } });
})();</script>"""
