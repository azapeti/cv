from html import escape
from io import BytesIO
from pathlib import Path
from shutil import copytree
from string import Template

from markdown_it import MarkdownIt
from playwright.sync_api import sync_playwright
from pypdf import PdfWriter

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "docs"
PDF = {
    "hu": {"serif": "Rikk_Peter_CV_HU.pdf", "sans": "Rikk_Peter_CV_HU_Sans.pdf"},
    "en": {"serif": "Peter_Rikk_CV_EN.pdf", "sans": "Peter_Rikk_CV_EN_Sans.pdf"},
}


def render_cv(lang: str, source: str) -> tuple[str, str]:
    md = MarkdownIt("commonmark", {"html": False})
    tokens = md.parse(source)
    if not tokens or tokens[0].tag != "h1":
        raise ValueError(f"cv.{lang}.md: a név legyen az első # címsor.")

    # Only the name is an h1. Nest all subsequent Markdown headings under it.
    for token in tokens[3:]:
        if token.type in ("heading_open", "heading_close"):
            token.tag = f"h{min(int(token.tag[1]) + 1, 6)}"
    return tokens[1].content, md.renderer.render(tokens, md.options, {})


def build_pdfs() -> None:
    # Use the same print stylesheet as the browser, in a clean, offline session.
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(offline=True)
        page.emulate_media(media="print")
        for lang, variants in PDF.items():
            page.goto(f"{(DIST / 'index.html').as_uri()}?lang={lang}")
            name = page.locator(f'article[lang="{lang}"]:visible h1').inner_text()
            for font, filename in variants.items():
                page.evaluate("font => document.documentElement.dataset.font = font", font)
                page.evaluate("document.fonts.ready")
                if page.evaluate("[...document.fonts].some(font => font.status === 'error')"):
                    raise RuntimeError(f"{filename}: a betűtípus nem töltődött be.")
                data = page.pdf(prefer_css_page_size=True, tagged=True)
                # Replace Chromium's changing creation and modification timestamps.
                writer = PdfWriter(clone_from=BytesIO(data))
                writer.metadata = {"/Title": page.title(), "/Author": name}
                writer.write(DIST / filename)
        browser.close()


def main() -> None:
    hu_md = (ROOT / "cv.hu.md").read_text(encoding="utf-8")
    en_md = (ROOT / "cv.en.md").read_text(encoding="utf-8")
    name, hu = render_cv("hu", hu_md)
    _, en = render_cv("en", en_md)
    template = Template((ROOT / "template/index.html").read_text(encoding="utf-8"))
    page = template.substitute(
        name=escape(name), hu=hu, en=en,
        pdf_hu=PDF["hu"]["serif"], pdf_hu_sans=PDF["hu"]["sans"],
        pdf_en=PDF["en"]["serif"], pdf_en_sans=PDF["en"]["sans"],
    )
    DIST.mkdir(exist_ok=True)
    (DIST / ".nojekyll").touch()
    copytree(ROOT / "assets", DIST / "assets", dirs_exist_ok=True)
    (DIST / "index.html").write_text(page, encoding="utf-8", newline="\n")
    build_pdfs()

    # GitHub renders Markdown without JavaScript, so each language has its own view.
    site = "https://azapeti.github.io/cv/"
    hu_nav = f"**HU** / [EN](README.en.md) · [Online önéletrajz]({site}?lang=hu) · [PDF]({site}{PDF['hu']['serif']})"
    en_nav = f"[HU](README.md) / **EN** · [Online CV]({site}?lang=en) · [PDF]({site}{PDF['en']['serif']})"
    portrait = '<img align="right" src="assets/portrait.jpg" width="112" height="140" alt="">'
    for filename, nav, source in (("README.md", hu_nav, hu_md), ("README.en.md", en_nav, en_md)):
        (ROOT / filename).write_text(
            f"{nav}\n\n{portrait}\n\n{source}", encoding="utf-8", newline="\n"
        )


if __name__ == "__main__":
    main()
