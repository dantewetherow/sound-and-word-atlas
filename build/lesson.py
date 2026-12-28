"""One record for each lesson (27 December 2026, the first piece of the redesign; see ../REDESIGN.md, Phase 1).

A lesson is a row of the lesson matrix: Step 0 in its three parts, then steps 1 to 47. What goes with a lesson was kept
in eight places, each keyed to the step in its own way:

  data/route.json           the step's title, words, contrast, marks, parts and its page in Carney
  data/more_words.json      more words and contrast pairs for the step
  path.py                   ABC, STUDY, FAMILY, COLLECTIONS, TOOLS, NOTES, SPELL: the pages that hang from the row
  step_lists.py, lists.py   the step's spelling list
  checks.py                 the list's check
  doors.py                  CHAPTERS (which chapter the step is in) and JUMPS (pages that jump off from it)
  data/ufli_crosswalk.json  the UFLI lessons the step lines up with, by number

record(key) gathers all of it into one dict, so a page asks one place for everything about a lesson. Nothing is stored
here yet: the eight places still hold the data and this module only reads them. Moving the storage is a later change,
and the test for every change in Phase 1 is that the build writes the same docs/ as before.

A key is "0.1", "0.2" or "0.3" for the parts of Step 0, and the step's number (an int) for steps 1 to 47.

Run this file to print one line for each lesson and what it still lacks:  python3 build/lesson.py
"""
import ast, functools, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
PART = {"A": "0.1", "B": "0.2", "C": "0.3"}            # path.py still keys Step 0's parts by their old letters


def _json(name):
    return json.loads((HERE / "data" / name).read_text(encoding="utf-8"))


def _list(v):
    """route.json writes some lists as a string that looks like one."""
    if isinstance(v, str):
        try: v = ast.literal_eval(v)
        except Exception: v = [v] if v.strip() else []
    return list(v or [])


@functools.lru_cache(maxsize=None)
def _src():
    import path, doors, lists
    return {"route": _json("route.json"), "more": _json("more_words.json"), "ufli": _json("ufli_crosswalk.json")["map"],
            "path": path, "doors": doors, "slugs": {L["slug"] for L in lists.LISTS}, "checks": set(lists.CHECKS)}


def keys():
    """Every lesson's key, in teaching order."""
    return list(PART.values()) + [s["n"] for s in _src()["route"]["steps"]]


@functools.lru_cache(maxsize=None)
def record(key):
    S = _src(); path, doors = S["path"], S["doors"]
    if isinstance(key, str):                              # a part of Step 0
        old = next(k for k, v in PART.items() if v == key)
        _, href, title, contrast = next(a for a in path.ABC if a[0] == old)
        step, n, pk = {}, None, old
        r = {"key": key, "n": None, "part": int(key[-1]), "title_md": title, "href": href, "chapter": 1, "contrast_md": contrast}
    else:
        step = next(s for s in S["route"]["steps"] if s["n"] == key); n = pk = key
        r = {"key": key, "n": key, "part": None, "title_md": step["title"], "href": f"steps/{key:02d}.html",
             "chapter": doors.chapter_of(key), "contrast_md": (step.get("contrast_md") or "").strip()}
    more = S["more"].get(str(n)) or {}
    slug = (path.SPELL.get(n) or f"step-{n:02d}") if n else None
    r.update({
        "chapter_name": doors.CHAPTER[r["chapter"]],
        "band": step.get("band"),
        "words": _list(step.get("words")), "words_md": step.get("words_md") or "",
        "pairs": more.get("pairs") or [], "more_words": more.get("words") or [],
        "marks": step.get("marks") or "", "kernel_md": step.get("kernel_md") or "",
        "parts": _list(step.get("parts")), "parts_why": step.get("parts_why") or "",
        "carney": step.get("carney") or "",
        "studies": list(path.STUDY.get(pk, [])),          # (href, name)
        "families": list(path.FAMILY.get(pk, [])),        # (slug under roots/, name)
        "collections": list(path.EXPLORE.get(pk, [])),    # (href, name): collections and tools that hang from the row
        "notes": list(path.NOTES.get(pk, [])),            # (href, name): teaching notes
        "jumps": sorted(p for p, at in doors.JUMPS.items() if at == n) if n else [],
        "list": slug if slug in S["slugs"] else None,     # lists/<slug>.html
        "check": slug if slug in S["checks"] else None,   # lists/<slug>-check.html
        "ufli": S["ufli"].get(str(n)),                    # {"lessons": [numbers], "note": our words}
    })
    return r


def all():
    return [record(k) for k in keys()]


if __name__ == "__main__":
    lack = lambda r: [w for w, v in (("contrast", r["contrast_md"] or r["pairs"]), ("study", r["studies"]), ("list", r["list"]), ("check", r["check"]),
                                    ("family", r["families"]), ("collection", r["collections"]), ("notes", r["notes"]), ("UFLI", r["ufli"] or not r["n"])) if not v]
    for r in all():
        print(f'{str(r["key"]):>4}  {r["title_md"].replace("*", ""):<34} ch {r["chapter"]}  words {len(r["words"]):>2}  lacks: {", ".join(lack(r)) or "nothing"}')
    rs = all(); print(f'{len(rs)} lessons | with a list {sum(1 for r in rs if r["list"])} | with a check {sum(1 for r in rs if r["check"])} | '
                      f'a list and no check: {[r["key"] for r in rs if r["list"] and not r["check"]] or "none"}')
