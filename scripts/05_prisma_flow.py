"""PRISMA 2020 flow diagram (SVG) from results/prisma_counts.csv."""
import pandas as pd

from common import FIGURES, RESULTS

c = pd.read_csv(RESULTS / "prisma_counts.csv").set_index("stage")["n"]
g = lambda k: int(c[[i for i in c.index if i.startswith(k)][0]])

BW = 210          # width of every box
LH = 13           # line pitch
PAD = 12          # vertical padding inside a box
GAP = 28          # length of every vertical arrow
COLGAP = 40       # length of every horizontal arrow
LX = 15
RX = LX + BW + COLGAP
W = RX + BW + 15

parts = []


def height(n):
    return n * LH + PAD


def box(x, mid, lines, nbold=1):
    """Box centred vertically on `mid`; the first `nbold` lines are bold."""
    n = len(lines)
    h = height(n)
    y = mid - h / 2
    parts.append(f'<rect x="{x}" y="{y:.1f}" width="{BW}" height="{h}" fill="white" stroke="black" stroke-width="1"/>')
    y0 = y + PAD / 2 + 10
    for i, t in enumerate(lines):
        wt = ' font-weight="bold"' if i < nbold else ""
        parts.append(f'<text x="{x + BW / 2}" y="{y0 + i * LH:.1f}" text-anchor="middle"{wt}>{t}</text>')
    return y, y + h


def arrow(x1, y1, x2, y2):
    parts.append(f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="black" stroke-width="1" marker-end="url(#a)"/>')


excl = (g('Reports excluded: no ground') + g('Reports excluded: no stated')
        + g('Reports excluded: not a') + g('Reports excluded: full text'))
rows = [
    (["Records identified", f"IEEE Xplore (n = {g('Records identified: IEEE')})",
      f"PubMed (n = {g('Records identified: PubMed')})",
      f"OpenAlex (n = {g('Records identified: OpenAlex (')})",
      f"Preliminary searches (n = {g('Records identified: preliminary')})"], 1,
     ["Duplicates removed", f"(n = {g('Duplicate')})"], 1),
    (["Records screened on", "title and abstract", f"(n = {g('Records screened')})"], 2,
     ["Excluded on title", "and abstract", f"(n = {g('Records excluded at title')})"], 2),
    (["Records screened", "on abstract", f"(n = {g('Records assessed at abstract')})",
      "Preliminary-search records", f"passed directly (n = {g('Preliminary-search')})"], 2,
     ["Excluded before retrieval", f"On abstract (n = {g('Records excluded at abstract')})",
      f"No verifiable DOI (n = {g('Reports removed')})"], 1),
    (["Reports sought", "for retrieval", f"(n = {g('Reports sought')})",
      "Includes additional", f"searching (n = {g('Reports identified through')})"], 2,
     ["Reports not retrieved", f"(n = {g('Reports not retrieved')})"], 1),
    (["Reports assessed", "for eligibility", f"(n = {g('Reports assessed')})"], 2,
     [f"Reports excluded (n = {excl})", "No ground-plane hazard",
      f"function (n = {g('Reports excluded: no ground')})", "No visually impaired",
      f"user population (n = {g('Reports excluded: no stated')})",
      f"Not a primary study (n = {g('Reports excluded: not a')})",
      f"Full text not in English (n = {g('Reports excluded: full text')})"], 1),
    (["Studies included", "in the review", f"(n = {g('Studies included')})"], 2, None, 0),
]

top = 10
prev_bottom = None
mids = []
for left, nb, right, rnb in rows:
    h = height(len(left))
    if prev_bottom is None:
        mid = top + max(height(len(left)), height(len(right or []))) / 2
    else:
        mid = prev_bottom + GAP + h / 2
    y_top, y_bot = box(LX, mid, left, nb)
    if prev_bottom is not None:
        arrow(LX + BW / 2, prev_bottom, LX + BW / 2, y_top)
    if right:
        box(RX, mid, right, rnb)
        arrow(LX + BW, mid, RX, mid)
    prev_bottom = y_bot
    mids.append(mid)

H = int(prev_bottom + 10)
head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        'font-family="DejaVu Sans, Arial, sans-serif" font-size="10" fill="black">'
        '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
        'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="black"/></marker></defs>')
FIGURES.mkdir(exist_ok=True)
(FIGURES / "fig1_prisma_flow.svg").write_text("\n".join([head] + parts + ["</svg>"]))
print("saved", W, H)
