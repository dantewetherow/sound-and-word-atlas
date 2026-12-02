"""Two collections (1 December 2026, Dante): people.html and french.html.

people.html: wolf, woman, wife, werewolf. Dante asked for a collection around the Old English words for people, after
finding that wolf had no step: man (a person), wif (a woman) and wer (a man), and what became of each. Watkins 2011 has
wer under *wi-ro- (werewolf, world) and man under *man-1. Woman as wif + man is from Wordorigins, which cites the OED.
The o of wolf and woman is Carney's (p. 145). Human was left out until its link to Latin humus was checked; on 2 December
2026 it got its own family page (roots/human.html) from Watkins 2011, dhghem-, which gives humanus as only "in part" from the root.

french.html: spellings from French. It was drafted as a step and Dante made it a collection: three small patterns with
one history. Every word is from Carney's own lists. The words are shown plain: how to mark ch for the sh sound and a
final -et hasn't been ruled."""
import html


def write(OUT, door_page, X):
    svg_of, LW = X["svg_of"], X["LW"]

    def fig(w, cap=""):
        pic = svg_of(w, 46, label=f"{w}, marked") if w in LW.W else f'<span class="plain" style="font-size:46px">{html.escape(w)}</span>'
        return f'<figure class="word">{pic}' + (f"<figcaption>{cap}</figcaption>" if cap else "") + "</figure>"

    row = lambda *fs: '<div class="words rrow">' + "".join(fs) + "</div>"
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explorations.html">Collections</a></p>
<h1>Wolf, woman, wife and werewolf</h1>
<p class="lead">Old English had three everyday words for people: <i>man</i>, a person; <i>wif</i>, a woman; and <i>wer</i>, a man (Watkins 2011; Wordorigins). Each is still inside a word we use.</p>
<nav class="ph-toc" aria-label="On this page"><a href="#three">Three old words</a><a href="#woman">Woman</a><a href="#wer">Werewolf and world</a><a href="#o">The o of wolf and woman</a><a href="#fv">One and more than one</a><a href="#not">Not in the set</a></nav>
</div></section>
<section class="about" id="three"><div class="wrap">
<h2>Three old words</h2>
<p>In Old English <i>man</i> could mean a person of either sex. <i>Wif</i> was the word for a woman, and <i>wer</i> the word for a man (Wordorigins, citing the Oxford English Dictionary).</p>
{row(fig("man", "a person, then a man"), fig("wife", "from wif, a woman"), fig("werewolf", "wer + wolf"))}
</div></section>
<section class="about" id="woman"><div class="wrap">
<h2>Woman</h2>
<p><i>Woman</i> was Old English <i>wifman</i>: wif + man, a female person. Over time the f was lost (Wordorigins, citing the Oxford English Dictionary). So <i>woman</i> and <i>wife</i> share a part, though they no longer look alike.</p>
{row(fig("woman"), fig("women"), fig("wife"))}
</div></section>
<section class="about" id="wer"><div class="wrap">
<h2>Werewolf and world</h2>
<p><i>Werewolf</i> is wer + wolf: man-wolf. <i>World</i> was <i>weorold</i>, from wer and an old word for age: the life or age of man. Latin <i>vir</i>, man, is from the same root, and gives <i>virile</i> and <i>virtue</i> (Watkins 2011, <i>w&imacr;-ro-</i>).</p>
{row(fig("werewolf", "were + wolf"), fig("world"), fig("wolf"))}
</div></section>
<section class="about" id="o"><div class="wrap">
<h2>The o of wolf and woman</h2>
<p>Both words are said with the vowel of <i>book</i>, and both spell it with a single o. Carney gives the reason: after w, an o was written to avoid a run of upright pen-strokes. His words are <i>wolf</i>, <i>wolverine</i>, <i>woman</i> and <i>worsted</i> (Carney 1994, p. 145).</p>
<p class="sub t-only"><a href="steps/21.html">Step 21</a> has the same habit beside m, n and v: <i>come</i>, <i>some</i>, <i>done</i>.</p>
</div></section>
<section class="about" id="fv"><div class="wrap">
<h2>One and more than one</h2>
<p>Three of these words change when there is more than one. <i>Wolf</i> and <i>wife</i> turn f to v. <i>Man</i> and <i>woman</i> change a vowel.</p>
{row(fig("wolf"), fig("wolves"), fig("wife"), fig("wives"))}
{row(fig("man"), fig("men"), fig("woman"), fig("women"))}
<p class="sub t-only">More pairs like the first are in <a href="fv.html">From f to v</a>.</p>
</div></section>
<section class="about" id="not"><div class="wrap">
<h2>Not in the set</h2>
<p><i>Husband</i> has neither <i>wer</i> nor <i>man</i> in it. It is <i>hus</i>, house, + <i>bonda</i>, a householder, modelled on Old Norse (Wordorigins).</p>
<p><i>Human</i> has no <i>man</i> in it. It is from Latin <i>h&umacr;m&amacr;nus</i>, which Watkins lists under a root for earth, <i>dhghem-</i>, beside <i>humus</i>, earth (Watkins 2011). Its family is on <a href="roots/human.html">human</a>.</p>
<p class="sub t-only srcnote">Sources: Watkins 2011, <i>w&imacr;-ro-</i>, <i>man-1</i> and <i>dhghem-</i>. Carney 1994, p. 145. <a href="https://www.wordorigins.org/big-list-entries/man-woman">Wordorigins, man, woman, wife</a> and <a href="https://wordorigins.org/big-list-entries/husband">husband</a>, both citing the Oxford English Dictionary.</p>
</div></section>"""
    door_page("people", "Wolf, woman, wife and werewolf · Sounds and Words, Assembled",
              "A collection: the Old English words man, wif and wer, and the words they are still in.", body)

    plain = lambda *ws: '<div class="words rrow">' + "".join(f'<figure class="word"><span class="plain" style="font-size:40px">{w}</span></figure>' for w in ws) + "</div>"
    body = f"""<section class="hero"><div class="wrap">
<p class="eyebrow t-only"><a href="explorations.html">Collections</a></p>
<h1>Spellings from French</h1>
<p class="lead">Some words came from French and kept a French spelling. Three small patterns cover many of them.</p>
<nav class="ph-toc" aria-label="On this page"><a href="#ch">ch</a><a href="#que">-ique</a><a href="#et">-et</a></nav>
</div></section>
<section class="about" id="ch"><div class="wrap">
<h2>ch for the sound of sh</h2>
{plain("chef", "machine", "parachute", "brochure", "chalet")}
<p class="sub t-only">Carney calls <i>ch</i> the usual spelling of this sound in words from the Romance languages, and lists these words (p. 241). Compare <i>chef</i> and <i>chief</i>: one letter more, and the <i>ch</i> of <i>chin</i>.</p>
</div></section>
<section class="about" id="que"><div class="wrap">
<h2>-ique</h2>
{plain("unique", "antique", "technique", "boutique")}
<p class="sub t-only">The i spells long e, and <i>que</i> spells /k/. Carney&rsquo;s list has all four (p. 160), and he gives <i>pique</i> as a French spelling (pp. 100&ndash;101).</p>
</div></section>
<section class="about" id="et"><div class="wrap">
<h2>-et for long a</h2>
{plain("ballet", "bouquet", "beret", "buffet", "croquet")}
<p class="sub t-only">Carney: a final <i>et</i> spells long a in loans from French, and the t is not said (pp. 321 and 370).</p>
<p class="sub t-only">These words aren&rsquo;t marked yet. How to mark <i>ch</i> for the sound of <i>sh</i>, and a final <i>et</i>, hasn&rsquo;t been decided.</p>
<p class="sub t-only srcnote">Source: Edward Carney, <i>A Survey of English Spelling</i> (1994), pp. 100&ndash;101, 160, 241, 321 and 370.</p>
</div></section>"""
    door_page("french", "Spellings from French · Sounds and Words, Assembled",
              "A collection: ch for the sound of sh, -ique, and -et for long a, in words that came from French.", body)
    return ["wolf", "wolves", "woman", "women", "wife", "wives", "man", "men", "werewolf", "world"]
