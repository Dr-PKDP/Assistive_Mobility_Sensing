# Assistive Mobility Sensing: study-level assessment data and code

Data, coding manual and analysis code for the study-level assessment in *Sensing Technologies for Ground-Plane Hazard Detection for Visually Impaired Pedestrians* (Sections 3 and 5 and the Supplementary Material).

## Contents

```
protocol/
  codebook.md          Coding manual: eligibility, descriptive fields, architecture level (ASS),
                       detection-level items (D1 to D4), assistive integration level (AIL)
                       and user-level items (U1, U2)
  analysis_plan.md     Analyses fixed before coding, including the positive control
data/
  studies.csv          Included studies with full reference and publication year
  ratings_template.csv Column layout for a rater's codes
  ratings_rater_A.csv  Independent codes, rater A
  ratings_rater_B.csv  Independent codes, rater B
  ratings_consensus.csv Codes after consensus
scripts/
  common.py            Item ranges, data loading, weighted kappa, Gwet's AC2, bootstrap
  01_reliability.py    Inter-rater agreement on pre-consensus codes
  02_corpus_analysis.py Item distributions, associations with Holm correction,
                       positive control, sensitivity analyses
  03_figures.py        Figures 2 and 3 (SVG)
results/               Tables written by the scripts
figures/               Figures written by the scripts
```

## Running

```bash
pip install -r requirements.txt
cd scripts
python 01_reliability.py
python 02_corpus_analysis.py
python 03_figures.py
```

Every number in Section 5 and in the reliability statement of Section 3 is produced by these three scripts from the files in `data/`.
