#!/usr/bin/env python3
"""Audit YOLO-format or native COCO object-detection datasets without downloading data."""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from collections import Counter
from pathlib import Path

from PIL import Image, ImageFilter, ImageStat, UnidentifiedImageError

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tif", ".tiff"}
COCO_CLASSES = [
    "person", "bicycle", "car", "motorcycle", "airplane", "bus", "train", "truck",
    "boat", "traffic light", "fire hydrant", "stop sign", "parking meter", "bench",
    "bird", "cat", "dog", "horse", "sheep", "cow", "elephant", "bear", "zebra",
    "giraffe", "backpack", "umbrella", "handbag", "tie", "suitcase", "frisbee",
    "skis", "snowboard", "sports ball", "kite", "baseball bat", "baseball glove",
    "skateboard", "surfboard", "tennis racket", "bottle", "wine glass", "cup",
    "fork", "knife", "spoon", "bowl", "banana", "apple", "sandwich", "orange",
    "broccoli", "carrot", "hot dog", "pizza", "donut", "cake", "chair", "couch",
    "potted plant", "bed", "dining table", "toilet", "tv", "laptop", "mouse",
    "remote", "keyboard", "cell phone", "microwave", "oven", "toaster", "sink",
    "refrigerator", "book", "clock", "vase", "scissors", "teddy bear", "hair drier",
    "toothbrush",
]


def validate_yolo_label(line: str, class_count: int) -> dict:
    """Validate class_id x_center y_center width height (normalised coordinates)."""
    values = line.split()
    if len(values) != 5:
        return {"valid": False, "error": "expected exactly five fields"}
    try:
        class_id = int(values[0])
        xc, yc, width, height = map(float, values[1:])
    except ValueError:
        return {"valid": False, "error": "class id and box values must be numeric"}
    if class_id < 0 or class_id >= class_count:
        return {"valid": False, "error": f"class id must be in [0, {class_count - 1}]"}
    if not all(math.isfinite(v) for v in (xc, yc, width, height)):
        return {"valid": False, "error": "box values must be finite"}
    if not all(0.0 <= v <= 1.0 for v in (xc, yc, width, height)):
        return {"valid": False, "error": "normalised values must be within [0, 1]"}
    if width <= 0 or height <= 0:
        return {"valid": False, "error": "box width and height must be positive"}
    if xc - width / 2 < -1e-6 or yc - height / 2 < -1e-6 or xc + width / 2 > 1 + 1e-6 or yc + height / 2 > 1 + 1e-6:
        return {"valid": False, "error": "box extends outside the image"}
    return {"valid": True, "class_id": class_id, "x_center": xc, "y_center": yc,
            "width": width, "height": height}


def discover_dataset_pairs(dataset_root: str | Path) -> list[dict]:
    """Pair files by their path relative to images/, never by basename alone."""
    root = Path(dataset_root).expanduser().resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"Dataset directory does not exist: {root}")
    image_roots = [root] if root.name.lower() == "images" and (root.parent / "labels").is_dir() else [
        p for p in root.rglob("images") if p.is_dir() and (p.parent / "labels").is_dir()
    ]
    image_roots = sorted(set(image_roots), key=lambda p: len(p.parts))
    outer_roots = []
    for item in image_roots:
        if not any(parent == item or parent in item.parents for parent in outer_roots):
            outer_roots.append(item)
    if not outer_roots:
        raise FileNotFoundError("Expected matching images/ and labels/ directories")
    pairs = []
    for image_root in outer_roots:
        label_root = image_root.parent / "labels"
        for image in sorted(p for p in image_root.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS):
            relative = image.relative_to(image_root)
            pairs.append({"image_path": image, "label_path": (label_root / relative).with_suffix(".txt"),
                          "label_root": label_root})
    return pairs


def _inspect_image(path: Path) -> tuple[int, int, float, float]:
    with Image.open(path) as source:
        source.load()
        image = source.convert("RGB")
    width, height = image.size
    if width < 1 or height < 1:
        raise ValueError("image has an empty dimension")
    mean_intensity = statistics.fmean(ImageStat.Stat(image).mean) / 255.0
    edge_variance = ImageStat.Stat(image.convert("L").filter(ImageFilter.FIND_EDGES)).var[0]
    return width, height, mean_intensity, edge_variance


def audit_dataset(dataset_root: str | Path, class_names: list[str] | None = None,
                  max_images: int | None = None) -> dict:
    """Audit YOLO images and labels. max_images limits work, not orphan detection."""
    names = class_names or COCO_CLASSES
    if not names or any(not name.strip() for name in names):
        raise ValueError("Class names must be non-empty")
    if max_images is not None and max_images < 1:
        raise ValueError("max_images must be a positive integer")
    all_pairs = discover_dataset_pairs(dataset_root)
    pairs = all_pairs[:max_images] if max_images is not None else all_pairs
    if not pairs:
        raise ValueError("No supported images were found")
    counts = Counter({name: 0 for name in names})
    invalid, dimensions, brightness, sharpness, box_widths, box_heights = [], [], [], [], [], []
    valid = missing = empty = corrupt = labelled = 0
    for pair in pairs:
        image_path, label_path = pair["image_path"], pair["label_path"]
        try:
            width, height, mean_intensity, edge_variance = _inspect_image(image_path)
            dimensions.append((width, height))
            brightness.append(mean_intensity)
            sharpness.append(edge_variance)
        except (OSError, ValueError, UnidentifiedImageError) as error:
            corrupt += 1
            invalid.append({"image": str(image_path), "label": str(label_path), "line": "",
                            "error": f"image read failed: {error}", "content": ""})
            continue
        if not label_path.is_file():
            missing += 1
            continue
        labelled += 1
        lines = label_path.read_text(encoding="utf-8", errors="replace").splitlines()
        if not any(line.strip() for line in lines):
            empty += 1
        for line_no, line in enumerate(lines, 1):
            if not line.strip():
                continue
            row = validate_yolo_label(line, len(names))
            if not row["valid"]:
                invalid.append({"image": str(image_path), "label": str(label_path), "line": line_no,
                                "error": row["error"], "content": line})
                continue
            valid += 1
            counts[names[row["class_id"]]] += 1
            box_widths.append(row["width"])
            box_heights.append(row["height"])
    expected_labels = {pair["label_path"].resolve() for pair in all_pairs}
    label_roots = {pair["label_root"] for pair in all_pairs}
    orphan = sum(1 for root in label_roots if root.is_dir()
                 for path in root.rglob("*.txt") if path.resolve() not in expected_labels)
    return {
        "format": "YOLO detection",
        "dataset_root": str(Path(dataset_root).expanduser().resolve()),
        "total_images": len(pairs),
        "labelled_images": labelled,
        "missing_label_files": missing,
        "orphan_label_files": orphan,
        "empty_label_files": empty,
        "corrupt_images": corrupt,
        "valid_annotations": valid,
        "invalid_annotations": len(invalid),
        "class_counts": {name: int(counts[name]) for name in names},
        "mean_objects_per_image": round(valid / len(pairs), 4),
        "image_resolution": {
            "min_width": min((w for w, _ in dimensions), default=0),
            "max_width": max((w for w, _ in dimensions), default=0),
            "min_height": min((h for _, h in dimensions), default=0),
            "max_height": max((h for _, h in dimensions), default=0),
        },
        "mean_pixel_intensity": round(statistics.fmean(brightness), 4) if brightness else None,
        "median_edge_variance": round(statistics.median(sharpness), 4) if sharpness else None,
        "mean_normalised_box_width": round(statistics.fmean(box_widths), 4) if box_widths else None,
        "mean_normalised_box_height": round(statistics.fmean(box_heights), 4) if box_heights else None,
        "limitations": ["YOLO labels use the class order supplied by --classes.",
                        "Edge variance is a simple sharpness proxy, not a perceptual quality score."],
        "_invalid_rows": invalid,
    }


def audit_coco_json(annotation_file: str | Path, image_root: str | Path | None = None) -> dict:
    """Validate native COCO references and pixel-space [x, y, width, height] boxes."""
    annotation_path = Path(annotation_file).expanduser().resolve()
    if not annotation_path.is_file():
        raise FileNotFoundError(annotation_path)
    root = Path(image_root).expanduser().resolve() if image_root else annotation_path.parent
    try:
        data = json.loads(annotation_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid COCO JSON: {error}") from error
    if not isinstance(data, dict):
        raise ValueError("COCO JSON root must be an object")
    for key in ("images", "annotations", "categories"):
        if not isinstance(data.get(key), list):
            raise ValueError(f"COCO JSON must contain a {key} array")
    image_ids = [item.get("id") for item in data["images"]]
    category_ids = [item.get("id") for item in data["categories"]]
    if len(image_ids) != len(set(image_ids)) or len(category_ids) != len(set(category_ids)):
        raise ValueError("COCO image and category IDs must be unique")
    images = {item["id"]: item for item in data["images"]}
    categories = {item["id"]: str(item.get("name", item["id"])) for item in data["categories"]}
    counts = Counter({name: 0 for name in categories.values()})
    invalid, dimensions = [], []
    missing = corrupt = valid = 0
    for info in data["images"]:
        name = info.get("file_name")
        if not isinstance(name, str) or not name:
            invalid.append({"image": str(info.get("id", "")), "label": str(annotation_path),
                            "line": "", "error": "invalid image file_name", "content": json.dumps(info)})
            continue
        image_path = (root / name).resolve()
        try:
            image_path.relative_to(root)
        except ValueError:
            invalid.append({"image": str(info.get("id", "")), "label": str(annotation_path),
                            "line": "", "error": "image path escapes image root", "content": name})
            continue
        if not image_path.is_file():
            missing += 1
            continue
        try:
            width, height, _, _ = _inspect_image(image_path)
            dimensions.append((width, height))
            if info.get("width") is not None and info.get("height") is not None:
                if info["width"] != width or info["height"] != height:
                    invalid.append({"image": str(image_path), "label": str(annotation_path), "line": "",
                                    "error": "declared image dimensions differ from file", "content": json.dumps(info)})
        except (OSError, ValueError, UnidentifiedImageError) as error:
            corrupt += 1
            invalid.append({"image": str(image_path), "label": str(annotation_path), "line": "",
                            "error": f"image read failed: {error}", "content": name})
    for line_no, annotation in enumerate(data["annotations"], 1):
        image_info = images.get(annotation.get("image_id"))
        category_id = annotation.get("category_id")
        bbox = annotation.get("bbox")
        error = None
        if image_info is None:
            error = "annotation references an unknown image id"
        elif category_id not in categories:
            error = "annotation references an unknown category id"
        elif not isinstance(bbox, list) or len(bbox) != 4:
            error = "bbox must contain four values"
        else:
            try:
                x, y, width, height = map(float, bbox)
                image_width, image_height = float(image_info.get("width", 0)), float(image_info.get("height", 0))
                values = (x, y, width, height, image_width, image_height)
                if not all(math.isfinite(v) for v in values):
                    error = "bbox and image dimensions must be finite"
                elif image_width <= 0 or image_height <= 0:
                    error = "image dimensions must be positive"
                elif x < 0 or y < 0 or width <= 0 or height <= 0:
                    error = "bbox origin must be non-negative and size positive"
                elif x + width > image_width + 1e-6 or y + height > image_height + 1e-6:
                    error = "bbox extends outside the image"
            except (TypeError, ValueError):
                error = "bbox and image dimensions must be numeric"
        if error:
            invalid.append({"image": str(annotation.get("image_id")), "label": str(annotation_path),
                            "line": line_no, "error": error, "content": json.dumps(annotation)})
        else:
            valid += 1
            counts[categories[category_id]] += 1
    return {
        "format": "COCO JSON",
        "dataset_root": str(root),
        "annotation_file": str(annotation_path),
        "image_root": str(root),
        "total_images": len(data["images"]),
        "missing_image_files": missing,
        "corrupt_images": corrupt,
        "valid_annotations": valid,
        "invalid_annotations": len(invalid),
        "class_counts": dict(counts),
        "mean_objects_per_image": round(valid / len(data["images"]), 4) if data["images"] else 0.0,
        "image_resolution": {
            "min_width": min((w for w, _ in dimensions), default=0),
            "max_width": max((w for w, _ in dimensions), default=0),
            "min_height": min((h for _, h in dimensions), default=0),
            "max_height": max((h for _, h in dimensions), default=0),
        },
        "limitations": ["Segmentation masks, keypoints and crowd-region semantics are not validated."],
        "_invalid_rows": invalid,
    }


def write_reports(report: dict, output_dir: str | Path) -> None:
    destination = Path(output_dir).expanduser().resolve()
    destination.mkdir(parents=True, exist_ok=True)
    public = {key: value for key, value in report.items() if not key.startswith("_")}
    (destination / "dataset_audit.json").write_text(json.dumps(public, indent=2), encoding="utf-8")
    with (destination / "class_distribution.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["class", "annotation_count"])
        writer.writerows(public["class_counts"].items())
    with (destination / "annotation_validation.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["image", "label", "line", "error", "content"])
        writer.writeheader()
        writer.writerows(report.get("_invalid_rows", []))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit YOLO-format or native COCO detection datasets.")
    parser.add_argument("dataset", nargs="?", type=Path, help="YOLO dataset root with images/ and labels/")
    parser.add_argument("--coco-json", type=Path, help="Native COCO instances JSON file")
    parser.add_argument("--images-dir", type=Path, help="Image directory for --coco-json")
    parser.add_argument("--classes", help="Comma-separated class names in numeric class-ID order (default COCO-80)")
    parser.add_argument("--output-dir", type=Path, help="Report directory")
    parser.add_argument("--max-images", type=int, help="Positive image limit for YOLO quick audits")
    args = parser.parse_args(argv)
    classes = [name.strip() for name in args.classes.split(",")] if args.classes else COCO_CLASSES
    if any(not name for name in classes):
        parser.error("--classes contains an empty name")
    try:
        if args.coco_json:
            if args.dataset or args.max_images is not None:
                parser.error("Use either a YOLO dataset path or --coco-json; --max-images applies only to YOLO")
            report = audit_coco_json(args.coco_json, args.images_dir)
            default_output = args.coco_json.parent / "audit_report"
        else:
            if not args.dataset:
                parser.error("Provide a YOLO dataset path or --coco-json")
            report = audit_dataset(args.dataset, classes, args.max_images)
            default_output = args.dataset / "audit_report"
    except (FileNotFoundError, ValueError) as error:
        parser.error(str(error))
    output = args.output_dir or default_output
    write_reports(report, output)
    print(f"=== {report['format']} DATASET AUDIT ===")
    print(f"Dataset root          : {report['dataset_root']}")
    print(f"Images found          : {report['total_images']}")
    print(f"Valid annotations     : {report['valid_annotations']}")
    print(f"Invalid annotations   : {report['invalid_annotations']}")
    print(f"Corrupt images        : {report['corrupt_images']}")
    print("Class counts          :", report["class_counts"])
    print(f"Reports written to    : {Path(output).resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
