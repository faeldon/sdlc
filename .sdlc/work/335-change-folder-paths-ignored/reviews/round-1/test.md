VERDICT: CHANGES

- CHANGE: tests/test_folder_ignores.py: R9's check of the files actually in the folder has no test that would fail without it, because every ignored file a test writes (`runs/builder.sessions`) is also in `PROBE_PATHS`; with `sdlc._ours` forced to return False all 14 tests still pass. Add a ship test that writes a plugin file the probes don't name (e.g. `runs/reviewer-code.sessions` or `build/round-2.md`), ignores only that name, and asserts exit 1, the path and rule in stderr, `Not stamping.` and nothing staged.
- CHANGE: tests/test_folder_ignores.py: R10 is only tested with dotted names, so nothing fails if ship starts refusing on a host's non-dotted file at the folder's root; with `_ours` accepting every non-dotted path all 14 tests still pass. In `test_ship_ignores_a_hidden_ignored_file` or a sibling test, also ignore and write a top-level file that isn't the plugin's (e.g. `Thumbs.db`) and assert ship still exits 0 and doesn't stage it.

## Notes

**Gate and runs**
- `build/round-1.gate.md` records PASS, exit 0, `Scope: round`. Its last 80 lines show only plugin validation, so I have no test count from it.
- I ran `PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_folder_ignores.py tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record "tests/test_skills.py::test_skills_read_host_specifics_from_config"`: 37 passed.
- For the two findings, I ran `tests/test_folder_ignores.py` through `pytest.main` with `_ours` replaced in memory, once for each variant: 14 passed both times. No file was edited.

**Coverage**
- R1, R2, R4, R6, R7, R8, R12, R13 and R15 each have a test that depends on the new behaviour.
- R2 covers both the negated and the tracked case.
- R8 asserts the state before the rule is added as well as after.
- R9's probe half is covered by `test_ship_refuses_a_rule_on_a_record_not_yet_written`.
- R14 is covered by the `portable` mark and the Windows scans.
- The builder reports that R12's test was checked by turning ship's refusal off; I did not repeat that.
- D1 (ship skips the check outside git) is already on the ledger, so I haven't raised it again.

**Checks:** the change has no `checks.md`.

**Nits**
- NIT: tests/test_folder_ignores.py:197: R11's test replaces `folder_ignores` entirely, so nothing proves the real function puts git's stderr into `errors`; pass a list in the `nowhere` case of `test_folder_ignores_names_the_rule` and assert it is filled {tests S med}
- NIT: tests/test_folder_ignores.py:100: the R3 test doesn't assert that `notes.md`, `FINDINGS`, `ENTRIES`, `CHECKS` or `factory_records.RECORD_PROBES` are in `PROBE_PATHS`, so dropping one of the core names could go unnoticed {tests S med}
- NIT: tests/test_folder_ignores.py:209: R5's `work.ignores: null` and R11's silence on None are only asserted for `analyze`, not for `config` or `readiness` {tests S low}
- NIT: tests/test_folder_ignores.py:87: no assertion here that a repo ignoring `.sdlc/work/` itself gets just one `ignored` problem from `analyze` {tests S low}
