#!/usr/bin/env python3
"""Check every skills/*/SKILL.md against the Agent Skills format.

Each SKILL.md must start with YAML front matter that holds:

- ``name``: lowercase letters, digits and single hyphens, at most 64
  characters, the same as the skill's folder name;
- ``description``: a non-empty string of at most 1,024 characters.

and a non-empty body after it. Exits 1 and lists every problem found.

    pip install pyyaml
    python scripts/check_skills.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - CI installs it
    sys.exit("check_skills.py needs PyYAML: pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024


def check(skill_file: Path) -> list[str]:
    folder = skill_file.parent.name
    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return ["does not start with YAML front matter ('---')"]
    try:
        _, front, body = text.split("---\n", 2)
    except ValueError:
        return ["front matter is not closed with '---'"]
    try:
        meta = yaml.safe_load(front) or {}
    except yaml.YAMLError as e:
        return [f"front matter is not valid YAML: {e}"]
    if not isinstance(meta, dict):
        return ["front matter is not a mapping"]

    problems = []
    name = meta.get("name")
    if not isinstance(name, str) or not name:
        problems.append("missing 'name'")
    else:
        if not NAME.match(name):
            problems.append(f"name {name!r} must be lowercase letters, digits and single hyphens")
        if len(name) > MAX_NAME:
            problems.append(f"name is {len(name)} characters; the limit is {MAX_NAME}")
        if name != folder:
            problems.append(f"name {name!r} does not match its folder {folder!r}")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append("missing 'description'")
    elif len(description) > MAX_DESCRIPTION:
        problems.append(f"description is {len(description)} characters; the limit is {MAX_DESCRIPTION}")
    if not body.strip():
        problems.append("has no instructions after the front matter")
    return problems


def main() -> int:
    skill_files = sorted(SKILLS.glob("*/SKILL.md"))
    if not skill_files:
        print("No skills found under skills/.", file=sys.stderr)
        return 1
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    failed = False
    for folder in folders:
        if not (folder / "SKILL.md").exists():
            print(f"skills/{folder.name}: no SKILL.md")
            failed = True
    for skill_file in skill_files:
        problems = check(skill_file)
        label = skill_file.relative_to(ROOT).as_posix()
        if problems:
            failed = True
            for problem in problems:
                print(f"{label}: {problem}")
        else:
            print(f"{label}: ok")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
