# ACE foundation readiness assessment

**Issued:** 13 November 2026  
**Scheduled decision:** 30 November 2026, before the planned 1 December core entry  
**State:** assessment plan; no PASS asserted  
**Authority:** [Baseline](ACE_LOCKED_BASELINE.md), [sequence review](ACE_SEQUENCE_REVIEW.md)

Use existing work when it proves the capability. Assessment and remediation fit inside the available 19–20 hours/week, not on top. Keep personal daily notes in the private operational record; publish only reviewed learning evidence. This checklist is not an additional numbered ACE evidence gate.

| Check | Demonstration | Pass condition | Route if missing |
|---|---|---|---|
| F1 — Python/data/tests | Load a small fixture, compute a reference, test edge cases, export a result with metadata | Reproduces from instructions; tests catch an intentionally wrong result | Selected Python for Everybody and focused exercises |
| F2 — C, memory and data structures | Implement a vector/reduction or matrix routine; explain layout, bounds, allocation and lifetime | Correct on normal, empty/boundary and invalid inputs; explain operation count and fix an injected bug | C Programming with Linux; C++ references/RAII/containers bridge |
| F3 — Toolchain/debugging | Compile and link a multi-file program, use Make/CMake, inspect one assembly excerpt, diagnose a fault | Identify compile/link/runtime failures and reproduce the fix with recorded flags | Existing C/Linux course plus GCC/Clang/GDB documentation |
| F4 — Linux/Git | Inspect process, path, permissions and logs; branch/commit; reproduce from a clean checkout | Explain host versus guest environment; reproduce without secrets or machine-specific assumptions | Linux/Git foundation material |
| F5 — Linear algebra/numerics | Work a matrix/vector problem and a small linear solve; distinguish residual and error | Explain dimensions, conditioning, precision and a justified tolerance | Imperial mathematics; selected CS205A bridge |
| F6 — Calculus/probability/measurement | Differentiate a simple loss, interpret a gradient, summarize repeated timings with spread | Explain derivative, sampling unit, random variation, warm-up and why the minimum run is insufficient | Imperial calculus and DeepLearning.AI probability/statistics |
| F7 — C++/concurrency bridge | Explain references, RAII and standard containers; compare serial and synchronized shared update | Correct memory lifetime; identify the race and explain synchronization, not merely make it disappear | Focused C++ and threading exercises before CS149/CUDA |

## Assessment and remediation sequence

- **13–15 November:** inventory existing artefacts and perform a short diagnostic, approximately 4 hours. Record each check as PASS, PARTIAL, NOT READY or NOT ASSESSED; missing evidence is not PASS.
- **16–22 November:** remediate the largest prerequisite gaps. Work on one small reproducible C/Python fixture instead of starting another full course.
- **23–29 November:** repeat the failed checks without copying a solution, and review mathematics/build/debug explanations.
- **30 November:** record the admission decision, evidence links, unresolved work estimate and revised dates if required.

Core entry requires all F1–F7 at working foundational competence; advanced depth develops later. A pass requires correct implementation where requested, reproducibility and an unaided explanation. An assessment is not satisfied by watching lectures, certificates alone or an AI-generated implementation that cannot be explained.

If any required check is incomplete, the 1 December date remains a programme checkpoint while technical core entry waits. Move dependent work by the needed study time, recalculate the [schedule](ACE_SCHEDULE.json), and update the completion forecast if reserve is exhausted. Do not promise completion of full C, mathematics, Python and Linux credentials in the remaining November days. Certificates can continue separately once competence is demonstrated.

## Admission record template

| Field | Record |
|---|---|
| Actual assessment date | NOT RECORDED |
| F1–F7 evidence links and results | NOT ASSESSED |
| Decision | NOT ASSESSED |
| Remaining prerequisite hours | UNKNOWN |
| Actual core-admission date | NOT RECORDED |
| Schedule adjustment and reason | PENDING ASSESSMENT |

Do not backfill a historical PASS or overwrite the existing Gate 1 evidence. Foundation readiness and Gate 1 are different claims.
