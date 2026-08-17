# Status

- OpenReview ID: EtEopxVrbG
- Current phase: standardized dossier published and verified.
- Overall verdict: INCONCLUSIVE_SCOPED_TO_SOURCE_AND_BOUNDED_TOY.
- Source: arXiv 2605.24602v1, PDF and source archive pinned in evidence/source/.
- Compute policy: local CPU/local GTX 1050 only; no remote, paid, or upgraded cloud compute.
- Claims C1-C3 and C5-C6: unverified because the model, data, evaluator, traces, and proof-audit layers are absent.
- Claim C4: toy_source_formula. Fixed-logit implementation of the source mean/variance, history, and gate equations; no MLLM or benchmark execution.
- Publication: publication_allowed is false.
- Branch state: public and local main only; repository name is icml26-afip-attention-distraction-hallucination.
- Final evidence: CLAIM_EVIDENCE.md, SOURCE_AUDIT.md, ENVIRONMENT.md, REPORT.md, BRANCH_AUDIT.md, claims.json, EVIDENCE_MANIFEST.json, and verify_final.py.
