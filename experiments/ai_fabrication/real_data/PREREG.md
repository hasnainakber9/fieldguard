# Real-data check: Venezuela 2016-17 AmericasBarometer with audited fabrication (pre-registered 30 November 2026)

Written and committed **before** the signals were computed on these data. Up to this commit we have looked only at
the file's structure (column names, value ranges, the count of `likelyfraud` interviews and of interviewers), not
at any signal or its relation to the fraud flag.

## Why

Sprint judges: "trying the signals on a real survey round with back-check results would tell survey teams whether
this works in the field." The sprint's honest and fabricated interviews were both simulated.

## Data

Castorena, Cohen, Lupu and Zechmeister (2023), replication archive, Harvard Dataverse doi:10.7910/DVN/LS6M3L (CC0),
file `VEN_fraud_data.dta`: 2,148 interviews by 81 interviewers (`srvyr`). Every interview was audited (audio, GPS,
photos); `likelyfraud = 1` marks 460 interviews judged fabricated. The data are not in this repository; download
them from the DOI and pass the folder to the script.

These fabricators are people, not language models. This tests whether the three frozen signals detect fabrication
in real field data at all; it says nothing about AI-written interviews in the field.

## Fixed choices

* **Interviews:** all 2,148, cancelled or not. Values of 777777 or more are missing-data codes and set to missing.
* **Answer columns:** the substantive questionnaire items (the list `ANSWERS` in `venezuela.py`, taken from the
  LAPOP item-name pattern; paradata, contact attempts, reviewer fields and identifiers are excluded).
* **Rating grid** (for `grid_sd`): answer columns whose non-missing values are integers from 1 to 7 with all
  seven values used (the 7-point scales). Chosen by value range only, without reference to the fraud flag.
* **Profile** (for `typicality` and `spread`): all answer columns with at least 3 distinct non-missing values;
  each standardised by its pooled median and MAD (columns with MAD 0 drop out), clipped at +-6, as in
  `signatures.py`.
* **Signals and rule:** exactly `analysis.FROZEN`: `grid_sd`, `spread`, `typicality`; robust z against the other
  interviewers (median and MAD across all 81); flagged if any |z| >= 3.5 with n >= 8 interviews. No signal,
  threshold or minimum is tuned on these data.
* **Ground truth per interviewer:** fabricating if at least **25%** of their interviews have `likelyfraud = 1`
  (primary); at least **50%** (secondary).

## Outcomes (all reported whatever they show)

1. Primary: fabricating interviewers flagged (25% definition), with a Wilson 95% interval; honest interviewers
   (no `likelyfraud` interview) flagged; interviewers with some but under 25% flagged, shown separately.
2. ROC-AUC of each signal's |z| and of the max |z| for the 25% and 50% definitions; Spearman correlation of each
   signal's z with the interviewer's fraud share; direction (sign) of z among flagged fabricators.
3. Interview level: AUC of each interview's typicality distance and nearest-neighbour distance (within its
   interviewer) for `likelyfraud`.

## Known weaknesses, stated in advance

* Many interviewers fabricated some interviews (46 of 81), so the peer median is itself partly contaminated, which
  works against detection.
* The questionnaire differs from FieldGuard's; the item mapping above is the only adaptation.
* One survey, one country, one fieldwork firm.

Anything tried after these results (other items, thresholds, the Peru file in the same archive) is exploratory and
labelled as such.
