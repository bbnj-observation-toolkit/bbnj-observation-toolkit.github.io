# How to contribute

These guidelines are a living document. Corrections, new resources and
missing content from the community are welcome.

## Suggest a change (no technical knowledge needed)

Every page has a **Suggest an update** button
(:lucide-message-square-plus:) at the top right. It opens a short form on
GitHub with the page already filled in. You need a free
[GitHub account](https://github.com/signup).

You can also open a form directly:

- [Suggest a content update](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=1-content-update.yml):
  corrections, outdated information, new resources, broken links
- [Contribute missing content](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=2-missing-content.yml):
  text for sections marked <mark>[Please add content]</mark>
- [Report a website problem](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=3-site-problem.yml)

### What happens next

1. A maintainer reviews the suggestion. It may get questions or a
   `needs-source` label if a reference is needed.
2. Accepted changes are made in the page's Markdown file through a pull
   request that references the issue.
3. When the pull request is merged, the site updates within a few minutes
   and the issue closes automatically.

## Edit a page directly (GitHub users)

The **Edit this page** button (:material-file-edit-outline:) opens the
page's Markdown file on GitHub. Make your change, then choose
**Propose changes** to open a pull request. GitHub will create a copy
(fork) for you if needed.

- Keep section numbers and headings as they are unless the change is about
  structure.
- Cite sources as links, e.g. `[Brandt et al., 2021](https://doi.org/...)`.
- New acronyms go in both `includes/abbreviations.md` and the
  [Glossary](../glossary.md).
- See the [Markdown reference](markdown.md) for formatting.

## Working locally

```sh
uv sync
uv run zensical serve -o
```

Before opening a pull request, run `uv run zensical build --strict` to catch
broken links. If you add, remove or rename a chapter, also update `nav` in
`zensical.toml` and run `uv run scripts/sync_issue_forms.py`.
