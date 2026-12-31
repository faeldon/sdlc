I built all four parts of 807 and left them uncommitted. Every test I touched passes. The one full `check` run had a single failure, `test_groom_writes_nothing`; I fixed that test and it passes, but I didn't rerun the whole suite, so the gate's run is the first full one on the final tree.

## Slices built

1. **Uninstall lists the passage in an imported guide** (nit `2026-12-31-63`). `uninstall_plan()` now uses the one `guide_passage()` reading it already makes, and adds that reading's `present` file to the files it reads for `mentions`. Each path is read once however it is written (`./AGENTS.md` and `AGENTS.md` are one). This also fixes an existing double listing: a policy doc written `./AGENTS.md` had each of its lines listed twice, once under that name and once under the default context doc `AGENTS.md`.
2. **The copy's lock** (`2026-12-31-56`). A new `_copy_lock()` in `scripts/register_github.py` takes an exclusive lock on `REGISTER_LOCK` (`sdlc-register.lock`, in the git common dir) through `sdlc.closing._lock` and `_unlock`. It is held only around the load, change and save in `_touched()`, in `fresh()`'s failure branch and in `fresh()`'s closing save, never around a call to GitHub, and it is not `_main_lock()`. If the lock file can't be opened, the update goes ahead unlocked, so no write or reading fails because of it.
3. **The keys** (nit `2026-12-31-57`). A new `_number()` accepts ASCII digits only, so `'²'` is not taken for a number. `_wrote()`, `ids_used()` and `adopting()` use it.
4. **The docstring** (nit `2026-12-31-58`). The GitHub tracker's `issue()` now says "four ways" and names `fresh()`'s (783).

## Tests added and their broken runs

- **Two updates at once keep both.** `test_two_updates_to_the_copy_at_once_keep_both` covers five pairs: two `_touched()`, a `_touched()` and a `fresh()` in either order, and a `_touched()` and a failed `fresh()` in either order. The second update runs on another thread between the first's load and its save.
  - Broken run: I removed the `sdlc.closing._lock(fd)` call. All five went red on their assertions: a lost `wrote` mark, missing `holders`, or a lost `why`.
- **No reader waits on a landing.** `test_updating_the_copy_waits_on_no_landing` holds `_main_lock()` on another thread while the copy is updated.
  - Broken run: I made `_copy_lock()` take `_main_lock()`. It went red: "the copy waited on the main lock".
- **A lock file that can't be made changes nothing.** `test_a_lock_that_can_t_be_made_leaves_the_copy_as_today` puts a directory where the lock file goes.
  - Broken run: I removed the `suppress(OSError)` around `os.open`. It went red: "the write's mark is saved".
- **A `'²'` key reads as no key.** `test_a_key_int_cant_read_is_no_key` is parametrized over `fresh`, `adopting` and `ids_used`.
  - Broken run: I made `_number()` plain `isdigit()`. All three went red with "<reader> stopped on the key".
- **Uninstall.** `test_uninstall_lists_the_passage_in_an_imported_guide` uses a `CLAUDE.md` that only imports `docs/GUIDE.md`, with the passage in the guide.
  - Broken run: I removed `guide["present"]` from what uninstall reads. It went red: `set() == {'docs/GUIDE.md'}`.
- **Each line listed once.** `test_uninstall_lists_a_line_once_however_its_path_is_written` names the policy doc `./AGENTS.md`.
  - Broken run: I removed the `Path(...).as_posix()` step. It went red: `[3, 3] == [3]`.
- **The docstring** is proved by an acceptance check in `checks.md`, not by a broken run.

I put the code back after each break with Edit and reran the tests green.

## Other edits

- **`tests/test_modules.py`:** `REGISTER_LOCK` is added to `WRITES_WITH_NO_WAIT`, and its comment carries the fixed words.
- **`tests/test_groom.py`:** `test_groom_writes_nothing` already let the copy change; it now lets the lock file beside it appear too. This was the one failure in the full run.
- **Docs:** the module's docstring, `skills/uninstall/SKILL.md` (`mentions`), `docs/REFERENCE.md` (uninstall, and the register's copy) and `docs/CONTRIBUTING.md` (the *Layout* row for `register_github.py`) now say what changed.

I wrote no `plan.md` and left nothing in `notes.md`.

- UNTESTABLE: none

There is no `SKIP REVIEW` line: the diff touches `scripts/register_github.py`, which this repo lists in `[review] sensitive`, so the whole panel runs.

## Evidence

- **Uninstall, before the fix:** `uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "imported_guide or however_its_path"`: 2 failed. After the fix, `-k uninstall`: 18 passed.
- **Register tests, before the fix:** `uv run --group dev pytest -q tests/test_register_github.py -k "two_updates or waits_on_no_landing or can_t_be_made or int_cant_read"`: 7 failed and 1 passed. The `_main_lock` test passes before the fix too; its broken run is what proves it. After the fix and the test corrections: 8 passed.
- **Broken runs:** each run named above failed as described, and each passed again once the code was put back.
- **Touched files:** `uv run --group dev pytest -q tests/test_register_github.py tests/test_setup_lifecycle.py -n 4`: 292 passed. `tests/test_modules.py tests/test_skills.py tests/test_setup_lifecycle.py -n 4`: 1105 passed. `tests/test_modules.py tests/test_windows.py`: 699 passed.
- **Lint:** `ruff format --check` and `ruff check` on `tests` and `scripts`: clean.
- **Acceptance check:** the `checks.md` block run under `sh -e`: exit 0.
- **Full gate:** `factory.py check 807`: 1 failed (`test_groom_writes_nothing`, the new lock file), 12488 passed, 95 skipped. After the groom test was fixed, `uv run --group dev pytest -q tests/test_groom.py::test_groom_writes_nothing`: 1 passed. The whole suite was not rerun after that.
- **Docs search:** `git grep -n "sdlc-register\.json\|sdlc-ci\.json"` and `git grep -n "three ways"` across `scripts`, `docs` and `README.md` found the CONTRIBUTING row and the REFERENCE paragraph, which are updated. No other doc restates the list of state files or the tracker's reads.

I rewrote the refused line in `checks.md` so every command in the check is in a shape the read-only list passes, and the check still passes.

The refused line was the second `grep`. It was in double quotes, with backslashes to escape the backticks and brackets. It is now single-quoted with no backslashes:

```sh
grep -qzE 'listing.s[[:space:]]+place[[:space:]]+[(]`fresh[(][)]`,[[:space:]]+783[)]' scripts/trackers/github.py
```

- `[(]`, `[)]` and the backticks match literally inside single quotes, so they need no escaping.
- The `.` in `listing.s` stands for the apostrophe, which can't go inside single quotes.

The check's other two commands were already in passing shapes and are unchanged. Only `checks.md` changed this round; no code, so nothing on the code side needs rerunning.

## Evidence

I ran the check's `sh` block under `sh -e`: it exited 0 and printed `CHECK OK`. `git status --short` afterwards showed the same changed files as last round, so the check leaves the tree unchanged.
