#!/usr/bin/env python3
"""Run YOLOv8 object detection on a local image and save an annotated copy."""
from __future__ import annotations

import argparse
from pathlib import Path


def run_detection(image_path, output_path="VisionPort_Detection_Output.jpg",
                  confidence=0.25, image_size=640):
    """Run detection; return the number of boxes saved to the annotated image."""
    import cv2
    from ultralytics import YOLO

    image_path = Path(image_path).expanduser()
    output_path = Path(output_path).expanduser()
    if not image_path.is_file():
        raise FileNotFoundError(f"Input image does not exist: {image_path}")
    if not 0.0 <= confidence <= 1.0:
        raise ValueError("confidence must be in [0, 1]")
    if image_size < 32:
        raise ValueError("image_size must be at least 32")

    image = cv2.imread(str(image_path))
    if image is None:
        raise ValueError(f"OpenCV could not decode image: {image_path}")

    model = YOLO("yolov8n.pt")
    result = model.predict(source=str(image_path), conf=confidence,
                           imgsz=image_size, verbose=False)[0]
    boxes = result.boxes
    count = int(len(boxes)) if boxes is not None else 0

    output_path.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(output_path), result.plot()):
        raise OSError(f"Could not write annotated image: {output_path}")

    names = model.names
    print(f"Input image: {image_path}")
    print(f"Image dimensions: {image.shape[1]} x {image.shape[0]}")
    print(f"Detections: {count}")
    if boxes is not None:
        for index, box in enumerate(boxes, start=1):
            class_id = int(box.cls[0].item())
            score = float(box.conf[0].item())
            label = names.get(class_id, str(class_id)) if isinstance(names, dict) else names[class_id]
            coordinates = [int(value) for value in box.xyxy[0].tolist()]
            print(f"{index}. {label} | {score:.3f} | {tuple(coordinates)}")
    print(f"Annotated image: {output_path.resolve()}")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Input photograph")
    parser.add_argument("--output", type=Path, default=Path("VisionPort_Detection_Output.jpg"))
    parser.add_argument("--confidence", type=float, default=0.25)
    parser.add_argument("--image-size", type=int, default=640)
    args = parser.parse_args()
    run_detection(args.image, args.output, args.confidence, args.image_size)


if __name__ == "__main__":
    main()
