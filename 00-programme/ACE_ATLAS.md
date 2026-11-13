# ACE Master Atlas

**Programme:** Accelerated Compute Platform & AI Infrastructure Efficiency Engineer  
**Foundation Sprint 0 (replanned):** 7 October–30 November 2026  
**Formal ACE core start:** 1 December 2026  
**Target completion:** 31 October 2027  
**Study intensity:** 15 core + 4–5 platform hours/week  
**Programme status:** ACTIVE  
**Current phase:** Foundation readiness; Phase 1 remains the unfinished technical sprint  
**Current course:** Princeton Computer Architecture  
**Evidence gates:** 16  

---

# North Star

**ALGORITHM → NUMERICAL METHOD → MODEL → COMPILER → KERNEL → ACCELERATOR → HOST → MEMORY → NETWORK → SCHEDULER → PLATFORM → TELEMETRY → CAPACITY → COST → BUSINESS OUTCOME**

The objective is not course completion.

The objective is demonstrable engineering competence across heterogeneous accelerated-computing systems and the platforms required to operate them reliably.

---

# Target Professional Identity

## Accelerated Compute Platform & AI Infrastructure Efficiency Engineer

The programme combines three intersecting engineering layers:

### Numerical and Algorithmic Computing

- Floating-point arithmetic
- Error analysis
- Conditioning and stability
- Linear algebra
- Numerical solvers
- Optimization
- Iterative methods
- Precision/performance trade-offs

### Accelerated Computing

- Computer architecture
- Parallel computing
- High-performance computing
- CUDA
- GPU performance engineering
- NVIDIA ecosystem
- AMD ROCm / HIP
- TPU / JAX
- Compiler systems
- Distributed accelerators
- ML systems
- Performance economics

### Compute Platform Engineering

- Linux systems
- Compute networking
- Containers
- GPU runtime infrastructure
- Kubernetes
- GPU scheduling
- Observability
- Site Reliability Engineering
- Inference serving
- Platform security
- Infrastructure automation
- Capacity engineering
- Compute FinOps

The professional moat is the ability to connect numerical correctness, low-level compute behaviour, platform reliability, capacity and economic outcomes.

---

# Status Key

| Status | Meaning |
|---|---|
| **ACTIVE** | Current focus |
| **QUEUED** | Required later |
| **SELECTIVE** | Complete only specified high-value material |
| **OPTIONAL** | Reference / gap-filler |
| **DONE** | Learning work completed |
| **GATE PASSED** | Competence demonstrated with evidence |

---

# ACE Core Course Atlas

The 13 November 2026 curriculum revision integrates the Huang–Buck engineering flow and supersedes older course ordering and allocations. The [sequence review](ACE_SEQUENCE_REVIEW.md) records selection decisions, prerequisite checks, project scope and source verification. The planned core runs **1 December 2026–31 October 2027**, subject to foundation admission and actual evidence. The obsolete July 2027 date in the supplied blueprint is not adopted.

The confirmed capacity is **15 core + 4–5 platform hours/week**. [Schedule data](ACE_SCHEDULE.json) assigns **665 core + 200 platform hours** across the calendar, including labs, interpretation and short weekly evidence packaging. Full-course and credential completion is not implied by selected study hours. If prerequisites, hardware access or required work exceed capacity, revise the forecast rather than compress the work.

Historical phase/gate IDs remain stable. Execution is P1 → P2/P3 → P4 → P5 → P9 → P6 → P7 → P8 → P10 → P11 → P12, with P3 CPU performance before parallel work, selected numerics, an early P11 PyTorch bridge, CP1–CP8 and P13 economics interleaved. Foundation readiness is assessed separately from the existing Gate 1 PASS.

All rows are bounded ACE selections. Hours include the assigned experiments and reports. A same-month prerequisite must be completed before its dependent row; allocation within a month is sequential where required. C02 numerical exercises may run alongside architecture after foundation admission. C14 begins with tensor/ML basics before later CUDA-extension work. "Foundation admission" applies to every core row even when only technical dependencies are listed.

| ID | Phase | Selected resource / work package | Hours | Target window | Prerequisites | Required output / scope | Status | Source |
|---|---:|---|---:|---|---|---|---|---|
| C01 | P1 | Princeton Computer Architecture; MIT 6.004 gap reference | 40 | Dec 2026 | Foundation admission | CPU mechanisms, ISA/assembly and memory; retain existing evidence and finish diagnostics | ACTIVE | https://www.coursera.org/learn/comparch |
| C02 | Numerics | CS205A selected numerical foundations | 25 | Dec 2026–Jan 2027 | Foundation admission | Floating point, conditioning, LU/QR/SVD and iterative reference; N1–N4 | QUEUED | https://www.youtube.com/playlist?list=PLQ3UicqQtfNvQ_VzflHYKhAqZiTxOkSwi |
| C03 | P3 | MIT 6.172 selected CPU performance engineering | 20 | Jan 2027 | C01 | C baseline, compiler/assembly, cache/layout and roofline; replaces duplicate optimization reading | QUEUED | https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/ |
| C04 | P2 | Stanford CS149 selected parallel computing | 45 | Jan–Feb 2027 | C01, C03 | Decomposition, SIMD, threads, task scheduling, synchronization and scaling | QUEUED | https://gfxcourses.stanford.edu/cs149/fall25/courseinfo |
| C05 | P3 | CU Boulder HPC foundations — selected | 20 | Feb 2027 | C04 | Performance models, OpenMP and computation/communication reasoning | QUEUED | https://www.coursera.org/specializations/high-performance-parallel-computing |
| C06 | P3 | CU Boulder MPI — selected | 10 | Feb 2027 | C05 | Collectives, nonblocking operations and a controlled MPI scaling experiment | QUEUED | https://www.coursera.org/learn/advanced-parallel-computing-mpi |
| C07 | P4 | NVIDIA CUDA primer | 3 | Feb 2027 | C04 | Threads, blocks, grids and a correctness-first host/device example | QUEUED | https://developer.nvidia.com/cuda |
| C08 | P4 | NVIDIA Modern CUDA C++ | 15 | Mar 2027 | C07 | C++ kernel implementation, memory ownership and launch/error handling | QUEUED | https://learn.nvidia.com/ |
| C09 | P4 | CUDA Programming Guide + ACE kernels | 35 | Mar 2027 | C08, C02 | Vector, reduction, scan, naive/tiled matmul; library baselines and numerical checks | QUEUED | https://docs.nvidia.com/cuda/cuda-programming-guide/ |
| C10 | P5 | Nsight Systems | 10 | Mar 2027 | C09 | Host/device timelines, transfer, launch overhead and instrumentation cost | QUEUED | https://docs.nvidia.com/nsight-systems/ |
| C11 | P5 | Nsight Compute | 15 | Apr 2027 | C10 | Counters, occupancy, stalls, bandwidth and a bounded mechanism explanation | QUEUED | https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html |
| C12 | P5 | CUDA memory optimization lab | 15 | Apr 2027 | C11 | One-factor tiling/coalescing changes with error, time and confound analysis | QUEUED | https://docs.nvidia.com/cuda/cuda-programming-guide/ |
| C13 | P5 | Streams, async execution and CUDA Graphs | 15 | Apr 2027 | C12 | Sequential/concurrent references, overlap and startup amortization | QUEUED | https://docs.nvidia.com/cuda/cuda-programming-guide/ |
| C14 | P11 | PyTorch and deep-learning systems bridge | 20 | Mar–Apr 2027 | C02, C08 | Tensors/layout, autograd, loss/optimizer, train/eval and a tested small model | QUEUED | https://docs.pytorch.org/tutorials/beginner/basics/intro.html |
| C15 | P9 | LLVM + selected Cornell CS6120 compiler/runtime prototype | 40 | May 2027 | C13, C14 | Representation, one safe transform, CPU code generation and explicit runtime dispatch | QUEUED | https://www.cs.cornell.edu/courses/cs6120/2023fa/self-guided/ |
| C16 | P9 | Triton kernel programming | 25 | May 2027 | C15, C09 | Reduction/softmax or matmul; inspect lowering and compare CUDA/library baseline | QUEUED | https://triton-lang.org/main/getting-started/tutorials/index.html |
| C17 | P9 | PyTorch compiler / torch.compile | 20 | Jun 2027 | C16, C14 | Graph capture/breaks, generated code, shapes, correctness and compile/runtime split | QUEUED | https://docs.pytorch.org/tutorials/intermediate/torch_compile_tutorial.html |
| C18 | P5 | PyTorch custom CUDA extension | 12 | Jun 2027 | C14, C13 | Native operator integration, correctness and actual dispatch-path evidence | QUEUED | https://docs.pytorch.org/tutorials/advanced/cpp_extension.html |
| C19 | P6 | Berkeley CS267 — selected advanced HPC | 30 | Jun 2027 | C06, C13 | Strong/weak scaling, sparse/solver workload and communication budget | QUEUED | https://sites.google.com/lbl.gov/cs267-spr2025 |
| C20 | P7 | AMD AI Academy — selected ecosystem orientation | 5 | Jul 2027 | C09, C13, C17 | ROCm/HIP architecture and supported execution-path map | QUEUED | https://developer.amd.com/ |
| C21 | P7 | HIP / ROCm programming | 15 | Jul 2027 | C20 | Port the existing reduction, tiled matmul and one additional workload | QUEUED | https://rocm.docs.amd.com/projects/HIP/en/latest/ |
| C22 | P7 | CUDA-to-HIP comparison and ROCm profiling | 15 | Jul 2027 | C21 | Actual AMD versus NVIDIA evidence; portability effort and unsupported paths | QUEUED | https://rocm.docs.amd.com/ |
| C23 | P8 | JAX fundamentals and TPU architecture | 15 | Jul 2027 | C17, C02 | Pure array semantics, transformations, lowering and device-specific behaviour; H01 workload/support matrix within architecture study | QUEUED | https://docs.jax.dev/en/latest/ |
| C24 | P8 | JAX on TPU / sharding and scaling | 15 | Jul 2027 | C23 | Actual TPU execution and sharding; distinguish compilation from service time | QUEUED | https://cloud.google.com/tpu/docs |
| C25 | P10 | NCCL + distributed PyTorch systems | 30 | Aug 2027 | C19, C14, CP2 | Collectives, topology, DDP/FSDP concepts and measured/scoped scaling | QUEUED | https://docs.nvidia.com/deeplearning/nccl/ |
| C26 | P11 | CS336 — selected language-model systems | 60 | Aug–Sep 2027 | C25, C14, C16 | Small transformer/training/profile; not all university assignments; H02 one supported low-bit quality/performance comparison within model profiling | QUEUED | https://cs336.stanford.edu/ |
| C27 | P11 | Full Stack Deep Learning — selected integration | 20 | Sep 2027 | C26 | Testing, deployment and monitoring of the same small model; reuse platform labs | QUEUED | https://fullstackdeeplearning.com/course/2022/ |
| C28 | P13 | Hardware–software co-design and platform economics case | 15 | Sep 2027 | C25, C22, C24 | HBM/chiplet/interconnect/power/cooling constraints and a decision-reversal analysis; H01/H03/H05/H06/H07 selection, chiplets, facilities, supply-chain and emerging-architecture triage | QUEUED | https://www.coursera.org/specializations/semiconductor-packaging |
| C29 | P12 | Heterogeneous AI Compute Platform Capstone | 60 | Oct 2027 | C27, C28 | Integrate A/B/C, reproduce, challenge the recommendation and review all gates; H08 claim ledger and hardware/deployment decision reversal | QUEUED | — |


**665 core hours.** MIT 6.004, GPU MODE, MLIR conceptual material and selected MIT distributed-systems readings replace reading inside existing rows, not extra hours. The detailed keep/replace/defer decisions for all old and proposed resource families are in the [sequence review](ACE_SEQUENCE_REVIEW.md). C03 replaces standalone CU Efficient Programming; CME295, CS329A and broad agent/MCP courses have no compulsory core allocation.

Projects A/B/C are one workload/evidence lineage: performance forensics → miniature compiler/runtime → integrated architecture/economics decision. Their scope and stop rules are in the review; they do not add hours to this table.

---

# CS205A Numerical Computing Foundations — Selected Scope

CS205A is not treated as a full robotics/vision/graphics course. It is used as a targeted numerical-computing foundation for accelerated computing.

## Deep Study

- Floating-point representation and IEEE-754 reasoning
- Forward error, backward error and relative error
- Conditioning, stability and accuracy
- Gaussian elimination and LU factorization
- Least squares and condition numbers
- QR factorization and orthogonality
- Eigenvalues/eigenvectors and spectral reasoning
- Singular Value Decomposition
- Unconstrained optimization
- Conjugate Gradient
- Preconditioning

## Fast Pass / Reference

- Nonlinear systems and Newton-style methods
- Numerical differentiation and integration
- ODE methods
- PDE foundations
- Finite-element overview

## ACE Numerical Evidence Labs

### N1 — Floating-Point Accumulation

Compare:

- naive summation
- pairwise summation
- Kahan compensated summation

Across practical precisions where available.

Measure runtime, absolute error and relative error.

Later repeat on GPU and connect the result to parallel reduction design.

### N2 — Conditioning

Generate increasingly ill-conditioned linear systems and measure residual, forward error and condition number.

Explain why a numerically small residual does not necessarily imply a numerically accurate solution.

### N3 — Direct vs Iterative Solver

Compare LU, Conjugate Gradient and preconditioned Conjugate Gradient where mathematically appropriate.

Measure convergence, runtime and numerical behaviour.

Later map the workload to CPU and accelerator implementations.

### N4 — Precision / Performance Trade-off

Where supported, compare representative matrix workloads across FP64, FP32, TF32, FP16 and BF16.

Measure speed, memory consumption and numerical error.

This lab becomes a bridge to Tensor Cores, mixed precision, quantization and scientific-computing accuracy.

---

# Compute Platform Engineering Overlay

The platform work is mandatory and interleaved; its **200 hours** are separate from the 665 core hours. Monthly allocations stay within the confirmed 4–5 hour/week allowance. CP8 starts as a simple cost ledger and reaches a full decision model only after actual workload/platform evidence exists.

| ID | Module | Hours | Target window | Required scope | Gates | Status |
|---|---|---:|---|---|---|---|
| CP1 | Linux Systems Engineering | 25 | Dec 2026–Jan 2027 | Processes, memory, build/runtime/driver diagnosis and fault recovery | G13 | QUEUED |
| CP2 | Networking for Accelerated Compute | 25 | Jan–Mar 2027 | TCP/IP, DNS/TLS/MTU, latency/bandwidth and PCIe/NIC/NUMA topology | G6, G10, G13 | QUEUED |
| CP3 | Containers + NVIDIA GPU Runtime | 15 | Mar–Apr 2027 | Reproducible container, compatibility manifest and induced runtime fault | G13 | QUEUED |
| CP4 | Kubernetes + GPU Scheduling | 40 | Apr–Jul 2027 | Cluster basics then actual GPU scheduling, admission, queues and resource reconciliation | G14 | QUEUED |
| CP5 | Observability + SRE for Compute | 25 | Jun–Sep 2027 | Metrics/trace joins, service objectives, induced incident and recovery; H04 simulated link interruption using existing incident fixture | G15 | QUEUED |
| CP6 | Inference Serving Engineering | 30 | Aug–Oct 2027 | Small verified model, batching/KV cache, load tests, request conservation and SLOs; H02 precision candidate reused in service/SLO comparison | G15 | QUEUED |
| CP7 | Infrastructure Automation + Security | 20 | Apr–Oct 2027 | Container security first; IaC, RBAC/delegation and deployment after platform prerequisites | G13, G14, G15, G16 | QUEUED |
| CP8 | Compute Capacity Engineering + FinOps | 20 | Dec 2026–Oct 2027 | Progressive cost ledger, FOCUS data, placement, forecast, unit value and sensitivity; H04 central/modular-site placement scenario within cost sensitivity | G16 | QUEUED |


CP1 precedes host fault claims; CP2/CP3 precede operational CP4 work. April CP4 is cluster basics after CP3, with GPU scheduling later. CP5 starts on the existing service/host before its complete SRE case. CP7 starts with container provenance and progresses to RBAC/delegation after cluster competence. CP6 starts after the PyTorch bridge and supported runtime path, then integrates the CS336/FSDL workload. Gate 0 remains mandatory for each actual toolchain/backend. Simulation does not pass a real GPU-cluster or accelerator gate.

## Credential continuation within the same programme

CP8 and C28/C29 produce the core FinOps evidence. Dedicated formal certification preparation is **outside the 865-hour core plan** and begins after core closure by default. This preserves the integrated professional pathway without hiding exam workload in platform hours.

| ID | Credential continuation | Planning hours | Target window | Status |
|---|---|---|---|---|
| FV1 | FinOps Certified Engineer / Practitioner | 20–30 | Nov–Dec 2027 | QUEUED |
| FV2 | FinOps Certified FOCUS Analyst | 10–15 | Jan 2028 | QUEUED |
| FV3 | FinOps Certified: AI Value | 10–15 | Feb 2028 | QUEUED |
| FV4 | FinOps Certified: Technology Value | 20–30 | Mar–Apr 2028 | QUEUED |
| FV5 | FinOps Certified Professional | Variable | May 2028 onward | ELIGIBILITY-GATED |


Dates are targets, subject to actual certification eligibility, contribution and capacity. See the formal pathway below and the [sequence review](ACE_SEQUENCE_REVIEW.md).

---

# Compute Platform Scope

## CP1 — Linux Systems Engineering

Required competence:

- processes and scheduling
- cgroups
- namespaces
- systemd
- `/proc`
- `/sys`
- kernel modules
- filesystems
- package/version management
- permissions
- logs
- memory and swap
- NUMA
- PCIe/device visibility
- driver troubleshooting

Core tools:

```text
ps
top
htop
systemctl
journalctl
dmesg
lsof
strace
lsmod
modprobe
mount
df
du
iostat
vmstat
free
numactl
ulimit
```

Evidence:

Diagnose failures involving driver state, runtime, CUDA libraries, memory, permissions, process contention, storage or device placement.

---

## CP2 — Networking for Accelerated Compute

Required competence:

- TCP/IP
- routing
- DNS
- TLS
- NAT
- MTU
- packet loss
- congestion
- latency vs throughput
- Ethernet
- RoCE concepts
- InfiniBand concepts
- RDMA concepts
- GPU/NIC/NUMA locality

Core tools:

```text
ip
ss
ping
traceroute
mtr
ethtool
tcpdump
iperf3
dig
nslookup
```

Accelerator relationship:

```text
GPU
 ↓
PCIe
 ↓
NIC
 ↓
NETWORK FABRIC
 ↓
NIC
 ↓
PCIe
 ↓
GPU
```

---

## CP3 — Containers + GPU Runtime

Required competence:

- Docker
- containerd
- OCI
- images and layers
- registries
- mounts
- device exposure
- NVIDIA Container Toolkit
- host/driver/container compatibility
- runtime classes
- reproducibility

Required experiment:

```text
LINUX HOST
    ↓
NVIDIA DRIVER
    ↓
DOCKER / CONTAINERD
    ↓
NVIDIA CONTAINER TOOLKIT
    ↓
PYTORCH CONTAINER
    ↓
CUDA WORKLOAD
```

Then deliberately introduce a compatibility or runtime fault and diagnose it.

---

## CP4 — Kubernetes + GPU Scheduling

Foundation:

- control plane
- kubelet
- Pods
- Deployments
- Services
- namespaces
- requests/limits
- QoS
- taints/tolerations
- affinity
- topology spread
- priority/preemption
- RBAC
- quotas
- CNI
- CSI
- admission policy

Accelerator layer:

- NVIDIA GPU Operator
- NVIDIA device plugin
- GPU Feature Discovery
- `nvidia.com/gpu`
- GPU node labels
- GPU health
- MIG
- MPS
- time slicing
- topology-aware placement
- Kueue

Target scenario:

```text
PRODUCTION INFERENCE
       ↓
reserved / priority capacity

TRAINING
       ↓
high-performance capacity

DEVELOPMENT
       ↓
shared / lower-priority capacity

EXCESS DEMAND
       ↓
policy-controlled queue
```

---

## CP5 — Compute Observability + SRE

Profiler question:

> Why is this kernel slow?

Platform question:

> Why is this compute service unhealthy?

Primary stack:

- Prometheus
- Grafana
- NVIDIA DCGM
- DCGM Exporter
- logs
- alerts
- SLIs
- SLOs
- incident response
- runbooks
- postmortems

Key metrics:

- GPU utilization
- GPU memory
- power
- temperature
- ECC/Xid
- job queue depth
- allocation
- failed jobs
- TTFT
- ITL
- p50/p95/p99 latency
- tokens/sec
- waiting requests
- KV-cache use

Evidence:

Detect → alert → diagnose → recover → document → prevent recurrence.

---

## CP6 — Inference Serving Engineering

Primary platform:

**vLLM**

Secondary:

- TensorRT
- TensorRT-LLM
- Triton Inference Server

Required concepts:

- continuous batching
- prefill vs decode
- KV cache
- PagedAttention concepts
- prefix caching
- speculative decoding
- quantization
- tensor parallelism
- model loading
- concurrency
- warm-up
- health checks
- autoscaling
- rollout strategies

Required metrics:

```text
TTFT
ITL
p50
p95
p99
requests/sec
tokens/sec
tokens/sec/GPU
VRAM
KV-cache use
GPU utilization
cost / million tokens
```

Where practical compare:

```text
BASELINE FRAMEWORK
        vs
vLLM
        vs
TensorRT / Triton
```

---

## CP7 — Infrastructure Automation + Security

Infrastructure:

- Terraform or OpenTofu
- Helm
- GitOps concepts
- CI/CD
- reproducible images
- configuration as code

Security:

- RBAC
- least privilege
- workload identity
- secrets
- network policy
- egress control
- signed images
- image scanning
- SBOM concepts
- audit trails
- tenant isolation

The objective is not generic DevOps mastery.

The objective is secure, repeatable accelerated-compute infrastructure.

---

## CP8 — Compute Capacity Engineering + FinOps

Required measures:

- GPU-hours
- effective GPU-hours
- utilization
- throughput/GPU
- cost/training run
- cost/request
- cost/million tokens
- performance/cost
- performance/watt where measurable

Capacity choices:

- local
- cloud
- on-demand
- reserved/committed
- spot/preemptible
- specialist accelerators

Placement model input:

```text
workload
model
accelerator-memory requirement
latency SLO
throughput target
data sensitivity
region
capacity availability
budget
```

Output:

```text
recommended accelerator
recommended platform
expected throughput
expected latency
expected cost
capacity risk
policy / sovereignty constraints
```

---

# FinOps Professional Integration Path

FinOps is not a separate programme. It is the financial-value and operating-model layer of the same ACE engineering chain.

## Integrated chain

**WORKLOAD → MODEL → COMPILER → KERNEL → ACCELERATOR → HOST → NETWORK → SCHEDULER → PLATFORM → TELEMETRY → CAPACITY → COST → UNIT ECONOMICS → TECHNOLOGY VALUE → CAPITAL DECISION**

## Formal pathway

1. **FinOps Certified Engineer** is the preferred entry credential for ACE because the FinOps Foundation explicitly recommends it for the engineering persona. A current **FinOps Certified Practitioner** also satisfies Professional enrollment eligibility.
2. **FinOps Certified FOCUS Analyst** — normalize and reason over cost/usage data across providers.
3. **FinOps Certified: AI Value** — connect AI infrastructure cost to useful business value.
4. **FinOps Certified: Technology Value** — requires its five module badges before the certification exam: FinOps Scopes, Public Cloud, Data Center, SaaS & Licensing, and Data Cloud Platforms.
5. **FinOps Certified Professional** — may be enrolled in once a current Practitioner or Engineer credential is held. Before the Professional exam, active FOCUS Analyst, AI Value and Technology Value credentials are mandatory, together with the required Professional Contribution.

## Coursera Plus role

Coursera Plus is used only for complementary preparation where suitable: cloud economics, cloud cost management, Kubernetes/cloud operations, accounting/finance refreshers, data analysis and related supporting skills. **Coursera Plus does not substitute for or award FinOps Foundation credentials.** Official FinOps certifications are completed through the FinOps Foundation.

## Required ACE-FinOps evidence

- GPU-hour and effective-GPU-hour model
- cost per request, token and training run
- accelerator utilization and idle-fragmentation cost
- reserved/committed/on-demand/spot comparison
- local vs cloud placement model
- FOCUS-normalized cost-and-usage dataset
- showback/chargeback model
- forecast and capacity plan
- AI value case linking technical optimization to business outcome
- technology-value recommendation with assumptions and sensitivity analysis

Dedicated credential study is planned from November 2027 onward (FV1–FV5 above). The [official FinOps eligibility FAQ](https://www.finops.org/training-certification/training-faqs/) was checked on 12 November 2026 and must be rechecked before enrollment. The Professional credential is **eligibility-gated**, so ACE does not force it artificially into the October 2027 core-completion date. The technical and economic competencies are built during ACE; the final Professional credential is completed as soon as official eligibility and contribution requirements are satisfied.

---

# Programme Timeline

The 13 November 2026 curriculum revision integrates the Huang–Buck engineering flow and supersedes older course ordering and allocations. The [sequence review](ACE_SEQUENCE_REVIEW.md) records selection decisions, prerequisite checks, project scope and source verification. The planned core runs **1 December 2026–31 October 2027**, subject to foundation admission and actual evidence. The obsolete July 2027 date in the supplied blueprint is not adopted.

The confirmed capacity is **15 core + 4–5 platform hours/week**. [Schedule data](ACE_SCHEDULE.json) assigns **665 core + 200 platform hours** across the calendar, including labs, interpretation and short weekly evidence packaging. Full-course and credential completion is not implied by selected study hours. If prerequisites, hardware access or required work exceed capacity, revise the forecast rather than compress the work.

Historical phase/gate IDs remain stable. Execution is P1 → P2/P3 → P4 → P5 → P9 → P6 → P7 → P8 → P10 → P11 → P12, with P3 CPU performance before parallel work, selected numerics, an early P11 PyTorch bridge, CP1–CP8 and P13 economics interleaved. Foundation readiness is assessed separately from the existing Gate 1 PASS.

Foundation remains planned through 30 November 2026. The [readiness assessment](ACE_FOUNDATION_READINESS.md) determines actual admission. Architecture study began 18 August and Gate 1 passed 16 September; neither date is moved.

| Month | Core hours | Platform hours | Core focus | Platform focus | Evidence milestone |
|---|---:|---:|---|---|---|
| 2026-12 | 55 | 14 | Architecture and numerical reference | Linux host baseline; start cost ledger | Finish remaining architecture diagnostics; retain G1 PASS |
| 2027-01 | 60 | 19 | CPU performance, selected numerics and CS149 entry | Linux diagnosis and networking | Serial baseline and initial parallel decomposition |
| 2027-02 | 48 | 13 | CS149 closure, HPC/OpenMP/MPI and CUDA primer | Networking and cost assumptions | G2/G3 review, then CUDA entry |
| 2027-03 | 65 | 16 | CUDA kernels, Systems trace and PyTorch entry | Networking and container baseline | G4 review; first end-to-end CPU/GPU comparison |
| 2027-04 | 60 | 19 | GPU performance, streams/graphs and PyTorch bridge | Container diagnosis; cluster basics and security | Project A case; initial G5 review |
| 2027-05 | 65 | 18 | Compiler/runtime prototype and Triton | Kubernetes and reproducible deployment | Project B source-to-IR-to-executable evidence |
| 2027-06 | 62 | 21 | torch.compile, custom extension and advanced HPC | Scheduling, initial observability and automation | G5/G6/G9 review; compare compiler/runtime overhead |
| 2027-07 | 65 | 21 | AMD/HIP and JAX/TPU portability | GPU platform, observability and access ledger | G7/G8/G14 review on supported real hardware |
| 2027-08 | 65 | 21 | NCCL/distributed systems and CS336 entry | Serving baseline, SRE and automation | G10 review; small-model workload contract |
| 2027-09 | 60 | 21 | CS336/FSDL and co-design/economics case | Serving/SRE, FOCUS and cost evidence | G11/G15 review; capstone specification and decision model |
| 2027-10 | 60 | 17 | Integrated capstone, reproduction and final review | Service reliability, authority and CP8 closure | G12/G13/G16 and all 16 gates reviewed; incomplete stays incomplete |
| **Total** | **665** | **200** | Selected ACE work | Integrated practice | Gates are evidence decisions, not calendar events |


The final review is targeted for 31 October 2027. Missing hardware, failed prerequisites or unresolved evidence stays visible and can move completion later. The weekly calendar follows these windows; it does not authorize an experiment.

---

# 16 Evidence Gates

| Gate | Capability | Required Evidence | Status |
|---:|---|---|---|
| **1** | Computer Architecture | Cache/locality/memory benchmark | **PASSED** |
| **2** | Parallel Computing | Parallel implementation + scaling | QUEUED |
| **3** | HPC | OpenMP/MPI experiments | QUEUED |
| **4** | CUDA | Correct nontrivial CUDA kernels | QUEUED |
| **5** | GPU Performance | Profile → diagnose → optimize → measure | QUEUED |
| **6** | Advanced HPC | Compute/communication scaling analysis | QUEUED |
| **7** | AMD | CUDA→HIP port and AMD profiling | QUEUED |
| **8** | TPU/JAX | TPU/JAX workload + sharding | QUEUED |
| **9** | Compilers | Triton vs CUDA/PyTorch benchmark | QUEUED |
| **10** | Distributed | NCCL/multi-GPU scaling analysis | QUEUED |
| **11** | ML Systems | Transformer workload profiler study | QUEUED |
| **12** | Cross-Accelerator | Comparative accelerator analysis | QUEUED |
| **13** | Compute Host | Bootstrap and diagnose Linux GPU host | QUEUED |
| **14** | GPU Platform | GPU-aware Kubernetes cluster + scheduling policy | QUEUED |
| **15** | Observability & Serving | Model service + telemetry + SLO + incident response | QUEUED |
| **16** | Platform Economics | Policy-aware placement + capacity/cost analysis | QUEUED |

### Numerical Competence Requirement

CS205A does not create a seventeenth gate. Numerical correctness is a cross-cutting requirement inside Gates 3, 4, 5, 9, 11 and 12. An optimization does not pass if it improves performance while producing unjustified numerical degradation.

---

# Target Competency Levels

| Domain | October 2027 Target |
|---|---:|
| Numerical Computing / Stability | **Level 3** |
| Computer Architecture | **Level 3** |
| Parallel Computing | **Level 3** |
| HPC | **Level 3** |
| CUDA Programming | **Level 3+** |
| GPU Performance Engineering | **Level 4** |
| NVIDIA Ecosystem | **Level 3** |
| AMD ROCm / HIP | **Level 2–3** |
| TPU / JAX | **Level 2–3** |
| Compiler Systems | **Level 3** |
| Distributed Accelerators | **Level 3** |
| ML Systems | **Level 3** |
| Linux Systems Engineering | **Level 3** |
| Compute Networking | **Level 3** |
| Containers / GPU Runtime | **Level 3** |
| GPU-aware Kubernetes | **Level 3** |
| Compute Observability / SRE | **Level 3** |
| Inference Serving | **Level 3** |
| Infrastructure Automation / Security | **Level 2–3** |
| Compute Capacity / FinOps | **Level 4** |
| FOCUS / Cost & Usage Data | **Level 3** |
| AI Value / Technology Value | **Level 3–4** |
| FinOps Engineering | **Level 3–4** |
| **Integrated Compute Platform Engineering** | **Level 4** |

---

# Technology Priority Rules

Do not attempt to master every adjacent technology.

## Scheduling

Primary: **Kueue**

Selective awareness:

- Volcano
- Slurm

## Distributed ML

Primary:

- PyTorch DDP
- PyTorch FSDP

Selective:

- DeepSpeed
- Megatron concepts

## Serving

Primary: **vLLM**

Secondary:

- TensorRT / TensorRT-LLM
- Triton Inference Server

## Observability

Primary:

- Prometheus
- Grafana
- NVIDIA DCGM

## Distributed Python

Understand: **Ray**

Do not make Ray an independent specialization.

## Languages

Primary:

- Python
- Bash
- C++
- CUDA C++

Add progressively: **Go**

Optional: **Rust**

---

# New Course Intake Rule

Any newly discovered course, certification, lecture series, vendor academy or social-media recommendation must pass this test:

1. Does it teach a capability not already covered?
2. Is it materially better than the currently selected source?
3. Does it create technical depth rather than prestige alone?
4. Can it generate engineering evidence?
5. Is the time cost justified?
6. Does it strengthen the October 2027 professional identity?

Possible decisions:

**ADD**  
**REPLACE**  
**SELECTIVE**  
**OPTIONAL**  
**DUPLICATE**  
**SKIP**

New resources do not automatically increase programme hours.

Where possible, stronger new material replaces weaker or duplicated material.

---

# Current Position

## ACTIVE

**Phase 1 — Computer Architecture**

### Princeton University — Computer Architecture

Planned effort: **~40 hours**

Current objective: **Computer Architecture → Level 3**

Current Evidence Gate: **Gate 1 — PASSED, with committed memory-locality evidence and synthesis (f97cdc8). The Computer Architecture course/sprint remains ACTIVE until its remaining exit criteria pass.**

Current priority: complete foundation admission before the revised December architecture work.

Immediate learning principle:

**LEARN → BUILD → MEASURE → EXPLAIN → IMPROVE → COMMIT**

CS205A begins as an interleaved numerical-computing support block after the current architecture sprint is underway; it does not displace Princeton.

---

# Final Capstone

## Heterogeneous AI Compute Platform Capstone

The capstone must demonstrate the complete stack:

```text
USER / WORKLOAD
       ↓
MATHEMATICAL / NUMERICAL FORMULATION
       ↓
ALGORITHM
       ↓
POLICY
       ↓
SCHEDULER
       ↓
CONTAINER / RUNTIME
       ↓
ACCELERATOR SELECTION
       ↓
MODEL / APPLICATION
       ↓
COMPILER
       ↓
KERNEL
       ↓
ACCELERATOR
       ↓
MEMORY
       ↓
INTERCONNECT / NETWORK
       ↓
TELEMETRY
       ↓
PERFORMANCE + NUMERICAL ACCURACY
       ↓
CAPACITY
       ↓
COST
       ↓
ENGINEERING DECISION
```

Where practical compare:

- CPU
- NVIDIA CUDA
- AMD ROCm/HIP
- Triton
- PyTorch compiler
- TPU/JAX

The platform component should include:

- containerized execution
- scheduling policy
- observability
- workload health
- numerical correctness
- latency/throughput
- capacity utilization
- infrastructure economics
- portability
- security/policy constraints

---

# October 2027 Final Engineering Test

By October 2027 I should be able to receive an unfamiliar accelerated-compute workload and independently:

1. Characterize the mathematical and numerical problem.
2. Characterize the algorithm.
3. Characterize the workload.
4. Identify processor and accelerator requirements.
5. Select appropriate compute hardware.
6. Establish a reproducible environment.
7. Containerize the workload.
8. Place and schedule it appropriately.
9. Establish a performance and numerical-accuracy baseline.
10. Profile actual execution.
11. Identify the dominant compute bottleneck.
12. Diagnose relevant host/runtime/network bottlenecks.
13. Identify numerical stability or conditioning risks.
14. Select an optimization strategy.
15. Implement or prototype the change.
16. Re-measure performance.
17. Validate correctness and acceptable numerical error.
18. Evaluate portability.
19. Evaluate distributed scaling.
20. Operate and monitor the workload.
21. Define relevant SLIs/SLOs.
22. Diagnose infrastructure failures.
23. Quantify capacity implications.
24. Quantify economic implications.
25. Explain security and governance constraints.
26. Recommend the correct deployment target.
27. Communicate the engineering decision clearly.

---

# Completion Standard

Courses provide knowledge.

Labs create practical familiarity.

Benchmarks create evidence.

Numerical analysis establishes whether a result can be trusted.

Evidence gates establish competence.

The capstone establishes the integrated professional identity.

The programme is complete only when the title:

## Accelerated Compute Platform & AI Infrastructure Efficiency Engineer

is defensible through reproducible engineering evidence.

## Hardware evolution coverage — 13 November 2026

The user-requested [hardware evolution coverage](ACE_HARDWARE_EVOLUTION.md) makes specialized silicon, low-bit inference, chiplets, modular/edge placement, power/cooling, manufacturing dependencies and emerging architectures explicit. H01–H08 use 32 identified hours inside existing C23/C26/C28/C29/CP5/CP6/CP8 allocations; total effort remains 665 core + 200 platform hours. C28's 15 hours are fully apportioned in that specification. These are selected investigations and introductory literacy where stated, not extra full courses or new hardware gates.

July: specialized-backend support mapping. September: one precision candidate, one deployment scenario and one architecture/economics memo with the emerging-technology card. October: claim/decision review. The 2028 continuation includes four 2-hour source/maturity reviews inside the established 5–7 hours/week; deeper work replaces part of the chosen specialization. The source note's predictions and vendor multipliers are not accepted facts.
