VERDICT: PASS

## Notes

All five changes kept from round 1 are made:
- **Windows pipes:** `_kill_group()` now returns on Windows without closing them. The `portable` Windows test gives the fake `Proc` pipe objects and asserts `closed == []`, so it would fail if `close()` came back.
- **Interrupt:** the `except BaseException` branch is there. `test_an_interrupted_scope_is_killed_with_its_group` would fail without it, because nothing would be recorded as killed.
- **`READ_ONLY` comment:** it now says the scope runs from a fresh checkout of the base branch's tip, with the change's checkout passed as `{checkout}`.
- **R5's index assertion:** `_stage(h)` now stages a file in the main checkout before `_state(h)` is taken, in both tests. A `read-tree` into the real index would unstage it and fail them.
- **REFERENCE.md:** the diff command now comes with the `ls-files --others --exclude-standard` half and the reason for it.

Both nits handed to the builder are fixed too: the 0.5 s timeout now applies only to the `timeout` outcome, and the grandchild test allows 3 s.

These three nits from round 1 are still true:
- NIT: tests/test_host_cases.py:test_the_scope_runs_from_the_base_tree: no test uses a checkout path with a space, so R1's "quoted for `sh`" for `{checkout}` rests only on `_fill()`. {tests S low}
- NIT: tests/test_host_cases.py:test_the_base_tree_is_made_only_to_run: the spec's edge case "no merge base: unread, and no tree made" isn't among the spied cases. {tests S low}
- NIT: tests/test_host_cases.py:test_the_docs_name_a_hosts_cases: `"base branch" in para` was already true before this change. Assert `fresh checkout of the base branch` instead. The two absent-phrase assertions still cover R12. {tests S low}

**Checks:** the change has no `checks.md`.

**Runs:**
- The gate record is green: `./round-check.sh`, `Scope: round`, exit 0. The part of its output I saw shows no test count.
- `uv run --group dev pytest -q tests/test_host_cases.py -k "base_tree or timed_out or interrupted or host_run_removes or docs_name or from_the_base"`: 13 passed, 55 deselected, in 66.46 s.
