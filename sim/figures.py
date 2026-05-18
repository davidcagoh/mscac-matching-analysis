"""Generate v2 figures from the sweep CSV.

Outputs (under figures/v2/):
  clearing_vs_phi.png        — clearing time vs phi, faceted by mechanism, lines by q
  blocking_vs_phi.png        — blocking pairs vs phi, same facets
  tradeoff_T.png             — (clearing time, blocking pairs) parametric in T, by phi
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def load(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["is_da"] = df["T"] == 0
    return df


def fig_clearing_vs_phi(df: pd.DataFrame, out: Path):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    da = df[df["is_da"]].groupby(["phi", "q"]).clearing_time.agg(["mean", "std"]).reset_index()
    # BM-DA at T=4 as representative
    bm = df[df["T"] == 4].groupby(["phi", "q"]).clearing_time.agg(["mean", "std"]).reset_index()

    for ax, (title, d) in zip(axes, [("Standard DA", da), ("BM-DA (T=4, K=2)", bm)]):
        for q in sorted(d["q"].unique()):
            sub = d[d["q"] == q].sort_values("phi")
            ax.errorbar(sub["phi"], sub["mean"], yerr=sub["std"], marker="o",
                        capsize=3, label=f"q={q}")
        ax.set_xlabel(r"Mallows dispersion $\phi$")
        ax.set_title(title)
        ax.grid(alpha=0.3)
    axes[0].set_ylabel(r"clearing time $t_{\mathrm{final}}$")
    axes[1].legend(title="overlap", loc="upper right")
    fig.suptitle("Clearing time vs preference correlation", y=1.02)
    fig.tight_layout()
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"wrote {out}")


def fig_blocking_vs_phi(df: pd.DataFrame, out: Path):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    da = df[df["is_da"]].groupby(["phi", "q"]).blocking_pairs.agg(["mean", "std"]).reset_index()
    bm = df[df["T"] == 4].groupby(["phi", "q"]).blocking_pairs.agg(["mean", "std"]).reset_index()

    for ax, (title, d) in zip(axes, [("Standard DA", da), ("BM-DA (T=4, K=2)", bm)]):
        for q in sorted(d["q"].unique()):
            sub = d[d["q"] == q].sort_values("phi")
            ax.errorbar(sub["phi"], sub["mean"], yerr=sub["std"], marker="s",
                        capsize=3, label=f"q={q}")
        ax.set_xlabel(r"Mallows dispersion $\phi$")
        ax.set_title(title)
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("# blocking pairs (vs. full preferences)")
    axes[1].legend(title="overlap", loc="upper right")
    fig.suptitle("Stability cost vs preference correlation", y=1.02)
    fig.tight_layout()
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"wrote {out}")


def fig_tradeoff_T(df: pd.DataFrame, out: Path):
    """For each phi, plot the (clearing_time, blocking_pairs) curve parametric in T,
    at fixed q. T=0 is standard DA; higher T = longer Phase I.
    """
    q_fix = 0.5
    sub = df[df["q"] == q_fix]
    agg = sub.groupby(["phi", "T"]).agg(
        ct_mean=("clearing_time", "mean"),
        ct_std=("clearing_time", "std"),
        bp_mean=("blocking_pairs", "mean"),
        bp_std=("blocking_pairs", "std"),
    ).reset_index()

    fig, ax = plt.subplots(figsize=(7.5, 5.2))
    cmap = plt.get_cmap("viridis")
    phis = sorted(agg["phi"].unique())
    for i, phi in enumerate(phis):
        d = agg[agg["phi"] == phi].sort_values("T")
        c = cmap(i / max(1, len(phis) - 1))
        ax.errorbar(d["ct_mean"], d["bp_mean"],
                    xerr=d["ct_std"], yerr=d["bp_std"],
                    marker="o", capsize=2, color=c, label=f"φ={phi}")
        for _, row in d.iterrows():
            ax.annotate(f"T={int(row['T'])}",
                        (row["ct_mean"], row["bp_mean"]),
                        fontsize=7, alpha=0.7,
                        xytext=(4, 4), textcoords="offset points")
    ax.set_xlabel(r"clearing time $t_{\mathrm{final}}$")
    ax.set_ylabel("# blocking pairs")
    ax.set_title(f"Clearing-time / stability-cost tradeoff (q={q_fix}, K=2)")
    ax.grid(alpha=0.3)
    ax.legend(loc="best", framealpha=0.9)
    fig.tight_layout()
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"wrote {out}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="out/sweeps/main.csv")
    ap.add_argument("--outdir", default="figures/v2")
    args = ap.parse_args()

    df = load(Path(args.csv))
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    fig_clearing_vs_phi(df, outdir / "clearing_vs_phi.png")
    fig_blocking_vs_phi(df, outdir / "blocking_vs_phi.png")
    fig_tradeoff_T(df, outdir / "tradeoff_T.png")


if __name__ == "__main__":
    main()
