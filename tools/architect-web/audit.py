"""Offline, read-only ARCHITECT-WEB audit. Python 3.9+. See README.md."""
import argparse
from collections import Counter
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

PINS = {"website": "a3f659d304a9f942afb4240b5ff70356f6a084a6",
        "os": "5a59a8f3d2e60640f212e9259416898aa91ade1e"}
WATCH = re.compile(r"system live|SSE: offline|sub-5mm|5\s?mm|150\s?ms|validated|certifi|gold-tier|pre-seed|99\.8%", re.I)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.refs = set()
        self.assets = set()
        self.sections = []
        self.flags = []
        self.skip = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style"):
            self.skip = True
        if a.get("id"):
            self.ids[a["id"]] += 1
        if tag == "section":
            self.sections.append(a.get("id"))
        href = a.get("href") or ""
        if tag == "a" and href.startswith("#") and len(href) > 1:
            self.refs.add(href[1:])
        url = href if tag == "link" else a.get("src")
        if url and not url.startswith(("data:", "blob:")):
            self.assets.add(url.split("?")[0])

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = False

    def handle_data(self, data):
        if not self.skip and WATCH.search(data):
            self.flags.append([self.getpos()[0], " ".join(data.split())[:180]])


def inspect(raw):
    source = raw.decode("utf-8-sig")
    page = Page()
    page.feed(source)
    page.close()
    return dict(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
                blob=hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest(),
                sections=page.sections, assets=sorted(page.assets),
                duplicate_ids=sorted(k for k, n in page.ids.items() if n > 1),
                unresolved_static_fragments=sorted(page.refs - page.ids.keys()),
                review_only=page.flags,
                random_lines=[i for i, s in enumerate(source.splitlines(), 1) if "Math.random(" in s],
                loopback_lines=[i for i, s in enumerate(source.splitlines(), 1)
                                if re.search(r"(localhost|127\.0\.0\.1):\d+", s)])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("website", type=Path)
    parser.add_argument("--os", type=Path)
    parser.add_argument("--public", type=Path)
    args = parser.parse_args()
    pages = {k: inspect(v.read_bytes()) for k, v in vars(args).items() if v}
    drift = [k for k in PINS if k in pages and pages[k]["blob"] != PINS[k]]
    matches = None
    if "public" in pages:
        matches = [k for k, h in PINS.items() if pages["public"]["blob"] == h]
    print(json.dumps(dict(pages=pages, pin_mismatches=drift,
                          public_byte_matches=matches), indent=2))
    return int(bool(drift))


if __name__ == "__main__":
    sys.exit(main())
