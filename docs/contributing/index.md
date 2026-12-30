---
hide:
  - navigation
  - toc
---

# Help shape the Toolkit

The BBNJ Observation Toolkit is a living community resource, built by and for the ocean community. Your expertise helps keep these guidelines accurate, relevant, and useful.

Whether you have a small correction, a new resource, or expertise to share, we welcome your contribution.

## Where your expertise is needed

All guidelines are open to community review and improvement. Throughout the Toolkit, you will also find targeted invitations highlighting areas where community expertise is particularly needed.

<span class="contribution-button expand" markdown>:lucide-file-pen-line: Contribute additional guidance →</span>

Existing guidance would benefit from further development, additional detail, recommended practices, standards, or supporting resources.

<span class="contribution-button missing" markdown>:lucide-file-plus: Contribute missing content →</span>

An identified gap where new guidance or content is needed.

**Every contribution counts.** You do not need to write an entire section or provide publication-ready text. Suggested wording, relevant references, examples, standards, and practical recommendations are all valuable contributions.

## How to share your expertise

You don't need technical or coding experience to contribute. Choose the option that best describes how you'd like to help.

<div class="grid cards contribution-cards" markdown>
-   :lucide-message-square-plus: **Suggest an update**

    ---

    Suggest corrections, update outdated information, recommend new resources, or flag broken links.

    [Suggest an update →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=1-content-update.yml)

-   :lucide-book-open: **Contribute missing content**

    ---

    Share your expertise and help fill gaps in the guidelines, including sections marked <mark>[Please add content]</mark>.

    [Contribute content →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=2-missing-content.yml)

-   :lucide-flag: **Report a website problem**

    ---

    Help us improve the online Toolkit by reporting technical problems, display issues, or navigation difficulties.

    [Report a problem →](https://github.com/bbnj-observation-toolkit/bbnj-observation-toolkit.github.io/issues/new?template=3-site-problem.yml)

-   :lucide-git-pull-request: **Edit the guidelines directly**

    ---

    Comfortable working with GitHub? Propose changes directly to the guidelines through a pull request.

    [Learn how to edit directly →](#how-to-edit-the-guidelines-directly)

</div>

You can also use the **Suggest an update** button (:lucide-message-square-plus:) at the top of any page to open a form with the page information already filled in.

A free [GitHub account](https://github.com/signup) is currently required to submit contributions.

## How your contribution is reviewed

<div class="contribution-process" markdown>

<div class="contribution-step" markdown>

:lucide-send:

**1. Submit**

Share your suggestion, correction, or new content.

</div>

<div class="contribution-step" markdown>

:lucide-users:

**2. Review**

A maintainer reviews your contribution and may ask questions or request supporting references.

</div>

<div class="contribution-step" markdown>

:lucide-file-check:

**3. Update**

Accepted changes are incorporated through a pull request. Once merged, the website updates and the associated issue is closed automatically when properly linked.

</div>

</div>

## How to edit the guidelines directly

For contributors comfortable using GitHub, the **Edit this page** button (:material-file-edit-outline:) opens the page's Markdown file on GitHub.

Make your change, then choose **Propose changes** to open a pull request. GitHub will create a copy (fork) for you if needed.

When editing the guidelines:

- Keep section numbers and headings as they are unless the change is about structure.
- Cite sources as links, e.g. `[Brandt et al., 2021](https://doi.org/...)`.
- Add new acronyms to both `includes/abbreviations.md` and the [Glossary](../glossary.md).
- See the [Markdown reference](markdown.md) for formatting.

## Where to find technical resources

For contributors and maintainers working directly with the website.

### Markdown reference

New to Markdown or need a quick refresher?

[Markdown in 5 minutes →](markdown.md)

### Working locally

```sh
uv sync
uv run zensical serve -o
```

Before opening a pull request, run `uv run zensical build --strict` to catch broken links.

If you add, remove or rename a chapter, also update `nav` in `zensical.toml` and run `uv run scripts/sync_issue_forms.py`.
