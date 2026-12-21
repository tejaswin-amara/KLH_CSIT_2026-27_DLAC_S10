<div align="center">

# SKILL 06 · Dataset Audit and Visualisation: Class Distribution, Image Quality and Annotation Validation

**M1 · The Deep Learning System as a Whole** · `CO1` · Session 06 of 48

![Script present · CIFAR-10 baseline mismatch](https://img.shields.io/badge/Script_present_%C2%B7_CIFAR-10_baseline_mismatch-C58A24?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO1](../README.md#co1)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **06 / 48** |
| **Course outcome** | **CO1** · BTL 4 · Analyse |
| **Module** | M1 · The Deep Learning System as a Whole |
| **Lab focus** | Dataset Audit and Visualisation: Class Distribution, Image Quality and Annotation Validation |
| **Repository status** | Script present · CIFAR-10 baseline mismatch |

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
N1["Dataset scan"]
N2["Class distribution"]
N3["Image quality"]
N4["Annotation audit"]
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

- For handout alignment, audit COCO traffic images and validate bounding-box coordinates, class IDs and missing labels.
- Keep the existing CIFAR-10 code labelled as a separate dataset baseline.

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
| [`dlac.py`](./dlac.py) | Present in the repository |

## Captured evidence and limitations

The script audits up to 50,000 CIFAR-10 training samples: class counts, image dimensions, pixel intensity, edge-variance sharpness, invalid labels and corrupt images. It creates a multi-panel visual summary.


> [!WARNING]
> The handout asks for COCO traffic data and bounding-box validation. This script uses CIFAR-10 classification data and does not implement COCO box validation. No saved execution report is committed.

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
| [← Skill 05](../skill%2005/README.md) | [All skills](../README.md) | [Skill 07 →](../skill%2007/README.md) |

<p align="right"><a href="#skill-06">Back to top ↑</a></p>
