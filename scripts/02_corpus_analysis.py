"""Descriptive results, association analyses, positive control and sensitivity
analyses on the consensus codes (analysis plan, sections 2 to 5).

Writes results/item_distributions.csv, results/ail_by_modality.csv,
results/modality_by_year.csv, results/associations.csv,
results/positive_control.csv and results/sensitivity.csv.
"""
import numpy as np
import pandas as pd
from scipy import stats

from common import ITEMS, RESULTS, bootstrap_ci, load_ratings, load_studies

RNG = np.random.default_rng(2027)


def spearman(x, y):
    return stats.spearmanr(x, y)[0]


def association(df, x, y, label):
    rho, p = stats.spearmanr(df[x], df[y])
    lo, hi = bootstrap_ci(spearman, [df[x].to_numpy(), df[y].to_numpy()], n_boot=10000, seed=3)
    return dict(test=label, n=len(df), rho=rho, ci_lo=lo, ci_hi=hi, p=p)


def holm(pvals):
    order = np.argsort(pvals)
    m = len(pvals)
    adj = np.empty(m)
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, (m - rank) * pvals[i])
        adj[i] = min(running, 1.0)
    return adj


def positive_control(x, y, latent=(0, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7), reps=2000):
    """Detection rate of the Spearman test when an association of known size is
    planted in data that keep the observed marginal distributions of x and y."""
    x_sorted, y_sorted = np.sort(x), np.sort(y)
    n = len(x)
    rows = []
    for r in latent:
        hits, rhos = 0, []
        for _ in range(reps):
            zx = RNG.standard_normal(n)
            zy = r * zx + np.sqrt(1 - r * r) * RNG.standard_normal(n)
            xs = x_sorted[stats.rankdata(zx, "ordinal").astype(int) - 1]
            ys = y_sorted[stats.rankdata(zy, "ordinal").astype(int) - 1]
            rho, p = stats.spearmanr(xs, ys)
            rhos.append(rho)
            hits += p < 0.05
        rows.append(dict(latent_r=r, mean_observed_rho=np.mean(rhos), detection_rate=hits / reps))
    return pd.DataFrame(rows)


def main():
    RESULTS.mkdir(exist_ok=True)
    studies = load_studies()
    df = load_ratings("consensus").join(studies[["year"]], how="left")
    if df["year"].isna().any():
        raise ValueError(f"Missing year for {list(df.index[df['year'].isna()])}")
    print(f"Consensus corpus: n = {len(df)}\n")

    # 1. Item distributions
    dist = []
    for item, (lo, hi) in list(ITEMS.items()) + [("DVR", (0, 11)), ("UVR", (0, 5))]:
        counts = df[item].value_counts().reindex(range(lo, hi + 1), fill_value=0)
        for level, c in counts.items():
            dist.append(dict(item=item, level=level, count=c, percent=100 * c / len(df)))
    dist = pd.DataFrame(dist)
    dist.to_csv(RESULTS / "item_distributions.csv", index=False, float_format="%.1f")
    print(dist.pivot(index="item", columns="level", values="count").fillna("").to_string(), "\n")

    # 2. AIL by modality
    ail = pd.crosstab(df["B1"], df["AIL"], margins=True)
    ail.to_csv(RESULTS / "ail_by_modality.csv")
    print(ail.to_string(), "\n")

    # 3. Detection-level items by integration level
    grp = df.assign(device=np.where(df["AIL"] >= 1, "AIL>=1", "AIL=0")).groupby("device")
    print(grp[["D1", "D2", "D3", "D4", "DVR"]].mean().round(2).to_string(), "\n")

    # 4. Publications by modality and year
    pd.crosstab(df["year"], df["B1"]).to_csv(RESULTS / "modality_by_year.csv")
    print(df.groupby("B1")["year"].agg(["count", "median", "min", "max"]).to_string(), "\n")

    # Associations A1 to A3 with Holm correction
    tests = [
        association(df, "ASS", "DVR", "A1 ASS vs DVR"),
        association(df, "ASS", "AIL", "A2 ASS vs AIL"),
        association(df, "year", "ASS", "A3a year vs ASS"),
        association(df, "year", "DVR", "A3b year vs DVR"),
        association(df, "year", "AIL", "A3c year vs AIL"),
    ]
    assoc = pd.DataFrame(tests)
    assoc["p_holm"] = holm(assoc["p"].to_numpy())
    assoc.to_csv(RESULTS / "associations.csv", index=False, float_format="%.4g")
    print(assoc.round(3).to_string(index=False), "\n")

    # Positive control for A1
    pc = positive_control(df["ASS"].to_numpy(), df["DVR"].to_numpy())
    pc.to_csv(RESULTS / "positive_control.csv", index=False, float_format="%.3f")
    detectable = pc.loc[pc["detection_rate"] >= 0.8, "mean_observed_rho"]
    print(pc.round(2).to_string(index=False))
    if len(detectable):
        print(f"Smallest observed rho detected in >=80% of replicates: {detectable.min():.2f}\n")

    # Sensitivity analyses
    sens = []
    for cut in (5, 15):
        # U1 keeps four levels (0 none, 1 one to four or not stated, 2 five up to the cut-off,
        # 3 at or above the cut-off); the baseline cut-off is 10.
        n_part = df["participants_total"]
        u1_alt = np.where(n_part.isna(), df["U1"],
                          np.select([n_part == 0, n_part < 5, n_part < cut], [0, 1, 2], 3))
        sens.append(dict(analysis=f"S1 U1 top level from {cut} participants", n=len(df),
                         mean_UVR=float(np.mean(u1_alt + df["U2"]))))
    dev = df[df["AIL"] >= 1]
    s2 = association(dev, "ASS", "DVR", "S2 A1 in AIL>=1")
    sens.append(dict(analysis=s2["test"], n=s2["n"], rho=s2["rho"], ci_lo=s2["ci_lo"],
                     ci_hi=s2["ci_hi"], p=s2["p"]))
    for mod in sorted(df["B1"].unique()):
        sub = df[df["B1"] != mod]
        rho, p = stats.spearmanr(sub["ASS"], sub["DVR"])
        sens.append(dict(analysis=f"S3 A1 without {mod}", n=len(sub), rho=rho, p=p))
    sens = pd.DataFrame(sens)
    sens.to_csv(RESULTS / "sensitivity.csv", index=False, float_format="%.4g")
    print(sens.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
