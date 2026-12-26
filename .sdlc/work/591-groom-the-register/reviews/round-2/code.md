VERDICT: PASS

The kept change was made. `_cites_path()` now takes `work` (`work_rel()`). A landed path under `.sdlc/work/` counts as moved only for a cited path that itself starts with that prefix. `_seed_moves()` passes `work` in. `test_a_change_folder_or_the_register_never_moves_a_seed` covers it. It lands a change whose only touch is `.sdlc/work/001-planned/plan.md`, and checks that:
- a seed citing a bare `plan.md` is not moved;
- a seed citing a bare `inbox.md` is not moved;
- a seed citing the full `.sdlc/work/inbox.md` is moved.

The groom fixture now has a landed change touching its own `plan.md` (`.sdlc/work/001-edit-store/plan.md`). I did not rerun the status nudge on the real register.

## Notes
- NIT: scripts/sdlc.py:12801: `_code_now()` passes one `-e` per cited name, so a very large register could pass the command-line length limit on Windows. Batching the names would bound it. {robustness S low}
- The round-1 nit on `skills/idea/SKILL.md` no longer applies. The `--groom` text now sits in a side file, `skills/idea/groom.md`.
- Done well: the work-folder rule sits in one place, `_cites_path()`, with a docstring that says why. The test pins both directions: a bare name is not moved, and the full path is.
- Ran `tests/test_groom.py` (15 passed). I did not run the gate. Its round-2 record shows `GATE: PASS`.
