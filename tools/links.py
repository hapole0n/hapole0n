"""Links to the projects in README.md and README.pl.md, kept in one place: tools/cards.json.

When a repository becomes public, set "public" to true there and run:  python tools/links.py
It writes the cards between <!-- cards:start --> and <!-- cards:end --> and turns the text between
<!-- repo:NAME --> and <!-- /repo --> into a link, or back into plain text. Such a mark must not be the first
thing in a line: Markdown takes the whole line for HTML then and shows no link.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GITHUB = "https://github.com/hapole0n/"


def cards(entries: list[dict], lang: str) -> str:
    rows = []
    for e in entries:
        img = f'<img src="assets/cards/{e["repo"]}.{lang}.webp" width="400" alt="{e[lang]}">'
        rows.append(f'<a href="{GITHUB}{e["repo"]}">{img}</a>' if e["public"] else img)
    return '<p align="center">\n' + "\n".join(rows) + "\n</p>"


def link_words(text: str, public: set[str]) -> str:
    def one(m: re.Match) -> str:
        words = re.sub(r"^\[(.*)\]\(.*\)$", r"\1", m[2])
        return f"<!-- repo:{m[1]} -->" + (f"[{words}]({GITHUB}{m[1]})" if m[1] in public else words) + "<!-- /repo -->"
    return re.sub(r"<!-- repo:([\w.-]+) -->(.*?)<!-- /repo -->", one, text)


def update(text: str, entries: list[dict], lang: str) -> str:
    block = f"<!-- cards:start -->\n{cards(entries, lang)}\n<!-- cards:end -->"
    text = re.sub(r"<!-- cards:start -->.*?<!-- cards:end -->", lambda _: block, text, flags=re.S)
    return link_words(text, {e["repo"] for e in entries if e["public"]})


if __name__ == "__main__":
    data = json.loads((ROOT / "tools" / "cards.json").read_text(encoding="utf-8"))
    for name, lang in (("README.md", "en"), ("README.pl.md", "pl")):
        path = ROOT / name
        path.write_text(update(path.read_text(encoding="utf-8"), data, lang), encoding="utf-8", newline="\n")
        print(name, "updated")
