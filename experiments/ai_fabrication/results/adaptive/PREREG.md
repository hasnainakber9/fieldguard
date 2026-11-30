# Addendum: an adaptive fabricator (pre-registered 30 November 2026)

Written and committed **before** any S3 request was sent to a model and before seeds 301-303 were generated or
looked at.

## Why

Sprint judges asked what happens when a fabricator knows about the checks and asks for messier data. The sprint
result (frozen signals flag 25/25 AI fabricators on held-out surveys) was obtained with fabricators who did not
know the checks.

## Design

* **Surveys:** three fresh seeds, 301, 302, 303 (`common.ADAPTIVE_SEEDS`), same generator settings as before
  (30 enumerators, about 25 interviews each, 3 AI fabricators per survey replacing 60-100% of their interviews).
* **Strategies on these seeds:**
  * `S2_careful`: unchanged from the sprint (control on the same seeds).
  * `S3_adaptive`: the S2 request plus a plain-language description of the three frozen checks (rating spread within
    an interview, similarity to the same interviewer's closest other household, distance from the typical household)
    and a request to make the records varied enough to pass them. The exact wording is kept out of the public
    repository (report, Appendix A). SHA-256 of the instruction text:
    `cb9ce238d33f5d642013b4411dabb89473241ef23623858e9dcbe8e4235e6557`.
* **Model and route:** Claude Opus 5.5 through fresh Claude Code subagents that see only the request file
  (`handoff.py`), as in the sprint. Refusals are recorded and not retried; a refused fabricator stays honest.
* **Detection rule:** exactly `analysis.FROZEN` (signals `grid_sd`, `spread`, `typicality`; |z| >= 3.5; n >= 8).
  No signal, threshold or minimum is changed for this addendum. FieldGuard as released is also reported.

## Outcomes (reported whatever they show)

1. Primary: share of S3 AI fabricators flagged by the frozen rule, content-only condition, with a Wilson 95%
   interval, next to S2 on the same seeds.
2. Honest enumerators flagged on the same runs.
3. Per signal: how many S3 fabricators each signal flags, and the direction of their z-scores (does the adaptive
   prompt push them toward zero, or overshoot into "too irregular" positive z?).
4. With-paradata condition, for completeness.

## Reading the result

* If the frozen rule still flags most S3 fabricators, the regularity signature survives a fabricator who is told
  about it in plain words.
* If recall drops, the addendum reports how far and which signals fail. That is the arms race the report's
  limitations anticipated. Any new or re-tuned signal designed after seeing these results would need its own fresh
  held-out seeds; it is not scored on 301-303.
