A citation of `cd <own worktree> && X` is now accepted when the session ran X bare right after a failed `cd <tmp>/… && …` with no reset line. It is judged by X's own exit.

The prompt says Tier 2, but `intent.md` says `tier: 1` and there is no `spec.md`. I built to the intent's Approach and wrote no `plan.md`.

**What I built (one slice)**
- **`plugins/factory/scripts/evidence.py`**: in `_home_walk()`, the failed-call branch now also accepts a move plainly under `<tmp>/`. A new `_scratch()` checks the path, refusing `..`, `$`, backticks and backslashes. Its docstring and the module docstring cite 540's record and say it shows only `<tmp>`.
- **`plugins/factory/README.md`**: the list of rules the check applies now names the scratch case.
- **`tests/test_modules.py`**: the new `<tmp>` mark is pinned to `run_records.TMP_MARK`, and the new names are added to the evidence list.

**Tests**

They are in `tests/test_evidence_record.py`, beside 337's. The Approach named `tests/test_evidence.py`, but that file tests something else.
- `test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing` covers 540's shape. X at exit 0 passes, X at exit 1 is reported as red, and the scratch step itself still doesn't count as run at home.
- `test_a_scratch_move_that_may_have_carried_still_leaves` covers what is still refused:
  - a scratch move that exited 0, had no exit, or only echoed a non-zero one
  - paths not plainly under `<tmp>`, and calls that also moved elsewhere
  - a failed scratch move made while already away
  - a failed move into another change's worktree or the main checkout

**Proof the tests can fail**
- **540's shape accepted:** the first test went red on its assertion ("the session never ran it") before the scratch case existed. I tried to repeat that by removing the case again, but the machine's slots were short each time and the test never started. The red run before the code is the proof.
- **Move that exited 0:** I let a scratch move count whatever its exit, and the second test went red on the `&& true`, exit 0 case.
- **Another change's worktree:** I let a failed move into one count, and the second test went red on `002-other`.
- **Main checkout:** I let a failed move into it count, and the second test went red on that case.

All the breaks are undone, and the green runs below are on the restored code.

I also replayed 540's committed record through the new code. In all three of its runs, the bare pytest after the failed scratch step now reads as run at home.

**Known limit:** a worktree of this repo kept by hand under the temp folder, outside the main checkout, would be recorded as `<tmp>/…` and so read as scratch. The plugin's own worktrees never sit there.

There is no `notes.md`, and I raised no decisions.

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev python /tmp/replay544.py
$ git grep -n -i "failed call's move\|move inside the checkout" -- plugins/factory docs README.md AGENTS.md scripts
```
