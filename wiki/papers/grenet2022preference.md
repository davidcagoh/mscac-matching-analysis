# Preference Discovery in University Admissions: The Case for Dynamic Multioffer Mechanisms

**Authors:** Julien Grenet, YingHua He, Dorothea Kübler
**Venue:** Journal of Political Economy, 2022 (vol. 130 no. 6, 1427–)
**PDF:** `pdfs/grenet2022preference.pdf`

---

## Core Claim
The standard assumption that agents have full information on their *own* preferences is empirically false in university admissions. A **dynamic multioffer mechanism** that lets students hold multiple offers (and learn from them) before finalizing rankings **dominates standard single-shot DA** on welfare grounds. Specifically, a **Batched Multi-Offer DA (BM-DA)** mechanism that batches early offers on a predetermined day dominates both standard DA and naive M-DA.

## Method
- **Empirical:** Quasi-experiment exploiting random arrival of admission offers in Germany's DoSV procedure (an in-production two-phase admissions system: 34-day real-time multioffer phase, then single-offer DA). Data on 21,711 students, 2015–16.
- **Theoretical:** Model students with costly preference discovery; they apply, observe offers, then choose what to invest learning costs in.
- **Simulation:** Compare DA / M-DA / BM-DA on the same German data.

## Results
- Early offers raise acceptance probability by 8.7 pp (27.9% relative increase); the *first* early offer raises it by 11.8 pp (38.3%).
- Effect not explained by ranking signals, pessimism, head-start, or algorithm dislike — survey evidence supports preference-discovery interpretation.
- **BM-DA dominates standard DA** in the simulation: 72.2% of students better off, 20.8% worse off.
- BM-DA dominates naive M-DA by 41.7% vs 37.1%.
- Notable side observation: **the project-proposing GS is what enables multioffer mechanisms** — student-proposing would let students withdraw, breaking the multioffer logic.

## Implementable Idea
**Batched Multi-Offer DA**: run program-proposing GS until a predetermined batching day; on that day, students see all early offers simultaneously; they can keep, drop, or wait; remaining seats filled by a final single-offer GS phase. Production-tested in Germany's DoSV system.

## Relevance to This Project

**This is the closest published kin to our v2 §5 mechanism, and it changes the contribution claim.**

What's similar:
- Two-phase structure (real-time multioffer phase → final single-offer phase).
- Both rely on **program-proposing** GS (Grenet et al. explicitly note this and so do we).
- Both argue dynamic mechanisms dominate static DA.

What's different:
- **Motivation.** They: students don't know their own preferences (preference discovery). We: projects have correlated rankings causing collisions (preference *correlation* across projects). Different microfoundation, different population.
- **Welfare metric.** They: ex-ante student welfare via better match quality after learning. We: clearing time + stability cost.
- **Phase transition.** Theirs: predetermined calendar date. Ours: information-state-driven exhaustion trigger.
- **Mechanism object.** Theirs: temporal batching of offers. Ours: visibility-graph throttling on resume access.

### Implication for v2

**The "novel mechanism" framing of v1 §5 is no longer defensible.** Two-phase / multi-offer DA mechanisms exist, are deployed in Germany, and were JPE-published in 2022. The post-lit-review verdict must be **narrow**, not **proceed**.

The defensible v2 contribution narrows to:
1. **Clearing time as a welfare metric** for two-phase DA — Grenet et al. don't analyze it.
2. **Stability cost** of phase-I matches under correlated project rankings — Grenet et al. don't analyze it.
3. **Preference correlation on the project side as the trigger** for needing such mechanisms — orthogonal to Grenet et al.'s student-side preference-uncertainty motivation.
4. **The (φ, q) Mallows analysis** showing when correlation is severe enough to warrant the throttling cost.

Cite at: §1 (motivation, explicit acknowledgement of BM-DA), §5 (position our mechanism as a variant motivated by correlation rather than preference discovery), §7 (discussion). Probably also rerun our simulation against BM-DA, not just full DA, as the baseline.

## Adjacent References to Follow
- Bó and Hakimov 2018, 2020 — dynamic DA variants
- Haeringer and Iehlé 2021 — France's multi-period admissions (2009–2017), another deployed variant
- Echenique, Wilson, Yariv 2016 — dynamic DA theory
- Klijn, Pais, Vorsatz 2019 — iterative DA
- Gong and Liang 2020 — dynamic matching mechanism for college admissions
- Narita 2018 — preferences are not invariant across rounds (NYC school choice)
