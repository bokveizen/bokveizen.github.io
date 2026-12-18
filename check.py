from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from records import load, works, entry


class Audit(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(Path(path).read_text())

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            assert a["id"] not in self.ids, a["id"]
            self.ids.add(a["id"])
        for key in ["href", "src"]:
            if key in a:
                self.links.append(a[key])


pages = {p: Audit(p) for p in ["index.html", "beyond.html", "404.html"]}


def local(link):
    return link.removeprefix("https://bokveizen.github.io/")


all_links = set()
for name, page in pages.items():
    for link in page.links:
        url = urlsplit(local(link))
        all_links.add(local(link))
        if url.scheme or link == "/":
            continue
        dest = unquote(url.path) or name
        assert Path(dest).is_file(), dest
        if url.fragment:
            assert url.fragment in pages[dest].ids, link
baseline = load("inventory")
missing = {local(link) for link in baseline["links"]} - all_links
print("Missing:", missing)
assert not missing
assert all(Path(p).exists() for p in baseline["assets"])
assert all(w["key"] in pages["index.html"].ids for w in works)
assert (
    Path("files/CV/publications.tex").read_text()
    == "\n\n".join(map(entry, works)) + "\n"
)
print(len(works), "works,", len(baseline["links"]), "original links checked")
