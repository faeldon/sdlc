---
id: 436
slug: setup-commits-what-it-wrote
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 436 — Setup commits what it wrote behind its one yes · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: factor `setup_owned(root)` out of `setup_uncommitted()` (same result for
  `readiness`); add `setup_writable(home, cfg)` (beyond the Design's set, it also takes each
  `HOST_DOCS` path the config names, the docs `record` names once it runs: Step 4's `--check`
  runs before `record`, so a doc this run creates is in no manifest yet and would be refused),
  `_setup_path_refusal()`, `_setup_commit()` (the write, under the lock), `cmd_setup_commit()` with its `@command`
  adapter beside `cmd_record()`, and `setup-commit` in `HELP_ORDER` after `record`. Reuses
  `main_root()`, `load_config()`, `trunk_refusal()`, `_git()`, `_status_entries()`,
  `closing._main_lock()`, `git_env()`, `plugin_version()`, `work_rel()`, `ISSUE_FORMS`,
  `FACTORY_CONFIG`, `MANIFEST`, `SETUP_SUBJECTS` (its comment reworded). Never in `READ_ONLY`.
- `skills/setup/SKILL.md`: opening, description, Step 4 (`--check`, the new question, `dirty` in
  the preview), Step 5 (`setup-commit` after `record`), Step 6 (subject and sha; the hand lines
  only for a refusal or an earlier run's `uncommitted`), *Out of scope*, `allowed-tools` rule.
- `tests/test_setup_lifecycle.py`: the R1–R6 tests (R1 `portable`).
- `tests/test_skills.py`: the question pin moves to the new literal;
  `test_setup_commits_behind_its_one_wait` (R8); `test_setup_commit_is_never_allowed_unasked` (R7).
- `tests/test_adoption.py`: `test_a_host_hears_what_an_update_changed_and_can_take_setup_out`
  commits through `setup-commit` and asserts a clean checkout (R9).
- `evals/setup/graders/never-setup-commits.md` (new): the set-up repo's case runs no `setup-commit`;
  `tests/test_evals.py` pins it beside the other `never-` graders.
- `AGENTS.md`: the *Setup* paragraph of the map gains `setup-commit`'s rules (round 1).
- `README.md` (setup section and the update section), `docs/REFERENCE.md` (*Taking a release*
  step 5, and a paragraph of its own for `setup-commit` after the `.sdlc/setup.json` one), `docs/PROCESS.md` (setup node's `calls:`),
  `docs/FEATURES.md` (`/sdlc:setup` line): R10.
- `.sdlc/work/436-setup-commits-what-it-wrote/checks.md` (new): R10's acceptance check.

## Work order

1. **The command, first setup.** Red: `test_setup_commit_commits_only_its_paths` (R1),
   `test_setup_commit_carries_no_attribution` (R3). Green: `setup_owned`, `setup_writable`,
   `cmd_setup_commit` commit mode, subject for a first setup.
2. **Refresh subject and unchanged paths.** Red: `test_setup_commit_subject_first_and_refresh`
   (R2). Green: the `HEAD:.sdlc/config.toml` read and `unchanged`.
3. **Refusals.** Red: `test_setup_commit_refuses` over (a)–(f) (R4). Green: the ordered checks,
   all before staging.
4. **A failed commit.** Red: `test_setup_commit_failed_commit_leaves_the_index` (R5). Green: the
   unstage on a failed `git commit`.
5. **`--check`.** Red: `test_setup_commit_check_writes_nothing` (R6). Green: the read-only mode
   with `dirty` diffs.
6. **The skill.** Red: the new question pin, `test_setup_commits_behind_its_one_wait`,
   `test_setup_commit_is_never_allowed_unasked` (R7, R8). Green: `SKILL.md`; the rule-coverage
   tests then hold.
7. **Adoption.** Red-then-green on R9 in `tests/test_adoption.py`.
8. **Docs and the case.** `checks.md` first (red), then the README, REFERENCE, PROCESS, FEATURES
   edits and the new grader (R10).

## Tests

- R1: `tests/test_setup_lifecycle.py::test_setup_commit_commits_only_its_paths` (portable).
- R2: `test_setup_commit_subject_first_and_refresh`.
- R3: `test_setup_commit_carries_no_attribution`.
- R4: `test_setup_commit_refuses[a…f]`.
- R5: `test_setup_commit_failed_commit_leaves_the_index`.
- R6: `test_setup_commit_check_writes_nothing`.
- R7: `tests/test_skills.py::test_setup_commit_is_never_allowed_unasked`, with
  `tests/test_readiness.py::test_the_allowlist_covers_only_subcommands_that_read` unchanged.
- R8: `tests/test_skills.py::test_setup_commits_behind_its_one_wait`, the updated
  `test_setup_s_wait_stays_in_its_skill_and_asks_as_before`,
  `test_setup_refuses_a_stale_session_and_names_the_commit`, `test_setup_subjects_are_the_skills_own`,
  and the rule-coverage tests.
- R9: `tests/test_adoption.py::test_a_host_hears_what_an_update_changed_and_can_take_setup_out`.
- R10: `checks.md` `## Setup's docs say it commits its own paths`.
- Manual (Verification): a scratch repo through `claude --plugin-dir`, and the paid setup case.

## Rollback

`git revert` undoes the whole change. Nothing is written outside the repo by the change itself.
Hosts that ran setup under it keep the commits it made, which are ordinary commits with the same
subjects they would have typed: nothing to undo.
