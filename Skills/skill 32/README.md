<div align="center">

# SKILL 32 · Architecture Comparison and Selection Based on Detection Task and GPU Compute Budget

**M4 · Deep Learning Architectures** · `CO4` · Session 32 of 48

![Scaffold · implementation not present](https://img.shields.io/badge/Scaffold_%C2%B7_implementation_not_present-64748B?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO4](../README.md#co4)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **32 / 48** |
| **Course outcome** | **CO4** · BTL 4 · Analyse |
| **Module** | M4 · Deep Learning Architectures |
| **Lab focus** | Architecture Comparison and Selection Based on Detection Task and GPU Compute Budget |
| **Repository status** | Scaffold · implementation not present |

### Objective

Apply the CO4 outcome to the VisionPort deep-learning workflow. The final submission should make the implementation, inputs, execution conditions and evidence reproducible. A diagram or code cell without validation is not a complete engineering result.

### Outcome connection

Analyse CNN, detection and Transformer architectures and select a suitable design using task requirements, accuracy, latency and compute budget.

| Technical dimension | Focus |
| :--- | :--- |
| **Concepts** | CNN feature extraction, receptive field and detection |
| **System behaviour** | Attention, positional encoding, residual and normalisation placement |
| **Evidence and decisions** | Architecture quality versus compute budget |

## Session workflow

```mermaid
flowchart LR
N1["Task and dataset"]
N2["Accuracy target"]
N3["Compute budget"]
N4["Architecture decision"]
N1 --> N2
N2 --> N3
N3 --> N4
```

## Practical procedure

1. Identify the task, dataset properties and target object scales.
2. Trace the relevant architecture blocks and tensor dimensions.
3. Compare the required design alternatives using task-relevant evidence.
4. Justify the architecture choice against accuracy, latency, memory and compute budget.

### Session-specific attention points

- Map the key operations in Architecture Comparison and Selection Based on Detection Task and GPU Compute Budget to explicit inputs, outputs and tensor dimensions.
- Retain a small correctness test before running a large dataset or expensive training workload.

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

> [!NOTE]
> Only a `.gitkeep` placeholder was present in this folder when the repository was audited. No notebook, source implementation or captured experiment output is currently committed.


> [!WARNING]
> The objective and workflow below are derived from the official course handout. They define the intended practical work; they are not claims that the lab has been executed.

## Validation checklist

- [ ] Tensor dimensions and spatial scales are traceable through selected blocks.
- [ ] Architecture comparisons use the same task and evaluation conditions.
- [ ] The final choice is justified against a stated compute/deployment budget.
- [ ] Link the final evidence from this README.
- [ ] Label results accurately as measured, synthetic, simulated, partial or planned.
- [ ] Record the exact software, hardware, input and benchmark conditions.

## Session navigation

| Previous | Index | Next |
| :--- | :---: | ---: |
| [← Skill 31](../skill%2031/README.md) | [All skills](../README.md) | [Skill 33 →](../skill%2033/README.md) |

<p align="right"><a href="#skill-32">Back to top ↑</a></p>
