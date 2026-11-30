# Real-data check 2: results (Peru 2017, audited fabrication)

Interviews 3277, interviewers 156, answer columns 95, grid items 19, profile columns 48, fabricated interviews 127.

## Interview level (co-primary)

AUC of minus nearest-neighbour distance within the interviewer: 0.53
AUC of minus distance from the typical interview: 0.51

## Ranking rule (co-primary): top 20% by regularity score, interviewers with n >= 5

Eligible interviewers 154, fabricating (>= 25%) among them 8, picked 31.
Fabricating caught: 2 of 8 (expected at random 1.6; one-sided hypergeometric p = 0.504). Picked with some fabrication under 25%: 9. Honest picked: 20.
AUC of the regularity score (>= 25% vs rest): 0.45; (any fabrication vs none): 0.45.

## Frozen rule (|z| >= 3.5, n >= 8)

| Group | Interviewers | Flagged | Wilson 95% |
|---|---|---|---|
| Fabricating, >= 50% | 6 | 0 | 0.00-0.39 |
| Fabricating, >= 25% | 8 | 1 | 0.02-0.47 |
| Some fabrication, under 25% | 38 | 0 | 0.00-0.09 |
| Honest | 110 | 4 | 0.01-0.09 |
