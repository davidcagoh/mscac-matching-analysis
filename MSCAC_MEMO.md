# A Coordinated Internship-Matching Cycle for MScAC

**Author:** David Goh
**Date:** 2026-05-17
**Status:** Proposal for discussion

---

## TL;DR

MScAC's current internship cycle is a decentralized scramble: it stretches over 10–12 weeks, runs on exploding offers, and produces matches that participants frequently regret. There is a deployed alternative — Batched Multi-Offer Deferred Acceptance (BM-DA) — used by Germany's national university-admissions system since 2015. Adapting it for MScAC would compress the cycle to ~6–8 weeks, eliminate exploding offers, accommodate companies with slower hiring pipelines better than the status quo does, and (based on simulation) reduce the rate of regretted matches by roughly a third. The mechanism does not require companies to interview everyone in three weeks; it requires them to have a candidate ranking by a known deadline, which is a softer constraint than the exploding offers they already operate under.

---

## 1. The problem

The current MScAC internship cycle has three operational pathologies, all visible to participants:

1. **It is long and uncertain.** Offers trickle in over 2–3 months. A mid-ranked student may go weeks between hearing anything, with no signal about whether they are still in contention anywhere.
2. **It runs on exploding offers.** Companies use short decision windows (often 48–72 hours) to lock in candidates before competitors can interview them. Students accept under pressure, sometimes suboptimally, and rescind verbally when a better offer arrives — burning relationships on both sides.
3. **It penalizes companies with smaller hiring teams.** A company with one recruiter cannot move as fast as a company with five. By the time the slower company finishes interviewing, the top candidates have been pressured into accepting elsewhere. The market clears on speed of interviewing, not on fit.

None of these is a problem with the *people* involved — it is a problem with the *mechanism*. There is currently no mechanism at all; it is a decentralized market with no clearing rule.

## 2. The proposal

Run the cycle in two synchronized phases.

### Phase I — Coordinated batching window (4–6 weeks)

- Companies interview candidates at their own pace.
- When a company is ready, it submits a **ranked list** of candidates it would extend an offer to.
- The platform makes offers on the company's behalf, in rank order.
- **Students may hold up to two offers at once.** They are not asked to decide until the end of Phase I.
- If a student receives a third offer, they keep their top two and release the third. The released company's offer rolls down to its next-ranked student.

This is the only meaningful change: students hold offers rather than accept-or-decline immediately. Everything else — companies make offers, students compare them — looks the same.

### Phase II — Final round (1–2 weeks)

- On day T (end of Phase I), every student commits to their top held offer. Other held offers are released.
- Unmatched students and unmatched companies enter a final single-offer round: standard offer/accept, no holding.
- Cycle ends.

**Total calendar: ~6–8 weeks.** Current cycle is 10–12 weeks of rolling, ad-hoc matching.

## 3. Why this accommodates slow companies better than the status quo

This is the question that determines whether the proposal is operationally credible. Three specific properties of BM-DA help asymmetric-speed companies:

**(a) It removes the exploding-offer arms race.** Today, fast companies use exploding offers specifically to lock in top candidates *before* slow companies can interview them. Under BM-DA, a slow company that extends an offer in week 4 still has a real chance: the student is holding their two best offers, not contractually locked in. The speed advantage from exploding offers disappears because no offer is exploding.

**(b) It surfaces who is still available.** Today, slow companies routinely interview students who have already verbally committed elsewhere. Interview time is wasted on candidates who are de-facto matched. Under BM-DA, the platform can show which students are still receiving offers vs. holding two. Slow companies stop spending time on candidates who are out of reach.

**(c) Phase II is a safety net, not a consolation prize.** Companies that cannot finish their interviews within Phase I roll into Phase II and match against the residual pool. They do not drop out; they get a real second round with a known set of available candidates. Today there is no second round, just a tail of late ad-hoc offers competing against each other.

**What this proposal does NOT solve:** a company whose internal hiring decision genuinely takes more than 6 weeks (e.g. multi-stakeholder approval, budget that closes late) is not ready to hire and will struggle in any matching system. For this minority case, the platform can offer a "late-joiner" provision that opens Phase II to new companies, not only Phase-I leftovers.

## 4. What this proposal asks of each party

**Of MScAC:** operate the matching platform during the cycle; commit to a published Phase-I deadline; provide the "late-joiner" provision for the small number of companies that genuinely cannot make it.

**Of companies:** submit a ranked candidate list by the Phase-I deadline. *Not* "interview all candidates by the deadline" — only "have decided which candidates you want, in what order, by the deadline." A company interested in three students submits a list of three. A company that wants to extend offers to five submits five. The platform handles the offer choreography.

**Of students:** hold up to two offers without deciding until day T; commit to one at the end of Phase I. This is strictly less stressful than the current "48-hour exploding-offer" pattern: students always know they have at least until day T to decide.

## 5. Risks and mitigations

- **Companies game the deadline.** Mitigation: publish the deadline a full cycle in advance; do not allow Phase-I extensions for individual companies (use Phase II instead).
- **A student holds two strong offers and a third strong company is blocked out.** This is the explicit design of multi-offer mechanisms. The third company's offer rolls down to its next-ranked student, who would have been their second choice anyway. The aggregate outcome (Section 6) is better, even though some individual companies see their first choice held by someone else.
- **Cohort culture shift.** Students may initially be uncomfortable "rejecting" a held offer at the end of Phase I after holding it for weeks. Mitigation: frame holding as the *expected* behavior, not a special favor. Companies should expect their offers to be held; that is what "held" means.

## 6. Evidence

A 2,250-trial simulation under a stylized model of MScAC-like markets (80 students, 40 projects, projects with correlated rankings over candidates) shows:

- BM-DA produces approximately **35% fewer "regret pairs"** than the centralized baseline at the correlation level we expect MScAC to sit at. A regret pair is a (student, company) pair that would prefer each other over their assigned matches — the standard formal measure of match quality.
- The benefit is concentrated in the high-correlation regime. When companies' rankings are largely uncorrelated (everyone has different favorites), BM-DA and the baseline are indistinguishable. MScAC's setup — a small cohort, shared evaluation rubrics, returning partner companies — is squarely in the regime where BM-DA helps.
- Round-count clearing time in the simulation is comparable across mechanisms. The calendar-time advantage of BM-DA comes from synchronization and parallelism, not from running fewer rounds.

Full methodology, code, and the underlying paper are in this repository.

## 7. Proposed rollout

1. **One pilot cycle (next intake).** Run BM-DA in parallel with the existing process for one cohort. Compare matched-pair stability, time-to-match, and participant satisfaction surveys. The downside is bounded by the status quo — every student still ends up matched.
2. **Instrument the cycle.** Log per-company time-to-ranking, per-student time-spent-deciding, withdrawal rates, post-match satisfaction. This data does not exist today.
3. **Adjust parameters once.** After cycle one, calibrate K (offer cap), T (Phase-I length), and the late-joiner provision based on observed company and student behavior.
4. **Decide.** Adopt, refine, or revert. The mechanism is reversible per cycle; commitment is one cohort at a time.

## 8. What I would like to ask of MScAC

If this proposal is worth piloting:

- Access to anonymized data on the last 2–3 cycles: timelines, offer counts, withdrawal events. This would let us replace the simulation's assumed correlation level with an estimate from real data, sharpening the prediction before the pilot.
- A discussion with one or two partner companies whose recruiters have lived through both fast and slow cycles, to pressure-test the operational claims in Section 3.

---

*Code, simulation harness, and the underlying paper (Liquidity and Clearing Times in Correlated Matching Markets) are in this repository. Happy to walk through any of it.*
