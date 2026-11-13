# ACE hardware evolution and deployment skills

**Adopted:** 13 November 2026, following the user's request to cover skills raised by the supplied compute-after-the-GPU research note.  
**Authority:** [Locked baseline](ACE_LOCKED_BASELINE.md), [Atlas](ACE_ATLAS.md), [schedule data](ACE_SCHEDULE.json).  
**State:** planned coverage; no new experiment, course completion or gate PASS asserted.

## Purpose and evidence boundary

Develop the ability to evaluate compute beyond a single GPU vendor: specialized accelerators, low-precision inference, chiplets, modular/edge deployment, physical infrastructure, semiconductor supply constraints and emerging architectures. These extend the existing Huang–Buck workload-to-machine-to-economics flow through specific questions in Projects A/B/C.

The supplied note is an input to curriculum selection, not an authoritative forecast. Its vendor multipliers, product comparisons, company/leadership assertions, national manufacturing timelines and market-rent predictions are not adopted as facts. No claim that GPUs disappear, that ASICs always win, or that photonics uniquely solves energy constraints is required by ACE. Training/inference and central/edge placement are workload-dependent choices. Research demonstrations, vendor reports and independent production evidence remain distinct.

Only this curated learning specification is included in the public programme; the source note and its monitor-specific records are not reproduced.

## Coverage and sequence

All H01–H08 hours below are **suballocations of existing packages**, not additional hours or additional gates. Topic IDs identify coverage, not a new course sequence. Prerequisites, Gate 0, C1–C4 and actual hardware requirements remain unchanged.

| ID | Skill and expected depth | Scheduled owner / window | Minimum evidence within existing work |
|---|---|---|---|
| H01 | Specialized accelerator selection — applied comparison | C23: 2 h July 2027; C28: 3 h September | One GPU-versus-specialized-backend decision sheet: operators, shapes, precision, compiler/runtime support, memory, batch/latency target, availability and migration effort. Reuse actual TPU/HIP results; label additional ASIC candidates as desk comparisons unless measured. |
| H02 | Low-bit inference and quality/performance trade-offs — practical | C26: 6 h September; CP6: 3 h September | One supported lower-precision candidate against the existing model/reference, with a preregistered quality tolerance, memory, latency/throughput and cost. Treat BitNet as a native low-bit architecture case study, not a universal post-training conversion or transferable energy multiplier. |
| H03 | Chiplets, HBM, packaging and interconnect — architectural literacy | C28: 3 h September | Extend the system diagram with dies, process-node roles, memory placement and die-to-die links; explain bandwidth, energy, thermal, packaging/test and yield trade-offs. No chip-design or fabrication credential implied. |
| H04 | Modular/edge inference placement — operational scenario analysis | CP5: 2 h September; CP8: 2 h September | Reuse the serving/SRE fixture for one explicitly simulated link interruption; compare cloud/central-site/modular-site scenarios for latency, utilization, backhaul, operations, capacity and recovery. Distinguish a shipping-container facility from a software container. |
| H05 | Power, cooling and facility-constrained capacity — decision-model literacy | C28: 4 h September | Add an IT-to-facility energy boundary and one constrained-site scenario: kW versus kWh, rack/site limit, cooling/CDU interface, PUE assumption, uptime, backup energy and commissioning dependencies. Derive sustainable compute capacity and useful-output cost. |
| H06 | Semiconductor supply-chain and manufacturing literacy — decision-model literacy | C28: 3 h September | One dependency/risk map: design/IP, fabrication, lithography, optics/resist, metrology, packaging, memory and software. Distinguish a light source, an exposed wafer, a qualified process and volume yield; model sourcing/lead-time sensitivity without speculative numbers. |
| H07 | Photonic, analog in-memory, neuromorphic and quantum evaluation — introductory awareness | C28: 2 h September; deeper study only through continuation | One short four-technology comparison card identifying workload fit, programming model, measurement boundary, maturity, access and the evidence needed for adoption. This is initial triage, not four technical specializations. |
| H08 | Claim adjudication and decision revision — applied across the capstone | C29: 2 h October | Consolidate source/assumption labels and counterexamples in the final decision record. Show a condition that reverses the recommendation. Keep physical measurements, published results, estimates and simulations separate. |

H01 follows compiler preparation and the C23 introduction; the September decision uses the admitted C22/C24 results. H02 follows numerical references, PyTorch and the model baseline. H04 follows container/platform/serving preparation and uses the existing service. C28 retains its declared dependencies; reading can prepare a comparison but cannot close missing physical gates.

The existing C28 15-hour block is now explicit: **3 h selection + 3 h chiplets + 4 h facilities + 3 h supply chain + 2 h emerging-technology triage**. Other embedded allocations total 17 hours, giving 32 hours of identified coverage inside the existing 865-hour programme. This makes broad previous scope concrete; it does not establish mastery of every topic.

## Budget substitutions and stop rules

- C23's 2 hours replace generic accelerator survey reading with a workload/support matrix; the remaining 13 hours retain JAX foundations. C24's physical TPU work is unchanged.
- C26's 6 hours specify part of the existing model profiling/precision investigation; 54 hours remain for the selected model/training/systems work. CP6's 3 hours reuse that candidate in the existing load-test case; 27 hours retain serving, batching, KV cache and request/SLO evidence.
- CP5's 2 hours specify the existing induced-incident exercise. CP8's 2 September hours specify the existing placement/sensitivity case; the annual FOCUS, forecast and cost-ledger requirements remain.
- C28 replaces broad packaging/economics reading with one structured decision memo containing these sections. C29's 2 hours are part of its existing counterexample/final review, leaving 58 hours for other capstone work.
- No new accelerator purchase, facility deployment, full specialization or extra independent benchmark is required. If a bounded selection cannot produce the required evidence, record the gap and reforecast; do not silently take time from foundational work or weaken a gate.

## Project A/B/C integration

**A — performance forensics:** keep numerical error, memory traffic and the energy boundary visible. In later model work, evaluate low-bit execution against its own workload contract. Report the actual backend, quantization mode, calibration data if applicable, batch size, sequence lengths and concurrency. A change of architecture/model is not a precision-only experiment. Separate quality evaluation data from calibration/tuning data.

**B — compiler/runtime:** reuse the existing supported-operator and lowering analysis to ask whether another accelerator can execute the workload efficiently. Distinguish an unsupported operation, host fallback, compilation cost and fast device execution. Portability includes toolchain/support and migration effort, not just source syntax. No additional ASIC backend is required.

**C — architecture/economics:** compare one workload across deployment scenarios using the same quality and service constraints. Include host/network/storage, utilization, serviceability, lead time and migration/operations effort. Select a South African constrained-site example if useful; grid/distribution availability, tariffs, connectivity, site access and backup assumptions remain explicitly unverified until sourced for a named site. This is a planning scenario, not municipal/legal advice or an installation design.

Power quantities must share a stated boundary. Measured device energy does not equal wall or facility energy; TDP is not a measurement. PUE is facility energy divided by IT energy over a consistent period and boundary; low PUE alone does not prove low energy per useful result. Do not double-count cooling or electricity already embedded in a cloud rate. Modular delivery time is distinct from grid connection, permitting, site works and commissioning time. Model both central and edge options rather than presuming either wins.

Hardware efficiency comparisons must state precision, sparsity, workload/model quality, memory capacity, batch, latency target, system size and host/I/O overhead. Peak TOPS/W and a research primitive's pJ/operation are not service-level energy or cost evidence. An unavailable measurement stays UNKNOWN; use explicit sensitivity ranges for a scenario instead of asserting savings.

The manufacturing map includes mature-node components, advanced-node compute dies, packaging/assembly and specialty small-scale fabrication concepts. Distinguish these from a leading-edge production fab; assess yield, test, throughput, qualification and supplier dependencies rather than extrapolating from a prototype. For second-sourcing or sovereign-compute scenarios, record software portability, maintenance/support and jurisdiction-dependent availability as separate risks. Any export-control or procurement constraint must be checked against current official sources when making a real decision; the note's national timelines and legal proposals are not curriculum facts.

## Emerging architecture review rubric

| Technology | Questions for the introductory card and later review | Evidence that could justify deeper work |
|---|---|---|
| Photonic computing | Is this optical interconnect or computation? Include lasers, electrical/optical conversion, control, memory and host I/O; identify supported operations and precision. | Reproducible end-to-end workload comparison with accuracy, complete energy boundary and usable hardware/software access. |
| Analog in-memory | How do converter overhead, noise, drift, calibration, weight programming, endurance and data movement affect useful output? | A complete-system result with accuracy/reliability evidence and a reproducible mapping path, not just array efficiency. |
| Neuromorphic/event-driven | Does the workload naturally contain temporal/sparse events? What is the cost of encoding, decoding, training and host execution? | A task-matched latency/quality/energy comparison and an accessible development or simulation path; simulation remains labelled. |
| Quantum | What specific algorithm/task benefits? Account for data loading, error correction, sampling/readout and classical work. | Credible task-level advantage over a stated classical baseline with a resource/access model. No assumed year for production AI advantage. |

No photonic/analog/neuromorphic/quantum hardware gate is added to October 2027. Full device physics, photonic engineering, spiking-network specialization, quantum algorithms and fab operation stay outside core ACE.

## Continuation after core

Within the existing **5–7 hours/week** continuation, reserve **one 2-hour review per quarter in 2028** (March, June, September and December) for H01/H03/H06/H07 source and maturity updates. These eight annual hours replace general trend reading and count inside the weekly allowance, alongside the existing FinOps pathway and one technical specialization. If core closure slips, move this continuation accordingly.

Each review ends with WATCH, REUSE or a scoped proposal for TEST, with evidence, prerequisites, access and an effort estimate. A deeper practical study must replace part of the chosen specialization or receive an explicit capacity revision. It is not automatically added. Reassess annually from 2029; no fixed commercial-readiness dates are assumed. This is a curriculum cadence, not a scheduled app automation.

## Primary learning references

Checked for curriculum relevance on 13 November 2026. Provider/research claims remain attributed; a primary source is not independent reproduction. These are selected readings within the allocations above, not additional full courses.

- **H01:** [Google Cloud TPU documentation](https://cloud.google.com/tpu/docs), [JAX documentation](https://docs.jax.dev/en/latest/), [HIP documentation](https://rocm.docs.amd.com/projects/HIP/en/latest/) — execution constraints and programming-model comparison.
- **H02:** [Microsoft BitNet implementation](https://github.com/microsoft/BitNet), [Microsoft model card](https://huggingface.co/microsoft/bitnet-b1.58-2B-4T), [bitnet.cpp research paper](https://aclanthology.org/2025.acl-long.457.pdf) — architecture, supported paths and benchmark assumptions; not a required additional model training run.
- **H03:** [UCIe overview](https://www.uciexpress.org/why-choose-us), [specification overview](https://www.uciexpress.org/specifications/ucie-3-0), existing [ASU packaging selection](https://www.coursera.org/specializations/semiconductor-packaging) — chiplet links and packaging constraints.
- **H04/H05:** [Open Compute Project cooling environments](https://www.opencompute.org/projects/cooling-environments/), [IEA Energy and AI](https://www.iea.org/reports/energy-and-ai) — cooling interfaces and system energy boundaries. Site/vendor specifications must be verified for the chosen scenario at execution time.
- **H06:** [ASML products and holistic lithography](https://www.asml.com/en/products), [ASML lenses and mirrors](https://www.asml.com/en/technology/lithography-principles/lenses-and-mirrors), [NIST EUV metrology](https://www.nist.gov/programs-projects/metrology-extreme-ultraviolet-lithography) — identify the manufacturing chain rather than infer production capability from one component.
- **H07 photonic:** [Integrated photonic computing and electro-optic conversion research](https://www.nature.com/articles/s41467-025-62635-8) — examine the system boundary and conversion constraints.
- **H07 analog:** [IBM-affiliated research on compute-in-memory converters](https://research.ibm.com/publications/a-1151-topsw-121-topsmmlesssupgreater2lesssupgreatercomputation-in-memory-using-ring-oscillator-based-adc-for-edge-ai) — relate converter cost to accuracy and efficiency.
- **H07 neuromorphic:** [Intel neuromorphic research](https://www.intel.com/content/www/us/en/research/neuromorphic-computing.html) — architecture and research/software ecosystem.
- **H07 quantum:** [IBM Quantum error-correction learning](https://quantum.cloud.ibm.com/learning/en/courses/tools-for-quantum-advantage/error-correction-i) — selected terminology/reference only; no full quantum course is scheduled.
- **H08:** [ACE scientific programme](ACE_SCIENTIFIC_PROGRAMME.md) — existing preregistration, admissibility, uncertainty and source-adjudication rules govern every comparison.
