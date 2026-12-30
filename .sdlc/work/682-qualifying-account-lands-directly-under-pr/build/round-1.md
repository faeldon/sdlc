Gate is green. Its result was taken from `factory.py check 682`, which says the code had already passed at 2026-12-30T01:51:18Z.

# Build report: 682, round 1

## What was built

**1. Who may land directly: `[git] direct` (R1–R3, R7).**
- `sdlc.py` adds `ROLES` and `DIRECT_FLOORS` (`write`, `maintain`, `admin`).
- `[git] direct` takes one of those three values. Any other value warns and leaves it unset. `config` hides it while it is unset.
- `_through_pr` now reads `refs/heads/<base>`, so a tag with the base branch's name never decides how a change lands.
- The factory's `CLOSE_KEYS` gains `("git", "direct")`.

**2. Reading the role (R4).**
- The GitHub tracker gains `permission(timeout)`, which reads `gh repo view --json viewerPermission`.
- Any answer that isn't one of the five known roles counts as none, so an unknown custom role is never offered the direct landing.
- `fake_gh` answers that call, with its broken cases.

**3. The offer (R5, R6, R8).**
- `close --check` reports `direct: {floor, role, offered, why}`. When the landing is offered it also gives `approves` and `preview`.
- When the account's role is at or above the floor, the question ends `(yes / yes, land it directly / no)`.
- The run reads the role again rather than trusting the check's reading.

**4. The landing (R9–R15).** `--way direct` goes through `_land_direct`:
- It refuses, in this order: the key unset, the offer no longer holding, local base ahead, the change behind the remote, then the shared `_landing_refusals` (split out of `_proposal_refusals`).
- Under the lock it makes the `Close` with closing lines and `Sdlc-LandedVia: way=direct`, records `direct` in `PROPOSALS`, then pushes `<Close>:refs/heads/<base>` unforced through `_push_direct`.
- If the push is refused, it fetches again to see what the remote holds. If the `Close` is there it finishes; if it isn't, it forgets the record; if the remote can't be read, it keeps the record for a rerun.
- `_resume_direct` and `_finish_direct` take a stopped landing from where it stopped, and `_step_take_direct` moves nothing it can't take back.
- `PROPOSAL_LIFECYCLE` gains the state `direct`, and `proposal_state` returns it first.

**5. The rest (R16–R19).**
- `--way` is carried through both handoffs.
- `status` says "landing directly: /sdlc:close N finishes it", and a change in that state can't be dropped.
- The archive and retro treat a direct landing as landed. The tracker's closing text says the `Close` was pushed to the base branch already.
- `test_only_the_named_steps_push` now pins `_push_direct`: `_land_direct` is its only caller, and it pushes the unforced ref.

**6. Skills and docs (R20, R21).**
- `close/pull-request.md` Steps 0, 2, 3 and 4, plus one sentence in `close/SKILL.md` Step 2.
- `REFERENCE.md` gains a "Landing directly: `[git] direct`" passage. `PROCESS.md`'s lifecycle prose and diagram are updated.
- `FEATURES.md`, `CONTRIBUTING.md`, `AGENTS.md`, the factory README and the `land` skill are updated where they restate a list.
- `.sdlc/setup.json` was re-recorded.

## Tests added
- New `tests/test_direct_landing.py`, 30 tests, covering R2 and R4–R19.
- Added to existing files:
  - `test_config_resolution.py`: the config key's values and warnings.
  - `test_archive.py`: reading the role.
  - `test_pull_request.py`: a tag named like the base branch never decides the route.
  - `test_modules.py`: the close-keys pin is now 10 and includes `git.direct`.
  - `test_land.py`: a change that sets `git.direct` names it.
  - `test_skills.py`: the push callers, the Step 3 pin and a Step 2 phrase.
  - `test_checkout.py`: a "way direct" refusal row.
  - `test_proposal_lifecycle.py`: a `direct` cell in every reader.
  - `test_deploy_lifecycle.py`: the new functions that pass a deploy on.

## Proof each requirement's test can fail
For each one I broke the code, saw the named test fail on its assertion, restored it with Edit, and saw it pass again.

- **R1:** accepted any role in `ROLES` → `test_git_direct_takes_three_roles_and_warns_on_any_other` failed ('triage' == None).
- **R2:** read the floor from the change's own config → the key-from-base test's checkout case failed (`direct` missing from the output).
- **R3:** dropped `("git","direct")` from `CLOSE_KEYS` → `test_close_keys_are_config_keys` (9 == 10) and the land test failed.
- **R4:** let any non-empty role count → the permission test failed ('owner' == None).
- **R5:** lowered the rank comparison by one → the offered-by-rank test failed (TRIAGE and WRITE were offered).
- **R6:** made the question end `(yes / no)` → the third-answer test failed.
- **R7:** passed the bare `trunk` name to `_config_at` → the tag test failed (land None).
- **R8:** turned off the role check at run time → the role-again test failed (0 == 1).
- **R9:** turned off the check that refuses a change already proposed → `test_way_direct_refuses[proposed]` failed.
- **R10:** turned off the behind check → the behind test failed ("ship it again" missing).
- **R11:** made `closes = None` → the pushes-first test failed ("Closes #1" missing).
- **R12:** removed the forget step after a refused push → the refused-push test failed (the record was left behind).
- **R13:** made a failed push always forget → the reported-failed-that-landed test failed (1 == 0).
- **R14:** turned off `proposal_state`'s early `direct` return → the stop-between test failed (None == 'direct').
- **R15:** returned early from `_step_take_direct` → the moves-nothing test failed ('merge' not skipped).
- **R16:** dropped `--way` from `_same_run` → the handoffs test failed (missing `'--way'`).
- **R17:** turned off `proposal_said`'s `direct` branch → `test_status_says_a_direct_landing_waits_on_close` failed (it said "waiting on review").
- **R18:** wrote `way=pr commits=N` for a direct landing → the landed-to-release-and-retro test failed ({'way': 'pr', 'commits': 1} vs {'way': 'direct'}).
- **R19:** forced the push (`+<close>:refs/heads/<base>`) → `test_only_the_named_steps_push` failed on its body pin.
- **R20 and R21** are proved by `checks.md`: "The close skill offers the direct answer" and "The docs name the direct landing". `sdlc.py accept 682` passed both.

## Notes for review
- **`test_skills.py`'s Step 3 pin was extended** with the direct command. The spec said the WAIT tests "stay green"; they do, but one pin had to learn the new command.
- **Calls I made that the spec doesn't spell out:**
  - `_close_dropped` refuses a `direct` record.
  - The tracker's closing text has its own wording for a direct landing.
  - `config` hides `direct` while it is unset, as it does for other unset keys.
- **Two lifecycle readers the local runs missed.** The remote gate found the new functions missing from `test_deploy_lifecycle.py`'s list of functions that pass a deploy on, plus an unused `capsys` argument. Both are fixed, and the gate is green.
- **Two docstrings were reflowed** to fit 100 columns: `closing.py`'s module docstring and `AGENTS.md`'s push bullet. The wording is unchanged apart from the 682 additions.
- **The gate's mirror is nearly out of Actions budget.** Its warning says it runs out around 2026-12-31.
- `plan.md` is left as the scaffold, which is the builder's choice at this tier.

- PERSON: R4: on an organisation repo with a custom role, run one real `gh repo view --json viewerPermission` and confirm that the role reads as `ADMIN`/`MAINTAIN`/`WRITE`/`TRIAGE`/`READ`, or that it falls back to none, the maintainer
- PERSON: R11–R13: land one change directly against GitHub, once with no ruleset and once with a ruleset that refuses a direct push. The first should land and finish; the second should be refused with nothing left recorded. The maintainer
- UNTESTABLE: none

No `- SKIP REVIEW:` lines, because the diff touches `scripts/closing.py`, a sensitive path. No decisions were raised, and no ledger answers needed a `- BUILT:` line.

## Evidence

- **Doc-list searches:**
  - `git grep -n 'git.direct\|\[git\] direct' -- README.md docs plugins AGENTS.md skills`: AGENTS.md, CONTRIBUTING.md, PROCESS.md, REFERENCE.md, the factory README, `land/SKILL.md` and `close/pull-request.md` all name it.
  - `git grep -n -E 'way=(pr|local)'` over the docs, scripts and plugins: FEATURES.md, REFERENCE.md and `metrics.py` all name `way=direct` beside `way=pr`.
- `uv run --group dev pytest -q -n 1 tests/test_direct_landing.py tests/test_proposal_lifecycle.py tests/test_skills.py tests/test_config_resolution.py`: 854 passed.
- `uv run --group dev pytest -q -n 1 tests/test_pull_request.py tests/test_checkout.py tests/test_proposal_lifecycle.py tests/test_direct_landing.py tests/test_archive.py tests/test_config_resolution.py tests/test_pr_reading.py tests/test_board.py`: 1751 passed, 88 skipped.
- `uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_skills.py tests/test_direct_landing.py`: 971 passed.
- `uv run --group dev pytest -q -n 1 tests/test_deploy_lifecycle.py tests/test_suite_shape.py tests/test_direct_landing.py`: 51 passed.
- Every lifecycle file's `left_out` test: 7 passed.
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: 533 files already formatted.
- `sdlc.py accept 682`: both checks passed.
- `factory.py check 682`:
  - First run: red, `test_agents_md_fits_100_columns` failed on AGENTS.md line 405.
  - Second run: the remote gate went red on `test_no_test_takes_a_fixture_it_never_uses` and `test_no_reader_of_the_state_is_left_out`.
  - Third run: green, "✔ Validation passed".
  - The run after that: "already passed an earlier check… nothing ran".
