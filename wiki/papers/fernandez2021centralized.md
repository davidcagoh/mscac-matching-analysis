# Centralized Matching with Incomplete Information

**Authors:** Marcelo Ariel Fernandez, Kirill Rudov, Leeat Yariv
**Venue:** AER: Insights, 2022 (vol. 4 no. 1, 18–33)
**PDF:** `pdfs/fernandez2021centralized.pdf`

---

## Core Claim
Many canonical complete-information results for centralized DA mechanisms are **fragile** to small uncertainty about others' preferences. Even a vanishing fraction of market participants can be added so that stability features break down in equilibrium and a large fraction of participants are affected.

## Method
- Model: state-contingent matching economy. Firms know the state; workers know only their own utilities. Bayesian Nash equilibrium in weakly undominated strategies.
- Focus on firm-proposing DA.
- Sequential Preference Condition (SPC) and SPC* — restrictions on preferences guaranteeing unique stable matching.
- Constructs explicit examples where incomplete info breaks stability of DA outcomes.

## Results
- **Prop 0:** Any economy admits a BNE implementing the unique complete-info stable outcome.
- **Props 1, 2:** Under SPC* / assortative preferences, equilibria implementing ex post stable outcomes always exist; in some classes they are unique.
- **Props 3, 4:** However, even complete-info versions of such economies are **fragile**: maintaining singleton cores, a vanishing fraction of new participants can be added so equilibria implement unstable outcomes affecting a large fraction of participants.
- Cautions empirical-matching-markets literature that uses stability as an identifying assumption: small information failures invalidate the assumption.

## Implementable Idea
Negative result. Use as a caution: "DA + incomplete info ⇏ stable outcomes," even in markets that look well-behaved under complete info.

## Relevance to This Project

**Provides the published framework for our §5 stability-cost analysis.**

What's directly useful:
- Their machinery (state-contingent economies, BNE in weakly undominated strategies, SPC condition) is the right formalism for asking "what is the expected number of blocking pairs at the Phase-I trigger moment, given that projects act under incomplete information about other projects' rankings?"
- Their negative results are exactly the warning our paper needs to make explicit: throttling visibility *is* injecting incomplete information, and we should expect some instability.
- They study firm-proposing DA — which is also our convention. Direct fit.

What's not in their paper:
- No two-phase or staged-information mechanism is studied.
- No clearing-time analysis.
- No quantification of *how much* instability arises as a function of how much information is hidden — they show fragility exists, not how to bound it.

**Implication:** the v2 §5 stability-cost contribution is *quantifying* what Fernandez–Rudov–Yariv show *exists qualitatively*. That's a defensible incremental contribution: "Fernandez et al. show DA + incomplete info can be unstable in general; we bound the instability as a function of the Phase-I duration under correlated rankings."

Cite at: §5 (the central citation for the stability-cost framework), §1 (motivating why stability cost needs to be analyzed at all).

## Adjacent References to Follow
- Ehlers and Massó 2007 — singleton cores + truthful preference revelation
- Liu et al. 2014 / Liu 2020 — stability notions for incomplete-info matching with transfers
- Bikhchandani 2017 — similar without transfers
- Roth and Rothblum 1999 — optimal truncation strategies under incomplete info
