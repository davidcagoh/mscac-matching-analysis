# What We've Learned

Running log. Each entry is a **confirmed fact**, an **open question**, or something **ruled out**.

---

## Confirmed Facts

- **Simulation confirms Prop:mallows-clearing direction.** 2250-trial sweep ($n=80$, $m=40$, $k=6$, $K=2$): clearing time falls monotonically in $\phi$ for both DA and BM-DA. DA mean clearing time: 4.1 rounds at $\phi=0.1$ → 2.7 at $\phi=0.9$. See `out/sweeps/main.csv`.
- **BM-DA's stability-cost reduction is real and concentrated at low $\phi$.** At $\phi=0.1$, $q=0.5$: standard DA produces 19.1 blocking pairs vs. BM-DA(T=4, K=2)'s 12.5 — a 35% reduction. At $\phi=0.9$ the two mechanisms are indistinguishable on blocking pairs. This is the load-bearing finding for §5/§6.
- **BM-DA does NOT reduce round-count clearing time in our model.** Phase-I-held-then-released projects pay for extra proposals; BM-DA's clearing-time benefit in deployed systems is wall-clock (parallel within-round proposals), not round-count. Conjecture:bm-da-clearing remains a conjecture; the simulation actively contradicts the round-count version. The §6 caveat is explicit about this.

- **v1's Prop 1 / Lemma proofs over-claim.** The Θ(n) clearing-time result requires a positive fraction of projects to share an *identical* top-ℓ prefix. Mere correlation in the sense of v1's Assumption 1 admits tie-break disagreement that lets DA parallelize, so "highly correlated rankings ⇒ Θ(n) clearing" is not what the proof actually shows.
- **The simulation backing Prop 2 had a strict-lock-in bug.** Accepted students were not removed from all project rankings, only from rejected projects'. Fixed and documented in `../BUG_REPORT.md`. Current figures regenerated post-fix.
- **v1's `references.bib` was never cited.** The bib file existed but `main.tex` contained zero `\cite` calls. v2 §1–§2 introduce three citations (Gale–Shapley, Mallows, Roth–Peranson).
- **Mallows-φ is the right reformulation for §3.** Replacing v1's undefined "ρ" / "highly correlated" with a Mallows dispersion parameter gives a single sweepable real that maps cleanly to both theorem statements and simulation parameter sweeps.
- **Our "two-phase information-throttling mechanism" is not novel.** Grenet, He & Kübler (JPE 2022) publish a *Batched Multi-Offer DA* that does the same thing — including a real deployment (Germany's DoSV admissions system, since at least 2015). Their motivation is student-side preference uncertainty, not project-side correlation, but the mechanism family is the same.
- **"Less information helps matching" is a well-established meta-principle.** Ostrovsky–Schwarz (2010) for static disclosure / unraveling, Romanyuk–Smolin (2019) for continuous-time matching with signal garbling. We can cite the principle without defending it, but we cannot claim it as ours.
- **Project-proposing GS is what enables multi-offer mechanisms.** Grenet et al. flag this explicitly: student-proposing DA lets students withdraw, breaking multi-offer logic. v1 / v2 used project-proposing without justification; this is now a positive feature of the model, not an ad hoc choice.

---

## Open Questions

Ordered by how much the answer would change what we do.

1. **What is the right stability cost metric for Phase-I matches?** Expected number of blocking pairs at the trigger moment, weighted by welfare loss, or expected regret vs. full-information stable match. v2 §5 needs a defensible choice. Fernandez–Rudov–Yariv 2022 provides the BNE framework; we still have to pick a specific scalar to bound.
2. **Mallows-φ or Lee 2017's common+private cardinal utilities for §2 model?** Lee's decomposition is closer to MScAC intuition (common = resume signals, private = idiosyncratic fit). Mallows-φ gives cleaner theorems. v2 should likely use Lee in §1–§2 (interpretive) and Mallows in §3 (tractable), noting the mapping.
3. **Coupling for "no worse clearing time" theorem.** v1's Theorem was sketch-only and the appraisal flagged it as not obviously true. Does there exist a coupling between the two-phase process and full-info DA that yields a clean stochastic dominance? Worth attempting before deciding whether to demote this from theorem to conjecture.
4. **Production data on MScAC clearing windows.** If we want the empirical hook in §1, we should ask MScAC for anonymized clearing-time statistics over the last few admissions cycles. Otherwise the motivation is anecdotal.

**Resolved (no longer open):**
- ~~"Does Kanoria–Sabán 2020 prove a clearing-time / congestion result?"~~ **No — different model, no clearing time.** Read.
- ~~"Does Fernandez–Rudov–Yariv 2021 cover stability cost of Phase-I matches?"~~ **Partially — they show DA+incomplete-info instability exists; we quantify it.** Read.
- ~~"Does Arnosti–Johari–Kanoria 2021 treat clearing time as primary metric?"~~ **No — they use mean-field steady-state welfare.** Read.
- ~~"Is anyone using Mallows-φ for matching congestion?"~~ **Not directly. Lee 2017 uses random cardinal utilities (not Mallows). Mallows-based congestion analysis is novel as far as the read literature shows.**
- ~~"Has anyone analyzed two-phase DA mechanisms?"~~ **Yes — Grenet–He–Kübler 2022 (JPE), deployed in Germany since at least 2015.**
- ~~"Has anyone formalized clearing time as a welfare metric?"~~ **Not under that name in the read literature.** Definitional contribution is small but real.
- ~~"One-shot acceptance convention"~~ — **Grenet et al. flag project-proposing GS as the right convention for multi-offer mechanisms.**

**Resolved (no longer open):**
- ~~"Has anyone analyzed staged-information or two-phase DA mechanisms?"~~ **Yes — Grenet, He, Kübler 2022 (JPE), and there is a deployed production system (Germany DoSV).**
- ~~"Has anyone formalized clearing time as a welfare metric in matching?"~~ **Probably not under that name; Roth–Peranson treat termination behavior of NRMP but not clearing time as the welfare object. Reconfirm against Arnosti–Johari–Kanoria.**
- ~~"One-shot acceptance" convention~~ — **Grenet et al. flag program-proposing GS (which is what we use) as exactly the right convention for multi-offer mechanisms.**

---

## Ruled Out

- **"Highly correlated rankings" as a sufficient hypothesis for Θ(n) clearing.** The proof needs identical top-prefixes; "highly correlated" with tie-break noise does not suffice. Replaced with Mallows-φ in v2.
- **Treating clearing time and stability as separate objectives we can analyze in isolation.** v1 ignored the stability cost of Phase I entirely; any v2 theorem about clearing-time improvement must come with a companion bound on blocking pairs at the trigger moment, or it doesn't pay for itself.
- **`\cite`-less paper.** v1 had no citations at all. v2 commits to a real bibliography.

---

## What to Focus on Next

1. ✅ 19/20 PDFs, 8 summaries, FIRM NARROW verdict, §2 model, end-to-end §1–§5 rewrite — all done sessions 1–2.
2. ✅ Session 3: clean `sim/` package, 2250-trial (φ,q,T) sweep, three new v2 figures, §6 Simulation, §7 MScAC Recommendation, §8 Related Work. Paper builds clean at 14 pages.
3. **Next session — analytical:** attempt the stability-cost rate result. Prop:stability-cost is monotone-only; deriving a closed-form $B(T) \sim$ … as a function of $(\phi, q, T)$ is the next analytical contribution. The simulation data in `out/sweeps/main.csv` is the empirical reference.
4. **Next session — modelling:** extend `sim/market.py` to two-sided Mallows (students share a consensus over projects too). Current uniform student prefs likely understate blocking-pair counts. Re-run the sweep; check whether the 35% gap at low $\phi$ survives.
5. **Next session — figure hygiene:** port the shadow-candidate experiment (§4) into `sim/` to refresh `figures/shadow_ranking_partial.png` under the new harness.
6. **Open empirical hook:** ask MScAC for anonymized clearing-window data over recent cycles + retrospective $(\phi, q)$ estimate via Mallows-MLE. Even rough numbers would replace the qualitative §7 argument with a quantitative one.
7. **Stretch:** write the supporting-paper summaries deferred at the end of session 2 (11 secondary citations). Not blocking the paper but tightens §8.

## What the Forward-Cite Sweep Surfaced

Notable second-tier papers added to the bib (full list in `references.bib`):

- **Kanoria & Sabán 2020 — "Facilitating the Search for Partners on Matching Platforms"** is the closest known kin to our §5 mechanism. If their result subsumes ours, v2 must pivot.
- **Romanyuk & Smolin 2019 — "Cream Skimming and Information Design in Matching Markets"** brings information-design machinery (Bayesian persuasion family) directly to matching. Our §5 currently lacks this and could borrow it.
- **Grenet, He, Kübler 2022 — "Preference Discovery in University Admissions: The Case for Dynamic Multioffer Mechanisms"** is the empirical-theoretical case for dynamic mechanisms in admissions. Closely sibling to our two-phase.
- **Cai & Thomas 2019 (SOSA) — "The Short-Side Advantage in Random Matching Markets"** is the cleanest combinatorial clearing-style analysis; check whether their bounds use Mallows or a different correlation model.
- **Fernandez, Rudov, Yariv 2021 — "Centralized Matching with Incomplete Information"** is directly relevant to our incomplete-visibility framing.

What was *not* prominent in the forward-cite top-25s: any paper using the phrase "clearing time" as a primary welfare metric. Tentative finding (subject to actually reading the survey papers): clearing time may genuinely be a definitional contribution, but only as a phrasing — the underlying quantity (rounds-to-stable-match) is well-studied under different names.
