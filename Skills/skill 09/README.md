<div align="center">

# SKILL 09 · Inference Baseline: Accuracy, mAP, Latency, Throughput and GPU Memory Measurement

**M2 · Inference Optimisation** · `CO2` · Session 09 of 48

![Scaffold · implementation not present](https://img.shields.io/badge/Scaffold_%C2%B7_implementation_not_present-64748B?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO2](../README.md#co2)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **09 / 48** |
| **Course outcome** | **CO2** · BTL 3 · Apply |
| **Module** | M2 · Inference Optimisation |
| **Lab focus** | Inference Baseline: Accuracy, mAP, Latency, Throughput and GPU Memory Measurement |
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
N1["Fixed model and data"]
N2["Warm-up"]
N3["Accuracy and mAP"]
N4["Latency and memory"]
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

- Use a fixed evaluation split and consistent image size, confidence threshold and NMS configuration.
- Record mAP alongside latency, throughput and peak GPU memory.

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
| No implementation file committed | README creates this directory. |

## Captured evidence and limitations

> [!NOTE]
> No source, notebook or measurement report was present for Skill 09 when the repository was audited. This README creates the missing skill directory.


> [!WARNING]
> Add a fixed evaluation dataset, model/configuration, raw metrics and repeatable benchmark procedure when completing the lab.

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
| [← Skill 08](../skill%2008/README.md) | [All skills](../README.md) | [Skill 10 →](../skill%2010/README.md) |

<p align="right"><a href="#skill-09">Back to top ↑</a></p>
