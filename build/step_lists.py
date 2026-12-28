"""A spelling list for every step and every family (12 November 2026), in the shape of the model lists in lists.py.

A step's list holds the step's words, or its pattern's commonest words where the step has few, each with a sentence; the
step's contrast; a column to build the words (from sounds, or from a sum where the step has parts); sentences to
complete; and a check of words that aren't on the list, the last of them where the step's idea stops. A family's list
takes its word sums from the family itself (roots.py), so they can't drift apart. The Carney references come from the
step (its file in lessons/), the family's sources from the family.

A step's list is kept in the step's file in lessons/ ("spelling", since 27 December 2026); a family's is written here.
Steps 1, 15 and 35 already had lists (open-or-closed, the-e-drops, this-that-then), and the hap family had one:
lists.py places those, and they are counted in. Sentences are short and use words learners already say."""
import html, json, pathlib, re

import lesson

ROUTE = json.loads((pathlib.Path(__file__).parent / "data" / "route.json").read_text())
ROUTE["steps"] = lesson.steps()
STEPS = {s["n"]: s for s in ROUTE["steps"]}
HAVE = {1: "open-or-closed", 15: "the-e-drops", 35: "this-that-then"}      # steps whose list is a model in lists.py


def _md(s):
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", s or "")


def S(n, principle, words, contrast, build, use, check, notes, build_h="Build it", listen=None, more_links=()):
    st = STEPS[n]
    title = st["title"].replace("*", "")
    ws = [w for w, _, _ in words]
    return {
        "slug": f"step-{n:02d}", "group": "step", "n": n,
        "title": f"Step {n}: {title}", "kind": "A step&rsquo;s pattern",
        "principle": principle, "words": words, "contrast": contrast, "listen": listen, "build_h": build_h,
        "build": build, "use": use, "check": check, "notes": notes,
        "links": [(f"Step {n}", f"steps/{n:02d}.html", _md(st["title"]).lower() + ", on the path")] + list(more_links),
        "source": "Edward Carney, <i>A Survey of English Spelling</i> (1994): " + _md(st.get("carney", "")) + ".",
        "desc": html.unescape(f"A spelling list for step {n}, {title}: {', '.join(ws)}, with a contrast, words to build, sentences and a check."),
    }



def short_src(t):
    """A family source as a short name: Watkins 1985, aug-1; Wiktionary, author (the detail stays on the family page)."""
    t = t.replace("Calvert Watkins, ed., <i>The American Heritage Dictionary of Indo-European Roots</i> (Houghton Mifflin, 1985)", "Watkins 1985")
    t = t.replace("Calvert Watkins, <i>The American Heritage Dictionary of Indo-European Roots</i>, 3rd ed. (Houghton Mifflin Harcourt, 2011)", "Watkins 2011")
    return t.split(":")[0].split(" (Linguistics")[0]

L = []

for n in lesson.LIST_ORDER:             # each step's list is in its file in lessons/
    L.append(S(n, **lesson.spelling(n)))

# ------------------------------------------------------------------ the families
def _sums(slug):
    """Each word of a family (not its debated words), with its parts as a sum, from roots.py."""
    import roots
    R = next(r for r in roots.ROOTS if r["slug"] == slug)
    out = {}
    for c in R["clusters"]:
        for g in c["groups"]:
            for w, parts, *_ in g:
                out[w] = " + ".join(p.strip("-") for p in parts) if parts else ""
    return R, out


def F(slug, principle, words, contrast, build, use, check, notes):
    R, sums = _sums(slug)
    for w, _ in words:
        assert w in sums, (slug, w)                         # a family's list holds the family's own words
    rows = [(w, sums[w], sent) for w, sent in words]
    cw = [(w, sums.get(w, ""), "") for w in contrast[1]]
    return {
        "slug": f"family-{slug}", "group": "family", "root": R["title"],
        "title": f"{R['name']} ({R['spell_line']}): " + ", ".join(w for w, _ in words[:4]), "kind": "One root, many words",
        "principle": principle, "words": rows, "contrast": (contrast[0], cw), "listen": None, "build_h": "Build it",
        "build": build, "use": use, "check": check, "notes": notes,
        "links": [(f"The family page, {R['title']}", f"roots/{slug}.html", "every word, how they came into English, and the lessons")],
        "source": "; ".join((f'<a href="{u}">{short_src(t)}</a>' if u else short_src(t)) for t, u in R["sources"][:2]) + ".",
        "desc": f"A spelling list for the family {R['title']}: " + ", ".join(w for w, _ in words) + ".",
    }


L.append(F("leg", "One root, three spellings: <b>leg</b> (<i>legend</i>), <b>lect</b> (<i>collect</i>) and <b>lig</b> (<i>eligible</i>). Each means to gather, to choose or to read.",
    [("legend", "We read a legend about a dragon."), ("legible", "Make your writing legible."), ("collect", "I collect stamps."), ("select", "Select a book."),
     ("election", "The class held an election."), ("lecture", "The scientist gave a lecture."), ("eligible", "Who is eligible to play?"), ("intelligent", "Dogs are intelligent.")],
    ("The base keeps its spelling when <i>-ion</i> joins: lect + ion.", ["collect", "collection", "select", "selection"]),
    ["col + lect + ion", "se + lect + ive", "e + lect + or", "il + leg + ible", "neg + lect", "dia + logue"],
    [("I keep my rocks in a", "col + lect + ion", "."), ("Please", "se + lect", "a colour."), ("Who won the", "e + lect + ion", "?"), ("Neat writing is", "leg + ible", ".")],
    [("re + col + lect", "recollect"), ("neg + lect + ful", "neglectful"), ("dia + lect", "dialect"), ("log + ic", "logic")],
    ["Collect has two l&rsquo;s because the prefix <i>con-</i> became <i>col-</i> before the l of lect. Each part brings its own.",
     "The check ends with <i>logic</i>: the same root, from Greek, spelled log (Watkins 2011)."]))

L.append(F("deuk", "One root, to lead, with two spellings: <b>duce</b> for the verb (<i>produce</i>) and <b>duct</b> before an ending (<i>production</i>).",
    [("produce", "Farms produce food."), ("product", "This product is new."), ("production", "The school play was a big production."), ("reduce", "Reduce your speed."),
     ("reduction", "The price had a reduction."), ("introduce", "Introduce your friend."), ("introduction", "Read the introduction."), ("conductor", "The conductor waved.")],
    ("<i>duce</i> for the verb, <i>duct</i> before <i>-ion</i>.", ["reduce", "reduction", "introduce", "introduction"]),
    ["pro + duce", "pro + duct + ion", "re + duce", "re + duct + ion", "con + duct + or", "e + duc + ate"],
    [("Bees", "pro + duce", "honey."), ("Read the", "intro + duct + ion", "first."), ("The", "con + duct + or", "led the band."), ("We need to", "re + duce", "waste.")],
    [("de + duct", "deduct"), ("pro + duc(e) + er", "producer"), ("e + duc + at(e) + ion", "education"), ("con + duct", "conduct")],
    ["The verb drops its e before <i>-er</i> (<i>producer</i>) and takes <i>duct</i> before <i>-ion</i> (<i>production</i>).",
     "The check ends with <i>conduct</i>, a noun and a verb with one spelling: CONduct, conDUCT. The stress moves; the spelling doesn&rsquo;t."]))

# Flow (*pleu-), 24 December 2026: the list for the first lesson path (lesson_path.py). Sentences ours, by hand, unreviewed.
L.append(F("pleu", "Six bases from one old root that meant to flow: <b>flow</b>, <b>flood</b>, <b>float</b>, <b>fleet</b>, <b>fly</b> and <b>flight</b>. Each base keeps its spelling when a part is added.",
    [("flow", "Rivers flow to the sea."), ("flowing", "The creek is flowing fast."), ("overflow", "The tub will overflow."), ("flood", "A flood came after the rain."),
     ("float", "Corks float on water."), ("fleet", "The fleet sails at dawn."), ("fly", "Geese fly south in the fall."), ("flight", "The flight was late.")],
    ("Each base has its own vowel spelling: <i>ow</i>, <i>oo</i>, <i>oa</i>, <i>ee</i>.", ["flow", "flood", "float", "fleet"]),
    ["flow + ing", "over + flow", "flood + ed", "a + float", "fleet + ing", "fly + ing"],
    [("The creek is", "flow + ing", "fast."), ("The sink may", "over + flow", "."), ("The street", "flood + ed", "last spring."), ("The raft stayed", "a + float", ".")],
    [("flow + s", "flows"), ("flood + s", "floods"), ("float + ing", "floating"), ("fleet + s", "fleets")],
    ["Each base keeps its spelling when a part is added, and the added part keeps its own.",
     "The separate check page uses words that are not in the list, built on the same bases."]))

L.append(F("sem", "<b>*sem-</b> means one, as one, together (Watkins 2011). Its Latin spellings are <b>simil</b> (like), <b>semble</b> (together) and <b>sim</b> (<i>simple</i>); its Greek one is <b>homo</b> (the same).",
    [("similar", "Your hats are similar."), ("similarity", "There is a similarity between them."), ("assemble", "Assemble the robot."), ("resemble", "You resemble your dad."),
     ("resemblance", "I see the resemblance."), ("simple", "The game is simple."), ("homophone", "<i>Two</i> and <i>too</i> are homophones."), ("assimilate", "Some prefixes assimilate to the letter after them.")],
    ("<i>as-</i> before s doubles the s: as + semble, as + simil + ate.", ["assemble", "resemble"]),
    ["as + semble", "re + semble", "simil + ar + ity", "dis + simil + ar", "homo + phone", "as + simil + ate"],
    [("Your bikes look", "simil + ar", "."), ("Let&rsquo;s", "as + semble", "the puzzle."), ("Twins", "re + semble", "each other."), ("It&rsquo;s a", "sim + ple", "recipe.")],
    [("en + semble", "ensemble"), ("simul + at(e) + ion", "simulation"), ("homo + graph", "homograph"), ("homo + nym", "homonym")],
    ["<i>Assimilate</i> names the very thing its spelling shows: <i>ad-</i> became <i>as-</i> to match the s after it.",
     "The check ends with <i>homonym</i>: Greek <i>homo</i>, the same, with <i>nym</i>, a name (Watkins 2011). <i>Same</i>, from Old Norse, and <i>some</i>, from Old English, have no parts to build."]))

L.append(F("med", "<b>*med-</b> means to measure, to take fitting steps. Its spellings are <b>mod</b> (a measure, a manner: <i>mode</i>, <i>accommodate</i>) and <b>med</b> (to treat: <i>medical</i>).",
    [("mode", "Put the phone in quiet mode."), ("model", "We built a model plane."), ("modern", "A modern house."), ("module", "Finish the first module."),
     ("medical", "She needs medical help."), ("medicine", "Take your medicine."), ("accommodate", "The cabin can accommodate six people."), ("accommodation", "We found accommodation by the lake.")],
    ("Two c&rsquo;s and two m&rsquo;s: ac + com + mod(e). Each prefix brings its own.", ["accommodate", "accommodation"]),
    ["ac + com + mod + ate", "mod + ule", "med + ic + al", "com + mod + ity", "com + mode", "med + ic + ate"],
    [("Can the van", "ac + com + mod + ate", "us all?"), ("See a doctor for", "med + ic + al", "help."), ("We finished the last", "mod + ule", "."), ("Switch to night", "mode", ".")],
    [("mod(e) + al", "modal"), ("med + ic + at(e) + ion", "medication"), ("mod + ul(e) + ate", "modulate"), ("mod + ul(e) + ar", "modular")],
    ["<i>Accommodate</i> is one of the most misspelled words in English. Its sum fixes it: ac + com + mod + ate, so two c&rsquo;s and two m&rsquo;s.",
     "The check ends with <i>modular</i>: the e of <i>module</i> drops before <i>-ar</i>, as it does before <i>-ate</i>. English&rsquo;s own word from the root, <i>must</i>, has no parts to build."]))

L.append(F("leuk", "<b>*leuk-</b> means light. Its Latin spellings are <b>lustr</b> (<i>illustrate</i>), <b>lumin</b> (<i>illuminate</i>), <b>luc</b> (<i>lucid</i>) and <b>lun</b> (<i>lunar</i>). Old English gave <b>light</b> (Watkins 2011).",
    [("illustrate", "Illustrate your story."), ("illustration", "Look at the illustration."), ("illuminate", "Lamps illuminate the street."), ("lucid", "Give a lucid answer."),
     ("translucent", "The glass is translucent."), ("lunar", "We watched a lunar eclipse."), ("light", "Turn on the light."), ("lighten", "Lighten the colour.")],
    ("Two l&rsquo;s in both: il + lustr, il + lumin.", ["illustrate", "illuminate"]),
    ["il + lustr + ate", "il + lustr + at(e) + ion", "il + lumin + ate", "trans + luc + ent", "il + lustr + ious", "light + en"],
    [("Can you", "il + lustr + ate", "the poem?"), ("A", "lun + ar", "rover drove on the moon."), ("Candles", "il + lumin + ate", "the room."), ("Frosted glass is", "trans + luc + ent", ".")],
    [("lumin + ous", "luminous"), ("e + luc + id + ate", "elucidate"), ("il + lumin + at(e) + ion", "illumination"), ("light + en + ing", "lightening")],
    ["In <i>illustrate</i> the prefix is <i>in-</i>, in, into, written <i>il-</i> before l; in <i>illegal</i> it means not. Two prefixes, spelled alike.",
     "The check ends with <i>lightening</i>, making lighter. <i>Lightning</i>, the flash, is the same family with no e. The <i>light</i> that means not heavy sounds the same and comes from another root."]))

L.append(F("per", "<b>*per-</b> means to try, to risk. Its Latin spellings are <b>peri</b> (<i>experiment</i>, <i>experience</i>), <b>pert</b> (<i>expert</i>) and <b>peril</b>. Its Greek spelling is <b>pir</b> (<i>empirical</i>). Old English gave <b>fear</b> (Watkins 2011).",
    [("experiment", "We did an experiment with ice."), ("experimental", "The plane is experimental."), ("experience", "Camp was a good experience."),
     ("experienced", "He is an experienced pilot."), ("expert", "Ask an expert."), ("expertise", "We need her expertise."),
     ("perilous", "The path up the hill was perilous."), ("empirical", "Science needs empirical tests.")],
    ("One spelling, two sounds: <i>per</i> is closed in experiment, <i>pe</i> is open in experience.", ["experiment", "experience"]),
    ["ex + peri + ment", "ex + peri + ence", "ex + pert", "peril + ous", "ex + peri + ment + al", "em + pir + ic + al"],
    [("We set up an", "ex + peri + ment", "with magnets."), ("Ask an", "ex + pert", "."), ("Crossing the ice was", "peril + ous", "."), ("Travel is a great", "ex + peri + ence", ".")],
    [("ex + peri + ment + ation", "experimentation"), ("ex + peri + ent + ial", "experiential"), ("ex + pert + ise", "expertise"), ("fear + ful", "fearful")],
    ["<i>Experiential</i> has a t where <i>experience</i> has a c: <i>-ence</i> and <i>-ential</i>, as in <i>essence</i> and <i>essential</i>.",
     "The check ends with <i>fearful</i>: the same root, from Old English (Watkins 2011)."]))

L.append(F("sign", "<b>sign</b> means a mark. Its g is silent in <i>sign</i>, <i>design</i> and <i>assign</i>, and said in <i>signal</i>, <i>signature</i> and <i>signify</i>. The spelling keeps it everywhere, so the family stays in view.",
    [("sign", "The sign says stop."), ("signal", "Wait for the signal."), ("signature", "Write your signature here."), ("design", "Design a flag."),
     ("designer", "She is a designer."), ("assign", "I will assign the jobs."), ("assignment", "Hand in your assignment."),
     ("resign", "He will resign from the team."), ("signify", "What does a red light signify?"), ("significant", "It was a significant day.")],
    ("The g is silent in <i>sign</i> and said in <i>signal</i>: the i is long in one and short in the other.", ["sign", "signal"]),
    ["sign + al", "sign + ature", "de + sign", "de + sign + er", "as + sign + ment", "sign + i + fy"],
    [("Stop at the", "sign", "."), ("The ship sent a", "sign + al", "."), ("Please", "de + sign", "a poster."), ("Your", "sign + ature", "goes at the bottom.")],
    [("de + sign + ate", "designate"), ("re + sign + ation", "resignation"), ("sign + i + fic + ance", "significance"), ("con + sign", "consign")],
    ["<i>Assign</i> has two s&rsquo;s because the prefix <i>ad-</i> became <i>as-</i> before the s of sign. Each part brings its own.",
     "<i>Seal</i> has no g: it came through Anglo-French <i>seal</i> from Latin <i>sigillum</i>, a little sign (Merriam-Webster)."]))

L.append(F("steg", "<b>tect</b> means covered. <i>Protect</i> is to cover in front; <i>detect</i>, to take the cover off. Every ending and prefix joins tect without changing it; what changes is the sound around the t.",
    [("protect", "A fence can protect the garden."), ("protection", "The roof gives protection from the rain."), ("protective", "The lab has protective glasses."),
     ("protector", "A screen protector keeps the glass safe."), ("protected", "The seeds are protected from the frost."), ("unprotected", "The plants were left unprotected."),
     ("overprotective", "The rule felt overprotective."), ("detect", "Can you detect the smell of smoke?"), ("detective", "The case was solved by a detective."),
     ("detector", "The smoke detector beeped.")],
    ("The t is said in <i>protect</i>. In <i>protection</i> it joins the i of -ion, and ti spells sh.", ["protect", "protection"]),
    ["pro + tect + ion", "pro + tect + ive", "pro + tect + or", "un + pro + tect + ed", "de + tect + ive", "pro + tect + ive + ly"],
    [("The fence gives", "pro + tect + ion", "from the wind."), ("The smoke", "de + tect + or", "beeped."), ("The seeds were left", "un + pro + tect + ed", "."),
     ("The case was solved by a", "de + tect + ive", ".")],
    [("over + pro + tect + ive", "overprotective"), ("pro + tect + ive + ness", "protectiveness"), ("de + tect + ion", "detection"), ("un + de + tect + ed", "undetected")],
    ["Before a t, Latin&rsquo;s g became c: <i>tegere</i>, to cover, and <i>t&emacr;ctus</i>, covered (Allen and Greenough, &sect;15.10). English borrowed the past form, so the part is tect.",
     "After /t/ or /d/, -ed is a syllable of its own: pro-tec-ted. -ive keeps its e before -ly and -ness: <i>protectively</i>, <i>protectiveness</i>."]))

L.append(F("form", "<b>form</b> means a shape. <i>Inform</i> is to put a shape into a mind: to tell. Every word here keeps form, even where the beat moves off it.",
    [("form", "Fill in the form."), ("inform", "The sign will inform you of the rules."), ("information", "The map has information about the park."),
     ("formal", "The letter was formal."), ("informal", "The party was informal."), ("transform", "Heat can transform ice into water."),
     ("uniform", "The team has a blue uniform."), ("reform", "The town will reform its rules."), ("platform", "The train stops at the platform."),
     ("formation", "The geese flew in a V formation.")],
    ("In <i>inform</i>, in- means into. In <i>informal</i>, in- means not.", ["inform", "informal"]),
    ["in + form", "in + form + ation", "in + form + al", "trans + form", "uni + form", "form + al + ity"],
    [("The map gives", "in + form + ation", "about the park."), ("Heat can", "trans + form", "ice into water."), ("The team has a blue", "uni + form", "."),
     ("The party was", "in + form + al", ".")],
    [("mis + in + form + ation", "misinformation"), ("re + form + er", "reformer"), ("con + form + ity", "conformity"), ("in + form + ative", "informative")],
    ["English has no <i>informate</i>, so -ation is written whole: in + form + ation. <i>Education</i> keeps <i>educate</i> inside it: educat(e) + ion.",
     "<i>Perform</i> and the adjective <i>former</i> look like form words and aren&rsquo;t: the family page explains."]))

L.append(F("aug", "<b>author</b> comes from Latin <i>auctor</i>, from <i>auge&omacr;</i>, to increase (Wiktionary). Every word here keeps author, even where the beat moves off its first syllable.",
    [("author", "We read a book by a famous author."), ("authority", "The town has the authority to close the road."),
     ("authorize", "Only the office can authorize a trip."), ("authorship", "The authorship of the poem is unknown."),
     ("coauthor", "The book was written with a coauthor."), ("authorized", "Only authorized cars can park here."),
     ("unauthorized", "No unauthorized cars may park in the lot."), ("authorization", "The trip needs authorization from the school."),
     ("augment", "Lamps augment the sunlight in the room."), ("auction", "The old desk sold at an auction.")],
    ("Say AU-thor, then au-THOR-i-ty. The beat moves; the part stays author.", ["author", "authority"]),
    ["co + author", "author + ity", "author + ize", "author + ship", "un + author + iz(e) + ed", "aug + ment"],
    [("The town has the", "author + ity", "to close the road."), ("We read a book by a famous", "author", "."),
     ("Only", "author + iz(e) + ed", "cars can park here."), ("The old desk sold at an", "auct + ion", ".")],
    [("author + iz(e) + ation", "authorization"), ("aug + ment + ation", "augmentation"), ("co + author + s", "coauthors"), ("author + ship", "authorship")],
    ["The h of <i>author</i> came in the 1500s, and the first sign it was said is from 1617 (Upward and Davidson, p. 160).",
     "Before -ity the beat moves: au-THOR-i-ty. The spelling of author holds."]))

L.append(F("spek", "<b>spec</b> and <b>spect</b> mean look. Before a vowel, <i>ci</i> spells one sound: <i>special</i>. Before a consonant it spells two: <i>specific</i>.",
    [("special", "Today is a special day."), ("species", "This species of frog lives in trees."),
     ("specific", "Give one specific example."), ("spectacle", "The fireworks were a spectacle."),
     ("inspect", "Inspect the bike before the ride."), ("respect", "We respect the rules of the game."),
     ("expect", "We expect rain by noon."), ("suspicion", "The open gate raised suspicion."),
     ("telescope", "The telescope showed the rings of Saturn."), ("spice", "Cinnamon is a spice.")],
    ("<i>special</i>: ci spells one sound. <i>specific</i>: c and i spell two.", ["special", "specific"]),
    ["spec + ial", "spec + ific", "in + spect + ion", "ex + (s)pect", "su + spic + ion", "tele + scope"],
    [("The museum has a", "spec + imen", "of every beetle."), ("The", "in + spect + or", "checked each seat belt."),
     ("The storm was", "un + ex + (s)pect + ed", "."), ("A", "micro + scope", "shows what the eye can&rsquo;t.")],
    [("spec + ial + ist", "specialist"), ("re + spect + ful", "respectful"), ("su + spic + ious", "suspicious"), ("ex + (s)pect + ation", "expectation")],
    ["<i>Expect</i> is ex + spect with one s: the x already ends in that sound.",
     "In <i>special</i> and <i>suspicion</i> the seam falls between the c and the i, as it falls between t and i in <i>action</i>."]))

L.append(F("gno", "These words come from a root meaning <b>know</b>. After a prefix its g is written and said: <i>cognition</i>, <i>diagnosis</i>. Without one it is not written: <i>noble</i>.",
    [("know", "I know the way home."), ("knowledge", "Reading adds to your knowledge."),
     ("acknowledge", "Please acknowledge the email."), ("recognize", "I didn&rsquo;t recognize the song."),
     ("notice", "Did you notice the new sign?"), ("notion", "She had a notion to bake bread."),
     ("noble", "The knight did a noble deed."), ("normal", "Today was a normal day."),
     ("narrate", "Who will narrate the play?"), ("ignore", "Ignore the noise and keep reading.")],
    ("<i>noble</i>: no g. <i>ignoble</i>: the g comes back after the prefix.", ["noble", "ignoble"]),
    ["know + n", "re + cogn + ize", "not(e) + able", "narr + at(e) + or", "ab + norm + al", "dia + gnos + is"],
    [("The book was", "un + know + n", "to me."), ("Our", "ac + quaint + ance", "lives next door."),
     ("The doctor made a", "dia + gnos + is", "."), ("The whale was", "e + norm + ous", ".")],
    [("re + cognit + ion", "recognition"), ("narr + at(e) + ive", "narrative"), ("ignor(e) + ance", "ignorance"), ("know + ledge + able", "knowledgeable")],
    ["The k of <i>know</i> is silent and joins the n in one unit.",
     "<i>Could</i> has an l that was never said. It was added to match <i>should</i> and <i>would</i>."]))

L.append(F("skei", "<b>sci</b> means know. In <i>science</i>, s and c spell /s/. In <i>conscious</i>, s, c and i spell /sh/.",
    [("science", "We did a science test today."), ("scientist", "The scientist looked at the cells."),
     ("scientific", "She wrote a scientific report."), ("conscience", "His conscience told him to say sorry."),
     ("conscious", "Is the patient conscious yet?"), ("unconscious", "The fish seemed unconscious, then swam off."),
     ("omniscient", "The narrator of the book is omniscient."), ("prescient", "Her warning about the storm was prescient."),
     ("ski", "We ski down the small hill."), ("rescind", "The club may rescind the new rule.")],
    ("<i>science</i>: s and c spell /s/. <i>conscious</i>: s, c and i spell /sh/.", ["science", "conscious"]),
    ["sci + ence", "sci + ent + ist", "con + sci + ous", "con + sci + ence", "omni + sci + ent", "re + scind"],
    [("The", "sci + ent + ist", "checked the water."), ("Be", "con + sci + ous", "of the step."),
     ("She", "re + scind + ed", "the offer."), ("The", "ski + er", "raced down the slope.")],
    [("sci + ent + ific", "scientific"), ("con + sci + ous + ness", "consciousness"), ("sub + con + sci + ous", "subconscious"), ("pre + sci + ent", "prescient")],
    ["<i>Conscience</i> and <i>conscious</i> share con + sci. Only the suffixes differ: -ence and -ous.",
     "Watkins (2011, <i>skei-</i>) traces Latin <i>sc&imacr;re</i>, to know, to an older sense: to separate one thing from another."]))

L.append(F("ar", "<b>art</b> means skill or craft. It comes from a root meaning <b>fit together</b>, as do <b>arm</b> and <b>harmon</b>.",
    [("art", "We hung our art in the hall."), ("artist", "The artist mixed blue and yellow."),
     ("artistic", "He has an artistic eye."), ("artful", "The fox made an artful escape."),
     ("artificial", "The flowers on the table are artificial."), ("arm", "Raise your arm to ask a question."),
     ("disarm", "A smile can disarm an angry friend."), ("harmony", "The choir sang in harmony."),
     ("harmonious", "The garden is calm and harmonious."), ("harmonize", "The two singers harmonize well.")],
    ("<i>harmony</i>: a weak o. <i>harmonious</i>: a long o. Same part, harmon.", ["harmony", "harmonious"]),
    ["art + ist", "art + ist + ic", "art + less", "dis + arm", "harmon + y", "harmon + ize"],
    [("The", "art + ist", "signed the painting."), ("The guards were", "un + arm + ed", "."),
     ("The band played in", "harmon + y", "."), ("That plant is", "art + i + fic + ial", ".")],
    [("art + ful", "artful"), ("un + arm + ed", "unarmed"), ("dis + harmon + y", "disharmony"), ("harmon + ic", "harmonic")],
    ["<i>Harmony</i> is harmon + y, not harm + ony. <i>Harm</i> is from another root (Watkins 1985, <i>kormo-</i>; Watkins 2011 lists <i>harmony</i> under <i>ar-</i>).",
     "The arm you raise and the arm in <i>army</i> come from one form of the root (Watkins 2011)."]))

L.append(F("ghend", "<b>hend</b> and <b>hens</b> mean take hold of. The verbs have <b>hend</b>. Before <i>-ion</i>, <i>-ive</i> and <i>-ible</i> the base is <b>hens</b>.",
    [("comprehend", "Read it twice to comprehend it."), ("comprehension", "The test checks reading comprehension."),
     ("apprehensive", "He felt apprehensive before the race."), ("comprehensive", "The guide is comprehensive."),
     ("surprise", "The party was a surprise."), ("comprise", "Ten chapters comprise the book."),
     ("prison", "The old prison is now a museum."), ("prey", "The hawk watched its prey."),
     ("predator", "The fox is a predator."), ("forget", "Don&rsquo;t forget your lunch.")],
    ("<i>comprehend</i>: hend in the verb. <i>comprehension</i>: hens before -ion.", ["comprehend", "comprehension"]),
    ["com + pre + hend", "com + pre + hens + ion", "sur + prise", "pred + at(e) + or", "for + get + t + ing", "prison + er"],
    [("The class was", "ap + pre + hens + ive", "about the test."), ("The owl is a", "pred + at(e) + or", "."),
     ("I", "for + got", "my hat."), ("The map is", "com + pre + hens + ive", ".")],
    [("re + pre + hens + ible", "reprehensible"), ("in + com + pre + hens + ible", "incomprehensible"),
     ("un + for + get + t + able", "unforgettable"), ("im + prison", "imprison")],
    ["<i>Comprehend</i> has two prefixes before its base: com and pre.",
     "The verb has d and the longer word has s: comprehend, comprehension; extend, extension."]))

L.append(F("skribh", "<b>scribe</b> and <b>script</b> mean write. The verbs keep scribe and the nouns take script: Latin&rsquo;s b became p before t (Allen and Greenough, &sect;15.6).",
    [("scribe", "Long ago, books were copied by a scribe."), ("scribble", "Please don&rsquo;t scribble on the desk."),
     ("describe", "Describe the weather today."), ("description", "Write a description of your room."),
     ("prescribe", "Rules prescribe how the game is played."), ("prescription", "The pharmacy filled the prescription."),
     ("subscribe", "Click here to subscribe to the newsletter."), ("subscription", "The magazine comes with a subscription."),
     ("script", "The play has a long script."), ("manuscript", "The old manuscript was written by hand.")],
    ("<i>describe</i> has a b; <i>description</i> has a p.", ["describe", "description"]),
    ["de + scribe", "de + script + ion", "pre + script + ion", "sub + scribe", "manu + script", "scrib(e) + b + le"],
    [("Write a", "de + script + ion", "of your room."), ("The pharmacy filled the", "pre + script + ion", "."),
     ("Please don&rsquo;t", "scrib(e) + b + le", "on the desk."), ("The old", "manu + script", "was written by hand.")],
    [("in + script + ion", "inscription"), ("sub + script + ion", "subscription"), ("de + script + ive", "descriptive"), ("non + de + script", "nondescript")],
    ["Latin&rsquo;s b became p before t: <i>scr&imacr;bere</i>, <i>scr&imacr;ptus</i> (Allen and Greenough, &sect;15.6). So the verbs have scribe and the nouns script.",
     "English took <i>scribble</i> whole. Read against scribe, the e is gone and the b is doubled, which keeps the i short."]))

STEP_LISTS = L
