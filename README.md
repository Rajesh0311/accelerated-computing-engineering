# Accelerated Computing Engineer (ACE)

**Programme:** Accelerated Compute Platform & AI Infrastructure Efficiency Engineer  
**Curriculum revision:** 13 November 2026 — Huang–Buck sequence review  
**Foundation Sprint 0:** planned 7 October–30 November 2026; admission requires demonstrated competence  
**Formal core start:** planned 1 December 2026  
**Target technical evidence closure:** 31 October 2027  
**Study capacity:** 15 core + 4–5 platform hours/week

ACE connects numerical workloads, computer architecture, parallel algorithms, compilers/runtimes, accelerators, infrastructure and economics. The Huang–Buck flow develops both the ability to make hardware programmable and the judgment to choose a complete system from measured evidence. It is a learning framework, not a promise to reproduce decades of expertise in one year.

## Read the programme

- [Detailed sequence review and resource decisions](00-programme/ACE_SEQUENCE_REVIEW.md)
- [Hardware evolution, specialized silicon and deployment skills](00-programme/ACE_HARDWARE_EVOLUTION.md)
- [Foundation readiness and admission](00-programme/ACE_FOUNDATION_READINESS.md)
- [Locked baseline and revision authority](00-programme/ACE_LOCKED_BASELINE.md)
- [Master Atlas: resources, prerequisites, hours and 16 gates](00-programme/ACE_ATLAS.md)
- [Detailed phase roadmap](00-programme/ACE_ROADMAP.md)
- [Progress and credential pathway](00-programme/ACE_PROGRESS.md)
- [Competency matrix](00-programme/ACE_COMPETENCY_MATRIX.md)
- [Monthly schedule data](00-programme/ACE_SCHEDULE.json)
- [Current architecture learning plan](01-computer-architecture/CURRENT_SPRINT.md)

## Revised sequence

| Period | Main emphasis |
|---|---|
| Before entry | C/C++, Python, Linux/Git, build/debug, mathematics and readiness evidence |
| December 2026 | Architecture, numerics and host baseline |
| January–February 2027 | CPU performance → parallel decomposition → HPC/MPI |
| March–April 2027 | Correct CUDA → profiling/memory/concurrency; PyTorch bridge |
| May–June 2027 | Compiler/runtime prototype → Triton/torch.compile → advanced HPC |
| July 2027 | HIP/ROCm and JAX/TPU comparisons on supported hardware |
| August–September 2027 | Distributed systems, model internals, serving and architecture/economics |
| October 2027 | Integrated capstone, reproduction and final evidence review |
| November 2027 onward | FinOps credentials and one sustained advanced technical specialization |

The selected plan is **665 core + 200 platform hours**. Labs, interpretation and short weekly reporting are included. Resource choices replace duplicate study and bound advanced material; they do not promise completion of every university course. Foundation delays or unavailable hardware must change the forecast when reserve is insufficient. The October target supersedes the pasted blueprint's obsolete July target.

Historical phase/gate IDs stay stable even though compiler work now precedes cross-accelerator study. CP1–CP8 and the P13 FinOps pathway run through the same programme. Dedicated FinOps exam preparation is continuation; it is not hidden in core platform hours.

## Three integrated engineering artefacts

1. **Performance Forensics Lab:** numerical references, CPU/GPU baselines, profiler explanations and roofline reasoning.
2. **Miniature Compiler and Runtime:** a restricted expression/IR/optimization/code-generation/dispatch path connected to the same workload.
3. **Architecture and Economics Study:** measured behaviour, physical constraints, service objectives, cost assumptions and sensitivity-based decisions.

These reuse one evidence corpus and form the heterogeneous platform capstone. They are not three separate product businesses.

## Completion standard

All **16 evidence gates** must pass with the required real hardware and operational evidence. Keep numerical correctness, C1–C4, reproducibility, uncertainty, null results and measured/estimated/simulated distinctions. A certificate, calendar date or simulated backend cannot replace missing evidence. Gate 1's historical PASS remains credited; the architecture sprint still has unfinished learning and diagnostics.

The target professional identity is earned through evidence. Accelerated Computing Systems Architect is a longer-term direction requiring further depth and external experience.

## Scientific programme and publication

- [Scientific scope and experiment method](00-programme/ACE_SCIENTIFIC_PROGRAMME.md)
- [Weekly evidence calendar](00-programme/ACE_WEEKLY_EVIDENCE_CALENDAR.md)
- [Release template](00-programme/templates/WEEKLY_EVIDENCE_RELEASE.md)
- [Research backlog and admission rules](00-programme/ACE_RESEARCH_BACKLOG.md)

GitHub holds technical proof, the NSDM website holds the dossier, and The NeuroAlchemist provides authored interpretation. Weekly publication packages current work; it does not demand a new experiment each week. Human editorial review precedes publication. No website or Substack publication is performed by this curriculum update.

## Repository structure

```text
00-programme/                 Curriculum, schedule, methods and evidence plans
01-computer-architecture/     Current sprint and released Gate 1 evidence
publications/weekly/          Released weekly evidence artefacts
scripts/                     Programme consistency and public-release checks
```

## Public/private boundary and validation

This is the public scientific portfolio. Released experiment code, data, methods and curated learning plans remain inspectable. Commercial implementation, customer data, daily operations and unapproved editorial drafts belong in the private development repository. [TODAY.md](00-programme/TODAY.md) is a frozen pointer, not a public operational log. See [the publication boundary](PUBLICATION_BOUNDARY.md).

Before publishing programme changes, run `python scripts/check_programme_plan.py` and `python scripts/check_public_release.py`. Review changed contents and inventory new public paths. Existing experiment data, publication records and private-record pointers must remain unchanged unless separately authorized. These checks do not establish that a learner has passed a gate.
