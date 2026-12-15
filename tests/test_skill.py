"""Checks that the shipped skill is the tested prompt, unchanged, in a valid skill layout.

Run: python3 -m unittest discover -s tests -v   (standard library only)
"""

import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "conjecture-to-hypothesis"
SKILL_DIR = ROOT / "plugins" / NAME / "skills" / NAME
# SHA-256 of the prompt measured in the experiments ("Fable long", 1,808 words).
TESTED_PROMPT_SHA256 = "4e0c6945403050cb8190ace59718724290c8ff439e9329935f2703b6fd0e0a8b"
# SHA-256 of the full GEPA prompt (v1, 7,030 words), shipped for reference only.
FULL_PROMPT_SHA256 = "7a8620138df83d4b3b7bdaefe361b675d779eb5dbac7abe5a38c5a28ddc86a5a"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise AssertionError("SKILL.md has no YAML frontmatter")
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


class TestPromptIsTheTestedOne(unittest.TestCase):
    def test_the_skill_prompt_is_byte_for_byte_the_tested_prompt(self):
        self.assertEqual(sha256(SKILL_DIR / "references" / "prompt.md"), TESTED_PROMPT_SHA256)

    def test_the_api_prompt_is_byte_for_byte_the_tested_prompt(self):
        self.assertEqual(sha256(ROOT / "prompt" / "system-prompt.txt"), TESTED_PROMPT_SHA256)

    def test_the_reference_prompt_is_byte_for_byte_the_full_gepa_prompt(self):
        path = ROOT / "prompt" / "full-prompt-v1.txt"
        self.assertEqual(sha256(path), FULL_PROMPT_SHA256)
        self.assertEqual(len(path.read_text(encoding="utf-8").split()), 7030)

    def test_the_skill_does_not_ship_the_full_prompt(self):
        shipped = {sha256(f) for f in SKILL_DIR.rglob("*") if f.is_file()}
        self.assertNotIn(FULL_PROMPT_SHA256, shipped)


class TestSkillLayout(unittest.TestCase):
    def test_frontmatter_has_a_valid_name_and_a_description(self):
        fields = frontmatter(SKILL_DIR / "SKILL.md")
        self.assertEqual(fields.get("name"), NAME)
        self.assertRegex(fields["name"], r"^[a-z0-9-]{1,64}$")
        self.assertTrue(0 < len(fields.get("description", "")) <= 1024)

    def test_skill_md_points_to_the_prompt_file(self):
        self.assertIn("references/prompt.md", (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8"))

    def test_skill_md_is_short(self):
        self.assertLess(len((SKILL_DIR / "SKILL.md").read_text(encoding="utf-8").splitlines()), 500)


class TestPluginManifests(unittest.TestCase):
    def test_marketplace_lists_the_plugin_at_its_folder(self):
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertTrue(market.get("name"))
        self.assertIn("owner", market)
        plugins = {p["name"]: p for p in market["plugins"]}
        self.assertIn(NAME, plugins)
        self.assertTrue((ROOT / plugins[NAME]["source"]).resolve().samefile(ROOT / "plugins" / NAME))

    def test_plugin_manifest_names_the_plugin(self):
        manifest = json.loads((ROOT / "plugins" / NAME / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest.get("name"), NAME)


if __name__ == "__main__":
    unittest.main()
