All 24 requirements of 545 are built, and nothing is committed. An earlier builder session had written most of it and stopped without reporting. I read its whole diff, redid every proof in this session and finished the loose ends.

## Slices
1. **The nit (R24):** `_scaffold_left()` skips fenced lines.
2. **Filing and retiring (R1–R5):** this adds `work.notes` and `inbox-commit --notes`. A retired entry's notes are removed after its commit.
3. **Taking and dropping (R6–R8):** `take-notes` moves the notes to the change, and `drop` puts them back before the stamp.
4. **Close (R9):** `_step_remove_notes()` runs for both a local close and a pull request's finish.
5. **Factory (R10–R14):** `seed` starts from the filed notes, and `open-seed` removes them. The board shows no card for them, and a test lists the only code that may name them.
6. **Skills, docs and `checks.md` (R15–R23).**

This session's own edits are small:
- `REFERENCE.md` now says `take-notes` also refuses a shipped change, which the code already did.
- One paragraph in `seed.md` is rewrapped.
- `plan.md` now names three more test files the build touches.

## Broken runs
Each break failed on its assertion. I put each back with Edit, and a diff against the starting tree showed no difference.

- **R1:** I pointed `work.notes` at the current checkout. `test_config_names_the_filed_notes_folder` went red.
- **R2:** I made three breaks:
  - Paths taken from the worktree: `test_inbox_commit_names_where_the_notes_go[worktree]` went red.
  - The refusal loosened: `test_inbox_commit_refuses_notes_for_what_it_doesnt_file` went red.
  - The ignore check skipped: `test_inbox_commit_gives_no_path_git_doesnt_ignore` went red.
- **R3:** I made it always report `notes`. `test_inbox_commit_without_notes_is_as_before` went red.
- **R4:** I removed nothing on a retirement. `test_a_retirement_removes_the_seeds_notes` went red for `retired` and `stuck`.
- **R5:** I stopped the folder ignoring itself. `test_filed_notes_never_dirty_the_checkout` went red.
- **R6:** I dropped the notes already in the change. `test_take_notes_moves_a_changes_filed_notes[existing]` went red.
- **R7:** I allowed a dropped change, then separately skipped the ignore check. `test_take_notes_refuses_and_is_never_preapproved` went red both times.
- **R8:** I skipped the write back. `test_a_drop_puts_the_notes_back` went red.
- **R9:** I flipped the register condition. `test_close_removes_the_notes_of_what_it_retires` and `test_a_merged_change_s_seeds_lose_their_filed_notes` went red.
- **R10:** I joined only the first text. `test_seed_starts_from_the_filed_notes[group]` went red.
- **R11:** I let `seed` overwrite the folder's notes. `test_seed_keeps_the_notes_it_has_and_discard_keeps_the_filed_ones` went red.
- **R12:** I removed no filed notes. `test_open_seed_removes_the_filed_notes` went red for `moved` and `stopped`.
- **R13:** I read the notes folder as seed drafts. `test_filed_notes_are_no_seed_card` went red.
- **R14:** I named the notes in `board.py`. `test_nothing_else_names_the_notes` went red.
- **R16:** I took the notes out of idea's preview. `test_every_wait_names_its_preview[sdlc:idea]` went red.
- **R20:** I removed intent's `take-notes` rule. `test_every_command_a_skill_runs_has_a_rule[sdlc:intent]` went red. `checks.md` proves the rest.
- **R24:** I ignored the fence. `test_a_fenced_prompt_line_is_no_gap` went red for both files.
- **R15, R17, R18, R19, R21, R22, R23:** `checks.md` sections prove these, so they needed no broken run.

## Results
- **Named tests:** 119 passed.
- **Acceptance checks:** all 8 passed.
- **Full `check`:** 8794 passed, 109 skipped. I ran it because the change reaches the core, the factory, the skills and the docs.

## Beyond the spec's file list
`plan.md` records these:
- **`plugins/factory/skills/build/SKILL.md`:** it told the supervisor to `Write` a change's notes, which would have replaced the ones `take-notes` had just moved there. It now adds after them.
- **The spec prompt and the spec-writer's definition:** they called all notes a reading of a discussion. They now go by each part's source line.
- **The join:** it compares whole lines, so a short note is never lost for appearing inside a longer line.

There is no `notes.md`, and I raised no decisions.

- PERSON: run `sdlc.py run-cases` for the changed skills, a paid run in which the `idea` case matters most, the maintainer
- PERSON: in a session started with `claude --plugin-dir` on the worktree, discuss and file an idea, see its notes in the question, check `git status` is clean, then check `/sdlc:intent <id>` moves the notes to the new worktree and removes the filed file, the maintainer

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 545
$ uv run --group dev pytest -q tests/test_bugs.py tests/test_register_lands.py tests/test_pull_request.py tests/test_factory_seed.py tests/test_board.py tests/test_output_checks.py tests/test_skills.py tests/test_feature_map.py -k "notes or fenced_prompt or names_its_preview or has_a_rule or feature_map or retirement_removes or loses_their"
$ uv run --quiet --script scripts/sdlc.py accept 545
$ ! git grep -n "It writes one file, the inbox" -- skills plugins docs README.md AGENTS.md scripts
$ ! git grep -nE "groups, nits, new, sync" -- docs README.md AGENTS.md plugins skills scripts
```
