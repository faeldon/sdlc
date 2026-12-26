I built all three nits and the full gate passed (10,220 tests, 89 skipped). One thing I did differently from the Approach: stops on a resumed proposal write nothing, because `_close_stopped()` would amend the branch of a change that close already has in hand (see the decision below). I've rerun the three test commands unpiped so their exits can be read; nothing was edited after the full check.

## Slices built

1. **`check_seconds()`** (`tests/remote_gate.py`, nit 2026-12-26-1): the step check and the time subtraction now sit inside the guard. A job or step that isn't a dict, steps that aren't a list, or an aware time beside a naive one all give `None` instead of raising.
2. **`keep_times()`** (`tests/remote_gate.py`, nit 2026-12-25-24): after merging, it keeps only the paths in `suite_files(self.root)`, the same list `split()` uses. It writes the file only when the result differs. If the suite can't be read, the file stays as it was.
3. **A resumed `stale` proposal** (nit 2026-12-25-26):
   - **Close (`scripts/closing.py`):** `_close_pr()` now reports `unfinished: true` when a proposal is `stale` only because close's own push or pull-request text was left half-done (base and branch where the record says, nothing to fold).
   - **The landing (`landing.py`):** `_pr_propose()` lets a resuming train go on past `stale` only when `unfinished` is set. Any other stale stops the train, says why, and names `/sdlc:close NNN`.
   - **Why close changed too:** the Approach didn't name `closing.py`. I tried a kill before close records the pull request's number: `--check` said `stale` with nothing else to tell the two cases apart. That is exactly the resume `test_a_killed_train_proposes_once[_kill_before_close_records]` covers, so stopping on every resumed `stale` would have broken it. One new key in the report was the smallest fix, and it keeps the factory from reading close's record file itself.

## Tests, and each requirement's broken run

- **A1:** new `test_a_malformed_run_has_no_check_time` (4 cases). I replaced the shape guard with `if False:` and dropped `TypeError` from the `except`. All 4 went red with the raise the nit describes (TypeError, AttributeError, and naive minus aware), which is what this test exists to catch. Restored: green.
  - Only the aware/naive case is checked end to end. On the other three, the gate's own run reading already falls back (exit 75) before `check_seconds()` runs.
- **A3:** I extended `test_a_run_keeps_the_times_its_log_reports` (a deleted file's entry now drops out) and added `test_kept_times_drop_only_what_the_tree_lost` (no suite, nothing new).
  - Broke the filter (`or True`) and the "only when changed" check (`if False:`): `keeps_the_times[pass]`, `keeps_the_times[red]` and `drop_only[nothing new]` failed on their assertions.
  - Then made the suite read tolerate a missing `pyproject.toml`: `drop_only[no suite]` failed on its assertion. Restored: green.
- **A2:**
  - In `test_pull_request.py`, `test_a_refresh_that_stopped_before_its_push_is_finished` now asserts `unfinished: true`. Two other tests, `test_check_writes_nothing_and_asks_only_what_no_yes_covers` (base moved) and `test_check_names_every_fixup_and_writes_nothing` (a teammate's commits), assert it is absent.
  - New `test_land_pr.py::test_a_resumed_stale_proposal_goes_on_only_for_close_s_own_push[unfinished|moved]`.
  - Breaking close to report `unfinished` on every stale turned the base-moved and teammate-commits tests red on their assertions.
  - Breaking the landing guard (`and False`) turned `[moved]` red (exit 0, not 1).
  - Breaking close to never report it turned the refresh test red, along with `[unfinished]` and `test_a_killed_train_proposes_once[_kill_before_close_records]`, which proves the go-on side. Restored: green.

**Tests run by name:** `test_remote_gate.py` 72 passed; `test_land_pr.py` and `test_pull_request.py` 503 passed, 1 skipped; `test_skills.py`, `test_nothing_local.py` and `test_modules.py` 856 passed. The full check ran last of all the edits.

## Docs and plan

- **Docs:** `docs/REFERENCE.md` gets a line on the train's pull-request behaviour (a half-made proposal is resumed only when `unfinished`). `skills/close/pull-request.md` Step 0 lists the `unfinished` key. `docs/CONTRIBUTING.md` says deleted files drop out of the kept times.
- **`plan.md`:** written for this change because it touches several files. It records the `closing.py` addition and stopping through `stop()`. Nothing went to `notes.md`.

- DECISION: [default: spec] Stop a resumed `stale` through `_pr_propose()`'s own `stop()` (a refusal with `way_on`, nothing written), not `_close_stopped()` as the Approach says. Going ahead with `stop()` unless told otherwise.
  - OPTION: `stop()` — keeps R16's rule that nothing is written in a worktree once close has the change; the refusal names `/sdlc:close NNN`, but no `runs/land-step.md` records why
  - OPTION: `_close_stopped()` — the record says why, but its amend moves the change's branch under close's proposal record, and writes into a change already handed to close
  - WHY: `_pr_first()`'s docstring and R16 already say a stop is "never written on one that was (`proposing`)"
- FINDING: This round's remote gate didn't run: "gate (3) ran no steps (the minutes may have run out)", so `check` fell back to a local run. The gate mirror's Actions minutes may be spent.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_remote_gate.py
$ uv run --group dev pytest -q -n 4 tests/test_land_pr.py tests/test_pull_request.py
$ uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_nothing_local.py tests/test_modules.py
$ uv run --group dev ruff check tests/test_remote_gate.py tests/test_land_pr.py tests/test_pull_request.py tests/remote_gate.py scripts/closing.py plugins/factory/scripts/landing.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 588
```

Docs search for each list the diff touches: `git grep -n "stale" -- plugins/factory/README.md plugins/factory/skills/land docs/REFERENCE.md`, `git grep -n '`approves`\|`asks`' -- docs skills plugins/factory/skills` and `git grep -n "newest time" -- docs tests/remote_gate.py`. They found REFERENCE.md:479, pull-request.md Step 0 and CONTRIBUTING.md:188, each now brought in line. `land/resume.md` only says the train never pushes a stale proposal it is waiting on, which still holds.
