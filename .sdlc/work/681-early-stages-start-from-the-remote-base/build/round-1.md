I built all 20 requirements. The tree is left uncommitted, and the full gate passed on the final code through `factory.py check 681` (2026-12-30T00:39:04Z).

## Slices built

1. **The pull itself, in `scripts/closing.py`.**
   - `pull_base(main, cfg)` is a new named entry. It fetches the base branch from `[release] remote` with no lock held, bounded by `PULL_BASE_TIMEOUT` (30 s). Then, under `_main_lock()`, it reads the local tip, the main checkout's branch and its tracked changes again, and calls `_ff_base()`, which runs `merge --ff-only`.
   - It reports `current`, `pulled`, `ahead` or `left` with `remote`, `branch`, `from`, `to`, `commits`, `why` and `command`. With no remote by that name it returns None.
   - In the plugin's own repo, read in place, a range touching `RUNNING_CODE` is left for the person with the hand command.
   - `_fetch_base()` was lifted out of `_read_base()`, whose fetch is unchanged. `_ff_base()` was lifted out of `_move_base()`.
   - `_ask_remote()` gains `timeout`: git then runs in a process group of its own, ended whole on the timeout through `sdlc._communicate_whole()`.
2. **The callers in `scripts/sdlc.py`.**
   - `new --worktree` pulls before the number is claimed and prints one line through `pull_line()`. `--base` naming another branch gives one `left` line and no fetch.
   - `base` pulls after `trunk_refusal()`. `resolve` pulls at its start only.
   - `PULL_LINE_RE` is new, and `cmd_base()`'s docstring now says what moves.
3. **The factory.** `fresh_branch()` returns a fourth value, the pull. `fresh` and `open-seed` carry `pull`; `open-seed` reads `new`'s line through a pinned copy of `PULL_LINE_RE`. `train --begin` reads the tip again after the bring-up and lists the pulls.
4. **Pins.** `tests/conftest.py` makes git refuse the http, https, ssh and git transports in every test. `pull_base` is added to `CLOSING_NAMES`. The git-env pins now cover the bounded `Popen`.
5. **Docs.**
   - AGENTS.md now says "Eleven" writes before a WAIT, naming `pull_base()`, and "outside the eleven above".
   - REFERENCE.md gains *Starting from the remote's base*.
   - Ship, intent, build, `build/seed.md`, land and the factory README each say what the pull does or relay its report.
   - `checks.md` holds `## The docs say the base is pulled`.
6. **Tests that changed shape.** The stand-ins for `fresh_branch()` in `test_land.py`, `test_train.py`, `test_train_lifecycle.py` and `test_factory_gate.py` now return four values.

## Each requirement broken, and the test that went red

Each break was made with Edit and put back with Edit. The test went green again each time, and a search of the diff finds nothing of the breaks left.

- **R1:** I turned off `new`'s pull call. `test_new_branches_from_the_base_the_remote_moved` failed on the worktree's sha.
- **R2:** I moved `base`'s `behind_trunk()` above the pull. `test_base_pulls_before_it_brings_the_branch_up` failed: the branch stayed `current`, not `fast-forwarded`.
- **R3:** I moved `resolve`'s pull above the `--continue`/`--abort` branches. `test_resolve_pulls_at_its_start_alone` failed: `--abort` fetched.
- **R4:** I dropped `command` from the report. `test_base_reports_the_pull` failed on the key set in 3 of its 4 states.
- **R5:** I turned off the branch and tracked-change guards. The `another branch` and `uncommitted` cases failed. I also added an assertion that the main checkout's own HEAD stays put, because the broken guard merged the remote into `elsewhere`; that assertion went red too.
- **R6:** I turned off the `ahead` branch, and `test_an_ahead_base_is_left_and_counted` failed. I turned off the equal-tip return, and `test_a_current_base_says_nothing_from_new` failed on an `ahead … 0 commit(s)` line.
- **R7:** I dropped the remote check. `test_no_remote_leaves_base_and_new_as_they_were` failed on a `left` line.
- **R8:** I let `new` pull without `--worktree`. `test_new_pulls_only_the_base_it_branches_from` failed.
- **R9:** I dropped the timeout. `test_a_fetch_past_its_time_is_left_with_a_note` failed: "the fetch outlived its bound", about 20 s.
- **R10:** I fetched under the lock. `test_the_pull_fetches_outside_the_main_lock` failed with `[True]`.
- **R11:** I removed `--ff-only` from `_ff_base()`. `test_pull_base_never_forces` failed.
- **R12:** I dropped `plugins/factory/` from the guard, and `test_the_own_repo_leaves_new_code_for_the_person` failed. I made the guard hold always, and `test_the_own_repo_pulls_what_runs_nothing` failed.
- **R13:** I ran `land_deploy` after the move. `test_a_pull_runs_no_deploy` failed on the marker file.
- **R14:** I changed `ahead` to `opened`. `test_new_prints_the_pull_in_one_line[ahead]` failed.
- **R15:** I dropped `fresh`'s pull, nulled `open-seed`'s, and changed the factory's regex copy. `test_fresh_reports_the_base_it_pulled`, `test_open_seed_reports_the_pull_new_made` and `test_the_pull_line_is_read_as_new_writes_it` failed, and so did `test_new_prints_the_pull_in_one_line[left]`. I then rewrote the first two so they fail on an assertion rather than a `TypeError`.
- **R16:** I added a `fetch` to `train.py`. `test_the_factory_makes_no_network_git_call` failed.
- **R17:** I dropped the tip re-read. `test_a_bring_up_that_pulled_begins_on_the_pulled_tip` failed on the sha.
- **R18:** This one was seen red before the conftest change: git said "could not read Username", not "not allowed".
- **R19:** I called `_ff_base` from `sdlc.py`. `test_the_line_between_script_and_module_holds[closing]` failed.
- **R20:** Proved by the `checks.md` check, which exits 0 when run by hand.

## Decisions and steps for the person

- DECISION: [default: policy] Raise two skill budgets for the pull's every-run text? Going ahead with the raise unless told otherwise.
  - OPTION: raise them — ship's SKILL.md from 488 to 491 lines, build's from 31,800 to 31,900 bytes, each with its reason noted in `tests/test_skills.py` as 210, 245, 254, 629 and 651 did; costs about 100 bytes and 3 lines read on every run
  - OPTION: trim other prose in those skills to fit — no growth; edits text this change doesn't own
  - WHY: R20 and the spec's Design need Step 0 and `fresh`'s paragraph to say it, and build had only 26 bytes of headroom.
- PERSON: run the spec's Verification against a real remote: a stale clone's `new` pulls, an unreachable `release.remote` gives `left` within 30 s, and in this repo read in place a pushed `scripts/` edit leaves `main` with the hand command. The maintainer.
- UNTESTABLE: none

`plan.md` was an unfilled scaffold; I filled it with the files to change, the work order and the tests by requirement. Nothing is left in `notes.md`. I wrote no `- SKIP REVIEW:` line, because the diff touches `scripts/closing.py`, a sensitive path, so the whole panel runs.

## Evidence

- `uv run --group dev pytest -q tests/test_base_pull.py` first ran with 25 failed and 1 passed, before any code. It ran 30 passed with the factory's four tests once both halves were built.
- The change's tests together (`tests/test_base_pull.py`, `tests/test_resolve.py`, `tests/test_modules.py`, `tests/test_adoption.py` and the factory tests by name): 273 passed.
- `uv run --group dev pytest -q --static`: 8 passed, after the budget raise.
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: 534 files already formatted.
- The `checks.md` block, run with `sh -e`: exit 0.
- `factory.py check 681`: passed at 2026-12-30T00:23:54Z, and again on the final code at 00:39:04Z, where a rerun says "this code already passed an earlier check … nothing ran". It warns that the gate mirror's Actions budget runs out on 2026-12-31.
- Docs search: `git grep` for the "ten" writes count found only AGENTS.md. Searches for the JSON keys `brought_up`, `to_resolve`, `setup_ok` and `resolvable`, for `fresh`'s fields, and for `CREATED_RE` found the land skill, `build/seed.md`, the build skill and the factory README, all now brought in line.
- `git status` shows only uncommitted edits, with `HEAD` unchanged.
