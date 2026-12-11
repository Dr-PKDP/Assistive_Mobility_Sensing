"""PRISMA 2020 flow diagram (SVG) from results/prisma_counts.csv."""
import pandas as pd

from common import FIGURES, RESULTS

c = pd.read_csv(RESULTS / "prisma_counts.csv").set_index("stage")["n"]
g = lambda k: int(c[[i for i in c.index if i.startswith(k)][0]])

DY = 14
W, H = 620, 484
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="DejaVu Sans, Arial, sans-serif" font-size="10" fill="black">',
         '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
         'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="black"/></marker></defs>']


def box(x, y, w, h, lines, bold_first=False):
    y = y + DY if y >= 72 else y
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="black" stroke-width="1"/>')
    n = len(lines)
    y0 = y + h / 2 - (n - 1) * 6.5 + 3.5
    for i, t in enumerate(lines):
        wt = ' font-weight="bold"' if bold_first and i == 0 else ""
        parts.append(f'<text x="{x + w / 2}" y="{y0 + i * 13}" text-anchor="middle"{wt}>{t}</text>')


def arrow(x1, y1, x2, y2):
    y1 = y1 + DY if y1 >= 72 else y1
    y2 = y2 + DY if y2 >= 72 else y2
    parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="black" stroke-width="1" marker-end="url(#a)"/>')


LX, LW, RX, RW = 20, 300, 350, 250
ident = g("Records identified: IEEE") + g("Records identified: PubMed") + g("Records identified: preliminary") + g("Records identified: OpenAlex (")
box(LX, 10, LW, 90, ["Records identified", f"IEEE Xplore (n = {g('Records identified: IEEE')})",
                     f"PubMed (n = {g('Records identified: PubMed')})",
                     f"OpenAlex (n = {g('Records identified: OpenAlex (')})",
                     f"Reports from preliminary searches (n = {g('Records identified: preliminary')})"], True)
box(RX, 10, RW, 90, ["Duplicates removed", f"(n = {g('Duplicate')})"], True)
arrow(LX + LW, 48, RX, 48)
box(LX, 100, LW, 40, ["Records screened on title and abstract", f"(n = {g('Records screened')})"], True)
arrow(LX + LW / 2, 86, LX + LW / 2, 100)
box(RX, 100, RW, 40, ["Excluded on title and abstract", f"(n = {g('Records excluded at title')})"], True)
arrow(LX + LW, 120, RX, 120)
box(LX, 168, LW, 58, ["Records screened on abstract", f"(n = {g('Records assessed at abstract')})",
                      f"Preliminary-search records passed directly (n = {g('Preliminary-search')})"], True)
arrow(LX + LW / 2, 140, LX + LW / 2, 168)
box(RX, 168, RW, 58, ["Excluded before retrieval", f"On abstract (n = {g('Records excluded at abstract')})",
                      f"No verifiable DOI (n = {g('Reports removed')})"], True)
arrow(LX + LW, 197, RX, 197)
box(LX, 254, LW, 52, ["Reports sought for retrieval", f"(n = {g('Reports sought')})",
                      f"Includes reports from additional searching (n = {g('Reports identified through')})"], True)
arrow(LX + LW / 2, 226, LX + LW / 2, 254)
box(RX, 254, RW, 40, ["Reports not retrieved", f"(n = {g('Reports not retrieved')})"], True)
arrow(LX + LW, 274, RX, 274)
box(LX, 322, LW, 40, ["Reports assessed for eligibility", f"(n = {g('Reports assessed')})"], True)
arrow(LX + LW / 2, 306, LX + LW / 2, 322)
box(RX, 322, RW, 90, ["Reports excluded (n = %d)" % (g('Reports excluded: no ground') + g('Reports excluded: no stated') + g('Reports excluded: not a') + g('Reports excluded: full text')),
                      f"No ground-plane hazard function (n = {g('Reports excluded: no ground')})",
                      f"No visually impaired user population (n = {g('Reports excluded: no stated')})",
                      f"Not a primary study (n = {g('Reports excluded: not a')})",
                      f"Full text not in English (n = {g('Reports excluded: full text')})"], True)
arrow(LX + LW, 342, RX, 342)
box(LX, 420, LW, 40, ["Studies included in the review", f"(n = {g('Studies included')})"], True)
arrow(LX + LW / 2, 362, LX + LW / 2, 420)
parts.append("</svg>")
FIGURES.mkdir(exist_ok=True)
(FIGURES / "fig1_prisma_flow.svg").write_text("\n".join(parts))
print("saved", ident)
