VERDICT: PASS

The kept change from round 1 is done. `AGENTS.md`'s mended-stops sentence now lists "an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`)". It also says a one-pair backtick `- ESCALATED:` line is read unwrapped (`unwrapped()`, copied in `factory_records.py` and pinned).

## Notes

- Gate: `build/round-2.gate.md` reads `GATE: PASS`, `./check.sh`, exit 0. I did not run the suite, and I ran no test of my own.
- Reworked tests:
  - `tests/test_factory_loop.py::test_an_escalate_with_no_reason_it_reads_is_a_stop` fails without `unreasoned()`. It asserts `stop`/`mend`, then `rerun` once the mend is spent, never `done`.
  - The parametrized `test_an_escalate_with_one_look_reason_is_done` covers four readable-reason shapes, backticked and trailing-space included.
  - `tests/test_land.py::test_land_commits_the_builds_new_file_and_leaves_a_stray` covers R7 and the rerun in R8. It asserts the exact `--add` and `--leave` flags, the commit's contents and the porcelain status.
  - `tests/test_land.py::test_land_leaves_a_stray_whose_name_starts_with_a_dash` covers a stray named like an option.
  - `tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path` covers the no-snapshot refusal, which names the path.
  - All of these would fail if the code were reverted. The real `ship` runs in the landing tests, and only `_sdlc` is wrapped to record its calls.
- `checks.md`: none in the change folder.
- NIT: tests/test_sdlc.py:2727: `test_ship_adds_named_paths_only`'s last assertion (`is_file() or not exists()`) is hard to read. Name what it forbids, which is a directory. {tests S low}
