"""Descriptive tables from the consensus codes: modality profile and study-level listing.

Writes results/table_modality_profile.csv and results/table_studies.csv.
"""
import numpy as np
import pandas as pd

from common import RESULTS, load_ratings, load_studies


def reported(s):
    s = s.fillna("").astype(str).str.strip()
    return ~(s.eq("") | s.str.upper().str.startswith("NR"))


def main():
    RESULTS.mkdir(exist_ok=True)
    df = load_ratings("consensus").join(load_studies()[["year", "reference"]], how="left")
    df["year"] = df["year"].astype(int)
    rows = []
    for mod, g in df.groupby("B1"):
        r = dict(modality=mod, n=len(g), year_median=g["year"].median(),
                 ARL_median=g["ARL"].median(), AIL_median=g["AIL"].median(),
                 DVR_median=g["DVR"].median(), UVR_median=g["UVR"].median(),
                 cost_reported=int(reported(g["B6"]).sum()),
                 power_reported=int(reported(g["B7"]).sum()),
                 latency_reported=int(reported(g["B8"]).sum()),
                 vi_trial=int((g["AIL"] >= 3).sum()))
        for col in ("B3", "B4", "B5"):
            for k, v in g[col].value_counts().items():
                r[f"{col}:{k}"] = int(v)
        for k, v in g["B9"].value_counts().items():
            r[f"B9:{k}"] = int(v)
        rows.append(r)
    allr = dict(modality="All", n=len(df), year_median=df["year"].median(),
                ARL_median=df["ARL"].median(), AIL_median=df["AIL"].median(),
                DVR_median=df["DVR"].median(), UVR_median=df["UVR"].median(),
                cost_reported=int(reported(df["B6"]).sum()),
                power_reported=int(reported(df["B7"]).sum()),
                latency_reported=int(reported(df["B8"]).sum()),
                vi_trial=int((df["AIL"] >= 3).sum()))
    for col in ("B3", "B4", "B5"):
        for k, v in df[col].value_counts().items():
            allr[f"{col}:{k}"] = int(v)
    for k, v in df["B9"].value_counts().items():
        allr[f"B9:{k}"] = int(v)
    rows.append(allr)
    prof = pd.DataFrame(rows).fillna(0)
    prof.to_csv(RESULTS / "table_modality_profile.csv", index=False)
    print(prof.T.to_string(header=False))
    cols = ["year", "B1", "B2", "B3", "B4", "B5", "B9", "ARL", "AIL", "D1", "D2", "D3", "D4", "DVR",
            "U1", "U2", "UVR", "participants_total", "participants_vi"]
    df[cols].sort_values(["B1", "year"]).to_csv(RESULTS / "table_studies.csv")


if __name__ == "__main__":
    main()
