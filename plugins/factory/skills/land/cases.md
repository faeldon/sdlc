# Land — the skills' cases

Read when a change in the batch has `cases` with a `scope` or an `unread`. Its Step 1 runs before
Step 2's question; its Step 3 adds to `SKILL.md`'s *First, what the yes approved running*.

## Step 1

**Then each change's skills' cases, before the question,** so its yes approves what they did
rather than what they might do. For each change in the batch whose `cases` has a `scope` or an `unread`
and isn't `noted` (its `findings.md` says nothing of them yet), say its cases and that the run is paid and
capped (at most $<cap_usd>, or that its cap is unknown when its scope is `unread`), then run it, named here and in no rule, so the harness asks first:
`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`. It writes the
`Skill evals:` line ship reads, the cases that failed included: a failed case (one that failed
its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
when it exits, before the next step. When the person declines that prompt, record the decline in
these words, never theirs, behind its own prompt:
`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
<NNN> --skip "declined at landing"`. A change already `noted` is shown as it stands: the cases never
run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
`shown` and question carry each result: under a change's cases, each that failed with its graders
and where its traces are, each that hit the environment, an inconclusive host run, a host scope
that didn't read (its cap unknown), and a skip with why; and the question,
`its failed, inconclusive or skipped skills' cases approved as shown`, whose yes approves them as `/sdlc:ship`'s
`wrong` answers one.

## Step 3

- for a change with skills' cases in scope, or a host's scope `unread`, whose `cases` still
  isn't `noted` (Step 1 runs them;
  this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the
  `Skill evals:` line ship reads (a skipped run says why, and is no stop):
  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`
