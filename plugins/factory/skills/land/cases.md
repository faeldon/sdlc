# Land — the skills' cases

Read when a change in the batch has `cases` with a `scope` or an `unread`. Its Step 3 is the first
of `SKILL.md`'s *First, what the yes approved running*: the cases run after the yes, before the
train begins.

## Step 3

**First, each change's skills' cases,** which the question showed as `to run after your yes`.
For each change in the batch whose `cases` has a `scope` or an `unread` and isn't `noted` (its
`findings.md` says nothing of them yet), say its cases and that the run is paid and capped (at
most $<cap_usd>, or that its cap is unknown when its scope is `unread`), then run it, named here
and in no rule, so the harness asks first:
`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`. It writes the
`Skill evals:` line ship reads, the cases that failed included. A run takes minutes, so run it
with the Bash tool's `run_in_background` and read its JSON when it exits, before the next. When
the person declines that prompt, record the decline in these words, never theirs, behind its own
prompt: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN> --skip
"declined at landing"`. A change already `noted` is shown as it stands and never runs again, each
run being paid.

A case that failed (one that failed its rerun too), one the sandbox spoiled, an inconclusive host
run or a skipped run is no stop here: the yes never saw it, so `train --begin` leaves that change
out of the train, with the result and its way on, `/sdlc-factory:land <NNN>`, which shows it and
asks, and the rest of the batch lands. Say each such change in a line, as `--begin` words it.
