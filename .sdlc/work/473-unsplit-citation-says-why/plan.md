# Plan

> How 473 is built: the files it changes, in what order, and what proves each piece.

## Files to change

- `plugins/factory/scripts/evidence.py`: `command_parts()` becomes a thin wrapper over a new
  `_split(command) -> (parts, reason)`, each of its `return whole` naming its reason (`UNSPLIT_*`
  words beside the loop); every caller of `command_parts()` sees the same list as before. A new
  `_unsplit_run(calls, key, name)` finds the latest started call that `_split()` kept whole and
  whose text holds the citation (or a `! ` citation's bare command, or a `_cloned()` form) as a
  whole-word run. `evidence_problems()`'s never-ran branch (not the copied one) uses it: the
  refusal keeps `CITED_NEVER_RAN`'s words (so `mend_causes()` still reads `never-run`) and adds
  `CITED_UNSPLIT`, the reason and "run it on its own". The docstring's *Parts of a call* gets the
  new refusal.
- Prompts: `plugins/factory/agents/builder.md`, `reviewer-behaviour.md`, `resolver.md` and
  `plugins/factory/prompts/mend.md`, one sentence each where they say to cite a command exactly
  as it ran.
- `tests/prompts/*.txt`: the six recorded prompts that carry mend.md's evidence line, re-recorded
  with `SDLC_RECORD_PROMPTS=1` (only those six changed).
- `tests/test_evidence_record.py`: beside the existing parts tests (the intent's
  `tests/test_evidence.py` is the issue-evidence report's file; the parts tests live here).

Reused: `_command_key()`, `_cloned()`, `NEGATED`, `ECHO_EXIT_RE`, `_judged()`/`_parted()`/`_call()`
in the tests.

## Work order

1. The reason: `_split()` and a portable test that each whole-kept shape names its reason and
   that `command_parts()` is unchanged for every existing case (the existing tests stay green).
2. The refusal: `_unsplit_run()` and `evidence_problems()`'s branch, tested through
   `evidence_problems()` for each reason, a plain chain still passing, a citation in no call
   still refused in the old words, and a look-alike that isn't a whole-word run refused as before.
3. The prompts' sentence, and a test that each of the four says it.

## Tests

- Outcome 1 (the refusal says so, the reason, run it on its own): slice 2's tests, one call per
  reason.
- Outcome 2 (others unchanged, nothing refused passes): the existing suite, plus slice 2's
  no-call and not-a-whole-word cases.
- Outcome 3 (prompts): slice 3's test.
- Outcome 4: all of the above.

## Rollback

Nothing outside the repo: `git revert` undoes it all.
