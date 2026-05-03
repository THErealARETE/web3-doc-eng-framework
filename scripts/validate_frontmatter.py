#!/usr/bin/env python3
"""
CI script: validates that every Markdown file in /docs has required frontmatter.
Fails the build if any page is missing title or description metadata.
"""

import sys
from pathlib import Path

REQUIRED_FIELDS = ["title", "description"]
DOCS_DIR = Path("docs")
errors = []

for md_file in DOCS_DIR.rglob("*.md"):
    content = md_file.read_text()

    if not content.startswith("---"):
        errors.append(f"MISSING frontmatter block: {md_file}")
        continue

    end = content.find("---", 3)
    if end == -1:
        errors.append(f"MALFORMED frontmatter (no closing ---): {md_file}")
        continue

    frontmatter = content[3:end]
    for field in REQUIRED_FIELDS:
        if f"{field}:" not in frontmatter:
            errors.append(f"MISSING '{field}' in frontmatter: {md_file}")

if errors:
    print("Frontmatter validation failed:\n")
    for e in errors:
        print(f"  {e}")
    sys.exit(1)

print(f"Frontmatter valid across {len(list(DOCS_DIR.rglob('*.md')))} pages.")
