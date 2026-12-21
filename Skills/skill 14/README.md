<div align="center">

# SKILL 14 · INT8 Post-Training Quantisation and Representative Calibration Dataset Preparation

**M2 · Inference Optimisation** · `CO2` · Session 14 of 48

![Scaffold · implementation not present](https://img.shields.io/badge/Scaffold_%C2%B7_implementation_not_present-64748B?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO2](../README.md#co2)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **14 / 48** |
| **Course outcome** | **CO2** · BTL 3 · Apply |
| **Module** | M2 · Inference Optimisation |
| **Lab focus** | INT8 Post-Training Quantisation and Representative Calibration Dataset Preparation |
| **Repository status** | Scaffold · implementation not present |

### Objective

Apply the CO2 outcome to the VisionPort deep-learning workflow. The final submission should make the implementation, inputs, execution conditions and evidence reproducible. A diagram or code cell without validation is not a complete engineering result.

### Outcome connection

Apply quantisation, pruning, distillation, ONNX export, TensorRT compilation and batching strategies to fit accuracy, latency, memory and cost budgets.

| Technical dimension | Focus |
| :--- | :--- |
| **Concepts** | FP32 / FP16 / INT8 precision and model compression |
| **System behaviour** | PyTorch → ONNX → TensorRT export and runtime parity |
| **Evidence and decisions** | Batching, latency percentiles and deployment trade-offs |

## Session workflow

```mermaid
flowchart LR
N1["Calibration samples"]
N2["Precision variants"]
N3["Parity and latency"]
N4["Engine choice"]
N1 --> N2
N2 --> N3
N3 --> N4
```

## Practical procedure

1. Fix the model, input contract, preprocessing and evaluation sample before changing the runtime.
2. Apply the export, precision, calibration or batching step required by the session.
3. Validate graph/runtime compatibility and compare outputs against the baseline.
4. Report parity or accuracy together with latency, throughput, memory and runtime conditions.

### Session-specific attention points

- Map the key operations in INT8 Post-Training Quantisation and Representative Calibration Dataset Preparation to explicit inputs, outputs and tensor dimensions.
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

- [ ] Baseline and optimised runs use identical inputs and preprocessing.
- [ ] The ONNX graph and engine are checked before runtime comparison.
- [ ] Accuracy/parity is reported together with latency and memory—not speed alone.
- [ ] Link the final evidence from this README.
- [ ] Label results accurately as measured, synthetic, simulated, partial or planned.
- [ ] Record the exact software, hardware, input and benchmark conditions.

## Session navigation

| Previous | Index | Next |
| :--- | :---: | ---: |
| [← Skill 13](../skill%2013/README.md) | [All skills](../README.md) | [Skill 15 →](../skill%2015/README.md) |

<p align="right"><a href="#skill-14">Back to top ↑</a></p>
