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
| `docs/contributing/` | "How to contribute" page and Markdown reference |
| `includes/abbreviations.md` | Abbreviations auto-appended to every page (hover tooltips) |
| `overrides/partials/actions.html` | Theme override adding the *Suggest an update* button |
| `scripts/sync_issue_forms.py` | Regenerates the issue forms' Section dropdown from `nav` |
| `.github/ISSUE_TEMPLATE/` | Issue forms (content update, missing content, site problem) |
| `.github/workflows/docs.yml` | On PRs: dropdown check + strict build. On `main`: deploy to Pages |
| `.github/workflows/label-issues.yml` | Labels new issues by section and type of change |
| `.github/pull_request_template.md` | Checklist shown on every pull request |
| `CONTRIBUTING.md` | Short contributor guide (GitHub links to it from issues and PRs) |

## Source of truth

The Markdown files in `docs/` are the source of truth. The guidelines were
imported once from the Word document `BBNJ_Guidelines_Scientists_v3.docx`
(the importer lives in git history at commit `4843ea6`); the Word file is no
longer edited or re-imported. Source documents in the project root stay
gitignored.

To add, remove or rename a chapter:

1. Create or rename `docs/guidelines/NN-name.md`.
2. Update `nav` in `zensical.toml`.
3. Run `uv run scripts/sync_issue_forms.py` (CI fails if you forget).
4. Run `uv run zensical build --strict`.

## Acronyms

Add an acronym to both `includes/abbreviations.md` (hover tooltip on every
page) and `docs/glossary.md` (glossary page).

## Contributions and issues

See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[How to contribute](https://bbnj-observation-toolkit.github.io/contributing/)
page. In short:

- **Suggest a change:** every page has a *Suggest an update* button that
  opens the content-update issue form with the section, title and page URL
  pre-filled. Blank issues are disabled, so all issues use a form:

    | Form | Labels it adds |
    | --- | --- |
    | Suggest a content update | `content-update`, `triage` |
    | Contribute missing content | `missing-content`, `triage` |
    | Report a website problem | `site`, `triage` |

- **Edit directly:** *Edit this page* opens the file on GitHub to propose a
  pull request.
- **Automatic labels:** `label-issues.yml` reads the form answers and adds
  `section: <number or name>` (falling back to the page URL) and
  `type: correction | outdated | new-resource | broken-link | clarification | other`.
  Labels are only added, never removed. If you rename a *Type of change*
  option, update the mapping in the workflow too.
- **Accounts:** opening issues and pull requests requires a (free) GitHub
  account. There is no route yet for contributors without one.

### One-time GitHub setup

GitHub applies a form's labels only if they already exist, so create these
labels in the repo: `content-update`, `missing-content`, `site`, `triage`,
`needs-source`. The `section:` and `type:` labels are created automatically.

See [PLAN.md](PLAN.md) for the project roadmap.

# 
