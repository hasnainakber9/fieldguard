"""Real-data check 2: Peru 2017 (see PREREG_peru.md).

    uv run python experiments/ai_fabrication/real_data/peru.py <folder with QAC_2017_12.21.17.dta>

The file may be saved under another name (pass --file). Interviewers are pseudonymised before anything is written.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import hypergeom

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
from analysis import FROZEN, wilson  # noqa: E402
from signatures import flags, robust_z  # noqa: E402
from venezuela import answer_columns, auc, clean, grid_columns, profile_columns, signals  # noqa: E402

OUT = HERE.parent / "results" / "real_peru"
TOP_SHARE = 0.20
RANK_MIN_N = 5


def regularity_score(z: pd.DataFrame) -> pd.Series:
    """Frozen on Venezuela: higher = more regular than peers on all three signals."""
    return -(z["grid_sd"] + z["spread"] + z["typicality"]) / 3


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder", type=Path)
    ap.add_argument("--file", default="QAC_2017_12.21.17.dta")
    args = ap.parse_args()
    d = pd.read_stata(args.folder / args.file, convert_categoricals=False)
    names = sorted(d["srvyr"].unique())
    code = {n: f"P{i + 1:03d}" for i, n in enumerate(names)}
    d = d.assign(srvyr=d["srvyr"].map(code))
    cols = answer_columns(d)
    x = clean(d, cols)
    grid = grid_columns(x)
    prof = profile_columns(x)
    sig, per_int = signals(x, d["srvyr"], grid, prof)
    z = robust_z(sig, FROZEN["signals"])
    z = z.merge(d.groupby("srvyr")["fraud"].mean().rename("fraud_share"), left_on="enumerator", right_index=True)
    z["flag"] = flags(z, FROZEN["signals"], FROZEN["threshold"], FROZEN["min_n"])
    z["score"] = regularity_score(z)

    lines = [
        "# Real-data check 2: results (Peru 2017, audited fabrication)",
        "",
        f"Interviews {len(d)}, interviewers {len(sig)}, answer columns {len(cols)}, grid items {len(grid)}, "
        f"profile columns {len(prof)}, fabricated interviews {int(d['fraud'].sum())}.",
        "",
        "## Interview level (co-primary)",
        "",
    ]
    y = d["fraud"].astype(int)
    lines += [
        f"AUC of minus nearest-neighbour distance within the interviewer: {auc(y, -per_int['nn_dist']):.2f}",
        f"AUC of minus distance from the typical interview: {auc(y, -per_int['typ_dist']):.2f}",
        "",
        f"## Ranking rule (co-primary): top {int(TOP_SHARE * 100)}% by regularity score, interviewers with n >= "
        f"{RANK_MIN_N}",
        "",
    ]
    r = z[z["n"] >= RANK_MIN_N].copy()
    fab = r["fraud_share"] >= 0.25
    k = int(np.ceil(TOP_SHARE * len(r)))
    top = r.nlargest(k, "score")
    caught = int((top["fraud_share"] >= 0.25).sum())
    honest = int((top["fraud_share"] == 0).sum())
    some = int(((top["fraud_share"] > 0) & (top["fraud_share"] < 0.25)).sum())
    p = float(hypergeom.sf(caught - 1, len(r), int(fab.sum()), k))
    lines += [
        f"Eligible interviewers {len(r)}, fabricating (>= 25%) among them {int(fab.sum())}, picked {k}.",
        f"Fabricating caught: {caught} of {int(fab.sum())} (expected at random {k * fab.mean():.1f}; one-sided "
        f"hypergeometric p = {p:.3f}). Picked with some fabrication under 25%: {some}. Honest picked: {honest}.",
        f"AUC of the regularity score (>= 25% vs rest): {auc(fab.astype(int), r['score']):.2f}; "
        f"(any fabrication vs none): {auc((r['fraud_share'] > 0).astype(int), r['score']):.2f}.",
        "",
        "## Frozen rule (|z| >= 3.5, n >= 8)",
        "",
        "| Group | Interviewers | Flagged | Wilson 95% |",
        "|---|---|---|---|",
    ]
    groups = {
        "Fabricating, >= 50%": z["fraud_share"] >= 0.5,
        "Fabricating, >= 25%": z["fraud_share"] >= 0.25,
        "Some fabrication, under 25%": (z["fraud_share"] > 0) & (z["fraud_share"] < 0.25),
        "Honest": z["fraud_share"] == 0,
    }
    for name, m in groups.items():
        kk, n = int(z.loc[m, "flag"].sum()), int(m.sum())
        lo, hi = wilson(kk, n)
        lines.append(f"| {name} | {n} | {kk} | {lo:.2f}-{hi:.2f} |")
    OUT.mkdir(parents=True, exist_ok=True)
    z.to_csv(OUT / "interviewers.csv", index=False)
    (OUT / "RESULTS_raw.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
