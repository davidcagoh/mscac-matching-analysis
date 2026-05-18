# A Coordinated Internship-Matching Cycle for MScAC

**Author:** David Goh
**Date:** 2026-05-17
**Status:** Proposal for discussion

---

## TL;DR

MScAC's current internship cycle is a decentralized scramble that stretches over 10–12 weeks, runs on exploding offers, and produces matches that participants frequently regret. There is a deployed alternative — Batched Multi-Offer Deferred Acceptance (BM-DA) — used by Germany's national university-admissions system since 2015. Adapting it for MScAC would compress the cycle to ~6–8 weeks, eliminate exploding offers, accommodate companies with slower hiring pipelines better than the status quo does, and (based on simulation) reduce the rate of regretted matches by roughly a third. The mechanism does not require companies to interview everyone in three weeks; it requires them to have a candidate ranking by a known deadline, which is a softer constraint than the exploding offers they already operate under.

The recommendation is to pilot the mechanism for one cycle, instrumented, with the existing process as a reversible fallback.

---

## 1. The status quo and why it hurts

The current MScAC internship cycle has three operational pathologies that everyone involved already feels:

1. **It is long and uncertain.** Offers trickle in over 2–3 months. A mid-ranked student may go weeks between hearing anything, with no signal about whether they are still in contention anywhere. Anxiety dominates the experience even when the eventual match is good.

2. **It runs on exploding offers.** Companies use short decision windows (often 48–72 hours) to lock in candidates before competitors can interview them. Students accept under pressure, sometimes suboptimally, and rescind verbally when a better offer arrives — burning relationships on both sides. MScAC staff mediate these disputes informally.

3. **It penalizes companies with smaller hiring teams.** A company with one recruiter cannot move as fast as a company with five. By the time the slower company finishes interviewing, the top candidates have been pressured into accepting elsewhere. The market clears on speed of interviewing, not on fit.

None of this is a *people* problem. It is a *mechanism* problem — or more precisely, the absence of a mechanism. There is no clearing rule today; the market clears by attrition. Every documented pathology above follows directly from that.

---

## 2. The proposal

Run the internship cycle in two synchronized phases, with a published deadline.

### Phase I — Coordinated batching window (4–6 weeks)

- Companies interview candidates on their own schedules. The mechanism does not dictate interview pace or volume.
- When a company is ready, it submits a **ranked list** of candidates it would extend an offer to.
- The platform makes offers on the company's behalf, in rank order.
- **Students may hold up to two offers at once.** They are not asked to decide until the end of Phase I.
- If a student receives a third offer, they keep their top two (by their own preference) and release the third. The released company's offer rolls down to its next-ranked student.

The only fundamentally new behaviour is multi-offer holding: students hold offers without committing, rather than facing exploding accept-or-decline windows.

### Phase II — Final round (1–2 weeks)

- On day T (end of Phase I), every student commits to their top held offer. Other held offers are released.
- Unmatched students and unmatched companies enter a final single-offer round: standard offer/accept, no holding.
- A "late-joiner" provision allows companies that genuinely could not participate in Phase I to enter Phase II.
- Cycle ends.

**Total calendar: ~6–8 weeks.** Current cycle is 10–12 weeks of rolling, ad-hoc matching.

### Why this accommodates slow companies better than the status quo

Slow companies are the constituency most likely to suspect a synchronized cycle disadvantages them. The opposite is true, for three concrete reasons:

**(a) It removes the exploding-offer arms race.** Today, fast companies use exploding offers specifically to lock in top candidates *before* slow companies can interview them. Under BM-DA, a slow company that extends an offer in week 4 still has a real chance: the student is holding two offers, not contractually locked in. The speed advantage from exploding offers disappears because no offer is exploding.

**(b) It surfaces who is still available.** Today, slow companies routinely interview students who have already verbally committed elsewhere. Interview time is wasted on candidates who are de-facto matched. Under BM-DA, the platform can show which students are still receiving offers vs. holding two. Slow companies stop spending time on candidates who are out of reach.

**(c) Phase II is a real safety net.** Companies that cannot finish their interviews within Phase I roll into Phase II and match against the residual pool. They do not drop out; they get a real second round. Today there is no second round, just a tail of late ad-hoc offers.

**What this does NOT solve:** a company whose internal hiring decision genuinely takes more than 6 weeks (multi-stakeholder approval, late-closing budgets) is not ready to hire and will struggle in any matching system. The late-joiner provision covers this minority case.

---

## 3. What changes, by stakeholder

This is the section to read in the meeting. Everything above sets it up; everything below answers the second-order questions.

### Students (general)

Today: receive exploding offers, accept under pressure, frequently regret it.
Under BM-DA: hold up to two offers without commitment until day T. Decision happens once, with full information, with no time pressure imposed by any individual company. Strictly less stressful than the current pattern.

### Students who do not yet know what they want

A common concern: *"If I'm uncertain about my preferences, am I locked out of a company that would have wanted me but proposes later?"*

The short answer is no — but the concern points at a real practice worth being explicit about.

**Mechanics.** The 2-offer cap is on *simultaneous holdings*, not on total offers a student can consider. When a third company proposes, the student compares it to their two held offers. If they prefer the new one, they drop the worst of their held set and take the new offer. The new company always gets a real evaluation; it is never silently blocked.

**Where the real friction lives.** The actual constraint for an uncertain student is *interview time*, not the holding cap. A company can only propose to a student they have interviewed. If a student spends weeks 1–3 interviewing only their nominally-top companies and never gets around to interviewing a fourth that turns out to be a great fit, that company can't propose. This is a self-imposed constraint that exists under *any* matching system with a finite calendar; the status quo makes it strictly worse by forcing early commitment.

**Practical guidance worth surfacing in MScAC orientation:**

1. Front-load *breadth* in weeks 1–2: short conversations and first-round interviews with a wide set of companies, including some you are unsure about.
2. Use weeks 3–4 for deeper second rounds with the companies that respond positively.
3. By weeks 4–5, when offers start arriving, you have actually met the relevant alternatives and can make held-vs-new comparisons on real information.

**A knob if MScAC judges this concern serious:** raise the offer cap from K=2 to K=3 for the pilot. More breathing room for explicitly uncertain students; small cost in held-but-released offers. The pilot can compare K=2 vs. K=3 empirically.

### Companies

Today: chase top students serially, use exploding offers to lock them in, lose deals when students rescind verbally.
Under BM-DA: submit a ranked list of candidates by the Phase-I deadline. *Not* "interview all candidates by the deadline" — only "have decided who you want, in what order, by the deadline." A company interested in three students submits three. The platform handles the offer choreography. Slow companies benefit most (see §2 above).

### MScAC staff

This is the constituency the proposal is being made to, and the section the rest of the memo has been silent on. Three things change for staff:

**(a) Operational workload shifts from in-cycle to pre-cycle.** Today, staff time during the cycle is dominated by mediating offer disputes, fielding "is X still available?" questions, and patching late rescissions. Under BM-DA, most of that work disappears — the platform handles it. The new workload is upstream: choosing T and K, briefing companies on the new format, setting up the platform, publishing the deadline. Once running, per-cycle staff load is plausibly *lower* than today, not higher.

**(b) MScAC owns a real lever.** Today, MScAC has limited tools when a complaint comes in — usually informal mediation. Under BM-DA, MScAC owns the rule the market clears on. Late companies route through Phase II rather than into staff inboxes. Disputes about who held what when are resolvable by reference to the platform log rather than competing recollections.

**(c) You generate data for the first time.** Today there is no per-cycle record of how long things took, who withdrew when, or what satisfaction looked like. Under BM-DA, the platform logs all of it. Even one instrumented cycle gives MScAC a baseline for arguing about resourcing, partner-company composition, and program design with quantitative evidence rather than anecdote.

**Platform implementation is the real upfront ask.** The mechanism is well-understood; the build is a modest internal web app or a vendor adaptation. Estimate: one cycle's lead time for a minimal version. This is the single largest cost item in the proposal and the one most worth scoping carefully before committing.

---

## 4. Risks and pre-empted objections

- **"Companies will revolt against the deadline."** The deadline replaces an implicit one — the moment a student accepts elsewhere — with an explicit one. Most companies prefer explicit. Pre-empt by sounding out 2–3 partner companies (especially recurring ones) before announcing.

- **"Companies will game the deadline."** Mitigation: publish the deadline a full cycle in advance; do not allow Phase-I extensions for individual companies (use Phase II instead).

- **"A student holds two strong offers and a third strong company is blocked out."** This is the explicit design of multi-offer mechanisms. The third company's offer rolls down to its next-ranked student, who would have been their second choice anyway. Aggregate match quality is better (§5), even though some individual companies see their first choice held by someone else.

- **"Cohort culture shift."** Students may initially be uncomfortable "rejecting" a held offer at end of Phase I after holding it for weeks. Mitigation: frame holding as the *expected* behaviour. Companies expect their offers to be held; that is what "held" means.

- **"The platform won't be ready in time."** This is the real risk. Mitigation: pick the minimum viable feature set (offer-submission form, hold/release tracking, day-T commitment, log export). A polished version is not required for cycle one.

- **"What if it fails?"** The pilot is one cycle, reversible, with the existing ad-hoc process as the fallback. Downside is bounded by the status quo; every student still ends up matched.

---

## 5. Evidence

A 2,250-trial simulation under a stylized model of MScAC-like markets (80 students, 40 projects, projects with correlated rankings over candidates) shows:

- BM-DA produces approximately **35% fewer "regret pairs"** than the centralized baseline at the correlation level we expect MScAC to sit at. A regret pair is a (student, company) pair that would prefer each other over their assigned matches — the standard formal measure of match quality.
- The benefit is concentrated in the high-correlation regime. When companies' rankings are largely uncorrelated (everyone has different favourites), BM-DA and the baseline are indistinguishable. MScAC's setup — small cohort, shared evaluation rubrics, returning partner companies — is squarely in the regime where BM-DA helps.
- Round-count clearing time in the simulation is comparable across mechanisms. The calendar-time advantage of BM-DA comes from synchronization and parallelism, not from running fewer rounds.

Full methodology, code, and the underlying paper are in this repository.

---

## 6. Pilot proposal

One cycle, instrumented, with the option to revert.

**What to run:** BM-DA with K=2 (or K=3 if §3's uncertain-students concern is judged serious), T set so Phase I closes 4–6 weeks after the start, Phase II open for 1–2 weeks after, late-joiner provision active.

**What to measure:**

| Metric | Source | Why it matters |
|---|---|---|
| Time-to-first-offer per student | Platform log | Measures Phase-I anxiety reduction |
| Number of offers held simultaneously | Platform log | Validates the K choice |
| Withdrawals / rescissions | Platform log + manual | Should drop sharply vs. status quo |
| Phase II participation | Platform log | Indicates how well Phase I clears |
| Post-cycle student satisfaction survey | Survey | The thing we ultimately care about |
| Post-cycle company satisfaction survey | Survey | Predicts whether they return next year |
| Total cycle length (calendar weeks) | Platform log | The headline calendar-time claim |
| Staff hours spent mediating disputes | Self-report or timesheet | Validates the workload-shift claim |

**Decision after the pilot:** adopt, refine parameters and re-run, or revert. The decision is staff's, informed by the metrics above and qualitative feedback from students and partner companies.

---

## 7. What I would like to ask of MScAC

If this proposal is worth piloting:

1. **Access to anonymized data on the last 2–3 cycles** — timelines, offer counts, withdrawal events. This would let us replace the simulation's assumed correlation level with an estimate from real data, sharpening predictions before the pilot.

2. **A discussion with one or two partner companies** whose recruiters have lived through both fast and slow cycles, to pressure-test the operational claims in §2 (slow companies) and §3 (companies).

3. **A scoping conversation with whoever would own the platform build.** This is the longest-lead item; getting an early read on feasibility and timeline shapes everything else.

---

*Code, simulation harness, and the underlying paper (Liquidity and Clearing Times in Correlated Matching Markets) are in this repository. Happy to walk through any of it.*
