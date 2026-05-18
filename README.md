# MScAC Matching Analysis

Theoretical note and simulations on clearing time in correlated matching markets, motivated by observed friction in the MScAC internship process.

## Contents

- `main.tex` / `main.pdf` — the writeup ("Liquidity and Clearing Times in Correlated Matching Markets")
- `notebook.ipynb` — Python simulations for Propositions 2 and the shadow-ranking lemma
- `figures/` — plots used in `main.tex`, regenerated after the strict-lock-in fix documented in `BUG_REPORT.md`
- `BUG_REPORT.md` — record of bugs found and fixed in the original simulation
- `requirements.txt` — Python dependencies for the notebook

## Status

First-pass theoretical sketch. Several results need strengthening before they should be cited; see the **Known Limitations** section at the end of `main.tex` for specifics (proofs assume identical top-prefixes rather than merely correlated rankings; the two-phase theorem is a sketch; clearing time is asserted as a welfare proxy without justification).

## Origin

Written to explain perceived inefficiencies in the MScAC internship clearing process and to motivate an "information throttling" intervention. The paper got ahead of the formalism — it identifies a real phenomenon (top-of-market collisions under correlated preferences) but the theorems are tighter than the proofs support.
