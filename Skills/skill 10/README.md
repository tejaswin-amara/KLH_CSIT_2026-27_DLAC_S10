<div align="center">

# SKILL 10 · Prepare a YOLO-Style Detector for Export: Inference Wrapper and Tensor Contracts

**M2 · Inference Optimisation** · `CO2` · Session 10 of 48

![Captured contract checks · ONNX export](https://img.shields.io/badge/Captured_contract_checks_%C2%B7_ONNX_export-2E8B57?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO2](../README.md#co2)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **10 / 48** |
| **Course outcome** | **CO2** · BTL 3 · Apply |
| **Module** | M2 · Inference Optimisation |
| **Lab focus** | Prepare a YOLO-Style Detector for Export: Inference Wrapper and Tensor Contracts |
| **Repository status** | Captured contract checks · ONNX export |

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
N1["YOLO model"]
N2["Input contract"]
N3["Wrapper validation"]
N4["Export candidate"]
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

- Validate rank, dtype, dimensions and finite values before the model forward pass.
- Resolve the exporter warning by checking the dynamic-shape API for the installed PyTorch version.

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
| [`10_Prepare_YOLO_Style_Detector_for_Export_Inference_Wrapper_and_Tensor.ipynb`](./10_Prepare_YOLO_Style_Detector_for_Export_Inference_Wrapper_and_Tensor.ipynb) | Present in the repository |

## Captured evidence and limitations

The notebook reports a passing tensor-contract check for output shape (2, 3072, 9), float32, and catches an invalid 128×128 input where 256×256 is required. The stored output reports successful ONNX export.


> [!WARNING]
> The exporter emits a `dynamic_axes` warning when `dynamo=True`; check the installed PyTorch version's `dynamic_shapes` interface. A separate ONNX checker/runtime parity report is not shown in this notebook's captured output.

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
| [← Skill 09](../skill%2009/README.md) | [All skills](../README.md) | [Skill 11 →](../skill%2011/README.md) |

<p align="right"><a href="#skill-10">Back to top ↑</a></p>
