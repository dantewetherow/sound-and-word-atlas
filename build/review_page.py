"""Marks to review (1 December 2026; a second set added 21 December 2026): review.html, linked from the calls page.

On the day the path grew to 41 steps Claude wrote a hundred codes by hand for the new steps' words. They pass the mark
check, but Dante hadn't seen them. He asked for them grouped by pattern, one word leading each group, so he can rule on
the lead word and have the ruling applied to the rest. The groups are in data/review_dec1.json; the questions are here."""
import html, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
# key: (heading, the lead word, the question for a ruling)
GROUPS = [
    ("assim", "A prefix that changed to match its base", "connect", "Two circles for the doubled letter, with the seam between them: con + nect. The other choice is one bonded unit, nn, with the seam inside it."),
    ("prefix", "A prefix that kept its spelling", "pretend", "The prefix vowel is marked weak where it is said weakly (pretend, develop) and short where it is said in full (disagree, export)."),
    ("weak2", "A weak vowel in the second syllable", "kitten", "The weak vowel is bare, with a schwa. After a short vowel the doubled consonant is one boxed unit, as in rabbit."),
    ("weak1", "A weak vowel in the first syllable", "ago", "The a is bare with a schwa, alone in its syllable."),
    ("long", "Weak vowels in longer words", "company", "Each weak vowel has its schwa. In company the o is marked as saying u, as in come."),
    ("suffix", "A suffix with a seam: -al, -ous, -ible", "famous", "The e of fame drops and -ous sends the vault, with the seam before it: fam(e) + ous. The ou of -ous is one weak unit."),
    ("tisi", "ti and si before -ion", "nation", "ti is one green unit with the seam inside it: nat + ion. In vision and decision, si is green too, though it is ‘zh’ said as in measure."),
    ("silent", "Units with a silent letter", "guard", "gu, sc and gh are black-bonded units, as kn is."),
    ("chk", "ch for /k/", "echo", "ch is black-bonded when it spells /k/, and green when it spells the sound of chin."),
    ("ough", "ough and augh", "thought", "ough and augh are each one vowel unit, with no mark for which sound it is. In thorough the first o is marked as saying u."),
    ("ary", "-ary", "ordinary", "Ruled by voice on 1 December: ar is one unit, as in legendary. The i before it is weak."),
    ("greek", "Greek parts joined", "telegraph", "A seam after the first part: tele + graph, auto + graph, para + graph."),
    ("other", "Others, with nothing new in them", "limit", "Two short vowels, each with its cup. No ruling needed unless one looks wrong."),
]


def write(OUT, door_page, X):
    svg_of, LW = X["svg_of"], X["LW"]
    G = json.loads((HERE / "data" / "review_dec1.json").read_text(encoding="utf-8"))["groups"]
    codes = json.loads((HERE / "data" / "more_codes.json").read_text(encoding="utf-8"))

    def fig(w, size):
        if w not in LW.W: return ""
        return (f'<figure class="word">{svg_of(w, size, label=f"{w}, marked")}'
                f'<figcaption><code>{html.escape(codes.get(w, ""))}</code></figcaption></figure>')
    secs = []
    for key, head, lead, q in GROUPS:
        ws = [w for w in G.get(key, []) if w != lead]
        secs.append(f'<section class="about rv" id="rv-{key}"><div class="wrap"><h2>{head}</h2><p>{q}</p>'
                    f'<div class="words rrow rv-lead">{fig(lead, 64)}</div>'
                    + (f'<div class="words rrow rv-rest">{"".join(fig(w, 38) for w in ws)}</div>' if ws else "") + "</div></section>")
    # Marked since 17 December 2026 (Dante's ruling on the sheet, 21 December: "One review page with all of them,
    # grouped, to flag as I scroll"). The list is every hand code that was not in the table on 16 December, and the
    # twelve that changed, as found by comparing the two tables. Words are grouped by the family they sit in.
    import roots
    N = json.loads((HERE / "data" / "review_dec21.json").read_text(encoding="utf-8"))
    home = {}
    for R in roots.ROOTS:
        for c in R.get("clusters", []):
            for g in c["groups"]:
                for e in g: home.setdefault(e[0], R)
    by, order, loose = {}, [], []
    for w in N["added"]:
        if w not in LW.W: continue
        R = home.get(w)
        if R is None: loose.append(w); continue
        if R["slug"] not in by: by[R["slug"]] = (R, []); order.append(R["slug"])
        by[R["slug"]][1].append(w)
    order.sort(key=lambda k: -len(by[k][1]))

    def flag(w, size, extra=""):
        return (f'<figure class="word rv-f">{svg_of(w, size, label=f"{w}, marked")}'
                f'<figcaption><i>{html.escape(w)}</i>{extra}<button type="button" class="rv-w" data-w="{html.escape(w)}" aria-pressed="false">Flag</button></figcaption></figure>')
    nsecs = []
    for k in order:
        R, ws = by[k]
        nsecs.append(f'<section class="about rv rvn" id="rvn-{k}"><div class="wrap"><h2><a href="roots/{k}.html">{R["root"]}</a>, {html.escape(R["gloss"])}: {len(ws)} words</h2>'
                     f'<div class="words rrow rv-rest">{"".join(flag(w, 40) for w in ws)}</div></div></section>')
    if loose:
        nsecs.append(f'<section class="about rv rvn" id="rvn-loose"><div class="wrap"><h2>In no family: {len(loose)} words</h2>'
                     '<p>These came with the sentence passes, the drills and single entries.</p>'
                     f'<div class="words rrow rv-rest">{"".join(flag(w, 40) for w in loose)}</div></div></section>')
    ch = [w for w in N["changed"] if w in LW.W]
    if ch:
        nsecs.append(f'<section class="about rv rvn" id="rvn-changed"><div class="wrap"><h2>Changed since 16 December: {len(ch)} words</h2>'
                     '<p>Each is drawn as it is marked now. The code under it is the earlier one.</p>'
                     f'<div class="words rrow rv-rest">{"".join(flag(w, 40, f"<code>{html.escape(N['changed'][w])}</code>") for w in ch)}</div></div></section>')
    n_new = sum(len(by[k][1]) for k in order) + len(loose)
    n = sum(len(v) for v in G.values())
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow"><a href="calls.html">Calls</a> &middot; Marks to review</p>
<h1>Marks to review</h1>
<p class="lead">This page is for Dante. It holds every word that was marked by hand and that he has not checked: {n_new} marked since 17 December 2026, and {n} marked on 1 December for the new steps.</p>
<p class="sub">The words are in {len(GROUPS)} groups. One word leads each group, with the choice that was made. A ruling on the lead word goes to the rest of its group.</p>
<nav class="ph-toc" aria-label="On this page"><a href="#new">Marked since 17 December</a>{"".join(f'<a href="#rv-{k}">{h}</a>' for k, h, *_ in GROUPS)}</nav>
</div></section>
<section class="about rv" id="new"><div class="wrap"><h2>Marked since 17 December</h2>
<p>{n_new} words were marked by hand between 17 and 21 December 2026, most of them for new root families, and {len(ch)} more had their marks changed. They pass the mark check, and Dante hasn&rsquo;t seen them. They are grouped by family, the largest family first.</p>
<p>Tap a word to walk through its marks, as anywhere else. Press Flag under a word that looks wrong. The flagged words gather in the bar at the foot of the screen, where one button copies the list. The list stays in this browser until the tab is closed, and nothing is sent anywhere.</p>
<nav class="ph-toc" aria-label="Families">{"".join(f'<a href="#rvn-{k}">{by[k][0]["root"]}</a>' for k in order)}</nav>
</div></section>
{"".join(nsecs)}
<div class="rv-bar" hidden><span class="rv-n"></span> <span class="rv-list"></span> <button type="button" class="rv-copy">Copy the list</button> <button type="button" class="rv-clear">Clear</button></div>
<script>(() => {{
  const KEY = 'rv-flags'; let set = new Set();
  try {{ set = new Set(JSON.parse(sessionStorage.getItem(KEY) || '[]')); }} catch (e) {{}}
  const bar = document.querySelector('.rv-bar');
  const show = () => {{
    document.querySelectorAll('.rv-w').forEach(b => {{ const on = set.has(b.dataset.w); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.textContent = on ? 'Flagged' : 'Flag'; b.closest('.rv-f').classList.toggle('on', on); }});
    const ws = [...set].sort();
    bar.hidden = !ws.length;
    bar.querySelector('.rv-n').textContent = ws.length + (ws.length === 1 ? ' word flagged:' : ' words flagged:');
    bar.querySelector('.rv-list').textContent = ws.join(', ');
    try {{ sessionStorage.setItem(KEY, JSON.stringify(ws)); }} catch (e) {{}}
  }};
  document.addEventListener('click', e => {{
    const b = e.target.closest('.rv-w');
    if (b) {{ set.has(b.dataset.w) ? set.delete(b.dataset.w) : set.add(b.dataset.w); show(); return; }}
    if (e.target.closest('.rv-clear')) {{ set.clear(); show(); return; }}
    const c = e.target.closest('.rv-copy');
    if (c) {{ const t = [...set].sort().join(', ');
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(() => {{ c.textContent = 'Copied'; }}, () => {{ c.textContent = 'Select the list and copy it'; }});
      setTimeout(() => {{ c.textContent = 'Copy the list'; }}, 2500); }}
  }});
  show();
}})();</script>
<section class="about rv" id="dec1"><div class="wrap"><h2>Marked on 1 December</h2><p>The groups below are the earlier set, each with one lead word and the choice that was made.</p></div></section>
{"".join(secs)}"""
    door_page("review", "Marks to review · Sounds and Words, Assembled",
              "The words marked by hand on 1 December 2026, grouped by pattern, for a ruling on each group.", body)


CSS = """
/* marks to review (1 December 2026) */
.rv figcaption code { font-size: 0.68rem; color: var(--soft); white-space: normal; display: block; max-width: 22em; }
.rv-rest { gap: 18px 26px; }
/* flagging words on the review page (21 December 2026) */
.rv-w { background: none; border: 1px solid transparent; border-radius: 10px; padding: 4px 6px; cursor: pointer; color: inherit; font: inherit; }
.rv-w:hover { border-color: var(--line); }
.rv-w.on { border-color: var(--verb); background: var(--card); }
.rv-w figcaption { font-size: 0.8rem; color: var(--soft); }
.rv-w figcaption i { font-style: normal; }
.rv-w figcaption code { display: block; font-size: 0.62rem; max-width: 20em; white-space: normal; }
.rv-bar { position: sticky; bottom: 0; z-index: 5; background: var(--card); border-top: 1px solid var(--line); padding: 10px 16px; font-size: 0.9rem; }
.rv-bar .rv-list { color: var(--soft); }
.rv-bar button { margin-left: 8px; }
"""
