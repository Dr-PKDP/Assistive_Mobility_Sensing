# Instructions for each coder

You are one of two independent coders. Do not open any file whose name contains "ratings_" or "coder" outputs of another coder, and do not look at any earlier scores of these studies.

1. Read the coding manual /home/claude/repo/protocol/codebook.md in full before coding. Apply its decision rules literally.
2. For each study in your batch, read the full text in /home/claude/work/coding/texts/<study_id>.md from start to finish. Code only what that paper reports.
3. Code Part A (E1, E2, E3) first. If any is No, fill only E1 to E3 and notes, and leave the rest blank.
4. Otherwise code every field of Parts B to E. For each scored item (ASS, AIL, D1 to D4, U1, U2) quote the location and a short phrase from the paper that justifies the code in the matching evidence column (evidence_ASS, evidence_AIL, evidence_D, evidence_U). A code without evidence is not acceptable.
5. Numeric extraction: participants_total and participants_vi are the numbers of people who used the device in a reported trial (0 if no human trial); trials_per_participant is the stated number of runs per person (blank if not stated).
6. B1 to B5 must use exactly the category labels in the manual. B9 is 0, 1, 2 or NR.
7. Output: a CSV with exactly the columns of /home/claude/repo/data/ratings_template.csv, one row per study, rater column filled with your coder label. Use Python csv writer with quoting so commas in text are safe.
