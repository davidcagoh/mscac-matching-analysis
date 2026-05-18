# Information Disclosure and Unraveling in Matching Markets

**Authors:** Michael Ostrovsky, Michael Schwarz
**Venue:** AEJ: Microeconomics, 2010 (vol. 2 no. 2, 34–63)
**PDF:** `pdfs/ostrovsky2010information.pdf`

---

## Core Claim
Labor-market intermediaries (schools, certification programs) routinely suppress information about candidates (grade inflation, withheld class ranks, noisy transcripts). The paper shows this is rational: there is a unique "balanced" amount of information schools disclose in equilibrium that maximizes average placement, and disclosing more triggers market unraveling (early contracting before full information is realized).

## Method
- Static model: schools commit to transcript noise structure F(â|a); employers Bayes-update; matching is assortative on expected ability.
- Dynamic model: information arrives over time; schools and employers choose when to contract.
- Equilibrium concept: schools maximize expected placement of their alumni.

## Results
- **Balanced disclosure theorem (static):** there is a unique level of transcript informativeness that maximizes placement; schools individually prefer this level even though it's strictly less than full disclosure.
- **No-unraveling characterization (dynamic):** if schools disclose the balanced amount, students and employers do not find early contracting profitable. If they disclose more, unraveling occurs.

## Implementable Idea
"Less informative transcripts can be in everyone's interest." Mechanism is *information garbling by the intermediary*. Concrete: forced-curve grading, withheld class rank, A/A− grade inflation.

## Relevance to This Project

**Foundational citation for the meta-principle, not a competing mechanism.**

What's similar:
- Both argue suppressing information helps matching markets.
- Both treat information as a design variable.

What's different:
- **Who throttles.** They: the *school* (sender side) chooses what information employers see. We: the *platform* chooses what information projects see during DA.
- **Information lever.** They: garbling / noise injection (transcript informativeness). We: temporal release on the visibility graph.
- **Welfare metric.** They: average placement quality (avoiding unraveling). We: clearing time + stability cost.
- **Setting.** They: decentralized matching with strategic early contracting. We: centralized DA with synchronous proposals.

Most useful for our paper as the citation that establishes "information suppression in matching is a serious, well-studied lever, going back at least to 2010." Sets up our §1 framing without doing our work for us.

Cite at: §1 (history of information design in matching), §8 (related work).
