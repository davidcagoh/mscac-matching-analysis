# Decision: Post-Literature-Review Verdict on v2

**Date:** 2026-05-17
**Status:** **FIRM**. All three verdict-gate papers read (Kanoria–Sabán, Fernandez–Rudov–Yariv, Arnosti–Johari–Kanoria). Plus Romanyuk–Smolin, Ostrovsky–Schwarz, Grenet–He–Kübler, Lee, Feng–Niazadeh. Direction is final pending only minor confirmation from remaining secondary reads.

---

## Decision: **NARROW**

The v1 / v2-as-outlined claim of a "novel two-phase information-throttling mechanism" is **not defensible**. Grenet, He & Kübler (JPE 2022) publish exactly that mechanism family — Batched Multi-Offer Deferred Acceptance (BM-DA) — including a deployed real-world instance (Germany's DoSV system, in production since at least 2015). They show BM-DA dominates standard DA on welfare grounds in both theory and a large-scale simulation calibrated to German admissions data.

The contribution must narrow to what Grenet et al. (and Romanyuk–Smolin, Ostrovsky–Schwarz) *don't* do:

1. **Clearing time as a welfare metric** for two-phase / multi-offer DA mechanisms. None of the published work analyzes this. The MScAC narrative — clearing-window stress on participants — is genuinely missing from the literature.
2. **Stability cost** of Phase-I matches with respect to full preferences. Grenet et al. discuss welfare but not blocking-pair count at the trigger moment.
3. **Project-side preference correlation as the trigger condition.** Grenet et al.'s motivation is *student-side preference uncertainty* (students don't know their own preferences). Ours is *project-side ranking correlation* (resume transparency makes projects agree on rankings, causing top-of-market collisions). These are orthogonal microfoundations for the same mechanism family.
4. **The (φ, q) Mallows-plus-overlap analysis** that says when correlation is severe enough to warrant the throttling cost — when is BM-DA / our variant worth deploying, parameterized by observable market characteristics?

## Why this is still publishable

A welfare-axis-shift contribution is genuinely valuable in matching theory. Roth–Peranson's clearing analysis of NRMP is a clear precedent: the metric (whether DA terminates cleanly under unrestricted preferences) was the contribution, not a new mechanism. Our analog: "given that two-phase DA mechanisms are now in deployment, here is the parameter regime in which they're worth their stability cost, with clearing time as the gain axis and blocking pairs as the cost axis."

The MScAC story stays as motivating example. It's no longer the centerpiece — the centerpiece is the analytical characterization of when (φ, q) is bad enough to justify throttling.

## Concrete v2.1 outline

- **§1 Motivation.** MScAC vignette. **Explicit acknowledgement of BM-DA up front** as the deployed mechanism whose adoption decision we want to inform. Stake out: "we provide the analytical lens — clearing time and stability cost under correlated project rankings — that informs when BM-DA-style mechanisms are worth deploying."
- **§2 Model.** As drafted in current `main.tex` — Mallows-φ + overlap-q on the (project ranking) side. Add a one-paragraph contrast with Grenet et al.'s student-uncertainty model.
- **§3 Clearing time under correlated project rankings.** The Mallows-φ bound. This is novel because nobody has analyzed clearing time as a function of preference correlation under DA.
- **§4 Pre-screening as a correlation-amplifier.** Shadow candidates re-derived under Mallows.
- **§5 Stability cost of BM-DA-style mechanisms.** *This is the new analytical center of gravity.* Take BM-DA as the mechanism (cite Grenet et al.), derive expected blocking pairs at the batching moment as a function of Phase-I duration and (φ, q). Show that under high φ (high correlation) the stability cost is small relative to the clearing-time gain; under low φ it's not.
- **§6 Simulation.** Compare standard DA, BM-DA (Grenet et al.), and our variant (visibility-graph throttling with exhaustion trigger) across (φ, q, batching-day) sweeps. Pre-register the falsification criterion.
- **§7 Discussion + MScAC recommendation.** Under what observable conditions should MScAC adopt BM-DA?
- **§8 Related work.** Grenet–He–Kübler (centerpiece), Romanyuk–Smolin, Ostrovsky–Schwarz, Kanoria–Sabán, Ashlagi–Kanoria–Leshno, Lee, Arnosti–Johari–Kanoria, others.

## What gets dropped from v2

- "Novel two-phase information throttling mechanism" framing — *removed*.
- "Exhaustion trigger" as a primary contribution — *demoted to one variant among others*.
- Any theorem-style claim of "no-worse clearing time" for our specific mechanism vs. standard DA — replaced with empirical comparison among DA / BM-DA / ours.

## What the three gate papers actually showed

1. **Kanoria–Sabán 2020.** Continuous-time decentralized search with idiosyncratic preferences and costly screening. Information-hiding is one of two interventions they study (the other is restricting who can propose). **Does NOT prove a clearing-time analog.** Setting is structurally different (decentralized + idiosyncratic vs. our centralized DA + correlated rankings). NARROW stands.
2. **Fernandez–Rudov–Yariv 2022.** Shows DA + incomplete information breaks stability in subtle ways even when complete-info cores are singletons. **Provides the framework for our stability-cost analysis, does not subsume it.** They show fragility exists qualitatively; we quantify it as a function of Phase-I duration under correlated rankings. NARROW stands and arguably strengthens (we have a published framework to cite).
3. **Arnosti–Johari–Kanoria 2021.** Decentralized markets, mean-field welfare under application limits / fees / wages. **Does NOT use clearing time as a metric**, despite "congestion" in the title — their welfare object is steady-state mean-field utility. NARROW stands.

All three gates pass. Verdict is **firmly NARROW**.

## Supplementary findings from the rest of the read papers

- **Lee 2017** uses common+private cardinal utilities, which is actually closer to our story than Mallows-φ (common values = resume-driven consensus, private values = idiosyncratic project-student fit). v2 should consider Lee's framework for §2 interpretation, keeping Mallows-φ for §3 tractability. See `papers/lee2017incentive.md`.
- **Romanyuk–Smolin 2019** + **Ostrovsky–Schwarz 2010** establish "less information helps matching" as a well-supported meta-principle. We cite the principle without re-defending it.
- **Grenet–He–Kübler 2022** publishes the mechanism family. Their motivation is student-side preference uncertainty; ours is project-side ranking correlation. The mechanism is the same; the *case* for it is novel.
- **Feng–Niazadeh 2022** gives an algorithmic-CS competitive-ratio version of "batching helps". Tangential but useful as cross-paradigm evidence.

## Remaining (lower-priority) reads

- `coles2013prelim` — Preference signaling is a sibling lever (students signal interest = partial info release from student side). Worth a §8 mention.
- `hakimov2021costly` — Costly info acquisition is another sibling lever. Worth a §8 mention.
- `che2019efficiency`, `ashlagi2017unbalanced`, `cai2019shortside` — large-market matching foundations. Cite for §2 model justification.
- `kojima2009incentives`, `immorlica2015incentives` — incentive results, mostly subsumed by Lee 2017 for our purposes.
- `hakimov2021experiments` — experimental survey, useful for §1 motivation that empirical-matching-market behavior is non-trivial.
- `roth1999redesign`, `gale1962college`, `mallows1957nonnull` — foundational citations.

None of these are expected to shift the verdict.

## Open questions that the lit didn't answer

- Is there a name for our specific "visibility-graph throttling with exhaustion trigger" variant in the literature, or is it a genuinely new variant of BM-DA worth distinguishing?
- Is anyone using Mallows-φ specifically to parameterize preference correlation in matching congestion analyses? Lee 2017 uses Mallows for incentive analysis but doesn't connect to clearing time. Worth confirming.
- Did Bó & Hakimov's dynamic-DA papers (cited by Grenet et al.) cover the stability-cost angle? Worth a 1-hour skim.
