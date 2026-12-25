"""Render GitHub Pages documents. Local editorial fragments are trusted HTML."""

from html import escape as esc
from pathlib import Path
import json
from records import load, works, types


def fragment(name):
    return Path(f"data/{name}.html").read_text()


def work(w):
    key = w["key"]
    ident = w["id"]
    alias = w.get("alias", "publication-" + ident.lower())
    links = w["links"]
    resources = "".join(
        f'<a href="{esc(url)}">{label.upper() if label == "doi" else label.capitalize()}</a>'
        for label, url in links.items()
        if label != "bib"
    )
    bib = esc(links["bib"])
    citation = esc(
        "\n".join(
            line.rstrip()
            for line in Path(links["bib"]).read_text().strip().splitlines()
        )
    )
    abstract = (
        f"<details><summary>Abstract</summary>{esc(w['abstract'])}</details>"
        if w.get("abstract")
        else ""
    )
    notes = " · ".join(w["notes"])
    authors = esc(w["authors"]).replace("Fanchen Bu", "<strong>Fanchen Bu</strong>")
    extra = " ".join(
        [w["full"], w.get("keywords", ""), w.get("status", types[ident[0]])]
    )
    return f'''<article id="{key}" data-type="{ident[0]}" data-search="{esc(extra)}" itemscope itemtype="https://schema.org/ScholarlyArticle">
    <a id="{alias}" class="number" href="#{key}" aria-label="Permanent link to {ident}">[{ident}]</a>
    <div><h4 itemprop="headline"><a itemprop="url" href="{esc(links["paper"])}">{esc(w["title"])}</a></h4>
    <div class="authors">{authors}</div>
    <div class="resources"><span title="{esc(w["full"])}">{esc(w["venue"])}</span>{resources}
    <a class="bib" href="{bib}">BibTeX</a>
    <button hidden class="copy">Copy BibTeX<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="8" y="8" width="13" height="13" rx="2"/><path d="M15 5V3H3V15H5"/></svg></button></div>
    <template><pre>{citation}</pre><a download href="{bib}">Download BibTeX</a></template>
    <div class="notes">{notes}</div>{abstract}</div></article>'''


years = sorted({w["year"] for w in works}, reverse=True)
filters = "".join(
    f'<option value="{k}">{v}</option>'
    for k, v in types.items()
    if any(w["id"][0] == k for w in works)
)
dates = "".join(f"<option>{y}</option>" for y in years)
papers = "".join(
    f'<div class="year" data-year="{y}"><h3 id="publications-{y}">{y}</h3>'
    + "".join(work(w) for w in works if w["year"] == y)
    + "</div>"
    for y in years
)
NEWS_LIMIT = 5
news_links = [
    f'<a href="#{esc(key)}"><span>{esc(date)}</span><div>{esc(text)}</div></a>'
    for date, text, key in load("news")
]
news = "".join(news_links[:NEWS_LIMIT])
if len(news_links) > NEWS_LIMIT:
    news += (
        '<details><summary><span>Show more ↓</span><span>Show less ↑</span></summary>'
        + "".join(news_links[NEWS_LIMIT:])
        + "</details>"
    )

service = ""
for prefix, title in [("C", "Conferences"), ("J", "Journals")]:
    rows = [r for r in load("service") if r["name"].startswith("[" + prefix)]
    service += f"<details open><summary>{title} · {len(rows)}</summary>"
    for r in rows:
        service += f'<div class="role"><strong>{esc(r["name"])}</strong><ul>{"".join(r["details"])}</ul></div>'
    service += "</details>"

home = (
    fragment("about")
    + f"""
<section id="news"><h2>Recent news</h2>{news}</section>
<section id="publications"><h2 id="7e43ded4-f3ad-41da-a8b3-71d4f932e7f1">Publications</h2>
<div class="filters" hidden>
<input type="search" aria-label="Search publications" placeholder="Search titles, authors, venues…">
<select aria-label="Publication type"><option value="">All types</option>{filters}</select>
<select aria-label="Year"><option value="">All years</option>{dates}</select>
<button id="clear">Clear</button></div>
<div class="meta"><output>{len(works)} works</output> · * Equal contribution · <a href="https://scholar.google.com/citations?user=XjNu7-AAAAAJ">Google Scholar ↗</a> · <a href="https://www.semanticscholar.org/author/Fanchen-Bu/2065674134">Semantic Scholar ↗</a></div>
{papers}</section>
<section class="timeline" id="education">{fragment("education")}</section>
<section class="timeline" id="research-experience">{fragment("research-experience")}</section>
<section id="academic-services"><h2>Academic service</h2>{service}</section>
<section><h2><a href="beyond.html">Beyond research ↗</a></h2>Besides research, I like music, math, thinking, and exercise.</section>
<dialog aria-labelledby="citation"><form method="dialog"><button>Close</button></form><h2 id="citation">BibTeX</h2><div></div><button class="copy">Copy BibTeX</button></dialog>
"""
)
personal = f"""<h1>Beyond research</h1>
<p>I like music, math, thinking, and exercise. Here are some personal favorites.</p>
<div class="jump"><a href="#favorite-music">Music</a> · <a href="#languages">Languages</a> · <a href="#20203e87-3239-4221-935a-e1c1265bac39">Tools</a> · <a href="#3d7c9991-37d1-4009-9640-c3d6c2780de2">Miscellanea</a></div>
<div class="personal"><section id="favorite-music">{fragment("favorite-music")}</section>
<section id="languages">{fragment("languages")}</section>{fragment("more")}</div>"""


def page(file, title, body, description):
    root = "" if file == "index.html" else "index.html"
    base = '<base href="/">' if file == "404.html" else ""
    nav = "".join(
        f'<a href="{root}#{k}">{label}</a>'
        for k, label in [
            ("about", "About"),
            ("publications", "Publications"),
            ("education", "Experience"),
            ("academic-services", "Academic service"),
        ]
    )
    person = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "Person",
            "name": "Fanchen Bu",
            "alternateName": ["卜凡辰", "Vezen"],
            "url": "https://bokveizen.github.io/",
            "affiliation": "KAIST",
        }
    )
    Path(file).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">{base}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{description}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{description}">
<meta property="og:image" content="https://bokveizen.github.io/figs/me_2024b_smaller.jpg">
<script type="application/ld+json">{person}</script>
<link rel="icon" href="assets/graph.svg">
<script>try{{document.documentElement.dataset.theme=localStorage.theme||''}}catch{{}}</script>
<link rel="stylesheet" href="portfolio.css"><script defer src="site.js"></script></head>
<body><a class="skip" href="{file if base else ""}#main">Skip to content</a>
<header><nav aria-label="Main"><a class="brand" href="index.html"><img src="assets/graph.svg" width="29" height="29" alt="">Fanchen Bu</a>
<button id="menu" hidden aria-expanded="false" aria-controls="links">Menu</button>
<div id="links">{nav}<a href="beyond.html">Beyond research</a><a href="files/CV/CV_Fanchen_Bu_latest.pdf">CV ↗</a></div>
<button id="theme" hidden aria-label="Toggle dark mode"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M20 14A9 9 0 0 1 10 3a9 9 0 1 0 10 11Z"/></svg></button></nav></header>
<main id="main">{body}</main>
<footer>Fanchen Bu · <a href="mailto:boqvezen97@kaist.ac.kr">boqvezen97@kaist.ac.kr</a><a href="{file if base else ""}#main">Top ↑</a></footer></body></html>
''')


page(
    "index.html",
    "Fanchen Bu 卜凡辰 · KAIST",
    home,
    "Graph mining, graph algorithms and combinatorial optimization at KAIST. Publications and research experience of Fanchen Bu.",
)
page(
    "beyond.html",
    "Beyond research · Fanchen Bu",
    personal,
    "Music, languages, tools and personal interests of Fanchen Bu.",
)
page(
    "404.html",
    "Page missing · Fanchen Bu",
    '<h1>Page not found</h1><a href="index.html">Return to Fanchen Bu’s homepage</a>',
    "Page not found",
)
