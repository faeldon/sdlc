All 12 requirements are built and tested, and nothing is committed: everything is left for `/sdlc:ship`. One full-suite run through the gate slot came back with a single failure (the new prompt part had no recorded prompt copy). I fixed that and reran the affected test files green, but didn't run the whole suite again; the script's gate will. For the evidence, I reran the first test command on its own, unpiped. Before, it was chained after the `notes.md` write.

## Slices built
1. **Backticked reasons (R9–R11).** A new `unwrapped()` helper in `factory.py` strips one pair of backticks, whether they wrap the whole line or only what follows its bullet. Its pattern is `WRAPPED_RE`. It runs before `REASON_RE` in `escalation_reasons()` and before `ESCALATED_RE` in `approver_weighing()`. The regexes and their capture groups are unchanged, and a quoted example in prose is still not a reason. `factory_records.py` has a copy, pinned by the existing pin tests.
2. **The backstop (R12).** `run_state.unreasoned()` adds a `NO_REASON` problem when a decision says ESCALATE but gives no reason the script can read. The approver can mend it once a round; after that the way is `rerun`, never `done`. `mend.md` has a new `reason` part telling the approver what shape to reply in, and the prompt tests have a matching golden case (`tests/prompts/mend-reason.txt`).
3. **Ship by hand (R1–R4).**
   - A new `_own_untracked()` splits untracked files into the change's own (its folder and `.sdlc/last-id`) and everything else.
   - `ship` has a new repeatable `--add`. It refuses, before writing anything, an untracked file outside the change that neither `--add` nor `--leave` names, and an `--add` that names the wrong kind of path.
   - `_stage_change()` stages only tracked edits, the change's own files and the `--add` paths, always named after `--`.
4. **Preflight and the skill (R5, R6).** `preflight` has a new `untracked` part. `skills/ship/SKILL.md` Step 0 now asks about each path in it, Step 6 passes `--add`/`--leave`, and the skill is still within its 483-line budget. `behaviour.md` and `docs/REFERENCE.md` are updated to match.
5. **The landing (R7, R8).** A new `_ship_args()` is used at both ship calls in `landing.py`. An untracked file named in the newest build round's snapshot gets `--add`; any other untracked file gets `--leave` and is listed in `out["left"]`. With such files and no snapshot, the landing refuses before it writes anything. `landing.STATE_FILES` is pinned to core's. The land skill's text is updated.

## Tests added and what they prove
- **R1–R4:** `test_ship_stages_an_untracked_file_only_when_added`, `test_ship_refuses_an_untracked_file_nothing_claims_before_any_write`, `test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses` (5 cases), `test_ship_adds_named_paths_only`.
- **R5:** `test_preflight_lists_untracked_paths_outside_the_change`.
- **R6:** `test_ship_skill_names_untracked_and_add`.
- **R7, R8:** `test_land_commits_the_builds_new_file_and_leaves_a_stray` (with the rerun-after-failed-commit case) and `test_land_without_a_snapshot_refuses_an_untracked_path`.
- **R9, R10:** `test_a_backticked_look_line_is_a_reason` and `test_a_backticked_escalated_default_is_weighed`, each with both wrapped forms.
- **R11:** both wrapped forms, a quoted line and the `WRAPPED_RE` pattern pin added to `test_sdlcs_reasons_and_newest_round_are_the_factorys`; `WRAPPED_RE` and `unwrapped` added to `RECORD_NAMES`.
- **R12:** `test_an_escalate_with_no_reason_it_reads_is_a_stop` and `test_an_escalate_with_one_look_reason_is_done` (look, backticked look, and a Reconsider section alone).

**Seen failing first:**
- R9, R10 and R12 failed as the bugs describe: the reason list was empty, and `verdicts` said `done` with no `way`.
- R7 and R8 failed because ship refused the unnamed files.
- R1–R4 first failed only because `cmd_ship` had no `add` argument yet. So I never saw the stray `tool.lock` actually get staged under the old code.

**Existing fixtures updated:** several shipped a newly created file without naming it. They now pass `--add` (adoption, archive, register_lands, train), or `git add` the file first (findings). The land tests that write build files after the snapshot now take it again with `_resnap()`, as a real build round does.

## Named runs
- 1557 passed: sdlc, preflight, skills, factory_decisions, factory_loop, modules, prompts, metrics and land test files.
- 457 passed, 1 skipped: archive, adoption, findings, register_lands and train test files.
- `ruff check` and `ruff format --check`: clean.

## plan.md
It was written first. I then added the docs, golden-case and fixture edits, and a note on the landing's rerun behaviour.

## notes.md
- [ ] Snapshot paths come from `ls-files` without `-z`, so a file with an odd character in its name would be quoted there and never match. The landing would leave such a file out and name it in `left`; it would never be committed unseen.

Since the diff touches `skills/ship/`, the skill's cases are due. They're a paid run, so they're yours, per the spec's Verification.

- DECISION: [default] On a rerun after a failed commit, the landing passes the same `--leave` flags but no `--add` for the build's new file. The first run already staged it, so ship now stages it as a tracked edit. The spec's "passes different flags" is read as "different `--leave`, or a different commit". Going ahead unless told otherwise.
  - OPTION: same `--leave`, same commit — follows what git shows; ship's R3 would refuse `--add` on a path that is already staged anyway
  - OPTION: identical flags on both runs — the landing would have to remember the first run's `--add` list, and ship would have to accept an already-staged path in `--add`
  - WHY: the rerun's commit is byte for byte what the first run would have made, which is what R8 protects

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_sdlc.py tests/test_preflight.py tests/test_skills.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_modules.py tests/test_prompts.py tests/test_metrics.py tests/test_land.py
$ uv run --group dev pytest -q -n 8 tests/test_archive.py tests/test_adoption.py tests/test_findings.py tests/test_register_lands.py tests/test_train.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
