#!/usr/bin/env python3
from pathlib import Path
import xml.etree.ElementTree as ET


def normalize_sitemap(path: Path) -> None:
    tree = ET.parse(path)
    root = tree.getroot()
    entries: dict[str, ET.Element] = {}
    for entry in root.findall("{*}url"):
        loc = entry.find("{*}loc")
        if loc is None or not loc.text:
            raise ValueError("Sitemap entry is missing its URL")
        if loc.text.endswith("/index.html"):
            loc.text = loc.text[:-len("index.html")]
        if loc.text in entries:
            root.remove(entries[loc.text])
        entries[loc.text] = entry
    ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
    tree.write(path, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    normalize_sitemap(Path(__file__).resolve().parent.parent / "_site" / "sitemap.xml")
