VERDICT: PASS

The change meets the intent. `_base_ignored()` reads the base's committed `.gitignore` files, nested ones included, and asks `git check-ignore --no-index` about the untracked paths. `_untracked_outside()`, `_ship_args()` and `_amend_record()` all use it. I ran no tests, because the gate did and I took its record.

- Ignored paths are neither counted nor staged, and `--leave` keeps them in the worktree. Nothing is deleted.
- A tracked file stays a tracked edit. The test's `gen/kept.txt` is still a stray at `stack`.
- Any git failure, an unreadable base or an unreadable `.gitignore` blob returns an empty set, so the checks refuse as before.

## Notes
- Done well: the rules come only from the base's tree, so a change can't widen its own exemption. The test covers both sides: `gen/` is exempt and `tool.lock` and `keep.bin` still refuse. It checks the commit contents and that the file is still on disk.
- The gate record (`build/round-1.gate.md`) is PASS. I ran no named tests.
- NIT: plugins/factory/scripts/landing.py:2175: `_ship_args()` and `_untracked_outside()` each recompute `_base_ignored()` for the same entries (about 20 git calls each). Computing the base's ignore files once per step would cut the cost. {refactor S low}
- NIT: plugins/factory/scripts/landing.py:2790: `info/exclude` and `core.excludesFile` are deliberately not applied. The comment says why, but the effect is that a path hidden by those would never reach the check at all. {docs S low}
