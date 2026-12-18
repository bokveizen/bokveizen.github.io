"""Common publication data and CV typesetting."""

import json
import re
from pathlib import Path


def load(name):
    return json.loads(Path(f"data/{name}.json").read_text())


types = dict(C="Conference", J="Journal", P="Preprint", W="Workshop", S="Software")
works = sorted(load("publications"), key=lambda w: -w["year"])
for field in ("id", "key"):
    assert len({w[field] for w in works}) == len(works), field
for w in works:
    assert isinstance(w["year"], int) and 1900 < w["year"] < 2100
    assert re.fullmatch("[CJWPS][1-9][0-9]*", w["id"])
    assert re.fullmatch(r"[\w.-]+", w["key"]), w["key"]
    assert "Fanchen Bu" in w["authors"] and w["title"] and w["links"]["paper"]
    assert Path(w["links"]["bib"]).read_text().strip().startswith("@")
    for field in ("venue", "full"):
        w[field] = w[field].replace("{year}", str(w["year"]))


def tex(s):
    special = {
        "\\": r"\textbackslash{}",
        "^": r"\textasciicircum{}",
        "~": r"\textasciitilde{}",
    }
    return "".join(special.get(c, "\\" + c if c in "#$%&_{}" else c) for c in s)


def entry(w):
    names = w["authors"]
    if n := w.get("cv_limit"):
        parts = names.split(", ")
        if n < len(parts):
            names = ", ".join(parts[:n]) + f", and {len(parts) - n} Other Authors"
    names = re.sub(r"Fanchen Bu\*?", lambda m: r"\underline{" + m[0] + "}", tex(names))
    return (
        r"  \item [{["
        + w["id"]
        + "]}]\n  "
        + names
        + ".\n  ``"
        + tex(w["title"])
        + ".''\n  "
        + r"\textit{"
        + tex(w["full"])
        + "}"
    )


if __name__ == "__main__":
    Path("files/CV/publications.tex").write_text("\n\n".join(map(entry, works)) + "\n")
