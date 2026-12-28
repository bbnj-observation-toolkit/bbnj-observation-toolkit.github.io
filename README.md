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
| `docs/` | Content; one folder per part, one file per chapter |
| `includes/abbreviations.md` | Abbreviations auto-appended to every page (hover tooltips) |
| `.github/workflows/docs.yml` | Strict build on PRs; deploy to GitHub Pages on `main` |

## Adding a chapter

1. Create `docs/part-N/chapter-M.md`.
2. Add it to `nav` in `zensical.toml`.
3. Run `uv run zensical build --strict` to catch broken links.

See [PLAN.md](PLAN.md) for the project roadmap.
