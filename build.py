"""Turn a spreadsheet CSV into a credited Harlowe anthology. Python 3.9+."""
import argparse
import csv
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from uuid import UUID

def literal(value):
    # Numeric entities keep poem text, including Harlowe punctuation, literal.
    return "".join(f"&#{ord(character)};" for character in value)

def homepage_link(address):
    if not address:
        return ""
    parts = urlsplit(address)
    if parts.scheme not in ("https", "http") or not parts.hostname or parts.username or parts.password or any(ch.isspace() for ch in address):
        raise ValueError("Use a full HTTP(S) homepage or leave it blank.")
    return f'<p><a href="{escape(address, quote=True)}">Author homepage</a></p>'

def build(config_path):
    edition = json.loads(config_path.read_text(encoding="utf-8"))
    title = edition["title"].strip()
    if not title or len(title.splitlines()) != 1:
        raise ValueError("The edition title must fit on one line.")
    metadata = {"ifid": str(UUID(edition["ifid"])).upper(), "format": "Harlowe", "format-version": "3.3.9", "start": "Contents"}
    with (config_path.parent / edition["roster"]).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        expected = {"passage_id", "title", "author", "homepage", "poem"}
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames) or not expected.issubset(reader.fieldnames):
            raise ValueError("The CSV needs five named columns. See the supplied edition.")
        rows = list(reader)
    if not rows:
        raise ValueError("The anthology needs at least one poem.")
    links, poems, seen = [], [], set()
    for row in rows:
        if None in row or any(row[key] is None for key in expected):
            raise ValueError("A CSV row has the wrong number of cells.")
        key = row["passage_id"].strip()
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", key) or key.lower() in seen:
            raise ValueError(f"Each poem needs its own stable passage ID: {key!r}")
        seen.add(key.lower())
        name, credit, poem = (row[col].strip() for col in ("title", "author", "poem"))
        if not name or not credit or not poem:
            raise ValueError(f"Missing title, author or poem for {key}.")
        passage = "Poem-" + key
        label = literal(name + " · " + credit)
        links.append(f'<p>[[{label}->{passage}]]</p>')
        lines = "<br>".join(literal(line) for line in poem.splitlines())
        body = (f'<h1>{literal(name)}</h1><p class="credit">By {literal(credit)}</p>'
                f'<p class="verse">{lines}</p>{homepage_link(row["homepage"].strip())}'
                '<p>[[Back to contents->Contents]]</p>')
        poems.append(f":: {passage}\n{body}")
    editor = '<p><a href="anthology-editor.xlsx" download>Open the editor workbook</a></p>'
    sections = [":: StoryTitle\n" + title, ":: StoryData\n" + json.dumps(metadata), ":: Contents\n<h1>" + literal(title) + "</h1><p>Choose a poem</p>" + "".join(links) + editor, *poems]
    return "\n\n".join(sections) + "\n"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        result = build(args.edition)
    except (ValueError, KeyError, OSError) as error:
        parser.exit(1, str(error) + "\n")
    args.output.write_text(result, encoding="utf-8")
