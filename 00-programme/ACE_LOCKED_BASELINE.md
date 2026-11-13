# ACE Locked Baseline

**Status:** REVISED AND LOCKED — 13 November 2026  
**Lock date:** 7 September 2026  
**Schedule revision:** 23 September 2026 — deferred due to unforeseen circumstances  
**Curriculum revision:** 13 November 2026 — authorized sequence/selection review and Huang–Buck integration  
**Programme:** Accelerated Compute Platform & AI Infrastructure Efficiency Engineer  
**Foundation Sprint 0:** 7 October 2026 – 30 November 2026  
**Formal ACE core start:** 1 December 2026  
**Target completion:** 31 October 2027  

---

# Purpose

This file locks the Accelerated Computer Engineer Programme baseline.

The user-requested November review supersedes the original course ordering and hour estimates while retaining the competence domains, 16 evidence gates and scientific method. [The sequence review](ACE_SEQUENCE_REVIEW.md) records why each resource is retained, replaced, selected or deferred; [schedule data](ACE_SCHEDULE.json) controls allocations. The programme is no longer an open-ended course-discovery exercise. The existing `ACE_ATLAS.md`, together with the decisions recorded here, is the approved technical curriculum.

The objective is not to accumulate courses or certificates. The objective is defensible engineering competence demonstrated through reproducible evidence.

---

# Target Professional Identity

## Accelerated Compute Platform & AI Infrastructure Efficiency Engineer

The required reasoning chain is:

**MATHEMATICAL / NUMERICAL PROBLEM → ALGORITHM → MODEL → COMPILER → KERNEL → ACCELERATOR → HOST → MEMORY → INTERCONNECT / NETWORK → SCHEDULER → PLATFORM → TELEMETRY → PERFORMANCE → CAPACITY → COST → BUSINESS OUTCOME**

ACE must build competence across numerical computing, computer architecture, parallel computing, HPC, CUDA/GPU performance, heterogeneous accelerators, compiler systems, distributed compute, ML systems, Linux/networking/container/Kubernetes platform engineering, observability/SRE, inference serving, security, infrastructure automation and compute economics.

---

# Foundation Sprint 0 — Mandatory Prerequisite Layer

The replanned Foundation Sprint 0 work window runs from 7 October through 30 November 2026. This preserves the original 55 calendar days allocated to foundation work. Preparation already completed under the original 7 September start remains credited; its historical dates are not rewritten.

Its purpose is to remove avoidable weakness before the accelerated-computing core begins.

## Mandatory foundation capabilities

1. Python for engineering and automation
2. Git and GitHub
3. Linux command line and systems fundamentals
4. C programming on Linux
5. Modern C++ bridge for CUDA and systems programming
6. GCC / Clang compilation and linking
7. Make / CMake
8. GDB and systems debugging
9. Basic performance tooling including `time` and `perf`
10. Linear algebra
11. Multivariate calculus
12. Probability and statistics
13. Numerical-computing foundations

## Preferred formal foundation credentials

- Python for Everybody — University of Michigan / Coursera — full or accelerated completion according to demonstrated prior competence
- C Programming with Linux Specialization — Dartmouth College + Institut Mines-Télécom / Coursera — full
- Mathematics for Machine Learning Specialization — Imperial College London / Coursera — full
- Probability & Statistics from Mathematics for Machine Learning and Data Science — DeepLearning.AI / Coursera — full or evidence-based selective completion
- Red Hat Linux Fundamentals — full
- One Git/GitHub certificate-bearing course — full

Modern C++, Bash, GCC/Clang, Make/CMake, GDB and `perf` are competence-driven rather than certificate-driven.

## Foundation completion rule

1 December 2026 is a **competence gate**, not a certificate gate.

Use the [foundation readiness assessment](ACE_FOUNDATION_READINESS.md). Foundations are still in progress at this review; no readiness PASS is asserted. Outstanding formal certificates may continue after competence is demonstrated. Subscription access/expiry is verified separately and does not determine admission. If required competence is missing on 30 November, record the delayed actual core-admission date and move dependent work; revise October completion if reserve is insufficient.

---

# Locked ACE Academic / Engineering Core

The revised order builds measured implementation skill before abstractions and system comparisons. Stable phase/gate IDs preserve historical references; they are not chronological course numbers. The Atlas contains the 29 selected work packages, prerequisites and 665-hour core budget.

1. Foundation admission: programming, tools, numerics and basic data structures/concurrency.
2. P1 Princeton architecture; MIT 6.004 only for assessed gaps; CS205A numerics interleaved.
3. P3 selected MIT 6.172 CPU performance bridge, then P2 Stanford CS149. CMU 15-418 is an alternative, not an additional full course.
4. P3 CU HPC/OpenMP/MPI evidence; standalone CU Efficient Programming becomes reference/credential continuation.
5. P4 NVIDIA CUDA primer, Modern CUDA C++ and Programming Guide with correct vector/reduction/scan/matmul and library comparisons.
6. P5 Nsight, memory optimization, streams/graphs and Project A. P11 PyTorch basics precede extensions and compiler/ML work.
7. P9 LLVM plus selected Cornell CS6120, miniature compiler/runtime, Triton and torch.compile. A full MLIR compiler is later specialization.
8. P5 custom CUDA extension and P6 selected CS267 compute/communication study.
9. P7 AMD orientation, HIP ports and measured ROCm comparison.
10. P8 JAX/TPU architecture, actual execution and sharding after compiler foundations.
11. P10 NCCL/distributed PyTorch, followed by P11 selected CS336 model/systems work and FSDL integration.
12. P13 hardware–software co-design, capacity/cost/value and physical platform constraints, developed through CP8 and the September case.
13. P12 heterogeneous platform capstone combines performance forensics, compiler/runtime and economics evidence; final review retains all 16 gates.

CME295, CS329A, broad agent/MCP curricula, full MIT 6.172/6.823/6.5840, full Cornell CS6120 and full semiconductor specializations are continuation or on-demand references, not hidden core courses. No claim to provider course completion follows from a selected ACE work package.

**Huang–Buck principle:** explain the machine → build a correct implementation → predict and measure its limits → inspect and improve the programming/compiler/runtime path → compare platforms → defend the system and economic choice. Repeat this reasoning inside existing experiments, not as an extra parallel syllabus.

---

# Locked Compute Platform Engineering Overlay

The platform overlay is mandatory and interleaved with the accelerated-computing core.

1. CP1 — Linux Systems Engineering
2. CP2 — Networking for Accelerated Compute
3. CP3 — Containers + NVIDIA GPU Runtime
4. CP4 — Kubernetes + GPU Scheduling
5. CP5 — Observability + SRE for Compute
6. CP6 — Inference Serving Engineering
7. CP7 — Infrastructure Automation + Security
8. CP8 — Compute Capacity Engineering + FinOps

Primary technologies are intentionally constrained:

- Scheduling: Kueue first; selective Volcano and Slurm
- Distributed ML: PyTorch DDP and FSDP first
- Serving: vLLM first; TensorRT / TensorRT-LLM and Triton second
- Observability: Prometheus + Grafana + NVIDIA DCGM
- Distributed Python: Ray understanding, not a separate specialization
- Languages: Python, Bash, C/C++, CUDA C++; Go progressively; Rust optional

---

# Formal Credential Pillars

Certificates support the engineering evidence; they do not replace it.

## Coursera / university foundation and HPC credentials

Preferred credential continuation includes (technical admission is competence-based, and full credential requirements are not included in selected ACE hours):

- Imperial College London — Mathematics for Machine Learning Specialization
- Dartmouth / Institut Mines-Télécom — C Programming with Linux Specialization
- CU Boulder — High-Performance and Parallel Computing Specialization and constituent certificate-bearing courses
- selected Python, Linux, Git and probability/statistics certificates where they add real foundation value

## NVIDIA

Target formal NVIDIA credentials are the strongest relevant certificate-bearing CUDA / accelerated-computing offerings available during the programme, with priority to:

- foundational CUDA C/C++ competency
- Modern CUDA C++
- streams / concurrent execution where certificate-bearing
- multi-GPU CUDA
- multi-node CUDA where practical and available

## AMD

Target formal AMD credentials are:

- selected AMD AI Academy completion certificates
- ROCm Certified Associate when available and accessible
- ROCm Certified Professional if available in time and justified by the programme stage

## Stanford / Berkeley / public university material

Publicly accessible Stanford, Berkeley and similar material is used for academic depth. It is never misrepresented as a university credential when no formal credential has been earned.

The proof from these sources is the implementation, benchmark, profiler trace, technical report and evidence gate.

---

# Integrated FinOps Professional Path

FinOps is now a formal specialization inside ACE rather than a disconnected post-programme add-on.

The preferred certification sequence is:

1. **FinOps Certified Engineer** (preferred ACE route) or current **FinOps Certified Practitioner**
2. **FinOps Certified FOCUS Analyst**
3. **FinOps Certified: AI Value**
4. **FinOps Certified: Technology Value**
5. **FinOps Certified Professional**

Official Professional requirements are treated as external eligibility gates. A current Practitioner or Engineer credential is required to enroll. Before the Professional exam, active FOCUS Analyst, AI Value and Technology Value certifications are required, together with the Professional Contribution.

Coursera Plus may be used for supporting preparation but is not represented as the issuer of FinOps Foundation credentials.

ACE's CP8 evidence becomes the bridge into this pathway through GPU economics, workload placement, FOCUS-normalized cost data, showback/chargeback, forecasting, AI value and technology-value analysis.

Dedicated FinOps credential preparation is planned after core closure: FV1 November–December 2027, FV2 January 2028, FV3 February, FV4 March–April, FV5 May 2028 onward subject to eligibility. CP8 and the C28/C29 evidence remain inside core ACE. The core ACE completion date remains **31 October 2027**. If the FinOps Certified Professional eligibility/contribution requirements extend beyond that date, the credential continues as the programme's first gated professional specialization into 2028 without delaying or weakening the ACE core evidence standard.

---

# Evidence Standard — Non-Negotiable

No phase is considered complete merely because videos were watched or assessments were passed.

Every major phase must produce:

1. working implementation
2. reproducible benchmark or experiment
3. profiler / telemetry evidence where applicable
4. correctness validation
5. numerical-error validation where applicable
6. before/after comparison when optimizing
7. written engineering interpretation
8. Git history / commit
9. PASS / FAIL evidence-gate result

The programme retains 16 major evidence gates as defined in the Atlas.

Numerical correctness is cross-cutting and cannot be traded away silently for higher performance.

---

# Final Capstone Standard

The final capstone is the **Heterogeneous AI Compute Platform Capstone**.

It must demonstrate the complete engineering chain from workload formulation through numerical correctness, accelerator selection, compiler/kernel execution, runtime/platform operation, observability, capacity and cost.

Where practical it compares multiple execution paths such as CPU, NVIDIA CUDA, AMD ROCm/HIP, Triton, PyTorch compiler and TPU/JAX.

The capstone must include platform deployment, scheduling, telemetry, performance analysis, numerical/correctness validation, capacity reasoning, economics and an evidence-backed engineering recommendation.

---

# Course Intake Lock

From this date forward, ACE is locked against course sprawl.

A newly discovered course, certification or resource enters only if it satisfies at least one of the following:

- replaces a currently selected resource with something materially stronger;
- closes a genuine capability gap not covered by the locked syllabus;
- is an official certification directly validating a locked ACE competency;
- provides unique evidence capability unavailable elsewhere in the programme.

New resources do **not** automatically add programme hours.

Default decision for interesting but overlapping material is **SKIP**, **OPTIONAL** or **SELECTIVE**, not ADD.

Prestige, novelty, social-media enthusiasm, a free certificate or simple availability are not sufficient reasons to alter the programme.

---

# Schedule Lock

## Historical date decision — 23 September 2026

The formal core was moved from 1 November to 1 December 2026; the target completion moved from 30 September to 31 October 2027. Original study began on 18 August and Gate 1 passed on 16 September. Those dates and results remain historical facts.

## Current sequence and capacity — 13 November 2026

The 13 November 2026 curriculum revision integrates the Huang–Buck engineering flow and supersedes older course ordering and allocations. The [sequence review](ACE_SEQUENCE_REVIEW.md) records selection decisions, prerequisite checks, project scope and source verification. The planned core runs **1 December 2026–31 October 2027**, subject to foundation admission and actual evidence. The obsolete July 2027 date in the supplied blueprint is not adopted.

The confirmed capacity is **15 core + 4–5 platform hours/week**. [Schedule data](ACE_SCHEDULE.json) assigns **665 core + 200 platform hours** across the calendar, including labs, interpretation and short weekly evidence packaging. Full-course and credential completion is not implied by selected study hours. If prerequisites, hardware access or required work exceed capacity, revise the forecast rather than compress the work.

Historical phase/gate IDs remain stable. Execution is P1 → P2/P3 → P4 → P5 → P9 → P6 → P7 → P8 → P10 → P11 → P12, with P3 CPU performance before parallel work, selected numerics, an early P11 PyTorch bridge, CP1–CP8 and P13 economics interleaved. Foundation readiness is assessed separately from the existing Gate 1 PASS.

Foundation is planned for 7 October–30 November; the remaining readiness decision must be based on the assessment. The core calendar contains 335 days, approximately 47.86 weeks: 909–957 hours at 19–20 hours/week. The 865-hour selected plan leaves approximately 44–92 hours of reserve, including any post-November prerequisite remediation. Do not spend this reserve on a new course by default.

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


Capstone specification develops from prior work and the September co-design case; October reserves 60 core hours for integration, reproduction and closure. FinOps credentials continue in the same programme after technical core closure. If hardware or competence evidence is missing, record the incomplete gates and reforecast. Depth and evidence take precedence over the date.

---

# Final Rule

**LEARN → BUILD → MEASURE → EXPLAIN → IMPROVE → COMMIT → PROVE**

ACE is complete only when the professional title **Accelerated Compute Platform & AI Infrastructure Efficiency Engineer** is supported by reproducible technical evidence rather than aspiration, course attendance or certificate count.

## Authorized hardware-evolution integration — 13 November 2026

The user's request to cater for skills in the supplied compute-after-the-GPU note authorizes the bounded [hardware evolution coverage](ACE_HARDWARE_EVOLUTION.md). It specifies existing study/lab selections in C23/C26/C28/C29 and CP5/CP6/CP8. H01–H08 have explicit embedded hours, outputs and planned status in the schedule and progress tracker. Existing dates, prerequisites, 665/200-hour totals, foundation priority, physical evidence, 16 gates and scientific admission remain in force.

Photonic, analog in-memory, neuromorphic and quantum material enters core as introductory evaluation literacy only. Four 2-hour reviews during 2028 replace trend reading inside the existing continuation budget; full specialization requires a scoped replacement or revised capacity. No forecast, vendor efficiency multiplier, market thesis or corporate event in the source note becomes an ACE assumption.
