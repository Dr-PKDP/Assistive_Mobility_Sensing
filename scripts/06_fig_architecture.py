"""Studies by primary sensing modality and architecture level. Saves figures/fig2_architecture_matrix.svg."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from common import FIGURES, load_ratings, load_studies

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "text.color": "black",
    "axes.labelcolor": "black", "xtick.color": "black", "ytick.color": "black",
    "axes.edgecolor": "black", "svg.fonttype": "none",
})
MODALITIES = ["Ultrasonic", "Infrared or near-infrared laser", "LiDAR", "Camera (monocular, stereo or RGB-D)"]
SHORT = ["Ultrasonic", "Infrared laser", "LiDAR", "Camera"]
LEVELS = ["1  Threshold\nranging", "2  Fusion or\nstandard learned\ndetector",
          "3  Geometric\nreconstruction or\nengineered optics", "4  Added learned\nmodule"]


def main():
    df = load_ratings("consensus")
    counts = np.zeros((4, 4), dtype=int)
    for i, m in enumerate(MODALITIES):
        sub = df[df["B1"] == m]
        for lvl in range(1, 5):
            counts[i, lvl - 1] = int((sub["ARL"] == lvl).sum())
    fig, ax = plt.subplots(figsize=(6.3, 2.5))
    ax.imshow(counts, cmap="Blues", vmin=0, vmax=counts.max() * 1.6, aspect="auto")
    for i in range(4):
        for j in range(4):
            ax.text(j, i, str(counts[i, j]), ha="center", va="center", color="black", fontsize=9)
    ax.set_xticks(range(4), LEVELS)
    ax.set_yticks(range(4), [f"{s} (n = {counts[i].sum()})" for i, s in enumerate(SHORT)])
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.set_xticks(np.arange(-0.5, 4, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, 4, 1), minor=True)
    ax.grid(which="minor", color="black", linewidth=0.5)
    ax.tick_params(which="minor", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.tight_layout()
    fig.savefig(FIGURES / "fig2_architecture_matrix.svg")


if __name__ == "__main__":
    main()
