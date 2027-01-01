"""One record for each lesson (27 December 2026, the first piece of the redesign; see ../REDESIGN.md, Phase 1).

A lesson is a row of the lesson matrix: Step 0 in its three parts, then steps 1 to 47. What goes with a lesson was kept
in eight places, each keyed to the step in its own way. record(key) gathers all of it into one dict, so a page asks one
place for everything about a lesson.

Each lesson has a file of its own, lessons/s00_1.py to lessons/s47.py, holding a dict named LESSON. The data is being
moved into those files one field at a time, and the test for every move is that the build writes the same docs/ as
before. A field that a lesson's file holds is read from the file. What has moved so far, and what has not:

  in the lesson's file      the pages that hang from the row: studies, families, tools, notes; the name of its spelling
                            list where the list has a name of its own; for the parts of Step 0, the title, page,
                            contrast and scope line (all of these were tables in path.py until 27 December 2026); the step's title,
                            band, words, contrast, marks, kernel, parts and its page in Carney, and on some steps the move
                            and its research (these were the list of steps in data/route.json until 27 December 2026); more words and
                            contrast pairs for the step ("more", once data/more_words.json) and the UFLI lessons it lines up
                            with, by number ("ufli", once the map in data/ufli_crosswalk.json); the step's spelling
                            list ("spelling", once in step_lists.py and, for steps 1, 15 and 35, lists.py) and the
                            list's check ("spelling_check", once in checks.py); for the parts of Step 0, the lesson
                            path ("path": the guide and the stones, once in letters.py and path.py)
  path.py                   COLLECTIONS: a collection names the step it hangs from, and stays with the collections
  lists.py                  the check of step 15's list ("the-e-drops" in CHECKS), which has a shape of its own
  doors.py                  CHAPTERS (which chapter the step is in) and JUMPS (pages that jump off from it)

A key is "0.1", "0.2" or "0.3" for the parts of Step 0, and the step's number (an int) for steps 1 to 47.

Run this file to print one line for each lesson and what it still lacks:  python3 build/lesson.py
"""
import ast, copy, functools, importlib.util, pathlib

HERE = pathlib.Path(__file__).resolve().parent
PARTS0 = ["0.1", "0.2", "0.3"]                         # Step 0, in three parts
STEP_FIELDS = {"title", "band", "words_md", "marks", "kernel_md", "carney", "parts", "parts_why", "words",
               "contrast_md", "move", "research"}      # a step's own fields, once the list of steps in route.json
LIST_ORDER = (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14,      # the order the steps' lists and checks are made in, for
              27, 28, 29, 30, 31, 32,                            # step_lists.py and checks.py; page order depends on it.
              16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26,        # Steps 1, 15 and 35 are not in it: lists.py places them
              33, 34, 36, 37, 38, 39, 40, 42, 41, 43, 44, 45, 46, 47)
# Control sets for the checks: words whose spelling the lesson doesn't touch, at about the level of the list. A step's
# check names one ("control": "MID") or writes out its own. One copy, here, so a change reaches every check that names it.
CONTROL = {"EARLY": [("you", "I can see you."), ("of", "A cup of tea."), ("they", "They ran home.")],
           "MID": [("friend", "My friend is here."), ("people", "Many people came."), ("answer", "Say the answer.")],
           "LATE": [("lemon", "He cut a lemon."), ("seven", "I have seven cards."), ("river", "The river is cold.")]}
CHECK_KEYS = ("feature", "look", "taught", "transfer", "limit", "control", "invented")


@functools.lru_cache(maxsize=None)
def _file(key):
    """The lesson's own file: lessons/s00_1.py for "0.1", lessons/s09.py for step 9."""
    name = f"s00_{key[-1]}" if isinstance(key, str) else f"s{key:02d}"
    spec = importlib.util.spec_from_file_location("lessons_" + name, HERE / "lessons" / (name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.LESSON


def steps():
    """The list of steps in the shape data/route.json had: one dict for each of steps 1 to 47, with "n" first. A new
    copy each time, so a reader that changes its list changes nobody else's."""
    nums = sorted(int(f.stem[1:]) for f in (HERE / "lessons").glob("s[0-9][0-9].py"))
    return [{"n": n, **{k: copy.deepcopy(v) for k, v in _file(n).items() if k in STEP_FIELDS}} for n in nums]


def _by_step(field):
    """A lesson file field for every step that has it, keyed by the step's number as a string, in step order."""
    return {str(s["n"]): copy.deepcopy(_file(s["n"])[field]) for s in steps() if field in _file(s["n"])}


def more():
    """More words and contrast pairs, in the shape data/more_words.json had: {"9": {"pairs": [...], "words": [...]}}.
    A new copy each time."""
    return _by_step("more")


def ufli_map():
    """The UFLI lessons by step, in the shape the "map" of data/ufli_crosswalk.json had:
    {"9": {"lessons": [numbers], "note": our words}}. A new copy each time."""
    return _by_step("ufli")


STONE_KEYS = ("key", "tab", "title", "line", "show", "together", "alone", "extra", "tools", "demos")


def path_args(key):
    """A lesson's path as lesson_path.strip takes it: the guide, the stones as tuples, the label and the page section
    shown under the Guide tab. The lesson's file holds them under "path", each stone a dict (27 December 2026)."""
    P = copy.deepcopy(_file(key)["path"])
    return P["guide"], [tuple(s.get(k, "") for k in STONE_KEYS) for s in P["stones"]], P["label"], P["guide_tools"], P.get("research", "")


def spelling(n):
    """A step's spelling list as its file holds it: the arguments of step_lists.S by name, or for steps 1, 15 and 35
    the finished list that lists.py places. A new copy each time."""
    return copy.deepcopy(_file(n)["spelling"])


def spelling_check(n):
    """A step's check in the shape of an entry of checks.DATA: the seven things, in order. A new copy each time."""
    C = copy.deepcopy(_file(n)["spelling_check"])
    if isinstance(C["control"], str): C["control"] = copy.deepcopy(CONTROL[C["control"]])
    return tuple(C[k] for k in CHECK_KEYS)


def _list(v):
    """A list may be written as a string that looks like one."""
    if isinstance(v, str):
        try: v = ast.literal_eval(v)
        except Exception: v = [v] if v.strip() else []
    return list(v or [])


@functools.lru_cache(maxsize=None)
def _src():
    import path, doors, lists
    return {"path": path, "doors": doors, "slugs": {L["slug"] for L in lists.LISTS}, "checks": set(lists.CHECKS)}


def keys():
    """Every lesson's key, in teaching order."""
    return PARTS0 + [s["n"] for s in steps()]


@functools.lru_cache(maxsize=None)
def record(key):
    S = _src(); path, doors = S["path"], S["doors"]; F = _file(key)
    if isinstance(key, str):                              # a part of Step 0
        step, n = {"marks": F["marks"]}, None
        r = {"key": key, "n": None, "part": int(key[-1]), "title_md": F["title"], "href": F["href"], "chapter": 1,
             "contrast_md": F["contrast_md"], "scope": F["scope"]}
    else:
        step = F; n = key
        r = {"key": key, "n": key, "part": None, "title_md": step["title"], "href": f"steps/{key:02d}.html",
             "chapter": doors.chapter_of(key), "contrast_md": (step.get("contrast_md") or "").strip()}
    extra = copy.deepcopy(F.get("more") or {})
    slug = (F.get("list") or f"step-{n:02d}") if n else None
    r.update({
        "chapter_name": doors.CHAPTER[r["chapter"]],
        "band": step.get("band"),
        "words": _list(step.get("words")), "words_md": step.get("words_md") or "",
        "pairs": extra.get("pairs") or [], "more_words": extra.get("words") or [],
        "marks": step.get("marks") or "", "kernel_md": step.get("kernel_md") or "",
        "parts": _list(step.get("parts")), "parts_why": step.get("parts_why") or "",
        "carney": step.get("carney") or "",
        "studies": list(F.get("studies", [])),            # (href, name)
        "families": list(F.get("families", [])),          # (slug under roots/, name)
        "tools": list(F.get("tools", [])),                # (href, name): a tool page that goes with the row
        "collections": list(path.EXPLORE.get(n, [])) + list(F.get("tools", [])),   # (href, name): the row's Collections cell
        "notes": list(F.get("notes", [])),                # (href, name): teaching notes
        "jumps": sorted(p for p, at in doors.JUMPS.items() if at == n) if n else [],
        "list": slug if slug in S["slugs"] else None,     # lists/<slug>.html
        "check": slug if slug in S["checks"] else None,   # lists/<slug>-check.html
        "ufli": copy.deepcopy(F.get("ufli")),             # {"lessons": [numbers], "note": our words}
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
