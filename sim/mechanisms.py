"""Matching mechanisms: project-proposing DA (one-shot) and BM-DA(T, K).

Conventions match main.tex §2:
- Projects propose; students decide.
- One-shot acceptance: once a student accepts, they are locked in and removed
  from ALL remaining project rankings.
- Each project holds an applicant-restricted preference list and advances one
  position upon rejection.
- Clearing time t_final = max over projects of number of proposals made.

BM-DA(T, K):
- Phase I (rounds 1..T): students may hold up to K offers simultaneously. When
  a student receives a proposal, they keep the top-K (by student preference)
  among held + new; the rest are rejected and those projects advance.
- At end of Phase I: each student commits to their top held offer; other held
  projects are released and rejoin Phase II.
- Phase II: standard project-proposing DA (one-shot) on the residual market.
- Total clearing time = Phase-I rounds used + Phase-II rounds used.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import numpy as np

from .market import Market


@dataclass
class MatchResult:
    # match_student[i] = project j or -1 if unmatched
    match_student: np.ndarray
    # match_project[j] = student i or -1 if unmatched
    match_project: np.ndarray
    clearing_time: int  # max proposals across all projects
    # for BM-DA: split into phase_I_rounds / phase_II_rounds
    phase_I_rounds: int = 0
    phase_II_rounds: int = 0


def _student_rank(student_pref: np.ndarray, project: int) -> int:
    """Position of `project` in student's preference (lower = better)."""
    # student_pref is a permutation; find index of `project`
    return int(np.where(student_pref == project)[0][0])


def _build_student_ranks(market: Market) -> list[dict[int, int]]:
    """Precompute project -> rank dict for each student (O(1) compare)."""
    out = []
    for pref in market.student_pref:
        out.append({int(p): k for k, p in enumerate(pref)})
    return out


def project_proposing_da(market: Market) -> MatchResult:
    """One-shot project-proposing DA. Returns matching and clearing time.

    Each round, every unmatched, non-exhausted project proposes to the top of
    its remaining applicant-restricted ranking. Each student who receives at
    least one proposal in that round accepts the best (by their preference),
    rejects the rest. Accepted students are removed from all rankings.
    """
    n, m = market.n_students, market.m_projects
    student_ranks = _build_student_ranks(market)

    # mutable rankings (copy)
    rankings = [list(r) for r in market.project_pref_applicants]
    # pointer per project: index of the next proposal target in rankings[j]
    next_idx = [0] * m
    proposals_count = [0] * m

    match_student = -np.ones(n, dtype=np.int64)
    match_project = -np.ones(m, dtype=np.int64)

    active = set(range(m))
    rounds = 0
    while active:
        rounds += 1
        # Each active project proposes to its current top
        # (an active project is unmatched and has remaining rankings)
        round_proposals: dict[int, list[int]] = {}  # student -> list of projects
        next_active: set[int] = set()
        for j in list(active):
            # advance past students no longer available (already matched elsewhere)
            while next_idx[j] < len(rankings[j]) and match_student[rankings[j][next_idx[j]]] >= 0:
                next_idx[j] += 1
            if next_idx[j] >= len(rankings[j]):
                continue  # exhausted
            target = rankings[j][next_idx[j]]
            proposals_count[j] += 1
            round_proposals.setdefault(target, []).append(j)
            next_active.add(j)

        if not round_proposals:
            break

        # Students resolve
        any_accepted = False
        for s, props in round_proposals.items():
            # pick best by student preference
            ranks = student_ranks[s]
            best = min(props, key=lambda jj: ranks[jj])
            match_student[s] = best
            match_project[best] = s
            any_accepted = True
            # this project is done; remove others from active for next round
            for j in props:
                if j == best:
                    next_active.discard(j)  # matched, exits
                else:
                    # rejected: advance pointer past this student
                    next_idx[j] += 1

        # Recompute active: projects still unmatched with remaining options
        active = {
            j for j in next_active
            if match_project[j] < 0 and next_idx[j] < len(rankings[j])
        }

        if not any_accepted and not active:
            break

    clearing_time = max(proposals_count) if proposals_count else 0
    return MatchResult(
        match_student=match_student,
        match_project=match_project,
        clearing_time=clearing_time,
    )


def bm_da(market: Market, T: int, K: int) -> MatchResult:
    """Batched Multi-Offer DA with batching day T and offer cap K.

    Phase I: students hold up to K offers (top by student preference) across
    rounds 1..T. Excess offers are rejected and those projects advance.
    At round T+1, students commit to their top held offer; released projects
    and unmatched students proceed to Phase II.
    Phase II: standard one-shot project-proposing DA on the residual market.
    """
    n, m = market.n_students, market.m_projects
    if T <= 0:
        return project_proposing_da(market)

    student_ranks = _build_student_ranks(market)
    rankings = [list(r) for r in market.project_pref_applicants]
    next_idx = [0] * m
    proposals_count = [0] * m

    # held[s] = list of project indices currently held by student s (size <= K)
    held: list[list[int]] = [[] for _ in range(n)]
    # which projects are currently being held by some student
    held_by: dict[int, int] = {}  # project -> student

    def project_active(j: int) -> bool:
        # has remaining ranking AND not currently held
        return next_idx[j] < len(rankings[j]) and j not in held_by

    active = {j for j in range(m) if project_active(j)}
    phase_I_rounds = 0

    for _ in range(T):
        if not active:
            break
        phase_I_rounds += 1
        round_proposals: dict[int, list[int]] = {}
        for j in list(active):
            while next_idx[j] < len(rankings[j]):
                target = rankings[j][next_idx[j]]
                # target is OK as long as student isn't already exited (Phase I: no exits yet)
                break
            if next_idx[j] >= len(rankings[j]):
                continue
            target = rankings[j][next_idx[j]]
            proposals_count[j] += 1
            round_proposals.setdefault(target, []).append(j)

        # Resolve: each student merges held + new, keeps top-K by student pref,
        # rejects the rest. Rejected projects advance pointer.
        for s, props in round_proposals.items():
            combined = list(held[s]) + props
            ranks = student_ranks[s]
            combined_sorted = sorted(set(combined), key=lambda jj: ranks[jj])
            keep = combined_sorted[:K]
            reject = combined_sorted[K:]
            # update held
            for j in held[s]:
                if j not in keep:
                    held_by.pop(j, None)
            held[s] = keep
            for j in keep:
                held_by[j] = s
            for j in reject:
                next_idx[j] += 1
            # for kept-new projects, no pointer advance (they're held)

        active = {j for j in range(m) if project_active(j)}

    # End of Phase I: students commit to their top held offer
    match_student = -np.ones(n, dtype=np.int64)
    match_project = -np.ones(m, dtype=np.int64)
    for s in range(n):
        if held[s]:
            ranks = student_ranks[s]
            best = min(held[s], key=lambda jj: ranks[jj])
            match_student[s] = best
            match_project[best] = s
            # released projects go back into the pool — but their pointer was not
            # advanced for the held-but-not-committed proposals. We treat the
            # released projects as continuing from their next_idx position,
            # which already points past any rejected applicant. The committed
            # student is now globally locked.
            for j in held[s]:
                if j != best:
                    # advance pointer past `s` (rejected at commit time)
                    next_idx[j] += 1

    # Phase II: residual one-shot DA. Remove locked students from rankings.
    locked = set(int(s) for s in range(n) if match_student[s] >= 0)
    matched_proj = set(int(j) for j in range(m) if match_project[j] >= 0)

    phase_II_rounds = 0
    active = {
        j for j in range(m)
        if j not in matched_proj and next_idx[j] < len(rankings[j])
    }

    while active:
        phase_II_rounds += 1
        round_proposals: dict[int, list[int]] = {}
        next_active: set[int] = set()
        for j in list(active):
            # advance past locked / matched students
            while (
                next_idx[j] < len(rankings[j])
                and (rankings[j][next_idx[j]] in locked
                     or match_student[rankings[j][next_idx[j]]] >= 0)
            ):
                next_idx[j] += 1
            if next_idx[j] >= len(rankings[j]):
                continue
            target = rankings[j][next_idx[j]]
            proposals_count[j] += 1
            round_proposals.setdefault(target, []).append(j)
            next_active.add(j)

        if not round_proposals:
            break

        for s, props in round_proposals.items():
            ranks = student_ranks[s]
            best = min(props, key=lambda jj: ranks[jj])
            match_student[s] = best
            match_project[best] = s
            locked.add(s)
            for j in props:
                if j == best:
                    next_active.discard(j)
                else:
                    next_idx[j] += 1

        active = {
            j for j in next_active
            if match_project[j] < 0 and next_idx[j] < len(rankings[j])
        }

    clearing_time = max(proposals_count) if proposals_count else 0
    return MatchResult(
        match_student=match_student,
        match_project=match_project,
        clearing_time=clearing_time,
        phase_I_rounds=phase_I_rounds,
        phase_II_rounds=phase_II_rounds,
    )
