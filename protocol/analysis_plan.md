# Analysis plan

Fixed before the revised coding begins. Any analysis not listed here is reported as exploratory.

## Inputs

- `data/studies.csv`: one row per included study (identifier, reference, publication year).
- `data/ratings_rater_A.csv`, `data/ratings_rater_B.csv`: independent codes, columns as in `data/ratings_template.csv`.
- `data/ratings_consensus.csv`: codes after consensus.

## Reliability (pre-consensus codes)

For ARL, AIL, D1 to D4, U1 and U2: percentage exact agreement, quadratic-weighted Cohen's kappa and Gwet's AC2 with quadratic weights. AC2 is reported because many items are dominated by zero codes, which depresses kappa when agreement is high. 95% confidence intervals come from 5,000 study-level bootstrap resamples. Agreement on the eligibility fields E1 to E3 (nominal) is reported as percentage agreement and unweighted Cohen's kappa, stored in the kappa_qw column of results/reliability.csv.

## Primary descriptive results (consensus codes)

1. Distribution of every scored item across the corpus.
2. Distribution of AIL, overall and by modality.
3. Item distributions for studies with AIL 0 compared with studies with AIL of 1 or more.
4. Publication counts by modality and year.

## Association analyses (consensus codes)

A1. Spearman correlation between ARL and DVR, with a 10,000-resample bootstrap confidence interval.
A2. Spearman correlation between ARL and AIL.
A3. Spearman correlations of publication year with ARL, DVR and AIL.

Holm correction is applied across A1 to A3 (five tests).

## Positive control

Before any association is reported as absent, the detection capacity of A1 is estimated on the observed marginal distributions of ARL and DVR. Synthetic data sets are generated with a Gaussian copula at latent correlations of 0 to 0.7, mapped onto the observed ranks of each variable, and the proportion of 2,000 replicates with p < 0.05 is recorded at each level. The smallest observed correlation detected in at least 80% of replicates is reported with A1. An absence of association is stated only as an upper bound on its size.

Amendment of December 2026: the control is run for each of the five planned tests (A1, A2, A3a, A3b, A3c) on that test's own pair of variables, at latent correlations of 0 to 0.8 in steps of 0.05. A planted association counts as detected when the Holm-adjusted p-value of the test, with the other four tests held at their observed p-values, is below 0.05.

## Sensitivity analyses

S1. U1 with the top level moved from 10 or more participants to 5 or more and to 15 or more, keeping the four levels of the codebook.
S2. A1 restricted to studies with AIL of 1 or more.
S3. A1 with each modality removed in turn.
