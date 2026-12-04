"""The tracker and the starting-step sheets (1 December 2026): tracker.html, placement.html and
downloads/legomorphics-tracker.xlsx.

Dante asked for a spreadsheet a teacher keeps on their own computer: each learner's reading step and spelling step, side
by side, so the gap between them shows. Nothing about a learner goes on the site, so the file is a download with an empty
roster. Its Steps sheet lists every step with links to its page, list, check and drills, and is written again whenever
the steps or lists change (the file is only rewritten when that data changes, so a build doesn't touch it otherwise).

placement.html is the paper way to find a starting step: a reading ladder (three words a step, read aloud to the
teacher) and a spelling ladder (two words a step, dictated). Both stop at the first step with two misses. They are ours
and untested with learners: they give a place to start, not a score."""
import hashlib, html, json, pathlib, re

SITE = "https://legomorphics.ca/"
FILE = "downloads/legomorphics-tracker.xlsx"


def _rank(w, n):
    """0 if the word needs step n, 1 if it needs only earlier steps, 2 if it needs a later one or is learned by heart."""
    import coverage, legomorphic_words as LW
    try: need = coverage._needs(w, LW.parse(w), "route")
    except Exception: return 1
    if need is None: return 2
    top = max(need) if need else 1
    return 0 if top == n else 1 if top < n else 2


def _rows(X):
    import lists, checks
    by_n = {}
    for L in lists.LISTS:
        if L.get("group") == "step":
            try: by_n[int(L["n"])] = L
            except Exception: pass
    rows, used = [], set()
    for s in X["STEPS"]:
        n = int(s["n"]); L = by_n.get(n)
        # three words to read: the step's own, none a single letter, none already on a lower row
        # (3 December 2026) a word that needs this step comes first, so a miss says something about the step; a word that
        # needs a later step, or is learned by heart, comes last
        cand = [w for w in s["words"] if re.fullmatch(r"[a-z]+['’]?[a-z]+", w)]
        cand += [w for w in (html.unescape(r[0]) for r in (L["words"] if L else [])) if re.fullmatch(r"[a-z]+['’]?[a-z]+", w) and w not in cand]
        cand.sort(key=lambda w: _rank(w, n))
        read = [w for w in cand if w not in used][:3]
        read += [w for w in cand if w not in read][:3 - len(read)]
        used |= set(read)
        rows.append({"n": n, "band": s["band"], "title": re.sub(r"\*", "", s["title"]), "step": f"steps/{n:02d}.html",
                     "list": f"lists/{L['slug']}.html" if L else "", "check": f"lists/{L['slug']}-check.html" if L and L["slug"] in checks.DATA else "",
                     "drill": f"word-drill.html#step-{n}", "spell": f"spelling-drill.html#step-{n}" if L else "",
                     "read": read,
                     "dictate": sorted([(html.unescape(r[0]), html.unescape(re.sub(r"<[^>]+>", "", r[-1]))) for r in (L["words"] if L else [])
                                        if re.fullmatch(r"[a-z]+(?:’[a-z]+)?", html.unescape(r[0])) and r[-1]], key=lambda x: _rank(x[0], n))[:2]})
    return rows


def _xlsx(rows, path):
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    wb = Workbook(); ws = wb.active; ws.title = "Learners"
    head = ["Learner", "Reading step", "Reading: working on", "Spelling step", "Spelling: working on", "Gap (reading minus spelling)", "Date checked", "Notes"]
    ws.append(head)
    N = len(rows)
    for r in range(2, 42):
        ws.cell(r, 3, f'=IF(B{r}="","",IFERROR(VLOOKUP(B{r},Steps!$A$2:$C${N + 1},3,FALSE),""))')
        ws.cell(r, 5, f'=IF(D{r}="","",IFERROR(VLOOKUP(D{r},Steps!$A$2:$C${N + 1},3,FALSE),""))')
        ws.cell(r, 6, f'=IF(OR(B{r}="",D{r}=""),"",B{r}-D{r})')
        ws.cell(r, 7).number_format = "yyyy-mm-dd"
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2=str(N), allow_blank=True, showErrorMessage=True,
                        errorTitle="Step", error=f"Type a step number from 1 to {N}.")
    ws.add_data_validation(dv); dv.add("B2:B41"); dv.add("D2:D41")
    for c, w in zip("ABCDEFGH", (22, 13, 38, 13, 38, 16, 14, 40)): ws.column_dimensions[c].width = w
    st = wb.create_sheet("Steps")
    st.append(["Step", "Band", "What it teaches", "Step page", "Spelling list", "Check", "Word drill", "Spelling drill"])
    for x in rows:
        st.append([x["n"], x["band"], x["title"]] + ["" for _ in range(5)])
        r = st.max_row
        for c, (key, label) in enumerate((("step", "Step page"), ("list", "List"), ("check", "Check"), ("drill", "Word drill"), ("spell", "Spelling drill")), 4):
            if x[key]:
                cell = st.cell(r, c, label); cell.hyperlink = SITE + x[key]; cell.font = Font(color="1F4E79", underline="single")
    for c, w in zip("ABCDEFGH", (7, 24, 46, 12, 10, 10, 12, 15)): st.column_dimensions[c].width = w
    rm = wb.create_sheet("Read me")
    for line in ["Sounds and Words, Assembled: reading and spelling tracker",
                 "",
                 "This file is yours. Keep it on your own computer. Nothing in it goes to the website.",
                 "",
                 "Learners sheet: one row for each learner.",
                 "Reading step: the step whose words the learner is reading now. Listen to them read, or use the reading ladder on the site.",
                 "Spelling step: the step whose list the learner is spelling now. Use the spelling drill's finder, or the spelling ladder on the site.",
                 "The two 'working on' columns and the gap fill in by themselves.",
                 "A gap of 5 means the learner reads five steps ahead of where they spell.",
                 "",
                 "Steps sheet: every step, with links to its page, spelling list, check and drills. It is for looking things up.",
                 "When new steps or lists are added to the site, download the file again and copy your Learners rows into it.",
                 "",
                 "The ladders and the finder are ours and have not been tested with learners. They give a place to start, not a score.",
                 SITE + "tracker.html"]:
        rm.append([line])
    rm.column_dimensions["A"].width = 110; rm["A1"].font = Font(bold=True, size=13)
    for s in (ws, st):
        for cell in s[1]:
            cell.font = Font(bold=True); cell.fill = PatternFill("solid", fgColor="EDE5D3"); cell.alignment = Alignment(wrap_text=True, vertical="top")
        s.freeze_panes = "B2" if s is ws else "A2"
    wb.save(path)


def write(OUT, door_page, X):
    rows = _rows(X)
    sig = hashlib.sha256(json.dumps([[x["n"], x["band"], x["title"], x["list"], x["check"], x["spell"]] for x in rows]).encode()).hexdigest()
    out = pathlib.Path(OUT) / FILE; out.parent.mkdir(exist_ok=True)
    sigf = out.with_suffix(".sha")
    if not out.exists() or not sigf.exists() or sigf.read_text().strip() != sig:
        _xlsx(rows, out); sigf.write_text(sig + "\n")

    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="progressions.html">Steps</a> &middot; Tracker</p>
<h1>A tracker for reading and spelling</h1>
<p class="lead">A spreadsheet you keep on your own computer: each learner&rsquo;s reading step and spelling step, side by side.</p>
<p><a class="btn" href="{FILE}" download>Download the tracker (Excel)</a></p>
</div></section>
<section class="about"><div class="wrap">
<h2>What is in it</h2>
<p>The <b>Learners</b> sheet has a row for each learner. You type two numbers: the step they are reading at and the step they are spelling at. The sheet fills in what each step teaches, and the gap between the two.</p>
<p>The <b>Steps</b> sheet lists all {len(rows)} steps, each with links to its page, spelling list, check and drills.</p>
<p>The file stays with you. This site takes no names and stores nothing about a learner.</p>
<h2>Where the two numbers come from</h2>
<h3>Reading</h3>
<p>Listen to the learner read a step&rsquo;s words on its page or in <a href="word-drill.html">the word drill</a>. To find where to begin, use the reading ladder on <a href="placement.html">Finding a starting step</a>.</p>
<h3>Spelling</h3>
<p><a href="spelling-drill.html">The spelling drill</a> has a finder: the learner takes it, then shows you the result. There is a paper version on <a href="placement.html">Finding a starting step</a>. After that, each list&rsquo;s check says when to move on.</p>
<h2>When the site adds steps or lists</h2>
<p>The Steps sheet is written again whenever a step or a list changes. Download the file again and copy your Learners rows into it.</p>
<p class="sub">The ladders and the finder are ours, and they haven&rsquo;t been tested with learners. They give a place to start, not a score.</p>
</div></section>"""
    door_page("tracker", "Tracker · Sounds and Words, Assembled",
              "A spreadsheet to download and keep: each learner's reading step and spelling step, with every step's list, check and drills linked.", body)

    read_rows = "".join(f'<tr><th>{x["n"]}</th><td>{"</td><td>".join(html.escape(w) for w in x["read"])}</td><td class="pl-box"></td></tr>' for x in rows if len(x["read"]) == 3)
    spell_rows = "".join(f'<tr><th>{x["n"]}</th><td>' + "</td><td>".join(f'<b>{html.escape(w)}</b> <span>{html.escape(s)}</span>' for w, s in x["dictate"]) + '</td><td class="pl-box"></td></tr>'
                         for x in rows if len(x["dictate"]) == 2)
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="progressions.html">Steps</a> &middot; Finding a starting step</p>
<h1>Finding a starting step</h1>
<p class="lead">Two short ladders, one for reading and one for spelling. Each climbs the steps until the learner misses twice at one step.</p>
<nav class="ph-toc" aria-label="On this page"><a href="#how">How to use them</a><a href="#read">Reading ladder</a><a href="#spell">Spelling ladder</a></nav>
</div></section>
<section class="about" id="how"><div class="wrap">
<h2>How to use them</h2>
<h3>Reading</h3>
<p>The learner reads each row aloud from the reading ladder. Tick the box when all three words are read. Stop at the first step where two words are misread. Reading starts at that step.</p>
<h3>Spelling</h3>
<p>Say each word, then its sentence, then the word again. The learner writes it. Stop at the first step where both words are misspelled. Spelling starts at that step. <a href="spelling-drill.html">The spelling drill</a> does the same on a screen, with a third word when one is missed.</p>
<p>Write the two steps in <a href="tracker.html">the tracker</a>. A learner often reads several steps ahead of where they spell. Teach each from its own step: a learner who reads to step 30 and spells to step 12 starts on the spelling list and check for step 12.</p>
<p class="sub">The ladders are ours, and they haven&rsquo;t been tested with learners. They give a place to start, not a score or a level. Trust what you see in the first week over what the ladder said.</p>
<p><button type="button" class="btn" onclick="window.print()">Print the ladders</button></p>
</div></section>
<section class="about pl" id="read"><div class="wrap">
<h2>Reading ladder</h2>
<table class="pl-t pl-read"><thead><tr><th>Step</th><th colspan="3">Read across</th><th>Read</th></tr></thead><tbody>{read_rows}</tbody></table>
</div></section>
<section class="about pl" id="spell"><div class="wrap">
<h2>Spelling ladder</h2>
<p class="sub">For the teacher to read aloud. The learner writes on paper and doesn&rsquo;t see this page.</p>
<table class="pl-t pl-spell"><thead><tr><th>Step</th><th colspan="2">Say the word, the sentence, the word</th><th>Spelled</th></tr></thead><tbody>{spell_rows}</tbody></table>
</div></section>"""
    door_page("placement", "Finding a starting step · Sounds and Words, Assembled",
              "A reading ladder and a spelling ladder to print: a few words from each step, to find where a learner should start.", body)


CSS = """
/* the starting-step ladders (1 December 2026) */
.pl-t { border-collapse: collapse; width: 100%; max-width: 52rem; }
.pl-t th, .pl-t td { border-bottom: 1px solid var(--line); padding: 7px 12px 7px 0; text-align: left; vertical-align: baseline; }
.pl-t tbody th { font-weight: 600; color: var(--soft); width: 3em; }
.pl-read td { font-size: 1.5rem; }
.pl-spell td span { color: var(--soft); font-size: 0.92rem; display: block; }
.pl-box { width: 2.2em; } .pl-box::after { content: ""; display: inline-block; width: 1.1em; height: 1.1em; border: 1.5px solid var(--ink); border-radius: 3px; vertical-align: middle; }
@media print { .pl { break-before: page; } .pl-t tr { break-inside: avoid; } .pl-read td { font-size: 20pt; } }
"""
