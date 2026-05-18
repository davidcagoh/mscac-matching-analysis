# Facilitating the Search for Partners on Matching Platforms

**Authors:** Yashodhan Kanoria, Daniela Sabán
**Venue:** Management Science, 2020
**PDF:** `pdfs/kanoria2020facilitating.pdf`

---

## Core Claim
In a dynamic two-sided search-and-matching platform with **costly screening** and **idiosyncratic preferences**, the platform can mitigate wasted search effort via two interventions:
1. **Block one side from proposing** (force the short side to initiate, as Bumble does).
2. **Hide quality information** from agents when there is vertical differentiation.

In unbalanced markets these interventions improve welfare; in markets with vertical differentiation, they can produce Pareto improvements even as screening costs vanish.

## Method
- Continuous-time fluid model: agents arrive, can choose to screen (pay cost to learn idiosyncratic value), propose, accept/reject.
- Evolutionarily stable stationary equilibrium concept.
- Two settings: no vertical differentiation, then with vertical differentiation (two quality levels on the long side).
- Compares no-intervention equilibrium against constrained-efficient (planner) solution and against platform-intervention equilibria.

## Results
- **Three screening regimes** under no intervention: small costs → one side screens and proposes, other screens and accepts/rejects; medium → one side proposes without screening; large → both propose without screening.
- **Receivers are over-selective in equilibrium** because they don't internalize the externality on proposers — this is the core inefficiency.
- **Unbalanced markets**: long side wastes effort proposing into rejections; blocking them from proposing helps.
- **Vertical differentiation**: "reachers" (employers waiting for high workers) overrepresented in steady state; hiding quality forces them to engage with low workers, improving welfare.

## Implementable Idea
Two specific platform interventions: (a) one-sided proposing rules (Bumble-style), (b) quality-information hiding (dating-platform Elo-score concealment). Both target search-effort waste from over-selectivity.

## Relevance to This Project

**Same family, different setting. Does NOT subsume our clearing-time claim.**

What's similar:
- "Less information can improve matching outcomes" as a meta-principle (shared with Romanyuk–Smolin and Ostrovsky–Schwarz).
- Platform design as the lever.
- Welfare framing as the objective.

What's structurally different:
| | Kanoria–Sabán | This paper |
|--|---------------|------------|
| Time | Continuous, steady-state | Discrete, finite-horizon |
| Centralization | Decentralized search | Centralized DA |
| Preferences | Idiosyncratic, costly to discover | Correlated across projects, known to projects |
| Friction | Costly screening | Top-of-market collisions |
| Lever | Proposing-side restriction + info hiding | Visibility-graph throttling with trigger |
| Metric | Steady-state welfare | Clearing time + stability cost |

The information-hiding result is conceptually closest to our visibility throttling, but it operates on a fundamentally different friction (over-selectivity under costly screening, not collision under correlated rankings) and in a fundamentally different mechanism family (decentralized search, not centralized DA).

**Implication for v2 verdict:** unchanged. Kanoria–Sabán is a strong citation neighbour but not a subsumption. The NARROW verdict (per `decisions/post-lit-review.md`) stands.

Cite at: §1 (information-hiding precedent in dynamic markets), §8 (related work — closest decentralized analog).

## Adjacent References to Follow

From their §1.1:
- Halaburda et al. 2017 — restricting choice as a lever
- Arnosti, Johari, Kanoria 2015 — limiting applications (precursor to arnosti2021managing)
- Allon et al. 2012 — grouping similar sellers
- Chade et al. 2017 — matching + search survey
- Banerjee et al. 2015 / 2016 — dynamic centralized matching
