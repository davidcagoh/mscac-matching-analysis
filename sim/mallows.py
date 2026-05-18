"""Mallows-phi sampler over permutations.

Exact repeated-insertion (Doignon-Pekec-Regenwetter / Lu-Boutilier).
Given central permutation R = [0, 1, ..., n-1] and dispersion phi in [0,1],
samples sigma with Pr[sigma] proportional to phi^d(sigma, R), where d is
Kendall tau distance.

phi = 0 -> always returns R.
phi = 1 -> uniform.
"""
from __future__ import annotations

import numpy as np


def sample_mallows(n: int, phi: float, rng: np.random.Generator) -> np.ndarray:
    """Return a length-n permutation of [0, n-1] from Mallows(phi, identity).

    Repeated-insertion: insert item i (i=0,...,n-1) into position j of the
    current partial permutation (length i+1) with probability
    proportional to phi^(i - j).
    """
    if phi <= 0.0:
        return np.arange(n)
    if phi >= 1.0:
        return rng.permutation(n)

    perm: list[int] = [0]
    for i in range(1, n):
        # weights for positions 0..i: phi^(i - j) for j in 0..i
        # j = i (insert at end) -> weight phi^0 = 1 (closest to identity)
        # j = 0 (insert at front) -> weight phi^i
        exps = np.arange(i, -1, -1)  # [i, i-1, ..., 0]
        weights = phi ** exps
        weights /= weights.sum()
        pos = int(rng.choice(i + 1, p=weights))
        perm.insert(pos, i)
    return np.array(perm, dtype=np.int64)


def sample_mallows_centered(
    n: int, phi: float, center: np.ndarray, rng: np.random.Generator
) -> np.ndarray:
    """Sample from Mallows(phi, center). Returns the permutation of items.

    center[k] is the item ranked at position k in the central order.
    Returns sigma such that sigma[k] is the item ranked at position k.
    """
    raw = sample_mallows(n, phi, rng)  # permutation of [0..n-1]
    # raw[k] = position-index relative to identity; map through center
    return center[raw]
