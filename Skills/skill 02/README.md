<div align="center">

# SKILL 02 · End-to-End VisionPort Architecture: FastAPI, Triton, TensorRT, Model and GPU

**M1 · The Deep Learning System as a Whole** · `CO1` · Session 02 of 48

![Documentation only · source missing](https://img.shields.io/badge/Documentation_only_%C2%B7_source_missing-C58A24?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO1](../README.md#co1)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **02 / 48** |
| **Course outcome** | **CO1** · BTL 4 · Analyse |
| **Module** | M1 · The Deep Learning System as a Whole |
| **Lab focus** | End-to-End VisionPort Architecture: FastAPI, Triton, TensorRT, Model and GPU |
| **Repository status** | Documentation only · source missing |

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
N1["Client request"]
N2["FastAPI gateway"]
N3["Triton model route"]
N4["TensorRT and GPU"]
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

- Draw the actual request path and mark the responsibilities of the API, model repository, inference server and GPU.
- Do not claim the full serving stack runs in this repository: no runnable implementation is committed in this folder.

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
| No implementation file committed | Placeholder only; add the lab artefacts when available. |

## Captured evidence and limitations

The existing README refers to an external Skill_2.ipynb execution whose code source is not present in this repository. No runnable architecture implementation is committed in this folder.


> [!WARNING]
> The system diagram and procedure below describe the handout objective; they are not evidence that a FastAPI/Triton/TensorRT service has been implemented here.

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
| [← Skill 01](../skill%2001/README.md) | [All skills](../README.md) | [Skill 03 →](../skill%2003/README.md) |

<p align="right"><a href="#skill-02">Back to top ↑</a></p>
