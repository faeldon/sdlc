The evidence was refused because the last time I ran `test_agent_records_a_train_round_s_mend_and_verdict` by name was during a deliberate break, so it exited 1. I've rerun it on the restored tree and it passes. I edited nothing in this pass, so the green gate (remote run 51894242262) still stands. The round's work is as reported before, and still uncommitted.

## The kept changes
- **security C1 (a train round's replies could be rewritten by its builder): fixed.**
  - **The record.** When `agent` writes a train round's reply, `record_review_build()` now records two things in `<name>.build` beside it: the build the session read, and the hash of the reply as written. That covers a reviewer's reply, a reviewer's mend, and the arbiter's `verified.md`. `_reply_current()` checks both.
  - **A rewritten review.** If the builder changes a reviewer's reply after it was recorded, for example `CHANGES` turned into `PASS`, the reply reads as missing and the reviewer is asked again.
  - **A rewritten or unrecorded `verified.md`.** `_train_verdicts()` weighs `verified.md` only if it is the one recorded for the current build. Otherwise the round goes back to `arbitrate`. This also stops an old `verified.md` from a previous build being reused.
  - **Mends.** A reviewer's mend records the reply it rewrote, so a mended reply still counts.
  - **Callers and docs.** `cmd_agent` records for `patch-review`, `patch-arbitrate` and a reviewer's `patch-mend`. The train driver and the patch-round tests record as `cmd_agent` does. The factory README's `check` and `arbitrate` rows now say what binds a reply.
- **docs C2 (the hook sentence): restored.** The factory block in AGENTS.md is back to base word for word, including the full sentence on what the hook prints. With that sentence back, the block has no room left under its 30-line limit, so the 581 sentence moved to the Autopilot block, next to `NO_PATCH_AUTOPILOT`. That added one line to the Architecture section, taking it to 401 against its 400 limit. To win it back I joined the last two lines of the *skills' cases* block, a one-line wrap change.
- **docs C3 (two over-long README lines): rewrapped** to under 100 columns: the train bullet's "patches in place…" line and the put-back sentence.

## The nits
- **D1 against R15's text:** the spec still says the put-back diff runs "from the first train round's BASE-TREE to the stacked tip", while the build carries each round's own diff (D1). I can't edit `spec.md`. Either D1 gets your tick, or the spec is amended when the change lands.
- **The FIXED-lines cases:** no real builder report has a `- FIXED:` line yet, because 581 introduces it. I copied two cases from real `- BUILT:` lines in history instead. Those showed a gap: builders put a name in backticks inside a sentence, and `fixed_lines()` never read that name on its own, so loop (a) could miss it in a red gate's output. `fixed_lines()` now reads each backticked name as a part of its own.

## Breaking the code: what I broke, and which test went red
- `_reply_current()` compared only the build, not the hash → `test_a_reply_rewritten_after_its_record_counts_for_nothing` failed with `('done', []) == ('check', ['code'])`. The rewritten `PASS` let the round end `done`, which is the hole the reviewer found.
- The `verified.md` check in `_train_verdicts()` switched off → the same test failed: `'done' == 'arbitrate'` ("a verdict the script never recorded").
- `cmd_agent` recording reviewers alone → `test_agent_records_a_train_round_s_mend_and_verdict` failed: `'check' == 'arbitrate'`.
- `cmd_agent` recording reviewers and mends, but not the arbiter → the same test failed: `('arbitrate', []) == ('done', [])`.
- The two new FIXED cases failed before the code change, each missing the backticked name as a part.

Each test was green again once the code was put back; both new tests pass on their own now.

## Tests run by name
- `tests/test_patch_round.py`: 44 passed (the new tests included)
- `test_agent_records_a_train_round_s_mend_and_verdict` and `test_a_reply_rewritten_after_its_record_counts_for_nothing`: 1 passed each, rerun just now
- The 14 patch-round tests in `tests/test_train.py`: 14 passed
- The R12 and R14 tests: 2 passed
- `tests/test_feature_map.py` and `tests/test_factory_docs.py`: 58 passed
- `sdlc.py accept 581`: passed
- ruff check and format: clean

## `plan.md` and `notes.md`
`plan.md`'s *As built* section gains three entries: replies bound to the script's write, backticked names in `- FIXED:` lines, and where the 581 sentence now sits in AGENTS.md. `notes.md` is unchanged, with its two open items.

## Decisions
- DECISION: [default] Put AGENTS.md's 581 sentence in the Autopilot block, beside `NO_PATCH_AUTOPILOT`, since the factory block can't hold it beside the full hook sentence. Going ahead unless told otherwise.
  - OPTION: the Autopilot block — the hook sentence stays as it was; the patching rule sits beside the rule that autopilot never patches
  - OPTION: the factory block, the hook sentence cut back again — the train's rule sits with the train; it reverses C2
  - OPTION: a new short block for the landing train — a home of its own; one more block for one sentence
  - WHY: C2 asks for the hook sentence as it was, and the map's 30-line block limit leaves no room beside it

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_patch_round.py
$ uv run --group dev pytest -q tests/test_patch_round.py::test_a_reply_rewritten_after_its_record_counts_for_nothing
$ uv run --group dev pytest -q tests/test_patch_round.py::test_agent_records_a_train_round_s_mend_and_verdict
$ uv run --group dev pytest -q tests/test_patch_round.py -k "fixed_lines or train_round"
$ uv run --group dev pytest -q tests/test_train.py -k "red_laid or kept_lines_alone or autopilot_s_train_never or train_patch_opens or gates_and_reviews or fix_after_a_review or done_round_is_amended or empty_gate_round or fourth_round or each_loop or killed_round or put_back_keeps_the_train or put_back_that_cannot or every_train_step"
$ uv run --group dev pytest -q tests/test_train.py::test_each_loop_stops_the_train tests/test_train.py::test_a_killed_round_resumes_from_its_records
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py
$ uv run --group dev ruff check plugins/factory/scripts scripts tests
$ uv run --group dev ruff format --check plugins/factory/scripts scripts tests
$ git grep -n -i "build it read\|build its session read\|for the build it" -- docs plugins/factory/README.md plugins/factory/skills
$ uv run --quiet --script scripts/sdlc.py accept 581
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 581
```

The last command is the green gate (remote run 51894242262, exit 0).
