import stat
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Skills" / "skill 05"))
from safe_archive import UnsafeArchiveError, safe_extract_zip


class SafeArchiveTests(unittest.TestCase):
    def test_extracts_nested_dataset(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / "dataset.zip"
            with zipfile.ZipFile(archive, "w") as zipped:
                zipped.writestr("images/train/a.jpg", b"image")
                zipped.writestr("labels/train/a.txt", "2 0.5 0.5 0.2 0.2")
            output = root / "out"
            self.assertEqual(len(safe_extract_zip(archive, output)), 2)
            self.assertTrue((output / "labels/train/a.txt").is_file())

    def test_rejects_parent_traversal_before_writing_any_member(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / "bad.zip"
            with zipfile.ZipFile(archive, "w") as zipped:
                zipped.writestr("../escaped.txt", "no")
                zipped.writestr("safe.txt", "also no")
            output = root / "out"
            with self.assertRaises(UnsafeArchiveError):
                safe_extract_zip(archive, output)
            self.assertFalse((root / "escaped.txt").exists())
            self.assertFalse((output / "safe.txt").exists())

    def test_rejects_absolute_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "bad.zip"
            with zipfile.ZipFile(archive, "w") as zipped:
                zipped.writestr("/tmp/absolute.txt", "no")
            with self.assertRaises(UnsafeArchiveError):
                safe_extract_zip(archive, Path(tmp) / "out")

    def test_rejects_windows_path_syntax(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "bad.zip"
            with zipfile.ZipFile(archive, "w") as zipped:
                zipped.writestr(r"C:\\temp\\file.txt", "no")
            with self.assertRaises(UnsafeArchiveError):
                safe_extract_zip(archive, Path(tmp) / "out")

    def test_rejects_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "link.zip"
            with zipfile.ZipFile(archive, "w") as zipped:
                info = zipfile.ZipInfo("link")
                info.create_system = 3
                info.external_attr = (stat.S_IFLNK | 0o777) << 16
                zipped.writestr(info, "target")
            with self.assertRaises(UnsafeArchiveError):
                safe_extract_zip(archive, Path(tmp) / "out")

    def test_rejects_too_many_entries_and_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / "many.zip"
            with zipfile.ZipFile(archive, "w") as zipped:
                zipped.writestr("a.txt", "a")
                zipped.writestr("b.txt", "b")
            with self.assertRaises(UnsafeArchiveError):
                safe_extract_zip(archive, root / "limited", max_files=1)
            output = root / "existing"
            output.mkdir()
            (output / "a.txt").write_text("preserve")
            with zipfile.ZipFile(root / "one.zip", "w") as zipped:
                zipped.writestr("a.txt", "new")
            with self.assertRaises(UnsafeArchiveError):
                safe_extract_zip(root / "one.zip", output)
            self.assertEqual((output / "a.txt").read_text(), "preserve")


if __name__ == "__main__":
    unittest.main()
