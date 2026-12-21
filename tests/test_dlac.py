import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "Skills" / "skill 06" / "dlac.py"
spec = importlib.util.spec_from_file_location("dlac_under_test", SCRIPT)
dlac = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dlac)


class DatasetAuditTests(unittest.TestCase):
    def test_valid_yolo_box_is_accepted(self):
        result = dlac.validate_yolo_label("2 0.5 0.5 0.2 0.4", 80)
        self.assertTrue(result["valid"])
        self.assertEqual(result["class_id"], 2)

    def test_non_finite_out_of_bounds_and_zero_size_boxes_are_rejected(self):
        self.assertFalse(dlac.validate_yolo_label("2 nan 0.5 0.2 0.4", 80)["valid"])
        self.assertFalse(dlac.validate_yolo_label("2 0.5 0.5 1.2 0.4", 80)["valid"])
        self.assertFalse(dlac.validate_yolo_label("2 0.5 0.5 0 0.4", 80)["valid"])

    def test_unknown_class_and_malformed_rows_are_rejected(self):
        self.assertFalse(dlac.validate_yolo_label("80 0.5 0.5 0.2 0.4", 80)["valid"])
        self.assertFalse(dlac.validate_yolo_label("car 0.5 0.5 0.2 0.4", 80)["valid"])
        self.assertFalse(dlac.validate_yolo_label("2 0.5 0.5", 80)["valid"])

    def test_pairs_by_relative_path_not_basename(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for split in ("train", "val"):
                (root / "images" / split).mkdir(parents=True)
                (root / "labels" / split).mkdir(parents=True)
                Image.new("RGB", (8, 6)).save(root / "images" / split / "scene.jpg")
                (root / "labels" / split / "scene.txt").write_text("2 0.5 0.5 0.2 0.2\n")
            pairs = dlac.discover_dataset_pairs(root)
            self.assertEqual(len(pairs), 2)
            self.assertEqual({p["label_path"].parent.name for p in pairs}, {"train", "val"})

    def test_audit_reports_missing_and_invalid_labels(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "images").mkdir()
            (root / "labels").mkdir()
            Image.new("RGB", (8, 6)).save(root / "images" / "good.jpg")
            Image.new("RGB", (8, 6)).save(root / "images" / "missing.jpg")
            (root / "labels" / "good.txt").write_text("2 0.5 0.5 0.2 0.2\n2 0.5 0.5 1.5 0.3\n")
            report = dlac.audit_dataset(root, ["person", "bicycle", "car"])
            self.assertEqual(report["total_images"], 2)
            self.assertEqual(report["missing_label_files"], 1)
            self.assertEqual(report["invalid_annotations"], 1)
            self.assertEqual(report["class_counts"]["car"], 1)

    def test_max_images_does_not_make_unselected_labels_orphans(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "images").mkdir()
            (root / "labels").mkdir()
            for name in ("one", "two"):
                Image.new("RGB", (8, 6)).save(root / "images" / f"{name}.jpg")
                (root / "labels" / f"{name}.txt").write_text("0 0.5 0.5 0.2 0.2\n")
            report = dlac.audit_dataset(root, ["car"], max_images=1)
            self.assertEqual(report["total_images"], 1)
            self.assertEqual(report["orphan_label_files"], 0)

    def test_native_coco_boxes_and_references_are_validated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "images").mkdir()
            Image.new("RGB", (100, 80)).save(root / "images" / "frame.jpg")
            annotations = root / "instances.json"
            annotations.write_text(json.dumps({
                "images": [{"id": 1, "file_name": "frame.jpg", "width": 100, "height": 80}],
                "categories": [{"id": 3, "name": "car"}],
                "annotations": [
                    {"id": 1, "image_id": 1, "category_id": 3, "bbox": [10, 10, 20, 20]},
                    {"id": 2, "image_id": 1, "category_id": 3, "bbox": [90, 10, 20, 20]},
                    {"id": 3, "image_id": 99, "category_id": 3, "bbox": [0, 0, 10, 10]}
                ]
            }), encoding="utf-8")
            report = dlac.audit_coco_json(annotations, root / "images")
            self.assertEqual(report["valid_annotations"], 1)
            self.assertEqual(report["invalid_annotations"], 2)
            self.assertEqual(report["class_counts"]["car"], 1)
            self.assertEqual(report["dataset_root"], str((root / "images").resolve()))


if __name__ == "__main__":
    unittest.main()
