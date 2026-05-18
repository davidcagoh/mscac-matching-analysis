"""Sweep over (phi, q, T) producing clearing-time + blocking-pair outputs.

Run as:
    python -m sim.sweep --out out/sweeps/main.csv
"""
from __future__ import annotations

import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np

from .market import generate_market
from .mechanisms import project_proposing_da, bm_da
from .blocking import count_blocking_pairs, match_rate


def run_trial(
    n: int, m: int, k_apps: int, phi: float, q: float, T: int, K: int,
    seed: int,
) -> dict:
    rng = np.random.default_rng(seed)
    mkt = generate_market(n, m, phi, q, k_apps, rng)
    if T <= 0:
        res = project_proposing_da(mkt)
        mech = "DA"
    else:
        res = bm_da(mkt, T=T, K=K)
        mech = f"BM-DA(T={T},K={K})"
    return dict(
        mechanism=mech,
        n=n, m=m, k_apps=k_apps,
        phi=phi, q=q, T=T, K=K,
        seed=seed,
        clearing_time=res.clearing_time,
        phase_I_rounds=res.phase_I_rounds,
        phase_II_rounds=res.phase_II_rounds,
        blocking_pairs=count_blocking_pairs(mkt, res),
        match_rate=match_rate(res),
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="out/sweeps/main.csv")
    ap.add_argument("--n", type=int, default=80)
    ap.add_argument("--m", type=int, default=40)
    ap.add_argument("--k-apps", type=int, default=6)
    ap.add_argument("--trials", type=int, default=30)
    ap.add_argument("--K", type=int, default=2, help="BM-DA offer cap")
    args = ap.parse_args()

    phis = [0.1, 0.3, 0.5, 0.7, 0.9]
    qs = [0.2, 0.5, 0.8]
    Ts = [0, 2, 4, 6, 8]  # 0 = standard DA

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    grid = list(product(phis, qs, Ts, range(args.trials)))
    total = len(grid)
    for idx, (phi, q, T, t) in enumerate(grid):
        seed = hash((phi, q, T, t)) & 0xFFFFFFFF
        row = run_trial(args.n, args.m, args.k_apps, phi, q, T, args.K, seed)
        rows.append(row)
        if (idx + 1) % 50 == 0 or idx + 1 == total:
            print(f"  {idx+1}/{total}")

    fields = list(rows[0].keys())
    with out_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows -> {out_path}")


if __name__ == "__main__":
    main()
