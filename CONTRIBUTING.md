# Contributing

Thanks for helping improve the BBNJ Observation Toolkit.

- **Suggest a change:** use the *Suggest an update* button on any page of
  the [website](https://bbnj-observation-toolkit.github.io/), or open an
  issue with one of the [issue forms](../../issues/new/choose).
- **Edit directly:** use *Edit this page* on the website, or edit the file
  under `docs/` and open a pull request.

The full guide is on the website:
<https://bbnj-observation-toolkit.github.io/contributing/>.

## Checklist for pull requests

- `uv run zensical build --strict` passes (no broken links).
- Chapter added, removed or renamed? Update `nav` in `zensical.toml` and run
  `uv run scripts/sync_issue_forms.py`.
- New acronyms added to `includes/abbreviations.md` and `docs/glossary.md`.
- Link the issue being addressed (`Fixes #123`).
