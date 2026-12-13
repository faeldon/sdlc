I built round 4. Its one code change is D4: the `gate-jobs` shim in `.sdlc/deprecations.toml` now goes in 1.16.0 instead of 2.0.0. Its tests pass and `vet --strict` reports no problems. I didn't run the full suite this round; the script's gate will.

**What `decision-1.md` asked:** it escalated four open defaults (D1 to D4). Your answers in `decisions.md` confirm D1 (a gate weighs ¾ of the pool), D2 (an agent holds its slot for its whole session) and D3 (`gate_jobs` keeps its meaning). Those three are already built, so nothing changed for them. For D4 you answered "a later minor".

**Why 1.16.0:** the plugin is at 1.14.1, so this change ships in 1.15.0. The release step refuses to cut any version at or past a shim's `remove_in`, so 1.15.0 can't be it. 1.16.0 is the first later minor, and leaves 1.15.0 as one release where hosts that still set `gate_jobs` see the warning.

**What changed:**
- **Test first:** `test_gate_jobs_has_a_deprecation_entry` in `tests/test_machine.py` now also checks that `remove_in` is in the same major as the version in `plugin.json`, ends in `.0`, and is past the current version. It failed first on the old 2.0.0, as expected (`assert (2 == 1)`), and passes now.
- **The fix:** `.sdlc/deprecations.toml` now has `remove_in = "1.16.0"` for `gate-jobs`.
- **`plan.md`:** the files list gives the new `remove_in` and why, and the Tests section notes that this test now also pins D4.
- **`notes.md`:** unchanged. Its three open items are still there.

**Tests run:**
- `test_gate_jobs_has_a_deprecation_entry`, `test_gate_jobs_is_deprecated_but_still_read` and all of `tests/test_deprecations.py`: 29 passed.
- Ruff lint and format checks on `tests/test_machine.py`: clean.
- `sdlc.py vet --strict`: no problems.

Decisions raised this round: none.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_machine.py::test_gate_jobs_has_a_deprecation_entry tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read tests/test_deprecations.py -q
$ uv run --group dev ruff check tests/test_machine.py && uv run --group dev ruff format --check tests/test_machine.py
$ uv run --quiet --script scripts/sdlc.py vet --strict
