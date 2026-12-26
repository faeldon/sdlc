---
id: 591
slug: groom-the-register
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 591 — Groom the register against the code as it is now · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`:
  - `CONFIG_KEYS["register"]` gains `groom_after_changes: 10`; `INT_KEYS` gains it, so a bad value
    is a config warning as `due_after_changes` is; `cmd_config()`'s `register` block prints the
    base branch's value (`base_config()`).
  - New, after `retro_due()`: `cited_code()`, `last_groom()`, `_first_parent_line()`,
    `seed_baselines()`, the shared reading of what moved (`_cites_path()`, `_landed_commits()`,
    `_outside_work()`, `_code_now()`, `_seed_moves()`), `groom_due()`, `_names_touched()`,
    `cmd_groom()` and its `@command("groom")`; `GROOM_RECORD`, `GROOM_SUBJECT`, `GROOM_TRAILER`
    and `CITED_EXTS` there too. `_cites_path()` never matches a path under `work_rel()` (a
    change's own folder, the register) to a cited path that doesn't name it from there, so a
    seed citing a bare `plan.md` or `inbox.md` isn't moved by every landing (round 1's review).
    Beside `_as_written()`, `_groom_refusals()` (R13); after
    `_inbox_issues()`, `write_groom_record()` (R14).
  - Built as: one full first-parent log (sha, date, subject) gives every baseline; one
    `--name-only` log from the earliest baseline gives the landed commits, each under the `Close`
    that follows it (commits after the last `Close` belong to no landed change, in status and
    `groom` alike); one `ls-tree` and one `git grep -o -w -F -z` outside `.sdlc/work/` give what
    is gone. `groom` alone adds a `grep -l` and a `diff -U0` per distinct baseline for
    `names_touched`, and one `show` per landed change's intent for `named_by`.
  - `seed_context()`: the `factory`, `ignored` and `drafts` `next_up()` reads for
    `seed_command()`, pulled out so `groom --group` words a group's command by the same reading.
  - `cmd_inbox_commit()` / `_inbox_commit()` / `_inbox_issues()`: `--groomed` (trailer, subject
    part, the empty commit from any checkout, R13's refusals, `GROOM_RECORD` on issues).
  - `READ_ONLY` gains `groom`; `cli_status()` reads `groom_due()` and `print_status()` prints the
    line after the retro lines.
- `scripts/retro.py`: `_commands_commit()` takes a `Groom register` part as the plugin's.
- `.claude/settings.json`, `evals/fixtures/set-up/change/.claude/settings.json`,
  `evals/fixtures/product/change/.claude/settings.json`: the `groom` allow rule.
- `.sdlc/setup.json`: rewritten by `sdlc.py record`, so this repo's setup knows the new
  `register.groom_after_changes` key (`test_this_repos_setup_record_is_current`).
- `skills/idea/SKILL.md`: description, `argument-hint`, `allowed-tools`, the argument order, a
  Step 2 bullet naming `groom.md`, the groom's questions in Step 4, its edit file in Step 5.
- `skills/idea/groom.md` (new): the pass.
- `skills/status/SKILL.md`: pick 9 `Groom due`, picks 1 to 9.
- `evals/idea-groom/` (new): case, prompt, scaffold, graders (`runs-groom` beside the stop
  case's own); `evals/fixtures/groom/` (new): a `main` fixture, `set-up`'s files and a register
  holding a seed that cites a name the code doesn't hold (`record` needs the config).
- Docs: `docs/REFERENCE.md` (config line, *Grooming the register*: `groom`, `■ Groom due`,
  `GROOM_RECORD`; `Sdlc-Groomed:` beside `Sdlc-Retired:`), `docs/FEATURES.md` (`Sdlc-Groomed`,
  and `/sdlc:idea`'s entry), `docs/PROCESS.md` (the map), `README.md` (a line beside
  *Retrospectives*), `docs/CONTRIBUTING.md` (idea's branch files name `groom.md`).
- Tests: `tests/test_groom.py` (new); `tests/test_skills.py` (`test_idea_takes_groom`,
  `test_idea_groom_asks_one_question`, the pinned allowed-tools list, and the pin on the
  `Ready to build` pick, now 10); `tests/test_readiness.py` (readers); `tests/test_evals.py`
  (`STOP_CASES`); `tests/test_retro.py` (`test_a_groom_commit_is_the_plugins`).
- `.sdlc/work/591-groom-the-register/checks.md` (new): R19, R20, R21.

Reused, not re-derived: `closed_changes(read=False)` for the count, `_open_claims()` /
`_claimed_by()` / `_nit_claims()` for claims, `seed_command()` for groups, `register_of()` for
every read, `parse_entries()`'s fence skipping, `git_common_dir()` for the record, `base_config()`
for the key, `_inbox_commit()`'s existing refusals.

## Work order

1. **The key (R1).** Default, `INT_KEYS`, `config`'s `register` block, read from the base branch.
2. **What a seed cites (R2).** `cited_code()`, pure.
3. **The last groom and the commit (R3, R12, R13, R15).** `inbox-commit --groomed` on the file
   backend, `last_groom()` reading its trailer, the R13 refusals, retro's subject reading.
4. **On issues (R14, R3).** `GROOM_RECORD` written after every GitHub write; `last_groom()` reads
   it while its commit is an ancestor of the base branch.
5. **Baselines and the due rule (R4, R8, R9, R10, R11 status side).** `seed_baselines()`,
   `groom_due()`, the status line.
6. **The facts command (R5, R6, R7, R11).** `groom`, `--group`, `READ_ONLY`, the settings copies.
7. **The skill and the pass (R17, R18, R19, R20, R22).** `SKILL.md`, `groom.md`, status's picks,
   the stop case and its fixture.
8. **The docs (R16, R21)** and `checks.md`.

## Tests

- R1 `test_groom_after_changes_defaults_and_refuses_a_bad_value`
- R2 `test_cited_code_reads_every_shape`
- R3 `test_last_groom_on_each_backend` (file and issues)
- R4 `test_a_seed_is_read_from_its_newest_baseline`
- R5 `test_groom_reports_what_moved` (a non-ASCII path included)
- R6 `test_groom_writes_nothing`; `test_the_allowlist_covers_only_subcommands_that_read`;
  `test_every_settings_copy_holds_every_rule`
- R7 `test_groom_names_each_groups_command`
- R8, R15 `test_groom_due_rule`
- R9 `test_groom_due_costs_the_same_for_any_register`
- R10 `test_status_says_groom_due`
- R11 `test_status_moved_is_within_groom_moved`
- R12 `test_inbox_commit_records_a_groom`
- R13 `test_a_groom_never_changes_what_it_must_leave`
- R14 `test_a_groom_on_issues_is_recorded`
- R15 `test_a_groom_commit_is_the_plugins` (`tests/test_retro.py`)
- R16 `test_every_fixed_term_has_an_entry`, `test_docs_spell_each_constant_as_the_code_does`
- R17 `test_idea_takes_groom`, `test_idea_grants_explore_alone`, `test_retag_is_a_flag_on_bug_alone`
- R18 `test_idea_groom_asks_one_question`, `test_every_wait_asks_in_a_dialog`,
  `test_every_wait_names_its_preview`
- R19, R20, R21: `checks.md` sections; R19 also the side-file test
- R22 `STOP_CASES`; `test_every_fixture_passes_check`, `test_a_stop_case_keeps_every_never_write_grader`

## Rollback

`git revert` undoes the code, skills and docs. It does not undo what a host did with the new
command: a `Groom register` commit on a host's base branch stays in its history (harmless: retro
reads it as the plugin's, and no other reader keys on it), and on the issues backend a
`sdlc-groomed.json` in a clone's git common dir stays until deleted
(`rm "$(git rev-parse --git-common-dir)/sdlc-groomed.json"`). A host whose `readiness` was told
to add the `groom` allow rule keeps it until setup's drift proposes its removal; the rule allows a
command that would then not exist.
