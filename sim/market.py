"""Market generator: Mallows-phi project preferences + overlap-q applications."""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np

from .mallows import sample_mallows_centered


@dataclass
class Market:
    n_students: int
    m_projects: int
    # project_pref_full[j] = array of student indices in project j's preference order
    # over the full student population (used for blocking-pair checks)
    project_pref_full: list[np.ndarray]
    # applicant_sets[j] = set of student indices that applied to project j
    applicant_sets: list[set[int]]
    # project_pref_applicants[j] = project j's ranking restricted to applicants
    project_pref_applicants: list[list[int]]
    # student_pref[i] = array of project indices in student i's preference order
    # (full m-length permutation)
    student_pref: list[np.ndarray]


def generate_market(
    n_students: int,
    m_projects: int,
    phi: float,
    q: float,
    k_apps: int,
    rng: np.random.Generator,
    popular_pool_size: int | None = None,
) -> Market:
    """Generate a market instance.

    - Project preferences over students: drawn i.i.d. from Mallows(phi, R)
      where R is the consensus student ranking [0, 1, ..., n-1].
    - Student preferences over projects: uniform random (independent per student).
    - Application sets: each student submits k_apps applications. Each application
      is drawn from a "popular" pool of size popular_pool_size with probability q,
      else uniform from all projects. Larger q -> higher applicant-set overlap.
    """
    if popular_pool_size is None:
        popular_pool_size = max(k_apps, m_projects // 4)
    popular = np.arange(popular_pool_size)  # projects 0..pool_size-1 are "popular"
    others = np.arange(popular_pool_size, m_projects)

    # ---- project preferences (over all students) ----
    consensus = np.arange(n_students)
    project_pref_full = [
        sample_mallows_centered(n_students, phi, consensus, rng)
        for _ in range(m_projects)
    ]

    # ---- student preferences (uniform) ----
    student_pref = [rng.permutation(m_projects) for _ in range(n_students)]

    # ---- applications ----
    applicant_sets: list[set[int]] = [set() for _ in range(m_projects)]
    student_apps: list[set[int]] = [set() for _ in range(n_students)]
    for i in range(n_students):
        chosen: set[int] = set()
        attempts = 0
        while len(chosen) < k_apps and attempts < 10 * k_apps:
            attempts += 1
            if rng.random() < q and len(popular) > 0:
                pick = int(rng.choice(popular))
            else:
                pool = others if rng.random() < 0.5 and len(others) > 0 else popular
                if len(pool) == 0:
                    pool = np.arange(m_projects)
                pick = int(rng.choice(pool))
            chosen.add(pick)
        student_apps[i] = chosen
        for j in chosen:
            applicant_sets[j].add(i)

    # ---- project preferences restricted to applicants ----
    project_pref_applicants: list[list[int]] = []
    for j in range(m_projects):
        apps = applicant_sets[j]
        ranked = [int(s) for s in project_pref_full[j] if int(s) in apps]
        project_pref_applicants.append(ranked)

    return Market(
        n_students=n_students,
        m_projects=m_projects,
        project_pref_full=project_pref_full,
        applicant_sets=applicant_sets,
        project_pref_applicants=project_pref_applicants,
        student_pref=student_pref,
    )
