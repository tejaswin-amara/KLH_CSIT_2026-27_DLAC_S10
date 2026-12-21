<div align="center">

# SKILL 44 · CUDA Memory Access, Coalescing, Warp Divergence and Kernel Execution Principles

**M6 · GPU and Accelerated Computing** · `CO6` · Session 44 of 48

![Scaffold · implementation not present](https://img.shields.io/badge/Scaffold_%C2%B7_implementation_not_present-64748B?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO6](../README.md#co6)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **44 / 48** |
| **Course outcome** | **CO6** · BTL 3 · Apply |
| **Module** | M6 · GPU and Accelerated Computing |
| **Lab focus** | CUDA Memory Access, Coalescing, Warp Divergence and Kernel Execution Principles |
| **Repository status** | Scaffold · implementation not present |

### Objective

Apply the CO6 outcome to the VisionPort deep-learning workflow. The final submission should make the implementation, inputs, execution conditions and evidence reproducible. A diagram or code cell without validation is not a complete engineering result.

### Outcome connection

Apply CUDA execution and memory hierarchy concepts, kernel design, occupancy reasoning and profiling to understand and influence GPU execution.

| Technical dimension | Focus |
| :--- | :--- |
| **Concepts** | CUDA threads, warps, blocks, grids and host/device roles |
| **System behaviour** | Registers, shared/global memory, cache and coalescing |
| **Evidence and decisions** | Kernel correctness, occupancy, divergence and Nsight profiling |

## Session workflow

```mermaid
flowchart LR
N1["Adjacent addresses"]
N2["Coalesced access"]
N3["Branch divergence"]
N4["Kernel behaviour"]
N1 --> N2
N2 --> N3
N3 --> N4
```

## Practical procedure

1. Define the operation, tensor contract, hardware and reference implementation.
2. Map data elements to CUDA threads, blocks and grids; add bounds checks.
3. Implement or inspect the kernel and compare results against the reference.
4. Use timing and profiling evidence to explain memory, occupancy or execution behaviour.

### Session-specific attention points

- Map the key operations in CUDA Memory Access, Coalescing, Warp Divergence and Kernel Execution Principles to explicit inputs, outputs and tensor dimensions.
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

- [ ] Kernel bounds and edge sizes are tested, including sizes not divisible by block size.
- [ ] CUDA output is compared with a trusted PyTorch/CPU reference.
- [ ] Benchmarking includes warm-up, synchronisation and repeatable measurements.
- [ ] Link the final evidence from this README.
- [ ] Label results accurately as measured, synthetic, simulated, partial or planned.
- [ ] Record the exact software, hardware, input and benchmark conditions.

## Session navigation

| Previous | Index | Next |
| :--- | :---: | ---: |
| [← Skill 43](../skill%2043/README.md) | [All skills](../README.md) | [Skill 45 →](../skill%2045/README.md) |

<p align="right"><a href="#skill-44">Back to top ↑</a></p>
