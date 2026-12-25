# Fanchen Bu’s portfolio

See [AGENTS.md](AGENTS.md) for maintenance decisions, editorial conventions and checks by task. [REVIEW.md](REVIEW.md) is a snapshot of the original redesign.

Run commands from the repository root with Python 3.10+ and Make. The site build uses only Python’s standard library. Check in the generated pages and CV so GitHub Pages needs no build tools.

- `make serve` builds, checks and serves at http://127.0.0.1:8765. Stop with Ctrl+C. This serves the working tree, so keep it on loopback.
- `make check` regenerates index.html, beyond.html, 404.html and files/CV/publications.tex, then validates IDs, fragments, local destinations, CV source and original resources. Rerun after source edits. The preview server does not watch files.
- `make cv` also compiles files/CV/CV_Fanchen_Bu_latest.pdf with latexmk and XeLaTeX. Inspect the PDF and use `pdftotext -layout files/CV/CV_Fanchen_Bu_latest.pdf -` to review text. The nonpublication source is files/CV/resume.tex.
- `make browser` tests against the running server in Chromium. For optional browser dependencies use `npm install --prefix _private/test playwright@1.66.1 @axe-core/playwright@4.14.1` and `NODE_PATH="$PWD/_private/test/node_modules" CHROMIUM=/usr/bin/chromium make browser`. Screenshots go in _private/review. Adjust CHROMIUM for your system. The regression test includes the original ICLR paper.
- Check `git diff` after rebuilding. An unchanged source tree should produce the same pages and publication TeX. PDF timestamps may differ.

## Edit content

- For a preprint, duplicate a P record in data/publications.json. Give it a permanent descriptive key using letters, numbers, hyphens or underscores. Use the next P number for id. Enter the title without a terminal period, authors in order with * on equal contributors, numeric year, venue such as arXiv:1234.56789 and full with the same text followed by a period for the CV. Enter plain text, never TeX. Within each year the file order controls display.
- Add the BibTeX file in bib/ and set links.bib to the relative path. Set links.paper, then add code, website, dataset, slides, video or doi as appropriate. Use project-relative local paths. Optional abstract, keywords and status are plain strings. Notes are an array of trusted HTML strings for awards, tracks and links to related papers. Optional cv_limit shortens only the CV author list.
- On acceptance, keep the key and any explicit alias. If the record uses the default number anchor, save its current value as an explicit alias before changing the ID (see [AGENTS.md](AGENTS.md#papers-and-citations)). Change the display ID to the next C, J or W number. Prefix determines the type. Update year, venue, full, notes, citation and resources. Use e.g. "ICLR {year}" and "International Conference on Learning Representations (ICLR) {year}." Place the record in its new position, and check cross-references without renumbering unrelated works. Stable links use #key. Run `make cv`. Keep previously published files accessible.
- Add news at the top of data/news.json as [date, text, destination key or section ID]. Keep older entries in place. The homepage shows the first five in file order and puts the rest under “Show more”.
- Service records in data/service.json use [C…] or [J…] in the name and trusted HTML list items in details.
- Edit data/about.html, education.html and research-experience.html for academic information, and favorite-music.html, languages.html and more.html for personal lists. Edit the introductory text and page structure in build.py. Preserve IDs. All editorial HTML is trusted and must be reviewed before publishing.
- portfolio.css holds theme variables and responsive rules. site.js adds optional interactions. Local font licenses accompany the assets. The original main.css, suggested.css and publication_template.html are retained for compatibility and are not build inputs.
- data/inventory.json is the original migration baseline. If deliberately retiring a destination, record the reason and update the baseline in the same reviewed change.

## Release

Review affected pages locally on mobile and desktop and inspect any changed CV. With explicit push approval, publish the reviewed changes from `master` using `git push origin master`. If working on another branch, first integrate the reviewed work into `master` within the approved scope. Verify the live [homepage](https://bokveizen.github.io/), affected navigation and any changed downloads after GitHub Pages deploys.
