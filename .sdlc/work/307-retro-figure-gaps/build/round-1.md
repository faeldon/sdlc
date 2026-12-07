All four parts of 307 are built and left uncommitted. R1–R18 each have a named test, and every touched test file passes when run unpiped: 1465 passed, `test_registry.py` included. The script's gate hasn't run since my fix for its one earlier failure.

**The gate.** My earlier full run through `factory.py check 307` ended with 1 failed, 4894 passed, 30 skipped. The failure was `tests/test_registry.py::test_each_command_sits_beside_its_handler[sdlc]`: I had put `hand_spec_counts()` between `cmd_mark_spec()` and its adapter. I moved it above the handler, and `test_registry.py` is part of the 1465 now passing. I don't cite that failed run below, so the script's own gate is what will confirm the whole suite.

**What was built, one slice at a time:**
1. **Fixed bugs under a milestone (R1–R4).** A grouped seed now reads `shipped` when a closed change fixed it, matched by id only, through `fixes:` on the intent or an `Sdlc-Fixes:` trailer. New tests: `test_a_bug_a_change_fixed_reads_shipped_under_its_milestone` (red first), `test_a_titled_group_ref_is_not_matched_by_a_fix_id` (a guard) and `test_a_milestone_whose_bug_was_fixed_follows_through_as_done` (red first). My first R2 fixture was wrong, because a quoted id is still an id; the test now quotes the bug's title. The two existing tests that cover R4 pass unchanged.
2. **`sdlc.py mark-spec <NNN>` (R5–R7).** It writes `spec.md` into git's object store, puts its blob id on a `spec_hash:` line in `intent.md`, and refuses on base branch, another change, Tier 1, shipped, dropped, no spec or an unfilled scaffold. `/sdlc:spec`'s Step 5 runs it after the WAIT and before `vet --strict`, with its own `Bash(...)` rule. Tests: `test_mark_spec_records_the_blob_of_spec_md`, `test_mark_spec_refuses_and_writes_nothing` (7 cases) and `test_spec_marks_the_spec_after_its_wait`, each seen red first.
3. **Drift for a spec written by hand (R8–R10).** A new `sdlc.hand_spec_counts()` is the fallback in close and in the retrospective when `spec_counts()` returns None. Tests: `test_a_hand_spec_with_a_recorded_hash_gets_drift` (red first), `test_a_hand_spec_without_its_approved_text_has_no_drift` (a guard) and `test_spec_view_reads_a_hand_specs_drift_from_history`. I wrote the retrospective's fallback before its test, so I took it out, watched the test fail, and put it back.
4. **Autopilot's overturned calls (R11–R15).** `autonomy_counts()` now gives `autopilot_calls`, the retrospective gives `autopilot_overturned`, and *Autonomy* gets one line. The approver's `overturned` figure is unchanged. Tests: `test_autonomy_counts_read_each_autopilot_call_by_its_ledger_line`, `test_retro_autonomy_counts_autopilot_overturns`, `test_autonomy_text_names_autopilot_overturns` and `test_autopilot_note_line_copy_matches`. I watched that last one fail against a deliberately broken copy of the regex, then restored it.
5. **The key scan (R16–R18).** New `_code_read_kinds()` labels each key `every run` or `branch`, and `_code_reads()` is now the union of its keys. Each key item gains `read_on`, and *Simplicity* counts the two. Tests: `test_the_scan_tells_every_run_reads_from_branch_reads` and `test_surface_keys_say_when_they_are_read`, both red first. On this repo it labels 18 keys every run and 24 branch.

**Docs:** REFERENCE.md, PROCESS.md (`calls:` for `/sdlc:spec`), and the docstrings in `metrics.py` and `closing.py`. FEATURES.md is unchanged, since it lists no script commands.

**plan.md** now matches the build: the `_shipped_refs()` helper, the function order the registry test requires, the `_key_scan()` cache, the `HAND_FILES` fixture, the new record names and files in `test_modules.py`, and the docs list.

**notes.md** has two open items:
- A hand spec later built by the factory gets no drift. It has a `decision.md`, so `spec_counts()` isn't None and the fallback never runs.
- An autopilot answer containing a path is rewritten in `runs/autopilot.md`, so the person re-ticking the same answer would read as `overturned`.

- PERSON: R7: run the paid `run-cases` for the `spec` skill's case now that its text changed, and check it passes. The maintainer.

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_skills.py tests/test_modules.py tests/test_sdlc.py tests/test_feature_map.py tests/test_registry.py
$ uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
