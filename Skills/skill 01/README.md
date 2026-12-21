<div align="center">

# SKILL 01 · VisionPort Project Orientation and Deep Learning System Lifecycle Mapping

**M1 · The Deep Learning System as a Whole** · `CO1` · Session 01 of 48

![Captured notebook · 21 detections](https://img.shields.io/badge/Captured_notebook_%C2%B7_21_detections-2E8B57?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO1](../README.md#co1)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **01 / 48** |
| **Course outcome** | **CO1** · BTL 4 · Analyse |
| **Module** | M1 · The Deep Learning System as a Whole |
| **Lab focus** | VisionPort Project Orientation and Deep Learning System Lifecycle Mapping |
| **Repository status** | Captured notebook · 21 detections |

### Objective

Apply the CO1 outcome to the VisionPort deep-learning workflow. The final submission should make the implementation, inputs, execution conditions and evidence reproducible. A diagram or code cell without validation is not a complete engineering result.

### Outcome connection

Analyse a deep-learning system as a layered stack—served model, inference-optimisation pipeline, trained checkpoints, architecture, tensor primitives and GPU hardware—and trace one inference request from API to GPU kernel.

| Technical dimension | Focus |
| :--- | :--- |
| **Concepts** | VisionPort system architecture and lifecycle |
| **System behaviour** | Request tracing, preprocessing and component contracts |
| **Evidence and decisions** | Dataset, model artefacts and inference hardware |

## Session workflow

```mermaid
flowchart LR
N1["Traffic image"]
N2["VisionPort purpose"]
N3["Lifecycle map"]
N4["Request path"]
N1 --> N2
N2 --> N3
N3 --> N4
```

## Practical procedure

1. Translate the session problem into a labelled system or data-flow map.
2. Identify each stage's inputs, outputs, dependencies and artefacts.
3. Run the available notebook or inspect the supplied evidence; record the environment and assumptions.
4. Explain where failures, resource pressure or latency can enter the end-to-end path.

### Session-specific attention points

- Use the captured result report to identify the request inputs, detections and returned bounding boxes.
- Separate the demonstrated YOLOv8 inference step from the full FastAPI/Triton/TensorRT serving architecture.

## Evidence to retain

| Evidence item | Expected material |
| :--- | :--- |
| **Source** | Notebook/script, dependencies and configuration. |
| **Inputs** | Dataset/model provenance, sample selection, tensor shape and preprocessing. |
| **Execution** | Raw console output, environment/hardware information and errors resolved. |
| **Results** | Relevant plots, tables, output tensors, model artefacts or profiler traces. |
| **Analysis** | Correctness, limitations and engineering trade-off. |

## Repository files

| File | State |
| :--- | :--- |
| [`visionport_object_detection.ipynb`](./visionport_object_detection.ipynb) | Present in the repository |
| [`visionport_object_detection.py`](./visionport_object_detection.py) | Present in the repository |
| [`detection_results.md`](./detection_results.md) | Present in the repository |

## Captured evidence and limitations

The YOLOv8 Nano run records 21 detections at confidence 0.25 and image size 640. See the linked detection report for classes, confidence scores and bounding boxes.


> [!WARNING]
> The notebook uses Google Colab upload/download helpers. The companion .py file contains IPython `!pip` syntax and `google.colab` imports; run the notebook in Colab rather than treating this as a plain standalone Python script.

## Validation checklist

- [ ] Every component has a clear responsibility and input/output contract.
- [ ] The trace distinguishes preprocessing, data transfer, inference and postprocessing.
- [ ] Environment, dataset and model artefact assumptions are recorded.
- [ ] Link the final evidence from this README.
- [ ] Label results accurately as measured, synthetic, simulated, partial or planned.
- [ ] Record the exact software, hardware, input and benchmark conditions.

## Session navigation

| Previous | Index | Next |
| :--- | :---: | ---: |
| [Course home](../../README.md) | [All skills](../README.md) | [Skill 02 →](../skill%2002/README.md) |

<p align="right"><a href="#skill-01">Back to top ↑</a></p>
