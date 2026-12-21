<div align="center">

# SKILL 13 · TensorRT Engine Compilation: Builder Configuration and FP32/FP16 Precision

**M2 · Inference Optimisation** · `CO2` · Session 13 of 48

![Real TensorRT execution · hardware-dependent](https://img.shields.io/badge/Captured_TensorRT_11.5_run_%C2%B7_T4-2E8B57?style=flat-square)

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
| **Repository status** | TensorRT notebook rewritten; CUDA/TensorRT execution required for engine validation |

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

The previous revision stored TensorRT 11.5 results, including FP32/FP16 timings. Those values are historical and are not validation of the rewritten notebook. The new workflow exports a real YOLOv8n ONNX model, validates ONNX Runtime output, and only builds/benchmarks a TensorRT engine when CUDA and TensorRT are installed. It compares batch 1 and batch 4 outputs against ONNX Runtime and writes a JSON report.


> [!IMPORTANT]
> The notebook no longer generates mock engine artefacts, copied outputs, fabricated build durations or fallback latency values. If CUDA or TensorRT is missing, FP32/FP16 engine work is reported as `SKIPPED`, not PASS. A real build or inference/parity error is reported as `FAILED`. The old `image.png` is a legacy output from the previous notebook and should not be interpreted as current-run evidence.

The TensorRT path is hardware-dependent and has not been independently executed by the repository's CPU-only CI workflow.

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
