---
id: 486
slug: spec-writer-reads-the-design-notes
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 486 — The spec-writer reads the supervisor's design notes from the discussion, kept out of the repo · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/prompts/spec.md`: a new `## notes` part, one line, `${path}` (R2).
- `plugins/factory/scripts/factory.py`:
  - `PROMPT_PARTS["spec"]` gains `"notes": "path"` (R2).
  - Beside `SEED_MOVES`: `SEED_NOTES = "notes.md"`, `CHANGE_NOTES = REPORTS / "notes.md"`, and
    three helpers, the only other code that names them: `_notes(path, shown)` (the `path`,
    `exists`, `lines` dict, reading the line count alone), `notes_part(path, rel)` (the prompt
    part when the file exists, else `""`) and `notes_refusal(checkout, path)` (`_reports()`, then
    `git check-ignore -q` through the existing `_git()`).
  - `seed_spec_prompt()`: the part after the draft/seed/nits parts and after `revise`, never on a
    recheck (R3). `cmd_seed_spec()`: the R6 refusal before the session, `notes` in its JSON (R5).
  - `_task_prompt()`'s spec branch: the part after `draft`/`upgraded`/offer, and after `revise`,
    never a recheck (R4). `cmd_agent()`: for `--task spec`, the R6 refusal before `_task()`, and
    `notes` in `out` (R5).
  - `cmd_start()`: for `spec` and `build` with no refusals, `_reports(root)` and `notes` with an
    absolute path; `None` otherwise (R7). Not `_start_out()`, which must write nothing.
  - `seed_preview()`: a `notes` keyword, its one `Design notes:` line after the setup line (R8).
    `cmd_seed_start()`: `notes` always in its JSON, `notes` in `shown` (R8, R9).
    `_shown_refusals()`: refuses a changed, added or removed notes file, an old `shown` read as
    null (R9). `cmd_open_seed()`: after `SEED_MOVES`, `_reports(tree)` and the move to
    `<worktree>/.sdlc/reports/notes.md` (R10). Docstrings of all four name the notes (R16).
- `plugins/factory/agents/spec-writer.md`: *What you're given* names the notes; *How to write
  it* gets a **Design notes** bullet (R15).
- `plugins/factory/skills/build/SKILL.md`: S2, S4, *The seed's answers*, the files-written
  sentence (R13); Step 1's spec paragraph (R14).
- `plugins/factory/skills/spec/SKILL.md`: Step 1 (R14).
- `plugins/factory/README.md`: the seed folder listing names `notes.md` (R16).
- `AGENTS.md`: the *Writes before a WAIT* seed-path sentence names the notes (R16).
- `tests/test_factory_seed.py`: a new section, `486: the design notes`, for R1, R3–R12;
  `test_seed_start_writes_only_shown`'s `shown` gains `"notes": None` (R9 adds the key).
- `tests/test_prompts.py`: a `spec-notes` golden case and its recorded copy
  `tests/prompts/spec-notes.txt` (so `test_every_prompt_part_is_rendered` sees the part), and a
  `PROSE` sentence from it (R2).
- `tests/test_factory_decisions.py`: `test_start_takes_back_an_escalated_change` pinned that
  `start` writes nothing to the tree; R7 has `start --for build` write `.sdlc/reports/.gitignore`,
  so it now allows that one ignored file, and nothing else (found by the gate, not planned).
- `.sdlc/work/486-…/checks.md` (new): the R13–R16 acceptance sections.

## Work order

1. **The prompt part and a seed's spec run** (R1, R2, R3, R5 seed, R6 seed): the part, the
   constants and helpers, `seed_spec_prompt()`, `cmd_seed_spec()`. Tests: discard, prompt with and
   without notes, recheck, refusal on a tracked file; the golden case.
2. **A change's spec run** (R4, R5, R6): `_task_prompt()`, `cmd_agent()`. Tests through
   `cmd_agent` with the fake `claude`.
3. **`start` for a change** (R7).
4. **The seed's question** (R8, R9): `seed_preview()`, `cmd_seed_start()`, `_shown_refusals()`.
5. **`open-seed` moves them** (R10) and the plain `git worktree remove` (R11).
6. **Nothing else names them** (R12): an AST/grep test.
7. **Skills, agent and docs** (R13–R16), with `checks.md`.

## Tests

- R1: `test_discard_removes_a_seeds_notes`.
- R2: `test_prompts.py` golden `spec-notes`; `prompt_refusal("spec")` is None (in the R3 test).
- R3: `test_a_seed_spec_run_reads_the_notes` (first, revise, recheck, none byte-for-byte).
- R4, R5: `test_a_change_spec_run_reads_the_notes` (first, upgraded, revise, recheck, none,
  and `out["notes"]`); seed's `notes` in R3's test.
- R6: `test_a_spec_run_refuses_notes_git_doesnt_ignore` (change and seed: no session, no
  `runs/` record).
- R7: `test_start_gives_a_change_the_notes_path`.
- R8: `test_the_seed_preview_names_the_notes`.
- R9: `test_open_seed_refuses_notes_changed_since_shown` (added, edited, removed, old `shown`).
- R10: `test_open_seed_moves_the_notes_to_the_worktree` (place, porcelain, not in the folder,
  rerun after a stop).
- R11: `test_a_worktree_with_notes_is_removed_by_a_plain_remove`.
- R12: `test_nothing_else_names_the_notes`.
- R13–R16: `checks.md` sections; `tests/test_skills.py` and `tests/test_feature_map.py` stay green.
- R17: the no-notes cases above, and the gate.

## Rollback

`git revert` undoes it all. It writes nothing outside a checkout's ignored `.sdlc/reports/`: a
notes file left there by a seed or a change is ignored, read by nothing once reverted, and goes
with its seed folder (`seed --discard`) or its worktree (close, drop).
