# Second-stage screening on abstracts

Input: /home/claude/work/search/abstract_screen_input.csv (144 records that passed title screening; every record has its abstract).

Decide Include or Exclude for each record from its title and abstract.

Include when the abstract indicates a primary study whose system detects, or is evaluated on, at least one ground-plane hazard: pothole, bump or speed breaker, hole or pit, depression, drop-off, step-down, descending stairs or stair edge, curb or kerb, uneven or irregular walking surface, negative obstacle, wet or slippery floor patch detected as a surface hazard, or explicit "ground", "floor-level", "ground plane" or "below knee level" obstacle detection; AND the system is stated to be for blind or visually impaired pedestrians.

Exclude with a reason code when:
- X1 the abstract describes obstacle, object or scene detection without any indication of ground-plane hazards (frontal, overhead, people, vehicles, objects, text, traffic lights, navigation or localisation only);
- X2 the population is not blind or visually impaired pedestrians;
- X3 not a primary study (review, survey, perspective);
- X4 vehicular, UAV or road-maintenance pothole detection;
- X8 a study of the unaided long cane or of human perception with no sensing system (e.g. cane length, cane shaft properties, hazard visibility to low-vision observers).

Write a CSV with columns record_id, decision (Include/Exclude), reason, note (at most 15 words, quoting the ground-plane term found when including). Cover every record exactly once. Work independently: do not open any other abs_screen_*.csv file or the earlier screen_*.csv files.
