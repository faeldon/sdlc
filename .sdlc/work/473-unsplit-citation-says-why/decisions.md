# Decisions

- [x] D1 (builder round 1, default): Keep the new refusal's mend cause as `never-run` instead of adding a new cause name? Going ahead with `never-run` unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: keep `never-run` — the refusal still contains `CITED_NEVER_RAN`'s words, so `MEND_MARKERS`, `MEND_CAUSE_NAMES` and the retro's counts are unchanged; the retro can't count these cases separately
  - OPTION: a new `unsplit` cause — the retro would count them separately; it means editing `MEND_CAUSE_NAMES` in `factory.py`, its pinned copy in `scripts/factory_records.py`, and the retro's cause lists
  - WHY: the intent changes only a refusal's words; a new cause reaches into core's pinned copies, which the intent doesn't ask for
  - REASON: scope
