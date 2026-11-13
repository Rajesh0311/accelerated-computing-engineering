# Accelerated Computing Engineer — Progress Dashboard

**Programme:** Accelerated Compute Platform & AI Infrastructure Efficiency Engineer
**Initial preparatory study (historical):** 18 August 2026
**Foundation Sprint 0 (replanned):** 7 October–30 November 2026  
**Formal ACE core start:** 1 December 2026  
**Target completion:** 31 October 2027
**Target study intensity:** 15 core + 4–5 platform hours/week
**Primary evidence repository:** accelerated-computing-engineering
**Current status:** ACTIVE

---

# North Star

## Target Professional Identity

**Accelerated Computing & AI Infrastructure Efficiency Engineer**

Able to reason across:

**ALGORITHM → MODEL → COMPILER → KERNEL → ACCELERATOR → MEMORY → INTERCONNECT → CLUSTER → ENERGY → COST**

---

# Overall Progress

| Metric | Current | Target |
|---|---:|---:|
| Programme completion | NOT RECONCILED | All required evidence |
| Core study hours recorded | 0 (legacy counter; not reconciled) | 665 planned |
| Platform study hours recorded | NOT RECORDED | 200 planned |
| Foundation admission | NOT ASSESSED | Evidence-based readiness |
| Evidence gates passed | 1 | 16 |
| Major phases completed | 0 | 13 |
| Capstone status | NOT STARTED | PASSED |
| Target completion | — | 31 October 2027 |

---

# Current Focus

The 13 November 2026 curriculum revision integrates the Huang–Buck engineering flow and supersedes older course ordering and allocations. The [sequence review](ACE_SEQUENCE_REVIEW.md) records selection decisions, prerequisite checks, project scope and source verification. The planned core runs **1 December 2026–31 October 2027**, subject to foundation admission and actual evidence. The obsolete July 2027 date in the supplied blueprint is not adopted.

The confirmed capacity is **15 core + 4–5 platform hours/week**. [Schedule data](ACE_SCHEDULE.json) assigns **665 core + 200 platform hours** across the calendar, including labs, interpretation and short weekly evidence packaging. Full-course and credential completion is not implied by selected study hours. If prerequisites, hardware access or required work exceed capacity, revise the forecast rather than compress the work.

Historical phase/gate IDs remain stable. Execution is P1 → P2/P3 → P4 → P5 → P9 → P6 → P7 → P8 → P10 → P11 → P12, with P3 CPU performance before parallel work, selected numerics, an early P11 PyTorch bridge, CP1–CP8 and P13 economics interleaved. Foundation readiness is assessed separately from the existing Gate 1 PASS.

**Current priority:** foundation readiness before formal core admission. The unfinished technical sprint remains P1 Computer Architecture; Gate 1 remains PASSED. No new completion is claimed by this review. The legacy hours/percentage fields are not a reliable completion estimate and must be reconciled against actual records rather than inferred from a date.

Use [the readiness assessment](ACE_FOUNDATION_READINESS.md) for the 30 November decision. Detailed daily operations remain in the private record referenced by TODAY.md.

---

# Master Execution Board

| ID | Selected work package | Planned hours | Recorded hours | Target window | Gate mapping | Status |
|---|---|---:|---|---|---|---|
| C01 | Princeton Computer Architecture; MIT 6.004 gap reference | 40 | NOT RECONCILED | Dec 2026 | G1 | ACTIVE |
| C02 | CS205A selected numerical foundations | 25 | NOT RECONCILED | Dec 2026–Jan 2027 | G3, G4, G5, G9, G11, G12 | QUEUED |
| C03 | MIT 6.172 selected CPU performance engineering | 20 | NOT RECONCILED | Jan 2027 | G1, G3, G5 | QUEUED |
| C04 | Stanford CS149 selected parallel computing | 45 | NOT RECONCILED | Jan–Feb 2027 | G2 | QUEUED |
| C05 | CU Boulder HPC foundations — selected | 20 | NOT RECONCILED | Feb 2027 | G3 | QUEUED |
| C06 | CU Boulder MPI — selected | 10 | NOT RECONCILED | Feb 2027 | G3 | QUEUED |
| C07 | NVIDIA CUDA primer | 3 | NOT RECONCILED | Feb 2027 | G4 | QUEUED |
| C08 | NVIDIA Modern CUDA C++ | 15 | NOT RECONCILED | Mar 2027 | G4 | QUEUED |
| C09 | CUDA Programming Guide + ACE kernels | 35 | NOT RECONCILED | Mar 2027 | G4 | QUEUED |
| C10 | Nsight Systems | 10 | NOT RECONCILED | Mar 2027 | G5 | QUEUED |
| C11 | Nsight Compute | 15 | NOT RECONCILED | Apr 2027 | G5 | QUEUED |
| C12 | CUDA memory optimization lab | 15 | NOT RECONCILED | Apr 2027 | G5 | QUEUED |
| C13 | Streams, async execution and CUDA Graphs | 15 | NOT RECONCILED | Apr 2027 | G5 | QUEUED |
| C14 | PyTorch and deep-learning systems bridge | 20 | NOT RECONCILED | Mar–Apr 2027 | G11 | QUEUED |
| C15 | LLVM + selected Cornell CS6120 compiler/runtime prototype | 40 | NOT RECONCILED | May 2027 | G9 | QUEUED |
| C16 | Triton kernel programming | 25 | NOT RECONCILED | May 2027 | G9 | QUEUED |
| C17 | PyTorch compiler / torch.compile | 20 | NOT RECONCILED | Jun 2027 | G9 | QUEUED |
| C18 | PyTorch custom CUDA extension | 12 | NOT RECONCILED | Jun 2027 | G5, G9 | QUEUED |
| C19 | Berkeley CS267 — selected advanced HPC | 30 | NOT RECONCILED | Jun 2027 | G6 | QUEUED |
| C20 | AMD AI Academy — selected ecosystem orientation | 5 | NOT RECONCILED | Jul 2027 | G7 | QUEUED |
| C21 | HIP / ROCm programming | 15 | NOT RECONCILED | Jul 2027 | G7 | QUEUED |
| C22 | CUDA-to-HIP comparison and ROCm profiling | 15 | NOT RECONCILED | Jul 2027 | G7 | QUEUED |
| C23 | JAX fundamentals and TPU architecture | 15 | NOT RECONCILED | Jul 2027 | G8 | QUEUED |
| C24 | JAX on TPU / sharding and scaling | 15 | NOT RECONCILED | Jul 2027 | G8 | QUEUED |
| C25 | NCCL + distributed PyTorch systems | 30 | NOT RECONCILED | Aug 2027 | G10 | QUEUED |
| C26 | CS336 — selected language-model systems | 60 | NOT RECONCILED | Aug–Sep 2027 | G11 | QUEUED |
| C27 | Full Stack Deep Learning — selected integration | 20 | NOT RECONCILED | Sep 2027 | G11, G15 | QUEUED |
| C28 | Hardware–software co-design and platform economics case | 15 | NOT RECONCILED | Sep 2027 | G12, G16 | QUEUED |
| C29 | Heterogeneous AI Compute Platform Capstone | 60 | NOT RECONCILED | Oct 2027 | G12, G13, G14, G15, G16 | QUEUED |

The Atlas supplies detailed prerequisites and scope. No course or gate was marked complete by this revision.

## Platform execution board

| ID | Module | Hours | Target window | Required scope | Gates | Status |
|---|---|---:|---|---|---|---|
| CP1 | Linux Systems Engineering | 25 | Dec 2026–Jan 2027 | Processes, memory, build/runtime/driver diagnosis and fault recovery | G13 | QUEUED |
| CP2 | Networking for Accelerated Compute | 25 | Jan–Mar 2027 | TCP/IP, DNS/TLS/MTU, latency/bandwidth and PCIe/NIC/NUMA topology | G6, G10, G13 | QUEUED |
| CP3 | Containers + NVIDIA GPU Runtime | 15 | Mar–Apr 2027 | Reproducible container, compatibility manifest and induced runtime fault | G13 | QUEUED |
| CP4 | Kubernetes + GPU Scheduling | 40 | Apr–Jul 2027 | Cluster basics then actual GPU scheduling, admission, queues and resource reconciliation | G14 | QUEUED |
| CP5 | Observability + SRE for Compute | 25 | Jun–Sep 2027 | Metrics/trace joins, service objectives, induced incident and recovery | G15 | QUEUED |
| CP6 | Inference Serving Engineering | 30 | Aug–Oct 2027 | Small verified model, batching/KV cache, load tests, request conservation and SLOs | G15 | QUEUED |
| CP7 | Infrastructure Automation + Security | 20 | Apr–Oct 2027 | Container security first; IaC, RBAC/delegation and deployment after platform prerequisites | G13, G14, G15, G16 | QUEUED |
| CP8 | Compute Capacity Engineering + FinOps | 20 | Dec 2026–Oct 2027 | Progressive cost ledger, FOCUS data, placement, forecast, unit value and sensitivity | G16 | QUEUED |

## Credential continuation board

| ID | Credential continuation | Planning hours | Target window | Status |
|---|---|---|---|---|
| FV1 | FinOps Certified Engineer / Practitioner | 20–30 | Nov–Dec 2027 | QUEUED |
| FV2 | FinOps Certified FOCUS Analyst | 10–15 | Jan 2028 | QUEUED |
| FV3 | FinOps Certified: AI Value | 10–15 | Feb 2028 | QUEUED |
| FV4 | FinOps Certified: Technology Value | 20–30 | Mar–Apr 2028 | QUEUED |
| FV5 | FinOps Certified Professional | Variable | May 2028 onward | ELIGIBILITY-GATED |

---

# Phase Progress

## Phase 1 — Computer Architecture

**Status:** ACTIVE
**Planned hours:** 40
**Completed hours:** NOT RECONCILED
**Progress:** NOT RECONCILED

### Required competence
- [ ] Explain CPU execution pipelines
- [ ] Explain memory hierarchy
- [ ] Explain caches and locality
- [ ] Explain latency vs throughput
- [ ] Understand branch prediction
- [ ] Understand SIMD
- [ ] Understand multicore fundamentals
- [x] Build cache/memory benchmark (Gate 1 evidence)
- [x] Interpret benchmark results (Gate 1 evidence)

### Evidence Gate 1
**CPU/cache/memory performance experiment**

Status: **PASSED**

---

## Phase 2 — Parallel Computing

**Status:** QUEUED
**Planned hours:** 45
**Completed hours:** NOT RECONCILED

### Evidence Gate 2
**Parallel workload with scaling analysis**

Status: **NOT PASSED**

---

## Phase 3 — High-Performance Computing

**Status:** QUEUED
**Planned hours:** 50
**Completed hours:** NOT RECONCILED

### Evidence Gate 3
**OpenMP + MPI implementation and scaling evidence**

Status: **NOT PASSED**

---

## Phase 4 — CUDA Core

**Status:** QUEUED
**Planned hours:** 53
**Completed hours:** NOT RECONCILED

### Evidence Gate 4
**Correct nontrivial CUDA kernel implementation**

Status: **NOT PASSED**

---

## Phase 5 — GPU Performance Engineering

**Status:** QUEUED
**Planned hours:** 67
**Completed hours:** NOT RECONCILED

### Evidence Gate 5
Complete:

**PROFILE → HYPOTHESIS → OPTIMIZE → RE-PROFILE → QUANTIFY**

Status: **NOT PASSED**

---

## Phase 6 — Advanced HPC

**Status:** QUEUED
**Planned hours:** 30
**Completed hours:** NOT RECONCILED

### Evidence Gate 6
**Compute/communication/scalability analysis**

Status: **NOT PASSED**

---

## Phase 7 — AMD ROCm / HIP

**Status:** QUEUED
**Planned hours:** 35
**Completed hours:** NOT RECONCILED

### Evidence Gate 7
**CUDA workload ported to HIP and benchmarked on AMD**

Status: **NOT PASSED**

---

## Phase 8 — TPU / JAX

**Status:** QUEUED
**Planned hours:** 30
**Completed hours:** NOT RECONCILED

### Evidence Gate 8
**Real workload executed and sharded on TPU**

Status: **NOT PASSED**

---

## Phase 9 — Compiler Systems

**Status:** QUEUED
**Planned hours:** 85
**Completed hours:** NOT RECONCILED

### Evidence Gate 9
**Triton kernel benchmarked against CUDA/PyTorch equivalent**

Status: **NOT PASSED**

---

## Phase 10 — Distributed Accelerators

**Status:** QUEUED
**Planned hours:** 30
**Completed hours:** NOT RECONCILED

### Evidence Gate 10
**Multi-GPU/NCCL scaling experiment**

Status: **NOT PASSED**

---

## Phase 11 — AI Workload Internals

**Status:** QUEUED
**Planned hours:** 100
**Completed hours:** NOT RECONCILED

### Evidence Gate 11
**Transformer workload profiled from model behaviour down to accelerator behaviour**

Status: **NOT PASSED**

---

## Phase 12 — Cross-Accelerator Capstone

**Status:** QUEUED
**Planned hours:** 60
**Completed hours:** NOT RECONCILED

### Evidence Gate 12

Compare a representative workload across as many of the following as practical:

- CPU baseline
- NVIDIA CUDA
- AMD HIP / ROCm
- Triton
- PyTorch compiler-generated execution
- TPU / JAX

Measure:

- runtime
- throughput
- latency
- memory use
- accelerator utilisation
- scaling
- developer effort
- portability
- power/energy where measurable
- estimated compute cost

Status: **NOT PASSED**

---

## Phase 13 — AI Infrastructure Economics & FinOps Professional Path

**Status:** QUEUED / ELIGIBILITY-GATED  
**Core ACE bridge:** CP8 — Compute Capacity Engineering + FinOps

### Evidence target
Demonstrate the ability to translate compute behaviour into normalized cost, unit economics, forecasting, allocation and technology-value decisions.

### Formal credential sequence
- [ ] FinOps Certified Engineer or active Practitioner
- [ ] FinOps Certified FOCUS Analyst
- [ ] FinOps Certified: AI Value
- [ ] FinOps Certified: Technology Value
- [ ] Professional Contribution completed
- [ ] FinOps Certified Professional

The Professional credential may close in 2028 if formal eligibility/contribution timing requires it; this does not reduce the October 2027 ACE technical evidence standard.

---

# Legacy Competency Scoreboard — not a current assessment

The original weights/zero entries below are retained as a historical planning model, not a current capability score. The competency matrix and actual gate evidence govern reassessment; no weighted percentage is inferred from the revised schedule.

| Competency | Weight | Current |
|---|---:|---:|
| Computer Architecture | 10% | 0% |
| Parallel Algorithms & HPC | 15% | 0% |
| CUDA Programming | 15% | 0% |
| GPU Profiling & Optimization | 15% | 0% |
| NVIDIA Ecosystem | 10% | 0% |
| AMD ROCm / HIP | 8% | 0% |
| TPU / JAX | 7% | 0% |
| Compiler Systems | 10% | 0% |
| ML Systems | 5% | 0% |
| Cross-Platform Capstone | 5% | 0% |
| **Overall** | **100%** | **0%** |

---

# Monthly Milestones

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

Foundation readiness: 30 November 2026. Core admission is planned for 1 December; final evidence review for 31 October 2027. These are targets, not recorded passes.

---

# Completion Standard

The programme is not complete because all courses show DONE.

The programme is complete when:

- [ ] All 16 evidence gates pass
- [ ] Core labs are committed
- [ ] Benchmark evidence exists
- [ ] Profiling evidence exists
- [ ] CUDA competence demonstrated
- [ ] AMD portability demonstrated
- [ ] TPU/JAX competence demonstrated
- [ ] Compiler/Triton competence demonstrated
- [ ] Distributed accelerator understanding demonstrated
- [ ] Transformer workload performance analyzed
- [ ] Cross-accelerator capstone completed
- [ ] Final technical synthesis completed
- [ ] CP8 AI infrastructure economics evidence completed
- [ ] FOCUS / AI Value / Technology Value pathway initiated or completed according to eligibility

---

# Final Goal

**Target date:** 31 October 2027

At completion I should be able to take an unfamiliar computational workload and:

1. Understand its algorithmic characteristics.
2. Identify relevant hardware constraints.
3. Select an appropriate accelerator architecture.
4. Profile actual execution.
5. Diagnose bottlenecks.
6. Implement or recommend optimizations.
7. Evaluate portability across accelerator stacks.
8. Reason about distributed scaling.
9. Quantify performance improvements.
10. Translate performance into infrastructure and economic impact.

That is the operational definition of an:

# Accelerated Computing & AI Infrastructure Efficiency Engineer

## Hardware evolution coverage tracker — planned, not achieved

Details, substitutions and acceptance criteria: [hardware evolution coverage](ACE_HARDWARE_EVOLUTION.md). These rows track coverage inside existing packages; they do not add hours or evidence gates.

| ID | Skill | Embedded package/month hours | Status | Evidence |
|---|---|---|---|---|
| H01 | Specialized accelerator selection | C23 2027-07: 2 h; C28 2027-09: 3 h | PLANNED; NOT ASSESSED | NOT RECORDED |
| H02 | Low-bit inference and quality/performance | C26 2027-09: 6 h; CP6 2027-09: 3 h | PLANNED; NOT ASSESSED | NOT RECORDED |
| H03 | Chiplets, HBM, packaging and interconnect | C28 2027-09: 3 h | PLANNED; NOT ASSESSED | NOT RECORDED |
| H04 | Modular/edge inference placement | CP5 2027-09: 2 h; CP8 2027-09: 2 h | PLANNED; NOT ASSESSED | NOT RECORDED |
| H05 | Power, cooling and facility-constrained capacity | C28 2027-09: 4 h | PLANNED; NOT ASSESSED | NOT RECORDED |
| H06 | Semiconductor supply-chain and manufacturing literacy | C28 2027-09: 3 h | PLANNED; NOT ASSESSED | NOT RECORDED |
| H07 | Emerging architectures: photonic, analog, neuromorphic, quantum | C28 2027-09: 2 h | PLANNED; NOT ASSESSED | NOT RECORDED |
| H08 | Claim adjudication and decision revision | C29 2027-10: 2 h | PLANNED; NOT ASSESSED | NOT RECORDED |

Continuation: March, June, September and December 2028; 2 hours per review inside the existing weekly allowance. All four reviews are PLANNED; NOT ASSESSED. Track source changes and WATCH/REUSE/scoped TEST decisions; no automatic competency upgrade. Defer continuation if core closure slips.
