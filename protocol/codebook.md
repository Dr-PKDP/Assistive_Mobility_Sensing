# Coding manual for the study-level assessment

Each included study is coded independently by two raters from its full text. Raters record the page, section, table or figure supporting every scored item. A code is assigned only from what the study reports; information from other papers by the same group is not used unless the study cites it as the source of the reported evaluation. The raters are separate sessions of a large language model that receive this manual and the text of each study and have no access to each other's codes; none of them is an author of a study. A third session settles disagreements.

## Part A. Eligibility confirmation

| Field | Values | Rule |
|---|---|---|
| E1 Ground-plane function | Yes / No | Yes if the study implements or evaluates detection of at least one ground-plane hazard (pothole, bump, depression, drop-off, step-down, curb, uneven surface). Detection of frontal or overhead obstacles alone is No. A report that names a ground-plane hazard without stating how it is detected (sensor placement and decision logic, a threshold, a trained class or another method) or reporting a test of its detection is No. |
| E2 Stated user population | Yes / No | Yes if the study states that the system is designed for blind or visually impaired pedestrians. |
| E3 Primary study | Yes / No | Yes if the study reports its own system or its own evaluation. Reviews and position papers are No. |

A report also needs a verifiable DOI before its full text is sought. A study is retained when E1, E2 and E3 are all Yes. Disagreement on any eligibility field is resolved before scoring.

## Part B. Descriptive extraction (not scored)

| Field | Values |
|---|---|
| B1 Primary sensing modality | Ultrasonic; Infrared or near-infrared laser; LiDAR; Camera (monocular, stereo or RGB-D) |
| B2 Secondary modality | Same list, or None |
| B3 Form factor | Cane; Body-worn (head, chest, waist); Footwear; Handheld or smartphone; Glasses; None (bench rig, vehicle-mounted or dataset only) | None is assigned when no cane, body, handheld, glasses or footwear mounting is described, including bench rigs, vehicle mounts, image datasets, rollators and studies that do not state a mount. |
| B4 User output channel | Audio tone; Speech; Vibrotactile; Combined; Not implemented |
| B5 Processing platform | Microcontroller; Single-board computer; Embedded GPU; Smartphone; Desktop or offline processing; Not reported |
| B6 Component cost | Value as reported (currency and year), or NR |
| B7 Power draw or battery life | Value as reported, or NR |
| B8 Processing latency or frame rate | Value as reported, or NR |
| B9 Scene complexity of the evaluation | 0 controlled setting with a single prepared surface; 1 one real pedestrian environment; 2 several real environments, or a real environment with pedestrians, clutter or mixed surfaces; NR if no evaluation |
| B10 Conditions tested | Free text listing every lighting, weather and surface condition under which performance is reported |

## Part C. Architecture level (ARL, 1 to 4)

Assign the highest level that the detection pipeline reaches.

| Level | Definition | Decision rule |
|---|---|---|
| 1 | Threshold or raw-reading ranging | One or more range sensors, each compared with a fixed threshold. Several sensors aimed at different zones remain level 1 unless their readings are combined by an explicit rule or estimator. |
| 2 | Fusion or standard learned detector | Readings from two or more sensors combined by a stated rule, filter or estimator; or a standard classifier or single-stage detector applied as published. |
| 3 | Geometric reconstruction or engineered optics | Plane fitting, point-cloud or depth-map reconstruction, disparity-based ground modelling, SLAM, or purpose-designed triangulation optics. |
| 4 | Added learned module | An attention, Transformer, shape-prior or other learned module added to a base detector and evaluated as a contribution. |

## Part D. Detection-level validation reporting (D1 to D4)

These items describe how completely the study reports the evaluation of hazard detection, irrespective of whether a person used the device.

| Item | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| D1 Test sample | No count of test trials, images or hazard encounters | A count is reported | A count is reported and the test data are stated to be separate from the data used to develop or tune the method | |
| D2 Hazard characterisation | Hazards described only generically | Hazard types distinguished (for example pothole, bump, step, curb) | Physical dimensions of the test hazards reported (depth, height or width) | Performance reported separately by hazard type or dimension |
| D3 Test conditions | Not reported | Setting reported (laboratory, indoor, outdoor) | Lighting, weather or surface conditions specified | Performance reported under at least one adverse condition (low light, rain or wet surface, direct sunlight, clutter) together with a reference condition |
| D4 Error reporting | No quantitative performance | One pooled figure (accuracy, success rate or mAP) | Missed detections and false alarms reported separately (precision and recall, TPR and FPR, or counts) | As 2, with detection distance, warning time or latency |

## Part E. User-level evidence (AIL, U1, U2)

| Item | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| AIL Assistive integration level | Detection method or sensor evaluated without a device intended for a pedestrian | Device prototype intended for a pedestrian; no human trial | Device trialled by sighted or blindfolded participants, or by the developers | Device trialled by visually impaired participants | As 3, with a comparison condition (white cane alone, device switched off, or another aid) |
| U1 Participants in the human trial | No human trial | Number of participants not stated, or 1 to 4 | 5 to 9 | 10 or more | |
| U2 Repetition | No human trial | One trial per participant or not stated | Repeated trials per participant reported | | |

AIL describes the device trial as reported, whether or not the participants were exposed to the ground-plane hazard in that trial. 'Affected persons' in a study of visually impaired users is read as visually impaired participants.

Also extracted: total participants (n), visually impaired participants (n), trials per participant.

## Scoring rule for items reported in tables and figures

A level of D1 to D4 is credited when the text of the study states or describes content at that level, including a sentence or caption stating that a table or figure gives the result. Values that appear only inside tables or figures that were not available in the extracted text are not read.

## Scores used in analysis

DVR (detection-level validation reporting) is the sum of D1 to D4 (range 0 to 11). UVR (user-level validation reporting) is the sum of U1 and U2 (range 0 to 5). AIL is analysed as an ordinal variable on its own. Item-level distributions are the primary result; sums are secondary.

## Consensus

After independent coding, the two raters compare codes item by item. Each disagreement is settled by returning to the cited page; unresolved items go to a third rater. Pre-consensus codes are kept unchanged for the reliability analysis.
