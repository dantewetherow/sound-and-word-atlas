"""The board pointer (27 November 2026): for a teacher projecting the site, a bright ring where the mouse is, or where a
finger or pen holds the screen, so the room can follow what is being pointed at, buttons or not.

Off by default, switched on with the Pointer button (in the header, and in each deck's controls) or the P key, and
remembered on that device: on a laptop or iPad used for projecting it stays on, and anyone else reading the site never
sees it. The ring passes every click and tap through to the page. A mouse moves it all the time.

On a touch screen (27 November 2026, after the first try on the board): a light touch, a swipe or a tap does what it
always does, so the page scrolls and a deck moves on. Press and hold for a moment without moving and the ring appears
under the finger; while the finger stays down the page holds still and the ring follows it, and when the finger lifts
the ring fades and light touches scroll again. A hold never taps the button or link under it. On a touch screen, while
the pointer is on, text can't be selected and links show no preview on a long press: on an iPhone or iPad either one
would take over the hold and cancel it."""

BUTTON = '<button type="button" class="ptr-btn" data-ptr aria-pressed="false" title="Pointer for the board (P)" hidden>Pointer</button>'
DECK_BUTTON = '<button data-ptr aria-pressed="false" title="Pointer for the board (P)" aria-label="Pointer for the board">&#9678;</button>'

SCRIPT = """<style>
#lm-ptr{position:fixed;left:0;top:0;width:66px;height:66px;margin:-33px 0 0 -33px;border-radius:50%;box-sizing:border-box;
 border:6px solid #ff4d1a;background:rgba(255,77,26,.16);box-shadow:0 0 0 3px rgba(255,255,255,.95),0 0 22px 4px rgba(255,77,26,.55);
 pointer-events:none;z-index:2147483647;opacity:0;transition:opacity .3s ease}
#lm-ptr.on{opacity:1}
#lm-ptr.press{animation:lm-ptr-press .35s ease-out}
@keyframes lm-ptr-press{0%{scale:1}40%{scale:1.35}100%{scale:1}}
@media (prefers-reduced-motion:reduce){#lm-ptr.press{animation:none}}
html.ptr-on [data-ptr]{background:#ff4d1a!important;color:#fff!important;border-color:#ff4d1a!important}
@media (hover:none){html.ptr-on body *:not(input):not(textarea):not(select):not([contenteditable]){-webkit-touch-callout:none;-webkit-user-select:none;user-select:none}}
html.ptr-hold,html.ptr-hold *{-webkit-touch-callout:none!important;-webkit-user-select:none!important;user-select:none!important}
</style>
<script>(() => {
  const root = document.documentElement, KEY = 'lm-pointer', HOLD = 350, SLOP = 10;
  let on = false; try { on = localStorage.getItem(KEY) === 'on'; } catch (e) {}
  const ring = document.createElement('div'); ring.id = 'lm-ptr'; ring.setAttribute('aria-hidden', 'true');
  let fade = null, timer = null, start = null, holding = false, swallow = false;
  const place = (x, y) => { ring.style.transform = 'translate(' + x + 'px,' + y + 'px)'; };
  const show = () => { clearTimeout(fade); ring.classList.add('on'); };
  const pulse = () => { ring.classList.remove('press'); void ring.offsetWidth; ring.classList.add('press'); };
  const hideSoon = ms => { clearTimeout(fade); fade = setTimeout(() => ring.classList.remove('on'), ms); };
  function set(v) {
    on = v; root.classList.toggle('ptr-on', on);
    document.querySelectorAll('[data-ptr]').forEach(b => { b.hidden = false; b.setAttribute('aria-pressed', on); });
    if (!on) { ring.classList.remove('on'); endHold(); }
    try { localStorage.setItem(KEY, on ? 'on' : 'off'); } catch (e) {}
  }
  function ready() {
    document.body.appendChild(ring); set(on);
    document.addEventListener('click', e => { const b = e.target.closest('[data-ptr]'); if (b) { e.stopPropagation(); set(!on); } }, true);
  }
  // a mouse: the ring follows it all the time
  addEventListener('pointermove', e => { if (on && e.pointerType === 'mouse') { place(e.clientX, e.clientY); show(); } }, { passive: true });
  addEventListener('pointerdown', e => { if (on && e.pointerType === 'mouse') { place(e.clientX, e.clientY); show(); pulse(); } }, { passive: true });
  document.addEventListener('mouseleave', () => { if (on) ring.classList.remove('on'); });
  // a finger or pen: light touches scroll and tap as usual; press and hold to point, and the page holds still
  function endHold() {
    clearTimeout(timer); timer = null; start = null;
    if (holding) { holding = false; root.classList.remove('ptr-hold'); hideSoon(1500); setTimeout(() => { swallow = false; }, 700); }
  }
  addEventListener('touchstart', e => {
    if (!on) return;
    if (e.touches.length !== 1) { endHold(); return; }
    const t = e.touches[0]; start = { x: t.clientX, y: t.clientY }; swallow = false;
    clearTimeout(timer);
    timer = setTimeout(() => {
      timer = null; holding = true; swallow = true; root.classList.add('ptr-hold');
      place(start.x, start.y); show(); pulse();
      try { navigator.vibrate && navigator.vibrate(12); } catch (err) {}
    }, HOLD);
  }, { passive: true });
  addEventListener('touchmove', e => {
    if (!on) return;
    const t = e.touches[0]; if (!t) return;
    if (holding) { e.preventDefault(); e.stopPropagation(); place(t.clientX, t.clientY); return; }
    if (timer && start && Math.hypot(t.clientX - start.x, t.clientY - start.y) > SLOP) { clearTimeout(timer); timer = null; }
  }, { capture: true, passive: false });
  // a hold that ends is not a swipe: a deck doesn't move on
  addEventListener('touchend', e => { if (!on) return; if (holding) e.stopPropagation(); if (!e.touches.length) endHold(); }, { capture: true, passive: true });
  addEventListener('touchcancel', () => { if (on) endHold(); }, { passive: true });
  // a hold points; it never taps what is under it or opens the long-press menu
  addEventListener('click', e => { if (swallow) { swallow = false; e.preventDefault(); e.stopPropagation(); } }, true);
  addEventListener('contextmenu', e => { if (on && (holding || swallow)) e.preventDefault(); }, true);
  addEventListener('keydown', e => {
    if ((e.key === 'p' || e.key === 'P') && !e.metaKey && !e.ctrlKey && !e.altKey && !e.target.closest('input, textarea, select, [contenteditable]')) set(!on);
  });
  // last, so everything above exists before set() runs (28 November 2026: endHold ran before timer was declared, and
  // the error stopped the whole script, so the Pointer button did nothing)
  if (document.body) ready(); else document.addEventListener('DOMContentLoaded', ready);
})();</script>"""
