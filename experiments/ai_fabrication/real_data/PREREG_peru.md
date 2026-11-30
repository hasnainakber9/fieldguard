# Real-data check 2: Peru 2017 (pre-registered 30 November 2026)

Committed **before** any signal was computed on the Peru file. Up to this commit we have looked only at its labels
(how many interviews are flagged `fraud`, how many interviewers fall in each fraud-share band) and at which columns
the fixed item rules select. Venezuela (`PREREG.md`, `RESULTS.md`) now serves as the development set for the new
ranking rule below.

## Data

Same archive (Castorena et al. 2023, doi:10.7910/DVN/LS6M3L, CC0), file `QAC_2017_12.21.17.dta`: Peru 2017
AmericasBarometer, 3,277 interviews by 156 interviewers. Label: `fraud = 1` (127 interviews), the variable the
authors' code uses. Interviewers are named in the file; all output uses pseudonymous codes (P001...) and names are
never written out.

Fabricating interviewers (>= 25% of their interviews flagged): 8, of whom 4 have 8 or more interviews. Some
fabrication under 25%: 38. None: 110. **The interviewer-level test has very little power; the interview-level test
(127 fabricated interviews) carries most of the evidence.**

## Fixed choices (identical to Venezuela unless stated)

* All interviews; values >= 777777 missing; answer columns, 7-point grid (19 items) and profile columns chosen by
  the rules in `venezuela.py`.
* Signals `grid_sd`, `spread`, `typicality`; robust z across all 156 interviewers.

## Rules scored

1. **Frozen rule** (unchanged): any |z| >= 3.5 with n >= 8.
2. **Ranking rule (new, chosen on Venezuela, frozen here):** regularity score = -(z_grid_sd + z_spread +
   z_typicality) / 3, i.e. higher = more regular than peers. Among interviewers with at least 5 interviews, send the
   top 20% by score to back-check. On Venezuela (development, so optimistic) this picked 16 interviewers and caught
   13 of 21 fabricating ones, with 1 honest pick; random picks would catch about 4.

## Outcomes (reported whatever they show)

1. Interview level (co-primary): AUC for `fraud` of minus the nearest-neighbour distance within the interviewer and
   of minus the distance from the typical interview (direction fixed by Venezuela: fabricated interviews are closer).
2. Interviewer level (co-primary, low power): for the ranking rule, fabricating interviewers (>= 25%) caught in the
   top 20%, honest interviewers picked, the number expected at random, and a one-sided hypergeometric p-value; AUC of
   the regularity score.
3. Frozen rule: flags per group, as for Venezuela.
