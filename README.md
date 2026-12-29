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
| `includes/abbreviations.md` | Abbreviations auto-appended to every page (hover tooltips) |
| `.github/workflows/docs.yml` | Strict build on PRs; deploy to GitHub Pages on `main` |

## Source of truth

The Markdown files in `docs/` are the source of truth. The guidelines were
imported once from the Word document `BBNJ_Guidelines_Scientists_v3.docx`
(the importer lives in git history at commit `4843ea6`); the Word file is no
longer edited or re-imported. Source documents in the project root stay
gitignored.

To add a chapter: create `docs/guidelines/NN-name.md`, add it to `nav` in
`zensical.toml`, then run `uv run zensical build --strict`.

## Acronyms

Add an acronym to both `includes/abbreviations.md` (hover tooltip on every
page) and `docs/glossary.md` (glossary page).

## Contributions

Outside contributors use GitHub issue forms (`.github/ISSUE_TEMPLATE/`),
reached from the *Suggest an update* button on every page
(`overrides/partials/actions.html`). Issues are labelled automatically by
section and type (`.github/workflows/label-issues.yml`). The forms' Section
dropdown is generated from `nav`: after changing chapters, run
`uv run scripts/sync_issue_forms.py` (CI checks it). See
[CONTRIBUTING.md](CONTRIBUTING.md).

See [PLAN.md](PLAN.md) for the project roadmap.
