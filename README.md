<div align="center">

<img src="assets/readme/dlac-hero.svg" alt="Deep Learning with Accelerated Computing — VisionPort, PyTorch, TensorRT and CUDA" width="100%">

# Deep Learning with Accelerated Computing

### `25CS3112E` · Deep-Learning Systems, Inference Optimisation and GPU Programming

[![Course](https://img.shields.io/badge/COURSE-25CS3112E-76B900?style=for-the-badge)](#course-at-a-glance)
[![Semester](https://img.shields.io/badge/SEMESTER-2026--2027_EVEN-172554?style=for-the-badge)](#course-at-a-glance)
[![Credits](https://img.shields.io/badge/CREDITS-4-0F766E?style=for-the-badge)](#course-at-a-glance)
[![Skilling](https://img.shields.io/badge/SKILLING-48_SESSIONS-0284C7?style=for-the-badge)](Skills/README.md)

**From a traffic-image request to a GPU kernel: trace the complete system, then measure and improve each layer.**

[Course roadmap](#course-roadmap) · [Course outcomes](#course-outcomes) · [48 skilling labs](Skills/README.md) · [Assessment](#assessment) · [Resources](#learning-resources)

</div>

---

## Course at a glance

| Academic detail | Course specification |
| :--- | :--- |
| **Institution** | K L Deemed to be University |
| **Department** | Department of Computer Science and Information Technology |
| **Course title** | Deep Learning with Accelerated Computing |
| **Course code** | `25CS3112E` |
| **Academic year / semester** | 2026–2027 · Even Semester |
| **L–T–P–S** | `2–0–0–8` |
| **Credits** | 4 |
| **Prerequisite** | `25SC2107E` · Machine Learning |
| **Course coordinator** | Anitha Chekuri |
| **Delivery plan** | 24 theory sessions · 48 skilling sessions |

## Course purpose

This course builds on the machine-learning foundation and focuses on engineering deep-learning systems at scale. Its outside-in, project-based approach begins with the **VisionPort** traffic-image inference scenario, then investigates the serving stack, model architectures, training practices, tensor operations, inference optimisation and GPU execution that make the system work.

The course connects model quality to deployment constraints: **accuracy, latency, throughput, GPU memory, power and compute cost**. Students work with PyTorch, model export and compilation workflows, profiling tools, multi-GPU training practices and foundational CUDA programming.

> [!NOTE]
> Course scope is deep-learning depth and GPU programming. Detailed LLM engineering belongs to NLPL; embedded AI belongs to EATM. VisionPort is the course project scenario; this repository contains learning artefacts and lab evidence and does not claim that a production inference platform is fully deployed.

## VisionPort system context

The canonical inference sequence in the handout is:

```mermaid
flowchart LR
 A["Traffic image / client"] --> B["API gateway · FastAPI"]
 B --> C["Validation and preprocessing"] --> D["Triton Inference Server"]
 D --> E["Optimised model · TensorRT"] --> F["GPU kernels"]
 F --> G["Postprocessing · boxes and labels"] --> H["HTTP response"]
```

| Lifecycle stage | Representative artefacts | Related work |
| :--- | :--- | :--- |
| **Data** | COCO images, category IDs, bounding boxes, splits | Exploration, audit and visualisation |
| **Architecture** | Model definition, configuration and tensor contracts | CNN, detector, Transformer and hybrid analysis |
| **Training** | Optimiser, scheduler, gradients, checkpoints and logs | Autograd, AMP, accumulation and DDP |
| **Evaluation** | Predictions, mAP, parity and validation reports | Baselines and architecture comparisons |
| **Optimisation** | ONNX graph, precision variants and TensorRT engine | PTQ, compilation and batching |
| **Serving** | Triton model configuration, request path and response | API-to-GPU tracing and bottleneck analysis |

## Course roadmap

<img src="assets/readme/dlac-skill-roadmap.svg" alt="Six outcome-aligned modules and their 48 skilling sessions" width="100%">

| Module | Outcome | Sessions | Engineering focus |
| :--- | :---: | :---: | :--- |
| **M1 · The Deep Learning System as a Whole** | [CO1](#co1) | 01–08 | System lifecycle, request path, dataset and GPU inference |
| **M2 · Inference Optimisation** | [CO2](#co2) | 09–16 | Quantisation, export, ONNX, TensorRT and batching |
| **M3 · Training Deep Networks** | [CO3](#co3) | 17–24 | Autograd, AMP, DDP and checkpoint recovery |
| **M4 · Deep Learning Architectures** | [CO4](#co4) | 25–32 | CNNs, detectors, Transformers and architecture selection |
| **M5 · Tensor Primitives and PyTorch** | [CO5](#co5) | 33–40 | Tensor layout, autograd safety and profiling |
| **M6 · GPU and Accelerated Computing** | [CO6](#co6) | 41–48 | CUDA execution, memory, kernels and Nsight |

## Technology landscape

| Area | Frameworks and tools | Topics |
| :--- | :--- | :--- |
| **Training and tensors** | PyTorch, TensorBoard | autograd, AdamW, Lion, AMP, GradScaler, DDP |
| **Export and serving** | ONNX, ONNX Runtime, TensorRT, Triton, vLLM preview | PTQ, QAT, FP16, INT8, engine profiles and batching |
| **Computer vision** | OpenCV, Ultralytics YOLO, COCO annotations | image decoding, letterbox, boxes, mAP and NMS |
| **GPU programming** | CUDA, cuBLAS, NVIDIA Nsight Compute | SIMT, warps, shared memory, GEMM and coalescing |
| **Profiling** | torch.profiler, TensorBoard, Nsight Compute | latency, throughput, memory, occupancy and kernel-launch cost |
| **Accelerators studied** | H100, A100, L40S, RTX 4090, TPU, AMD MI300, Cerebras, Groq, Tenstorrent | capability, workload fit and throughput-per-dollar |

## Core quantitative relations

| Concept | Relation | Engineering use |
| :--- | :--- | :--- |
| **Effective batch size** | `B_eff = B_micro × accumulation_steps × GPU_count` | Relate micro-batch, gradient accumulation and DDP world size. |
| **Scaled dot-product attention** | `softmax(QKᵀ / √dₖ) V` | Describe attention computation and head dimensions. |
| **Affine quantisation** | `q = clip(round(x / scale) + zero_point)` | Map floating-point values to an integer precision range. |
| **CUDA 1-D index** | `blockIdx.x × blockDim.x + threadIdx.x` | Map a data element to a CUDA thread. |
| **Throughput per cost** | `items_per_second / hourly_cost` | Compare hardware only with a consistent workload and measurement protocol. |

## Course outcomes

The Bloom's Taxonomy levels shown here follow the course handout: CO1 and CO4 are BTL 4 (Analyse); CO2, CO3, CO5 and CO6 are BTL 3 (Apply).

| Outcome | Expected capability | BTL |
| :---: | :--- | :---: |
| <a id="co1"></a>**CO1** | Analyse the layered deep-learning system—served model, optimisation pipeline, checkpoints, architecture, tensor primitives and GPU hardware—and trace an inference request from API to GPU kernel. | **4 · Analyse** |
| <a id="co2"></a>**CO2** | Apply PTQ, pruning, distillation, ONNX export, TensorRT compilation and batching to fit accuracy, latency and cost budgets. | **3 · Apply** |
| <a id="co3"></a>**CO3** | Apply autograd, modern optimisers, schedules, AMP, accumulation, DDP and checkpointing to train reliably across multiple GPUs. | **3 · Apply** |
| <a id="co4"></a>**CO4** | Analyse CNN, detection and Transformer architectures and select a suitable model for a task and compute budget. | **4 · Analyse** |
| <a id="co5"></a>**CO5** | Apply PyTorch tensor operations, broadcasting, contiguity, mutation semantics, autograd graph reasoning and profiling. | **3 · Apply** |
| <a id="co6"></a>**CO6** | Apply CUDA execution, GPU memory hierarchy, kernel design and occupancy reasoning to understand and influence GPU execution. | **3 · Apply** |

## 48 practical skilling sessions

The detailed session pages provide a lab objective, technical flow, practical procedure, evidence expectations, repository-state notes and a validation checklist.

[**Open the complete 48-session index →**](Skills/README.md)

| Skill | CO | Practical session | Repository evidence |
| :---: | :---: | :--- | :--- |
| [01](Skills/skill%2001/README.md) | CO1 | VisionPort Project Orientation and Deep Learning System Lifecycle Mapping | Portable CLI · Colab notebook · historical capture |
| [02](Skills/skill%2002/README.md) | CO1 | End-to-End VisionPort Architecture: FastAPI, Triton, TensorRT, Model and GPU | Documentation only · source missing |
| [03](Skills/skill%2003/README.md) | CO1 | Inference Request Trace: API Input, Preprocessing, Model Execution and Response | Simulated chart · no live-service benchmark |
| [04](Skills/skill%2004/README.md) | CO1 | Project Repository, Git Workflow and PyTorch–CUDA Development Environment Setup | Workspace-safe notebook · prior T4 capture is historical |
| [05](Skills/skill%2005/README.md) | CO1 | COCO Dataset Exploration: Indian Traffic Images, Categories and Bounding-Box Annotations | Safe ZIP handling · COCO/YOLO annotation validation |
| [06](Skills/skill%2006/README.md) | CO1 | Dataset Audit and Visualisation: Class Distribution, Image Quality and Annotation Validation | YOLO and native COCO dataset audit · tests added |
| [07](Skills/skill%2007/README.md) | CO1 | Model Artefact Lifecycle: Architecture, Trained Checkpoint, ONNX Graph and TensorRT Engine | Bounded classifier smoke test · ONNX parity assertion |
| [08](Skills/skill%2008/README.md) | CO1 | GPU Inference Execution Path and System-Level Bottleneck Identification | Corrected timing boundaries · synthetic CNN only |
| [09](Skills/skill%2009/README.md) | CO2 | Inference Baseline: Accuracy, mAP, Latency, Throughput and GPU Memory Measurement | Scaffold · implementation not present |
| [10](Skills/skill%2010/README.md) | CO2 | Prepare a YOLO-Style Detector for Export: Inference Wrapper and Tensor Contracts | Exporter mode corrected · re-run required |
| [11](Skills/skill%2011/README.md) | CO2 | PyTorch-to-ONNX Export Pipeline and ONNX Graph Validation | Batch-1 and batch-4 parity assertions · re-run required |
| [12](Skills/skill%2012/README.md) | CO2 | ONNX Runtime Inference and PyTorch–ONNX Prediction Parity Testing | One-to-one detection matching · fail-fast parity · re-run required |
| [13](Skills/skill%2013/README.md) | CO2 | TensorRT Engine Compilation: Builder Configuration and FP32/FP16 Precision | Real TensorRT execution only · SKIPPED without CUDA/TensorRT |
| [14](Skills/skill%2014/README.md) | CO2 | INT8 Post-Training Quantisation and Representative Calibration Dataset Preparation | Scaffold · implementation not present |
| [15](Skills/skill%2015/README.md) | CO2 | Batching Strategy: Throughput, Latency Percentiles and Dynamic-Batch Experiments | Scaffold · implementation not present |
| [16](Skills/skill%2016/README.md) | CO2 | TensorRT Engine Selection and Accuracy–Latency Trade-off Report | Scaffold · implementation not present |
| [17](Skills/skill%2017/README.md) | CO3 | PyTorch Detection Training Pipeline: Dataset, DataLoader, Model and Loss Integration | Scaffold · implementation not present |
| [18](Skills/skill%2018/README.md) | CO3 | Autograd-Based Training Loop and Optimiser Implementation | Scaffold · implementation not present |
| [19](Skills/skill%2019/README.md) | CO3 | Warmup and Cosine Learning-Rate Scheduling for Detector Training | Scaffold · implementation not present |
| [20](Skills/skill%2020/README.md) | CO3 | Single-GPU Training Smoke Test and Validation Pipeline with mAP@0.5 | Scaffold · implementation not present |
| [21](Skills/skill%2021/README.md) | CO3 | Automatic Mixed Precision (AMP) Training and Numerical-Stability Checks | Scaffold · implementation not present |
| [22](Skills/skill%2022/README.md) | CO3 | Gradient Accumulation, Effective Batch Size and Gradient Clipping | Scaffold · implementation not present |
| [23](Skills/skill%2023/README.md) | CO3 | Two-GPU Distributed Data Parallel Training with DistributedSampler | Scaffold · implementation not present |
| [24](Skills/skill%2024/README.md) | CO3 | Full Checkpointing, Training Resumption, TensorBoard Logging and DDP Performance Evidence | Scaffold · implementation not present |
| [25](Skills/skill%2025/README.md) | CO4 | CNN Foundations for Vision: Convolution, Feature Maps and Receptive Fields | Scaffold · implementation not present |
| [26](Skills/skill%2026/README.md) | CO4 | ResNet Residual Connections and EfficientNet Scaling for Visual Feature Extraction | Scaffold · implementation not present |
| [27](Skills/skill%2027/README.md) | CO4 | YOLO-Style Backbone and Multi-Scale Feature Extraction for Traffic Objects | Scaffold · implementation not present |
| [28](Skills/skill%2028/README.md) | CO4 | Detector Neck, Feature Fusion and Detection-Head Analysis | Scaffold · implementation not present |
| [29](Skills/skill%2029/README.md) | CO4 | Transformer Block: Query, Key, Value and Scaled Dot-Product Attention | Scaffold · implementation not present |
| [30](Skills/skill%2030/README.md) | CO4 | Multi-Head Attention, Residual Connections and Layer-Normalisation Placement | Scaffold · implementation not present |
| [31](Skills/skill%2031/README.md) | CO4 | Vision Transformer and Modern Hybrid Architectures: ViT, ConvNeXt and Swin Overview | Scaffold · implementation not present |
| [32](Skills/skill%2032/README.md) | CO4 | Architecture Comparison and Selection Based on Detection Task and GPU Compute Budget | Scaffold · implementation not present |
| [33](Skills/skill%2033/README.md) | CO5 | PyTorch Tensor Creation, Shape, Data Type and CPU/CUDA Device Operations | Scaffold · implementation not present |
| [34](Skills/skill%2034/README.md) | CO5 | Tensor Indexing, Slicing, Masking and Broadcasting for Detection Data | Scaffold · implementation not present |
| [35](Skills/skill%2035/README.md) | CO5 | Tensor Strides, Contiguity, View and Reshape Operations | Scaffold · implementation not present |
| [36](Skills/skill%2036/README.md) | CO5 | In-Place versus Functional Tensor Operations and Autograd-Safe Coding | Scaffold · implementation not present |
| [37](Skills/skill%2037/README.md) | CO5 | Vectorised Tensor Operations for Image Preprocessing and Detection Postprocessing | Scaffold · implementation not present |
| [38](Skills/skill%2038/README.md) | CO5 | Autograd Graph Inspection, Gradient Tracking and Activation-Memory Awareness | Scaffold · implementation not present |
| [39](Skills/skill%2039/README.md) | CO5 | torch.profiler Trace Capture and TensorBoard Operator-Level Performance Analysis | Scaffold · implementation not present |
| [40](Skills/skill%2040/README.md) | CO5 | Tensor-Code Optimisation, Correctness Validation and Before–After Profiling | Scaffold · implementation not present |
| [41](Skills/skill%2041/README.md) | CO6 | CUDA Programming Model: Host, Device, Threads, Warps, Blocks and Grids | Scaffold · implementation not present |
| [42](Skills/skill%2042/README.md) | CO6 | CUDA Thread-Index Arithmetic and Mapping Data-Parallel Operations to Threads | Scaffold · implementation not present |
| [43](Skills/skill%2043/README.md) | CO6 | GPU Memory Hierarchy: Registers, Shared Memory, Global Memory and L1/L2 Cache | Scaffold · implementation not present |
| [44](Skills/skill%2044/README.md) | CO6 | CUDA Memory Access, Coalescing, Warp Divergence and Kernel Execution Principles | Scaffold · implementation not present |
| [45](Skills/skill%2045/README.md) | CO6 | GPU Occupancy, Register Usage and Shared-Memory Resource Reasoning | Scaffold · implementation not present |
| [46](Skills/skill%2046/README.md) | CO6 | VisionPort CUDA Supporting Operation: Kernel Design for Letterbox or NMS Component | Scaffold · implementation not present |
| [47](Skills/skill%2047/README.md) | CO6 | CUDA Kernel Implementation, Correctness Testing and PyTorch Reference Comparison | Scaffold · implementation not present |
| [48](Skills/skill%2048/README.md) | CO6 | Nsight Compute Profiling and CUDA-versus-PyTorch Kernel Benchmark | Scaffold · implementation not present |

## 24-session classroom plan

| Lecture | CO | COI | Topic |
| :---: | :---: | :---: | :--- |
| 01 | CO1 | COI-2 | Layered deep-learning inference system: client, API gateway, Triton, TensorRT engine, GPU and response. |
| 02 | CO1 | COI-3 | Training versus inference; compute, memory and latency goals; data-to-deployment lifecycle. |
| 03 | CO1 | COI-3 | VisionPort codebase: data pipeline, training loop, architecture, evaluation harness, optimisation script and Triton configuration. |
| 04 | CO1 | COI-4 | End-to-end HTTP request tracing and GPU economics; throughput-per-dollar reasoning. |
| 05 | CO2 | COI-2 | Latency, throughput, memory and power; FP32/FP16/INT8/INT4 and per-tensor/per-channel quantisation. |
| 06 | CO2 | COI-3 | PTQ calibration, ranges and zero points; QAT, fake quantisation and straight-through estimator. |
| 07 | CO2 | COI-3 | Structured and unstructured pruning, hardware-exploitable sparsity and teacher–student distillation. |
| 08 | CO2 | COI-3 | PyTorch → ONNX → TensorRT, kernel fusion, Triton, ONNX Runtime, vLLM preview and batching. |
| 09 | CO3 | COI-2 | PyTorch autograd: dynamic graph, backward-pass mechanics and custom autograd functions. |
| 10 | CO3 | COI-3 | SGD with momentum, AdamW, Lion, warmup, cosine annealing and one-cycle learning-rate schedules. |
| 11 | CO3 | COI-3 | Mixed precision, loss scaling, gradient accumulation, effective batch size and gradient clipping. |
| 12 | CO3 | COI-3 | Distributed Data Parallel, gradient all-reduce, DataParallel comparison and resumable checkpoints. |
| 13 | CO4 | COI-2 | CNN stride, padding, dilation and receptive field; ResNet skip connections and gradient flow. |
| 14 | CO4 | COI-3 | EfficientNet compound scaling; Faster R-CNN, YOLO and RetinaNet; speed–accuracy frontier. |
| 15 | CO4 | COI-2 | Transformer Q/K/V, scaled dot-product and multi-head attention; positional encodings. |
| 16 | CO4 | COI-4 | Residuals, pre/post norm, ViT patch embeddings, ConvNeXt, Swin and budget-based architecture choice. |
| 17 | CO5 | COI-2 | PyTorch tensors, CPU/CUDA placement, gradient tracking, broadcasting and shape errors. |
| 18 | CO5 | COI-3 | Contiguity, strides, view/reshape, transpose views, copies and in-place/functional operations. |
| 19 | CO5 | COI-3 | Autograd graph, activation memory, gradient checkpointing, autocast and GradScaler. |
| 20 | CO5 | COI-3 | torch.profiler and TensorBoard: CPU, GPU and kernel-launch bottlenecks. |
| 21 | CO6 | COI-2 | CPU versus GPU, SIMT, CUDA threads/warps/blocks/grids and vector-add indexing. |
| 22 | CO6 | COI-2 | GPU memory hierarchy, latency/bandwidth, naïve GEMM, tiled GEMM and cuBLAS. |
| 23 | CO6 | COI-3 | Occupancy, warp divergence, coalesced access, Nsight Compute and bottleneck classification. |
| 24 | CO6 | COI-3 | TPU, AMD MI300, Cerebras, Groq and Tenstorrent; workload fit and course synthesis. |

## Assessment

| Evaluation category | Component | Weightage | Max marks | Duration |
| :--- | :--- | :---: | :---: | :---: |
| **In-semester formative · 36%** | AI-enabled adaptive learning engagement | 12% | 150 | 120 min |
| | MOOCs progress review | 8% | 150 | 120 min |
| | Global challenges – participation | 8% | 150 | 120 min |
| | Project continuous evaluation | 8% | 150 | 120 min |
| **In-semester summative · 24%** | In-term skill-based examination | 12% | 60 | 120 min |
| | Mid-term examination (descriptive) | 12% | 45 | 90 min |
| **End-semester summative · 40%** | End-semester examination | 24% | 90 | 180 min |
| | Term-end project defence and demonstration | 16% | 60 | 180 min |

## Learning resources

### Prescribed textbooks

1. **Ian Goodfellow, Yoshua Bengio and Aaron Courville.** *Deep Learning*. MIT Press, 2016.
2. **Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola.** *Dive into Deep Learning*. Cambridge University Press, 2023.
3. **David B. Kirk and Wen-mei W. Hwu.** *Programming Massively Parallel Processors: A Hands-on Approach*, 4th edition. Morgan Kaufmann, 2022.
4. **Gaurav Menghani.** *Efficient Deep Learning: Fast and Accurate Inference*. Manning, 2024.

### Reference books

1. **Jason Sanders and Edward Kandrot.** *CUDA by Example: An Introduction to General-Purpose GPU Programming*. Addison-Wesley, 2010.
2. **Eli Stevens, Luca Antiga and Thomas Viehmann.** *Deep Learning with PyTorch*. Manning, 2020.
3. **Richard Szeliski.** *Computer Vision: Algorithms and Applications*, 2nd edition. Springer, 2022.

### MOOCs

| Programme | Provider |
| :--- | :--- |
| [Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning) | Coursera |
| [AI Engineer Professional Certificate](https://www.coursera.org/professional-certificates/ai-engineer) | Coursera |
| [GPU Programming Specialization](https://www.coursera.org/specializations/gpu-programming) | Coursera |
| [Practical Deep Learning for Coders](https://course.fast.ai/) | fast.ai |
| [PyTorch courses and tutorials](https://www.udemy.com/topic/pytorch/) | Udemy |

### Global certifications listed in the handout

- **NVIDIA Deep Learning Institute:** Advanced Deep Learning.
- **NVIDIA Deep Learning Institute:** Building RAG Agents with LLMs.

## Repository structure

```text
.
├── .github/workflows/tests.yml
├── .gitignore
├── README.md
├── requirements.txt
├── assets/readme/
│   ├── dlac-hero.svg
│   └── dlac-skill-roadmap.svg
├── Skills/
│   ├── README.md
│   ├── skill 01/ ... skill 48/
│   └── README.md in every skill directory
└── tests/
    ├── test_benchmark.py
    ├── test_dlac.py
    ├── test_documentation_consistency.py
    ├── test_notebook_safety.py
    ├── test_repository_structure.py
    └── test_safe_archive.py
```

### Local validation

Use Python 3.12 or newer for the lightweight repository tests:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

For the Skill 01 standalone detector, install its optional runtime dependencies and pass an image path:

```bash
python -m pip install ultralytics opencv-python-headless
python "Skills/skill 01/visionport_object_detection.py" path/to/traffic.jpg --output outputs/detection.jpg
```

The notebook labs have additional dependencies and runtime requirements. PyTorch/CUDA and TensorRT must be installed for the target machine using compatible builds. GitHub Actions runs the CPU-only test suite; it does not validate CUDA or TensorRT execution.

## Academic policies

- **Attendance:** 85% is the stated minimum. The handout allows consideration for condonation in the 75%–85% range when the required medical certificates and supporting records are submitted.
- **Detention:** Attendance and in-semester examination requirements must be met to be eligible for the semester-end examination.
- **Academic integrity:** The handout specifies a zero-tolerance plagiarism policy with escalating consequences for repeated violations. Group submissions remain accountable unless responsibility is clearly established.
- **Course communication:** Official course notices are shared through institutional email.

## Documentation references

The visual hierarchy and navigation draw on [GitHub's README blueprint resources](https://github.com/github/awesome-copilot), [Best-README-Template](https://github.com/othneildrew/Best-README-Template), [Awesome README Templates](https://github.com/GabrielBaiano/awesome-readme), and the [Diátaxis documentation framework](https://diataxis.fr/). The technical diagrams use Mermaid so they remain editable in Markdown.

---

<div align="center">

**Deep Learning with Accelerated Computing · 25CS3112E**

[Course repository](https://github.com/tejaswin-amara/KLH_CSIT_2026-27_DLAC_S10) · [48 skilling sessions](Skills/README.md) · [Back to top](#deep-learning-with-accelerated-computing)

</div>
