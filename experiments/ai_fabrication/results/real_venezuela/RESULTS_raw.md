# Real-data check: results (Venezuela 2016-17, audited fabrication)

Interviews 2148, interviewers 81, answer columns 80, 7-point grid items 20, profile columns used 47.
Grid items: b1, b2, b3, b4, b6, b43, b11, b12, b13, b18, b21, b21a, b32, b37, b47a, ros1, ros4, ing4, eff1, eff2

## Primary: frozen rule (any |z| >= 3.5 on grid_sd, spread, typicality; n >= 8)

| Group | Interviewers | Flagged | Wilson 95% |
|---|---|---|---|
| Fabricating, >= 50% of interviews flagged | 12 | 1 | 0.01-0.35 |
| Fabricating, >= 25% (primary) | 21 | 1 | 0.01-0.23 |
| Some fabrication, under 25% | 25 | 0 | 0.00-0.13 |
| Honest (no flagged interview) | 35 | 0 | 0.00-0.10 |

## Ranking (interviewer level)

| Signal | AUC, >= 25% | AUC, >= 50% | Spearman z vs fraud share | median z, fabricating (>= 25%) | median z, honest |
|---|---|---|---|---|---|
| grid_sd | 0.62 | 0.69 | -0.18 | -0.09 | 0.07 |
| spread | 0.64 | 0.62 | -0.50 | -1.15 | 0.52 |
| typicality | 0.64 | 0.75 | -0.32 | -0.71 | 0.22 |
| max_abs_z | 0.63 | 0.73 | nan | 1.50 | 1.37 |

Flagged fabricating interviewers (signal and z): grid_sd -4.8

## Interview level (likelyfraud)

AUC of distance from the typical interview: 0.39 (lower distance = more typical; AUC of the negative: 0.61).
AUC of nearest-neighbour distance within the interviewer: 0.32 (AUC of the negative: 0.68).
