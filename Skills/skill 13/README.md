<div align="center">

# SKILL 13 · TensorRT Engine Compilation: Builder Configuration and FP32/FP16 Precision

**M2 · Inference Optimisation** · `CO2` · Session 13 of 48

![Captured TensorRT 11.5 run · T4](https://img.shields.io/badge/Captured_TensorRT_11.5_run_%C2%B7_T4-2E8B57?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO2](../README.md#co2)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **13 / 48** |
| **Course outcome** | **CO2** · BTL 3 · Apply |
| **Module** | M2 · Inference Optimisation |
| **Lab focus** | TensorRT Engine Compilation: Builder Configuration and FP32/FP16 Precision |
| **Repository status** | Captured TensorRT 11.5 run · T4 |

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
N1["ONNX graph"]
N2["Builder profiles"]
N3["FP32 / FP16 engines"]
N4["Batch execution"]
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

- Compare precision modes at more than one batch size; FP16 is not automatically faster for every workload.
- Record engine build flags, optimisation profiles, hardware/runtime versions and parity metrics.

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
| [`DLAC_Skill_13.ipynb`](./DLAC_Skill_13.ipynb) | Present in the repository |
| [`image.png`](./image.png) | Present in the repository |

## Captured evidence and limitations

The notebook reports Tesla T4, CUDA 13.0, TensorRT 11.5.0.63, ONNX 1.23.2 and ORT 1.32.0. FP32/FP16 engines are built with dynamic batch profiles. Captured parity: max absolute difference 0.001038 and cosine similarity 1.0; five detections in each path. Batch 1 latency: FP32 7.54 ms, FP16 5.65 ms (1.34×); batch 4: FP32 20.37 ms, FP16 21.37 ms (0.95×).


> [!WARNING]
> The ONNX export log identifies CPU execution on an Intel Xeon despite the notebook's Tesla T4 hardware audit. FP16 is slower at batch 4. Treat this as captured experimental evidence, not a universal deployment recommendation; rerun with pinned environment and GPU execution validated.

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
| [← Skill 12](../skill%2012/README.md) | [All skills](../README.md) | [Skill 14 →](../skill%2014/README.md) |

<p align="right"><a href="#skill-13">Back to top ↑</a></p>
