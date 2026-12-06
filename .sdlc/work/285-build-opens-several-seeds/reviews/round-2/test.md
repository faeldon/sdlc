VERDICT: PASS

The rework made the kept change. `main()` now calls `change_root` only when `args.id` is a non-empty string, so a seed's list of ids no longer reaches `.isdigit()`. `test_seed_runs_through_the_cli_for_one_id_or_several` runs `factory.py seed` as a subprocess, through `main()`, with one id, a group and `--discard`. It would have failed on the earlier crash.

## Notes
- The two docs changes are also done, in `plugins/factory/README.md` (the `open-seed` exception) and `docs/REFERENCE.md` (the `taken_by` key). They are context edits, not tests, and I did not review them further.
- The gate record `build/round-2.gate.md` reads `GATE: PASS` from `./check.sh` with exit 0. I did not run the whole suite myself.
- I ran one named test in the foreground: `uv run --group dev pytest tests/test_factory_seed.py -q -k "through_the_cli"`, which gave 1 passed. A broader `-k "main or cli or through"` run gave 3 passed.
- There is no `checks.md` section to judge this round.
