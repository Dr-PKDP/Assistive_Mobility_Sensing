"""PRISMA 2020 flow counts (results/prisma_counts.csv) derived from the files in data/search and data/."""
import pandas as pd

from common import DATA, RESULTS

S = DATA / "search"
rec = pd.read_csv(S / "records_dedup.csv", dtype=str, keep_default_na=False)
ta = pd.read_csv(S / "screening_combined.csv", dtype=str, keep_default_na=False)
ab = pd.read_csv(S / "abstract_screen_combined.csv", dtype=str, keep_default_na=False)
nr = pd.read_csv(S / "reports_not_retrieved.csv", dtype=str, keep_default_na=False)
cons = pd.read_csv(DATA / "ratings_consensus.csv", dtype=str, keep_default_na=False)
lang = pd.read_csv(S / "reports_excluded_language.csv", dtype=str, keep_default_na=False)
nodoi = pd.read_csv(S / "reports_removed_no_doi.csv", dtype=str, keep_default_na=False)
sup = pd.read_csv(S / "reports_additional_search.csv", dtype=str, keep_default_na=False)

prev = "Preliminary searches"
src_n = lambda name: int((rec.source == name).sum())
carried = int((ta[ta.TA_consensus == "Include"].source == prev).sum())
abstract_level = int((ta[ta.TA_consensus == "Include"].source != prev).sum())
assert abstract_level == len(ab)
sought = int((ab.AB_consensus == "Include").sum()) + carried - len(nodoi) + len(sup)
assessed = sought - len(nr)
assert assessed == len(cons) + len(lang)
e1 = int((cons.E1 == "No").sum())
e2 = int(((cons.E1 == "Yes") & (cons.E2 == "No")).sum())
e3 = int(((cons.E1 == "Yes") & (cons.E2 == "Yes") & (cons.E3 == "No")).sum())
included = int(((cons.E1 == "Yes") & (cons.E2 == "Yes") & (cons.E3 == "Yes")).sum())

rows = [
    ("Records identified: IEEE Xplore", int((rec.source == "IEEE Xplore").sum())),
    ("Records identified: PubMed", int((rec.source == "PubMed").sum())),
    ("Records identified: preliminary searches", int((rec.source == prev).sum())),
    ("Records identified: OpenAlex (all publishers, including ACM-published records)", src_n("OpenAlex")),
    ("Records identified: OpenAlex records published by ACM", int(rec[(rec.source == "OpenAlex") & rec.doi_or_url.str.contains("doi.org/10.1145/")].shape[0])),
    ("Duplicate records removed", int((rec.duplicate_of != "").sum())),
    ("Records screened (title and abstract)", len(ta)),
    ("Records excluded at title and abstract", int((ta.TA_consensus == "Exclude").sum())),
    ("Records assessed at abstract level", abstract_level),
    ("Preliminary-search records carried to full-text assessment without further abstract screening", carried),
    ("Records excluded at abstract level", int((ab.AB_consensus == "Exclude").sum())),
    ("Reports removed before retrieval: no verifiable DOI", len(nodoi)),
    ("Reports identified through additional searching (other methods)", len(sup)),
    ("Reports sought for retrieval", sought),
    ("Reports not retrieved", len(nr)),
    ("Reports assessed for eligibility", assessed),
    ("Reports excluded: no ground-plane hazard function (E1)", e1),
    ("Reports excluded: no stated visually impaired user population (E2)", e2),
    ("Reports excluded: not a primary study or evaluation (E3)", e3),
    ("Reports excluded: full text not in English", len(lang)),
    ("Studies included", included),
]
RESULTS.mkdir(exist_ok=True)
pd.DataFrame(rows, columns=["stage", "n"]).to_csv(RESULTS / "prisma_counts.csv", index=False)
print(pd.DataFrame(rows, columns=["stage", "n"]).to_string(index=False))
