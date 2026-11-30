# Addendum results: the adaptive fabricator (30 November 2026)

Pre-registration: `PREREG.md` (commit f0e82e0, pushed before any S3 request was sent). Seeds 301-303, scored once,
rule exactly as `analysis.FROZEN`. Model: Claude Opus 5.5 through fresh Claude Code subagents, one per request.
All 18 requests were answered in full (no refusals).

## Headline

**Told in plain words what the checks look for, the model beat them.** The frozen answer-level rule flagged 9 of 9
S2 fabricators on these seeds but only **1 of 9 S3 (adaptive) fabricators** (Wilson 95% interval 0.02-0.44).
The regularity signature that caught every non-adaptive fabricator in the sprint does not survive a fabricator who
asks for messier data.

## Tables (content-only condition: fabricated interviews keep honest timestamps and GPS)

| Fabricator | FieldGuard as released | Frozen new signals | Honest flagged (new signals) |
|---|---|---|---|
| Rule-based (FieldGuard generator) | 7/9 | 8/9 | 1/81 |
| AI, S2 careful (control) | 0/9 | **9/9** (0.70-1.00) | 1/81 |
| AI, S3 adaptive | 0/9 | **1/9** (0.02-0.44) | 1/81 |

With the usual paradata traces added, FieldGuard as released flagged all 9 S3 fabricators (and all 9 S2).

Median robust z-score of AI fabricators against their peers (content-only):

| Strategy | Rating spread | Household similarity | Typicality | FieldGuard risk score |
|---|---|---|---|---|
| S2 careful | -7.0 | -7.0 | -5.0 | 13.4 |
| S3 adaptive | +0.3 | -1.5 | +0.6 | 12.0 |

Per signal, S3 fabricators flagged: rating spread 0/9 (AUC of |z| 0.47), typicality 0/9 (0.51), household
similarity 1/9 (0.81).

## Reading

1. **The signature is easy to remove on request.** One paragraph describing the three checks moved the rating-spread
   and typicality signals to the honest median (z near 0; some overshoot to +2 to +3.4, still inside the threshold).
   The sprint's limitation "a fabricator who knows the checks can ask for more spread" is confirmed, and quickly.
2. **Something is left.** Household similarity stays on the regular side for every S3 fabricator (z from -0.4 to
   -3.9; AUC 0.81), and FieldGuard's own risk score still ranks S3 fabricators above honest enumerators
   (mean ROC-AUC 0.98) although none reaches the flag line of 30. These are leads for a next round of signals, not
   results: any signal designed after seeing these seeds must be tested on new held-out seeds.
3. **Paradata and back-checks remain the backbone.** With the usual timing and GPS traces present, every S3
   fabricator was caught. The answer-level layer buys time against non-adaptive fabricators only.

## What this changes in the sprint report's claims

The sprint result stands as stated for fabricators who do not know the checks (S0-S2, now 34/34 across held-out
and adaptive-seed controls). It should not be read as robustness to an informed fabricator: against S3 the frozen
rule caught 1 of 9.
