from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IGNORED_PARTS = {".git", ".uv-cache", "__pycache__"}

LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
BACKTICK_PATH = re.compile(r"`((?:\.\./)*[\w-]+(?:/[\w.-]+)+\.(?:md|luau|py|json|toml|csv))`")
URL = re.compile(r"https?://[^\s)\]\"'>]+")
REPO_DIRS = {
    "scripts",
    "references",
    "docs",
    "tests",
    "templates",
    "roblox-blender-creature",
    "roblox-detailed-modeling",
    "roblox-quality-fiver",
    "roblox-custom-vfx",
}


def markdown_files():
    for path in ROOT.rglob("*.md"):
        if IGNORED_PARTS & set(path.parts):
            continue
        yield path


def parse_frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None
    block = match.group(1)
    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", block, re.MULTILINE)
    desc_match = re.search(r"^description:\s*>\s*\n((?:\s{2,}.*\n?)+)", block, re.MULTILINE)
    if not name_match or not desc_match:
        return None
    desc = " ".join(line.strip() for line in desc_match.group(1).splitlines()).strip()
    return name_match.group(1), desc


class RepositoryValidationTests(unittest.TestCase):
    def test_markdown_links_resolve(self):
        failures = []
        for path in markdown_files():
            text = path.read_text(encoding="utf-8")
            for target in LINK.findall(text):
                target = target.strip().split(" ")[0].split("#")[0]
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = (path.parent / target).resolve()
                if not resolved.exists():
                    failures.append(f"{path.relative_to(ROOT)} -> {target}")
        self.assertEqual(failures, [], "\n".join(failures))

    def test_backticked_repo_paths_resolve(self):
        """Relative paths must resolve from the file. Bare shared paths may resolve from the repo root."""
        failures = []
        for path in markdown_files():
            text = path.read_text(encoding="utf-8")
            for token in BACKTICK_PATH.findall(text):
                first = token.split("/")[0]
                if token.startswith("../"):
                    candidates = [(path.parent / token).resolve()]
                elif first in REPO_DIRS or first.startswith("roblox-"):
                    candidates = [(path.parent / token).resolve(), (ROOT / token).resolve()]
                else:
                    continue
                if not any(candidate.exists() for candidate in candidates):
                    failures.append(f"{path.relative_to(ROOT)} -> {token}")
        self.assertEqual(failures, [], "\n".join(failures))

    def test_every_skill_has_required_sections(self):
        for path in sorted(ROOT.glob("roblox-*/SKILL.md")):
            text = path.read_text(encoding="utf-8")
            with self.subTest(skill=path.parent.name):
                self.assertIn("## Peer skills", text)
                self.assertIn("## Starter templates", text)

        for path in sorted(ROOT.glob("roblox-*/SKILL.md")):
            text = path.read_text(encoding="utf-8")
            with self.subTest(skill=path.parent.name):
                self.assertIn("AGENT_EXECUTION_CONTRACT.md", text)
                self.assertIn("## Sources", text)
                self.assertRegex(text, r"(?m)^## Acceptance")

    def test_installer_smoke_script_exists(self):
        script = ROOT / "scripts" / "installer_smoke_test.sh"
        self.assertTrue(script.is_file())
        text = script.read_text(encoding="utf-8")
        self.assertIn("56", text)
        self.assertIn("--force", text)

    def test_release_check_script_exists(self):
        script = ROOT / "scripts" / "release_check.py"
        self.assertTrue(script.is_file())
        self.assertIn("def main", script.read_text(encoding="utf-8"))

    def test_standalone_validator_passes(self):
        import subprocess
        import sys

        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_skill_pack.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

        failures = []
        for path in markdown_files():
            text = path.read_text(encoding="utf-8")
            for url in URL.findall(text):
                if any(char in url for char in " <>\"'`"):
                    failures.append(f"{path.relative_to(ROOT)} -> {url!r} contains invalid characters")
                if "create.roblox.com" in url:
                    if not url.startswith("https://create.roblox.com/docs"):
                        # Non-docs pages (store assets, creator hub) are not documentation links.
                        continue
                    if url.rstrip("/") == "https://create.roblox.com/docs":
                        continue
                    elif not re.fullmatch(r"https://create\.roblox\.com/docs/[\w./-]+", url):
                        failures.append(f"{path.relative_to(ROOT)} -> {url} has an invalid path")
        self.assertEqual(failures, [], "\n".join(failures))

    def test_frontmatter_matches_manifest(self):
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        entries = {entry["id"]: entry for entry in manifest["skills"]}
        self.assertEqual(len(entries), len(manifest["skills"]), "duplicate manifest ids")

        folders = {path.parent.name for path in ROOT.glob("roblox-*/SKILL.md")}
        self.assertEqual(set(entries), folders)
        self.assertEqual(len(entries), 56)
        self.assertEqual(manifest.get("version"), "2.0.0")

        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for folder in sorted(folders):
            path = ROOT / folder / "SKILL.md"
            parsed = parse_frontmatter(path.read_text(encoding="utf-8"))
            with self.subTest(skill=folder):
                self.assertIsNotNone(parsed)
                name, desc = parsed
                entry = entries[name]
                self.assertEqual(entry["path"], folder)
                self.assertEqual(entry["description"], desc)
                self.assertRegex(entry["version"], r"^\d+\.\d+\.\d+$")
                self.assertIsInstance(entry["dependencies"], list)
                self.assertIsInstance(entry["capabilities"], list)
                contract = entry.get("contract")
                self.assertIsInstance(contract, dict)
                self.assertIn(contract.get("status"), {"stable", "experimental"})
                for flag in ("server_authority", "studio_required", "evidence_required"):
                    self.assertIsInstance(contract.get(flag), bool)
                self.assertGreaterEqual(contract.get("minimum_sources", 0), 1)
                self.assertIn(f"`{name}`", readme)


if __name__ == "__main__":
    unittest.main()
