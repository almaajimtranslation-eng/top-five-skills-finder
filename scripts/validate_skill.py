#!/usr/bin/env python3
"""Validate the Top Five Skills Finder package structure."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "top-five-skills-finder" / "SKILL.md"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"

REQUIRED_FIELDS = [
    "Title:",
    "One-line description:",
    "Platform compatibility:",
    "Use case:",
    "Prompt template:",
    "Source:",
    "Scores:",
]

REQUIRED_MARKERS = [
    "[Assumption]",
    "[No search access]",
    "Not returned:",
    "unverified",
]


def fail(message: str) -> None:
    print(f"Validation failed: {message}")
    sys.exit(1)


def main() -> None:
    if not SKILL.exists():
        fail(f"missing {SKILL.relative_to(ROOT)}")

    text = SKILL.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")

    parts = text.split("---\n", 2)
    if len(parts) < 3:
        fail("SKILL.md frontmatter is not closed")

    frontmatter = parts[1]
    name = re.search(r"^name:\s*(.+)$", frontmatter, flags=re.MULTILINE)
    description = re.search(r"^description:\s*(.+)$", frontmatter, flags=re.MULTILINE)

    if not name or not name.group(1).strip():
        fail("no name found in SKILL.md frontmatter")
    if name.group(1).strip() != "top-five-skills-finder":
        fail("SKILL.md name must be top-five-skills-finder")
    if not description or not description.group(1).strip():
        fail("no description found in SKILL.md frontmatter")
    if len(description.group(1).strip()) > 1024:
        fail("SKILL.md description is longer than 1024 characters")

    for field in REQUIRED_FIELDS:
        if field not in text:
            fail(f"required output field missing: {field}")

    for marker in REQUIRED_MARKERS:
        if marker not in text:
            fail(f"required marker missing: {marker}")

    if not PLUGIN.exists():
        fail(f"missing {PLUGIN.relative_to(ROOT)}")

    try:
        plugin = json.loads(PLUGIN.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        fail(f"plugin.json is not valid JSON: {error}")

    for key in ["name", "description", "version", "author"]:
        if key not in plugin:
            fail(f"plugin.json missing required field: {key}")
    if plugin["name"] != "top-five-skills-finder":
        fail("plugin.json name must be top-five-skills-finder")
    if not isinstance(plugin["author"], dict) or not plugin["author"].get("name"):
        fail("plugin.json author must be an object with a name")
    if "keywords" in plugin and not isinstance(plugin["keywords"], list):
        fail("plugin.json keywords must be an array")

    print("Validation passed: SKILL.md description, required fields, and plugin.json are present.")


if __name__ == "__main__":
    main()
