"""Marks to review (1 December 2026): review.html, linked from the calls page.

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
    n = sum(len(v) for v in G.values())
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow"><a href="calls.html">Calls</a> &middot; Marks to review</p>
<h1>Marks to review</h1>
<p class="lead">{n} words were marked by hand on 1 December 2026 for the new steps. They pass the mark check, and Dante hasn&rsquo;t ruled on them yet.</p>
<p class="sub">The words are in {len(GROUPS)} groups. One word leads each group, with the choice that was made. A ruling on the lead word goes to the rest of its group.</p>
<nav class="ph-toc" aria-label="On this page">{"".join(f'<a href="#rv-{k}">{h}</a>' for k, h, *_ in GROUPS)}</nav>
</div></section>
{"".join(secs)}"""
    door_page("review", "Marks to review · Sounds and Words, Assembled",
              "The words marked by hand on 1 December 2026, grouped by pattern, for a ruling on each group.", body)


CSS = """
/* marks to review (1 December 2026) */
.rv figcaption code { font-size: 0.68rem; color: var(--soft); white-space: normal; display: block; max-width: 22em; }
.rv-rest { gap: 18px 26px; }
"""
