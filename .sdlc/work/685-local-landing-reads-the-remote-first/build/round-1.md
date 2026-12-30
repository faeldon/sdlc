Built: a local close or release now reads the remote's base before it writes anything. All 18 requirements are covered: R1–R16 by tests, R17–R18 by `checks.md`. The full gate (`factory.py check 685`) passed. After it I edited the code to run the last two break-and-restore checks, R4 and R12's diverged release (R12's pull-and-stop break was proved earlier); the restored tree has the same content the gate passed. The work is uncommitted.

# 685 — round 1 (build)

## Slices built

1. **`closing.landing_pull(main, cfg, check_only)`**, placed beside `pull_base()`.
   - It returns None when there is no remote.
   - It asks `ls-remote` first, with the `PULL_BASE_TIMEOUT` bound. A failed read is `unreadable`; a remote with no base branch is `absent`.
   - `current` and `ahead` are settled from that read, with no fetch.
   - `--check` stops there: the base is `behind`, with `commits` null when the remote's tip isn't held here, or it is `diverged`.
   - The run calls `pull_base()` and sorts its result into `pulled`, `current`/`ahead`, `diverged` or `left`.
   - It refuses nothing itself. The callers decide.
2. **Close**: `_landing_refusals(c)` is called from `_close_refusals()` only for a shipped change that isn't merged yet and has no refusal so far. A rerun, a drop and a pull-request landing never reach it.
   - It puts `pull` in the report.
   - It refuses `diverged`, `left` (with the hand command) and `unreadable` when `git.push` names close.
   - Under `--check` it also refuses `behind` when the branch doesn't hold the remote's tip, pointing to `/sdlc:ship`.
   - The existing checks then read the base as the pull left it, so a base the pull moved gives today's "has moved past" refusal (R3).
3. **Release**: in `cmd_release()`, on the local path only (`land` is local and no release is waiting on a pull request), after the existing refusals.
   - `_release_pull_refusals()` refuses `diverged`, `left` and `unreadable` when `git.push` names release.
   - It also refuses `pulled` in the run, which stops it before any file is edited.
   - Under `--check`, `behind` is shown, not refused.
4. **Pins changed on purpose (R15)**:
   - `test_a_local_close_stays_local` and `test_a_local_release_is_as_it_was` now also watch `closing._ask_remote`, because the bounded read goes through `Popen`, which their old spy can't see. They allow reads of the base branch alone and still refuse `merge-tree` and `commit-tree`.
   - `test_a_refused_push_never_fails_the_close` now gets its refused push from a `pre-receive` hook on the bare remote.
5. **Skills, docs and supporting tests**:
   - close's Step 1 shows `pull`, and its question gets the "bring `<git.base>` up" clause.
   - release's Step 1 shows `pull`, and it has a new `> ` pull-and-stop question.
   - REFERENCE.md's *Starting from the remote's base* has a new paragraph, and AGENTS.md's *Writes before a WAIT* and *Closing* paragraphs are updated.
   - The docstrings of `cmd_close()`, `cmd_release()` and `pull_base()` are updated.
   - `landing_pull` is added to `test_modules.py`'s list of closing.py's named entries.
   - `tests/fixtures/close-output.json` is regenerated from the current close. The only difference is the new `pull` block: `unreadable` for the GitHub-URL scenarios with push off, `current` for `pushed`. The dropped run and the rerun's second run are unchanged.

## Tests added

All in `tests/test_base_pull.py` unless named:
- R1 `test_a_landing_with_no_remote_reads_nothing`
- R2 `test_a_landing_reports_the_pull_in_one_shape` (16 cases)
- R3 `test_a_close_behind_the_remote_pulls_then_refuses_as_behind`
- R4 `test_a_close_on_a_branch_holding_the_remote_tip_lands`
- R5 `test_a_close_on_a_diverged_base_is_refused_before_its_merge`
- R6 `test_a_close_on_a_base_ahead_of_the_remote_lands`
- R7 `test_a_base_the_pull_left_behind_refuses_the_close` (a file in the way; running code)
- R8 `test_an_unreadable_remote_refuses_only_a_landing_that_pushes` (4 cases)
- R9 `test_a_remote_without_the_base_branch_lands_as_today`
- R10 `test_a_check_reads_the_remote_and_writes_nothing` (16 cases)
- R11 `test_a_rerun_or_a_drop_never_reads_the_remote`
- R12 `test_a_release_behind_the_remote_pulls_and_releases_nothing` and `test_a_release_on_a_diverged_base_is_refused`
- R13 `test_a_landing_reads_the_remote_outside_the_main_lock`
- R14 `tests/test_modules.py::test_the_landing_pull_never_forces`
- R16 `tests/test_land.py::test_a_train_follows_a_move_its_close_pulled_in`

## Prove it can fail

Each break was made with Edit, its test run by name and seen red on its assertion, then the code restored and the test rerun green.

- R1: I removed `landing_pull`'s check that the remote exists. `test_a_landing_with_no_remote_reads_nothing` went red on `'pull' not in out`.
- R2: I gave `ahead` a `why`. `…one_shape[check-ahead]` went red on its `why is None` assertion.
- R3 and R16: I turned off the `_landing_refusals` call in `_close_refusals`. The R3 test went red on its assertions, and `test_a_train_follows_a_move_its_close_pulled_in` went red with `(0, None, None) != (0, 'moved', 1)`.
- R4: I reported a pull that moved the base as `left`. `test_a_close_on_a_branch_holding_the_remote_tip_lands` went red with `1 == 0`.
- R5 and R7: I had `diverged` and `left` refuse nothing. The R5 test and both R7 cases went red with `0 == 1`.
- R6: I turned off the `ahead` branch, so the state read `diverged`. `test_a_close_on_a_base_ahead_of_the_remote_lands` went red with `1 == 0`.
- R8: I flipped the `git.push` condition in close and in release. All four R8 cases went red.
- R9: I reported `absent` as `unreadable`. `test_a_remote_without_the_base_branch_lands_as_today` went red with `1 == 0`.
- R10, part 1: I removed `--check`'s early return, so it fetched. The eight fetching cases of `test_a_check_reads_the_remote_and_writes_nothing` went red.
- R10, part 2: I turned off close `--check`'s `behind` refusal. Its three close `behind` cases went red.
- R11: I removed the shipped-and-not-merged guard. Both `test_a_rerun_or_a_drop_never_reads_the_remote` cases went red on `'pull' not in out`.
- R12, pull-and-stop: I turned off release's `pulled` refusal. `…pulls_and_releases_nothing` went red with `0 == 1`.
- R12, diverged: I turned off release's `diverged` refusal. `test_a_release_on_a_diverged_base_is_refused` went red with `0 == 1`.
- R13: I wrapped close's reading in `_main_lock`. `…outside_the_main_lock` went red, its spy showing `True` (locked) on `ls-remote` and `fetch`.
- R14: I added an unreachable `_git(main, "reset", …)` call in `landing_pull`. `test_the_landing_pull_never_forces` went red.
- R15: I had `ls-remote` ask for `HEAD` rather than `refs/heads/<base>`. Both cases of each pr pin went red in `_only_the_base_read`. The test_push pin's point (a refused push never fails a close) is existing behaviour, now refused by the hook.
- R17 and R18: proved by the `checks.md` sections `close-skill-shows-the-pull`, `release-skill-shows-the-pull` and `docs-name-the-landing-pull`. All three pass under `sdlc.py accept 685`, with no problems and no warnings.

## Plan and notes

- `plan.md` is still the scaffold `new` left. I didn't use a plan.
- No `notes.md`.

## Decisions

- DECISION: [default: spec] After a run's pull moves the base, `pull.tip` is the commit the fetch brought in, not the one `ls-remote` named. Going ahead unless told otherwise.
  - OPTION: the fetched tip — matches what the base now sits on; differs from R2's wording only if the remote moved in the seconds between the two reads
  - OPTION: the `ls-remote` tip — literal to the spec; can name a commit the base isn't on
  - WHY: the report should name the commit the base was brought up to
- DECISION: [default: spec] When `ls-remote` read the tip but the fetch then failed, so the tip still isn't held here, the run reports `unreadable` under R8's rule, not `left`. Going ahead unless told otherwise.
  - OPTION: `unreadable` — refuses only a landing that pushes, as R8 says for a remote that can't be read
  - OPTION: `left` — always refuses, even offline with push off
  - WHY: a fetch that fails is the remote not being readable; R8 already settles that case
- DECISION: [default: spec] `commits` is null for `unreadable` and `absent`. For `diverged` it is the remote's own count, with both counts in `why` and the refusal. Going ahead unless told otherwise.
  - OPTION: as built — one number, matching `left` and `behind` (what the base lacks)
  - OPTION: a `{ours, theirs}` pair for diverged — both numbers machine-readable; a second shape in R2's one shape
  - WHY: R2 asks for one shape, and the refusal names both counts already

- UNTESTABLE: none
- PERSON: one real close in this repo after an empty commit is pushed to `origin/main` from another clone. `/sdlc:close --check` should show `pull.state: behind` with a refusal pointing to `/sdlc:ship`, and after ship the close should land and push with no `push_failed` (the spec's Verification; it reaches GitHub). The maintainer runs it.

No `SKIP REVIEW` line: the diff changes behaviour, and it touches `scripts/closing.py`, a sensitive path.

## Evidence

- `uv run --group dev pytest tests/test_base_pull.py …` (the 685 subset) before any code: 46 failed, 3 passed, the failures mostly `KeyError: 'pull'`.
- `uv run --group dev pytest -q tests/test_base_pull.py`: 75 passed, before and after the breaks.
- `uv run --group dev pytest -q tests/test_modules.py -k never_forces`: 2 passed.
- The two pr pins by name: 4 passed. `tests/test_push.py::test_a_refused_push_never_fails_the_close`: 1 passed.
- `tests/test_land.py -k "follows_a_move_its_close_pulled_in or racing_close"`: 3 passed.
- `tests/test_push.py`, `test_release.py`, `test_deploy.py`, `test_release_units.py`, `test_pull_request.py` and `test_release_pull_request.py`, single worker: 918 passed, 6 skipped.
- `tests/test_skills.py` and `tests/test_output_checks.py`: 792 passed.
- `sdlc.py accept 685`: passed, no problems, no warnings, after rewriting the phrase greps as whole-file `-qzE` with whitespace classes.
- `factory.py check 685`:
  - First run: red on `test_agents_md_fits_100_columns`. I rewrapped AGENTS.md line 138.
  - Second run: red on `test_the_line_between_script_and_module_holds[closing]` and `test_close_output_is_unchanged` (4 scenarios). I added `landing_pull` to closing's named entries and regenerated the fixture.
  - Third run: green, ending in `✔ Validation passed`.
- Each named test rerun after those fixes: 18 passed (module line), 5 passed (close output), 1 passed (columns).
- `ruff check` and `ruff format --check`: clean.
- `git grep` of README.md, docs/, AGENTS.md and the factory README for `pull_base`, `landing_pull` and "fetches nothing": only the AGENTS.md lines this change wrote.
- The gate also warned that the gate mirror's Actions budget runs out around 2026-12-31.
