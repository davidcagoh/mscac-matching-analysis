# MScAC Matching Analysis

Theoretical note, simulation harness, and operational memo on clearing time and stability in correlated matching markets, motivated by friction in the MScAC internship process.

## Contents

### For MScAC stakeholders
- [`MSCAC_MEMO.md`](MSCAC_MEMO.md) — proposal for piloting a Batched Multi-Offer DA cycle. Plain-language, 3 pages.

### Paper
- [`main.tex`](main.tex) / [`main.pdf`](main.pdf) — *Liquidity and Clearing Times in Correlated Matching Markets* (14 pp.)
- [`references.bib`](references.bib) — bibliography
- [`figures/v2/`](figures/v2/) — simulation figures used in the paper

### Simulation harness
- [`sim/`](sim/) — Mallows-φ sampler, market generator, project-proposing DA (one-shot), BM-DA(T, K), blocking-pair counter, sweep, figures
- `out/sweeps/main.csv` — sweep results (gitignored; regenerate via `python -m sim.sweep`)
- [`requirements.txt`](requirements.txt) — Python dependencies

### Research notes
- [`wiki/`](wiki/) — working notes: `_index.md` (status), `learnings.md` (confirmed facts / open questions / ruled out), `decisions/`, `papers/` (related-work summaries)

### Auxiliary
- [`scripts/`](scripts/) — one-time tools (forward-citation sweep, bib verification)
- [`archive/`](archive/) — historical artifacts (v1 buggy notebook, bug report, one-time research outputs)

## Reproducing the simulation

```bash
pip install -r requirements.txt
python -m sim.sweep            # ~90s on a laptop, writes out/sweeps/main.csv
python -m sim.figures          # regenerates figures/v2/*.png
```

## Status

Paper builds clean at 14 pages with §6 simulation, §7 MScAC recommendation, and §8 related work. The operational story is consolidated in `MSCAC_MEMO.md` for non-academic audiences. See `wiki/_index.md` for the current state and what's next.
