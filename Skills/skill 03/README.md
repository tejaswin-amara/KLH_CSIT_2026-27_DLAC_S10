<div align="center">

# SKILL 03 · Inference Request Trace: API Input, Preprocessing, Model Execution and Response

**M1 · The Deep Learning System as a Whole** · `CO1` · Session 03 of 48

![Script present · simulated stage inputs](https://img.shields.io/badge/Script_present_%C2%B7_simulated_stage_inputs-9A6A11?style=flat-square)

[Course overview](../../README.md) · [48-session index](../README.md) · [Module CO1](../README.md#co1)

</div>

---

## Lab brief

| Course detail | Specification |
| :--- | :--- |
| **Course** | Deep Learning with Accelerated Computing · `25CS3112E` |
| **Session** | **03 / 48** |
| **Course outcome** | **CO1** · BTL 4 · Analyse |
| **Module** | M1 · The Deep Learning System as a Whole |
| **Lab focus** | Inference Request Trace: API Input, Preprocessing, Model Execution and Response |
| **Repository status** | Script present · simulated stage inputs |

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
N1["HTTP input"]
N2["Decode and resize"]
N3["Tensor preparation"]
N4["Model and response"]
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

- Keep the four latency series and concurrency levels visible in the chart.
- Replace simulated stage values with timestamped measurements before drawing live-system conclusions.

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
| [`visionport_lifecycle_benchmark.py`](./visionport_lifecycle_benchmark.py) | Present in the repository |

## Captured evidence and limitations

The script generates a stacked chart for concurrency levels 1, 4, 8 and 16 using fixed, explicitly simulated stage values. It validates the four concurrency inputs and creates the output directory when needed. These values are a teaching illustration, not measured observations.


> [!WARNING]
> The `perf_counter` interval is chart-generation time, not HTTP latency or GPU inference. No VisionPort service is measured. Replace the illustrative arrays with timestamped measurements from a real request pipeline before making performance claims.

Run from the repository root:

```bash
python "Skills/skill 03/visionport_lifecycle_benchmark.py"
```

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
| [← Skill 02](../skill%2002/README.md) | [All skills](../README.md) | [Skill 04 →](../skill%2004/README.md) |

<p align="right"><a href="#skill-03">Back to top ↑</a></p>
