
Open questions resolved:

- **Can `session_calls()` tell a refusal from a run that started and never returned, from the stream?** Not by any field. Both arrive as `is_error: true` with no `Exit code <n>` first line (`_read_result()`; `tests/fixtures/stream-bash-calls.jsonl`, line 7). The check has to match the refusal's words. They are already written into the record as `Exit: none (<first line>)`, so matching them when the record is read covers records written before this change too (R1, R2).
- **Does the stream record the working directory each call ran in?** No: the `tool_use` input holds only `command`, `description` and `run_in_background`. But the record does show the harness's `Shell cwd was reset to <dir>` note at the end of a call that left the checkout (313's record, Run 3, Call 2), and every `## Run` starts in the checkout, because `_claude()` runs it with `cwd=root`. So "ran at home" is read by walking each run's calls in order (R6), not by looking at a `cd` only within its own call.

Open questions left for the person:

- **Should a cited command whose only runs were refused spend the round's one mend?** The draft keeps it a stop that spends the mend, as every evidence problem does today, with words telling the agent to rerun it alone (R3).
  - Not spending it would mean a change to `factory.py`'s mend accounting (`runs/mended`) and to how `verdicts` reads it: a bigger change, with its own risk of a loop that never ends.
  - Keeping it means one refusal plus a refused rerun still reaches a reask. With R8's prompt change that should be rare.
- **Should `resolver.md` get R8's prompt rule too?** The resolver also owes evidence (`EVIDENCE_ROLES`) and can hit the same refusal. The intent names only the builder and the behaviour reviewer, so the draft leaves it out. Adding it is one more sentence and one more file in R8's test.
- **Should a refusal stop have its own mend cause (`refused`, R7)?** This goes beyond the intent's Affected list: it touches `factory_records.py`'s pinned `MEND_CAUSE_NAMES`. Without it, the new wording is counted as `other` in the retrospective. The alternative is to drop R7 and let it count as `other`.
- **A bare command run right after a failed `cd` elsewhere can still stop a change.** 313's failed calls (exit 1) printed no reset line, so the session reads as away. The draft keeps that, because the record doesn't show the session came home. Loosening it would mean trusting the harness's working-directory rule rather than the record, which the intent's constraint rules out.
