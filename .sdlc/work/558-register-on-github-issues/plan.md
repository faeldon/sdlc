---
id: 558
slug: register-on-github-issues
kind: plan
created: 2026-12-24
updated: 2026-12-25
---

# 558 — A register on GitHub issues, for repos on the GitHub tracker · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/register_github.py` (new): the second backend. `read`, `plan`, `write`, `files`, and
  the backend's own helpers: `fresh()` (a read of GitHub that raises), the cache
  (`REGISTER_CACHE`, `REGISTER_EVERY`), the send record (`REGISTER_SENDS`), the markers, the
  rendering of bodies and comments, `view()` (R4's filter), `ids_used()` (R9), `holder_of()`
  (R15's `#M`), `post_notes()` (R14), `adopt()`/`give_back()` (R12, R13).
- `scripts/register_file.py`: `plan()` split into `plan()` and `plan_text(home, was, edits,
  landing)`, the text algorithm the issues backend runs on its rendered text. No behaviour change.
- `scripts/sdlc.py`:
  - `CONFIG_KEYS["register"] = {"backend": "file"}`, `REGISTER_BACKENDS`, the warning in
    `load_config()`, `config`'s `register` block (`backend`, and `conflict` when issues is set
    without the GitHub tracker).
  - `register_of()` reads the base branch's config (`_config_at()`); `_load_register_github()`.
  - `register_conflict()`: why issues can't be read here, or None; `vet --strict` refuses on it,
    every register write refuses naming it, readers read no entries (the backend raises).
  - `_inbox_commit()`: with issues, no trunk/clean-tree refusals, `before` from the plan, `write()`
    in place of the commit, `commit: null`, an `issues` list; verdicts posted (R15); notes (R14).
  - `next_entry_ids()`/`next-entry`: GitHub's markers counted; exit 1 when GitHub can't answer.
  - `cmd_entries()`: `--notes <id>`.
  - `cmd_take_notes()`, `notes_to_return()`: the issue's notes with issues on.
  - `recorded_issues()`: `in #M`; `_verdicts()` through the tracker with issues on.
  - `cmd_new(..., seed=)` / `new --seed`; `cmd_drop()` and `new`'s failure path give the seed back.
  - `status`: the cache's age and why (R10), the leftover file (R19); `vet`: R1's refusal, R4's
    problems, R19.
- `scripts/trackers/github.py`: `holders()`, `open_holder()`, `post()`, `edit_comment()`,
  `set_labels()`, `block()`, `close_holder()`, `set_body()`, `adopt()`, `unadopt()`,
  `verdict_comments()`; `intake()` skips seed labels (R16).
- `scripts/closing.py`: `_close_commit()` makes the issues write fatal and stages nothing; the PR
  path's `register` finish step after `verify`, and no register write in the first run (R11);
  close's question names the issue writes; `_release_question()`'s leftover (R23).
- `scripts/retro.py`: unchanged. `cmd_retro_commit()` already writes through `register.write()`
  and commits only `register.files()`, which is `{}` on issues (R17), since 553.
- `scripts/board.py`: reads the register from the cache alone (R10).
- `plugins/factory/scripts/factory.py`, `autopilot.py`: `register_text(main)`, one reader through
  `sdlc.py entries` with issues on (R18); `open-seed` passes `--seed`.
- `skills/idea/SKILL.md`, `skills/bug/SKILL.md`, `skills/triage/SKILL.md`: the issues wording in
  each WAIT, `register.backend` read from `config` (R20); idea's notes before `inbox-commit`
  (R14); idea Step 4's retag wording gone (R24). `skills/intent/SKILL.md`: `new --seed`.
- Tests: `tests/test_register_github.py` (new), `tests/conftest.py`'s fake `gh` (comment ids,
  author association, comment edits, a fail-after-write switch), `tests/test_intake.py`,
  `tests/test_board.py`, `tests/test_factory_seed.py`, `tests/test_autopilot.py`,
  `tests/test_release_pull_request.py`, `tests/test_modules.py`, `tests/test_skills.py`
  (`READS_CONFIG`).
- Docs: `docs/REFERENCE.md` (the section, the ranking sentence of R25), `AGENTS.md`,
  `docs/CONTRIBUTING.md` (*Writing a tracker*), `plugins/factory/README.md`, `docs/FEATURES.md`
  (the `inbox.md` and `/sdlc:idea` entries, which said "committed" alone), REFERENCE.md's config
  sample (`[register]`), `.sdlc/config.toml` (`[review] sensitive` names the new file).
- Tests pinning lists the change grows: `tests/test_modules.py`'s `REGISTER_GITHUB_NAMES` (the
  calls core makes: `status_line`, `adopt`, `seed_of`, `give_back`) and
  `test_agents_md_names_every_state_write` ("five writes", `REGISTER_CACHE`);
  `tests/test_windows.py`'s `SCRIPTS` and core module list; `tests/in_process.py`'s `RESET`
  (`_BASE_CONFIGS`); `tests/test_stage_lifecycle.py`'s `NAMES` (`_tracker_change` asks for
  `dropped`); `tests/test_train.py`'s `TRAIN_GIT_BOUND`, 515 to 532 for the base config's reading
  (`notes.md`); `.sdlc/setup.json`, rerecorded for
  the new `register.backend` default. AGENTS.md's map holds its 400-line cap: the touched blocks
  re-wrapped, and three details moved behind their pointers (`notes.md`).
- `.sdlc/work/558-register-on-github-issues/checks.md`: *Sensitive path*, *Issues-mode
  questions*, *The docs name the issues register*, *Retag wording gone*, *Close deletes each nit*.

## Work order

1. **The key (R1).** `[register] backend`, `register_of()` on the base branch's config, the
   conflict's warning, refusal and empty read. Tests: `test_an_unset_backend_is_the_file`,
   `test_issues_without_the_github_tracker_reads_nothing`.
2. **Reading (R2, R3, R4, R21).** The fake `gh` grows comment ids and associations; the tracker's
   `holders()`; the backend's `view()`, `read()` and rendering. Tests:
   `test_issues_and_file_read_alike`, `test_a_hostile_comment_changes_no_neighbour`,
   `test_issue_text_names_no_agent`.
3. **Filing, editing, retiring and the record (R5–R8).** `plan()` on the rendered text plus the
   ops; `write()` through the tracker under `REGISTER_SENDS`; `inbox-commit` with issues. Tests:
   `test_filing_on_issues_commits_nothing`, `test_an_edit_on_issues_keeps_its_place`,
   `test_retiring_on_issues`, `test_a_stopped_filing_reruns_once`.
4. **Ids (R9).** `ids_used()`, `next_entry_ids()`, `next-entry`'s refusal, the rename after a
   write. Test: `test_ids_on_issues`.
5. **The cache (R10, R19).** Serving, failing, `status`'s line, the board's copy, the leftover
   file. Tests: `test_register_cache`, a board test, `test_a_leftover_file_is_named`.
6. **Close (R11).** Local and through a pull request, with a stop between steps. Test:
   `test_close_files_on_issues_once`.
7. **A seed's issue (R12, R13).** `new --seed`, `adopt()`, `unadopt()` on drop and on `new`'s
   failure. Tests: `test_a_seed_issue_becomes_the_change_issue`,
   `test_a_dropped_change_leaves_its_seed_open`.
8. **Notes (R14).** Tests: `test_notes_go_with_the_entry`, `test_nothing_else_names_the_notes`.
9. **Triage and intake (R15, R16).** Tests: `test_triage_on_issues`,
   `test_intake_skips_seed_issues`.
10. **Retro (R17).** Test: `test_retro_commit_on_issues`.
11. **The factory (R18).** Tests in `test_factory_seed.py` and `test_autopilot.py`.
12. **Skills, docs and nits (R20, R22–R25).** The wording, `READS_CONFIG`, the docs, the release
    question, and checks.md.

## Tests

- R1: `test_an_unset_backend_is_the_file`, `test_issues_without_the_github_tracker_reads_nothing`.
- R2: `tests/test_modules.py` lists the module; checks.md *Sensitive path*.
- R3: `test_issues_and_file_read_alike`.
- R4: `test_a_hostile_comment_changes_no_neighbour`, and
  `test_an_entry_on_an_issue_with_no_seed_label_is_never_read` for the seed-label rule, which the
  tracker's label filter otherwise hides from the first.
- R5: `test_filing_on_issues_commits_nothing`.
- R6: `test_an_edit_on_issues_keeps_its_place`.
- R7: `test_retiring_on_issues`.
- R8: `test_a_stopped_filing_reruns_once`.
- R9: `test_ids_on_issues`.
- R10: `test_register_cache`, `test_the_board_reads_the_register_cache` in `tests/test_board.py`.
- R11: `test_close_files_on_issues_once`.
- R12: `test_a_seed_issue_becomes_the_change_issue`.
- R13: `test_a_dropped_change_leaves_its_seed_open`.
- R14: `test_notes_go_with_the_entry`, `test_nothing_else_names_the_notes`.
- R15: `test_triage_on_issues`.
- R16: `test_intake_skips_seed_issues`.
- R17: `test_retro_commit_on_issues`.
- R18: tests in `tests/test_factory_seed.py` and `tests/test_autopilot.py`.
- R19: `test_a_leftover_file_is_named`.
- R20: `tests/test_skills.py`'s config reads; checks.md *Issues-mode questions*.
- R21: `test_issue_text_names_no_agent`.
- R22: checks.md *The docs name the issues register*.
- R23: `test_a_stopped_proposal_names_its_leftover`.
- R24: checks.md *Retag wording gone*. R25: checks.md *Close deletes each nit*.

## Rollback

`git revert` undoes the code. It doesn't undo what a repo with `[register] backend = "issues"`
wrote on GitHub: the seed issues, their comments and labels, and the closures. Those stay as
issues people can read. To go back to the file, unset the key on the base branch and move the open
entries into `.sdlc/work/inbox.md` by hand (`sdlc.py entries` prints them while the key is still
set). `sdlc-register.json` and `sdlc-register-sends.json` in the git common dir are state and can
be deleted.
