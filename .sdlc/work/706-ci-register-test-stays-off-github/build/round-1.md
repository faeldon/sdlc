I made the one change the intent asks for, the build passed the full check, and the work is left uncommitted.

## Round 1: what was built

**The change.** In `tests/test_nits.py`, `test_this_repos_register_reads_clean` now checks the register's backend first, using `sdlc.register_backend(ROOT)`, which reads the base branch's config without touching the network. When the register is on GitHub issues, the test skips and gives this reason: "the register is on GitHub issues, which the suite never reads: inbox-commit's entry_problems() checks each entry as it is filed". When the register is a file, the test runs as it did before. I also added `import pytest`. That is 7 lines added and nothing else. The workflow file is not touched, so it still has no token and keeps `permissions: contents: read`.

**Why it never failed on this machine.** The test passed here even with a `gh` that always fails. `register_github.fresh()` reuses the reading it keeps in the shared git common directory (`REGISTER_CACHE`), so the test never asked GitHub. To see the CI failure, I ran the test in a fresh clone in `/tmp`, with `gh` replaced by a script that always fails and `GH_TOKEN` unset. Before the fix it failed the way CI does: `can't be read: GitHub couldn't be read: GitHub can't be reached from here`.

**After the fix,** in that same clone:
- **`gh` replaced by the failing script:** `tests/test_nits.py` gave 13 passed, 1 skipped.
- **No local `main` branch, as in a CI checkout of a branch:** the test still skips.
- **`gh` absent from `PATH`:** 13 passed, 1 skipped.

**Other tests reading this repo's live register.** I searched `tests/` for every call that passes the repo root (`ROOT`), and for every subprocess started there. None of them reads the register; they cover the gates, the manifests, drift, deprecations and the suite's file list. So nothing else needed the same treatment. I did not run the whole suite with `gh` signed out to confirm this.

**Proving the test can still fail.** The Approach is the requirement here, and I tested each half of it:
- **It stays off GitHub:** I flipped the check from `== "issues"` to `== "file"`. In the clone with the failing `gh`, the test went red on its `assert problems == []` with the "GitHub couldn't be read" error. I changed it back with Edit.
- **A file register is still checked:** in the clone, I committed `backend = "file"` on `main` along with an `inbox.md` holding a `[nit]` entry that has no `Raised by:` line. The test failed on its assertion: `2026-10-20-1 has no Raised by: NNN-slug (pass) line`. After I added the line it passed. The clone and the fake `gh` were deleted afterwards.

**Docs that restate lists:** none, because the diff adds or changes no count, list or command. There is no `plan.md`, no `checks.md` and no `notes.md`.

- UNTESTABLE: none

- SKIP REVIEW: behaviour: the diff is one test file only; it adds a skip guard to one test, and no script, skill or user-facing behaviour changes.

## Evidence

- **Before the fix:** `uv run --group dev pytest -q tests/test_nits.py::test_this_repos_register_reads_clean` in the worktree, with the failing `gh` stub: 1 passed, because of the cached reading. The same command in the fresh `/tmp` clone: 1 failed, with "GitHub couldn't be read: … no remote on github.com".
- **After the fix, in the clone:** `pytest -q -rs tests/test_nits.py` gave 13 passed, 1 skipped with the failing `gh`, with no local `main`, and with `gh` absent from `PATH`.
- **Breaking the skip check:** 1 failed on the assertion. After restoring it, the file-register case failed with the missing `Raised by:` problem, and passed once the line was added.
- **In the worktree:** `ruff check tests/test_nits.py` reported all checks passed. `ruff format --check` reported it already formatted. `pytest -q tests/test_nits.py` gave 13 passed, 1 skipped.
- **Full gate:** `factory.py check 706` ended "✔ Validation passed". The only other output was a warning that the plugin has no icon, which doesn't change the result. Running it again reported "this code already passed an earlier check (2026-12-30T07:30:16Z) … nothing ran".
