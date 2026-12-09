"""Manuscript figures from the consensus codes. Saves SVG files to figures/."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from common import FIGURES, ITEMS, load_ratings, load_studies

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "text.color": "black",
    "axes.labelcolor": "black", "xtick.color": "black", "ytick.color": "black",
    "axes.edgecolor": "black", "svg.fonttype": "none",
})
MODALITIES = ["Ultrasonic", "Infrared or near-infrared laser", "LiDAR", "Camera (monocular, stereo or RGB-D)"]
SHORT = ["Ultrasonic", "IR / NIR laser", "LiDAR", "Camera"]
MOD_COLOURS = ["#4C72B0", "#DD8452", "#55A868", "#C44E52"]


def item_profile(df, path):
    items = ["D1", "D2", "D3", "D4", "AIL", "U1", "U2"]
    max_level = max(ITEMS[i][1] for i in items)
    cmap = plt.get_cmap("Blues")
    colours = [cmap(0.08 + 0.6 * k / max_level) for k in range(max_level + 1)]
    fig, ax = plt.subplots(figsize=(6.3, 2.4))
    for row, item in enumerate(items):
        lo, hi = ITEMS[item]
        share = df[item].value_counts(normalize=True).reindex(range(lo, hi + 1), fill_value=0) * 100
        left = 0.0
        for level, pct in share.items():
            ax.barh(row, pct, left=left, color=colours[level], edgecolor="black", linewidth=0.4)
            if pct >= 6:
                ax.text(left + pct / 2, row, f"{pct:.0f}", ha="center", va="center",
                        color="black", fontsize=7)
            left += pct
    ax.set_yticks(range(len(items)), items)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of studies (%)")
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor=colours[k], edgecolor="black", linewidth=0.4)
               for k in range(max_level + 1)]
    ax.legend(handles, [f"Code {k}" for k in range(max_level + 1)], loc="upper left",
              bbox_to_anchor=(1.01, 1.0), frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout(pad=0.3)
    fig.savefig(path)
    plt.close(fig)


def modality_panels(df, path):
    years = np.arange(df["year"].min(), df["year"].max() + 1)
    counts = pd.crosstab(df["year"], df["B1"]).reindex(index=years, columns=MODALITIES, fill_value=0)
    ail = pd.crosstab(df["B1"], df["AIL"]).reindex(index=MODALITIES, columns=range(5), fill_value=0)

    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.4), gridspec_kw={"width_ratios": [1.6, 1]})
    bottom = np.zeros(len(years))
    for mod, col in zip(MODALITIES, MOD_COLOURS):
        a.bar(years, counts[mod], bottom=bottom, color=col, edgecolor="black", linewidth=0.4, label=SHORT[MODALITIES.index(mod)])
        bottom += counts[mod].to_numpy()
    a.set_xlabel("Publication year")
    a.set_ylabel("Studies")
    a.set_xticks(years[::2])
    a.text(-0.08, 1.02, "(a)", transform=a.transAxes, fontweight="bold")

    greys = plt.get_cmap("Greys")
    left = np.zeros(len(MODALITIES))
    for level in range(5):
        b.barh(range(len(MODALITIES)), ail[level], left=left, color=greys(0.05 + 0.16 * level),
               edgecolor="black", linewidth=0.4, label=f"AIL {level}")
        left += ail[level].to_numpy()
    b.set_yticks(range(len(MODALITIES)), SHORT)
    b.invert_yaxis()
    b.set_xlabel("Studies")
    b.text(-0.42, 1.02, "(b)", transform=b.transAxes, fontweight="bold")
    for ax in (a, b):
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    h1, l1 = a.get_legend_handles_labels()
    h2, l2 = b.get_legend_handles_labels()
    fig.legend(h1 + h2, l1 + l2, loc="lower center", ncol=5, frameon=False,
               bbox_to_anchor=(0.5, -0.02), fontsize=7)
    fig.tight_layout(pad=0.3, rect=(0, 0.14, 1, 1))
    fig.savefig(path)
    plt.close(fig)


def main():
    FIGURES.mkdir(exist_ok=True)
    df = load_ratings("consensus").join(load_studies()[["year"]])
    item_profile(df, FIGURES / "fig2_item_profile.svg")
    modality_panels(df, FIGURES / "fig3_modality_year_integration.svg")
    print("Saved figures to", FIGURES)


if __name__ == "__main__":
    main()
