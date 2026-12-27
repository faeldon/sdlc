I re-ran both cited test commands without a pipe and both passed (2 passed, then 1 passed). The script had read my earlier runs on deliberately broken code as the last ones. The tree is the one I handed back, uncommitted, and nothing a put-back does has changed, only what it says.

When `train --stop` can't put a change back, it now says how to finish the job by hand. It no longer tells you to run `train --eject`, which a stopped train can't use.

**What changed.** `_put_back()` now takes who called it, `"eject"` or `"stop"`. It passes that down to `_round_diffs()`, where both "won't apply" refusals are worded. Two small helpers pick the ending:

| Refusal | `--eject` ends with | `--stop` ends with |
|---|---|---|
| Uncommitted edits (outside the change's folder) won't apply | as today: discard or change them in `<worktree>`, then run `train --eject <NNN>` again | set them aside or discard them in `<worktree>`, then put the branch back with `git -C <worktree> reset --keep <pre-train sha>` |
| Patch rounds won't apply | its branch stays at `<stacked sha>`, which holds their code: put it back by hand with that reset, keeping what you want from `<stacked sha>`, then run `train --eject <NNN>` again, and `/sdlc-factory:build <NNN>` for a patch round to build them again | the same, up to the reset, with no eject |

I passed an argument rather than having each caller add its own ending, because a caller can't tell the two refusals apart from the other reasons a put-back fails. The pre-train sha comes from `_back_to(mine)`. Every other refusal reads as before.

**Tests**, in `tests/test_train.py`, next to the existing put-back tests:
- `test_left_edits_that_cannot_apply_refuse_naming_them` (the uncommitted-edits case): a stop's problem now has to contain `git -C <worktree> reset --keep <sha>` and must not contain `train --eject`. The eject must say `train --eject <NNN> again` and must not name the reset.
- `test_a_put_back_that_cannot_carry_them_refuses` (the patch-rounds case): the eject must name the reset, the stacked sha, `train --eject <NNN> again` and `/sdlc-factory:build <NNN>`. The stop must name the reset and the stacked sha, and no eject.
- A small `_back_of()` helper reads the expected sha from the train's state.
- Before the code change, both tests failed on their way-on assertions.

**Proof each check can fail:**
- **Stop's wording:** I changed `caller == "stop"` to `"STOP"` in both helpers. Both tests failed on their assertions: the stop's problem still said `train --eject`.
- **Eject's patch-rounds wording:** I made the eject return the stop's text. The patch-rounds test failed on `assert f"train --eject {num} again" in said and f"/sdlc-factory:build {num}" in said`.
- I put both back with Edit, and both tests pass again.

**Runs:** the two tests by name (2 passed); the patch-rounds test alone (1 passed); the put-back, eject and stop tests in `tests/test_train.py` (80 passed); ruff check and format check on both files, clean. I didn't run the full gate.

**Docs:** the factory README's put-back paragraph and `skills/land/resume.md` now give each command's way on. I searched for other places quoting these refusals and found none.

**Decision for you:**
- DECISION: [default: spec] For an eject whose patch rounds won't apply, I named a reset by hand, then the eject again, then `/sdlc-factory:build <NNN>`, instead of "change patch-k". Going ahead with that unless told otherwise.
  - OPTION: reset by hand, then eject again, then a patch round. Every command named can run in that state, though the rounds' code leaves the branch, kept only in the stacked commit.
  - OPTION: name the round to change, as the Approach first suggested. Shorter, but editing the worktree doesn't change the diff the put-back carries, so the eject would refuse again.
  - WHY: the intent says no message may name a command that can't run in that state.

- UNTESTABLE: none

Nothing was added to `notes.md` and I wrote no `plan.md`. I left out any `SKIP REVIEW` line because `train.py` is a sensitive path, so the light review doesn't apply here.

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them
$ uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses
$ uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py
$ uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
$ git status --short
```

The gate's one failure, `test_a_killed_round_resumes_from_its_records`, was a flaky failure on the remote runner, not a fault in this change, so I made no code edits this time. A full run of the factory's `check` command, the whole suite plus `claude plugin validate`, has since passed with nothing edited after it.

**Why it's unrelated:** the test kills a running `train --run` loop and resumes it until the batch lands whole. It never ejects or stops a change, so it never reaches a put-back, and this change only rewords the put-back's two "won't apply" refusals.

**What I ran:**
- The test alone passed.
- Four copies run at the same time all passed.
- The full check passed (remote run 52136075545).

The failed remote run had spent 667 s in `tests/test_train.py`, which points to timing on that runner. This round's build is unchanged from the report above, including the open `[default: spec]` decision on the eject's patch-rounds wording.

- UNTESTABLE: none

One thing for you: the remote gate warned that the gate mirror's Actions budget runs out today, 2026-12-27, before the month resets on 2027-01-01. It said raising it by $163 would carry it there; without that, later gates may run locally instead.

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py::test_a_killed_round_resumes_from_its_records
$ uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them
$ uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 640
```
