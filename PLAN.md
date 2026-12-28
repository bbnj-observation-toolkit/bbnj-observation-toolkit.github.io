# Project plan: BBNJ Observation Toolkit website

Goal: publish a long-form document as a navigable, searchable static website
built with Zensical, maintained in Git, and deployed automatically.

## Phase 0: Foundations (done)

- [x] uv project with Zensical as a locked dev dependency
- [x] Basic Zensical site from the official template
- [x] Tabbed navigation skeleton
- [x] Shared abbreviations file auto-appended to every page
- [x] GitHub Actions: strict build on PRs, deploy to Pages on `main`

## Phase 1: Content conversion

- [x] Import `BBNJ_Guidelines_Scientists_v3.docx` with a re-runnable script
      (pandoc + Lua filter): Introduction page + one page per section 2.N
- [x] Footnotes, tables, links and editor highlights carried over
- [x] "Section 2.x" cross-references turned into links
- [x] Acronym glossary + hover tooltips
- [ ] Decide the source of truth going forward: Word + re-import, or Markdown
- [ ] Fill sections that are still placeholders (2.11, 2.15, 2.19, keywords)
      and resolve highlighted editor notes, in the source document
- [ ] Section numbering: the source skips 2.8; keep or renumber
- [ ] Turn "NOTE:" paragraphs into admonitions (`!!! note`)
- [ ] Shorter nav titles for chapters with long names (e.g. 2.7)

## Phase 2: Navigation and findability

- [ ] Section index pages (`navigation.indexes`) with chapter summaries
- [ ] Turn on `navigation.prune` if the page count gets into the hundreds
- [ ] Check search quality; tune page titles and descriptions
- [ ] Cross-references between chapters (relative links, checked by `--strict`)
- [ ] Optional: instant previews of internal links (preview extension)

## Phase 3: Branding and presentation

- [ ] Logo, favicon, palette (`[project.theme]`)
- [ ] `extra_css` for document-specific styling (figures, tables)
- [ ] Footer: copyright, licence, citation info
- [ ] Repo/edit links (`repo_url`, `edit_uri`, `content.action.edit`)

## Phase 4: Publishing

- [ ] Create the GitHub remote; set Pages source to "GitHub Actions"
- [ ] Set `site_url` in `zensical.toml` (needed for instant nav and sitemap)
- [ ] Optional custom domain (`docs/CNAME`)
- [ ] Optional offline/downloadable build (see Zensical "offline" docs)
- [ ] Optional PDF export: Zensical has no built-in PDF, so evaluate pandoc from the Markdown sources

## Phase 5: Maintenance

- [ ] Contributor guide in `docs/contributing/`
- [ ] Versioned releases of the document (Zensical has no native versioning yet;
      its docs point to a transitional `mike` fork; revisit as Zensical matures)
- [ ] Link checking and accessibility review before each release

## Decisions so far

| Decision | Choice | Reason |
| --- | --- | --- |
| Generator | Zensical | Modern successor to Material for MkDocs; TOML config; fast builds |
| Package manager | uv | Reproducible builds via `uv.lock`, used in CI too |
| Navigation | Explicit `nav` in TOML | Order of a long document must be controlled, not alphabetical |
| Builds | `--strict` everywhere | Catch broken links early in a large cross-referenced document |
