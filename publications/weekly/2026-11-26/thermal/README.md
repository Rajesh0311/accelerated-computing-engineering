# Synthetic thermal development replay - 25 and 26 November 2026

This is a curated public reproduction subset, not the complete private working archive. Source code, frozen protocols and public synthetic fixture bytes are unchanged. The original full 26 November archive SHA-256 is af2d15b9cd7687bfeed84bd39d606fe4c5fb369949bb0027b4c4e74d12de29ff. Private operational ledgers and publishing logs are excluded.

## Reproduce

Python standard library, from this directory, into fresh output directories:

```bash
python3 price_control.py NEW_PRICE_OUTPUT
python3 prior/interface_audit.py NEW_INTERFACE_OUTPUT
```

Compare generated JSON with the decompressed recorded JSON and generated CSV with the corresponding recorded summary. Only Python 3.12.14/Linux reproduction was recorded in the original study; this command syntax does not establish Windows replication. The two historical environment manifests retain their own dates and platforms.

## Scope

7,680 enumerated price/availability branch traces and 3,840 analytic expected-loss checks, not independent real observations. The 128 thermal cases are development cases from eight authored families with repeated noise. Screen decisions do not establish physical model adequacy. Utility is synthetic; no monetary, wall-clock or energy savings follow. Same-identity evaluator exposure remains; no protected holdout or adaptive-agent superiority. R0/R1 remain in progress; R2-R4 not started. No gate or learner-mastery upgrade.

All source files and recorded results have hashes in the parent manifest. Release packaging checks are additional reproduction checks, not a new scientific experiment.
