# Reproduction environment and boundary

## Allowed compute

- Local CPU.
- Local NVIDIA GTX 1050.
- No paid compute, remote workers, Hugging Face upgrades, or Hugging Face Jobs.

## Present locally

- Pinned arXiv PDF and source archive.
- Six-claim contract.
- Source/CPU feasibility summary for C1.
- Deterministic fixed-logit formula toy for C4.
- Toy raw inputs, protocol, outputs, and checksums.

## Missing for paper-scale claims

- LLaVA, Shikra, MiniGPT-4, and Qwen-VL checkpoints and compatible inference environments.
- The 500-image COCO 2014 validation subset and annotations.
- POPE question files and the exact benchmark evaluator.
- Attention-trace capture and CHAIR token-labeling pipeline.
- The official AFIP implementation and its dependency lock.
- Executed benchmark outputs, confidence intervals, ablations, and reproducible metric aggregation.

The missing layers are why C1-C3 and C5-C6 remain unverified. The local toy does not substitute for any of them.
