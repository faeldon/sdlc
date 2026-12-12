
Open questions resolved:
- **Does `costs.jsonl` need a `round`/`trigger` field?** No. Every row since 174 carries `task` and `round` (`factory.py` `cmd_agent()`, lines 7344–7356). A `rework` task tagged round R reads `reviews/round-R/verified.md` and writes `build/round-<R+1>.md` (`_task()`, lines 6606 and 6732–6752). The join is exact and `factory.py` doesn't change.
- **Do gate-fix and mend runs need the same split?** No, only rework. `gate-fix` already names its cause (a red gate), and mends are already split by cause in `runs/mend-causes` through `autonomy_counts()`. A `rerun` is a repeat of the same step, not a send-back.
- **How is a round with KEPT lines from several reviewers shared?** By KEPT line count, in whole units with largest remainder, so the parts add up exactly to the run. Mixed buckets and equal shares per reviewer are rejected above. This is a judgement call I made; the person may prefer equal shares per reviewer, which would only change the weights in `rework_causes()`.

Left for the person:
- **Should `answer` be split into the person's answers and autopilot's?** A `decided` cost row doesn't name the decision it answered, so telling them apart would need a new additive `decided: D<n>` field in `factory.py`'s row. That is outside this change's "no factory change" scope. As drafted, `answer` covers both and REFERENCE.md says so.
- **Is `rounds` counted the right way?** It counts by the round that sent the build back, so a first-round `decided` answer's cost is still attributed through the runs that follow it. Confirm this is what "in rounds" should mean.
