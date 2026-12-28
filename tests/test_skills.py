"""The structure every skill must keep, and the manifests Claude Code reads."""

from __future__ import annotations

import json
import re
import sys
import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from zip_skills import zip_skills  # noqa: E402

SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
LISTED = set(re.findall(r"^\| `(\w+)`", (ROOT / "docs" / "tools-for-skills.md").read_text("utf-8"), re.M))


def parts(path: Path) -> tuple[dict[str, str], str]:
    match = re.match(r"---\n(.*?)\n---\n(.*)", path.read_text("utf-8"), re.S)
    assert match, f"{path}: no frontmatter"
    return dict(line.split(": ", 1) for line in match[1].splitlines()), match[2]


class Skills(unittest.TestCase):
    def test_there_are_five(self) -> None:
        self.assertEqual(len(SKILLS), 5)

    def test_frontmatter(self) -> None:
        for path in SKILLS:
            with self.subTest(path.parent.name):
                head, body = parts(path)
                self.assertEqual(set(head), {"name", "description"})
                self.assertEqual(head["name"], path.parent.name)
                self.assertLess(len(head["description"]), 1024)
                self.assertNotIn(": ", head["description"])  # would need quoting in YAML
                self.assertLessEqual(len(body.splitlines()), 80)

    def test_only_listed_tools_are_named(self) -> None:
        # words with an underscore in backticks that are arguments, fields or statuses, not tools
        not_tools = {"cash_movements", "input_required"}
        for path in SKILLS:
            with self.subTest(path.parent.name):
                body = parts(path)[1]
                named = set(re.findall(r"`([a-z]+(?:_[a-z]+)+)", body))
                self.assertEqual(named - LISTED - not_tools - {"propose_", "post_purchase"}, set())

    def test_no_skill_posts(self) -> None:
        for path in SKILLS:
            body = parts(path)[1]
            for line in body.splitlines():
                if re.search(r"`post_\w+`", line):
                    self.assertIn("Never", line, path.parent.name)

    def test_manifests_agree(self) -> None:
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text("utf-8"))
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text("utf-8"))
        self.assertEqual(market["name"], "growmore")
        self.assertEqual([p["name"] for p in market["plugins"]], [plugin["name"]])
        self.assertEqual(plugin["name"], "growmore-skills")

    def test_each_zip_holds_its_folder(self) -> None:
        with TemporaryDirectory() as temp:
            for path in zip_skills(Path(temp)):
                with zipfile.ZipFile(path) as archive:
                    self.assertEqual(archive.namelist(), [f"{path.stem}/SKILL.md"])


if __name__ == "__main__":
    unittest.main()
