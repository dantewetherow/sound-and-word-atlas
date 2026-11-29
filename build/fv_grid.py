"""The f and v grid (28 November 2026): fv-grid.html, beside From f to v in Explorations. Every f word that can turn to v
(29 words in six clusters; turf added 28 November from Upward and Davidson), by plural, verb forms, adjectives and related words, with the findings, the breaks and the
sources. First published as a private page for Dante to look at; posted here at his request the same day.

The body, with its data and script, is fv_grid_body.html: each cell is "text|note", with [f] and [v] marking the
letter, ~ for a different word spelled the same, and "-" for a gap. The page's colours come from the site's tokens:
f in the modal blue, v in the verb red. Forms are set in type, not drawn in the marks: drawing all of them would need
about 150 new codes."""
import pathlib

CSS = """
.fvg { --f: var(--modal); --v: var(--verb); --f-bg: color-mix(in srgb, var(--modal) 15%, var(--card));
  --v-bg: color-mix(in srgb, var(--verb) 15%, var(--card)); --gap: var(--line); --same: var(--subject); --panel: var(--card); }
""" + """.fvg h2 { font-family: var(--display); font-weight: 550; font-size: 1.5rem; margin: 2.2rem 0 .6rem; text-wrap: balance; }
.fvg b.f { color: var(--f); font-weight: 600; }
.fvg b.v { color: var(--v); font-weight: 600; }
.fvg .key { display: flex; flex-wrap: wrap; gap: 8px 18px; font-size: .88rem; color: var(--soft); margin: 1rem 0 0; padding: 0; list-style: none; }
.fvg .key li { display: flex; align-items: center; gap: 7px; }
.fvg .sw { display: inline-block; width: 1.5em; height: 1.1em; border-radius: 4px; border: 1px solid var(--line); }
.fvg .sw.f { background: var(--f-bg); }
.fvg .sw.v { background: var(--v-bg); }
.fvg .sw.b { background: linear-gradient(90deg, var(--f-bg) 50%, var(--v-bg) 50%); }
.fvg .sw.g { background: repeating-linear-gradient(135deg, var(--gap) 0 4px, transparent 4px 8px); }
.fvg .sw.o { border: 1.5px dashed var(--soft); }
.fvg .sw.s { outline: 2px solid var(--same); outline-offset: -2px; }
.fvg .findings { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 330px), 1fr)); gap: 14px; margin: 1rem 0 0; }
.fvg .finding { background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 14px 16px; min-width: 0; }
.fvg .finding h3 { font-family: var(--display); font-weight: 600; font-size: 1.08rem; margin: 0 0 .35rem; }
.fvg .finding p { margin: 0; font-size: .93rem; }
.fvg .controls { display: flex; flex-wrap: wrap; gap: 8px; margin: 1.6rem 0 .8rem; align-items: center; }
.fvg .controls span { font-size: .85rem; color: var(--soft); margin-right: 4px; }
.fvg .controls button { font: inherit; font-size: .88rem; padding: 6px 14px; border-radius: 999px; border: 1px solid var(--line); background: var(--panel); color: var(--ink); cursor: pointer; }
.fvg .controls button[aria-pressed="true"] { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.fvg .controls button:focus-visible { outline: 2px solid var(--f); outline-offset: 2px; }
.fvg .scroller { overflow-x: auto; border: 1px solid var(--line); border-radius: 10px; background: var(--panel); }
.fvg table { border-collapse: separate; border-spacing: 0; width: 100%; min-width: 1100px; font-size: .92rem; }
.fvg th, .fvg td { padding: 7px 9px; border-bottom: 1px solid var(--line); vertical-align: top; text-align: left; }
.fvg thead th { font-weight: 500; font-size: .78rem; letter-spacing: .06em; text-transform: uppercase; color: var(--soft); background: var(--panel); position: sticky; top: 0; z-index: 2; }
.fvg thead tr.grp th { font-family: var(--display); font-size: .95rem; letter-spacing: 0; text-transform: none; color: var(--ink); border-bottom: 0; padding-bottom: 0; }
.fvg th.word, .fvg td.word { position: sticky; left: 0; background: var(--panel); z-index: 1; font-family: var(--display); font-size: 1.05rem; font-weight: 600; min-width: 6.5em; }
.fvg thead th.word { z-index: 3; }
.fvg tr.cluster td { background: var(--paper); font-family: var(--body); font-size: .9rem; color: var(--ink); padding: 12px 10px 8px; border-bottom: 1px solid var(--line); }
.fvg tr.cluster td b { font-family: var(--display); font-size: 1.02rem; font-weight: 600; margin-right: 6px; }
.fvg td.c { min-width: 6.2em; }
.fvg .cell { display: block; padding: 3px 6px; border-radius: 5px; margin: 0 0 3px; }
.fvg .cell.f { background: var(--f-bg); }
.fvg .cell.v { background: var(--v-bg); }
.fvg .cell.b { background: linear-gradient(90deg, var(--f-bg) 50%, var(--v-bg) 50%); }
.fvg .cell.g { background: repeating-linear-gradient(135deg, var(--gap) 0 4px, transparent 4px 8px); color: var(--soft); }
.fvg .cell.o { outline: 1.5px dashed var(--soft); outline-offset: -1.5px; }
.fvg .cell.same { box-shadow: inset 0 0 0 2px var(--same); }
.fvg .note { display: block; font-size: .76rem; color: var(--soft); line-height: 1.3; margin-top: 2px; }
.fvg .hide-notes .note { display: none; }
.fvg .dim .cell { opacity: .18; }
.fvg .dim .cell.hit { opacity: 1; }
.fvg .breaks { display: grid; gap: 10px; margin: .8rem 0 0; padding: 0; list-style: none; }
.fvg .breaks li { background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 10px 14px; max-width: 80ch; }
.fvg .breaks li strong { font-family: var(--display); font-weight: 600; }
.fvg .fvg-src { font-size: .85rem; color: var(--soft); }
.fvg .fvg-src a { color: var(--f); }
.fvg .cell { transition: opacity .2s; }"""


def write(door_page):
    body = (pathlib.Path(__file__).resolve().parent / "fv_grid_body.html").read_text(encoding="utf-8")
    door_page("fv-grid", "The f and v grid · Sounds and Words, Assembled",
              "Every English f word that can turn to v, by plural, verb forms, adjectives and related words: the clusters, the gaps and where the pattern breaks.",
              f"""<style>{CSS}</style>
<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explorations.html">Explorations</a> &middot; <a href="fv.html">From f to v</a></p>
<h1>The f and v grid</h1>
<p class="lead">Every English word whose f can turn to v, by the forms it takes: plural, verb, adjectives and related words.</p>
<p class="sub">Each cell shows its f or v. Blue is f, said without voice; red is v, said with it.</p>
</div></section>
<section class="about"><div class="wrap fvg">
{body}
</div></section>""")
