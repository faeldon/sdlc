# Plan

> Tier 1, written because the Approach reaches past a couple of files. The order the change is
> built in, the tests that prove it, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/evidence.py`: `HOOK_REFUSED_RE` and `_hook_refused()` beside
  `_refused()`; `_undoubled()` beside `_command_key()`; `evidence_problems()` tries the undoubled
  citation when the citation as written matches no run, started or refused, and judges a whole run
  a hook refused (`CITED_HOOK_REFUSED`); the module docstring states both rules.
- `plugins/factory/scripts/factory.py`: `MEND_MARKERS` and `MEND_CAUSE_NAMES` gain `hook-refused`;
  `scripts/factory_records.py`'s pinned copy of the names follows.
- `plugins/factory/agents/builder.md`, `reviewer-behaviour.md`, `resolver.md`: cite in a fenced
  block, as typed; a hook's refusal is cited under `! `.
- `tests/fixtures/stream-hook-refusal.jsonl`: a captured `claude -p --output-format stream-json`
  session, trimmed to its init, its two Bash calls and its result: `find … -exec ls {} \;` that
  ran, and `rm -rf scratch` that a `PreToolUse` hook denied (`permissionDecision: deny`). An
  exit-2 hook gives the same `PreToolUse:Bash hook error: ` lead (`[<hook path>]: <stderr>` after
  it), seen in a second capture.
- `tests/test_evidence_record.py`: the tests below.
- `tests/test_factory_agent.py`: `_stop()` makes a `hook-refused` stop, so
  `test_each_mend_cause_comes_from_its_own_stop` covers the new cause.
- `tests/test_skills.py`: `_evidence_commands()` reads the briefs' Evidence example, now its `$`
  lines fenced inside a four-backtick example.

Reused: `session_calls()` and `_read_result()` already record a hook's refusal as
`Exit: none (PreToolUse:Bash hook error: …)`; the hook's wording is read from that `why` at
judging time, so a record written before this change (#395's) reads the same, and nothing is
rewritten. `_expected_run()` finds every run.

## Work order

1. The hook's refusal: the fixture, `_hook_refused()`, the `! ` pass and the plain wording.
2. The doubled backslash: `_undoubled()` and the fallback in `evidence_problems()`.
3. The mend cause, the briefs, the docstring.

## Tests

- `test_the_fixture_holds_a_real_hook_refusal`: `session_calls()` reads the fixture's refused
  call with no exit and a why `_hook_refused()` knows, and not as `_refused()`.
- `test_a_hook_refused_call_cited_negated_passes`: `! rm -rf scratch` passes for every role.
- `test_a_hook_refused_call_cited_plainly_says_a_hook_refused_it`: the plain citation is one
  problem in `CITED_HOOK_REFUSED`'s words, never `CITED_NEVER_RAN` or `CITED_NO_EXIT`.
- `test_a_hook_refused_part_never_passes`: `! X` for a refused `X && ls` is still a problem.
- `test_a_doubled_backslash_citation_is_judged_against_its_run`: `\\;` cited for the fixture's
  `\;` passes; a citation that matches as written is judged as written; one matching nothing
  either way is never-ran; the fallback goes one way only.
- `test_the_evidence_prompts_ask_for_citations` grows the fenced-block and `! ` lines.
- `test_the_mend_markers_are_the_evidence_wordings` grows `CITED_HOOK_REFUSED`.

## Rollback

Nothing outside the repo: a `git revert` undoes it. Records written meanwhile are unchanged by it.
