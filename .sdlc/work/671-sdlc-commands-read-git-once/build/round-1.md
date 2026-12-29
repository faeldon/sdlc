I've built all twelve requirements, and the full gate passes on the finished code: `factory.py check 671` went green, and asked again it reported "this code already passed an earlier check… nothing ran". All changes are uncommitted; I committed nothing and didn't touch the register.

## Slices built

- **R1, `_config_at()`.** It runs the `show` first and asks `rev-parse --verify` only when the show fails. All four answers are unchanged. `_host_cases()` now starts two processes instead of three, with no edit of its own.
  - *How I read the spec:* "two for each failing case" covers only the cases where the show fails. A config that won't parse is shown, which proves the ref, so it costs one process. The test pins that.
- **R2, `main()`.** It calls `repo_root()` once: before parsing for an `OWN_SCRIPT_CMDS` command, after parsing for any other, then reuses it.
- **R3 and R4, preflight's diff.** A new `_change_diff(root, path)` holds the read that four parts each made for themselves. `cmd_preflight()` reads `changed_paths()` once and hands the result to `_nits_report`, `_risk_report`/`_diff_rows`, `_context_report`, `_passes_report` and `_cases_report`, each through an optional `found=_UNREAD` argument. `_UNREAD = object()` is a module-level marker for "not given", never a cache. A missing merge base is still None, so each part still says what it said before.
- **R5, ship.** The diff is read once for risk, passes and cases. One `_status_entries()` read before the stamp serves `_dirty_paths()` and `_own_untracked()`, which now take optional `entries`. `_stage_change()` reads status once after the stamp and splits its untracked paths from that read.
- **R6, the ignore rules.** I ran the experiment by hand first: `check-ignore -v -z --stdin` does report `.sdlc/work/` while the folder doesn't exist, and `!.sdlc/work/` leaves no row. There is now one runner (`_check_ignore`) and one reader (`ignore_reading`) returning (whole folder ignored, hits). `folder_ignores()` keeps its signature and answers. `config`, `analyze`, `new`, `readiness` and `seed_context` each make one call. `work_ignored()` is removed; nothing in the repo still names it.
- **R7.** `analyze()` returns its reading under a new internal key, `ignore_reading` (`status` never prints `analyze()`'s dict whole). `analyzed_ignores(a, root, home)` passes it on only when root and home are the same checkout. `next_up()` and `seed_context()` take it as an optional `reading`. Status and the board use it; `_groom_unranked()` passes it directly because it reads one checkout; `groom --group` keeps its own read.
- **R8, the worktree listing.** `worktrees()` is now `_checkouts()` filtered to checkouts with a branch, so there is one parser. An optional `listed` is threaded through the helpers the spec names, plus `_nits_report` and `analyze`. The listing is read once in `cmd_preflight`, `cli_status`, the board's `state()` (including `_on_board` and `register()`), and in `next_id()` under the lock.
- **R9 and R10.** `_base_factory_text()` shows `factory.toml` once. Its text goes to `_park_deadline_at()` and, through `machine_use()`, to `_machine_at()`. On the board the deadline is worked out the first time a card asks for it, via `functools.cache` on a closure that lives only for that `state()` call. `last_touched()` takes an optional `statuses` dict, created empty by each status run, each `_stalled_changes` call and each `state()`.
- **R11 and R12** are proved by `checks.md`. I re-measured `TRAIN_GIT_BOUND`: 547 → 494, and the comment names 671.

## Tests added and what they prove

In `tests/test_git_reads.py`: R1 (counts and answers), R2 (×2), R3 (host layout and plugin layout), R5, R6 (the experiment and the per-command count ×6), R7, R8 (×5), R9 (×2), R10 (×2). R10's test also checks each change's `last_touched` is the same whether status is shared or not. R4's test is in `tests/test_preflight.py`.

Each count test went red at today's numbers before its code changed. I wrote them at the target counts, so that red run is what recorded today's numbers; I didn't first commit them at today's counts as the spec's design describes. Today's numbers were: R3's trio [4,4,5] in host layout and [5,5,6] in plugin layout; R8's listings 2–5; R9 2 and 3; R10 2. R4 and R10's "same time" check guard current behaviour, so they passed before the change.

R3's test counts only the diff's own `ls-files --others`. The docs pass's `ls-files --cached --others` lists every file, which is a different question, so the test leaves it out.

## Proof each test can fail

I broke each with an Edit, saw the named test fail on its assertion, then restored it with Edit and saw it green again:

- **R1:** added an unconditional `rev-parse` before the show → `assert 3 == 2`.
- **R2:** set `root = repo_root()` again after parsing → preflight case `assert 2 == 1`.
- **R3:** dropped `found` from `_nits_report`'s call → `[2, 2, 2] == [1, 1, 1]`.
- **R4:** read the missing merge base as `("", [])` → `{'sensitive': [], …} is None`.
- **R5:** gave `_own_untracked` in ship no `status` → `[False, False, True] == [False, True]`.
- **R6:** left `<work_rel>/` off the stdin list → `assert (False is True)`.
- **R7:** made `analyzed_ignores` always return `_UNREAD` → `assert 2 == 1`.
- **R8:** made `next_id` list for `_worktree_highest` again, and the board call `_on_board` without `listed` → `assert 2 == 1` for each.
- **R9:** board read the park deadline per card → `assert 3 == 1`.
- **R10:** status without `statuses` → `assert 2 == 1`.
- **R11 (`checks.md`):** a module-level `_SEEN: dict = {}` in `board.py` failed it, and so did one test renamed in `test_sdlc.py`.
- **R12 (`checks.md`):** the bound put back to 547 failed it.

## Tests that stand in for changed functions

Per the spec, each stand-in only gained the new keyword; no assertion changed:
- `_passes_report` and `_cases_report` in `test_findings.py`; `_cases_report` twice in `test_evals.py`.
- `work_ignored` → `ignore_reading` twice in `test_next_up.py`.
- `last_touched` in `test_board.py`; `_used` twice in `test_config_resolution.py`; `_change_trees` and `worktrees` in `test_sdlc.py`.

One edit the spec didn't list: in `test_folder_ignores.py`, `analyze()` no longer calls `folder_ignores`, so that test's final "says nothing on None" assertion now also stands in for `ignore_reading` to stay meaningful. No test was renamed or removed.

`plan.md` is still the unfilled scaffold. `notes.md` holds three unticked items: the docs pass's own file listing, `_cases_report`'s host-branch `merge-base`, and `new`'s two listings. Ship will refuse to stamp until each item has a disposition.

## Docs that restate the change

`git grep -n "work_ignored"` finds nothing left. `git grep` for `_config_at`, `check-ignore`, `worktree list`, `_park_deadline_at`, `last_touched`, `_dirty_paths` and `_own_untracked` across README, docs/, AGENTS.md, the factory README and `.sdlc/*.md` finds only statements that are still true.

- UNTESTABLE: none
- PERSON: re-measure the suite with the review's `spawnprof` plugin (spec, *Verification*) and compare the named rows with the 2026-12-29 run, the maintainer

No decisions raised.

## Evidence

- `uv run --group dev pytest tests/test_git_reads.py -q`: 40 passed.
- `uv run --group dev pytest tests/test_git_reads.py tests/test_next_up.py tests/test_folder_ignores.py tests/test_readiness.py tests/test_board.py -q`: 814 passed, 87 skipped.
- `uv run --group dev pytest tests/test_board.py tests/test_status.py tests/test_sdlc.py -q -x`: 1050 passed, 87 skipped.
- `uv run --group dev pytest tests/test_findings.py tests/test_folder_ignores.py tests/test_ship_marker.py tests/test_evals.py tests/test_git_reads.py tests/test_preflight.py -q`: 275 passed.
- `uv run --group dev pytest tests/test_preflight.py tests/test_risk.py tests/test_findings.py tests/test_evals.py -q`: 232 passed.
- `uv run --group dev pytest tests/test_sdlc.py tests/test_windows.py tests/test_config_resolution.py -q`: 806 passed, 1 failed. The failure was `_own_layout`'s writes missing `newline=`; after fixing it, `test_windows.py -k git_reads` gave 2 passed.
- `uv run --group dev pytest -q -n 4 tests/test_checkout.py tests/test_adoption.py`: 103 passed. I ran this with 4 workers while `SDLC_CPUS` was 1, which is over my share; every later run used one.
- `tests/test_train.py -k "test_the_step_memos_change_no_step or …"`: 494 git processes with the bound at 0, then 6 passed with it at 494.
- `SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 671`: both checks passed. Against each break they failed, and after restoring they passed.
- `uv run --group dev ruff check scripts/ tests/`: clean. `ruff format --check`: 234 files already formatted.
- `factory.py check 671`: green, ending "✔ Validation passed", with a remote-gate warning that the mirror's Actions budget runs out about 2026-12-29. Asked again, it said "this code already passed an earlier check… nothing ran", exit 0.
