# ACE sequence and resource review — Huang–Buck integration

**Revision:** 13 November 2026  
**Authority:** user-requested curriculum review, adopted in [the baseline](ACE_LOCKED_BASELINE.md)  
**Planning capacity:** 15 core hours plus 4–5 platform hours per week  
**Core target:** 1 December 2026–31 October 2027, conditional on prerequisite evidence

## 1. Decision and scope

ACE develops the ability to explain a machine, make it programmable, measure its behaviour and defend an architectural decision. The Huang–Buck blueprint is used as an engineering lens: Buck represents programming models, compilers, runtimes and measured performance; Huang represents the relationship between workload, hardware, software, physical constraints and economic value. These are learning objectives, not claims of equivalent expertise, personal endorsement or measured comparisons of individuals.

The supplied blueprint contains two competing course sequences and an obsolete July 2027 completion date. Neither is adopted wholesale. This revision supersedes the September course ordering and time estimates, retains the December start and October target, preserves all 16 gate identities and the scientific method, and keeps the integrated FinOps pathway. Historical experiment records and Gate 1's 16 September PASS remain unchanged.

The substantive changes are:

1. Finish the programming and mathematics prerequisites before admitting advanced work. Do not treat the approaching start date as proof of readiness.
2. Establish serial C/C++ performance, numerical references and roofline reasoning before parallel and CUDA optimization.
3. Use one parallel-computing anchor, one CUDA route and a bounded compiler project. Overlapping university courses are alternatives, not simultaneous obligations.
4. Move compiler/runtime work to May–June, before July's HIP and JAX/TPU comparisons. Add a March–April PyTorch bridge before custom operators, compilation and CS336.
5. Make architecture and economics questions recur in the same experiments throughout the year. Integrate the three proposed projects into one evidence corpus.
6. Budget 665 core hours and 200 platform hours, including experiments, interpretation and short weekly evidence packaging. Full graduate courses, broad agent courses and certification preparation beyond this budget continue after core closure.

## 2. Foundation admission: the immediate dependency

Foundation Sprint 0 retains its planned 7 October–30 November window. Its completion is not established by a calendar. At the 13 November review, foundations remain in progress. Approximately 49–51 study hours remain from 13–30 November at the stated weekly capacity; this is a capacity estimate, not a claim that all outstanding foundation courses can be completed in that time.

Use [the foundation assessment](ACE_FOUNDATION_READINESS.md). Keep Python for Everybody, C Programming with Linux, the Imperial mathematics pathway, probability/statistics, Linux and Git as the preferred preparation routes. Work from demonstrated gaps. UC Santa Cruz C is an alternative introductory explanation if needed, not a second mandatory C course.

The immediate assessment covers pointers, allocation/lifetime, array layout, build/link/debug, Python tests/data handling, Linux processes/permissions, Git reproduction, vector/matrix operations, derivatives/gradients, elementary probability and uncertainty. Include basic data structures and operation counts, which were too implicit in the old plan. A C++ bridge must cover references, RAII, containers and compilation before CUDA; a simple concurrency exercise precedes parallel programming.

**Readiness decision on 30 November:** PASS only with inspectable artefacts and explanation. For PARTIAL/NOT READY, continue foundation work and move dependent modules right. Keep 1 December as the scheduled programme checkpoint, but record the actual core-admission date separately. Do not silently consume the December architecture block with a full introductory programming course or mark a missing prerequisite passed. A delay larger than the available reserve requires a revised completion forecast.

## 3. Selected resources and rejected duplication

These are programme choices based on scope and prerequisites, not a universal ranking. Public provider pages were checked on 12 November 2026. Access to public material does not establish access to grading, hosted labs, university infrastructure or a credential. Account-level Coursera Plus entitlements, prices and exam availability must be verified before enrollment. No subscription expiry is assumed from the pasted document.

| Resource / existing family | Decision | Bounded role and reason |
|---|---|---|
| [Princeton Computer Architecture](https://www.coursera.org/learn/comparch) | RETAIN | Finish the existing architecture route and diagnostics; preserve completed locality evidence. Do not restart a second architecture course. |
| [MIT 6.004](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) | GAP REFERENCE | Digital abstraction, ISA, assembly, caches and virtual memory only where diagnostic gaps exist; up to 6 hours inside C01's 40-hour allocation, not 6 extra hours. A major gap triggers foundation replanning. |
| [MIT 6.172](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/) | SELECTED CORE | 20 hours of C benchmarking, compiler effects, cache/layout and performance reasoning replace the standalone CU Efficient Programming study block. This is not completion of MIT's project-heavy course. |
| [Stanford CS149](https://gfxcourses.stanford.edu/cs149/fall25/courseinfo) | RETAIN PRIMARY | 45-hour ACE selection: decomposition, SIMD, scheduling, synchronization and a scaling investigation. GPU assignment topics connect to the subsequent CUDA labs; no claim to all university assignments. |
| [CMU 15-418/618](https://www.cs.cmu.edu/~418/) | ALTERNATIVE | Strong alternative to CS149 if the selected materials are inaccessible or unsuitable. Its systems and C/C++ prerequisites are substantial. Substitute within the same block and review effort; do not take both in full. |
| [CU Boulder HPC](https://www.coursera.org/specializations/high-performance-parallel-computing) | RETAIN SELECTED | Keep HPC models and MPI/OpenMP evidence. Efficient Programming becomes credential/reference continuation after core, since MIT now owns that teaching role. Full specialization certification still requires all provider assessments. |
| Stanford CS205A | RETAIN SELECTED | Numerical references, floating-point error, conditioning, direct/iterative solvers and justified tolerances. Reuse the existing N1–N4 lab scope. |
| [NVIDIA CUDA route](https://developer.nvidia.com/cuda) and [Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/) | RETAIN PRIMARY | Primer, Modern CUDA C++, correct kernels and memory/execution concepts. Verify the supported toolchain at Gate 0. DLI is a delivery option; certificate access is separate from technical completion. |
| [Johns Hopkins GPU Programming](https://www.coursera.org/specializations/gpu-programming) | ALTERNATIVE / CREDENTIAL CONTINUATION | Consider specific lessons for a diagnosed gap or a later credential. It overlaps the selected CUDA path; no second full specialization in the core budget. |
| [Nsight Compute](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html), Nsight Systems, [GPU MODE](https://github.com/gpu-mode/lectures) | RETAIN TOOLS / SELECTIVE REFERENCE | Official profiling guides anchor experiments. Select a GPU MODE lecture only to resolve the active bottleneck; do not create an extra lecture backlog. |
| [PyTorch basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) | ADD PREREQUISITE BRIDGE | 20 hours: tensors/layout, autograd, training/evaluation, numerical checks and profiling. Replaces an implicit assumption before custom CUDA, torch.compile and CS336. |
| [LLVM Kaleidoscope](https://llvm.org/docs/tutorial/MyFirstLanguageFrontend/) + [Cornell CS6120](https://www.cs.cornell.edu/courses/cs6120/2023fa/self-guided/) | EXPAND SELECTED CORE | 40-hour shared block: small front end/IR, interpreter or reference, one transformation, code generation and dispatch. Cornell lessons on representation, local optimization and data flow follow the introductory LLVM bridge; the full PhD course is deferred. |
| [MLIR Toy](https://mlir.llvm.org/docs/Tutorials/Toy/) | CONCEPTUAL REFERENCE / ADVANCED | Explain dialects and lowering using one inspected example within C15; a full MLIR build, custom dialect and GPU backend are 2028 work. |
| [Triton](https://triton-lang.org/main/getting-started/tutorials/index.html) + PyTorch compilation | RETAIN, MOVE EARLIER | Follow a hand-written CUDA reference. Inspect generated code, shapes, fusion, graph breaks, startup and steady-state time. Triton source reading serves the prototype, not a second compiler implementation. |
| Berkeley CS267 | RETAIN SELECTED | 30-hour compute/communication study after MPI and GPU profiling; full advanced-HPC coursework is continuation. Preserve G6 evidence. |
| AMD AI Academy / [HIP](https://rocm.docs.amd.com/projects/HIP/en/latest/) | RETAIN, NARROW DUPLICATION | 35 hours reusing reduction, tiled matmul and a third workload; retain actual AMD profiling/comparison requirement. Academy survey is 5 hours, not a second architecture curriculum. |
| [JAX](https://docs.jax.dev/en/latest/) / TPU | RETAIN AFTER COMPILERS | 30-hour selected route for array semantics, JIT, lowering and real TPU/sharding evidence. Reuse numerical fixtures; a CPU JAX run does not satisfy G8. |
| NCCL / distributed PyTorch | RETAIN | 30 hours after MPI, topology and model/PyTorch basics. Explain collective costs and run the supported scaling study; distinguish single-host, simulated and physical multi-GPU evidence. |
| [MIT 6.5840](https://pdos.csail.mit.edu/6.824/general.html) | SELECTIVE THEORY / DEFER FULL LABS | RPC, failure, retry, consistency and replication as short references inside platform budgets. Full Go/Raft/sharded-service labs are a later specialization and do not replace NCCL or MPI. |
| [Stanford CS336](https://cs336.stanford.edu/) | RETAIN BOUNDED SYSTEMS SLICE | 60 hours after Python/PyTorch, mathematics, kernels and distributed foundations: small transformer, attention, optimizer/training and systems profile. Full tokenizer/data/alignment/training assignments are not promised in 60 hours. |
| [Full Stack Deep Learning](https://fullstackdeeplearning.com/course/2022/) | SELECTED INTEGRATION | 20 hours of testing, deployment and monitoring tied to the same workload; platform implementation is budgeted separately in CP3–CP7. Avoid repeated container/observability instruction. |
| CME295; CS329A; Anthropic/Microsoft agent and MCP resources | DEFER / ON-DEMAND REFERENCE | No fixed core hours. Use only a specific explanation needed by an existing experiment, replacing equivalent reading time. Broad agent-building is not a prerequisite for accelerated systems. |
| [MIT 6.823](https://ocw.mit.edu/courses/6-823-computer-system-architecture-fall-2005/) | ADVANCED CONTINUATION | Graduate architecture depth after the portfolio exists. Read historical principles in context; do not treat archived examples as current product specifications. |
| [CU Semiconductor Devices](https://www.coursera.org/specializations/semiconductor-devices) | DEFER FULL SPECIALIZATION | Device physics is useful for silicon design but does not substitute for platform economics. Basic transistor/power constraints are selected references only. |
| [ASU Semiconductor Packaging](https://www.coursera.org/specializations/semiconductor-packaging) | SELECTED REFERENCE | Packaging, HBM/chiplets and thermal/interconnect constraints feed the 15-hour architecture/economics case. No fabrication or packaging-design credential is implied. |
| FinOps Engineer, FOCUS, AI Value, Technology Value, Professional | RETAIN INTEGRATED PATH | CP8 supplies technical/economic evidence. Dedicated exam preparation starts after core closure by default; official external eligibility remains mandatory. |

## 4. Dependency-led execution

Historical phase/gate numbers are stable identifiers, not a requirement to teach them in numerical order. The revised main order is **P1 → P2/P3 → P4 → P5 → P9 → P6 → P7 → P8 → P10 → P11 → P12**, with numerics, the early P11 PyTorch bridge, CP1–CP8 and P13 economics interleaved. P3's CPU-performance component precedes P2; its MPI component follows the shared-memory foundation.

| Period | Main learning and evidence | Why here |
|---|---|---|
| Dec 2026 | Finish architecture; numerical references; Linux host baseline | Explain serial behaviour before parallelizing it. |
| Jan 2027 | MIT CPU performance; CS149 decomposition/SIMD; remaining selected numerics | Build a good CPU baseline and a model of work/data movement. |
| Feb 2027 | Finish CS149; HPC/OpenMP/MPI; CUDA primer | Synchronization and communication precede GPU tuning. |
| Mar 2027 | CUDA implementation; first Systems trace; begin PyTorch bridge | First correct vector/reduction/scan/matmul and library comparisons. |
| Apr 2027 | Kernel diagnosis, memory, streams/graphs; finish PyTorch bridge | Predict, perturb and explain a bottleneck; complete Project A's first case. |
| May 2027 | LLVM/Cornell miniature compiler/runtime; Triton | Use the measured CUDA workload to judge abstractions and transformations. |
| Jun 2027 | torch.compile, custom extension; CS267 scaling | Connect generated execution, runtime overhead and communication cost. |
| Jul 2027 | HIP port/profile and JAX/TPU | Compare programming models after understanding lowering and execution. |
| Aug 2027 | NCCL/DDP/FSDP selected scaling; CS336 entry | Collective semantics and topology before the distributed-model analysis. |
| Sep 2027 | CS336 profile; FSDL integration; physical architecture/economics case | Join workload, service, hardware constraints and value. |
| Oct 2027 | Integrated capstone, reproduction, counterexamples and closure | Defend the recommendation and explicitly report unresolved gates. |

The [Atlas](ACE_ATLAS.md) specifies resources and scope; [schedule data](ACE_SCHEDULE.json) allocates every planned hour to a month. Calendar order and hard prerequisites are distinct. HIP and TPU studies share compiler/numerical preparation; absent AMD hardware does not prevent independent JAX preparation. NCCL depends on MPI/HPC, networking and PyTorch, not a TPU pass. The schedule table lists these actual dependencies. A topic becoming interesting is not permission to bypass the dependency chain. Overlapping platform work uses one substantial experiment at a time and small maintenance tasks, as required by the scientific programme.

## 5. Three projects, one experimental lineage

These are learning artefacts inside ACE, not three new commercial products. Use the existing workload-economics lab if available; otherwise create only the smallest reusable harness required by each admitted protocol. Do not assume another repository or product already exists.

| Project | Minimum completion scope | Gate / protocol mapping | Budget owner |
|---|---|---|---|
| A — GPU Performance Forensics Lab | Same workload contract across naive CPU, optimized CPU library, basic CUDA and optimized GPU library; shape sweep, correctness, warm/cold/end-to-end timing, profiling, roofline prediction and limitations | G1/2/3/4/5; SCI-01–04/06 | C01–C14, C18; these hours already include the lab |
| B — Miniature Compiler and Runtime | Small expression/graph language, reference execution, inspectable IR, one safe pass, executable CPU output and explicit dispatch/timing; compare a compatible operation with CUDA/Triton | G9; SCI-06; reuse A's fixture | C15–C17; 85 hours total, including lessons, code and evidence |
| C — Accelerated Compute Economics Study | Consume A/B and actual platform results; reconcile useful outcomes and cost, compare placement, model memory/power/cooling constraints, show sensitivity and a decision-reversal threshold | G12/13/14/15/16; SCI-12/13 | C28/C29 and CP1–CP8; no additional project allowance |

### Project A: first cross-layer experiment

Start with the existing CPU locality evidence; do not relabel or rerun it merely to create new output. For matmul, compare both naive and optimized CPU paths with both naive CUDA and an optimized GPU library. Keep shape, layout, dtype, accuracy contract, CPU thread count and device conditions explicit. Validate odd and non-tile-aligned sizes. Distinguish transfer-inclusive latency, resident-data kernel time, initialization/JIT and repeated service time. Synchronize timing correctly; measure instrument overhead and thermal variability.

Use `attainable performance ≤ min(compute ceiling, sustained memory bandwidth × arithmetic intensity)` as a model, not a promise. Define the operation count and memory boundary used for intensity. Source peak specifications separately from measured sustained ceilings. A gap from a roofline can reflect launch, synchronization, cache, occupancy or other limits. Report the competing explanations.

### Project B: minimum scope and stop rule

Begin with a restricted, pure expression set and fixed supported shapes/types. Keep one reference interpreter or equivalent independent oracle. Implement one safe optimization such as dead-code elimination or restricted constant folding; test normal, empty/boundary and invalid inputs. Do not assume floating-point reassociation is semantics-preserving. Reject unsupported operations explicitly.

Trace an expression to IR, transformed IR, executable code and runtime invocation. CPU code generation is sufficient for the compiler-construction component; the existing CUDA/Triton comparison remains required for G9. The runtime minimum is explicit backend selection, input validation, buffer/lifetime handling and separate compilation/dispatch/execution timings. A general GPU backend, distributed scheduler, auto-tuner and full MLIR dialect are excluded from the core prototype.

### Project C: decision-grade economics

Carry cost reasoning from the first benchmark, with actual hardware prices and power measurements filled only when verified. Define billing units, allocation, utilization, ownership horizon, idle capacity, CPU/RAM/network/storage charges and service constraints. For owned equipment, show depreciation and operating assumptions; for cloud, use dated regional/SKU prices and billing granularity. Do not multiply the fastest kernel time by a GPU list price and call that total workload cost.

Distinguish joules measured at a stated boundary from GPU-board estimates and TDP. Include PUE/cooling as scenario inputs when site measurements are absent; avoid double-counting facility overhead already included in a rate. HBM capacity/bandwidth, PCIe/NVLink/network topology, packaging, thermal limits, reliability and availability constrain the choice. Use sensitivity ranges for unknown yield, packaging or supply costs; do not invent confidential manufacturing economics.

The final denominator is valid, authorized, traceable and service-compliant output under C1–C4. Show at least one condition under which the preferred CPU/GPU/cloud/owned choice reverses. No positive savings or speedup is required to pass an honest investigation.

## 6. Capacity and completion realism

The 335-day core window contains about 47.86 weeks. At 19–20 hours/week, gross capacity is approximately 909–957 hours. The selected plan uses **665 core + 200 platform = 865 hours**, leaving about **44–92 hours** for interruption, remediation and access delays. This reserve is finite and is not an extra course budget.

Core capacity at 15 hours/week is about 718 hours. The platform allocation averages about 4.18 hours/week, within the confirmed 4–5 range. Monthly allocations are checked against calendar capacity; they are budgets rather than claims of provider course duration. Weekly packaging is included in these hours, using short notes and the existing experiment's graph. A full essay is optional and cannot displace prerequisites.

Course hours are estimates for the explicit ACE selection and artefacts, not guarantees of mastery or full-course completion. Reduced duplicate reading in CS267, AMD/JAX and FSDL is possible because earlier fixtures and platform implementation are reused; their required competence and physical evidence are retained. A failed readiness check or overrun is reported, not solved by weakening the output. Every four weeks compare remaining required hours with remaining capacity; if they no longer fit, revise the forecast.

External access is a critical dependency. Identify an AMD/TPU/multi-GPU route by the end of April, verify support and cost before booking, and confirm access at least six weeks before the July/August experiments. No purchase or paid booking is authorized by this plan. If access fails, advance independent preparation while the hardware-specific gate stays open; October closure then remains conditional.

## 7. FinOps and sustained development

Engineering economics remains part of core ACE, starting with cost models and ending in CP8 and the capstone. Formal certification preparation is not hidden in CP8's 20 hours.

Default continuation windows: Engineer/Practitioner in November–December 2027; FOCUS in January 2028; AI Value in February; Technology Value in March–April; Professional contribution and exam readiness from May 2028 onward. These are planning windows, not eligibility guarantees. An already earned credential may advance the pathway when recorded evidence supports it.

The [FinOps Foundation FAQ](https://www.finops.org/training-certification/training-faqs/) requires current Practitioner or Engineer for Professional enrollment, active FOCUS/AI Value/Technology Value for the exam, and a Professional Contribution. [Engineering guidance](https://www.finops.org/training-certification/recommended/engineering/) supports the Engineer route. Recheck requirements before spending or enrollment.

After core closure, sustain approximately 5–7 hours/week. In 2028 choose one technical depth track alongside the FinOps pathway: compiler/runtime (fuller Cornell/MLIR/Triton work), GPU performance/architecture (MIT 6.172/6.823 and an external reproduction), or distributed platforms (MIT 6.5840 after systems and Go preparation). Do not schedule all three simultaneously. By 2029 pursue a bounded original investigation or upstream contribution with external review. Dates express intent, not guaranteed expert status.

The October 2027 identity remains **Accelerated Compute Platform & AI Infrastructure Efficiency Engineer**, conditional on the evidence. **Accelerated Computing Systems Architect**, with compiler/runtime, hardware–software co-design and economics depth, is a longer-term development direction.

## 8. What remains invariant

All 16 gate identities; Gate 1's historical result; Gate 0 platform feasibility; numerical correctness; C1–C4; preregistration and negative controls; uncertainty and null findings; measured versus estimated versus simulated labels; immutable evidence and public/private boundaries. The weekly calendar is a reporting plan, not automatic evidence admission. No historical result, publication or research decision is rewritten by this review.

## 9. Hardware-evolution integration — 13 November 2026

The subsequent user-requested [hardware evolution coverage](ACE_HARDWARE_EVOLUTION.md) extends the same A/B/C evidence lineage. It formalizes specialized silicon and low-bit evaluation, chiplet/facility/supply literacy, modular/edge placement and emerging-architecture awareness. Thirty-two hours of existing allocations are specified; no course, gate, date or total-hour increase is implied. The progress tracker and weekly calendar identify the work. Primary sources are linked in the specification; the supplied note's forecasts and numerical claims remain unadjudicated rather than being copied into the curriculum.
