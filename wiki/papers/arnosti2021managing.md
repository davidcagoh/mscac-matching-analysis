# Managing Congestion in Matching Markets

**Authors:** Nick Arnosti, Ramesh Johari, Yash Kanoria
**Venue:** Manufacturing & Service Operations Management, 2021
**PDF:** `pdfs/arnosti2021managing.pdf`

---

## Core Claim
In **decentralized** online matching platforms (Airbnb, Upwork, OkCupid), participants face costly application + costly screening + uncertain availability. Equilibrium falls into one of two regimes: **screening-limited** (low app costs → employers screen wastefully → some exit) or **application-limited** (low screening → applicant tragedy of commons). Simple platform interventions — application limits, application fees, or platform-set wages — can substantially improve welfare.

## Method
- Stochastic game-theoretic model with applicants and employers; both pay costs to search/screen.
- Mean-field large-market limit, justified by a novel stochastic contraction argument.
- Equilibrium uniqueness and welfare characterization.
- Compares three interventions: application caps, application fees, market-wide wages.

## Results
- **Regime characterization:** screening-limited vs application-limited; explicit welfare expressions for each side in each regime.
- **Application limits help:** in screening-limited markets, an application cap simultaneously benefits both sides; in application-limited markets, it benefits applicants.
- **Equivalence (Theorem 6):** raising application costs is equivalent (from the employer's perspective) to imposing an application limit.
- **Wage-setting:** a platform-controlled wage can recover the same aggregate welfare as any application limit, though application limits may produce better applicant outcomes.
- **Mean field justified rigorously** — separate methodological contribution.

## Implementable Idea
"Application limits" as a congestion-management lever. Concrete: cap the number of applications per applicant per period; if infeasible, charge fees, or set platform-wide prices.

## Relevance to This Project

**Citation neighbour, not competitor. Validates the "congestion in matching is a welfare-relevant phenomenon worth platform intervention" framing — but operates in decentralized markets, not centralized DA.**

What's similar:
- Both treat congestion in matching as a first-class welfare object.
- Both ask "what platform-side lever can reduce congestion?"
- Both produce regime-conditional recommendations (interventions help in some parameter regimes, not all).

What's structurally different:
| | Arnosti–Johari–Kanoria | This paper |
|--|------------------------|------------|
| Centralization | Decentralized search | Centralized DA |
| Friction | Costly application + screening + availability uncertainty | Top-of-market collisions under correlated rankings |
| Lever | Application limits, fees, wages | Visibility throttling with trigger |
| Metric | Mean-field steady-state welfare | Clearing time + stability cost |
| Time | Continuous, asynchronous | Discrete, finite-horizon, synchronous |

**Key for our verdict:** they do *not* use clearing time as a metric, despite "congestion" being the title. Their welfare object is steady-state utility under mean-field equilibrium. This means our clearing-time metric remains genuinely distinct from their welfare object — confirming the NARROW verdict.

Cite at: §1 (congestion in matching as established concern), §7 (discussion — alternative congestion levers for the decentralized analog), §8 (related work).

## Adjacent References to Follow
- Fradkin 2018 (Airbnb empirical), Horton 2019 (oDesk empirical) — congestion empirics
- Halaburda et al. 2017 — restricting choice
- Coles, Kushnir, Niederle (2010, 2013) — preference signaling
- Moen, Mortensen, Pissarides — directed search foundations
