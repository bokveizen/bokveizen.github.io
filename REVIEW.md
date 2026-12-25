# Redesign review

This historical review compares the pre-release `redesign-v2` work with `master` at `4f3be91`. Counts and verification results describe that snapshot. See the [README](README.md) for current maintenance and release instructions.

## Content

- 33 works across seven publication years, consisting of 23 conference papers, seven journal articles, two preprints and one workshop paper. C23 remains ICLR 2027. C7 uses arXiv. J7, J5 and J3 retain local PDFs and now include DOI links. P2 retains the website and dataset. P1 retains its confirmed code URL.
- The original HTML contained 201 anchor elements with 197 distinct destinations, including the full-size photograph. Every original destination was accounted for after normalizing local absolute URLs. The inventory also checks 87 original files. Legacy paper anchors remain available. Old music and language section fragments on the homepage forward to Beyond Research with JavaScript.
- Three degrees, three research appointments and 27 service records remain. The original education, research and service lists had 8, 4 and 33 detail items respectively. These counts and text were checked after migration. The separate personal page includes all eight music list entries, five language detail items, tools and miscellaneous interests. The quotation appears in the homepage introduction.
- All 33 CV entries now derive from the website records. The rebuilt PDF’s full pdftotext -layout output matched the prior PDF byte for byte. The website shows all RL4CO authors while the CV retains its abbreviated list.
- Local Inter and Manrope fonts, a 22 KB WebP portrait with a full-size original link, and a graph favicon replace the old presentation. Build sources, tests and maintenance instructions live in the repository root and data directory.

## Verification

- Repeated builds produced identical hashes for the three generated HTML pages and publication TeX. Internal file and fragment checks passed. No duplicate IDs or missing original destinations were detected.
- Chromium tested both pages at widths of 375, 390, 768, 1024, 1440 and 1920 pixels. No horizontal overflow or page errors were detected. Tested navigation, persistent theme selection, search, type and year filters, no results, clearing, filtered deep links, clipboard contents, citation preview and download, and 33 visible publications without JavaScript.
- Automated axe checks on the main and personal pages in both themes reported no violations under the selected WCAG A and AA rules. These checks do not certify conformance. Safari, Firefox and physical screen readers were not tested.
- Third-party URLs were preserved based on the earlier link audit and repository inventory. The audit included restricted responses from LinkedIn, Semantic Scholar, anonymous code hosting and Vocal Remover. A successful live response from every third-party server is not guaranteed. No unverified academic profile IDs or paper abstracts were added.
