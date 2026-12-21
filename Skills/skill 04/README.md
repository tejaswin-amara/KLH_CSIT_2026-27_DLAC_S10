<div align="center">

# SKILL 04 · Project Repository, Git Workflow and PyTorch–CUDA Development Environment Setup

**M1 · The Deep Learning System as a Whole** · `CO1` · Session 04 of 48

![Captured notebook · Tesla T4](https://img.shields.io/badge/Captured_notebook_%C2%B7_Tesla_T4-2E8B57?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO1](../README.md#co1)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **04 / 48** |
| **Course outcome** | **CO1** · BTL 4 · Analyse |
| **Module** | M1 · The Deep Learning System as a Whole |
| **Lab focus** | Project Repository, Git Workflow and PyTorch–CUDA Development Environment Setup |
| **Repository status** | Captured notebook · Tesla T4 |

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
N1["Create repository"]
N2["Git workflow"]
N3["Python environment"]
N4["PyTorch and CUDA check"]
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

- Record the environment and Git state before running the model.
- Treat the 25.65× result as a captured timing only; the notebook's identical class predictions do not establish model accuracy.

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
| [`VISIONPORT.ipynb`](./VISIONPORT.ipynb) | Present in the repository |

## Captured evidence and limitations

The stored run reports Tesla T4, CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.13.16 and 14.56 GB GPU memory. A 5,418-parameter CNN maps (8, 3, 64, 64) to (8, 10). Captured CPU/GPU averages are 7.9588 ms and 0.3103 ms (25.65×).


> [!WARNING]
> This is a captured notebook timing, not a repeated benchmark or model-accuracy result; all eight outputs predict class 2. The notebook deletes `/content/VisionPort` recursively if that path exists, so inspect that cell before rerunning in a reused Colab workspace.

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
| [← Skill 03](../skill%2003/README.md) | [All skills](../README.md) | [Skill 05 →](../skill%2005/README.md) |

<p align="right"><a href="#skill-04">Back to top ↑</a></p>
