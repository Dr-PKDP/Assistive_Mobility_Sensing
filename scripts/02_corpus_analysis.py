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


def plant(x_sorted, y_sorted, r, n):
    zx = RNG.standard_normal(n)
    zy = r * zx + np.sqrt(1 - r * r) * RNG.standard_normal(n)
    xs = x_sorted[stats.rankdata(zx, "ordinal").astype(int) - 1]
    ys = y_sorted[stats.rankdata(zy, "ordinal").astype(int) - 1]
    return xs, ys


def positive_control(df, tests, observed_p, latent=tuple(np.round(np.arange(0, 0.81, 0.05), 2)), reps=2000):
    """For each planned test, detection rate of the Spearman test when an association of
    known size is planted in data that keep the observed marginal distributions of the two
    variables. A planted association counts as detected when the Holm-adjusted p-value of
    that test, computed with the other four tests at their observed p-values, is below 0.05."""
    rows = []
    for k, (label, xc, yc) in enumerate(tests):
        x_sorted, y_sorted = np.sort(df[xc].to_numpy()), np.sort(df[yc].to_numpy())
        n = len(df)
        for r in latent:
            hits, rhos = 0, []
            for _ in range(reps):
                xs, ys = plant(x_sorted, y_sorted, r, n)
                rho, p = stats.spearmanr(xs, ys)
                pv = np.array(observed_p, dtype=float)
                pv[k] = p
                hits += holm(pv)[k] < 0.05
                rhos.append(rho)
            rows.append(dict(test=label, latent_r=r, mean_observed_rho=np.mean(rhos),
                             detection_rate=hits / reps))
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
        association(df, "ARL", "DVR", "A1 ARL vs DVR"),
        association(df, "ARL", "AIL", "A2 ARL vs AIL"),
        association(df, "year", "ARL", "A3a year vs ARL"),
        association(df, "year", "DVR", "A3b year vs DVR"),
        association(df, "year", "AIL", "A3c year vs AIL"),
    ]
    assoc = pd.DataFrame(tests)
    assoc["p_holm"] = holm(assoc["p"].to_numpy())
    assoc.to_csv(RESULTS / "associations.csv", index=False, float_format="%.4g")
    print(assoc.round(3).to_string(index=False), "\n")

    # Positive control for each planned test
    plan = [("A1 ARL vs DVR", "ARL", "DVR"), ("A2 ARL vs AIL", "ARL", "AIL"),
            ("A3a year vs ARL", "year", "ARL"), ("A3b year vs DVR", "year", "DVR"),
            ("A3c year vs AIL", "year", "AIL")]
    pc = positive_control(df, plan, assoc["p"].to_numpy())
    pc.to_csv(RESULTS / "positive_control.csv", index=False, float_format="%.3f")
    for label, grp_pc in pc.groupby("test", sort=False):
        ok = grp_pc[grp_pc["detection_rate"] >= 0.8]
        if len(ok):
            print(f"{label}: smallest planted association detected in >=80% of replicates: "
                  f"latent r {ok['latent_r'].min():.2f}, mean observed rho {ok['mean_observed_rho'].iloc[0]:.3f}")
        else:
            print(f"{label}: no planted association reached 80% detection")
    print()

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
    s2 = association(dev, "ARL", "DVR", "S2 A1 in AIL>=1")
    sens.append(dict(analysis=s2["test"], n=s2["n"], rho=s2["rho"], ci_lo=s2["ci_lo"],
                     ci_hi=s2["ci_hi"], p=s2["p"]))
    for mod in sorted(df["B1"].unique()):
        sub = df[df["B1"] != mod]
        rho, p = stats.spearmanr(sub["ARL"], sub["DVR"])
        lo, hi = bootstrap_ci(spearman, [sub["ARL"].to_numpy(), sub["DVR"].to_numpy()], n_boot=10000, seed=3)
        sens.append(dict(analysis=f"S3 A1 without {mod}", n=len(sub), rho=rho, ci_lo=lo, ci_hi=hi, p=p))
    # S4: one report of each pair that shares an evaluation, in all eight combinations
    from itertools import product
    pairs = [("Silva2025", "I0051"), ("Herdt2026", "Herdt2026thesis"), ("P0010", "Stahl2022")]
    plan4 = [("A1 ARL vs DVR", "ARL", "DVR"), ("A2 ARL vs AIL", "ARL", "AIL"),
             ("A3a year vs ARL", "year", "ARL"), ("A3b year vs DVR", "year", "DVR"),
             ("A3c year vs AIL", "year", "AIL")]
    rows4 = []
    for combo in product(*pairs):
        sub = df.drop(index=[i for pr in pairs for i in pr if i not in combo])
        res = [stats.spearmanr(sub[x], sub[y]) for _, x, y in plan4]
        ph = holm(np.array([r[1] for r in res]))
        for (lab, _, _), r, h in zip(plan4, res, ph):
            rows4.append(dict(test=lab, n=len(sub), rho=r[0], p=r[1], p_holm=h))
    rows4 = pd.DataFrame(rows4)
    dup = rows4.groupby("test", sort=False).agg(n=("n", "first"), rho_min=("rho", "min"), rho_max=("rho", "max"),
                                                p_holm_min=("p_holm", "min"), p_holm_max=("p_holm", "max")).reset_index()
    dup.to_csv(RESULTS / "sensitivity_duplicates.csv", index=False, float_format="%.4g")
    print(dup.round(3).to_string(index=False))
    sens = pd.DataFrame(sens)
    sens.to_csv(RESULTS / "sensitivity.csv", index=False, float_format="%.4g")
    print(sens.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
