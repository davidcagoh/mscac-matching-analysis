# Cream Skimming and Information Design in Matching Markets

**Authors:** Gleb Romanyuk, Alex Smolin
**Venue:** AEJ: Microeconomics, 2019 (vol. 11 no. 2, 250–276)
**PDF:** `pdfs/romanyuk2019cream.pdf`

---

## Core Claim
In a continuous-time matching market with short-lived buyers and long-lived sellers, **full disclosure of buyer types leads to market failure**: sellers cream-skim by rejecting low-value matches too aggressively, imposing negative externalities on both sides. Partial information (Blackwell-garbled signals) can restore efficiency.

## Method
- Dynamic search model: buyers arrive at rate β, contact one randomly-chosen available seller, who accepts/rejects after observing a platform-designed signal about buyer type.
- Platform chooses a stationary information policy λ over signals; sellers Bayes-update and decide.
- Steady-state analysis: solve for acceptance rate α(y) and utilization ρ(y) as fixed point of flow equations.

## Results
- **Theorem 1 (homogeneous sellers):** A simple binary signal (accept/reject recommendation) implements any Pareto-efficient outcome. Information design fully restores efficiency.
- **Theorem 2 (heterogeneous sellers):** Censorship policies (pool attractive buyers, fully reveal less attractive ones) are constrained-efficient under mild density conditions.
- Full disclosure is suboptimal; sometimes strictly dominated by *less* information.

## Implementable Idea
"Recommendation systems" that pool buyer information and send only accept/reject signals can outperform full transparency. Mechanism is a *commitment to a signal structure*, not a temporal release.

## Relevance to This Project

**Intellectual cover, not subsumption.** Romanyuk–Smolin give the cleanest published statement of the "less information improves matching" principle. We can cite them as the canonical example of this phenomenon in dynamic markets — but their model is structurally different from ours:

| | Romanyuk–Smolin | This paper |
|--|----------------|------------|
| Time | Continuous, steady-state | Discrete, finite horizon |
| Players | Short-lived buyers, long-lived sellers | Students + projects, both finite |
| Mechanism | Signal garbling (Blackwell) | Visibility restriction + release |
| Friction | Cream-skimming externalities | Top-of-market collisions |
| Welfare | Steady-state surplus | Clearing time + stability cost |

What's borrowable: the *framing* of "less info → better outcomes" is now well-established with formal backing, so we don't need to defend the meta-claim in §1. What's not borrowable: their Bayesian-persuasion machinery doesn't translate cleanly to one-shot DA with edge-set restrictions.

Cite at: §1 (motivation), §5 (discussion of mechanism family).
