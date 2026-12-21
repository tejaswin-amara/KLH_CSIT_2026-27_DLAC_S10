import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DocumentationConsistencyTests(unittest.TestCase):
    def test_root_readme_has_local_test_commands(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("python -m unittest discover -s tests -v", readme)
        self.assertIn("pip install -r requirements.txt", readme)

    def test_dataset_audit_readme_matches_current_implementation(self):
        readme = (ROOT / "Skills/skill 06/README.md").read_text(encoding="utf-8")
        self.assertIn("YOLO", readme)
        self.assertIn("COCO JSON", readme)
        self.assertNotIn("CIFAR-10 baseline mismatch", readme)

    def test_skill13_readme_no_longer_promotes_historical_fake_fallback(self):
        readme = (ROOT / "Skills/skill 13/README.md").read_text(encoding="utf-8")
        self.assertIn("SKIPPED", readme)
        self.assertIn("historical", readme.lower())


if __name__ == "__main__":
    unittest.main()
