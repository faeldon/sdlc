# 303: a held build starts on its own once what it waits on lands

All of R1–R13 is built and has a test. The work is uncommitted in the worktree, and `plan.md` and `notes.md` are written.

**Gate:** my one full run never ran. `factory.py check 303` waited for the single gate slot, which another build held, until the shell stopped it at its time limit. The script's own gate runs on this build before any reviewer, so it will be the first full run.

## Slices built

1. **The run digest and the question (R1, R2).** `run_digest()` hashes the run's fields plus the gate command and the sensitive-path list. The hold's answer now reads `yes, build once <n> land`, or `yes, draft the spec once <n> land` for a seed held with no spec. The plain hold, `hold until <n> land, then ask me`, comes last on `typed`. `hold` now carries `approves`, `run` and `plain`, and both `start` forms (change and seed) fill them.
2. **The approving record (R3, R4).** `hold --approves --run` writes `HELD:`, `SINCE:`, `APPROVES:` and `RUN:`, and the records ledger vouches for it before the file is written. It refuses, writing nothing, when the run changed since `start` showed it, when `--approves` or `--run` comes alone, or when the approval doesn't fit the stage. A record in the old two-line form gives `released: null` and today's question.
3. **The release rule (R5, R6).** `start` was split into `_start_out()`, which only reads, and `cmd_start()`, which also records the change's closes. New `release_state()` checks the record, `start` gives the result as `released`, and `hold --release` spends the yes once with a vouched `RELEASED:` line.
4. **The wait (R7).** `hold --wait` checks every 30 seconds and writes nothing. When it returns it prints `start`'s `released`.
5. **Autopilot (R12).** Every form of `hold` is refused under a live autopilot run.
6. **The landing (R8).** `land --close` reports the holds it released, and the train's exit JSON gathers them as `released`. `RUN_STEPS` is unchanged.
7. **Status and board (R9).** Core's records module copies `APPROVES_RE`, `RELEASED_RE` and `held_approves()`. `held_step()` names the approved run, and `status` and the board fill `held_approves`.
8. **Skills and docs (R10, R11, R13).** The build skill runs the approving hold, `hold --wait` in the background, and on `released.starts` runs `--release`, then `fresh`, then the run with no question. The land skill's Step 4 reports `released`. The factory README, REFERENCE.md and both docstrings say what the hold now approves.

## Tests added

| Req | What proves it |
|---|---|
| R1 | `test_a_held_question_approves_the_run` (replaces the old held-question test): all four forms, the typed-only form, `approves`, `run` and `plain`, and that the old "starts no agent" wording is gone. |
| R2 | `test_the_run_digest_names_every_field_the_question_names`, one case per field. `test_a_held_seed_opens_at_plan_with_no_spec_and_holds` gains the check that a seed's run digest is accepted by its opened change. |
| R3 | `test_an_approving_hold_records_its_run_and_is_vouched`, plus new `test_hold_refuses` cases: run changed, `--approves` alone, `--run` alone, an approval off its stage, `spec` off `plan`. |
| R4 | `test_a_hold_from_before_asks_again` |
| R5 | `test_a_released_hold_starts_only_when_nothing_changed`, 9 cases. |
| R6 | `test_a_release_is_spent_once` |
| R7 | `test_hold_wait_returns_when_the_last_wait_closes` |
| R8 | `test_a_close_reports_the_holds_it_released` (test_land.py) and `test_the_loop_reports_released_holds` (test_train.py). |
| R9 | New record texts in `test_the_held_record_is_one_name`, and `test_held_step_names_an_approved_run`. |
| R10, R11, R13 | `test_the_build_skill_starts_a_released_hold_without_asking`, `test_the_land_skill_reports_released_holds` and `test_the_docs_name_the_approving_hold`. |
| R12 | Four autopilot cases in `test_hold_refuses`, one per form of `hold`. |

Existing tests that pinned the old wording were updated: two of 302's overlap tests, 294's held-seed question test, and `test_status_records_only_gain_keys` for the new `held_approves` key.

**Which tests I saw fail first, and which I didn't:**
- **Failed for the expected reason before their code:** R1 and R2 (no `run_digest`), and R3, R4 and R8 (no approving form, no `released`).
- **Passed on first run, so I broke the code on purpose and watched them fail:** R5 and R6 (forcing `starts` true failed 8 of 10 cases), and R7 (a wait that returned early).
- **Never seen red:** R9, R10, R11 and R13, and the seed digest check. I wrote them before or alongside their code but first ran them after it.

**Runs:**
- **The affected files:** test_factory, test_factory_seed, test_modules, test_skills, test_feature_map, test_board, test_defaults, test_nothing_local and test_windows. 1411 passed, 29 skipped.
- **test_land, test_train and test_autopilot:** 461 passed, 1 failed. The failure was `test_the_train_driver_takes_every_step_a_reading_names`, which reads `landing.py`'s source while the run is going, and I edited that file mid-run. I didn't rerun the whole set; that test alone, run afterwards on the final file, passed, as did both R8 tests (3 passed). Those files' last full run is the gate's.
- **`ruff check` and `ruff format --check`:** both clean.

## What changed in plan.md

- `released_by()` moved to `landing.py`: the repo's module test requires a function only the landing calls to live there.
- `held_approves()` is also read by `_start_out()`, which keeps the original that core's copy is pinned to in `factory.py`.
- A new section lists the departures, each raised as a decision below.

## notes.md

- A change that edits its own `.sdlc/factory.toml` gets its digest from the base branch's file, not from the file its question was worded from.
- `released_by()` reads `start` for each approving hold on every close. That is cheap for a few holds.
- Naming the approving hold in AGENTS.md's factory paragraph is left open, as the spec leaves it.

## Decisions

- DECISION: [default] Read the run digest's `factory.toml` from the base branch rather than the checkout? Going ahead with the base branch unless told otherwise.
  - OPTION: base branch — a base-branch change of `rounds` or reviewers is caught before `fresh`, as R5's test needs; but a change that edits its own `factory.toml` is hashed from a file its question didn't show
  - OPTION: the checkout, through `load_config()` — matches the question word for word; but a base-branch change of `rounds` goes unseen until `fresh` has already run
  - WHY: R5 asks that a `rounds` change on the base branch stop the release, and only the base branch's file shows it in time
- DECISION: [default] Bound `hold --wait` at `HOLD_WAIT` (6600 s) and have the skill rerun it while the hold still waits? Going ahead with the bound unless told otherwise.
  - OPTION: a bound under two hours, rerun by the skill — fits the two hours a background command may run; costs one extra step every two hours
  - OPTION: no bound, as R7 words it — one command; the harness kills it at two hours with no reading printed
  - WHY: the background-command limit would otherwise end the wait with nothing printed
- DECISION: [default] Block a release on any new wait while `start` offers a hold, including a typed-only overlap that's not in the same code? Going ahead with blocking unless told otherwise.
  - OPTION: block on any hold `start` offers — R5's literal words; the person weighs every overlap that appeared after the yes; a mention-only overlap also stops the auto-start
  - OPTION: block only on waits whose `hold` is true — matches 302's rule that the train absorbs a small overlap; fewer stops
  - WHY: R5 says "start itself offers no new hold", and the yes didn't weigh the new change

- UNTESTABLE: none
- PERSON: The spec's Verification run, by the maintainer. It is a paid run. In a supervisor session, hold a small change with `yes, build once <n> land`, and check that `/sdlc:status` reads `waits on <n> to land, then builds on its approved run`. Land `<n>` with `/sdlc-factory:land`, check that Step 4 reports the release, and watch `hold --wait` exit and the builder start with no question. Repeat with `rounds` changed on the base branch between the hold and the landing, and check that it shows why and asks.

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py
$ uv run --group dev pytest -q tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names tests/test_train.py::test_the_loop_reports_released_holds tests/test_land.py::test_a_close_reports_the_holds_it_released
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .

I've fixed the round 1 gate failure, and the registry test that failed now passes. I haven't rerun the whole suite; the gate's next run will.

**What failed:** `tests/test_registry.py::test_each_command_sits_beside_its_handler[factory]`. The repo requires each command's CLI function, here `cli_hold`, to sit right after the function it calls, here `cmd_hold()`. My new `hold_release()`, `_pause()` and `hold_wait()` had ended up between the two.

**The fix:** I moved those three functions to just before `cmd_hold()`, so `cli_hold` follows it directly. Only their position in `factory.py` changed; the code is the same. `plan.md` and `notes.md` are unchanged.

**What I ran:**
- `tests/test_registry.py`: 16 passed.
- `tests/test_factory.py` and `tests/test_modules.py`, which cover the hold code and the module rules: 167 passed.
- `ruff check` and `ruff format --check` on `factory.py`: clean.

No new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_registry.py
$ uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_modules.py
