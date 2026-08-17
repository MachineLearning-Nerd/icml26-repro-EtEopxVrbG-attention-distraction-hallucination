# AFIP audit report

## Final verdict

INCONCLUSIVE_SCOPED_TO_SOURCE_AND_BOUNDED_TOY

publication_allowed: false

The repository preserves the source and claim contract and independently executes only a bounded formula/control-flow toy. It does not reproduce the paper's multimodal models, datasets, intervention runtime, theorem proof, CHAIR metrics, or POPE metrics.

## Claim outcomes

| Claim | Outcome | Evidence |
| --- | --- | --- |
| C1 | UNVERIFIED | Pinned source and source-audit summary; no attention traces or CHAIR labels |
| C2 | UNVERIFIED | Pinned source; no VAR traces or token-level comparisons |
| C3 | UNVERIFIED | Pinned theorem source; no independent proof audit |
| C4 | TOY_SOURCE_FORMULA | Three-head/four-token fixed-logit toy, eight-step history, active and inactive gate controls |
| C5 | UNVERIFIED | Paper table only; no COCO, model, captions, or CHAIR evaluator |
| C6 | UNVERIFIED | Paper table only; no POPE questions, outputs, or evaluator |

## Completed checks

- Source PDF and archive hashes are pinned.
- Archive member count and executable-mode audit are recorded.
- Source anchors for every claim and the toy are recorded.
- The toy's active and inactive controls are independently checked.
- The public repository is main-only after cleanup.
- The final dossier is manifest-pinned and checked by verify_final.py.

No external judge score, author endorsement, or full-paper reproduction is claimed.
