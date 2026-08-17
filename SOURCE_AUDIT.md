# AFIP source audit

## Pinned artifacts

The local source artifacts are the arXiv 2605.24602v1 PDF and source archive:

| Artifact | SHA-256 |
| --- | --- |
| evidence/source/arxiv-2605.24602.pdf | a11ab032f086aabda3ddb62673dc6e589d29301ccb13dd73e995768e9b185898 |
| evidence/source/arxiv-2605.24602.tar.gz | 97fe3f3d8b2930beea25e2aeb7aa213bbab5bd040a394c95834aee5f433dc4cc |

The archive contains 39 members: 35 regular files and 4 directory entries. No regular member has an executable mode. The archive metadata file 00README.json says TeX Live 2025 and pdflatex.

## Source member pins

Selected source members used for the claim audit are pinned below:

| Member | SHA-256 |
| --- | --- |
| 00README.json | d1f6b1a71c9accb812ec5121d1fff7910c025ca7bb201948bacdb40941bc14e5 |
| main.tex | 7f83e2bd959dc44f20e6b2627f979557c2f58a68cf181c77846521e549c1225c |
| ref.bib | b0c9dcd80552df9177a370cb8eec06bd3ba9bd7f539dd7774c52236770c6d200 |
| tab/chair1.tex | d122c2f81fc9bd6b0d23f474f539b9fa82483adbb61007ade0107c2fab20cde2 |
| tab/pope.tex | e8bc6bde664fb20d45f78fb4aa455dc4b2418c4208a65d03e632ba45bbbdb9d7 |
| tab/layers.tex | 9f2b6da0469d756060da40894b762f7b26ffbb04a63749ce3edce702b1f98373 |
| tab/ablation_appendix.tex | 317e649ffa3c6a4c29da4406b0b4bc2c112abd5ff6e033044adad35448273828 |

The complete archive remains available locally; the archive hash and member-count checks are enforced by verify_final.py.

## Paper production path

The source records five model families, LLaVA-1.5 at 7B and 13B, Shikra-7B, MiniGPT-4-7B, and Qwen-VL. The main experiment uses CHAIR for long-form captions and POPE for binary object-existence questions. The source also includes the theorem statements, attention intervention algorithm, layer ablations, component ablations, and token-length studies.

The cited official implementation is https://github.com/MIKUZ12/AFIP. It was not treated as local evidence in this audit because its code, weights, datasets, and executed outputs are not present in this repository.
