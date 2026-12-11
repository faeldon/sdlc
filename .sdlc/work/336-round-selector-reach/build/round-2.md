I've addressed all four kept lines and made the three nits. One nit was a real bug, now fixed: deleting a command from a script that has `main()` skipped the process-starting tests. The mutation check now runs on its own and catches every mutation the reviewers named. The selector and its test file pass with the always-run set (1,080 tests), and ruff is clean.

**Why the evidence was refused:** last time I ran the mutation script joined to a `grep` with `;`, so it never counted as its own run. That script also had two faults:
- its `args=` mutation never applied;
- it restored `.sdlc/round-tests.py` from a copy taken before this round's docstring rewrap.

That copy is identical to the file it restored, so nothing was lost. Before the new run I confirmed the file on disk is current: it has `_entry_known()` and the rewrapped docstring, and `callers()` is gone.

I rewrote `/tmp/mutate336.sh`. It now copies the current file first, applies each mutation to its exact text, and runs the new tests. It exits non-zero if a mutation survives or the file isn't restored byte for byte. Its run caught all three and restored the file:
- dropping `loose or` fails the entry-point test;
- removing the `args=` line in `argv_strings()` fails the argv test;
- changing `<= hub` to `< hub` fails the new boundary test.

## Kept lines
- **C1 and C4 (module-level change, one case):** the entry-point test now writes `"import os\n" + ENTRY` to `entry.py` and expects `tests/test_whole.py` to be picked.
- **C2 and C3 (`args=`, one case):** `ARGV` gains `tests/test_args_kw.py`, holding the name only as `go(args=["tidy"])`.

## Nits
- **Deleted command:** I added a case to the entry-point test that removes `cli_go` and expects `test_whole.py`. It failed before the fix. `_has_main()` is now `_entry_known()`: the process-starting tests also run when a changed name is no longer defined in its script. The module docstring now lists "a deleted definition".
- **`callers()`:** deleted. `_reach()` stays for `runners()`.
- **Hub boundary:** new `test_a_definition_read_by_exactly_hub_readers_is_followed`. A definition with exactly `HUB_READERS` readers isn't a hub, so the test reading its reader is picked.

`plan.md` now records `_entry_known()` and the removal of `callers()`. Nothing new went into `notes.md`.

## Evidence

$ bash /tmp/mutate336.sh
$ uv run --group dev pytest -q -n auto tests/test_round_tests.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_windows.py tests/test_suite_shape.py
$ uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
