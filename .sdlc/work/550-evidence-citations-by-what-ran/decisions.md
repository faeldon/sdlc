# Decisions

- [x] D1 (builder round 1, default): Should a citation without `2>&1` match a call that only adds it? Going ahead with yes unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: yes, match it — it only merges output, so the exit is the same; the citation differs from the call by that one word
  - OPTION: only for a command inside a longer call, as before — stays closer to the old judge; a lone call with `2>&1` is refused although it ran
  - WHY: R12 counts such a refusal as a false stop
  - REASON: spec
- [x] D2 (builder round 2, finding): The spec's Design says several commands in a row take the last one's exit, which contradicts R7: a failed or skipped earlier command would pass. I built to R7, so that Design sentence no longer describes the code. → decided: seen
- [x] D3 (behaviour round 2, finding): The spec's Design says several commands in a row take the last one's exit, but the code now requires every exit to be told, as R7 does. That sentence of the spec no longer describes the code; this is already `decisions.md` D2. → decided: seen
- [x] D4 (approver round 2, look): `plugins/factory/scripts/evidence.py: _found()` — `cd a && cd b && X && Y` is refused when its commands ran as separate calls, although R4 and the Design say a second `cd` is a command like any other. Accept it as built, file it, or send it back. → decided: accepted as built
  - RISK: low: a run stops on a command that did run. It never passes one that didn't, and citing or rerunning the commands clears it.
