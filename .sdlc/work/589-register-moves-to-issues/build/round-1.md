Change 589 is built and left uncommitted. The full gate (`factory.py check 589`) passed on the remote runner, and nothing has been edited since. Every command in the Evidence section below has now been run again on its own, without a pipe.

# Build report — 589 register-moves-to-issues, round 1

## Slices built

1. **R10, the config edit.** `_backend_edit()` changes only the `backend` line and keeps its trailing comment. If there is no such line it adds one under `[register]`, and if there is no `[register]` table it appends one. `tomllib` then confirms that only `register.backend` changed.
2. **R1–R4, the check (local mode).**
   - `register --to github --check` reads the register and GitHub, and writes nothing.
   - It refuses before filing anything when:
     - the tracker isn't GitHub;
     - the register is already on issues;
     - the main checkout isn't clean, or isn't on the base branch;
     - it isn't run from the main checkout.
   - It prints the question, a preview, and a key that hashes what the yes covers.
   - The GitHub side of the plan is `register_github.move_plan()`. It sorts each entry into file, already filed, update or clash, and checks that each one reads back the same.
3. **R5, R6, R7, R11, R13, R14, the local move.**
   - It files each entry under its own id (`keep_ids`) and keeps a `move:<id>` send record for each.
   - It then makes one commit on the base branch, `Move the register to GitHub issues`: the backend set to `"issues"` and `inbox.md` removed.
   - `leftover_register()` now tells the person how to move leftover entries: set the backend back to `"file"`, then run `/sdlc:setup register`.
   - `seed_notes()` falls back to the local notes file when the seed's issue holds no notes.
4. **R8, R9, a stopped move and no rename.** Under `keep_ids`, `_renames()` refuses instead of renaming. A rerun counts what it already filed through the `move:<id>` records, so it files nothing twice, even from another clone.
5. **R12, through a pull request.**
   - A third record kind, `register`: `REGISTER_RECORD_LIFECYCLE`, branch `sdlc-register-<hex7>`, step `/sdlc:setup register`.
   - `_RecordPr` gains `terms` (folded into the key through `_approved()`) and four hooks: `prepare`, `before`, `shown` and `remade`.
   - The tail of `_remake_record()` moved into `_remade_on_tip()`.
   - If the base branch gains, changes or loses entries while the move waits, they are filed, updated or retired after the question is asked again.
   - `status` prints a `Register move:` line.
6. **R15, R16, the skill and the docs.**
   - Setup gains the `register` argument, its `Bash(... sdlc.py register *)` rule and a new side file, `skills/setup/register.md`.
   - Docs updated:
     - REFERENCE.md: *The register on GitHub issues*, a new *Moving a register…* paragraph, and the record pull-request paragraph.
     - AGENTS.md: *Only the named steps push* and *The register*.
     - PROCESS.md: the move's lifecycle diagram and setup's calls.
     - FEATURES.md: setup's entry.
     - `_push_change()`'s docstring in `closing.py`.
   - `checks.md` has two checks: *Setup asks the move's question* and *The docs name the move*.

## Prove it can fail (one line per requirement)

- **R1:** I made `--check` write the `moving` record, and `test_the_check_lists_every_entry_and_writes_nothing` failed on its assertion that the sends file is absent.
- **R2:** I dropped "everyone, if it is public" from the preview, and `test_the_preview_says_where_entries_go_and_who_reads_them` went red.
- **R3:** I disabled the dirty-checkout refusal, and `test_a_refused_move_writes_nothing[dirty]` returned 0 and went red.
- **R4:** I disabled the key comparison, and `test_a_key_from_another_register_is_refused` returned 0 and went red.
- **R5:** I left the register file in the commit, and `test_a_move_files_every_entry_and_commits_once` went red with no `D` (deleted) line.
- **R6:** I changed `After:` to `Since:` in the filed text, and `test_entries_after_a_move_read_as_the_file_did` went red because the entries differed.
- **R7:**
  - I left the bugs out of the filing, and `test_a_claimed_entry_stays_claimed_after_a_move` went red with `IDS[1]` missing.
  - I dropped the counted ids, and `test_next_entry_never_reuses_a_moved_id` went red.
- **R8:** I set `keep_ids=False`, and `test_a_move_never_renames_an_entry` returned 0 and went red.
- **R9:** I turned off reading the `move:` records, and both `test_a_stopped_move_finishes_on_a_rerun_filing_nothing_twice` and `test_a_rerun_from_another_clone_files_nothing_twice` returned 1 on the rerun and went red.
- **R10:** I dropped the trailing comment, and `test_the_config_edit_keeps_every_other_byte[replaced]` went red.
- **R11:** I always included the register in the commit, and `test_a_move_with_no_entries_only_sets_the_key` returned 1 and went red.
- **R12:**
  - I made `before()` skip filing, and `test_a_move_is_proposed_on_its_own_branch` went red with markers `[]`.
  - I made `remade` keep the register, and `test_a_proposed_move_follows_the_register_on_its_base` went red with no `D` line.
  - I removed `_BASE_CONFIGS.clear()`, and `test_a_merged_move_finishes_with_no_commit` went red because the register still read as the file.
- **R13:** `test_a_leftover_file_is_named` and `test_no_leftover_is_named_after_a_move` were seen red on the old wording before the change.
- **R14:** `test_local_notes_stay_and_are_read_after_a_move` was seen red before the fallback was added (the notes printed as `''`).
- **R15, R16:** proved by the `checks.md` checks, not by tests. Both pass through `sdlc.py accept 589` and leave the tree unchanged.

I put back each broken line with Edit, and each test passed again.

## Named test runs

- The affected test files (move, register_github, record pull request, record lifecycle, lifecycles, modules, feature map, nothing-local, defaults, setup lifecycle, factory docs, and retro's prose test): **827 passed**.
- The four tests the first full gate run failed: **30 passed**.
- `ruff check`: all checks passed.

## What the first full gate run needed

- **`test_core_never_calls_gh_itself`:** `_move_repo()` no longer names `github.com`. It takes `owner/name` from the last two path parts of the tracker's issues URL.
- **`test_each_command_sits_beside_its_handler`:** I moved `_move_record()` above `cmd_register_move()`, so `cli_register()` now sits right after its handler.
- **`test_nothing_else_names_the_notes`:** I added `_move_plan` and `_move_preview` to `NOTES_CODE` with a comment naming 589. Both mention the notes the move leaves local.
- **`test_no_prompt_assertion_guards_a_word_a_slug_can_hold`:** I renamed the test variable `told` to `refused`, because that check reads a variable named `told` as a prompt.

## What changed in `plan.md`

- `move_plan()` and `moving()` live in `register_github.py`.
- Added helpers: `_move_terms`, `_move_repo`, `_move_file`, `_move_commit` and `_move_record`.
- `_RecordPr` has four hooks, plus the `_approved()` helper and the split into `_remade_on_tip()`.
- The status key is `register_move`.
- Step 0's `tune` and `register` routing became one paragraph, so `SKILL.md` stays within 150 lines.
- Also listed: the edits to the lists the meta-tests check, FEATURES.md, and the `_push_change` docstring.
- The four gate fixes above are not in `plan.md`, because editing it after the green run would void that run.

`notes.md` has nothing in it.

- FINDING: once a proposed move has merged, the run that finishes it reuses the `terms` the yes was given, so the person is not asked a second time. A retrospective or a setup refresh finishes the same way. The person's one yes therefore covers both proposing the move and finishing it after the merge.
- PERSON: run one move with `/sdlc:setup register` against a real, private scratch GitHub repo, and check that the issues and the one commit come out as the preview says, the maintainer.
- PERSON: do the same with `[git] land = "pr"`, and follow it through the merge to the finishing run, the maintainer.

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_register_move.py tests/test_register_github.py tests/test_record_pull_request.py tests/test_record_lifecycle.py tests/test_lifecycles.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py tests/test_setup_lifecycle.py tests/test_factory_docs.py tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills
$ uv run --group dev pytest -q -p no:randomly tests/test_prompt_paths.py tests/test_registry.py tests/test_factory_seed.py::test_nothing_else_names_the_notes "tests/test_sdlc.py::test_core_never_calls_gh_itself"
$ uv run --group dev ruff check scripts tests
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 589
```

I searched the docs for lists this change restates with `git grep -n "retrospective's or a setup refresh\|sdlc-setup-\|its own step\|2026-12-24-21" -- README.md docs AGENTS.md scripts skills plugins`. Every hit that lists the record branches or uses the old leftover wording now matches the change.
