D2 is fixed: after `git mv bb.txt moved.txt`, a put-back now leaves both paths uncommitted, so the deletion of `bb.txt` never goes into a commit. The full gate passed on the last run, with nothing edited after it.

## What changed

**`landing.py`, `_status_entries()`**: it has a new `olds` flag, off by default. When it is on, a rename's or copy's old path is listed as its own entry, right after the new path and with the same code. Its other callers don't set the flag, so they read status exactly as before.

**`train.py`, `_stray_paths()`**: it turns the flag on, so after a `git mv` the left paths are both `bb.txt` and `moved.txt`. The put-back then restores `bb.txt` from the stacked commit before the reset and stages nothing for either path. After the move, `bb.txt` shows as deleted and `moved.txt` as untracked, both uncommitted.

**`landing.py`, `_amend_record(leave=…)`**: it turns the flag on whenever `leave` is given. The old path then counts as a left path, and since it was staged, it is unstaged before the amend. Without `leave`, the done-round `also` path is unchanged.

**Test stand-ins**: three tests swapped in their own `_status_entries()` with the old one-argument signature, and one of them failed the first gate run. I gave all three the new optional `olds` argument:
- `test_resolve_continue_reads_status_once`
- `test_resolve_continue_refuses_when_status_cant_be_read`
- `test_the_worktree_print_is_none_when_a_listed_file_is_gone`

## The test

`test_an_eject_never_commits_a_renamed_path_s_deletion`: a builder runs `git mv bb.txt moved.txt` and its round stops on its third red gate, then the change is ejected. The test asserts:
- the stacked commit that `undo` names still holds `bb.txt`;
- `HEAD:bb.txt` equals the pre-train copy;
- the worktree status is exactly `D bb.txt` and `?? moved.txt`;
- `edits.paths` is `["bb.txt", "moved.txt"]`.

On the code as it stood, it failed on the "never committed" assertion, because the stacked commit had lost `bb.txt`.

## Breaking the code to show the test can fail
- **`_stray_paths()` without old paths:** the amend refused `bb.txt` as a stray, and the eject's `(0, 'ejected')` assertion failed with `(1, 'refused')`.
- **`_amend_record()` without old paths:** the "never committed" assertion failed, with `bb.txt` missing from the stacked commit.

Both were put back with Edit, and the test was run green again.

## Runs
- The put-back tests plus the git-process bound test and the 614 R11 cases: 16 passed.
- The three stand-in tests and the new test: 4 passed.
- `factory.py check 634`: the first run was red only on the stand-in signature. The second run passed on the remote gate (run 52120665232), and both plugin validations passed. The mirror warns that its Actions budget runs out today.

I ran no git command myself; only the tests and the gate did.

- BUILT: D2: `_stray_paths()` and `_amend_record(leave=…)` count a rename's or copy's old path as a left path (through `_status_entries(olds=True)`), so after `git mv a b` the staged deletion of `a` is never committed; `test_an_eject_never_commits_a_renamed_path_s_deletion` covers it and fails against the previous code

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "renamed_path or step_memos_change_no_step or put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry or pair_ends_on_every_way_out"
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py::test_resolve_continue_reads_status_once tests/test_train.py::test_resolve_continue_refuses_when_status_cant_be_read tests/test_train.py::test_the_worktree_print_is_none_when_a_listed_file_is_gone tests/test_train.py::test_an_eject_never_commits_a_renamed_path_s_deletion
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 634
```
