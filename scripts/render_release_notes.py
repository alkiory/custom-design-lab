#!/usr/bin/env python3
"""Render a stable GitHub Release title and body from the project changelog."""

import argparse
import re
import sys
from datetime import date
from pathlib import Path


TAG_PATTERN = re.compile(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\Z")
PLACEHOLDER_PATTERN = re.compile(r"\{\{([^{}]+)\}\}")
DATE_PATTERN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}\Z")


def version_from_tag(tag):
    match = TAG_PATTERN.fullmatch(tag)
    if match is None:
        raise ValueError(f"Tag must use stable SemVer form vMAJOR.MINOR.PATCH: {tag}")
    return ".".join(match.groups())


def version_from_skill(skill):
    if not skill.startswith("---\n"):
        raise ValueError("Skill frontmatter is missing")
    parts = skill.split("---", 2)
    if len(parts) != 3:
        raise ValueError("Skill frontmatter is not closed")

    versions = re.findall(r'(?m)^  version: "([0-9]+\.[0-9]+\.[0-9]+)"$', parts[1])
    if len(versions) != 1:
        raise ValueError("Skill frontmatter must contain exactly one quoted metadata.version")
    return versions[0]


def changelog_entry(changelog, version):
    lines = changelog.splitlines()
    matching_indexes = []

    for index, line in enumerate(lines):
        match = re.fullmatch(r"## \[([^\]]+)\] - ([0-9]{4}-[0-9]{2}-[0-9]{2})", line)
        if match is None or match.group(1) != version or DATE_PATTERN.fullmatch(match.group(2)) is None:
            continue
        try:
            date.fromisoformat(match.group(2))
        except ValueError:
            continue
        matching_indexes.append(index)

    if not matching_indexes:
        raise ValueError(f"No dated changelog entry found for version {version}")
    if len(matching_indexes) > 1:
        raise ValueError(f"Multiple dated changelog entries found for version {version}")

    start = matching_indexes[0] + 1
    end = next((index for index in range(start, len(lines)) if lines[index].startswith("## ")), len(lines))
    entry = "\n".join(lines[start:end]).strip()
    if not entry:
        raise ValueError(f"Changelog entry for version {version} is empty")
    return entry


def render_release(tag, changelog, skill, template):
    version = version_from_tag(tag)
    skill_version = version_from_skill(skill)
    if skill_version != version:
        raise ValueError(f"Skill metadata version {skill_version} does not match release tag version {version}")
    entry = changelog_entry(changelog, version)

    for placeholder in ("{{VERSION}}", "{{CHANGELOG_ENTRY}}"):
        if template.count(placeholder) != 1:
            raise ValueError(f"Template must contain {placeholder} exactly once")

    for placeholder in PLACEHOLDER_PATTERN.findall(template):
        if placeholder not in {"VERSION", "CHANGELOG_ENTRY"}:
            raise ValueError(f"Unsupported template placeholder: {{{{{placeholder}}}}}")

    notes = template.replace("{{VERSION}}", version).replace("{{CHANGELOG_ENTRY}}", entry)
    return f"Custom Design Lab {tag}", notes.rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True, help="Stable release tag in vMAJOR.MINOR.PATCH form")
    parser.add_argument("--changelog", required=True, type=Path, help="Path to CHANGELOG.md")
    parser.add_argument("--skill", required=True, type=Path, help="Path to the root SKILL.md")
    parser.add_argument("--template", required=True, type=Path, help="Path to the release-notes template")
    parser.add_argument("--title-output", required=True, type=Path, help="Output path for the release title")
    parser.add_argument("--notes-output", required=True, type=Path, help="Output path for the release description")
    args = parser.parse_args(argv)

    try:
        title, notes = render_release(
            args.tag,
            args.changelog.read_text(encoding="utf-8"),
            args.skill.read_text(encoding="utf-8"),
            args.template.read_text(encoding="utf-8"),
        )
        args.title_output.write_text(title + "\n", encoding="utf-8")
        args.notes_output.write_text(notes, encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    sys.exit(main())
