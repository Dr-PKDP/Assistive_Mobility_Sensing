# Title and abstract screening protocol

Input: /home/claude/work/search/screening_input.csv (record_id, source, title, year, venue, abstract; abstract is empty for IEEE Xplore records and for records from the previous version of the review).

Screen every record on the title and, where present, the abstract. Decide Include, Exclude or Unsure.

Include (or Unsure) when the record could plausibly be a primary study that implements or evaluates detection of at least one ground-plane hazard (pothole, bump, depression, drop-off, step-down or descending stair edge, curb, uneven or irregular walking surface, negative obstacle) by a sensing or computational method, AND states that the system is designed for blind or visually impaired pedestrians. Studies whose title names a general obstacle-detection or navigation aid for blind users ARE Unsure, not Exclude, because ground-plane detection is often reported only in the full text (smart canes, smart sticks, electronic travel aids, wearable aids, smart shoes, smart glasses with obstacle detection).

Exclude when the record is clearly:
- X1 not about any obstacle or hazard detection for pedestrians (e.g. antenna ground planes, solder bumps, blind source separation, blind signatures, Braille devices, face recognition only, text reading only, indoor localisation or route planning without obstacle detection);
- X2 for a population other than blind or visually impaired pedestrians (e.g. vehicles, robots, wheelchairs or the elderly without visual impairment, road maintenance);
- X3 not a primary study (review, survey, editorial, table of contents, front matter);
- X4 vehicular, UAV or road-maintenance pothole detection;
- X6 published before 2014.

When in doubt, choose Unsure. Give one reason code for each Exclude.

Write a CSV with columns record_id, decision (Include/Exclude/Unsure), reason (code or blank), note (at most 12 words). Cover every record_id exactly once. Work independently: do not read any other screening output file in the folder.
