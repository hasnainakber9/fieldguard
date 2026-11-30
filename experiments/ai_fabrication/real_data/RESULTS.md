# Real-data check: what the frozen signals do on audited human fabrication

Pre-registration: `PREREG.md` (commit 942b019, pushed before the signals were computed). Data: Venezuela 2016-17
AmericasBarometer, Castorena et al. (2023), doi:10.7910/DVN/LS6M3L. 2,148 interviews, 81 interviewers, 460
interviews judged fabricated by audit. Full output: `results/real_venezuela/RESULTS_raw.md` and `interviewers.csv`.

## Headline

**At the frozen threshold the rule almost never fires on real data: it flagged 1 of 21 fabricating interviewers
(Wilson 0.01-0.23) and none of the 35 honest ones.** The signals point the right way, but weakly: fabricating
interviewers' records are more alike and more typical than their colleagues', with ranking AUCs of 0.62-0.75, far
below the near-perfect separation on simulated data.

## Results

| Interviewers | n | Flagged by the frozen rule |
|---|---|---|
| Fabricating, >= 50% of interviews | 12 | 1 |
| Fabricating, >= 25% (primary) | 21 | 1 |
| Some fabrication, under 25% | 25 | 0 |
| Honest (no fabricated interview) | 35 | 0 |

| Signal | AUC (>= 25%) | AUC (>= 50%) | Spearman z vs fraud share | Median z, fabricating | Median z, honest |
|---|---|---|---|---|---|
| Rating spread | 0.62 | 0.69 | -0.18 | -0.09 | +0.07 |
| Household similarity | 0.64 | 0.62 | **-0.50** | -1.15 | +0.52 |
| Typicality | 0.64 | 0.75 | -0.32 | -0.71 | +0.22 |

Interview level: fabricated interviews sit closer to their nearest neighbour from the same interviewer (AUC 0.68)
and closer to the typical interview (AUC 0.61) than genuine ones. The one flagged fabricator was caught by rating
spread (z = -4.8, too regular).

## Reading

1. **Same direction as the simulation.** Interviewers who fabricated more produced records that were more alike
   (Spearman -0.50) and more typical. The "too regular" signature is real in field data.
2. **Much weaker than in the simulation.** The threshold of 3.5 was set where simulated honest enumerators almost
   never reach; real fabricators sit around z = -1, inside the honest range. The simulator's AUCs near 1.0 overstate
   what these signals can do on their own in the field.
3. **No false alarms.** 0 of 35 honest interviewers were flagged, so at this threshold the rule is conservative.
4. **Caveats.** These are human fabricators (2016-17), not chatbot users; 46 of 81 interviewers fabricated some
   interviews, so the peer median is contaminated; one survey and one firm. A lower threshold or a ranking used to
   pick interviewers for back-checks may work better, but that is exploratory and must be tested on another
   dataset (for example the Peru 2017 file in the same archive), not tuned here.

## What this means for the sprint claims

The simulation showed the signals separate AI fabricators from simulated honest enumerators almost perfectly. On
real data with audited human fabrication, the same signals carry real but modest information and, at the frozen
threshold, rarely fire. Together with the adaptive-fabricator addendum (`results/adaptive/RESULTS.md`), the honest
summary is: the signals are a useful ranking aid for back-check selection, not a stand-alone detector.
