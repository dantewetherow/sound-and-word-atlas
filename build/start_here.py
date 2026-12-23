"""Start here: one way in, by who the reader is (23 December 2026).

Dante asked what would take the site "from a hobby to a system that teachers and learners can enter and navigate in
a meaningful way". The first answer he agreed to: one way in, three routes of four pages each, with a next button from
page to page. He then said: "the more we can make everything into single pages that would fit on an iPad or a
projection board where the user can tab through the system without having to scroll the better. The one limit on that
is I don't want to just burry a labyrinth and make it impenetrable. If scrolling is necessary then let's scroll."

So start.html is one screen: three routes as tabs, the four pages of the chosen route as numbered cards, and one
button to begin. A page opened from a route carries a bar under the header (ROUTE_JS, on every page) with the route's
name, where the reader is in it, Back and Next. Nothing is hidden: each card names its page, every page is still in
the header, and the bar has a link back to all three routes. The routes and the lines on the cards are ours.
"""
import html, json

# key, the tab, one line on who it is for, [(page, name, what to do there)]
ROUTES = [
    ("class", "I have a class tomorrow", "Four pages to get one lesson on the classroom screen.", [
        ("notations.html", "The marks", "See each mark drawn on one word."),
        ("steps/01.html", "Step 1", "The first words, marked. Put this page on the classroom screen."),
        ("word-drill.html", "Word drill", "Run the words of the step as a drill, one at a time."),
        ("lists/index.html", "Spelling lists", "Print the list for the step you taught.")]),
    ("learner", "I have one learner who cannot spell", "Four pages to find where the learner is and work from there.", [
        ("placement.html", "Finding a starting step", "Print the two ladders. The first rung missed is the step to start on."),
        ("progressions.html", "Steps", "Open that step. Its words are marked."),
        ("spelling-drill.html", "Spelling drill", "The learner hears a word and a sentence, then spells it."),
        ("tracker.html", "Tracker", "Keep the learner's reading step and spelling step in a sheet of your own.")]),
    ("marks", "I want to understand the marks", "Four pages on what the notation is and why it is drawn this way.", [
        ("about.html", "About the notation", "What it is, and who made it."),
        ("notations.html", "The marks", "Each mark, drawn alone on one word."),
        ("system.html", "How it fits together", "Sound, letter, part, word and sentence as one system."),
        ("silent-e.html", "Silent e", "The mark with the most to explain.")]),
]

CSS = """
/* Start here: three routes on one screen (23 December 2026) */
.start-page .wrap { max-width: 1100px; }
main.door-page.start-page .hero { padding-top: 10px; padding-bottom: 10px; }
.start-page h1 { margin: 0 0 4px; font-size: clamp(1.8rem, 4vw, 2.5rem); }
.start-page .lead { margin: 0; }
.st-tabs { display: flex; flex-wrap: wrap; gap: 8px; margin: 10px 0 8px; }
.st-tabs button { font: inherit; font-size: 1.05rem; padding: 10px 16px; min-height: 44px; border: 1px solid var(--line); border-radius: 999px; background: var(--card); color: var(--ink); cursor: pointer; }
.st-tabs button[aria-selected="true"] { background: var(--ink); color: var(--card); border-color: var(--ink); }
.st-panel[hidden] { display: none; }
.st-for { color: var(--soft); margin: 0 0 8px; }
.st-cards { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; list-style: none; padding: 0; margin: 0 0 12px; }
.st-cards a { display: block; height: 100%; padding: 10px 14px; border: 1px solid var(--line); border-radius: 12px; background: var(--card); color: var(--ink); text-decoration: none; }
.st-cards a:hover { border-color: var(--verb); }
.st-cards .st-n { display: block; font-size: 1.6rem; font-weight: 600; color: var(--verb); line-height: 1; margin-bottom: 6px; }
.st-cards b { display: block; font-size: 1.15rem; margin-bottom: 4px; }
.st-cards span.st-d { color: var(--soft); font-size: 0.98rem; line-height: 1.35; }
.st-go { display: inline-block; padding: 12px 22px; min-height: 44px; border-radius: 999px; background: var(--verb); color: #fff; font-weight: 600; text-decoration: none; }
.st-all { margin-left: 14px; }
@media (max-width: 900px) { .st-cards { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 520px) { .st-cards { grid-template-columns: 1fr; } .st-all { display: block; margin: 12px 0 0; } }
/* the bar a page carries when it was opened from a route */
.route-bar { position: sticky; top: 0; z-index: 30; display: flex; flex-wrap: wrap; gap: 6px 14px; align-items: center; justify-content: space-between; padding: 8px 16px; background: var(--card); border-bottom: 2px solid var(--verb); font-size: 0.98rem; }
.route-bar .rb-where { color: var(--soft); }
.route-bar .rb-nav { display: flex; gap: 8px; align-items: center; }
.route-bar a { min-height: 36px; display: inline-flex; align-items: center; padding: 4px 12px; border: 1px solid var(--line); border-radius: 999px; color: var(--ink); text-decoration: none; background: var(--card); }
.route-bar a.rb-next { background: var(--verb); border-color: var(--verb); color: #fff; font-weight: 600; }
.route-bar a.rb-all { border: 0; text-decoration: underline; padding: 4px 2px; }
@media print { .route-bar { display: none; } }
"""


def _data():
    return {k: {"t": tab, "p": [[p, n] for p, n, _ in pages]} for k, tab, _, pages in ROUTES}


# On every page: if the address carries ?route=..&at=.., draw the bar. The address of each page in a route is written
# from the site root, so the script works out how deep the present page is from its own address.
ROUTE_JS = """<script>(() => {
  const q = new URLSearchParams(location.search), R = __ROUTES__[q.get('route')], at = +q.get('at');
  if (!R || !(at >= 1 && at <= R.p.length)) return;
  const here = R.p[at - 1][0], up = '../'.repeat(here.split('/').length - 1);
  if (!location.pathname.endsWith(here) && !(here === 'index.html' && location.pathname.endsWith('/'))) return;
  const link = (i, cls, text) => '<a class="' + cls + '" href="' + up + R.p[i - 1][0] + '?route=' + q.get('route') + '&at=' + i + '">' + text + '</a>';
  const bar = document.createElement('nav'); bar.className = 'route-bar'; bar.setAttribute('aria-label', 'Your route');
  bar.innerHTML = '<span><b></b> <span class="rb-where"></span></span><span class="rb-nav">' +
    (at > 1 ? link(at - 1, 'rb-back', 'Back') : '') +
    (at < R.p.length ? link(at + 1, 'rb-next', 'Next: ' + R.p[at][1]) : '<a class="rb-next" href="' + up + 'start.html">Done: back to the routes</a>') +
    '<a class="rb-all" href="' + up + 'start.html">All routes</a></span>';
  bar.querySelector('b').textContent = R.t; bar.querySelector('.rb-where').textContent = 'Page ' + at + ' of ' + R.p.length + ': ' + R.p[at - 1][1];
  document.body.prepend(bar);
})();</script>""".replace("__ROUTES__", json.dumps(_data(), separators=(",", ":")))


def write(OUT, door_page, X):
    tabs = "".join(f'<button type="button" role="tab" id="st-t-{k}" aria-controls="st-p-{k}" aria-selected="{"true" if i == 0 else "false"}">{html.escape(tab)}</button>'
                   for i, (k, tab, _, _) in enumerate(ROUTES))
    panels = ""
    for i, (k, tab, who, pages) in enumerate(ROUTES):
        cards = "".join(f'<li><a href="{p}?route={k}&amp;at={n}"><span class="st-n">{n}</span><b>{html.escape(name)}</b><span class="st-d">{html.escape(d)}</span></a></li>'
                        for n, (p, name, d) in enumerate(pages, 1))
        panels += (f'<div class="st-panel" role="tabpanel" id="st-p-{k}" aria-labelledby="st-t-{k}"{"" if i == 0 else " hidden"}>'
                   f'<p class="st-for">{html.escape(who)}</p><ol class="st-cards">{cards}</ol>'
                   f'<a class="st-go" href="{pages[0][0]}?route={k}&amp;at=1">Start with page 1: {html.escape(pages[0][1])}</a>'
                   f'<a class="st-all" href="index.html#here">Or see everything that is here</a></div>')
    body = f"""<section class="hero"><div class="wrap">
<h1>Start here</h1>
<p class="lead">Pick the line that fits you. Each one is a route of four pages, and every page on a route has a Next button at the top.</p>
<div class="st-tabs" role="tablist" aria-label="Who you are">{tabs}</div>
{panels}
</div></section>
<script>(() => {{
  const tabs = [...document.querySelectorAll('.st-tabs button')];
  const show = b => {{ tabs.forEach(t => {{ const on = t === b; t.setAttribute('aria-selected', on); document.getElementById(t.getAttribute('aria-controls')).hidden = !on; }});
    try {{ sessionStorage.setItem('st-route', b.id); }} catch (e) {{}} }};
  tabs.forEach(b => b.addEventListener('click', () => show(b)));
  let was = null; try {{ was = sessionStorage.getItem('st-route'); }} catch (e) {{}}
  const b = was && document.getElementById(was); if (b) show(b);
}})();</script>"""
    door_page("start", "Start here · Sounds and Words, Assembled",
              "Three ways in, by who you are: a class tomorrow, one learner who cannot spell, or the marks themselves. Each is four pages with a Next button.",
              body)
    f = OUT / "start.html"
    f.write_text(f.read_text(encoding="utf-8").replace('<main class="door-page">', '<main class="door-page start-page">', 1), encoding="utf-8")
