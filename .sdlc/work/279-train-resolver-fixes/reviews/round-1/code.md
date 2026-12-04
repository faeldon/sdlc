VERDICT: PASS

I found no Critical or Required findings.

- **Backup refusal:** `cmd_resolve()` now splits the stray paths into sed backups and real edits, and the refusal names each kind separately. `_sed_backups()` matches only untracked paths named as a conflicted or moved file plus `-E`, `-e` or `.bak`. A real tracked `foo-e` is never treated as a backup, and the script only names the backup, never deletes it (D1).
- **Clearing `failed`:** `_train_cleared()` reads the train afresh and goes through `train_names()`, which covers live changes only. An ejection the person chose is never undone. It also clears a `fault` whose cause is `refusal`, which the train's reading derived from the failure. It is called after a finished `resolve --continue` and after `land` made a commit, gated on `landing_`. A `committed` that wrote nothing clears nothing.
- **Tests:** the two new tests cover the spec's cases, including the `.bak` suffix, and each can fail without its fix. I did not run them; the gate's record (`build/round-1.gate.md`) shows PASS.
- **Briefs:** one sentence each in `resolver.md` and `builder.md`, as the intent asked.

## Notes
- D1, the open default, is that the script names a backup and never deletes it. That matches the intent's wording ("naming the backups to delete"), so I raise no decision.
- Done well: the clearing is one small helper that reuses `train_names()` and `write_train()`. The stack's own state change (`_stacked_now`) is written before the clear, and the clear re-reads the train, so there is no stale write. The tests drive the train's own reading (`next != "eject"`) rather than a private field alone.
- Nit: the `SED_BACKUPS` comment cites change "279", a bare number. That is fine under `names_change()` rules, but a one-line reason would age better than a change id. {style S low}
- I ran no tests or commands myself and relied on the gate's record.
