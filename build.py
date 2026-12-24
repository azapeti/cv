from html import escape
from pathlib import Path
from shutil import copytree
from string import Template

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"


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


def main() -> None:
    hu_md = (ROOT / "cv.hu.md").read_text(encoding="utf-8")
    en_md = (ROOT / "cv.en.md").read_text(encoding="utf-8")
    name, hu = render_cv("hu", hu_md)
    _, en = render_cv("en", en_md)
    template = Template((ROOT / "template/index.html").read_text(encoding="utf-8"))
    page = template.substitute(name=escape(name), hu=hu, en=en)
    DIST.mkdir(exist_ok=True)
    copytree(ROOT / "assets", DIST / "assets", dirs_exist_ok=True)
    (DIST / "index.html").write_text(page, encoding="utf-8", newline="\n")

    # GitHub renders Markdown without JavaScript, so each language has its own view.
    site = "https://azapeti.github.io/cv/"
    hu_nav = f"**HU** / [EN](README.en.md) · [Online önéletrajz]({site}?lang=hu)"
    en_nav = f"[HU](README.md) / **EN** · [Online CV]({site}?lang=en)"
    (ROOT / "README.md").write_text(f"{hu_nav}\n\n{hu_md}", encoding="utf-8", newline="\n")
    (ROOT / "README.en.md").write_text(f"{en_nav}\n\n{en_md}", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
