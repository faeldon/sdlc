- KEPT: test: C1: tests/test_factory_seed.py:2368: R12 says `open-seed` removes the group's filed notes, but the test seeds only one id, so removing just the lead's file would still pass; add a two-id case
- KEPT: test: C2: .sdlc/work/545-seed-notes-at-filing/checks.md: R16's new question clause and the "show them whole, beside the entry" instruction have no test or check, so both skills could lose them and stay green
- KEPT: docs: C3: AGENTS.md:173: it still calls `close_cleanup` the one thing close deletes beyond the change's folder, worktree and branch, but close now also removes filed design notes (`_step_remove_notes()`)
- KEPT: docs: C4: docs/REFERENCE.md:832: *Output checks* says no template prompt line may remain in the intent or spec, but `_scaffold_left()` now skips fenced lines

## Notes

- **What I ran:** only reads: `git status`, `git diff --stat`, the change's `intent.md`, `spec.md`, `checks.md` and gate record (PASS, round scope), and greps and excerpts of the code each change names. I ran no test.
- **C1:** `_file_notes` is used only by the three 545 tests, and `open-seed`'s test seeds a single id. `cmd_open_seed` passes the whole group to `remove_filed_notes`, so the code is right and only the proof is missing.
- **C2:** `checks.md` is listed as `untouched`, but I didn't drop it on that ground. The file is new with this change, and the unproved wording is the change's own, so nothing about it is pre-existing. A grep of `tests/` and `checks.md` for the clause and the "show them whole" wording found nothing. `test_every_wait_names_its_preview` only proves the preview part of R16.
- **C3 and C4:** both are small doc edits. Each sentence became inaccurate because of this change's own behaviour.
