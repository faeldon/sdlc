VERDICT: PASS

## Notes
- **Both kept changes are made.** `_cloned()` now only widens a citation and never rewrites a recorded command.
  - A bare `<path-to-clone>` may also stand for this change's own worktree, for whole runs and for parts.
  - A citation that spells out a worktree matches only that worktree's runs.
  - `test_a_worktree_citation_borrows_no_other_checkouts_run` covers the red-then-green case, the `cd … && ./check.sh` form, another change's worktree, and a main-checkout run cited as a worktree's.
- **The nit is made.** A negated citation whose exit doesn't tell is now told only to "run it on its own", and the test asserts it.
- A bare `<path-to-clone>` is still judged on whichever of the main checkout or this worktree ran later. The kept change allows that, and the docstring says so.
- **Done well:** the one-way rule is a small helper that leaves `_command_key()` and the record's shape as they were. The docstring states the rule in the same terms the test checks.
- **D1** (cite a variable as it ran, with no variable expansion in the check): I agree with the default.
- **Gate:** `build/round-2.gate.md` is PASS with exit 0. The lines it keeps show no test count. I did not rerun it.
- **Commands run:** `git status`, `git diff`, and `uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "placeholder or negated_pipefail or borrows or piped_part" tests/test_modules.py` (5 passed, 128 deselected; the `-k` filter applied to both files).
