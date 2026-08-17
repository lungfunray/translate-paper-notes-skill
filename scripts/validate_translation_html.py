#!/usr/bin/env python3
"""Validate a standalone bilingual paper-translation HTML artifact."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import sys


FORCED_TONE = (
    "我认为",
    "我觉得",
    "我需要",
    "我的综述",
    "我的一句话",
    "我把",
    "我从",
    "我会",
    "我准备",
    "你的综述",
    "建议你",
    "你可以",
)


class PaperHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.hrefs: list[str] = []
        self.images: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        values = dict(attrs)
        if "id" in values:
            self.ids.add(values["id"])
        if tag == "a" and values.get("href", "").startswith("#"):
            self.hrefs.append(values["href"][1:])
        if tag == "img":
            self.images.append(values)


def block_contents(text: str, pattern: str) -> list[str]:
    return re.findall(pattern, text, flags=re.S | re.I)


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")

    placeholders = sorted(
        set(re.findall(r"\{\{(?:DOCUMENT_ID|DOCUMENT_TITLE|SHORT_TITLE|TOC_ITEMS|PAPER_INFORMATION|DOCUMENT_CONTENT)\}\}", text))
    )
    if placeholders:
        errors.append("Unresolved template placeholders remain: " + ", ".join(placeholders))
    if "精读笔记" in text or "【】" in text:
        errors.append("Obsolete or empty reading-note labels remain.")
    if re.search(r"翻译与(?:<|$)", text):
        errors.append("A dangling '翻译与' title remains.")

    pairs = block_contents(
        text, r'<div\s+class=["\']paragraph-pair["\']>(.*?)</div>'
    )
    if not pairs:
        errors.append("No bilingual paragraph blocks were found.")
    for index, pair in enumerate(pairs, 1):
        if not re.search(r'class=["\'][^"\']*\ben\b', pair):
            errors.append(f"Paragraph pair {index} has no English block.")
        if not re.search(r'class=["\'][^"\']*\bzh\b', pair):
            errors.append(f"Paragraph pair {index} has no Chinese block.")

    notes = block_contents(
        text, r'<div\s+class=["\']integrated-note["\']>(.*?)</div>'
    )
    if not notes:
        errors.append("No analytical note blocks were found.")

    summaries = block_contents(text, r"<article\b[^>]*>(.*?)</article>")
    scoped = notes + summaries
    for index, block in enumerate(scoped, 1):
        plain = re.sub(r"<[^>]+>", " ", block)
        hits = [phrase for phrase in FORCED_TONE if phrase in plain]
        if hits:
            errors.append(
                f"Note/summary block {index} contains forced or reader-directed tone: "
                + ", ".join(hits)
            )

    parser = PaperHTMLParser()
    parser.feed(text)
    missing_targets = sorted({target for target in parser.hrefs if target not in parser.ids})
    if missing_targets:
        errors.append("Broken table-of-contents anchors: " + ", ".join(missing_targets))

    for index, image in enumerate(parser.images, 1):
        src = image.get("src", "")
        if not src.startswith("data:image/"):
            errors.append(f"Image {index} is not embedded as a data URI.")
        if not image.get("alt", "").strip():
            errors.append(f"Image {index} has no alt text.")

    if "<style" not in text or "<script" not in text:
        errors.append("Embedded CSS or JavaScript is missing.")
    if not re.search(r'id=["\']toggle-en["\']', text):
        errors.append("The English visibility control is missing.")
    if not re.search(r"body\.hide-en\s+\.en", text):
        errors.append("The CSS rule for hiding English is missing.")
    if not re.search(r"\.toc\s+a\.active", text):
        errors.append("The active table-of-contents link style is missing.")
    if not re.search(r'data-toc-scrollspy=["\']v1["\']', text):
        errors.append("The scroll-synchronized table-of-contents script is missing.")
    if "sidebar.scrollTop" not in text or "aria-current" not in text:
        errors.append("The table-of-contents script does not keep the active link visible and accessible.")
    if "toc-sticky-fix-v1" not in text or not re.search(r"\.layout\s*\{[^}]*align-items\s*:\s*start", text, re.S):
        errors.append("The desktop grid does not contain the sticky-sidebar alignment fix.")
    if re.search(r"(?:html|body)\s*\{[^}]*overflow-x\s*:\s*hidden", text, re.S):
        errors.append("html/body uses overflow-x:hidden, which can break the sticky sidebar; use overflow-x:clip.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("html", type=Path)
    args = parser.parse_args()

    if not args.html.is_file():
        print(f"ERROR: file not found: {args.html}", file=sys.stderr)
        return 2

    try:
        errors = validate(args.html)
    except UnicodeDecodeError:
        print("ERROR: HTML is not valid UTF-8.", file=sys.stderr)
        return 2

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print(f"OK: {args.html}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
