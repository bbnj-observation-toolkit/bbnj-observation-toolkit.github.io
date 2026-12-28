"""Import the BBNJ guidelines .docx into the site as one page per chapter.

Usage:
    uv run --group import scripts/import_docx.py BBNJ_Guidelines_Scientists_v3.docx

Writes:
    docs/introduction/index.md    section 1
    docs/guidelines/index.md      section 2 preamble + chapter list
    docs/guidelines/NN-*.md       one file per section 2.N
and rewrites the generated Guidelines block of `nav` in zensical.toml.

Re-running overwrites those files, so hand edits to them are lost. Once
editing moves to Markdown, stop using this script.
"""

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import pypandoc

ROOT = Path(__file__).resolve().parent.parent
FILTER = Path(__file__).resolve().parent / "docx_filter.lua"
DOCS = ROOT / "docs"
CONFIG = ROOT / "zensical.toml"

# Pandoc Markdown trimmed down to what Python-Markdown understands.
# four_space_rule: nested lists need 4-space indents in Python-Markdown.
OUTPUT_FORMAT = (
    "markdown"
    "-smart-simple_tables-multiline_tables-grid_tables-raw_attribute"
    "-bracketed_spans-native_spans-native_divs-fenced_divs-header_attributes"
    "-link_attributes-inline_code_attributes-subscript-superscript-strikeout"
    "-escaped_line_breaks-auto_identifiers-implicit_figures-example_lists"
    "-fancy_lists-startnum-table_captions-yaml_metadata_block-citations"
    "-raw_tex-tex_math_dollars-space_in_atx_header"
    "+pipe_tables+footnotes+raw_html+four_space_rule"
)

# Parts whose level-2 sections become separate chapter pages.
SPLIT_PARTS = {"2"}

NAV_BEGIN = "# BEGIN generated: guidelines"
NAV_END = "# END generated: guidelines"


@dataclass
class Section:
    number: str  # "1", "2", "2.13"
    title: str  # heading text without the number
    lines: list[str] = field(default_factory=list)
    path: str = ""  # relative to docs/


STOPWORDS = {"a", "an", "and", "the", "of", "e", "g", "etc"}


def slugify(text: str) -> str:
    """File slug: the title before the colon, plus two words of the subtitle.

    Parentheticals, stopwords and repeated words are dropped, so
    'Benthic Biological Sampling: Meiofauna & Macrofauna' becomes
    'benthic-biological-sampling-meiofauna-macrofauna'.
    """
    text = re.sub(r"\([^)]*\)", " ", text)
    head, _, sub = text.partition(":")

    def words(s: str) -> list[str]:
        return [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOPWORDS]

    first = list(dict.fromkeys(words(head)))
    rest = [w for w in dict.fromkeys(words(sub)) if w not in first]
    return "-".join(first + rest[:2])


def toc_anchor(heading: str) -> str:
    """Anchor id Python-Markdown's toc extension gives a heading."""
    value = re.sub(r"[^\w\s-]", "", heading).strip().lower()
    return re.sub(r"[-\s]+", "-", value)


def convert(docx: Path) -> str:
    return pypandoc.convert_file(
        str(docx),
        OUTPUT_FORMAT,
        format="docx",
        extra_args=["--wrap=none", f"--lua-filter={FILTER}"],
    )


def split(markdown: str) -> tuple[list[Section], dict[str, str]]:
    """Split at parts (level 1) and, for SPLIT_PARTS, chapters (level 2)."""
    lines = markdown.splitlines()

    footnotes: dict[str, str] = {}
    body: list[str] = []
    for line in lines:
        m = re.match(r"^\[\^([^\]]+)\]:\s?(.*)$", line)
        if m:
            footnotes[m.group(1)] = m.group(2)
        else:
            body.append(line)

    sections: list[Section] = []
    current: Section | None = None
    for line in body:
        m = re.match(r"^(#{1,2}) (\d+(?:\.\d+)?)\s+(.*?)\s*$", line)
        if m and (len(m.group(1)) == 1 or m.group(2).split(".")[0] in SPLIT_PARTS):
            current = Section(number=m.group(2), title=m.group(3))
            sections.append(current)
            continue
        if current is not None:  # drop the document title before section 1
            current.lines.append(line)
    return sections, footnotes


def assign_paths(sections: list[Section]) -> None:
    for s in sections:
        if s.number == "1":
            s.path = "introduction/index.md"
        elif s.number == "2":
            s.path = "guidelines/index.md"
        elif s.number.startswith("2."):
            n = int(s.number.split(".")[1])
            s.path = f"guidelines/{n:02d}-{slugify(s.title)}.md"
        else:
            sys.exit(f"Unexpected top-level section {s.number} {s.title!r}")


def shift_headings(lines: list[str]) -> list[str]:
    """Inside a chapter page, '### 2.1.1' becomes '## 2.1.1', and so on."""
    out = []
    for line in lines:
        m = re.match(r"^(#{3,6}) ", line)
        out.append(line[1:] if m else line)
    return out


def link_cross_references(text: str, here: Section, sections: list[Section]) -> str:
    """Turn 'Section 2.4' / 'Sections 2.10, 2.12' / 'Section 2.13.4' into links."""
    chapters = {s.number: s for s in sections if s.number.startswith("2.")}
    headings: dict[str, tuple[Section, str]] = {}
    for s in chapters.values():
        for line in s.lines:
            m = re.match(r"^#{3,6} (2\.\d+\.\d+)\s+(.*?)\s*$", line)
            if m:
                headings[m.group(1)] = (s, toc_anchor(f"{m.group(1)} {m.group(2)}"))

    here_dir = Path(here.path).parent

    def target(num: str) -> str | None:
        if num in chapters:
            dest = chapters[num]
            anchor = ""
        elif num in headings:
            dest, anchor = headings[num]
            anchor = "#" + anchor
        else:
            return None
        if dest is here:
            return anchor or None
        rel = Path(dest.path).relative_to(here_dir) if Path(dest.path).parent == here_dir else Path("..") / dest.path
        return f"{rel.as_posix()}{anchor}"

    def link_numbers(match: re.Match) -> str:
        def one(m: re.Match) -> str:
            url = target(m.group(0))
            return f"[{m.group(0)}]({url})" if url else m.group(0)

        return match.group(1) + re.sub(r"2\.\d+(?:\.\d+)?", one, match.group(2))

    pattern = re.compile(r"(\bSections?\s+)((?:2\.\d+(?:\.\d+)?)(?:(?:,\s*|\s+and\s+|\s*&\s*)2\.\d+(?:\.\d+)?)*)")
    out = []
    for line in text.splitlines():
        out.append(line if line.startswith("#") else pattern.sub(link_numbers, line))
    return "\n".join(out)


def cleanup(text: str) -> str:
    """Fix pandoc output that Python-Markdown renders differently."""
    # Python-Markdown cannot backslash-escape '<'; use the entity instead.
    text = text.replace("\\<", "&lt;")
    # A bolded lone punctuation mark ("**.**") is shown literally.
    text = re.sub(r"\*\*([.,;:])\*\*", r"\1", text)
    return text


def render(section: Section, sections: list[Section], footnotes: dict[str, str]) -> str:
    if section.number == "1":
        title = section.title
        body = section.lines
    elif section.number == "2":
        title = section.title
        chapters = [s for s in sections if s.number.startswith("2.")]
        listing = [f"- [{s.number} {s.title}]({Path(s.path).name})" for s in chapters]
        body = section.lines + ["", "## Chapters", "", *listing]
    else:
        title = f"{section.number} {section.title}"
        body = shift_headings(section.lines)

    text = "\n".join(body).strip("\n")
    text = cleanup(link_cross_references(text, section, sections))

    used = list(dict.fromkeys(re.findall(r"\[\^([^\]]+)\]", text)))
    notes = [f"[^{k}]: {footnotes[k]}" for k in used if k in footnotes]

    parts = [f"# {title}", "", text]
    if notes:
        parts += ["", *notes]
    return "\n".join(parts).rstrip() + "\n"


def update_nav(sections: list[Section]) -> None:
    config = CONFIG.read_text()
    start, end = config.find(NAV_BEGIN), config.find(NAV_END)
    if start == -1 or end == -1:
        sys.exit(f"zensical.toml has no '{NAV_BEGIN}' / '{NAV_END}' markers")
    line_start = config.rfind("\n", 0, start) + 1
    indent = config[line_start:start]
    entries = [f'{indent}"{s.path}",' for s in sections if s.path.startswith("guidelines/")]
    block = "\n".join([NAV_BEGIN, *entries, indent + NAV_END])
    CONFIG.write_text(config[:start] + block.lstrip() + config[end + len(NAV_END) :])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("docx", type=Path)
    args = parser.parse_args()

    sections, footnotes = split(convert(args.docx))
    assign_paths(sections)

    old = sorted((DOCS / "guidelines").glob("[0-9][0-9]-*.md"))
    for f in old:
        f.unlink()

    for s in sections:
        dest = DOCS / s.path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render(s, sections, footnotes))
        print(f"wrote docs/{s.path}")

    update_nav(sections)
    print("updated nav in zensical.toml")


if __name__ == "__main__":
    main()
