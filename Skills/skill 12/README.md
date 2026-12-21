<div align="center">

# SKILL 12 · ONNX Runtime Inference and PyTorch–ONNX Prediction Parity Testing

**M2 · Inference Optimisation** · `CO2` · Session 12 of 48

![Captured CPU parity pass · synthetic TinyYOLO](https://img.shields.io/badge/Captured_CPU_parity_pass_%C2%B7_synthetic_TinyYOLO-2E8B57?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO2](../README.md#co2)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **12 / 48** |
| **Course outcome** | **CO2** · BTL 3 · Apply |
| **Module** | M2 · Inference Optimisation |
| **Lab focus** | ONNX Runtime Inference and PyTorch–ONNX Prediction Parity Testing |
| **Repository status** | One-to-one detection matching and fail-fast parity checks; re-run required |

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
N1["Shared input tensor"]
N2["PyTorch inference"]
N3["ONNX Runtime"]
N4["Parity report"]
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

- Use identical preprocessed tensors for PyTorch and ORT; compare raw tensors and decoded detections.
- Keep the current CPU/synthetic/TinyYOLO evidence distinct from real traffic-detector GPU results.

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
| [`DLAC Skill 12.ipynb`](./DLAC%20Skill%2012.ipynb) | Present in the repository |

## Captured evidence and limitations

The previous CPU-only run used five synthetic images and a TinyYOLO stand-in. Its recorded tensor parity and timing values are historical. The corrected source now uses one-to-one detection matching (class, IoU and score constraints), validates decoded images and raises an error when tensor or detection parity fails. Old cell outputs were cleared; rerun the notebook to produce evidence for this version.


> [!WARNING]
> The notebook continues to use a TinyYOLO stand-in and synthetic inputs unless replaced with the approved VisionPort model and real traffic images. The historical capture used CPUExecutionProvider. This validates a parity workflow only; it is not evidence of production detector accuracy or GPU performance.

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
| [← Skill 11](../skill%2011/README.md) | [All skills](../README.md) | [Skill 13 →](../skill%2013/README.md) |

<p align="right"><a href="#skill-12">Back to top ↑</a></p>
