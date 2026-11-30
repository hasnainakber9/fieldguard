"""Real-data check of the frozen signals on audited fabrication (see PREREG.md in this folder).

    uv run python experiments/ai_fabrication/real_data/venezuela.py <folder with VEN_fraud_data.dta>

Data: Castorena, Cohen, Lupu and Zechmeister (2023), Harvard Dataverse doi:10.7910/DVN/LS6M3L (CC0). Not stored in
this repository. Writes results to results/real_venezuela/.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from analysis import FROZEN, wilson  # noqa: E402
from signatures import flags, robust_z  # noqa: E402

OUT = HERE.parent / "results" / "real_venezuela"
MISSING_FROM = 777777
# LAPOP substantive item names; paradata, contact attempts, reviewer fields and identifiers do not match.
ANSWER_RE = re.compile(
    r"(q\d+[a-z]*|a4|l1|aoj\d+|b\d+[a-z]?|ros\d+|ing4|eff\d+|pn4|exc\d+[a-z]*|exc7new|vb\d+|pol1|ed|www1|r\d+[a-z]?|ur)"
)


def load(folder: Path) -> pd.DataFrame:
    d = pd.read_stata(folder / "VEN_fraud_data.dta", convert_categoricals=False)
    return d


def answer_columns(d: pd.DataFrame) -> list[str]:
    return [c for c in d.columns if ANSWER_RE.fullmatch(c) and pd.api.types.is_numeric_dtype(d[c])]


def clean(d: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    x = d[cols].astype(float)
    return x.mask(x >= MISSING_FROM)


def grid_columns(x: pd.DataFrame) -> list[str]:
    out = []
    for c in x.columns:
        v = x[c].dropna()
        if len(v) and (v == v.round()).all() and set(v.unique()) == set(range(1, 8)):
            out.append(c)
    return out


def profile_columns(x: pd.DataFrame) -> list[str]:
    return [c for c in x.columns if x[c].nunique(dropna=True) >= 3]


def signals(x: pd.DataFrame, enum: pd.Series, grid: list[str], prof_cols: list[str]) -> tuple[pd.DataFrame, pd.DataFrame]:
    prof = x[prof_cols]
    med = prof.median()
    mad = (prof - med).abs().median() * 1.4826
    z = ((prof - med) / mad.replace(0, np.nan)).clip(-6, 6)
    z = z.loc[:, z.notna().any()]
    per_interview = pd.DataFrame(index=x.index)
    per_interview["typ_dist"] = np.sqrt((z**2).mean(axis=1))
    per_interview["nn_dist"] = np.nan
    rows = []
    for e, idx in enum.groupby(enum).groups.items():
        zi = z.loc[idx]
        dist = per_interview.loc[idx, "typ_dist"]
        zf = zi.fillna(0).to_numpy()
        if len(zf) > 1:
            dm = np.sqrt(((zf[:, None, :] - zf[None, :, :]) ** 2).mean(axis=2))
            np.fill_diagonal(dm, np.inf)
            nn = dm.min(axis=1)
            per_interview.loc[idx, "nn_dist"] = nn
            spread = float(np.median(nn))
        else:
            spread = float("nan")
        rows.append(
            {
                "enumerator": e,
                "n": len(idx),
                "grid_sd": float(x.loc[idx, grid].std(axis=1, ddof=0).mean()),
                "typicality": float(dist.mean()),
                "spread": spread,
            }
        )
    return pd.DataFrame(rows), per_interview


def auc(y: pd.Series, s: pd.Series) -> float:
    ok = s.notna()
    return float(roc_auc_score(y[ok], s[ok])) if y[ok].nunique() == 2 else float("nan")


def main() -> None:
    folder = Path(sys.argv[1])
    d = load(folder)
    cols = answer_columns(d)
    x = clean(d, cols)
    grid = grid_columns(x)
    prof = profile_columns(x)
    # Interviewers are named in the source file. Never write names out: replace them with pseudonymous codes.
    names = sorted(d["srvyr"].unique())
    code = {n: f"I{i + 1:02d}" for i, n in enumerate(names)}
    d = d.assign(srvyr=d["srvyr"].map(code))
    sig, per_int = signals(x, d["srvyr"], grid, prof)
    z = robust_z(sig, FROZEN["signals"])
    share = d.groupby("srvyr")["likelyfraud"].mean().rename("fraud_share")
    z = z.merge(share, left_on="enumerator", right_index=True)
    z["flag"] = flags(z, FROZEN["signals"], FROZEN["threshold"], FROZEN["min_n"])
    z["max_abs_z"] = z[FROZEN["signals"]].abs().max(axis=1)

    lines = [
        "# Real-data check: results (Venezuela 2016-17, audited fabrication)",
        "",
        f"Interviews {len(d)}, interviewers {len(sig)}, answer columns {len(cols)}, "
        f"7-point grid items {len(grid)}, profile columns used {len(prof)}.",
        f"Grid items: {', '.join(grid)}",
        "",
        "## Primary: frozen rule (any |z| >= 3.5 on grid_sd, spread, typicality; n >= 8)",
        "",
        "| Group | Interviewers | Flagged | Wilson 95% |",
        "|---|---|---|---|",
    ]
    groups = {
        "Fabricating, >= 50% of interviews flagged": z["fraud_share"] >= 0.5,
        "Fabricating, >= 25% (primary)": z["fraud_share"] >= 0.25,
        "Some fabrication, under 25%": (z["fraud_share"] > 0) & (z["fraud_share"] < 0.25),
        "Honest (no flagged interview)": z["fraud_share"] == 0,
    }
    for name, m in groups.items():
        k, n = int(z.loc[m, "flag"].sum()), int(m.sum())
        lo, hi = wilson(k, n)
        lines.append(f"| {name} | {n} | {k} | {lo:.2f}-{hi:.2f} |")
    lines += ["", "## Ranking (interviewer level)", "", "| Signal | AUC, >= 25% | AUC, >= 50% | Spearman z vs fraud share | "
              "median z, fabricating (>= 25%) | median z, honest |", "|---|---|---|---|---|---|"]
    fab25 = (z["fraud_share"] >= 0.25).astype(int)
    fab50 = (z["fraud_share"] >= 0.5).astype(int)
    for s in [*FROZEN["signals"], "max_abs_z"]:
        col = z[s].abs() if s != "max_abs_z" else z[s]
        rho = spearmanr(z[s], z["fraud_share"], nan_policy="omit").statistic if s != "max_abs_z" else float("nan")
        mf = z.loc[fab25 == 1, s].median()
        mh = z.loc[z["fraud_share"] == 0, s].median()
        lines.append(f"| {s} | {auc(fab25, col):.2f} | {auc(fab50, col):.2f} | {rho:.2f} | {mf:.2f} | {mh:.2f} |")
    flagged_fab = z[(z["flag"]) & (z["fraud_share"] >= 0.25)]
    signs = []
    for _, r in flagged_fab.iterrows():
        hit = [s for s in FROZEN["signals"] if abs(r[s]) >= FROZEN["threshold"]]
        signs.append(", ".join(f"{s} {r[s]:+.1f}" for s in hit))
    lines += ["", "Flagged fabricating interviewers (signal and z): " + ("; ".join(signs) if signs else "none")]
    y = d["likelyfraud"].astype(int)
    lines += [
        "",
        "## Interview level (likelyfraud)",
        "",
        f"AUC of distance from the typical interview: {auc(y, per_int['typ_dist']):.2f} "
        f"(lower distance = more typical; AUC of the negative: {auc(y, -per_int['typ_dist']):.2f}).",
        f"AUC of nearest-neighbour distance within the interviewer: {auc(y, per_int['nn_dist']):.2f} "
        f"(AUC of the negative: {auc(y, -per_int['nn_dist']):.2f}).",
    ]
    OUT.mkdir(parents=True, exist_ok=True)
    z.to_csv(OUT / "interviewers.csv", index=False)
    (OUT / "RESULTS_raw.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
