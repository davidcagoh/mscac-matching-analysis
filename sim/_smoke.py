"""Quick smoke test."""
import numpy as np
from .market import generate_market
from .mechanisms import project_proposing_da, bm_da
from .blocking import count_blocking_pairs, match_rate

if __name__ == "__main__":
    for phi in [0.1, 0.5, 0.9]:
        for q in [0.2, 0.8]:
            rng = np.random.default_rng(42)
            mkt = generate_market(80, 40, phi=phi, q=q, k_apps=6, rng=rng)
            r_da = project_proposing_da(mkt)
            r_bm = bm_da(mkt, T=4, K=2)
            print(
                f"phi={phi} q={q} | "
                f"DA: t={r_da.clearing_time:3d} bp={count_blocking_pairs(mkt,r_da):4d} match={match_rate(r_da):.2f} | "
                f"BM-DA: t={r_bm.clearing_time:3d} (I={r_bm.phase_I_rounds},II={r_bm.phase_II_rounds}) "
                f"bp={count_blocking_pairs(mkt,r_bm):4d} match={match_rate(r_bm):.2f}"
            )
