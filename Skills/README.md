<div align="center">

<img src="../assets/readme/dlac-skill-roadmap.svg" alt="Six deep-learning course outcomes mapped to 48 practical skilling sessions" width="100%">

# DLAC · 48 Skilling Sessions

**25CS3112E** · Deep Learning with Accelerated Computing  
Department of Computer Science and Information Technology · 2026–2027 Even Semester

[← Course overview](../README.md) · [VisionPort system context](../README.md#visionport-system-context)

</div>

---

## How to use this index

The skilling course contains **48 practical sessions**, organised into six outcome-aligned modules with eight sessions per course outcome. Open an individual page for the lab objective, system flow, procedure, evidence requirements, current repository files and validation checklist.

> [!IMPORTANT]
> The status column distinguishes runnable source from historical captures and unimplemented labs. Notebook outputs were cleared when affected notebooks were corrected; previous numerical results are historical and must not be treated as validation of current source. CUDA/TensorRT execution remains hardware-dependent.

## Curriculum map

| Module | Outcome | Sessions | Engineering focus |
| :--- | :---: | :---: | :--- |
| **M1 · The Deep Learning System as a Whole** | [CO1](#co1) | 01–08 | VisionPort lifecycle, request path, dataset and GPU inference |
| **M2 · Inference Optimisation** | [CO2](#co2) | 09–16 | Quantisation, export, ONNX, TensorRT and batching |
| **M3 · Training Deep Networks** | [CO3](#co3) | 17–24 | Autograd, AMP, DDP and checkpoint recovery |
| **M4 · Deep Learning Architectures** | [CO4](#co4) | 25–32 | CNNs, detectors, Transformers and architecture choice |
| **M5 · Tensor Primitives and PyTorch** | [CO5](#co5) | 33–40 | Tensor layout, autograd safety and profiling |
| **M6 · GPU and Accelerated Computing** | [CO6](#co6) | 41–48 | CUDA execution, memory, kernels and Nsight |

## Learning progression

```mermaid
flowchart LR
 A["CO1 · Map the system"] --> B["CO2 · Optimise inference"]
 B --> C["CO3 · Train reliably"] --> D["CO4 · Select architectures"]
 D --> E["CO5 · Optimise tensor code"] --> F["CO6 · Engineer GPU kernels"]
```

<a id="co1"></a>

## CO1 · M1 · The Deep Learning System as a Whole

Analyse a deep-learning system as a layered stack—served model, inference-optimisation pipeline, trained checkpoints, architecture, tensor primitives and GPU hardware—and trace one inference request from API to GPU kernel.

| Skill | Session | Repository evidence |
| :---: | :--- | :--- |
| [**01**](./skill%2001/README.md) | VisionPort Project Orientation and Deep Learning System Lifecycle Mapping | Portable CLI · Colab notebook · historical capture |
| [**02**](./skill%2002/README.md) | End-to-End VisionPort Architecture: FastAPI, Triton, TensorRT, Model and GPU | Documentation only · source missing |
| [**03**](./skill%2003/README.md) | Inference Request Trace: API Input, Preprocessing, Model Execution and Response | Simulated chart · no live-service benchmark |
| [**04**](./skill%2004/README.md) | Project Repository, Git Workflow and PyTorch–CUDA Development Environment Setup | Workspace-safe notebook · historical T4 capture |
| [**05**](./skill%2005/README.md) | COCO Dataset Exploration: Indian Traffic Images, Categories and Bounding-Box Annotations | Safe ZIP extraction · YOLO label validation |
| [**06**](./skill%2006/README.md) | Dataset Audit and Visualisation: Class Distribution, Image Quality and Annotation Validation | YOLO and native COCO dataset audit · tests added |
| [**07**](./skill%2007/README.md) | Model Artefact Lifecycle: Architecture, Trained Checkpoint, ONNX Graph and TensorRT Engine | Bounded smoke test · ONNX parity assertion |
| [**08**](./skill%2008/README.md) | GPU Inference Execution Path and System-Level Bottleneck Identification | Corrected timings · synthetic CNN only |

<a id="co2"></a>

## CO2 · M2 · Inference Optimisation

Apply quantisation, pruning, distillation, ONNX export, TensorRT compilation and batching strategies to fit accuracy, latency, memory and cost budgets.

| Skill | Session | Repository evidence |
| :---: | :--- | :--- |
| [**09**](./skill%2009/README.md) | Inference Baseline: Accuracy, mAP, Latency, Throughput and GPU Memory Measurement | Scaffold · implementation not present |
| [**10**](./skill%2010/README.md) | Prepare a YOLO-Style Detector for Export: Inference Wrapper and Tensor Contracts | Exporter corrected · re-run required |
| [**11**](./skill%2011/README.md) | PyTorch-to-ONNX Export Pipeline and ONNX Graph Validation | Batch parity checks · re-run required |
| [**12**](./skill%2012/README.md) | ONNX Runtime Inference and PyTorch–ONNX Prediction Parity Testing | One-to-one detection matching · re-run required |
| [**13**](./skill%2013/README.md) | TensorRT Engine Compilation: Builder Configuration and FP32/FP16 Precision | Real TensorRT execution · SKIPPED without GPU runtime |
| [**14**](./skill%2014/README.md) | INT8 Post-Training Quantisation and Representative Calibration Dataset Preparation | Scaffold · implementation not present |
| [**15**](./skill%2015/README.md) | Batching Strategy: Throughput, Latency Percentiles and Dynamic-Batch Experiments | Scaffold · implementation not present |
| [**16**](./skill%2016/README.md) | TensorRT Engine Selection and Accuracy–Latency Trade-off Report | Scaffold · implementation not present |

<a id="co3"></a>

## CO3 · M3 · Training Deep Networks

Apply autograd, modern optimisers, learning-rate schedules, mixed precision, gradient accumulation, DDP and checkpointing to train deep networks reliably.

| Skill | Session | Repository evidence |
| :---: | :--- | :--- |
| [**17**](./skill%2017/README.md) | PyTorch Detection Training Pipeline: Dataset, DataLoader, Model and Loss Integration | Scaffold · implementation not present |
| [**18**](./skill%2018/README.md) | Autograd-Based Training Loop and Optimiser Implementation | Scaffold · implementation not present |
| [**19**](./skill%2019/README.md) | Warmup and Cosine Learning-Rate Scheduling for Detector Training | Scaffold · implementation not present |
| [**20**](./skill%2020/README.md) | Single-GPU Training Smoke Test and Validation Pipeline with mAP@0.5 | Scaffold · implementation not present |
| [**21**](./skill%2021/README.md) | Automatic Mixed Precision (AMP) Training and Numerical-Stability Checks | Scaffold · implementation not present |
| [**22**](./skill%2022/README.md) | Gradient Accumulation, Effective Batch Size and Gradient Clipping | Scaffold · implementation not present |
| [**23**](./skill%2023/README.md) | Two-GPU Distributed Data Parallel Training with DistributedSampler | Scaffold · implementation not present |
| [**24**](./skill%2024/README.md) | Full Checkpointing, Training Resumption, TensorBoard Logging and DDP Performance Evidence | Scaffold · implementation not present |

<a id="co4"></a>

## CO4 · M4 · Deep Learning Architectures

Analyse CNN, detection and Transformer architectures and select a suitable design using task requirements, accuracy, latency and compute budget.

| Skill | Session | Repository evidence |
| :---: | :--- | :--- |
| [**25**](./skill%2025/README.md) | CNN Foundations for Vision: Convolution, Feature Maps and Receptive Fields | Scaffold · implementation not present |
| [**26**](./skill%2026/README.md) | ResNet Residual Connections and EfficientNet Scaling for Visual Feature Extraction | Scaffold · implementation not present |
| [**27**](./skill%2027/README.md) | YOLO-Style Backbone and Multi-Scale Feature Extraction for Traffic Objects | Scaffold · implementation not present |
| [**28**](./skill%2028/README.md) | Detector Neck, Feature Fusion and Detection-Head Analysis | Scaffold · implementation not present |
| [**29**](./skill%2029/README.md) | Transformer Block: Query, Key, Value and Scaled Dot-Product Attention | Scaffold · implementation not present |
| [**30**](./skill%2030/README.md) | Multi-Head Attention, Residual Connections and Layer-Normalisation Placement | Scaffold · implementation not present |
| [**31**](./skill%2031/README.md) | Vision Transformer and Modern Hybrid Architectures: ViT, ConvNeXt and Swin Overview | Scaffold · implementation not present |
| [**32**](./skill%2032/README.md) | Architecture Comparison and Selection Based on Detection Task and GPU Compute Budget | Scaffold · implementation not present |

<a id="co5"></a>

## CO5 · M5 · Tensor Primitives and PyTorch

Apply PyTorch tensor operations, broadcasting, contiguity, in-place versus functional operations, autograd graph reasoning and profiling to write efficient code.

| Skill | Session | Repository evidence |
| :---: | :--- | :--- |
| [**33**](./skill%2033/README.md) | PyTorch Tensor Creation, Shape, Data Type and CPU/CUDA Device Operations | Scaffold · implementation not present |
| [**34**](./skill%2034/README.md) | Tensor Indexing, Slicing, Masking and Broadcasting for Detection Data | Scaffold · implementation not present |
| [**35**](./skill%2035/README.md) | Tensor Strides, Contiguity, View and Reshape Operations | Scaffold · implementation not present |
| [**36**](./skill%2036/README.md) | In-Place versus Functional Tensor Operations and Autograd-Safe Coding | Scaffold · implementation not present |
| [**37**](./skill%2037/README.md) | Vectorised Tensor Operations for Image Preprocessing and Detection Postprocessing | Scaffold · implementation not present |
| [**38**](./skill%2038/README.md) | Autograd Graph Inspection, Gradient Tracking and Activation-Memory Awareness | Scaffold · implementation not present |
| [**39**](./skill%2039/README.md) | torch.profiler Trace Capture and TensorBoard Operator-Level Performance Analysis | Scaffold · implementation not present |
| [**40**](./skill%2040/README.md) | Tensor-Code Optimisation, Correctness Validation and Before–After Profiling | Scaffold · implementation not present |

<a id="co6"></a>

## CO6 · M6 · GPU and Accelerated Computing

Apply CUDA execution and memory hierarchy concepts, kernel design, occupancy reasoning and profiling to understand and influence GPU execution.

| Skill | Session | Repository evidence |
| :---: | :--- | :--- |
| [**41**](./skill%2041/README.md) | CUDA Programming Model: Host, Device, Threads, Warps, Blocks and Grids | Scaffold · implementation not present |
| [**42**](./skill%2042/README.md) | CUDA Thread-Index Arithmetic and Mapping Data-Parallel Operations to Threads | Scaffold · implementation not present |
| [**43**](./skill%2043/README.md) | GPU Memory Hierarchy: Registers, Shared Memory, Global Memory and L1/L2 Cache | Scaffold · implementation not present |
| [**44**](./skill%2044/README.md) | CUDA Memory Access, Coalescing, Warp Divergence and Kernel Execution Principles | Scaffold · implementation not present |
| [**45**](./skill%2045/README.md) | GPU Occupancy, Register Usage and Shared-Memory Resource Reasoning | Scaffold · implementation not present |
| [**46**](./skill%2046/README.md) | VisionPort CUDA Supporting Operation: Kernel Design for Letterbox or NMS Component | Scaffold · implementation not present |
| [**47**](./skill%2047/README.md) | CUDA Kernel Implementation, Correctness Testing and PyTorch Reference Comparison | Scaffold · implementation not present |
| [**48**](./skill%2048/README.md) | Nsight Compute Profiling and CUDA-versus-PyTorch Kernel Benchmark | Scaffold · implementation not present |

## Evidence conventions

| Status | Meaning |
| :--- | :--- |
| **Captured notebook/output** | Notebook and stored output are present. Values are reported as captured and are not independently reproduced by this documentation change. |
| **Script only / partial** | Source exists, but completed execution or required validation is not shown. |
| **Synthetic / simulated** | Inputs are generated or metrics are hard-coded; they are not live-system measurements. |
| **Scaffold** | No lab source is committed yet. The README describes the handout objective only. |

## Repository checks

From the repository root, run:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

GitHub Actions runs the CPU-only regression suite for pushes to `main` and `fix/**`, and for pull requests to `main`. It does not validate CUDA, TensorRT or multi-GPU execution.

## Submission standard

For a completed skill, retain the source notebook/script, environment and input details, raw outputs, generated plots/model artefacts, and a short analysis. Performance claims should state hardware, batch size, warm-up, synchronisation, repetitions and measurement boundary. Accuracy/parity claims should state dataset, preprocessing, confidence/NMS settings and tolerance.

[Back to course overview](../README.md)
