#!/usr/bin/env python3
"""Check skills/*/SKILL.md against the Agent Skills front matter rules.

Spec: https://agentskills.io/specification

This repo also requires a short house style so the files stay usable:

- name matches the folder
- description is one line and says when to use the skill
- the body has Instructions, Inputs, Steps, Output, and Example
- the example calls the scenario fictional and the figures illustrative
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MAX_NAME = 64
MAX_DESCRIPTION = 1024
REQUIRED_SECTIONS = (
    "## Instructions",
    "## Inputs",
    "## Steps",
    "## Output",
    "## Example",
)
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_frontmatter(raw: str) -> dict:
    """Parse the small YAML subset these skills use.

    Supported shape: single-line scalars, plus one level of nested string map
    for metadata. Values may be plain, double quoted, or single quoted.
    """
    data: dict = {}
    lines = raw.split("\n")
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.strip() == "":
            index += 1
            continue
        if "\t" in line:
            raise ValueError("tabs are not allowed in front matter")
        if line.startswith(" "):
            raise ValueError(f"unexpected indent near {line.strip()}")
        if ":" not in line:
            raise ValueError(f"expected key: value near {line.strip()}")
        key, rest = line.split(":", 1)
        key = key.strip()
        if key in data:
            raise ValueError(f"duplicate key {key}")
        rest = rest.strip()
        if rest == "":
            block: dict[str, str] = {}
            index += 1
            while index < len(lines) and lines[index].startswith("  "):
                inner = lines[index]
                if "\t" in inner:
                    raise ValueError("tabs are not allowed in front matter")
                stripped = inner.strip()
                if stripped == "":
                    index += 1
                    continue
                if ":" not in stripped:
                    raise ValueError(f"expected key: value near {stripped}")
                inner_key, inner_value = stripped.split(":", 1)
                inner_key = inner_key.strip()
                if inner_key in block:
                    raise ValueError(f"duplicate key {key}.{inner_key}")
                block[inner_key] = unquote(inner_value.strip())
                index += 1
            data[key] = block
            continue
        data[key] = unquote(rest)
        index += 1
    return data


def split_document(text: str) -> tuple[dict, str]:
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    if normalized.startswith("\ufeff"):
        raise ValueError("remove the byte order mark at the start of the file")
    if not normalized.startswith("---\n"):
        raise ValueError("file must start with --- front matter")
    end = normalized.find("\n---\n", 4)
    if end == -1:
        raise ValueError("closing --- for front matter was not found")
    raw = normalized[4:end]
    body = normalized[end + 5 :]
    return parse_frontmatter(raw), body


def section_bodies(body: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    current = None
    bucket: list[str] = []
    for line in body.split("\n"):
        if line.startswith("## "):
            if current is not None:
                sections[current] = "\n".join(bucket).strip()
            current = line.strip()
            bucket = []
        elif current is not None:
            bucket.append(line)
    if current is not None:
        sections[current] = "\n".join(bucket).strip()
    return sections


def validate_name(name: str, folder: str) -> list[str]:
    errors = []
    if not isinstance(name, str) or name.strip() == "":
        return ["name must be a non-empty string"]
    if name != name.strip():
        errors.append("name must not have surrounding spaces")
    if len(name) > MAX_NAME:
        errors.append(f"name is {len(name)} characters, max is {MAX_NAME}")
    if name != folder:
        errors.append(f"name {name!r} must match the folder {folder!r}")
    if name.startswith("-") or name.endswith("-") or "--" in name:
        errors.append("name must not start or end with a hyphen or contain --")
    allowed = set("abcdefghijklmnopqrstuvwxyz0123456789-")
    if name == "" or any(char not in allowed for char in name):
        errors.append("name must be lowercase letters, numbers, and single hyphens")
    return errors


def validate_document(folder: str, text: str) -> list[str]:
    errors: list[str] = []
    try:
        frontmatter, body = split_document(text)
    except ValueError as exc:
        return [str(exc)]

    unknown = sorted(set(frontmatter) - ALLOWED_KEYS)
    if unknown:
        errors.append("unknown front matter keys: " + ", ".join(unknown))

    name = frontmatter.get("name")
    if not isinstance(name, str):
        errors.append("name is required")
    else:
        errors.extend(validate_name(name, folder))

    description = frontmatter.get("description")
    if not isinstance(description, str):
        errors.append("description is required")
    else:
        if description.strip() == "":
            errors.append("description must not be empty")
        if len(description) > MAX_DESCRIPTION:
            errors.append(
                f"description is {len(description)} characters, max is {MAX_DESCRIPTION}"
            )
        if "\n" in description:
            errors.append("description must be a single line")
        if "use when" not in description.lower():
            errors.append('description must say when to use the skill ("Use when")')

    license_name = frontmatter.get("license")
    if license_name != "MIT":
        errors.append("license must be MIT")

    metadata = frontmatter.get("metadata")
    if metadata is not None:
        if not isinstance(metadata, dict) or not metadata:
            errors.append("metadata must be a map of strings")
        else:
            for key, value in metadata.items():
                if not isinstance(value, str) or value.strip() == "":
                    errors.append(f"metadata.{key} must be a non-empty string")

    if body.strip() == "":
        errors.append("body after the front matter is empty")
        return errors

    sections = section_bodies(body)
    for heading in REQUIRED_SECTIONS:
        content = sections.get(heading, "")
        if content.strip() == "":
            errors.append(f"missing section {heading}")
    example = sections.get("## Example", "")
    lowered = example.lower()
    if "fictional" not in lowered:
        errors.append("example must say the scenario is fictional")
    if "illustrative" not in lowered:
        errors.append("example must say the figures are illustrative")
    return errors


def validate_tree() -> list[str]:
    errors: list[str] = []
    if not SKILLS_DIR.is_dir():
        return ["skills/ directory is missing"]
    folders = sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())
    if len(folders) < 8:
        errors.append(f"expected at least 8 skills, found {len(folders)}")
    for folder in folders:
        skill_file = folder / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{folder.name}: SKILL.md is missing")
            continue
        text = skill_file.read_text(encoding="utf-8")
        for problem in validate_document(folder.name, text):
            errors.append(f"{folder.name}: {problem}")
    return errors


GOOD_SAMPLE = """---
name: demo-skill
description: "Does a small job. Use when the user asks for the demo skill."
license: MIT
metadata:
  author: Chris English
  version: "1.0"
---

## Instructions
Do the job with the notes provided.

## Inputs
A short note.

## Steps
1. Read the note.

## Output
A short paragraph.

## Example
Example only. The people are fictional. Every figure is illustrative.
"""


def self_test() -> list[str]:
    """Run the checker against a few bad documents and one good one."""
    failures: list[str] = []

    def expect(label: str, text: str, snippet: str, folder: str = "demo-skill") -> None:
        found = validate_document(folder, text)
        if not any(snippet in problem for problem in found):
            failures.append(f"{label}: expected {snippet!r}, got {found}")

    good = validate_document("demo-skill", GOOD_SAMPLE)
    if good:
        failures.append(f"good sample should pass, got {good}")

    expect("missing front matter", "Hello\n", "must start with ---")
    expect(
        "bad name",
        GOOD_SAMPLE.replace("name: demo-skill", "name: Demo"),
        "must match the folder",
    )
    expect(
        "empty description",
        GOOD_SAMPLE.replace(
            'description: "Does a small job. Use when the user asks for the demo skill."',
            'description: ""',
        ),
        "must not be empty",
    )
    long_description = "Use when " + ("a" * 1100)
    expect(
        "long description",
        GOOD_SAMPLE.replace(
            'description: "Does a small job. Use when the user asks for the demo skill."',
            f'description: "{long_description}"',
        ),
        "max is 1024",
    )
    expect(
        "missing example label",
        GOOD_SAMPLE.replace("fictional", "made up").replace("illustrative", "sample"),
        "fictional",
    )
    return failures


def main(argv: list[str]) -> int:
    errors = validate_tree()
    if "--self-test" in argv:
        errors.extend(self_test())
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        print(f"{len(errors)} problem(s)", file=sys.stderr)
        return 1
    count = len([path for path in SKILLS_DIR.iterdir() if path.is_dir()])
    print(f"ok: {count} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
