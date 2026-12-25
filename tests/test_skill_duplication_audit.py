from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_skill_duplication.py"
SPEC = importlib.util.spec_from_file_location("audit_skill_duplication", SCRIPT)
assert SPEC and SPEC.loader
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class SkillDuplicationAuditTests(unittest.TestCase):
    def test_sections_extract_nested_headings_and_ignore_fenced_examples(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "SKILL.md"
            path.write_text(
                "# Title\n\n## Architecture\nShared rule.\n### Example\nLocal example.\n"
                "\`\`\`md\n## Fake heading\n\`\`\`\n",
                encoding="utf-8",
            )
            self.assertEqual(
                list(AUDIT.sections(path)),
                [
                    ("architecture", "Shared rule."),
                    ("example", "Local example.\n\`\`\`md\n## Fake heading\n\`\`\`"),
                ],
            )

    def test_report_flags_repeated_heading_across_distinct_skills(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for slug in ("roblox-alpha", "roblox-beta"):
                folder = root / slug
                folder.mkdir()
                (folder / "SKILL.md").write_text(
                    "---\nname: " + slug + "\ndescription: test\n---\n## Architecture\n"
                    "A domain-specific paragraph.\n",
                    encoding="utf-8",
                )
            report = AUDIT.build_report(root)
            self.assertEqual(report["skill_files_scanned"], 2)
            self.assertEqual(
                set(report["repeated_heading_groups"]["architecture"]),
                {"roblox-alpha/SKILL.md", "roblox-beta/SKILL.md"},
            )

    def test_report_detects_cross_file_duplicate_sections_without_mutating_files(self):
        body = "This exact shared instruction is intentionally repeated. " * 5
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            original = {}
            for slug in ("roblox-alpha", "roblox-beta"):
                folder = root / slug
                folder.mkdir()
                path = folder / "SKILL.md"
                path.write_text("## Testing\n" + body + "\n", encoding="utf-8")
                original[path] = path.read_bytes()
            report = AUDIT.build_report(root)
            self.assertEqual(len(report["exact_duplicate_section_groups"]), 1)
            self.assertEqual(len(report["cross_file_duplicate_section_groups"]), 1)
            self.assertEqual(len(report["same_file_duplicate_section_groups"]), 0)
            self.assertEqual(
                {path: path.read_bytes() for path in original},
                original,
            )

    def test_report_separates_same_file_duplicates_and_heading_occurrences(self):
        body = "This same-file duplicate section is long enough to fingerprint. " * 4
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "roblox-alpha"
            folder.mkdir()
            path = folder / "SKILL.md"
            path.write_text(
                "## Architecture\n" + body + "\n## Architecture\n" + body + "\n",
                encoding="utf-8",
            )
            report = AUDIT.build_report(root)
            self.assertEqual(
                report["repeated_heading_occurrences_within_file"]["architecture"][0]["count"],
                2,
            )
            self.assertEqual(len(report["same_file_duplicate_section_groups"]), 1)
            self.assertEqual(len(report["cross_file_duplicate_section_groups"]), 0)

    def test_normalize_preserves_words_and_collapses_whitespace(self):
        self.assertEqual(
            AUDIT.normalize(" Keep   this wording\nhttps://example.com/a "),
            "keep this wording url",
        )


if __name__ == "__main__":
    unittest.main()
