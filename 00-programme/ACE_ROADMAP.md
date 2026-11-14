# Accelerated Computing Engineer Roadmap

**Programme:** Accelerated Computing Engineer (ACE)
**Foundation Sprint 0 (replanned):** 7 October–30 November 2026  
**Formal ACE core start:** 1 December 2026  
**Target completion:** 31 October 2027
**Primary objective:** Develop demonstrable competence across accelerated computing, GPU performance engineering, HPC, heterogeneous accelerators, compiler systems, distributed compute, and AI infrastructure efficiency.

---

## Schedule Basis

The 13 November 2026 curriculum revision integrates the Huang–Buck engineering flow and supersedes older course ordering and allocations. The [sequence review](ACE_SEQUENCE_REVIEW.md) records selection decisions, prerequisite checks, project scope and source verification. The planned core runs **1 December 2026–31 October 2027**, subject to foundation admission and actual evidence. The obsolete July 2027 date in the supplied blueprint is not adopted.

The confirmed capacity is **15 core + 4–5 platform hours/week**. [Schedule data](ACE_SCHEDULE.json) assigns **665 core + 200 platform hours** across the calendar, including labs, interpretation and short weekly evidence packaging. Full-course and credential completion is not implied by selected study hours. If prerequisites, hardware access or required work exceed capacity, revise the forecast rather than compress the work.

Historical phase/gate IDs remain stable. Execution is P1 → P2/P3 → P4 → P5 → P9 → P6 → P7 → P8 → P10 → P11 → P12, with P3 CPU performance before parallel work, selected numerics, an early P11 PyTorch bridge, CP1–CP8 and P13 economics interleaved. Foundation readiness is assessed separately from the existing Gate 1 PASS.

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

---

## Programme Principle

Course completion is not the primary measure of progress.

The programme is complete only when:

1. The core curriculum has been completed.
2. The required engineering artefacts exist.
3. All 16 competency evidence gates defined by the canonical ACE Atlas have been passed.
4. A cross-accelerator capstone demonstrates practical competence.

The operating loop is:

**LEARN → BUILD → PROFILE / MEASURE → EXPLAIN → IMPROVE → COMMIT**

---

# Phase 1 — Computer Architecture

**Target:** December 2026
**Expected effort:** 40 core hours — C01; selected scope including evidence

### Revised scope and prerequisite decision

Retain Princeton and Gate 1 credit. Use MIT 6.004 only for diagnosed ISA/logic/virtual-memory gaps inside the 40 hours. Complete the architecture diagnostic and carry the CPU reference into Project A.

### Core course
- Princeton — Computer Architecture

### Focus
- Processor architecture
- Instruction pipelines
- Cache hierarchy
- Memory hierarchy
- Locality
- Branch prediction
- Superscalar execution
- SIMD
- Latency vs throughput
- Multicore fundamentals

### Evidence gate
Demonstrate measurable CPU/cache/memory effects through benchmarks and explain the results.

---

# Phase 2 — Parallel Computing

**Target:** January–February 2027
**Expected effort:** 45 core hours — C04; selected scope including evidence

### Revised scope and prerequisite decision

CS149 remains the primary selected route. CMU 15-418/618 is an alternative within the same block if access or teaching fit fails, not a second mandatory course. Complete the CPU-performance bridge and concurrency prerequisites first.

### Core course
- Stanford CS149 — Parallel Computing

### Focus
- Parallel decomposition
- SIMD and SIMT
- Threads
- Work distribution
- Synchronization
- Locality
- Communication
- Contention
- Scalability
- GPU architecture
- Parallel programming models

### Evidence gate
Implement and benchmark a parallel workload and explain scaling efficiency and overhead.

---

# Phase 3 — High-Performance Computing

**Target:** January–February 2027
**Expected effort:** 50 core hours — C03/C05/C06; selected scope including evidence

### Revised scope and prerequisite decision

C03 uses selected MIT 6.172 before the main parallel investigation; C05/C06 supply HPC/OpenMP/MPI after shared-memory foundations. CU Efficient Programming is reference/credential continuation, replacing duplicate study rather than eliminating optimization competence.

### Core material
- CU Boulder — High-Performance and Parallel Computing
- MIT 6.172 — selected CPU performance engineering (CU Efficient Programming retained as reference/credential continuation)
- Parallel Computing with MPI

### Focus
- HPC architecture
- OpenMP
- MPI
- Point-to-point communication
- Collective communication
- Nonblocking communication
- Domain decomposition
- Parallel I/O
- Communication/computation overlap
- Performance modelling

### Evidence gate
Implement both OpenMP and MPI workloads and demonstrate measurable parallel scaling.

---

# Phase 4 — CUDA Core

**Target:** February–March 2027
**Expected effort:** 53 core hours — C07–C09; selected scope including evidence

### Revised scope and prerequisite decision

Add scan to vector, reduction and matmul exercises. Build CPU and GPU library baselines, numerical/error tests and transfer-inclusive timing before tuning. Toolchain support is a Gate 0 decision, not an assumed installation.

### Core material
- NVIDIA CUDA introductory material
- Modern CUDA C++
- CUDA Programming Guide

### Focus
- CUDA execution model
- Host vs device
- Kernels
- Threads
- Blocks
- Grids
- Synchronization
- Device memory
- Shared memory
- Registers
- Memory hierarchy
- Occupancy
- Reductions
- Matrix multiplication

### Evidence gate
Write correct nontrivial CUDA kernels without depending entirely on framework abstractions.

---

# Phase 5 — GPU Performance Engineering

**Target:** March–April 2027; custom extension in June
**Expected effort:** 67 core hours — C10–C13/C18; selected scope including evidence

### Revised scope and prerequisite decision

Project A connects profiler evidence to roofline, launch/transfer and cost hypotheses. PyTorch C14 must pass before the custom extension in June. GPU MODE is a targeted explanation source inside these hours. Existing G5 scope and admissibility remain intact.

### Core tools
- NVIDIA Nsight Systems
- NVIDIA Nsight Compute
- CUDA profiling tools

### Focus
- CPU/GPU timelines
- Kernel launch overhead
- GPU idle time
- Memory bandwidth
- Memory coalescing
- Shared memory
- Cache behaviour
- Register pressure
- Warp stalls
- Occupancy
- Compute-bound vs memory-bound workloads
- Streams
- Asynchronous execution
- CUDA Graphs
- PyTorch CUDA extensions

### Evidence gate
Take an inefficient GPU workload through:

**PROFILE → HYPOTHESIS → OPTIMIZATION → RE-PROFILE → QUANTIFIED IMPROVEMENT**

---

# Phase 9 — Compiler Systems

**Target:** May–June 2027
**Expected effort:** 85 core hours — C15–C17; selected scope including evidence

### Revised scope and prerequisite decision

Project B uses LLVM plus Cornell representation/local-optimization/data-flow lessons (40 hours), Triton (25), and torch.compile (20). Build an expression/IR/reference/one-pass/CPU-codegen/dispatch path; inspect one MLIR lowering example. Full Cornell, full MLIR and a general GPU backend are deferred. Retain the G9 CUDA/Triton/PyTorch comparison.

### Core material
- LLVM
- Triton
- PyTorch compiler stack

### Focus
- Lexing and parsing concepts
- AST
- Intermediate representations
- LLVM IR
- Optimization passes
- Code generation
- JIT compilation
- Triton kernels
- Kernel fusion
- torch.compile
- TorchDynamo
- Inductor
- Generated GPU kernels

### Evidence gate
Implement and benchmark a Triton kernel against a CUDA/PyTorch equivalent and explain compiler-generated optimization behaviour.

---

# Phase 6 — Advanced HPC

**Target:** June 2027
**Expected effort:** 30 core hours — C19; selected scope including evidence

### Revised scope and prerequisite decision

Select CS267 compute/communication models, one sparse or solver workload, strong/weak scaling and communication overlap. This is an ACE evidence slice, not the full university course. Reuse MPI and the measured kernel baseline.

### Core course
- UC Berkeley CS267 — Applications of Parallel Computers

### Focus
- Parallel algorithms
- Distributed memory
- Communication costs
- Scalability
- Sparse computation
- Graph algorithms
- FFT
- Scientific computing
- Accelerator-aware HPC

### Evidence gate
Explain and demonstrate the relationship between algorithm design, computation, communication and scalability.

---

# Phase 7 — AMD ROCm / HIP

**Target:** July 2027
**Expected effort:** 35 core hours — C20–C22; selected scope including evidence

### Revised scope and prerequisite decision

Use 5 hours of AMD orientation, 15 for HIP ports and 15 for actual AMD profiling/comparison. Keep the reduction, tiled matmul and third workload. Actual AMD access is required for G7; reuse of existing fixtures saves duplicate study, not physical proof.

### Core material
- AMD AI Academy
- ROCm
- HIP
- AMD profiling tools

### Focus
- AMD accelerator architecture
- ROCm software stack
- HIP programming
- CUDA portability
- GPU profiling on AMD
- Vendor-neutral accelerator concepts

### Required project
Port at least:

1. Reduction kernel
2. Tiled matrix multiplication
3. One additional CUDA workload

from CUDA to HIP.

### Evidence gate
Run equivalent workloads on NVIDIA and AMD environments and explain meaningful performance differences.

---

# Phase 8 — TPU / JAX / Compiler-First Accelerators

**Target:** July 2027, after HIP comparison
**Expected effort:** 30 core hours — C23/C24; selected scope including evidence

### Revised scope and prerequisite decision

Compiler/JIT reasoning now precedes JAX/TPU. Use 15 hours for JAX/architecture and 15 for TPU/sharding. CPU JAX is preparation only. Admission requires numerical, compiler and backend readiness; G8 stays incomplete without TPU execution.

### Core material
- Google TPU architecture
- JAX
- XLA concepts
- Cloud TPU
- TPU scaling material

### Focus
- TPU architecture
- Matrix accelerators
- JAX transformations
- JIT compilation
- Vectorization
- Device meshes
- Sharding
- Data/model parallelism
- Compiler-driven accelerator execution

### Evidence gate
Execute a real workload on TPU, use JAX compilation/sharding, and explain how the execution model differs from CUDA.

---

# Phase 10 — Distributed Accelerators

**Target:** August 2027
**Expected effort:** 30 core hours — C25; selected scope including evidence

### Revised scope and prerequisite decision

After MPI/CS267, networking, PyTorch and portability, study collectives and DDP/FSDP with a small supported workload. Selected MIT 6.5840 failure/RPC readings explain reliability; full Raft labs do not replace accelerator evidence. Simulated results cannot establish physical multi-GPU performance.

### Core material
- NVIDIA NCCL
- Multi-GPU execution
- Distributed PyTorch

### Focus
- Collective communication
- AllReduce
- Multi-GPU topology
- PCIe
- NVLink
- Communication bottlenecks
- Computation/communication overlap
- Distributed accelerator scaling

### Evidence gate
Run or simulate a distributed GPU experiment and produce a scaling analysis.

---

# Phase 11 — AI Workload Internals

**Target:** Bridge March–April; model systems August–September 2027
**Expected effort:** 100 core hours — C14/C26/C27; selected scope including evidence

### Revised scope and prerequisite decision

The 20-hour PyTorch bridge comes first in March–April. The later 60-hour CS336 systems selection assumes Python, mathematics, kernels and collective competence; FSDL contributes 20 hours of testing/deployment integration. Full CS336 assignments, CME295 and agent specializations are continuation, not uncounted obligations.

### Core material
- Stanford CS336 — Language Modeling from Scratch
- PyTorch/deep-learning systems bridge; CME295 is on-demand reference
- Full Stack Deep Learning — selected testing/deployment/monitoring

### Focus
- Tokenization
- Transformer architecture
- Training
- Data pipelines
- Scaling
- Quantization
- Mixture of Experts
- Memory behaviour
- LLM inference
- Evaluation
- Production ML
- Deployment
- Observability
- AI systems infrastructure

### Evidence gate
Profile an actual transformer workload and connect model architecture to accelerator utilization, memory behaviour, throughput and cost.

---

# Phase 13 — AI Infrastructure Economics & FinOps Professional Path

**Target:** economics from December 2026; C28 case September 2027; dedicated credentials November 2027–2028 onward  
**Status:** INTERLEAVED / GATED

### Budget and continuation

C28 contributes 15 core hours for hardware–software co-design; CP8 contributes 20 platform hours across the year. These are already included in the 665/200 totals. FV1–FV5 preparation is separate continuation, not additional October core work.

| ID | Credential continuation | Planning hours | Target window | Status |
|---|---|---|---|---|
| FV1 | FinOps Certified Engineer / Practitioner | 20–30 | Nov–Dec 2027 | QUEUED |
| FV2 | FinOps Certified FOCUS Analyst | 10–15 | Jan 2028 | QUEUED |
| FV3 | FinOps Certified: AI Value | 10–15 | Feb 2028 | QUEUED |
| FV4 | FinOps Certified: Technology Value | 20–30 | Mar–Apr 2028 | QUEUED |
| FV5 | FinOps Certified Professional | Variable | May 2028 onward | ELIGIBILITY-GATED |

### Sequence
- FinOps Certified Engineer (preferred) or active FinOps Certified Practitioner
- FinOps Certified FOCUS Analyst
- FinOps Certified: AI Value
- FinOps Certified: Technology Value
- FinOps Certified Professional

### Engineering objective
Connect low-level compute performance to normalized cost data, unit economics, allocation, forecasting, technology value and capital decisions.

### Required evidence
- GPU-hour / effective-GPU-hour economics
- cost/token, cost/request and cost/training-run models
- FOCUS-normalized cost-and-usage dataset
- accelerator-placement recommendation
- cloud/local/on-demand/reserved/spot comparison
- showback/chargeback model
- AI value business case
- technology-value recommendation
- Professional Contribution when eligible

### Boundary
Coursera Plus is a preparation source where useful; the official credentials above are awarded by the FinOps Foundation.

### Huang systems decision

Explain how memory capacity/bandwidth, packaging, interconnect, CPU supply, thermal/power limits and availability change the workload recommendation. Separate measured energy from TDP, estimate facility overhead explicitly, and report the assumption that reverses the choice. This complements the programming-model and compiler/runtime depth developed in Project B.

---

# Phase 12 — Cross-Accelerator Capstone

**Target:** Specification in September; integration and closure October 2027
**Expected effort:** 60 core hours — C29; selected scope including evidence

### Revised scope and prerequisite decision

Unify Projects A/B/C with CP1–CP8; reuse existing evidence rather than launch three new products. Reserve 60 core hours for integration, fresh reproduction, counterexamples and the final defence. September C28 provides the specification and physical/economic assumptions; its 15 hours are separate and counted once.

### Objective

Demonstrate genuine accelerated-computing competence across multiple computing models.

### Required comparison

Use one representative workload and compare where practical:

- CPU baseline
- NVIDIA CUDA
- AMD HIP / ROCm
- Triton
- PyTorch compiler-generated execution
- TPU / JAX

### Measure

- Runtime
- Throughput
- Latency
- Memory consumption
- Accelerator utilization
- Scaling behaviour
- Developer effort
- Portability
- Energy or power where measurable
- Estimated compute cost

### Final question

For this workload:

**Which accelerator/software architecture is most appropriate, why, and under what assumptions would that conclusion change?**

### Final evidence gate

Produce:

- reproducible code
- benchmark dataset
- profiler evidence
- written technical analysis
- architecture diagrams
- performance recommendations
- cost/performance interpretation

---

# Target Professional Identity

By 31 October 2027 the goal is to be able to defend the title:

## Accelerated Compute Platform & AI Infrastructure Efficiency Engineer

with demonstrated competence across:

1. Computer Architecture
2. Parallel Computing
3. High-Performance Computing
4. CUDA
5. GPU Performance Engineering
6. NVIDIA Accelerated Computing
7. AMD ROCm / HIP
8. TPU / JAX
9. Compiler Systems
10. Distributed Accelerators
11. ML Systems
12. Infrastructure Performance Economics

---

# Long-Term Direction

CUDA is a major specialization, not the final identity.

The long-term engineering stack is:

**ALGORITHM
→ MODEL
→ COMPILER
→ KERNEL
→ ACCELERATOR
→ MEMORY
→ INTERCONNECT
→ CLUSTER
→ ENERGY
→ COST
→ BUSINESS OUTCOME**

The objective is to understand and optimize the complete chain.

---

# CUDA 13.4 / MPS V3 Research Delta

**Decision date:** 11 September 2026
**Classification:** ADD TO RESEARCH BACKLOG
**Syllabus impact:** NO CHANGE
**Atlas impact:** NO CHANGE
**Commercial claim permitted:** NO

## Authority

The canonical programme definition is:

1. `ACE_LOCKED_BASELINE.md`
2. `ACE_ATLAS.md`
3. This roadmap as a derived execution view
4. `ACE_RESEARCH_BACKLOG.md` for intelligence-derived experiments

Where an older roadmap statement conflicts with the locked baseline or Atlas, the locked baseline and Atlas prevail.

## Decision

CUDA Toolkit 13.4 introduces a valuable future experimental surface through Multi-Process Service V3, including named servers, namespaces, resource controls, streaming-multiprocessor partitioning and Linux cgroup-integrated GPU-memory controls.

This does not justify a new course, a change to the current sequence or an immediate CUDA upgrade.

The work enters the existing CUDA, GPU-performance, platform-engineering, observability and compute-economics programme layers.

## Experiment sequence

### Stage A — Windows-compatible concurrency precursor

Build a reusable comparison harness for:

1. Sequential GPU execution
2. Unmanaged concurrent CUDA processes
3. CUDA-stream concurrency

Measure:

- useful throughput
- p50, p95 and p99 latency
- GPU utilization
- memory utilization
- interference
- numerical correctness
- semantic equivalence
- trace attribution
- cost per valid execution

### Stage B — MPS V3 feasibility gate

Before claiming home-lab compatibility, verify:

1. Native Linux availability
2. R615-or-newer compatible NVIDIA driver
3. CUDA 13.4 compatibility
4. `nvidia-cuda-mps-control` availability
5. RTX 5070 MPS V3 feature exposure
6. Streaming-multiprocessor partition support
7. cgroup v2 and GPU-memory-control support
8. profiler and trace compatibility

Failure at this gate is recorded as evidence and moves the experiment to suitable residency infrastructure.

### Stage C — Governed shared-accelerator benchmark

Compare:

**sequential → unmanaged concurrency → controlled MPS V3 sharing**

Evaluate whether controlled sharing improves useful throughput without violating:

- correctness
- numerical tolerance
- latency service-level objectives
- workload attribution
- provenance integrity
- NSDM/EDEP semantic equivalence

## Placement

- Stage A: GPU Performance Engineering / Streams and Concurrency
- Stage B: Containers and GPU Runtime
- Stage C: GPU Scheduling, Observability and Capacity Engineering
- External execution where necessary: Axiz, MTN, Telkom, Solcon or other suitable residency infrastructure

## Permanent evidence invariant

Every accelerated-computing result must record:

**hardware → operating system → driver → toolkit → compiler → libraries → workload → policy → trace → correctness → latency → throughput → failure → cost**

For NSDM/EDEP workloads, also record:

- Case or workload identifier
- Decision-trace identifier
- provenance association
- semantic-equivalence result
- abstention or UNKNOWN-state preservation
- tenant or workload attribution
- auditability outcome

Performance evidence is invalid when the toolchain, correctness result or trace identity is missing.

---

# NVIDIA Topograph Research Delta

**Decision date:** 28 September 2026
**Classification:** ADD TO RESEARCH BACKLOG / SPECIFY NOW / DEFER EXECUTION
**Syllabus impact:** NO CHANGE
**Atlas impact:** NO CHANGE
**Commercial claim permitted:** NO

## Decision

NVIDIA Topograph creates a useful future ACE experimental boundary by normalizing discovered or simulated cluster topology into scheduler-consumable representations.

The opportunity is not a local GPU-cluster benchmark. It is a simulation-first precursor that tests whether ACE can preserve an auditable chain from topology model through scheduler-visible metadata and placement to EDEP execution provenance.

Topograph supplies topology information. Kubernetes, KAI Scheduler, Kueue or Slurm performs placement. The experiment must not attribute scheduler behaviour or physical performance to Topograph alone.

## Experiment placement

The canonical backlog specification is:

**ACE-RB-002 — Simulated Topology Publication, Placement and Trace Reconstruction**

Repository target:

`experiments/topology/EXP-TOPO-001-topograph-edep-simulation/`

Execution is deferred until:

1. the formal ACE core has begun on 1 December 2026;
2. the prerequisite platform, container, Kubernetes and scheduling competence exists;
3. Gate 0 confirms the local Kind/KWOK/Topograph path;
4. the experiment is explicitly prioritized without displacing the locked learning sequence.

## Evidence boundary

The simulation may establish:

- topology normalization and label publication;
- placement-constraint compliance;
- refresh and stale-label behaviour;
- EDEP trace-to-placement reconstruction;
- reproducible failure handling.

It cannot establish physical GPU/network performance, energy efficiency, infrastructure cost reduction or production-cluster competence.

Initial evidence is capped at E2. E3 requires a documented controlled comparison and independent rerun from repository instructions.

## Future residency extension

Physical topology-performance and economics claims require an authorized multi-node environment and measurement of:

**GPU → NIC → switch/fabric → placement → communication latency → useful throughput → tail latency → energy/cost → EDEP outcome**

Potential execution environments include Axiz, MTN, Telkom, Solcon or a suitable cloud GPU platform.

## Permanent topology provenance extension

For distributed or concurrent workloads, extend the ACE evidence chain with:

**topology model/snapshot → provider → engine → scheduler policy → workload placement → trace attribution → correctness → SLO → cost**

No topology-related efficiency claim is admissible when the physical topology, placement result or trace association is missing.

---

# Scientific Programme and Weekly Public Evidence

**Decision date:** 8 October 2026
**Classification:** LOCK EXECUTION/PUBLICATION METHOD
**Original decision impact (8 October 2026):** no sequence/gate/date change; course sequence and allocations subsequently revised on 13 November 2026

The comprehensive focus and protocol authority is [ACE Scientific Programme](ACE_SCIENTIFIC_PROGRAMME.md). The dated output plan is [ACE Weekly Evidence Calendar](ACE_WEEKLY_EVIDENCE_CALENDAR.md), with [a reusable release template](templates/WEEKLY_EVIDENCE_RELEASE.md).

The scientific programme maps numerical, algorithmic, accelerator, compiler, host, network, scheduling, reliability, authority and economics questions to the existing 12 phases, CP1–CP8 and 16 evidence gates. It defines 14 reusable protocol families, C1–C4 admission checks, Gate 0, negative controls, uncertainty, source adjudication, reproduction and a bounded capstone.

Each reporting week produces:
1. a website technical-evidence entry;
2. a NeuroAlchemist field note, experiment dispatch or occasional flagship essay;
3. a purposeful graph, exact diagram or labelled conceptual illustration;
4. one source-adjudicated material trend or an explicit no-change finding;
5. a reusable technical artefact with a repository/source link.

Publication does not require a new experiment every week. Multi-week experiments, null results, failed hypotheses, unsupported configurations, corrections and preregistrations remain publishable with honest status. No image substitutes for measured data.

Canonical proof stays in GitHub; the NSDM site is the technical dossier; Substack supplies authored interpretation. Preserve all original papers, research statuses, null findings and the site's established visual identity. Human review precedes publication.

Use the confirmed 15 core + 4–5 platform hours/week. Short weekly evidence packaging is included in the revised allocations; longer editorial work remains optional. If a publication displaces a prerequisite, shorten it rather than compressing the curriculum.

Foundation remains planned for 7 October–30 November 2026; formal core admission is targeted for 1 December subject to readiness; completion target remains 31 October 2027. Gate 1 remains PASSED while the Computer Architecture sprint remains ACTIVE. The weekly calendar does not authorize early Topograph, Kubernetes, serving or MPS installation.

**Operating loop:** QUESTION → PREREGISTER → BUILD → MEASURE → ADJUDICATE → REPRODUCE → EXPLAIN → VISUALISE → COMMIT → PUBLISH → CORRECT.

## Cross-accelerator learning and ecosystem comparison — 14 November 2026

Build native CUDA depth on the RTX 5070, develop AMD ROCm/HIP as the second hands-on GPU stack, and use Triton plus PyTorch compiler tooling to learn what transfers. JAX/TPU provides a contrasting compiler-first execution model. This specifies the work inside existing packages and evidence gates. The locked dates, prerequisites and 665 core / 200 platform hours govern this sequence.

| Window and existing package | Work and evidence |
|---|---|
| February–April — C07–C13, CUDA and Project A | Establish CPU/reference and cuBLAS baselines for reduction and tiled matmul. Use Nsight to explain memory traffic, occupancy and launch/transfer costs. Pin fixtures, shapes, dtypes, numerical tolerances and toolchain metadata so the same workload can move later. |
| May–June — C16/C17, Triton and torch.compile | Implement one of the same kernels in Triton, compare with native CUDA and a compiled PyTorch formulation where applicable, and inspect lowering. Record compile and steady-state times separately, plus layout, tuning parameters and backend-specific assumptions. |
| July — C20–C22, ROCm/HIP and G7 | Use AMD AI Academy orientation and the HIP porting guide. Port reduction, tiled matmul and the existing third workload. Check for wavefront-width assumptions, profile with supported ROCm tools, and compare against rocBLAS for matmul. Re-run the shared Triton kernel on AMD where that hardware/compiler combination supports it. Compare both function and tuning effort. An unsupported Triton path is recorded separately from the native HIP comparison. |
| July — C23/C24, JAX/TPU and G8 | Use JAX and Google Cloud TPU material. Re-express the workload as a JAX operation, inspect StableHLO lowering and demonstrate real device execution and sharding. Separate compilation and transfer from steady-state execution. Use Pallas as a reference if the existing lab needs a lower-level TPU example. |
| September–October — H01/C28, CP8 and H08/C29 | Reuse one decision sheet for measured paths and desk candidates. Compare correct outputs and the resulting decision, p95 end-to-end latency where applicable, usable throughput, cost per valid outcome and migration effort. Show which workload, price or access change reverses the recommendation. |

**Access and comparability.** Use the local RTX 5070 for suitable CUDA experiments. Before July, use the existing platform preparation to confirm a supported AMD Instinct SKU, ROCm and profiler versions, and a supported TPU runtime with region, quota and pricing. AMD Developer Cloud or a residency are possible access routes. Check entitlement and availability at booking. Validate Gate 0 on each actual backend. Compare identical workloads and tolerances, label different hardware classes and cost boundaries, and distinguish kernel-only from end-to-end measurements. Unavailable hardware leaves G7 or G8 open. For the NSDM extension, use the same fixed near-threshold fixtures and check whether a backend changes a decision or abstention.

**Candidates in the existing H01 review.** Use AWS Trainium/Neuron/NKI as the first workload-specific challenger for a cloud deployment, Intel oneAPI/SYCL or PyTorch XPU when there is a concrete hardware or customer requirement, and Huawei Ascend/CANN as a market-specific candidate when the deployment geography and authorised access make it relevant. Compare target workload, operator coverage, tooling, profiler and library maturity, usable hardware access, migration effort and economics. Promote a candidate to a bounded lab only if an actual target workload, supported hardware access and a plausible measurable advantage justify the time. Keep mandatory evidence work intact and use the existing continuation allowance if the trial cannot fit. Vendor announcements establish a watch signal. They do not establish capacity available to ACE or workload performance.

### Primary learning resources

- [HIP porting guide](https://rocm.docs.amd.com/projects/HIP/en/latest/how-to/hip_porting_guide.html) and [ROCm Compute Profiler](https://rocm.docs.amd.com/projects/rocprofiler-compute/en/latest/).
- [Triton matrix multiplication](https://triton-lang.org/main/getting-started/tutorials/03-matrix-multiplication.html) and [Triton supported platforms](https://github.com/triton-lang/triton#compatibility).
- [JAX](https://docs.jax.dev/en/latest/), [Cloud TPU](https://cloud.google.com/tpu/docs) and [StableHLO](https://openxla.org/stablehlo).
- [AWS Neuron NKI](https://awsdocs-neuron.readthedocs-hosted.com/en/latest/nki/index.html) and [Intel oneAPI DPC++/C++ compiler](https://www.intel.com/content/www/us/en/developer/tools/oneapi/dpc-compiler.html).

## Hardware-evolution learning sequence — 13 November 2026

Use the [hardware evolution coverage](ACE_HARDWARE_EVOLUTION.md) alongside the existing phases: C23 July introduces H01 specialized-accelerator selection; C26/CP6 September provides H02 low-bit quality/service evidence; CP5/CP8 September integrates H04 edge/modular-site reliability and placement. C28 September apportions its existing 15 hours across accelerator choice, chiplets, facility energy, supply-chain literacy and H07 emerging-architecture triage. C29 October consolidates H08 source/assumption and decision-reversal evidence.

These 32 identified hours are contained in the existing 865-hour plan. The linked specification states substitutions and stop rules. No separate facility deployment, additional ASIC backend or photonic/quantum experiment is required. March/June/September/December 2028 reviews each use 2 hours of the existing continuation allowance; they do not compete with foundation work or automatically add courses.
