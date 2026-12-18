- KEPT: docs: C1: docs/REFERENCE.md:601-604: "It holds the plugin version…" now follows the `setup-commit --check` sentence, so "It" reads as the check instead of the record. The diff shows the two new sentences placed ahead of it.
- KEPT: docs: C2: AGENTS.md:243: the *Setup* paragraph says nothing about `cmd_setup_commit()`, which this change adds as a new commit path on the base branch. `grep` finds `setup-commit` only in `docs/REFERENCE.md` and `docs/PROCESS.md`, not in AGENTS.md. The problem comes from this change's own addition, not from old code, so `untouched` doesn't apply.

## Notes
I ran `git diff` on `docs/REFERENCE.md` and `AGENTS.md`, and a `grep` for `setup-commit`. I ran no tests and no gate.
