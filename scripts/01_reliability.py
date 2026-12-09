"""Inter-rater reliability of the pre-consensus codes (analysis plan, Reliability).

Writes results/reliability.csv.
"""
import numpy as np
import pandas as pd
from sklearn.metrics import cohen_kappa_score

from common import ELIGIBILITY, ITEMS, RESULTS, bootstrap_ci, gwet_ac2, load_ratings, weighted_kappa


def main():
    a = load_ratings("rater_A")
    b = load_ratings("rater_B")
    shared = a.index.intersection(b.index)
    missing = a.index.symmetric_difference(b.index)
    if len(missing):
        print(f"Studies coded by only one rater (excluded here): {list(missing)}")
    a, b = a.loc[shared], b.loc[shared]
    elig_a, elig_b = a.copy(), b.copy()
    both = (a[ELIGIBILITY].eq("Yes").all(axis=1)) & (b[ELIGIBILITY].eq("Yes").all(axis=1))
    a, b = a[both], b[both]

    rows = []
    for item, (lo, hi) in ITEMS.items():
        x, y = a[item].to_numpy(int), b[item].to_numpy(int)
        kap = weighted_kappa(x, y, lo, hi)
        ac2 = gwet_ac2(x, y, lo, hi)
        k_ci = bootstrap_ci(lambda u, v: weighted_kappa(u, v, lo, hi), [x, y])
        a_ci = bootstrap_ci(lambda u, v: gwet_ac2(u, v, lo, hi), [x, y])
        rows.append(dict(
            item=item, n=len(x), exact_agreement=np.mean(x == y),
            within_one=np.mean(np.abs(x - y) <= 1),
            kappa_qw=kap, kappa_lo=k_ci[0], kappa_hi=k_ci[1],
            ac2_qw=ac2, ac2_lo=a_ci[0], ac2_hi=a_ci[1],
        ))
    for item in ELIGIBILITY:
        if item in elig_a and item in elig_b:
            x, y = elig_a[item].astype(str), elig_b[item].astype(str)
            rows.append(dict(item=item, n=len(x), exact_agreement=np.mean(x == y),
                             kappa_qw=cohen_kappa_score(x, y)))  # unweighted: E1 to E3 are nominal

    out = pd.DataFrame(rows)
    RESULTS.mkdir(exist_ok=True)
    out.to_csv(RESULTS / "reliability.csv", index=False, float_format="%.3f")
    print(out.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
