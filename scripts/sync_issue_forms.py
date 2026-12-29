"""Keep the "Section" dropdown in the issue forms in step with the site nav.

Usage:
    uv run scripts/sync_issue_forms.py          # rewrite the dropdowns
    uv run scripts/sync_issue_forms.py --check  # exit 1 if they are stale (CI)

Each option is the page title the site shows: the nav label when `nav` gives
one ({ "Glossary" = "glossary.md" }), otherwise the page's first heading.
These match `page.title`, which the "Suggest an update" button sends to
pre-select the dropdown. Pages under contributing/ are left out.
"""

import argparse
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "zensical.toml"
FORMS = ROOT / ".github" / "ISSUE_TEMPLATE"

BEGIN = "# BEGIN generated: sections"
END = "# END generated: sections"
EXTRA_OPTIONS = ["Whole site / not sure"]
EXCLUDE_PREFIXES = ("contributing/",)


def nav_pages(nav: list, docs: Path) -> list[str]:
    titles: list[str] = []
    for item in nav:
        if isinstance(item, str):
            titles += page_title(item, None, docs)
        elif isinstance(item, dict):
            for label, value in item.items():
                if isinstance(value, list):
                    titles += nav_pages(value, docs)
                else:
                    titles += page_title(value, label, docs)
    return titles


def page_title(path: str, label: str | None, docs: Path) -> list[str]:
    if path.startswith(("http://", "https://")) or path.startswith(EXCLUDE_PREFIXES):
        return []
    if label:
        return [label]
    for line in (docs / path).read_text().splitlines():
        if line.startswith("# "):
            return [line[2:].strip()]
    sys.exit(f"{path}: no '# ' heading and no nav label")


def render(form: str, options: list[str]) -> str:
    start, end = form.find(BEGIN), form.find(END)
    if start == -1 or end == -1:
        return form
    indent = form[form.rfind("\n", 0, start) + 1 : start]
    quoted = [f'{indent}- "{o.replace(chr(34), chr(92) + chr(34))}"' for o in options]
    block = "\n".join([BEGIN, *quoted, indent + END])
    return form[:start] + block + form[end + len(END) :]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if forms are stale")
    args = parser.parse_args()

    config = tomllib.loads(CONFIG.read_text())["project"]
    docs = ROOT / config.get("docs_dir", "docs")
    options = nav_pages(config["nav"], docs) + EXTRA_OPTIONS

    stale = []
    for path in sorted(FORMS.glob("*.yml")):
        old = path.read_text()
        new = render(old, options)
        if new != old:
            stale.append(path.relative_to(ROOT))
            if not args.check:
                path.write_text(new)

    if args.check and stale:
        names = ", ".join(map(str, stale))
        sys.exit(f"Issue form sections are out of date: {names}\nRun: uv run scripts/sync_issue_forms.py")
    for name in stale:
        print(f"updated {name}")


if __name__ == "__main__":
    main()
