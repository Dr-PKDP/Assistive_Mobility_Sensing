# Validation-Reporting Analysis — Ground-Plane Hazard Sensing Review

Data and analysis code supporting the validation-reporting scoring exercise
in *"Sensing Technologies for Ground-Plane Hazard Detection in Assistive
Mobility Devices for the Visually Impaired: A Task-Specific Review and
Assessment of Validation Reporting"* (Section 5 and Section 7).

Every number, statistical test, and figure in the paper's validation-reporting
analysis can be reproduced from the data in this repository using the
scripts in `scripts/`.

## What this is

Forty-two primary studies on ground-plane hazard sensing (ultrasonic,
infrared, LiDAR, and camera-based) were identified; forty-one of them report
enough methodological detail to be scored against two rubrics:

- **ASS (Architectural Sophistication Score)**, 1–4: how architecturally
  complex the detection method is.
- **VRS (Validation Reporting Score)**, 0–4: how completely the study
  reports its own validation, one point each for sample-size or
  dataset-scale disclosure, explicit test-condition reporting, real
  target-population or human-subjects validation, and stratified (rather
  than pooled) accuracy reporting. VRS scores reporting completeness, not
  the underlying experimental validity of a study's results.

The central finding is that these two scores are statistically uncorrelated
across the corpus (Spearman's ρ = 0.205, p = 0.198). Architectural
complexity shows an uncorrected positive association with publication year
(p = 0.026), but this does not survive Bonferroni correction for the six
exploratory tests reported in Section 5 (corrected p = 0.156) — so the
field has not shown a statistically confirmed shift toward either more
complex methods or more complete validation reporting over the review
period, only a descriptive trend in the former. The full rubric
definitions are in Table 7 of the paper.

## Repository structure

```
data/
  scored_studies.json        The 41-study scored corpus: ASS, VRS (with all
                              four sub-criteria), modality, publication year,
                              and citation metadata for each study. Each key
                              is Surname[N], where N is the study's current
                              reference number in the paper's bibliography.
  accuracy_subset.json       The 12 studies (of 41) reporting a single-task
                              accuracy figure clean enough for direct
                              comparison, with the exact source figure(s)
                              each percentage was derived from.
  intra_rater_recheck.json   The 9-study blind re-scoring exercise
                              (Section 7): independently re-derived ASS/VRS
                              with reasoning recorded before comparison to
                              the original scores.

scripts/
  01_corpus_analysis.py        Main corpus-wide correlation, ASS>=3 vs
                                ASS<=2 breakdown, boundary cases, VRS
                                sub-criterion breakdown, modality comparison,
                                and the Bonferroni correction across all six
                                exploratory tests reported in Section 5 (the
                                four tests not computed directly in this
                                script are computed here from the same data
                                rather than hardcoded, so this file cannot
                                silently drift out of sync with 02 and 03).
  02_temporal_trend.py         Year-vs-ASS/VRS analysis, bootstrap CI,
                                median-split test, regenerates Fig. 3.
  03_accuracy_vs_rigor.py      Tests whether headline accuracy correlates
                                with validation-reporting completeness (it
                                doesn't, and if anything trends negative).
  04_intra_rater_reliability.py  Reproduces the Section 7 reliability check
                                  (agreement %, weighted Cohen's kappa).
  05_generate_fig2.py           Regenerates Fig. 2 (ASS/VRS bubble chart).

figures/
  Output directory for regenerated figures (created on first run).
```

## Running the analysis

```bash
pip install -r requirements.txt
cd scripts
python 01_corpus_analysis.py
python 02_temporal_trend.py
python 03_accuracy_vs_rigor.py
python 04_intra_rater_reliability.py
python 05_generate_fig2.py
```

Each script prints its results alongside the corresponding value as stated
in the paper, so any discrepancy is immediately visible. As of this version
of the repository, every printed value matches the paper exactly.

## Corrections found during this project

One correction was found and fixed while preparing this analysis, and is
documented in the paper's Section 7 for transparency: a stale
citation-number lookup. One study's reference number had shifted during a
later reference-list edit without the corresponding year lookup being
updated, causing its publication year to be read from a different,
unrelated reference (a laser safety standard) that happened to share a
nearby citation number at the time. The affected study's year was
corrected from 2014 to 2024; every year-dependent number in
`02_temporal_trend.py`'s output, and in the paper's Section 5, reflects the
corrected value.

This correction is applied in the data files as shipped; running the
scripts reproduces the paper's final, corrected numbers, not the
intermediate incorrect ones.

Separately, one study originally considered for this corpus
(Chaudhary and Verma, an EfficientNet-based road-surface classifier with
spatial-channel attention) was ultimately excluded from the scored corpus:
it assesses general road-surface quality rather than evaluating discrete
pothole or bump detection, so it does not meet the paper's inclusion
criterion (Section 3). It is discussed in Section 4.4 as adjacent evidence
and does not appear in `scored_studies.json`.

## Methodological notes and limitations

- The intra-rater check (`04_intra_rater_reliability.py`) is **intra**-rater
  consistency under imperfect blinding, not genuine **inter**-rater
  reliability — a true independent second scorer was not available. It
  should be read as a lower bound on how reproducible the rubric is.
- The accuracy-vs-reporting analysis (`03_accuracy_vs_rigor.py`) uses only
  12 of 41 studies, since most of the corpus does not report a single-task
  accuracy figure clean enough to compare directly. The negative
  correlation found is directionally consistent with the paper's
  Achirei/Berthe contrast but does not reach statistical significance at
  this reduced sample size.
- Modality was assigned by locating each study's citation number within
  the corresponding subsection of the paper (Section 4.2–4.5). Two studies
  cited as a combined pair (`[7, 50]`) required a manual override rather
  than automatic detection, since automatic substring matching only finds
  standalone bracket citations — see `data/scored_studies.json` generation
  logic in the scripts for details.
- Dictionary keys throughout `data/` encode each study's reference number
  at the time this version of the repository was prepared (e.g.
  `Herghelegiu[79]`). If the paper's bibliography is reordered in a future
  revision, these keys will need to be updated to match; `reference_number`
  is also stored as an explicit field within each entry for this reason.

## Citation

If you use this dataset or code, please cite the paper this repository
accompanies (full citation to be added on publication).
