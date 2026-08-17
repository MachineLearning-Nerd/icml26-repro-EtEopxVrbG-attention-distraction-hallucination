# AFIP: ICML 2026 Reproduction Audit

This repository is a claim-by-claim reproduction audit for **“Correcting Visual Blur Induced by Attention Distraction to Reduce Hallucinations: Algorithm and Theory.”** It preserves the paper source, records the evidence needed for each claim, and reports the current reproduction boundary honestly.

> **Current status:** Claim 1 is **inconclusive** after a source/CPU audit. Claim 4 has a **deterministic fixed-logit formula toy**. No LLaVA attention traces, model intervention, CHAIR run, or POPE run has been completed in this repository.

The standardized repository name is icml26-afip-attention-distraction-hallucination. The former name was icml26-repro-EtEopxVrbG-attention-distraction-hallucination. The published dossier is defined by CLAIM_EVIDENCE.md, SOURCE_AUDIT.md, ENVIRONMENT.md, REPORT.md, BRANCH_AUDIT.md, claims.json, EVIDENCE_MANIFEST.json, and verify_final.py. Its overall verdict is INCONCLUSIVE_SCOPED_TO_SOURCE_AND_BOUNDED_TOY and publication_allowed is false.

## Paper and official implementation

- Paper: [arXiv:2605.24602](https://arxiv.org/abs/2605.24602)
- OpenReview: [EtEopxVrbG](https://openreview.net/forum?id=EtEopxVrbG)
- Official implementation: [MIKUZ12/AFIP](https://github.com/MIKUZ12/AFIP)
- Pinned paper PDF: evidence/source/arxiv-2605.24602.pdf
- Pinned paper source: evidence/source/arxiv-2605.24602.tar.gz

The paper studies object hallucination in multimodal large language models (MLLMs). It reports two internal correlates of hallucination—spatial inconsistency across visual-attention heads and temporal fading of visual attention—and proposes AFIP, a training-free attention intervention intended to correct both effects.

## What the paper does

The source paper’s production path is:

1. Generate MLLM responses while recording layer- and head-level attention over image and text tokens.
2. Use CHAIR-style object annotations to separate real and hallucinated object tokens.
3. Compare attention entropy and cross-head divergence for those token groups (Finding 1).
4. Track the visual attention ratio (VAR) through decoding and align low-VAR regions with hallucinated tokens (Finding 2).
5. Analyze a simplified multi-head attention function class to derive the two theoretical statements about Rademacher complexity and generalization.
6. Apply AFIP during later/textual-compilation layers:
   - select top-k heads by visual response;
   - calculate cross-head mean and variance of visual attention scores;
   - add the mean-minus-variance correction;
   - retrieve a relevant previous text position from an 8-step history window;
   - add a scaled historical visual-attention correction;
   - enable the correction only when the text–visual peak gap is below tau.
7. Evaluate generated captions with CHAIR and binary object-existence answers with POPE.

The source paper reports experiments on LLaVA-1.5 (7B and 13B), Shikra-7B, MiniGPT-4-7B, and Qwen-VL. Those end-to-end experiments are not yet reproduced here.

## Repository status

| Area | Current state |
| --- | --- |
| Compute | Local CPU / local GTX 1050 only |
| Claim 1 | Inconclusive: source audit only; no LLaVA-1.5 attention traces or CHAIR benchmark |
| Claim 4 | Toy: fixed logits exercise the paper’s mean/variance, history, and gate equations |
| Claims 2, 3, 5, 6 | Unverified |
| Training or benchmark artifacts | Not present |
| Publication of reproduction results | Not allowed until the relevant evidence exists |

The repository deliberately does not present the toy as AFIP performance evidence. See STATUS.md and AUTONOMOUS_STATE.json for the machine-readable state.

The repository has no full-paper reproduction, current judge score, or author endorsement. The citation is in CITATION.cff and the author thank-you note is in AUTHOR_THANK_YOU.md.

## Contents

| Path | Purpose |
| --- | --- |
| contract/live_claims.json | Six paper claims and their current verification labels |
| evidence/source/ | Pinned paper PDF, source archive, and checksums |
| outputs/claim1_source_audit/ | CPU-feasibility and source-audit record for Claim 1 |
| src/claim4_afip_formula_toy.py | Deterministic Claim 4 formula toy |
| outputs/claim4_afip_formula_toy/ | Toy protocol, raw inputs, outputs, summary, and checksums |
| tests/ | Small contract and toy invariants |
| STATUS.md | Human-readable current status and next action |
| AUTONOMOUS_STATE.json | Run state, compute policy, and evidence references |
| CLAIM_EVIDENCE.md | Six claim production paths and evidence boundaries |
| SOURCE_AUDIT.md | Source hashes, archive audit, and paper anchors |
| ENVIRONMENT.md | Compute policy and missing paper-scale layers |
| REPORT.md | Final scoped verdict and claim outcomes |
| CITATION.cff | Machine-readable citation |
| AUTHOR_THANK_YOU.md | Thank-you note to the paper authors |
| BRANCH_AUDIT.md | Repository, branch, and attribution audit |
| claims.json | Machine-readable claim expansion |
| EVIDENCE_MANIFEST.json | Hash manifest for the published state |
| verify_final.py | Fail-closed local and fresh-clone verifier |

## Branch inventory

| Branch | Role | State |
| --- | --- | --- |
| main | Published source-pinned audit, documentation, and bounded local evidence | Current default branch |

Only main is present. The obsolete local attribution backup branch and original ref were removed, and there are no hidden claim-specific branches whose behavior needs to be inferred. Future claim work should remain explicitly scoped in commits and update the claim ledger and state files together.

## Claim-to-evidence ledger

The claim text is preserved in contract/live_claims.json. The table below explains what would produce each claim and what this repository currently proves.

| Claim | How the paper produces it | Evidence in this repository | Status |
| --- | --- | --- | --- |
| 1. Real object tokens have more concentrated, lower-entropy visual attention than hallucinated tokens; hallucinated tokens show stronger cross-head inconsistency. | Run a target MLLM on COCO images, record image-token attention for each decoding step, label generated object tokens with CHAIR annotations, then compare entropy and cross-head divergence distributions. | The pinned source and outputs/claim1_source_audit/summary.json establish the audit scope. No attention traces or CHAIR labels are present. | **Inconclusive** |
| 2. VAR declines during generation and hallucinated tokens cluster in low-VAR regions. | Record layer-wise attention during long-form decoding, compute the image-token VAR at each position, normalize token position, and compare real versus hallucinated tokens. | The source archive describes the procedure; this repository contains no generated traces or statistical output for it. | **Unverified** |
| 3. Cross-head inconsistency increases the Rademacher-complexity bound and weakens the generalization guarantee. | Check the theorem assumptions, derive the bound from the simplified multi-head function class, and independently audit the appendix proof. | The theorem and proof source are pinned in evidence/source/arxiv-2605.24602.tar.gz; no independent symbolic or mathematical proof audit is recorded. | **Unverified** |
| 4. AFIP is a training-free correction using cross-head mean/variance enrichment and dynamic historical attention over an 8-step window. | Instrument an MLLM’s pre-softmax visual attention, select top-k heads, compute the correction terms, retrieve historical visual attention, apply the text–visual gate, and decode with the intervention in the specified layers. | src/claim4_afip_formula_toy.py and outputs/claim4_afip_formula_toy/ exercise fixed 3-head/4-token inputs, an 8-step history, active gates, and an inactive control. They do not instrument an MLLM. | **Toy only** |
| 5. AFIP improves CHAIR on LLaVA-1.5-7B at 512 generated tokens, including the reported CS=16.8, CI=4.4, and precision=91.3 versus HGAI’s 24.6, 6.4, and 86.8. | Run the specified model and intervention on the paper’s 500-image COCO evaluation setup, generate up to 512 tokens, and compute sentence-level CHAIR (CS), object-level CHAIR (CI), and precision against annotations. | The values are paper-reported in the pinned source (tab/chair1.tex); this repository has no model outputs, COCO subset, or CHAIR calculation. | **Unverified** |
| 6. AFIP leads POPE accuracy for the Random, Popular, and Adversarial settings. | Run the model on POPE’s three object-existence question samplers, enforce binary answers, and calculate accuracy/F1 for each setting and model. | The paper’s POPE table is pinned in tab/pope.tex; no POPE questions, predictions, or metrics are present locally. | **Unverified** |

### Toy evidence boundary

The Claim 4 toy uses alpha=0.5, gamma=0.25, top_k=3, an 8-step history, and tau=0.5. The active case enables all three gates; the inactive control forces the text–visual gap to meet or exceed tau and leaves the base logits unchanged. This checks a narrow control-flow and arithmetic property only. It does not validate model quality, the paper’s theorem, benchmark numbers, or the exact official implementation.

## Reproduce the current local evidence

From the repository root:

~~~bash
python3 verify_final.py
python3 src/claim4_afip_formula_toy.py
python3 -m pytest -q tests/test_contract.py tests/test_claim4_afip.py
shasum -a 256 evidence/source/arxiv-2605.24602.pdf
shasum -a 256 evidence/source/arxiv-2605.24602.tar.gz
~~~

The toy script rewrites its JSON outputs and SHA256SUMS. The checksums in evidence/source/SHA256SUMS pin the paper artifacts used for this audit.

## Reproduction policy

- A **paper-reported** number is not an independently reproduced result.
- A **toy** checks only the stated toy inputs and invariants.
- A claim becomes **reproduced** only when its required model, data, procedure, and metric artifacts are present and independently checked.
- Resource limits are part of the result: this audit uses local CPU/local GTX 1050 compute and does not use paid, remote, or upgraded cloud compute.

## Citation

~~~bibtex
@misc{li2026correcting,
  title         = {Correcting Visual Blur Induced by Attention Distraction to Reduce Hallucinations: Algorithm and Theory},
  author        = {Quanjiang Li and Zhiming Liu and Wei Luo and Tingjin Luo and Chenping Hou},
  year          = {2026},
  eprint        = {2605.24602},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CV},
  url           = {https://arxiv.org/abs/2605.24602}
}
~~~

## Thank you

Thank you to Quanjiang Li, Zhiming Liu, Wei Luo, Tingjin Luo, and Chenping Hou for making the paper source and official AFIP implementation available. This audit is intended as a careful, transparent reproduction record that credits the original work and keeps reproduced evidence distinct from paper-reported claims.
