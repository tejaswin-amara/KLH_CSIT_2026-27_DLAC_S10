<div align="center">

# SKILL 05 · COCO Dataset Exploration: Indian Traffic Images, Categories and Bounding-Box Annotations

**M1 · The Deep Learning System as a Whole** · `CO1` · Session 05 of 48

![Captured COCO128 run · 90 annotations](https://img.shields.io/badge/Captured_COCO128_run_%C2%B7_90_annotations-2E8B57?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO1](../README.md#co1)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **05 / 48** |
| **Course outcome** | **CO1** · BTL 4 · Analyse |
| **Module** | M1 · The Deep Learning System as a Whole |
| **Lab focus** | COCO Dataset Exploration: Indian Traffic Images, Categories and Bounding-Box Annotations |
| **Repository status** | Captured COCO128 run · 90 annotations |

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
N1["COCO ZIP"]
N2["Images and YOLO labels"]
N3["Traffic class filter"]
N4["Boxes and summaries"]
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

- Check image-to-label filename matching and validate YOLO category IDs before drawing boxes.
- Retain the category counts, sample visualisations and normalised box-size distributions.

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
| [`TRAFFIC IMAGE PROCESSING.ipynb`](./TRAFFIC%20IMAGE%20PROCESSING.ipynb) | Present in the repository |

## Captured evidence and limitations

The captured COCO128 run reports 128 images and 128 annotation files; 22 traffic images and 90 annotations across seven categories: car 46, bus 7, traffic light 13, truck 12, bicycle 6, motorcycle 5, stop sign 1. Average objects per traffic image: 4.09; mean normalised box width: 0.1239; height: 0.1124.


> [!WARNING]
> This is a COCO128 traffic-category subset, not a full Indian-road dataset. The notebook expects a ZIP with YOLO-format labels and uses Colab upload widgets.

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
| [← Skill 04](../skill%2004/README.md) | [All skills](../README.md) | [Skill 06 →](../skill%2006/README.md) |

<p align="right"><a href="#skill-05">Back to top ↑</a></p>
