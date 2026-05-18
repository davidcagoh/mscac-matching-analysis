# MScAC Matching Analysis — Wiki

Working notes for a paper on clearing time in correlated matching markets, motivated by friction observed in the MScAC internship matching process.

**Last updated:** 2026-05-17 (session 3 — sim/ rewrite, §6–§8 drafted, MScAC memo + one-pager, repo tidied)

---

## Contents

### Paper
- `../main.tex` — current draft ("Liquidity and Clearing Times in Correlated Matching Markets")
- `../README.md` — repo-level overview
- `../BUG_REPORT.md` — record of simulation bugs found and fixed

### Wiki
- [`learnings.md`](learnings.md) — confirmed facts, open questions, ruled-out directions
- [`decisions/v2-reframe.md`](decisions/v2-reframe.md) — why we're rewriting from diagnosis-first to mechanism-first
- [`papers/`](papers/) — summaries of related work
- [`papers/pdfs/`](papers/pdfs/) — raw PDFs (gitignored)

### Papers (summaries)

| Bibkey | Title | PDF | Summary |
|--------|-------|-----|---------|
| `grenet2022preference` | Preference Discovery in University Admissions (Grenet, He, Kübler 2022) | ✅ | [summary](papers/grenet2022preference.md) — **load-bearing** |
| `kanoria2020facilitating` | Facilitating the Search for Partners on Matching Platforms (Kanoria, Sabán 2020) | ✅ | [summary](papers/kanoria2020facilitating.md) |
| `romanyuk2019cream` | Cream Skimming and Information Design in Matching Markets (Romanyuk, Smolin 2019) | ✅ | [summary](papers/romanyuk2019cream.md) |
| `ostrovsky2010information` | Information Disclosure and Unraveling in Matching Markets (Ostrovsky, Schwarz 2010) | ✅ | [summary](papers/ostrovsky2010information.md) |
| `fernandez2021centralized` | Centralized Matching with Incomplete Information (Fernandez, Rudov, Yariv 2022) | ✅ | [summary](papers/fernandez2021centralized.md) |
| `arnosti2021managing` | Managing Congestion in Matching Markets (Arnosti, Johari, Kanoria 2021) | ✅ | [summary](papers/arnosti2021managing.md) |
| `lee2017incentive` | Incentive Compatibility of Large Centralized Matching Markets (Lee 2017) | ✅ | [summary](papers/lee2017incentive.md) |
| `feng2020batching` | Batching and Optimal Multi-Stage Bipartite Allocations (Feng, Niazadeh 2022) | ✅ | [summary](papers/feng2020batching.md) |
| 10 supporting in-hand papers | foundations + secondary refs | ✅ | _pending summaries — not blocking_ |
| 1 textbook | `echenique2023online` | — | reference only |

See also: [`decisions/post-lit-review.md`](decisions/post-lit-review.md) — the gating decision that depends on reading the top-3 papers above.

---

## Current Status

- v1 of the paper (`main.tex`) is a first-pass theoretical sketch with over-claimed theorems and a sketch-only mechanism proof. See `decisions/v2-reframe.md`.
- v2 §1 and §2 drafted directly into `main.tex` — Mallows-$\phi$ generative model replaces vague "highly correlated rankings", `references.bib` now exists with a 12-paper seed.
- Literature sweep: seed bib expanded to 20 entries, 19/20 verified via Semantic Scholar (one textbook not indexed). Forward-cite sweep complete (`forward_cites_report.md`, 8437 raw citations). 5 PDFs auto-fetched from arXiv; 15 listed in `papers/_to_fetch.md` for manual fetch from UofT library / publisher OA.
- **Verdict FIRM: NARROW.** All three gate papers read (Kanoria–Sabán, Fernandez–Rudov–Yariv, Arnosti–Johari–Kanoria). Grenet–He–Kübler (JPE 2022) publish the mechanism family (BM-DA, deployed in Germany). Contribution narrows to: clearing-time + stability-cost analysis under project-side correlated rankings, parameterized by Mallows-φ or Lee 2017's common+private cardinal utilities. See `decisions/post-lit-review.md`.
- **`main.tex` rewritten end-to-end under FIRM NARROW** (14 pages with §6–§8 added in session 3, builds clean):
  - §1 acknowledges BM-DA upfront and states three contributions.
  - §2 adopts Lee's common+private utilities as interpretive model, Mallows-φ for tractability, explicit mapping.
  - §3 new `Prop:mallows-clearing` lower bound keyed off prefix-agreement length ℓ(φ,γ); v1 Θ(n) overclaim removed.
  - §4 shadow candidates restated as correlation amplifier that lowers effective φ.
  - §5 BM-DA cited as canonical mechanism (Grenet et al.); v1 "no worse clearing time" theorem demoted to `Conjecture:bm-da-clearing`; new `Prop:stability-cost` under Fernandez–Rudov–Yariv's BNE framework as the load-bearing contribution.
- Session 3: clean `sim/` package built from scratch (Mallows sampler, market gen, project-proposing DA one-shot, BM-DA(T,K), blocking-pair counter, (φ,q,T) sweep, figures). 2250-trial sweep complete; v2 figures wired into §3 and §6. Headline: BM-DA cuts blocking pairs by ~35% at φ=0.1 (correlated regime), no benefit at φ=0.9 — exactly the parameter region §1 predicted. §7 (MScAC recommendation, 4-step plan) and §8 (related work organised into four threads) drafted in same session.
- Session 3 (cont): repo tidied — `archive/` (v1 notebook, bug report, one-time research outputs), `scripts/` (forward-cite, verify-refs), build artifacts deleted. README rewritten with audience split.
- Session 3 (cont): **operational deliverables created.** `MSCAC_MEMO.md` (~3 pages, restructured around stakeholders — students/companies/MScAC-staff get their own subsections) and `MSCAC_ONEPAGER.html` + `.pdf` (single-page A4, two-column, headline numbers, inline SVG timeline diagram, ask box). These are what MScAC staff would actually see; the paper is technical backing.
- **Framing pivot acknowledged in §6 and learnings:** BM-DA does NOT reduce round-count clearing time in the simulation (Conjecture:bm-da-clearing actively contradicted). Speed argument for MScAC is wall-clock via synchronization, not fewer rounds. Memo and one-pager frame it honestly.
- Next: depend on MScAC engagement. (1) Send the one-pager to MScAC staff and request a scoping conversation. (2) Ask for anonymized data from past 2–3 cycles to calibrate $\phi$ empirically. (3) Pressure-test slow-companies framing with 1–2 partner companies. Theory work (rate result for Prop:stability-cost, two-sided Mallows, shadow-candidate port to `sim/`) is parked until empirical engagement opens up.
