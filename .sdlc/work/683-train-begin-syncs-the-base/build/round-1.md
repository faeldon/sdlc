I've built all 13 requirements of change 683. Every test I added or edited passes, the two acceptance checks pass, and the full gate passed through the `check` command. Nothing is committed.

## Slices built

1. **`sdlc.py pull-base`** (R1, R2). A new command next to `base` in `HELP_ORDER`. It asks `trunk_refusal()` first, calls `closing.pull_base()` on the main checkout, and prints `{pull, line}`. It exits 0 whatever the pull did, and 1 (with `why`) only when there is no base branch. It is in none of `READ_ONLY`, `ALLOW_RULES` or `OWN_SCRIPT_CMDS`.
2. **pr-check's `base branch` line** (R9). When the local base is only behind, the line carries `"behind": true` and its `do` names `sdlc.py pull-base`, then `git pull --ff-only`. No other line gets the key.
3. **`landing.pr_refusals(root, *, behind_ok=False, pull=None)`** (R7, R10), built on a new `_pr_reading()`:
   - **land-check** (`behind_ok`): a base line marked `behind` is let through. land-check's `shown` (what the landing question's preview shows) opens with pr-check's own `do` plus "train --begin pulls it first, before any change moves."
   - **Begin** (`pull`): when the pull left the base or found it ahead, begin's `base branch` refusal ends with `; pull-base: <the pull's line>`.
4. **The train's begin** (R3–R8). `_train_begin()` now runs in this order:
   - the `by_refusal` check, the under-way check (still read from `TRAIN_LIFECYCLE["begins"]`) and the `--by` check;
   - `_begin_pull()`, only under `land = "pr"`;
   - a strict `pr_refusals(main, pull=…)`;
   - the existing work, with the tip read after the pull.

   Begin's own entry (`change: null`) leads `pull` when the base was pulled or the pull says why not. Each bring-up's entry follows. If `pull-base` can't run, or prints no report, the entry is `left` with the reason and pr-check decides. A refusal's JSON carries `pull` too. That includes the case where every change was left out, which I added beyond the spec.
5. **Survey nit** (R13). A positional `path` (`nargs="*"`) is joined after `--paths`, and the skill's `argument-hint` shows `[<path>…]`.
6. **Docs** (R12). Updated `docs/REFERENCE.md` (*Starting from the remote's base*, *A factory landing*, and survey's `--paths`), `plugins/factory/README.md` (two places), the `AGENTS.md` sentence on the pull, the land `SKILL.md` `pull` paragraph, and `pr.md`'s *Before the question*. I also updated the docstrings of `_base_line()`, landing.py's module, `cmd_land_check()` and `cmd_train()`.

## Tests added
- **`tests/test_base_pull.py`**:
  - `test_pull_base_reports_the_pull_and_exits_0[behind|current|ahead|diverged|dirty main]`
  - `test_pull_base_with_no_remote_prints_null`
  - `test_pull_base_from_a_worktree_pulls_the_main_checkout`
  - `test_pull_base_refuses_only_a_missing_base`
  - `test_pull_base_is_pull_base_s_report_and_writes`
- **`tests/test_pull_request.py`**: `test_only_a_base_that_is_behind_is_marked_behind[behind|ahead|no branch there|unreadable|met]`
- **`tests/test_land_pr.py`**:
  - `test_a_base_only_behind_is_pulled_and_the_train_begins`
  - `test_a_current_base_adds_no_pull_entry`
  - `test_begin_pulls_nothing_while_a_train_is_live_or_by_is_refused[person|None]`
  - `test_a_local_begin_runs_no_pull`
  - `test_a_base_the_pull_leaves_is_refused_with_its_why[diverged|dirty main]`
  - `test_a_pull_that_cant_run_refuses_nothing_alone[current|behind]`
  - `test_land_check_lets_a_base_only_behind_through`
  - The `_behind_theirs` case is gone from `test_an_unmet_prerequisite_refuses_before_the_question`; its other three cases stay.
- **`tests/test_autopilot.py`**: `test_an_autopilot_landing_pulls_a_base_only_behind`. It borrows `test_land_pr`'s repo and fake-`gh` helpers by import, a pattern other test files already use. The real `land-check` and `train --begin --by autopilot` run, and only `train --run` is stood in for.
- **`tests/test_retro.py`**: `test_survey_takes_bare_paths_as_paths`
- **`tests/test_train_lifecycle.py`**: the `pr_refusals` stand-in now takes the new keywords (`lambda root, **_: []`).

## Proof each test can fail (each break undone with Edit, the test green again)
- **R1:** called `pull_base(root, …)` instead of the main checkout. The worktree test went red (`'left' == 'pulled'`), and every state case failed on the report's keys.
- **R2:** added a key to the printed report. `test_pull_base_is_pull_base_s_report_and_writes` failed on `out["pull"] == said`.
- **R3:** set `pull = None` in begin. `test_a_base_only_behind_is_pulled_and_the_train_begins` failed on `1 == 0` (refused for being behind).
- **R4:** ran `_begin_pull()` before the under-way check. Both cases of `test_begin_pulls_nothing_…` failed: the local tip had moved.
- **R5:** pulled whatever the landing mode. `test_a_local_begin_runs_no_pull` failed on `[['pull-base']]`.
- **R6:** kept a `current` entry. `test_a_current_base_adds_no_pull_entry` went red.
- **R7:** dropped the pull's line from the refusal. Both cases failed on `'have diverged' in …` and `'uncommitted changes' in …`.
- **R8:** made a `pull-base` that can't be read into a refusal. `[current]` failed on `1 == 0`.
- **R9:** marked the ahead line `behind` too. `[ahead]` failed on `('behind' in …) is False`.
- **R10:** first left the new line out of `shown`, then made land-check strict. `test_land_check_lets_a_base_only_behind_through` failed both times: `0 == 1` on the begin, then `1 == 0` on the refusal.
- **R11:** set `pull = None` in begin. The autopilot test failed: the batch was held for `train --begin: pr-check: base branch is unmet…`.
- **R12:** proved by `checks.md`, section *The docs name the train's pull*.
- **R13:** dropped the bare paths from the join. The test failed on `(…, None) == (…, ['tests/test_train.py'])`. The hint is proved by `checks.md`, section *Survey's hint shows a bare path*.

## Notes
- `plan.md` is the unfilled scaffold. I didn't use a plan.
- Nothing is left in `notes.md`, and there is no `decisions.md`, so there are no `BUILT` lines.
- In the case R8 covers, `_begin_pull()` writes its own `line` (`  left     the base: <why>`), since core printed none.
- The land-check preview line repeats pr-check's `do`, so it also names the hand command.
- No `SKIP REVIEW` line: the diff touches `closing.py` and `train.py`, which are sensitive paths.

- PERSON: R10, R12: on a host whose base branch has `land = "pr"` and a teammate's commit on the remote's base, run `/sdlc-factory:land` with this plugin build. The preview should say the base is behind and that begin pulls it; after the yes, begin should report `pulled …` and the train begin. With the main checkout dirty instead, begin should refuse on `base branch` with the pull's `left` line. The maintainer.

## Evidence

- `uv run --group dev pytest -q tests/test_base_pull.py -k pull_base`: 9 failed before the command existed (argparse: invalid choice `pull-base`), then 9 passed.
- `pytest tests/test_pull_request.py -k "only_a_base_that_is_behind or names_each_prerequisite_unmet or base_branch_the_remote_lacks"`: `[behind]` failed first, then 18 passed.
- `pytest tests/test_land_pr.py -k …`: 6 failed before the factory code, then 17 passed.
- `pytest tests/test_train_lifecycle.py tests/test_land_pr.py tests/test_base_pull.py -n 8`: 116 passed.
- `pytest tests/test_autopilot.py -k pulls_a_base_only_behind`: 1 passed (and failed when begin's pull was removed).
- `pytest tests/test_retro.py -k "bare_paths or survey"`: 13 passed.
- `pytest -n 8 tests/test_base_pull.py tests/test_land_pr.py tests/test_pull_request.py tests/test_autopilot.py tests/test_train_lifecycle.py tests/test_retro.py tests/test_skills.py tests/test_registry.py tests/test_modules.py tests/test_feature_map.py tests/test_windows.py`: 2728 passed and 1 skipped. One failure: an AGENTS.md line over 100 columns, which I rewrapped; `tests/test_feature_map.py` then gave 15 passed.
- `uv run --group dev ruff check scripts plugins tests`: clean. `ruff format --check`: 309 files already formatted.
- `uv run --quiet --script scripts/sdlc.py accept 683`: both checks passed, no warnings. `sdlc.py checks 683`: no problems or warnings.
- Docs sweep: `git grep -n "git pull --ff-only"` and `git grep` for lists of `base`/`resolve` across `docs/`, `README.md`, the factory README, `AGENTS.md` and the scripts. The only command list found is `OWN_SCRIPT_CMDS` in CONTRIBUTING.md, which `pull-base` stays out of. The other `git pull --ff-only` mentions describe a move while a train is live, or a release, and still hold.
- `factory.py check 683`: the full gate passed, ending with plugin validation passed. A second run printed "this code already passed an earlier check (2026-12-30T02:02:58Z) … nothing ran", exit 0. It warned that the gate mirror's Actions budget runs out around 2026-12-31.
