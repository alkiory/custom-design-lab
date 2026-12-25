import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
RENDERER = REPOSITORY_ROOT / "scripts" / "render_release_notes.py"
SKILL = "---\nname: test-skill\nmetadata:\n  version: \"1.2.3\"\n---\n"


class RenderReleaseNotesTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.directory = Path(self.temporary_directory.name)
        self.changelog_path = self.directory / "CHANGELOG.md"
        self.skill_path = self.directory / "SKILL.md"
        self.template_path = self.directory / "template.md"
        self.notes_path = self.directory / "notes.md"
        self.title_path = self.directory / "title.txt"

    def tearDown(self):
        self.temporary_directory.cleanup()

    def run_renderer(self, tag, changelog, template, skill=SKILL):
        self.changelog_path.write_text(changelog, encoding="utf-8")
        self.skill_path.write_text(skill, encoding="utf-8")
        self.template_path.write_text(template, encoding="utf-8")
        return subprocess.run(
            [
                sys.executable,
                str(RENDERER),
                "--tag",
                tag,
                "--changelog",
                str(self.changelog_path),
                "--skill",
                str(self.skill_path),
                "--template",
                str(self.template_path),
                "--title-output",
                str(self.title_path),
                "--notes-output",
                str(self.notes_path),
            ],
            capture_output=True,
            check=False,
            text=True,
        )

    def test_renders_title_and_only_the_matching_changelog_entry(self):
        changelog = """# Changelog

## Unreleased

## [1.2.3] - 2026-02-14

### Added
- Added a reusable design audit.

## [1.2.2] - 2026-01-20

### Fixed
- Fixed an older issue.
"""
        template = """## Custom Design Lab {{VERSION}}

{{CHANGELOG_ENTRY}}

## Install
Run `npx skills add alkiory/custom-design-lab`.
"""

        result = self.run_renderer("v1.2.3", changelog, template)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.title_path.read_text(encoding="utf-8").strip(), "Custom Design Lab v1.2.3")
        notes = self.notes_path.read_text(encoding="utf-8")
        self.assertIn("## Custom Design Lab 1.2.3", notes)
        self.assertIn("Added a reusable design audit.", notes)
        self.assertIn("npx skills add alkiory/custom-design-lab", notes)
        self.assertNotIn("Fixed an older issue.", notes)
        self.assertNotIn("{{", notes)

    def test_rejects_tags_outside_stable_semver_format_without_writing_outputs(self):
        invalid_tags = ("1.2.3", "v01.2.3", "v1.2", "v1.2.3-rc.1", "v1.2.3+build")
        changelog = "## [1.2.3] - 2026-02-14\n\n### Added\n- Change.\n"
        template = "{{VERSION}}\n{{CHANGELOG_ENTRY}}\n"

        for tag in invalid_tags:
            with self.subTest(tag=tag):
                result = self.run_renderer(tag, changelog, template)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(self.title_path.exists())
                self.assertFalse(self.notes_path.exists())

    def test_fails_when_the_tag_version_has_no_changelog_entry(self):
        result = self.run_renderer(
            "v1.2.3",
            "## [1.2.2] - 2026-01-20\n\n### Fixed\n- Old change.\n",
            "{{VERSION}}\n{{CHANGELOG_ENTRY}}\n",
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No dated changelog entry found for version 1.2.3", result.stderr)
        self.assertFalse(self.title_path.exists())
        self.assertFalse(self.notes_path.exists())

    def test_fails_when_skill_metadata_version_does_not_match_the_tag(self):
        result = self.run_renderer(
            "v1.2.3",
            "## [1.2.3] - 2026-02-14\n\n### Added\n- Change.\n",
            "{{VERSION}}\n{{CHANGELOG_ENTRY}}\n",
            skill="---\nname: test-skill\nmetadata:\n  version: \"1.2.2\"\n---\n",
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Skill metadata version 1.2.2 does not match release tag version 1.2.3", result.stderr)
        self.assertFalse(self.title_path.exists())
        self.assertFalse(self.notes_path.exists())

    def test_fails_when_the_release_changelog_entry_is_empty(self):
        result = self.run_renderer(
            "v1.2.3",
            "## [1.2.3] - 2026-02-14\n\n## [1.2.2] - 2026-01-20\n\n### Fixed\n- Old change.\n",
            "{{VERSION}}\n{{CHANGELOG_ENTRY}}\n",
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Changelog entry for version 1.2.3 is empty", result.stderr)
        self.assertFalse(self.title_path.exists())
        self.assertFalse(self.notes_path.exists())

    def test_fails_when_the_template_contains_an_unknown_placeholder(self):
        changelog = "## [1.2.3] - 2026-02-14\n\n### Added\n- Change.\n"
        template = "{{VERSION}}\n{{CHANGELOG_ENTRY}}\n{{UNKNOWN}}\n"
        result = self.run_renderer("v1.2.3", changelog, template)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unsupported template placeholder: {{UNKNOWN}}", result.stderr)
        self.assertFalse(self.title_path.exists())
        self.assertFalse(self.notes_path.exists())


if __name__ == "__main__":
    unittest.main()
