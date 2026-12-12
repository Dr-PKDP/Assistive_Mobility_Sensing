"""Shared loading, item definitions and agreement statistics."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
RESULTS = ROOT / "results"

# Scored items and their admissible ranges (codebook Parts C to E).
ITEMS = {
    "ARL": (1, 4),
    "AIL": (0, 4),
    "D1": (0, 2),
    "D2": (0, 3),
    "D3": (0, 3),
    "D4": (0, 3),
    "U1": (0, 3),
    "U2": (0, 2),
}
DVR_ITEMS = ["D1", "D2", "D3", "D4"]
UVR_ITEMS = ["U1", "U2"]
ELIGIBILITY = ["E1", "E2", "E3"]


def load_ratings(name):
    """Read a ratings file and check every scored code against its range."""
    df = pd.read_csv(DATA / f"ratings_{name}.csv", dtype={"study_id": str})
    df = df.set_index("study_id").sort_index()
    if name == "consensus":
        df = df[df[ELIGIBILITY].eq("Yes").all(axis=1)].copy()
    for item, (lo, hi) in ITEMS.items():
        bad = df[(df[item] < lo) | (df[item] > hi)]
        if len(bad):
            raise ValueError(f"{name}: {item} out of range for {list(bad.index)}")
    for col in ("participants_total", "participants_vi", "trials_per_participant"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["DVR"] = df[DVR_ITEMS].sum(axis=1)
    df["UVR"] = df[UVR_ITEMS].sum(axis=1)
    return df


def load_studies():
    return pd.read_csv(DATA / "studies.csv", dtype={"study_id": str}).set_index("study_id")


def quadratic_weights(q):
    k = np.arange(q)
    return 1.0 - (k[:, None] - k[None, :]) ** 2 / (q - 1) ** 2


def weighted_kappa(a, b, lo, hi):
    """Cohen's kappa with quadratic weights over the fixed category range lo..hi."""
    q = hi - lo + 1
    w = quadratic_weights(q)
    a = np.asarray(a) - lo
    b = np.asarray(b) - lo
    n = len(a)
    obs = np.zeros((q, q))
    for i, j in zip(a, b):
        obs[i, j] += 1
    obs /= n
    exp = np.outer(obs.sum(1), obs.sum(0))
    po, pe = (w * obs).sum(), (w * exp).sum()
    return np.nan if pe == 1 else (po - pe) / (1 - pe)


def gwet_ac2(a, b, lo, hi):
    """Gwet's AC2 with quadratic weights for two raters (Gwet, 2014, ch. 3)."""
    q = hi - lo + 1
    w = quadratic_weights(q)
    a = np.asarray(a) - lo
    b = np.asarray(b) - lo
    pa = np.mean(w[a, b])
    pi = (np.bincount(a, minlength=q) + np.bincount(b, minlength=q)) / (2 * len(a))
    pe = w.sum() / (q * (q - 1)) * np.sum(pi * (1 - pi))
    return (pa - pe) / (1 - pe)


def bootstrap_ci(stat, arrays, n_boot=5000, seed=1, level=0.95):
    """Percentile interval from study-level resampling of paired arrays."""
    rng = np.random.default_rng(seed)
    n = len(arrays[0])
    vals = []
    for _ in range(n_boot):
        idx = rng.integers(0, n, n)
        v = stat(*[np.asarray(x)[idx] for x in arrays])
        if np.isfinite(v):
            vals.append(v)
    tail = (1 - level) / 2 * 100
    return np.percentile(vals, [tail, 100 - tail])
