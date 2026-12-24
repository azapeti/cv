from html import escape
from pathlib import Path
from shutil import copytree
from string import Template

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"


def render_cv(lang: str) -> tuple[str, str]:
    source = ROOT / f"cv.{lang}.md"
    md = MarkdownIt("commonmark", {"html": False})
    tokens = md.parse(source.read_text(encoding="utf-8"))
    if not tokens or tokens[0].tag != "h1":
        raise ValueError(f"{source.name}: a név legyen az első # címsor.")

    # Only the name is an h1. Nest all subsequent Markdown headings under it.
    for token in tokens[3:]:
        if token.type in ("heading_open", "heading_close"):
            token.tag = f"h{min(int(token.tag[1]) + 1, 6)}"
    return tokens[1].content, md.renderer.render(tokens, md.options, {})


def main() -> None:
    name, hu = render_cv("hu")
    _, en = render_cv("en")
    template = Template((ROOT / "template/index.html").read_text(encoding="utf-8"))
    page = template.substitute(name=escape(name), hu=hu, en=en)
    DIST.mkdir(exist_ok=True)
    copytree(ROOT / "assets", DIST / "assets", dirs_exist_ok=True)
    (DIST / "index.html").write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
