# Project plan: BBNJ Observation Toolkit website

Goal: publish a long-form document as a navigable, searchable static website
built with Zensical, maintained in Git, and deployed automatically.

## Phase 0: Foundations (done)

- [x] uv project with Zensical as a locked dev dependency
- [x] Basic Zensical site from the official template
- [x] Multi-part skeleton (Introduction / Parts / Appendices) with tabbed navigation
- [x] Shared abbreviations file auto-appended to every page
- [x] GitHub Actions: strict build on PRs, deploy to Pages on `main`

## Phase 1: Content conversion

- [ ] Get the source document and decide the canonical split (part, then chapter, then section)
- [ ] Convert to Markdown (e.g. `pandoc source.docx -t gfm --extract-media=docs/assets`)
      and clean up headings, tables, and footnotes by hand
- [ ] One file per chapter; keep heading levels consistent (`#` = chapter title)
- [ ] Move images into `docs/assets/<part>/`; add alt text
- [ ] Convert callouts and boxes into admonitions (`!!! note`, `??? tip`)
- [ ] Build the glossary and fill out `includes/abbreviations.md`
- [ ] Replace placeholder nav entries in `zensical.toml`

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
