<div align="center">

# SKILL 36 · In-Place versus Functional Tensor Operations and Autograd-Safe Coding

**M5 · Tensor Primitives and PyTorch** · `CO5` · Session 36 of 48

![Scaffold · implementation not present](https://img.shields.io/badge/Scaffold_%C2%B7_implementation_not_present-64748B?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO5](../README.md#co5)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **36 / 48** |
| **Course outcome** | **CO5** · BTL 3 · Apply |
| **Module** | M5 · Tensor Primitives and PyTorch |
| **Lab focus** | In-Place versus Functional Tensor Operations and Autograd-Safe Coding |
| **Repository status** | Scaffold · implementation not present |

### Objective

Apply the CO5 outcome to the VisionPort deep-learning workflow. The final submission should make the implementation, inputs, execution conditions and evidence reproducible. A diagram or code cell without validation is not a complete engineering result.

### Outcome connection

Apply PyTorch tensor operations, broadcasting, contiguity, in-place versus functional operations, autograd graph reasoning and profiling to write efficient code.

| Technical dimension | Focus |
| :--- | :--- |
| **Concepts** | Tensor shape, dtype, device and broadcasting |
| **System behaviour** | Stride, contiguity, view/reshape and mutation semantics |
| **Evidence and decisions** | Autograd graph behaviour and profiler-led optimisation |

## Session workflow

```mermaid
flowchart LR
N1["Autograd graph"]
N2["In-place mutation"]
N3["Functional rewrite"]
N4["Gradient check"]
N1 --> N2
N2 --> N3
N3 --> N4
```

## Practical procedure

1. Create a minimal tensor example with explicit shape, dtype and device.
2. Apply the operation and inspect strides, storage, graph and gradient behaviour.
3. Add assertions and edge cases to catch silent shape/layout errors.
4. Profile the representative workload and retain before/after evidence for any optimisation.

### Session-specific attention points

- Map the key operations in In-Place versus Functional Tensor Operations and Autograd-Safe Coding to explicit inputs, outputs and tensor dimensions.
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

- [ ] Shape, dtype and device assertions cover normal and edge-case inputs.
- [ ] View/reshape and in-place behaviour are checked for correctness and autograd safety.
- [ ] Profiler claims are tied to a captured trace and reproducible workload.
- [ ] Link the final evidence from this README.
- [ ] Label results accurately as measured, synthetic, simulated, partial or planned.
- [ ] Record the exact software, hardware, input and benchmark conditions.

## Session navigation

| Previous | Index | Next |
| :--- | :---: | ---: |
| [← Skill 35](../skill%2035/README.md) | [All skills](../README.md) | [Skill 37 →](../skill%2037/README.md) |

<p align="right"><a href="#skill-36">Back to top ↑</a></p>
