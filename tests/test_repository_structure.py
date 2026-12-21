import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


class RepositoryStructureTests(unittest.TestCase):
    def test_all_48_skill_readmes_exist(self):
        for number in range(1, 49):
            path = ROOT / "Skills" / f"skill {number:02d}" / "README.md"
            self.assertTrue(path.is_file(), str(path))

    def test_no_temp_or_gitkeep_placeholders_remain(self):
        leftovers = []
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            if path.name.lower() in {"temp", "tmp"} or path.name.endswith(".gitkeep"):
                leftovers.append(str(path.relative_to(ROOT)))
        self.assertEqual(leftovers, [])

    def test_relative_markdown_links_resolve_to_files(self):
        broken = []
        link_pattern = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
        for readme in ROOT.rglob("*.md"):
            content = readme.read_text(encoding="utf-8", errors="replace")
            for match in link_pattern.finditer(content):
                target = match.group(1).strip().split("#", 1)[0].split("?", 1)[0]
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = (readme.parent / unquote(target)).resolve()
                if not resolved.is_file():
                    broken.append(f"{readme.relative_to(ROOT)} -> {target}")
        self.assertEqual(broken, [])


if __name__ == "__main__":
    unittest.main()
