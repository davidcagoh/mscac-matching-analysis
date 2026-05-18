# Batching and Optimal Multi-stage Bipartite Allocations

**Authors:** Yiding Feng, Rad Niazadeh
**Venue:** arXiv 2211.16581 (Nov 2022), Microsoft Research / Chicago Booth working paper
**PDF:** `pdfs/feng2020batching.pdf`

---

## Core Claim
For **K-stage online bipartite matching** in adversarial settings, there is a tight competitive ratio of $(1 - (1 - 1/K)^K)$, improving the classical $(1 - 1/e)$ bound for the fully online case. Batching strictly helps; the more batches you allow (larger K, smaller batches), the worse the bound, monotonically converging to $1 - 1/e$.

## Method
- Adversarial online bipartite matching with K-stage arrivals.
- Convex-programming-based matching algorithm using polynomial regularizers with decreasing degrees.
- Multi-stage primal-dual analysis framework.
- Tight lower bound via explicit adversarial instance.

## Results
- $(1 - (1 - 1/K)^K)$-competitive algorithm for K-stage vertex-weighted b-matching; optimal.
- Extension to multi-stage configuration allocation (display ads).
- Motivation: in-stream video advertising, ride-hailing dispatch, food delivery — all benefit from batching.

## Implementable Idea
"Batching helps": a mathematically tight quantitative statement of how much better an online matching algorithm can do given some operational latency. Concrete tradeoff curve.

## Relevance to This Project

**Tangential. Algorithmic / competitive-ratio literature, not market-design or DA-style matching.**

What's adjacent:
- Same operational principle as BM-DA: deliberate batching of demand improves matching quality.
- Provides theoretical precedent that "fewer, larger batches dominate finer-grained online decisions" with a tight quantitative bound.

What's not transferable:
- Their setting: adversarial weights, no preferences, no strategic agents, ad-slot allocation. Worst-case competitive analysis.
- Our setting: stable matching under correlated preferences, strategic agents, finite-horizon DA, average-case behavior under generative model.
- Their bound is about "how much can online algorithms achieve vs. offline optimum"; ours is about clearing time and stability cost. Different welfare objects.

**Implication for v2:** cite once in §8 (related work) as "the algorithmic-CS analog of batching benefits in online matching" but don't lean on it for theorem statements. Mention as evidence that "batching helps" has formal backing across very different matching paradigms.

Cite at: §8 only.
