# Real-data check 2: Peru 2017 results (null)

Pre-registration: `PREREG_peru.md` (commit 32cdef8, pushed before the signals were computed). Scored once. Full
output: `results/real_peru/RESULTS_raw.md` and `interviewers.csv` (pseudonymous codes).

## Headline

**The Venezuela pattern did not replicate. In Peru the signals carry no detectable information about audited
fabrication.**

* Interview level: fabricated interviews are no closer to their neighbours (AUC 0.53) or to the typical interview
  (AUC 0.51) than genuine ones. Venezuela: 0.68 and 0.61.
* Ranking rule (chosen on Venezuela): the top 20% by regularity caught 2 of 8 fabricating interviewers; 1.6 expected
  at random (p = 0.50). 20 of the 31 picked were honest. AUC of the score 0.45.
* Frozen rule: 1 of 8 fabricating interviewers flagged, and 4 of 110 honest ones.

## Caveats

Only 8 interviewers fabricated at least 25% of their interviews, so the interviewer-level test has little power;
the interview-level test, with 127 fabricated interviews, is the informative one and is null. Peru's fabrication may
also differ in kind (the archive's comments point to partial and location fraud as well as invented interviews).

## Overall reading across the three checks

| Setting | What the regularity signals did |
|---|---|
| Simulated AI fabricators who do not know the checks | near-perfect detection (34 of 34) |
| Simulated AI fabricator told about the checks | evaded (1 of 9) |
| Real human fabrication, Venezuela 2016-17 | right direction, modest (AUC 0.62-0.75; 1 of 21 at the frozen threshold) |
| Real human fabrication, Peru 2017 | no signal (interview AUC 0.51-0.53; ranking at chance) |

The defensible claim is now narrow: **unmodified language-model output is too regular, and that is easy to detect
in a simulated survey; but the signature is easy to remove on request, and answer-level regularity is not a
reliable detector of real-world (human) fabrication.** Paradata, audio audits and back-checks remain the defence.
