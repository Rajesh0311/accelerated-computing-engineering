# Using the AI five-layer stack in ACE, Rentier and NSDM

**Recorded:** 26 November 2026
**Status:** Strategic framework and proposed measurement contract; no new experimental result or gate credit.
**Decision:** Reuse the framework for classification, bottleneck diagnosis and experiment selection within the existing ACE sequence.

## Source and claim boundary

Jensen Huang's [AI Is a 5-Layer Cake](https://blogs.nvidia.com/blog/ai-5-layer-cake/), published 10 March 2026, identifies energy, chips, infrastructure, models and applications. This is a useful industry dependency map and a vendor-authored strategic perspective, not independent experimental evidence.

The accompanying circulated post's China–US electricity ratio, chip-generation gap, construction times, six-month model lead, model count and sentiment percentage were not independently established in this integration. Do not reproduce those numbers as ACE facts. Any later use needs dated primary evidence, a defined denominator, geography, task or population and limitations. Open weights, source availability, licensing and redistribution rights must be recorded separately; a downloadable model is not automatically unrestricted open source.

Our inference: a small builder can understand dependencies across all five layers while concentrating implementation and differentiation where controlled experiments and user access are feasible. The framework does not imply owning generation, fabrication or a data centre.

## Mapping to the current programme

| Layer | ACE / NSDM use | Rentier question | Evidence and limit |
|---|---|---|---|
| Energy | Add an explicit device/host/facility boundary to efficiency analysis | Who controls reliable power, access terms and supply alternatives for this workload? | Joules per accepted outcome if actually measured; record sensor, interval and overhead. Device telemetry alone is not facility energy. |
| Chips | Reuse architecture, locality, precision, memory and later supported GPU comparisons | Which supplier, memory capacity, software dependency or procurement term constrains substitution? | Correctness, memory movement, throughput and tail latency under a fixed workload. The existing CPU locality result does not establish GPU or energy gains. |
| Infrastructure | Reuse runtime, scheduling, topology, deployment and reliability work | Which hosting, network, storage, orchestration or egress dependency creates switching friction? | Reproduction success, setup/recovery time, attributable failures, transfer and billed cost. Simulation does not prove physical infrastructure performance. |
| Models | Compare eligible API/open-weight options only when prerequisites and licences allow | Which model/API, distribution, licence or data dependency can impose terms? | Fixed task set, model/version, quality threshold, UNKNOWN/abstention, latency, tokens and cost. No general frontier-ranking claim. |
| Applications and adoption | Use NSDM as a bounded decision workload; test user value separately | Who owns workflow access, customer relationship, distribution and integration? | Accepted task outcomes, correction effort and repeat use in a defined population; willingness to pay requires direct evidence. No current commercial validation is inferred. |

Data rights, authority, provenance, security and evaluation run across the five layers. They are cross-cutting controls, not an extra layer attributed to Huang.

## How Rentier Monitor and Overwrite outputs enter

Keep two different questions visible: **where is value captured or dependency concentrated?** and **what technically limits this workload?** Market concentration is not proof of a performance bottleneck, unlawful conduct or an actionable business opportunity.

For each relevant Rentier record, add a primary layer and optional dependency layers in a separate annotation record. Preserve the original record ID, definition, period, geography, units, source and observation date. Leave original concentration calculations unchanged. A national market measure and a single-workload measure must not be averaged into one score.

Treat Overwrite outputs as candidate interpretations or challenges. Carry the supplied output verbatim into the private handover with its source/version, then extract the claim, supporting evidence, strongest counterexample and smallest discriminating test. An eloquent interpretation does not upgrade evidence. A reported repair is verified only after the corrected artefact and relevant tests are checked.

The integration proposes a sidecar schema; it does not claim to have modified the Claude applications or their databases. Use the manual weekly handover first. Revisit automation only after the record format has survived actual use.

## Weekly physical handover

Use [the handover template](templates/FIVE_LAYER_HANDOVER.md) alongside the existing weekly evidence release. Supply the current Rentier export, Overwrite outputs, changes since last week and any corrected source files. Include missing and unchanged records explicitly rather than silently dropping them.

1. Preserve inputs privately with export time, version, file hashes and known coverage gaps.
2. Reconcile record IDs and changed definitions before comparing weeks. Mark stale, missing and incompatible observations; missing is not zero.
3. Annotate only signals relevant to the current phase. Record the layer, dependency, evidence class and alternative explanation.
4. Choose REUSE, TEST, WATCH or REJECT. Admit a test only through existing prerequisites and the programme's experiment budget.
5. Separate the public evidence candidate from commercial hypotheses and operational details. Publish only reviewed, rights-cleared material; private storage does not erase prior public copies.

A week can end with no new experiment. Source review, a corrected claim or a deferred test is a valid outcome.

## First proposed application: one workload, complete accounting

Use the existing observation-cost / missing-input decision work as the first candidate, subject to its current research gate. Freeze the fixture, comparator, source availability, decision contract and accepted-outcome definition before execution. Distinguish output-equivalence claims from safety or production-validity claims.

First instrument the existing executable comparison for elapsed time, requested and completed observations, completeness/UNKNOWN states and instrumentation overhead. Reproduce the original versus corrected missing-input cases when corrected code becomes available. Report valid abstention separately from completed decisions so that neither indiscriminate abstention nor unsafe guessing can inflate success.

Then test one admitted change at a time, such as observation policy, source-availability handling or backend selection. Changing model, prompt, precision and infrastructure together is a system comparison and cannot isolate a single cause. Use repeated runs and disclose distributions, exclusions and uncertainty.

Only add energy measurement where a supported meter/telemetry path and explicit scope exist. Unmeasured energy stays UNKNOWN. Fewer observations or faster execution alone do not establish lower energy, monetary savings or emissions.

The already released synthetic thermal comparisons establish results under their authored conditions. They do not establish deployment savings, user adoption, model superiority or additional learner mastery.

## Decision measures and commercial hypothesis

Report a vector before considering any composite score:

- Correct/accepted outcomes and task-quality threshold, with completion and valid abstention distinguished.
- Total observations and source failures; latency distribution and service compliance.
- Actual cost per accepted outcome: all scoped run costs, including failed runs and review effort, divided by accepted outcomes. If none are accepted, report undefined rather than zero.
- Joules per accepted outcome only with measured energy and the declared boundary.
- Dependency alternatives, migration effort and rights/compatibility constraints, each with evidence or UNKNOWN.

Do not add currency, joules, concentration and quality into an unexplained ACE value score. Cost, energy and time are reported separately unless a justified conversion and scope are explicit. Avoid counting the same electricity cost twice when it is already included in a provider bill.

Commercial hypothesis: a bounded workload assessment could identify a cheaper, reliable execution path while preserving the decision contract and traceability. This becomes an offer only after controlled evidence, independent rerun where required, a defined buyer and direct demand evidence. No pricing or savings claim is established here.

## Editorial and website use

Add the layer map to the programme explanation and link to this living strategy document. Keep frozen 26 November manuscripts, source hashes, recorded results and immutable reproduction links intact. A future essay can ask: **Where does useful intelligence become constrained, and who captures the value?** It must separate Huang's framework, our hypotheses and measured findings.

Current priority judgement: ACE most immediately needs reproducible execution and evaluation across infrastructure, models and applications. Which individual layer is the binding constraint remains a testable question. At industrial scale power can be decisive, but that does not establish the bottleneck for our current laptop-scale workload.

## Admission and reversal rules

- Preserve the locked baseline, phase order and 16 existing gates; this map awards no credit.
- Do not buy hardware or deploy a new stack from a trend signal alone.
- Defer work if the reference, prerequisites, permissions, measurement boundary or corrected source is unavailable.
- Reject an optimization if it violates the registered decision contract, provenance or task quality; retain a sound null experiment as evidence.
- Stop expanding the layer dashboard if its collection cost exceeds its demonstrated contribution to a real decision.

## Janus extension — 27 November 2026

Use the [Janus dependency protocol](ACE_JANUS_DEPENDENCY_PROTOCOL.md) to ask separately what capability improves and who controls access, state and switching. Queue the portability/round-trip comparison within SCI-12/13; treat pricing pass-through as an accounting question and behavioural dependence as a separate, unproven hypothesis. No extra course, gate credit or active experiment is added.
