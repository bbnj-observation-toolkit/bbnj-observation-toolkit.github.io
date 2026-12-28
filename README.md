# BBNJ Observation Toolkit — website

Source for the BBNJ Observation Toolkit website, built with
[Zensical](https://zensical.org) and managed with [uv](https://docs.astral.sh/uv/).

## Quick start

```sh
uv sync                     # install Python + zensical from uv.lock
uv run zensical serve -o    # live preview at http://localhost:8000
uv run zensical build --clean --strict   # production build into site/
```

Do not set `UV_LINK_MODE=symlink`; Zensical does not support it.

## Layout

| Path | Purpose |
| --- | --- |
| `zensical.toml` | Site config: navigation, theme features, Markdown extensions |
| `docs/introduction/` | Section 1 of the guidelines |
| `docs/guidelines/` | Section 2: one file per chapter (`NN-*.md` = section 2.NN) |
| `docs/glossary.md` | Acronym glossary |
| `scripts/import_docx.py` | Re-imports the source `.docx` into `docs/` |
| `includes/abbreviations.md` | Abbreviations auto-appended to every page (hover tooltips) |
| `.github/workflows/docs.yml` | Strict build on PRs; deploy to GitHub Pages on `main` |

## Importing the source document

The guidelines are written in Word. The `.docx` (and any PDF export) is kept
in the project root but is gitignored; it is never committed. To regenerate
the pages from a new version:

```sh
uv run --group import scripts/import_docx.py BBNJ_Guidelines_Scientists_v3.docx
uv run zensical build --strict
```

This overwrites `docs/introduction/index.md` and everything in
`docs/guidelines/`, and rewrites the Guidelines block of `nav`. Any edits made
directly to those Markdown files are lost, so pick one source of truth: keep
editing in Word and re-import, or switch to editing Markdown and stop
re-importing.

Highlighted text in Word (editor notes, `[Please add content]`) is kept and
shown highlighted on the site.

## Acronyms

Add an acronym to both `includes/abbreviations.md` (hover tooltip on every
page) and `docs/glossary.md` (glossary page).

See [PLAN.md](PLAN.md) for the project roadmap.
