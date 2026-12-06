VERDICT: PASS

The CLI crash kept from last round is fixed, and both docs edits are in.

- **CLI crash:** `main()` now calls `change_root` only when `args.id` is a string. A `seed` call with a list of ids leaves `root` as it is. `test_seed_runs_through_the_cli_for_one_id_or_several` runs `seed` through the CLI for one id and for several, and it passes.
- **`README.md`:** line 835 now names `open-seed`'s once-only run of `[commands] worktree_setup`, which fixes the `_run_check()` wording.
- **`REFERENCE.md`:** line 656 now describes the `taken_by` key on `nits`.

## Notes
- `checks.md` does not exist for this change, so there were no acceptance checks to read.
- I did not run the whole suite. The gate record `.sdlc/work/285-build-opens-several-seeds/build/round-2.gate.md` shows `GATE: PASS`, exit 0, on build b3eb8b819a8c2b38.

## Evidence
$ sed -n 9890,9930p plugins/factory/scripts/factory.py
$ uv run --group dev pytest tests/test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several -q
$ grep -n "worktree_setup" plugins/factory/README.md
$ grep -n "taken_by" docs/REFERENCE.md
