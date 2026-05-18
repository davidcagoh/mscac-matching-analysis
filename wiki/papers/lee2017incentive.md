# Incentive Compatibility of Large Centralized Matching Markets

**Authors:** SangMok Lee
**Venue:** Review of Economic Studies, 2017 (vol. 84 no. 1, 444–463)
**PDF:** `pdfs/lee2017incentive.pdf`

---

## Core Claim
In large two-sided matching markets, **most agents have vanishingly small incentives to manipulate stable matching mechanisms**, even under correlated preferences. The result holds in one-to-one matching and extends (with truncation + capacity manipulations) to many-to-one matching.

## Method
- **Random cardinal utilities** decomposed into common values (vertical preferences — top-tier vs. bottom-tier) and private values (horizontal, idiosyncratic).
- Large-market asymptotic analysis.
- Compares to prior approaches (Roth–Peranson 1999, Immorlica–Mahdian 2005, Kojima–Pathak 2009) that assume **short preference lists**; argues that assumption is inconsistent with observed NRMP behavior (similar preferences, low vacancy rates).
- ε-Nash equilibrium concept where most agents truthfully report.

## Results
- **Theorem 1:** In large one-to-one matching, agents' utility gap between best and worst stable partner shrinks; manipulation gain bounded by this gap.
- **Theorem 2:** ε-Nash equilibrium in which most participants report truthfully.
- **Theorems 3, 4:** Extension to many-to-one with truncation + capacity manipulations.

## Implementable Idea
Cardinal-utility model with common+private decomposition: $U_{f,w} = U(C_w, \zeta_{f,w})$ and $V_{f,w} = V(C_f, \eta_{f,w})$, where $C$ is common value (vertical), $\zeta, \eta$ are private (horizontal).

## Relevance to This Project

**Lee's preference model is closer to ours than Mallows-φ is. Worth considering as the §2 parameterization.**

What's structurally aligned:
- Lee's *common values* are exactly what our paper attributes to "resume transparency causing project rankings to correlate" — both sides agree on a vertical ranking induced by observable signals.
- His *private values* are the idiosyncratic project–student fit that decorrelation interventions are trying to expose.
- His large-market asymptotic is the right regime for the MScAC argument (hundreds of students, dozens of projects).

What's different:
- Lee asks about **incentive compatibility** (truth-telling). We ask about **clearing time** and **stability cost**. Orthogonal welfare objects.
- Lee assumes the matching itself completes; he doesn't analyze how long DA rounds take.

**Implication for v2 §2:** consider replacing the Mallows-φ generative model with Lee's common+private cardinal utility model. Advantages: closer to canonical matching theory, more natural mapping to MScAC intuition ("common value = market consensus driven by resume transparency"). Tradeoff: Mallows-φ gives cleaner closed-form clearing-time bounds; cardinal utilities don't.

A reasonable v2 compromise: use Lee's framework as the **interpretive** model in §1–§2, and Mallows-φ as the **tractable** model for §3 theorems, noting the mapping.

Cite at: §2 (model justification — closest published precedent for the kind of preference structure we want), §3 (alternative to Mallows; we use Mallows for tractability).

## Adjacent References to Follow
- Roth and Peranson 1999, Immorlica–Mahdian 2005, Kojima–Pathak 2009 — all argue large-market manipulation vanishes but under "short list" assumption
- Demange et al. 1987 — Rural Hospital Theorem (unmatched agents cannot manipulate effectively)
- Agarwal 2015 — NRMP preferences are similar (motivates abandoning the short-list assumption)
