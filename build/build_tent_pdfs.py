"""Morpheme cards as PDFs (30 November 2026): Dante found that the cards don't print cleanly from an iPad, in Chrome
or Safari, which both use the iPad's own print layout and don't keep the page breaks the site sets. A PDF prints the
same everywhere. This renders each set's print layout (tents.html and tents/<base>.html, as built) to
<out>/cards/morpheme-cards[-<base>].pdf, letter size, and the cards pages link to them when they are there.

Run after the site is built, then build again so the links appear:
    python3 build/build_tent_pdfs.py docs
"""
import pathlib, sys
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(sys.argv[1]).resolve()
(OUT / "cards").mkdir(exist_ok=True)
pages = [(OUT / "tents.html", "morpheme-cards.pdf")] + [(f, f"morpheme-cards-{f.stem}.pdf") for f in sorted((OUT / "tents").glob("*.html"))]
with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page()
    for src, name in pages:
        p.goto(src.as_uri(), wait_until="domcontentloaded"); p.wait_for_timeout(300)
        p.emulate_media(media="print")
        p.pdf(path=str(OUT / "cards" / name), format="Letter", prefer_css_page_size=True, print_background=False)
        p.emulate_media(media="screen")
    b.close()
print(f"wrote {len(pages)} morpheme card PDFs to {OUT / 'cards'}")
