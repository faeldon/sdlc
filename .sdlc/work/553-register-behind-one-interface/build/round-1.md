The register now sits behind one interface, and every skill that files, changes or retires an entry goes through the script. The last full gate run passed (9222 passed, 109 skipped), and so did all four acceptance checks. Everything is uncommitted.

## Slices built

1. **Backend and edit file:** `scripts/register_file.py` has four calls (`read`, `plan`, `write`, `files`), and `register_of()` is the one place a backend is chosen. `inbox-commit --from <file>` makes the edits. Filing by id from a worktree is gone.
2. **Reading:** `sdlc.py entries` prints entries, and `config` gains `work.edits`.
3. **Close and the other readers:** the direct landing and the pull request path both use the same `plan()`. `_splice_entries()` and `_without_entry()` are removed.
4. **`retro-commit --from`:** it holds the main lock from its first read to its commit. The register is put back if git refuses the commit.
5. **Skills:** `idea`, `bug`, `triage`, `retro` and `intent` read with `entries`. The first four write an edit file only after the yes.
6. **Docs and config:** `docs/REFERENCE.md`, `docs/PROCESS.md`, `docs/CONTRIBUTING.md`, `AGENTS.md`, `[review] sensitive` and `checks.md`.

## What each test proves, and what I broke to see it fail

- **R1:** I broke append, replace, remove, line placement and line removal in turn. `test_each_operation_writes_its_text_and_nothing_else` went red each time.
- **R2:** I altered an idea's `Reason` line in the file form only. `test_a_commit_is_the_one_a_hand_edit_gives` went red.
- **R3:** I kept only the first part of the subject. `test_a_mix_of_operations_is_one_commit` went red.
- **R4:** I dropped the "isn't there" and "already there" refusals. `test_what_doesnt_fit_is_refused_and_nothing_written` went red.
- **R5:** I dropped the read-back checks, and the same test went red. I ignored fences, and `test_a_fenced_heading_is_the_entrys_own_text` went red.
- **R6:** I skipped the reason check and then the entry checks. `test_inbox_commit_retires_by_the_entry_s_kind` and the `test_output_checks.py` refusals went red in both forms.
- **R7:** I allowed a register with uncommitted edits. `test_someone_elses_uncommitted_entry_is_never_taken` went red.
- **R8:** I used the worktree as the main checkout. `test_a_worktree_files_into_the_main_checkouts_register` went red.
- **R9:** I removed the undo, then the edit file's removal. `test_a_commit_git_refuses_leaves_everything_for_a_rerun` went red both times.
- **R10:** I hard-coded the heading. `test_the_first_entry_starts_the_register_from_its_template` went red.
- **R11:** I read the worktree's copy. `test_entries_prints_the_main_checkouts_entries_as_written` went red.
- **R12:** I made `inbox_entries()` open the file itself. `test_only_the_backend_opens_the_register_s_file` went red.
- **R13:** I made close name the file backend directly. `test_a_second_backend_needs_no_edit_to_a_caller` went red.
- **R14:** I broke three things:
  - Rerun detection: `test_a_close_rerun_files_each_entry_once` went red.
  - Staging in the `Close` commit: `test_close_files_and_retires_in_the_close_commit` went red.
  - The pull request tree: `test_a_held_id_the_base_gives_away_is_filed_under_the_next` went red.
- **R15:** I broke four things:
  - The undo: `test_a_failed_retro_commit_puts_the_register_back` went red.
  - The refusal of `Update` and `Retire`: `test_retro_commit_refuses_an_edit_that_isnt_its_own` went red.
  - The check of insights against the new register: `test_an_insight_may_name_a_seed_the_same_file_files` went red.
  - The lock: `test_retro_commit_holds_the_lock_from_its_reading_to_its_commit` went red.
- **R16:** I removed the worktree refusal. `test_a_worktree_files_nothing_without_a_file` went red.
- **R17:** I put back a "Read the register" sentence, then the `Edit` tool. `test_no_filing_skill_handles_the_register_itself` and `test_filing_an_entry_needs_no_edit_tool` went red.
- **R18:** I took the `entries` call out of `intent`. `test_the_register_is_read_through_the_script` went red.
- **R19:** I named the edit file before the WAIT. `test_the_edit_file_is_written_only_after_the_yes` went red. The existing question and preview tests pass with their expected text unchanged.
- **R20 to R23:** these are proved by `checks.md`, so they needed no broken run.

Existing tests changed in how they call the code, and in assertions for wording or keys this change replaces. No expected register text, commit subject or trailer in `test_register_lands.py` or `test_pull_request.py` changed.

## Named tests run

- **Register, bugs, output checks, landing, modules, skills and feature map:** 1088 passed.
- **`tests/test_retro.py`, the register, retro-commit and insight tests:** 52 passed.
- **`tests/test_pull_request.py`:** 337 passed, 1 skipped.

## What changed in `plan.md`

- `_entry_spans()` stays in `sdlc.py`, which departs from the spec's Design. `held_entries()` and `entries` need it, and so would a second backend.
- The edit file is read by `edit_file()`, not by a flag on `held_entries()`.
- The R13 test is in `test_register_lands.py`, whose setup already runs a whole close.
- The extra test files touched are listed.

## Left in `notes.md`

One unticked line: `guide/process.md`, `templates/inbox.md`, `skills/idea/SKILL.md` and some refusal messages still say ship removes an entry, when close does. R23 doesn't name them.

- FINDING: `retro-commit` now holds the main lock while it writes its report, which runs the host's `retro.indicators` commands. Another session's filing or close waits that long. R15 asks for this, but a host with slow indicators would notice it.
- PERSON: run `sdlc.py run-cases` for the idea skill, a paid run, and check its graders still see the question asked and nothing written before the yes; the maintainer
- PERSON: file one idea from a change's worktree, in a session started with `claude --plugin-dir` on this checkout. Check that the commit is `File <id>` on the base branch, that both checkouts are clean and that there is no new permission prompt; the maintainer

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 553
$ uv run --quiet --script scripts/sdlc.py accept 553
$ uv run --quiet --group dev pytest -q tests/test_register_edits.py tests/test_bugs.py tests/test_output_checks.py tests/test_register_lands.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py
$ uv run --quiet --group dev pytest -q tests/test_retro.py -k "retro_commit or register or insight"
$ uv run --quiet --group dev pytest -q tests/test_pull_request.py
$ ! git grep -n "inbox-commit <id>" -- docs README.md AGENTS.md skills scripts plugins
$ git grep -n "pull_review.py" -- docs README.md AGENTS.md
$ git grep -n "calls: config" -- docs
```
