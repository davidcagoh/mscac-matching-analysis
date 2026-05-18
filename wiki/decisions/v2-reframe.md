# Decision: v1 → v2 reframe → v2.1 narrow

**Date:** 2026-05-17
**Status:** decided — superseded by [`post-lit-review.md`](post-lit-review.md) on contribution claim; structural outline below is current.

---

## Decision (current — v2.1)

Rewrite the paper from a "diagnosis-first" structure to a **lens-first** structure: the contribution is the *analytical lens* (clearing time + stability cost under correlated project rankings), not the mechanism. The mechanism family — two-phase / batched multi-offer DA — is already published (Grenet, He & Kübler, JPE 2022) and deployed (Germany's DoSV system). We position our paper as **"when is BM-DA worth its stability cost, parameterized by observable market characteristics?"**

## Evolution of the framing

- **v1 (the existing draft):** Diagnosis-first. Prove correlated rankings cause Θ(n) clearing; propose two-phase mechanism in §5 as remedy. Failed because (a) Θ(n) proof requires identical top-prefixes, not just correlation; (b) §5 mechanism proof was a sketch; (c) stability cost ignored.
- **v2 (mid-session outline, pre-lit):** Mechanism-first. Lead with the two-phase mechanism as the contribution, build analytical machinery in §3–§4 to defend it, add stability-cost analysis to §5. Failed when literature read revealed Grenet et al. already published the mechanism.
- **v2.1 (current, post-lit):** Lens-first. Mechanism is cited, not claimed. Contribution is the parameterized characterization of *when* such mechanisms pay for themselves.

## Why this trajectory

Re-reading v1, the original trajectory was clear:

1. **Lived observation.** MScAC internship clearing dragged out under correlated preferences and resume pre-screening. Real grievance.
2. **Reach for known framework.** DA / matching theory is the obvious lens. Classical DA literature optimizes stability, not time, so the author invented "clearing time" as the metric.
3. **Framing trap.** Once clearing time is the metric, theorems need to be proved about it. The cleanest theorems (Θ(n)) require *identical* top-ℓ prefixes; the story only motivates *correlation*. The gap got papered over in prose.
4. **Mechanism as the destination, but treated as appendix.** The two-phase proposal was in §5 with a sketch proof. The first four sections did scaffold work for a punchline that didn't earn the analytical attention.
5. **Simulation as backup, not check.** Sims were added to plug gaps the theorems wouldn't close; the sims themselves had a strict-lock-in bug (see `../../BUG_REPORT.md`).

v2 fixed (1)–(5) by leading with the mechanism. v2.1 fixes the further problem that the mechanism isn't ours.

## What v2.1 changes (relative to v2 outline)

| Section | v2 outline (pre-lit) | v2.1 (post-lit) |
|---------|---------------------|-----------------|
| §1 Motivation | "Here is our novel two-phase mechanism" | "BM-DA exists (Grenet et al.) and is deployed. We ask: when is it worth its stability cost under correlated project rankings? MScAC vignette as motivating example." |
| §2 Model | Mallows-φ + overlap q | **Lee 2017's common+private cardinal utilities for §1–§2 interpretation; Mallows-φ for §3 tractability with explicit mapping.** Application overlap q kept. |
| §3 Collision regime | Bound clearing time in φ | **Same — Mallows-φ clearing-time theorem. Novel result; nobody in the read literature does this.** |
| §4 Pre-screening | Reframe shadow candidates as correlation amplifier | Same. |
| §5 Mechanism | "Three claims: feasibility, clearing time, stability cost" with our visibility-throttle as the mechanism | **Take BM-DA (Grenet et al.) as the canonical mechanism. Cite our visibility-throttle as a variant. Stability-cost theorem under Fernandez–Rudov–Yariv 2022's BNE framework — *this is now the load-bearing contribution*.** |
| §6 Simulation | Sweep (φ, q, f) | Sweep (φ, q, batching-day). Compare standard DA / BM-DA / visibility-throttle variant. **Two outputs**: clearing time and blocking-pair count at termination. |
| §7 Discussion | When throttling helps | Same — but framed as "should MScAC adopt BM-DA?" |
| §8 Related work | New section | Grenet–He–Kübler centerpiece; Fernandez–Rudov–Yariv for stability framework; Romanyuk–Smolin and Ostrovsky–Schwarz for info-design context; Kanoria–Sabán and Arnosti–Johari–Kanoria as decentralized analogs; Lee 2017 for model justification; Cai–Thomas, Ashlagi–Kanoria–Leshno for large-market foundations. |

## Consequences

- **Mechanism is cited, not invented.** Removes the largest defensibility risk from v1 / v2.
- **Stability cost is now the load-bearing theorem.** v2 §5 must produce a quantitative bound on expected blocking pairs at the Phase-I trigger as a function of (φ, q, batching-day). Fernandez–Rudov–Yariv 2022 provides the BNE framework; we extend.
- **Clearing-time theorem in §3 is the secondary contribution.** Mallows-φ bound under correlated rankings is novel as far as the read literature shows.
- **The MScAC story is preserved as motivating example, not centerpiece.** Operational recommendations stay in §7.
- **No new mechanism design.** Saves a lot of writing time; the contribution is purely analytical.

## Open after this decision

- **Coupling for "no worse clearing time" theorem.** v1's Theorem was sketch-only. In v2.1 this is downgraded from theorem to simulation result, comparing standard DA / BM-DA / visibility-throttle on (φ, q, batching-day) sweeps. If a clean coupling exists, promote to theorem; otherwise leave as empirical.
- **Precise stability-cost metric.** Expected number of blocking pairs at the trigger moment? Welfare loss vs. full-info stable match? Expected regret per agent? Decision needed before §5 drafting.
- **§2 model split.** Lee 2017 for interpretation, Mallows-φ for theorems — but write the mapping explicitly so reviewers don't think we're being slippery.
