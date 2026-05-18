"""Blocking-pair count against full preferences.

A pair (i, j) blocks matching mu iff:
  - i applied to j (i in A_j),
  - student i strictly prefers j to mu(i) (or is unmatched),
  - project j strictly prefers i to mu(j) (or is unmatched),
  - rank comparisons use the FULL project preference (project_pref_full),
    representing the project's underlying preference irrespective of mechanism.

Unmatched parties are treated as preferring any acceptable partner to the
empty match.
"""
from __future__ import annotations

import numpy as np
from .market import Market
from .mechanisms import MatchResult


def count_blocking_pairs(market: Market, res: MatchResult) -> int:
    n, m = market.n_students, market.m_projects

    # student rank dict
    student_rank = [
        {int(p): k for k, p in enumerate(market.student_pref[i])}
        for i in range(n)
    ]
    # project rank dict over full preference
    project_rank = [
        {int(s): k for k, s in enumerate(market.project_pref_full[j])}
        for j in range(m)
    ]

    blocks = 0
    for j in range(m):
        matched_s = int(res.match_project[j])
        for i in market.applicant_sets[j]:
            if i == matched_s:
                continue
            # project j prefers i to its match?
            if matched_s < 0:
                j_prefers = True
            else:
                j_prefers = project_rank[j][i] < project_rank[j][matched_s]
            if not j_prefers:
                continue
            # student i prefers j to its match?
            matched_j = int(res.match_student[i])
            if matched_j < 0:
                i_prefers = True
            else:
                i_prefers = student_rank[i][j] < student_rank[i][matched_j]
            if i_prefers:
                blocks += 1
    return blocks


def match_rate(res: MatchResult) -> float:
    return float((res.match_student >= 0).mean())
