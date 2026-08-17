# AFIP claim-to-evidence ledger

This dossier separates paper-reported claims, source-audited statements, and evidence independently produced in this repository. The overall verdict is INCONCLUSIVE_SCOPED_TO_SOURCE_AND_BOUNDED_TOY. publication_allowed is false.

## C1 — spatial inconsistency and hallucination

Paper claim: real object tokens have concentrated, low-entropy visual attention, while hallucinated tokens have greater entropy and cross-head inconsistency.

Paper production path: the source describes a randomly sampled COCO 2014 validation subset, primarily LLaVA-1.5-7B, greedy caption generation, CHAIR-based real versus hallucinated token labels, attention-entropy and cross-head KL calculations, quantile grouping, and 2,000 bootstrap trials. The source anchors are main.tex lines 238-254.

Local evidence: the pinned PDF/source and outputs/claim1_source_audit/summary.json establish feasibility and scope only. No LLaVA attention traces, COCO subset, CHAIR labels, bootstrap samples, or independent statistics are present.

Status: UNVERIFIED.

## C2 — visual-attention-ratio fading

Paper claim: visual attention ratio decreases during generation and hallucinated tokens cluster in low-VAR regions.

Paper production path: record layer-wise attention during long-form decoding, average the image-token ratio across layers, normalize token positions, and compare real and hallucinated tokens. The source anchors are main.tex lines 257-272.

Local evidence: no generated traces, VAR series, token labels, or statistical comparison is present.

Status: UNVERIFIED.

## C3 — theoretical complexity and generalization

Paper claim: cross-head inconsistency increases the Rademacher-complexity bound and weakens the generalization guarantee; consistent heads minimize the stated dispersion term.

Paper production path: instantiate the simplified Transformer function class under the stated norm and Lipschitz assumptions, verify Theorem 1 and Theorem 2, and audit the appendix derivation. The source anchors are main.tex lines 380-417, especially Theorem 1 at lines 384-398 and Theorem 2 at lines 401-417.

Local evidence: the theorem source is pinned, but no independent symbolic proof, assumption checker, or counterexample audit is included.

Status: UNVERIFIED.

## C4 — AFIP training-free intervention

Paper claim: AFIP applies top-k head selection, cross-head mean/variance correction, an eight-step historical visual-attention enhancement, and a text-versus-visual dynamic gate at textual-compilation layers.

Paper production path: the source defines pre-softmax scores in Eq. 1, mean/variance and the first correction in Eq. 2 and Eq. 6, the history window and retrieval in Eq. 4, Eq. 5, and Eq. 6-6, the gate in Eq. 7, the final modulation in Eq. 8, and the procedure in Algorithm 1. The source anchors are main.tex lines 282-378.

Local evidence: src/claim4_afip_formula_toy.py and outputs/claim4_afip_formula_toy/ exercise fixed three-head/four-image-token logits, an eight-step history, alpha 0.5, gamma 0.25, top_k 3, and tau 0.5. The active case has all gates enabled and the inactive control has all gates disabled and preserves the base logits. This checks arithmetic and control flow only; it does not instrument an MLLM or run the official implementation.

Status: TOY_SOURCE_FORMULA.

## C5 — CHAIR improvement

Paper claim: AFIP improves CHAIR on the 500-image COCO setup with up to 512 generated tokens. The source table reports, for LLaVA-1.5-7B, C_S 16.8, C_I 4.4, and precision 91.3 for AFIP versus HGAI C_S 24.6, C_I 6.4, and precision 86.8.

Paper production path: run each specified MLLM and intervention on the sampled MSCOCO 2014 validation images, generate captions, and compute sentence-level and object-level CHAIR against the object annotations. The source anchors are main.tex lines 423-450 and 1091-1100, plus tab/chair1.tex lines 5-70.

Local evidence: no model weights, COCO images/annotations, generated captions, CHAIR evaluator output, or 512-token run is present. The numbers above remain paper-reported source facts.

Status: UNVERIFIED.

## C6 — POPE accuracy

Paper claim: AFIP leads POPE accuracy for the Random, Popular, and Adversarial settings.

Paper production path: run binary object-existence questions with the specified model and intervention, enforce yes/no outputs, and compute accuracy and F1 for all three samplers. The source anchors are main.tex lines 423-442 and 1091-1100, plus tab/pope.tex lines 5-39 for LLaVA-1.5-7B. The table reports AFIP accuracy 90.77, 87.70, and 82.87 for the three settings in that block.

Local evidence: no POPE questions, model outputs, evaluator, or metric files are present.

Status: UNVERIFIED.

## Boundary

The deterministic toy is evidence for a finite implementation of selected AFIP equations, not evidence for hallucination reduction, model quality, theorem validity, or the paper's benchmark numbers. No claim is promoted to full reproduction.
