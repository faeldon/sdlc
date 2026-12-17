VERDICT: PASS

All three guards are built, and each has a test that would fail without it. The gate record (`build/round-1.gate.md`) is PASS. I didn't run the gate, and I ran no named tests.

**Requirements checked**
- **Nit claimed between `start` and `open-seed`.** `cmd_open_seed()` reruns the beyond-group check through the new `beyond_refusals()` before `new`. `cmd_seed_start()` calls the same helper. The test spies on `_sdlc` to show `new` never runs, and it checks that git state and the file tree are unchanged.
- **Removed direction.**
  - `person_rows()` counts the person's-write rows when the session starts, and `_write_row()` now carries the direction's `id`.
  - `session_edits()` stops when rows were added during the session and `decisions.md` ends as the newest row did not write it. The stop is recorded in the vouched `runs/edited.md` with a `TOLD:` line, and `edit_problems()` reads it back as a `rerun` stop.
  - The tests cover the removal case and the cases that must stay quiet: a direction left in place, and one told before the session.
- **Register edited on the branch.** `run_state.register_problems()` compares the checkout against `merge-base <base> HEAD`. It catches the register committed on the branch, staged, unstaged or untracked, and it never restores the file. It is wired into `loop_state()`, so `STEPS` and `WAYS` are unchanged. Both the committed and in-the-tree cases are tested.
- **Builder brief.** The register rule sits beside "never commit" in `builder.md`.
- **README.** The `runs/edited.md` row gains the `TOLD:` form.

**Notes**
- Done well: the register check uses the fork point, so register commits that land on the base later aren't blamed on the change. The ledger's new `id` key is ignored by old readers, so a rollback is safe.
- NIT: `plugins/factory/scripts/factory.py:11493`: the `cmd_open_seed()` docstring's remaining mention of `_seed_nits()` may be stale. `start` now reads the nits through `beyond_refusals()`, and `_seed_nits()` is still used at line 10926. {docs S low}
- NIT: `plugins/factory/scripts/factory.py:11531`: the docstring rewrap leaves "setup" alone on its own line. {style S low}
