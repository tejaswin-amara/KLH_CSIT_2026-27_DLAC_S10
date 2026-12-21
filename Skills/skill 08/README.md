<div align="center">

# SKILL 08 · GPU Inference Execution Path and System-Level Bottleneck Identification

**M1 · The Deep Learning System as a Whole** · `CO1` · Session 08 of 48

![Corrected synthetic-CNN benchmark; prior output cleared and re-run required](https://img.shields.io/badge/Captured_T4_benchmark_%C2%B7_synthetic_CNN-2E8B57?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO1](../README.md#co1)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **08 / 48** |
| **Course outcome** | **CO1** · BTL 4 · Analyse |
| **Module** | M1 · The Deep Learning System as a Whole |
| **Lab focus** | GPU Inference Execution Path and System-Level Bottleneck Identification |
| **Repository status** | Captured T4 benchmark · synthetic CNN |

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
N1["Input preparation"]
N2["Host-to-device"]
N3["GPU execution"]
N4["Output and bottleneck"]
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

- Separate host-to-device transfer, model/kernel execution and end-to-end time.
- Do not report the synthetic CNN benchmark as VisionPort detector throughput.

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
| [`8_GPU_Inference_Execution_Path_and_System_Level_Bottleneck_Identification.ipynb`](./8_GPU_Inference_Execution_Path_and_System_Level_Bottleneck_Identification.ipynb) | Present in the repository |

## Captured evidence and limitations

The former Tesla T4 notebook capture reported batch-1/8/32/64 timings, throughput and memory. Those numbers predate the timing-boundary corrections and have been cleared from the notebook. Re-run the revised notebook to obtain new measurements.


> [!WARNING]
> This is still a synthetic microbenchmark with a randomly initialised CNN and generated tensors, not the full VisionPort detector or service. The revised code excludes host random-number generation from the H2D interval and uses CUDA events for model-step timing. The model-step interval includes framework dispatch and launch overhead; it is not a pure kernel duration.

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
| [← Skill 07](../skill%2007/README.md) | [All skills](../README.md) | [Skill 09 →](../skill%2009/README.md) |

<p align="right"><a href="#skill-08">Back to top ↑</a></p>
