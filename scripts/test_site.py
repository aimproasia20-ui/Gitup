#!/usr/bin/env python3
"""Fast smoke tests for the standalone Gitup onboarding page."""

from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HTML_FILE = ROOT / "index.html"


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a":
            self.links.append(attrs)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    html = HTML_FILE.read_text(encoding="utf-8")
    parser = SiteParser()
    parser.feed(html)
    parser.close()

    repeated = sorted(identifier for identifier, count in Counter(parser.ids).items() if count > 1)
    require(not repeated, f"Duplicate HTML IDs: {', '.join(repeated)}")

    required_ids = {
        "lang-en", "lang-zh", "path-personal", "path-sme", "steps-nav",
        "panel-1", "panel-2", "panel-3", "panel-4", "panel-5",
        "profile-form", "generate-btn", "preview", "doc-text",
    }
    missing = sorted(required_ids - set(parser.ids))
    require(not missing, f"Missing required page elements: {', '.join(missing)}")
    require("<html lang=\"en\">" in html, "Expected English default document language")
    require("name=\"viewport\"" in html, "Responsive viewport metadata is missing")
    require("繁體中文" in html, "Traditional Chinese language option is missing")
    require("GitHub's own website" in html, "Privacy guidance is missing")

    unsafe_links = [
        link.get("href", "")
        for link in parser.links
        if link.get("target") == "_blank" and "noopener" not in link.get("rel", "").split()
    ]
    require(not unsafe_links, f"New-tab links missing rel=noopener: {unsafe_links}")

    blocks = re.findall(r"<script(?:\s[^>]*)?>(.*?)</script\s*>", html, re.IGNORECASE | re.DOTALL)
    require(bool(blocks), "No inline JavaScript found")
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as script_file:
        script_file.write("\n".join(blocks))
        script_file.flush()
        subprocess.run(["node", "--check", script_file.name], check=True)

    print(f"PASS: HTML smoke checks ({len(parser.ids)} unique IDs, {len(parser.links)} links)")
    print("PASS: inline JavaScript syntax")


if __name__ == "__main__":
    main()
