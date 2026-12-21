<div align="center">

# SKILL 11 · PyTorch-to-ONNX Export Pipeline and ONNX Graph Validation

**M2 · Inference Optimisation** · `CO2` · Session 11 of 48

![Captured ONNX checker · parity pass](https://img.shields.io/badge/Captured_ONNX_checker_%C2%B7_parity_pass-2E8B57?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO2](../README.md#co2)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **11 / 48** |
| **Course outcome** | **CO2** · BTL 3 · Apply |
| **Module** | M2 · Inference Optimisation |
| **Lab focus** | PyTorch-to-ONNX Export Pipeline and ONNX Graph Validation |
| **Repository status** | Batch-1 and batch-4 parity assertions added · re-run required |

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
N1["PyTorch model"]
N2["Export signature"]
N3["ONNX file"]
N4["Checker and graph"]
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

- Run ONNX checker and inspect graph names, shapes and opset before runtime inference.
- Preserve the exact tolerances, model weights, batch size and execution provider used for parity.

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
| [`PyTorch_to_ONNX_Export_Pipeline_and_ONNX_Graph_Validation.ipynb`](./PyTorch_to_ONNX_Export_Pipeline_and_ONNX_Graph_Validation.ipynb) | Present in the repository |

## Captured evidence and limitations

The previous capture reported ONNX IR v10, input [batch, 3, 256, 256], output [batch, 12288, 9], and a batch-1 maximum absolute parity difference of 8.94e-08. The notebook now selects the `dynamo=False` exporter and asserts PyTorch/ONNX parity for both batch 1 and batch 4. Old cell outputs were cleared; rerun the corrected notebook before relying on fresh numeric results.


> [!NOTE]
> The prior `dynamic_axes`/dynamo exporter mismatch has been addressed by explicitly selecting the exporter mode compatible with `dynamic_axes`. The generated ONNX model is stored in the Colab workspace or Drive, not committed as a large binary artefact.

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
| [← Skill 10](../skill%2010/README.md) | [All skills](../README.md) | [Skill 12 →](../skill%2012/README.md) |

<p align="right"><a href="#skill-11">Back to top ↑</a></p>
