# Status

- OpenReview ID: EtEopxVrbG
- Claim 1: **inconclusive** after source/CPU audit only. Literal LLaVA attention traces and CHAIR benchmark are not run.
- Compute policy: local CPU/local GTX 1050 only.
- Next: independent review of the Claim 4 formula toy against the pinned paper equations.
- Claim 4: **toy**. Deterministic fixed-logit implementation of AFIP Eq. 2/6/8 with source-specified 8-token history and gate-active/inactive control. This is not LLaVA/CHAIR evidence. See `outputs/claim4_afip_formula_toy/`.
