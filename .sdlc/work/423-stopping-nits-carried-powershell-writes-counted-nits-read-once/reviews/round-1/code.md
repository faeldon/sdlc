VERDICT: PASS

## Notes

All three outcomes in the intent have code and a test that would fail without it:
- **Briefs:** `approver.md` and `arbiter.md` hold the same sentence, pinned by `test_a_nit_that_predicts_a_stop_is_never_minor`. D1 (a stop-predicting nit missing from `notes.md` is a look) is an open default, and I see no reason to replace it.
- **PowerShell:** `PS_WRITES` goes through the existing segment and program walk. Both `-ItemType Directory` forms and the read-only calls are tested as no write, and `tests/test_guard.py` passes unchanged.
- **One read:** `cmd_open_seed()` gives both checks the same lazy reader, and the other callers still do their own read. The 412 test now pins one `nits` call with the same refusal.

Nits:
- NIT: scripts/metrics.py:833: `ac` is also a Unix program (`/usr/sbin/ac` on macOS, login accounting), and `_shell()` reads `Bash` calls too, so `ac -p` in Bash counts as a file write and the comment's "where no program shares them" is false. Drop `ac` (and consider `ni`, which `@antfu/ni` installs as a program), or match the aliases only for `PowerShell` calls. {robustness S low}
- NIT: docs/REFERENCE.md:2184: the list of shapes `shell_edits=` counts doesn't name the PowerShell cmdlets now counted (left to the docs reviewer if they raise it). {docs S low}

Done well: the nits reader reads lazily, so a group with no nit and no nit beyond it still runs no `sdlc.py nits`.

Ran:
- `uv run --group dev pytest -q tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start` (34 passed)
- `uv run --group dev pytest -q -n 1 tests/test_guard.py` (114 passed)
- The gate's record, `build/round-1.gate.md`, is PASS on `./check.sh`.
