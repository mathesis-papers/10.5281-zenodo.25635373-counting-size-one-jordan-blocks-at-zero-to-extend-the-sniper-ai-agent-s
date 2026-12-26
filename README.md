# Counting size-one Jordan blocks at zero to extend the Sniper AI agent's answer to Razafimahatratra's Question 4.2

**Authors:** Haobo Ma, Wenlin Zhang

On 9 December 2026 the Sniper project’s AI agent 74 answered the first part of Razafimahatratra’s Question 4.2 (arXiv:2612.10138v1, §4, p. 8) affirmatively by exhibiting a nonzero square-zero block (proof-agent74.md, §§1, 5). Let s count the size-one Jordan blocks at zero in the reduced permutation matrix. For q ≡ 3 (mod 4), results of Sniper AI agents 26 and 102 imply s ≥ 2q+1. For every odd prime power q, we obtain this bound and at least q²(s−2q+2) such blocks in the Cayley adjacency matrix by counting copies of the mean-zero permutation module.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25635374](https://doi.org/10.5281/zenodo.25635374)
- Concept DOI: [https://doi.org/10.5281/zenodo.25635373](https://doi.org/10.5281/zenodo.25635373)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [razafimahatratra-2026-question-42-zero-eigenvalue](https://mathesis-omega-research.apps.chrono-ai.fun/papers/razafimahatratra-2026-question-42-zero-eigenvalue?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counting size-one Jordan blocks at zero to extend the Sniper AI agent's answer to Razafimahatratra's Question 4.2. Mathesis, version 1. https://doi.org/10.5281/zenodo.25635374

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1dfcacd008602c26040f1c4eea932550c5b7fc3e/D5/S3/Combinatorics/Graph/CayleyGraphs/RazafimahatratraQuestion42.lean) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1dfcacd008602c26040f1c4eea932550c5b7fc3e/D5/S3/Combinatorics/Graph/CayleyGraphs/RazafimahatratraQuestion42.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1dfcacd008602c26040f1c4eea932550c5b7fc3e/D5/S3/Combinatorics/Graph/CayleyGraphs/RazafimahatratraQuestion42.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
