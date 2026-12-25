# Maintaining Fanchen Bu’s academic portfolio

Work from the repository root. Read the relevant part of [README.md](README.md)
for commands and examples. [REVIEW.md](REVIEW.md) records the original redesign.
Use the current sources and Git history for today's site.

## Start with the request

- Run `git status -sb`. Inspect staged and unstaged changes on affected paths
  before building. Even `make check` rewrites tracked outputs. If work overlaps,
  use an isolated copy to verify the intended changes and preserve other edits.
- Follow the owner's scope. For a new paper “as usual”, update the shared record,
  BibTeX, homepage, CV and a short news item. For a single new link, change just
  the resource and affected outputs. Check for an existing record first.
  The CV prints the ID, authors, title and expanded venue (`full`).
  Links, publication notes and the short venue appear only on the site.
- Resolve routine choices from neighboring examples. Verify academic facts with
  the owner’s information, arXiv record, paper, proceedings or publisher. Check
  author order and contribution marks against the paper. Confirm public resources
  against the paper or project. Ask only about material gaps or conflicts.
  Never infer acceptance, awards, author roles or visit attribution from dates.
- Treat tracked material as public. Keep private drafts, personal records,
  credentials, logs, build debris and test dependencies out of patches.
  Leave ignored `_private/` alone except for task-specific scratch work.
  Preview on loopback only. The server exposes the entire working tree.

## Where changes belong

| Request | Authoritative input and related checks |
| --- | --- |
| Publication | `data/publications.json` and the referenced `bib/*.txt`. `records.py` validates, sorts and formats CV entries. `build.py` renders the web entries. |
| Recent news | `data/news.json`. Link to a publication key or existing section ID. |
| Bio, affiliation or contact | `data/about.html` plus relevant title, description, Person JSON-LD and footer in `build.py`. Check the CV header, education and experience. Keep historical affiliations accurate. |
| Degree, thesis, visit or appointment | `data/education.html` or `data/research-experience.html` and the corresponding CV section. Preserve dates, host and supervisor distinctions. |
| Reviewing, chairing or honors | `data/service.json` and the CV's Academic Services or Honors and Awards sections. |
| Beyond research | `data/favorite-music.html`, `data/languages.html`, `data/more.html` and introductory text in `build.py`. Check overlapping CV language facts. |
| Site structure or interaction | `build.py` owns shared navigation, metadata, layouts and the 404 page. `portfolio.css` and `site.js` are served directly. |
| Downloads and visuals | `papers/`, `slides/`, `videos/`, `figs/` and `assets/`. Preserve public paths, case, original photo links, fonts and licenses. Check permission to redistribute files. |

Only publication entries are shared automatically with the CV. Edit
`files/CV/resume.tex` for all other CV content. The alternate résumés and
template examples are separate. Preserve the class, bundled fonts and styles.
Read the [local instructions](notes/AGENTS.md) before working in the
standalone `notes/` tree. Its tmux conventions apply within that scope.
Leave legacy `main.css`, `suggested.css` and `publication_template.html` intact.

Regenerate `index.html`, `beyond.html`, `404.html` and
`files/CV/publications.tex` from source. Include changed outputs with the
inputs. Keep the published PDF at `files/CV/CV_Fanchen_Bu_latest.pdf`.
GitHub Pages serves the checked-in results. Avoid manual output edits.

## Papers and citations

1. **Identify the work.** Search by arXiv ID, DOI, title variants and authors.
   Revisions and acceptances normally update one record. A distinct journal
   extension gets a separate J entry and citation. Add links in both papers'
   `notes` using permanent anchors and correct visible labels, as in the
   EPGM pair. Keep the conference entry and resources.
2. **Choose identifiers.** For a new work, copy the closest record shape,
   clear inherited fields, and give it a unique descriptive permanent `key`.
   Use the next available number above the maximum in the appropriate series
   (C conference, J journal, W workshop, P preprint, S software). Keep unrelated
   numbers stable. Use a numeric year. Within each year follow C/J/P/W/S order,
   highest number first in each group. Both views retain file order within a year.
3. **Enter the facts.** Follow README field conventions. Preserve spelling,
   Unicode, author order, initials and capitalization. Use a single author
   string with the usual commas and final “and”. Mark verified equal contributors
   with a trailing `*`. Keep “Fanchen Bu” literal for automatic emphasis.
   Keep the full web list. Use `cv_limit` only for deliberate CV abbreviation
   as in RL4CO. Check the visible names and omitted count after changes.
4. **Preprint or revision.** Prefer the unversioned HTTPS arXiv abstract link.
   Use the arXiv identifier for `venue` and add a final period for `full`.
   Update title, authors and citation together when a version changes.
   Use a local `@misc` entry with year, eprint, archivePrefix and primaryClass.
5. **Accepted paper.** For a first listing use the confirmed venue type directly.
   For promotion change the P display ID in place, retain the permanent key
   even if it mentions arXiv, and move the record to its new group. Update
   year, short `venue`, expanded `full`, applicable track, notes, status and
   citation. Follow the venue's existing abbreviation, punctuation and
   `{year}` substitution. For example, pair `KDD {year}` with
   `ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD) {year}.`
   For a general acceptance update, prepend news linking to the same key.
   Keep an accessible paper link while awaiting proceedings.
   Omit unavailable optional links. If no paper URL is available, resolve it
   with the owner because the current schema requires one.
6. **Protect links before changing IDs.** The article uses `#key`. Its number
   uses an explicit `alias` or defaults to `publication-` plus the lowercase ID.
   Preserve explicit aliases, including UUIDs. Before changing an ID with an
   implicit alias, save the old value as `alias` so old links still resolve.
   For example, a promoted P2 can keep `"alias": "publication-p2"`.
   Check new aliases against existing IDs and reserved historical anchors.
   If a default collides, assign the new entry a distinct unused alias.
   Check news, related notes, visible references and browser fixtures.
7. **Resources.** Edit `links` in display order. The title and Paper share
   `paper`. Use `code`, `website`, `dataset`, `slides`, `video` and `doi` as
   applicable. Keep accessible PDFs or arXiv alongside official DOI links
   where possible. Use `https://doi.org/…` URLs for DOI links. Test the actual
   destination, including local file case, public access and redirects.
   For a newly released repository, verify it belongs to this work and add
   `links.code`. Report inconclusive access checks as unverified.
8. **BibTeX.** Keep `links.bib` pointed to a local text file. Follow adjacent
   citation style, unique keys, “and” between authors and braces for acronyms.
   Preserve the citation key for corrections. Use verified `@inproceedings`
   or `@article` fields for publication. When replacing a preprint citation
   with a venue citation, keep the old downloadable file accessible. Check
   the inline preview, copy and download against the updated file.

## News and service

- Prepend dated, concise first-person news. The first five entries appear
  immediately. Keep older entries for “Show more”. Use event dates and the
  existing month or range style. Link by key without a leading `#`.
- Examples include `Our paper “…” was accepted at [venue].` and
  `Our new preprint on … is now on arXiv.`
  Use “I” for personal milestones and distinguish defense from graduation.
  Link a visit announcement to `research-experience` and a defense to
  `education`. Keep historical announcements when a paper changes status.
- For confirmed visit connections, use “a result of my research visit to
  [institution]” in news. When the project began there, use this publication
  note with the appropriate institution. The site supplies italics.

  ```html
  Work initiated during my <a href="#research-experience">research visit to KTH</a>.
  ```

- Service identifiers are independent of paper numbers. Extend an existing
  venue's role years or add the next service number in its group, newest first.
  Preserve gaps in years. Keep roles separate. Match the CV numbering and
  use TeX date ranges there. Reviewer awards may appear in web service
  details and separately in CV honors. Confirm award wording and evidence.
- HTML fragments, publication notes and service details are inserted directly.
  Review markup and URLs. Never paste unreviewed external HTML into these fields.

## Verification by change

| Change | Checks |
| --- | --- |
| Documentation only | Verify referenced paths, examples and changed commands. Review the diff. |
| Site data, templates or links | Run `make check`. Inspect the generated changes, destinations and affected sections. Check resource links separately. |
| CV inputs or printed publication changes | Run `make cv` from the root, which includes the site checks. Review the PDF as below. Skip PDF churn for web-only links, notes and news. |
| Layout, CSS or interaction | Start `make serve` in one shell. Run the README browser command in another. Inspect the affected flow at mobile and desktop widths in both themes. Test keyboard focus, no overflow and useful behavior without JavaScript. Stop the server. |

- For the CV, compare `pdftotext -layout files/CV/CV_Fanchen_Bu_latest.pdf -`
  with the intended changes. Check links with `pdfinfo -url files/CV/CV_Fanchen_Bu_latest.pdf` or a viewer.
  Inspect rendered pages for wrapping, author emphasis, page breaks, spacing,
  clipping and new LaTeX warnings. Check downstream pages after reflow.
- `make check` verifies local links, IDs, publication TeX and the migration
  inventory links and assets. It cannot verify external availability, citation accuracy,
  PDF freshness or manually duplicated facts. Check these as applicable.
  Preserve old destinations, filenames and the fragment redirects in `site.js`.
  Investigate missing inventory items before considering a deliberate retirement.
- Preserve the compact academic layout, Inter and Manrope, theme variables,
  responsive grids and accessible contrast. Prefer semantic HTML and native
  controls with optional JS. Retain static navigation, direct BibTeX links,
  search, filters and deep links. Extend `browser.cjs` for changed interactions.
  Avoid unrelated redesigns or dependencies.

## Review and release

- Inspect `git status --short`, `git diff`, new files and `git diff --check`.
  Report what changed, checks run and any limitations. Leave changes local
  unless asked to commit or push. A commit request alone leaves the work local.
- A push request authorizes the necessary commit and release of the requested
  work. Verify the branch, remote and outgoing commits first. Stage only related
  paths or hunks, including affected generated outputs. Review `git diff --cached`
  and `git diff --cached --check`. Preserve unrelated staged and unstaged work.
  Use a concise descriptive commit message. Follow the README release procedure
  for `origin/master`. Avoid destructive resets, force pushes and unrelated merges.
- Confirm the remote commit and check the actual changed content after Pages
  deploys. Test affected navigation, downloads and PDF as relevant. Allow for
  deployment and caching delays. Distinguish a successful push from a verified
  release. Report any remaining blocker accurately.

Update this guide when the owner establishes a recurring preference or a
workflow changes. Keep setup details in the README. Replace stale rules,
link to live examples and keep one-off choices out of permanent guidance.
