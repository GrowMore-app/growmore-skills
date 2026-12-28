"""Fails when a relative link or image in a Markdown file points at nothing. Used by CI."""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", ".venv", "node_modules"}
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)|<(?:img|a)\s[^>]*(?:src|href)=\"([^\"]+)\"")


def main() -> int:
    broken: list[str] = []
    for doc in ROOT.rglob("*.md"):
        if SKIP & set(doc.relative_to(ROOT).parts):
            continue
        for match in LINK.finditer(doc.read_text(encoding="utf-8")):
            target = (match.group(1) or match.group(2)).split("#")[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (doc.parent / target).exists():
                broken.append(f"{doc.relative_to(ROOT)}: {target}")
    for line in broken:
        print("broken link:", line)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
