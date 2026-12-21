<div align="center">

# SKILL 07 · Model Artefact Lifecycle: Architecture, Trained Checkpoint, ONNX Graph and TensorRT Engine

**M1 · The Deep Learning System as a Whole** · `CO1` · Session 07 of 48

![Bounded classifier smoke test · ONNX parity assertion; re-run required](https://img.shields.io/badge/Partial_notebook_output_%C2%B7_export_not_demonstrated-C58A24?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO1](../README.md#co1)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **07 / 48** |
| **Course outcome** | **CO1** · BTL 4 · Analyse |
| **Module** | M1 · The Deep Learning System as a Whole |
| **Lab focus** | Model Artefact Lifecycle: Architecture, Trained Checkpoint, ONNX Graph and TensorRT Engine |
| **Repository status** | Partial notebook output · export not demonstrated |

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
N1["Model definition"]
N2["Training checkpoint"]
N3["ONNX graph"]
N4["TensorRT engine"]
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

- Classify architecture configuration, checkpoint weights, ONNX graph and TensorRT engine as different artefact types.
- The saved output does not establish that ONNX export completed; rerun and retain checker/parity output.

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
| [`Deep_Learning_Experiment_7.ipynb`](./Deep_Learning_Experiment_7.ipynb) | Present in the repository |

## Captured evidence and limitations

The notebook is now a bounded CIFAR-10 classifier smoke test for checkpoint save/load, ONNX export, graph validation, ONNX Runtime parity and dynamic-batch handling. It trains no more than 32 batches from a 2,048-item subset. The exact input tensor is reused for PyTorch/ORT parity and a mismatch raises an assertion.


> [!WARNING]
> CIFAR-10 and the small fully connected network are a workflow smoke test only. This does not demonstrate a trained traffic detector, detection metrics, TensorRT compilation or a production VisionPort artefact chain. The previous incomplete cell outputs were cleared; the corrected notebook has not yet been re-executed.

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
| [← Skill 06](../skill%2006/README.md) | [All skills](../README.md) | [Skill 08 →](../skill%2008/README.md) |

<p align="right"><a href="#skill-07">Back to top ↑</a></p>
