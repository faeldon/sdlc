I couldn't recover the old report, so this one was rebuilt from the worktree. I ran every command it cites again, and all of them pass. The old report could not be read because it held two reports joined together, and its last line asserted that the setup-record test would fail. That test now passes, because `.sdlc/setup.json` was re-recorded after the guide edit (the answer to D2). Nothing was built or changed in this session. Nothing is committed and the register is untouched.

**Slices built**
1. **Snapshot without a session (R1–R3, R7).** `sdlc.py harness` writes `.sdlc/reports/harness-<date>.json` in the main checkout.
   - `_reports_dir()` makes the reports folder, which ignores itself; `_case_run_dir()` now uses it too.
   - `_plugin_rows()` is now the one reader of `claude plugin list --json`, and `plugin_installs()` filters its rows as before.
   - `help_parts()` reads the `--help` blocks. A part it can't read is null, with the reason.
   - With no `claude` on `PATH` it writes nothing and exits 1.
2. **The paid probe (R4–R6).** Only `--probe` makes it: one `claude -p` call, run from a scratch directory with a timeout. It keeps the built-in tools, commands and agents and reads nothing else from the event. A plain rerun on the same day keeps that day's probe results.
3. **The diff (R9–R10).** `harness_figures()` reads only the snapshot files and gives `retro` its `harness` part. A snapshot it can't read is skipped and listed in `problems`.
4. **Overlaps and wraps (R12–R14).** `overlap_markers()` reads the markers in `docs/FEATURES.md`.
   - For each built-in that is present and marked `unevaluated`, it proposes an evaluate seed, unless a register entry already has its `Evaluates:` line.
   - Each wrap is listed with `elsewhere: unmeasured`.
   - A host repo gets the diff but no overlaps.
5. **Report line (R11).** A *What Claude Code offers* line now follows *What changed underneath*, in both report layouts.
6. **Docs (R15–R18).**
   - `docs/FEATURES.md`: the marker grammar, two new entries and the first markers.
   - `docs/REFERENCE.md`, `AGENTS.md`, and the stance in `guide/process.md`.
   - `skills/retro/SKILL.md`: Step 0, the direction pass and Step 7.
   - Four sections in `checks.md`, and `.sdlc/setup.json` re-recorded for the guide edit.

**Tests added**
- **`tests/test_harness.py`:** 13 tests covering R1–R9 and R19. They use a stand-in `claude` and a `--help` output recorded from the real CLI.
  - The probe tests read `tests/fixtures/harness-init.jsonl`. It is the person's recorded init event, given as a direction, with every id, path, MCP server, plugin row and plugin-prefixed name made neutral.
  - These tests failed first, because `cmd_harness` didn't exist yet.
- **`tests/test_retro.py`:** 11 tests covering R9–R11 and R13–R14. `test_an_overlap_already_seeded_is_not_proposed_again` proves that the `Evaluates:` key line stops a second proposal.
- **`tests/test_feature_map.py::test_every_overlap_marker_parses`** covers R12.
- **`tests/test_skills.py::test_no_skill_or_gate_runs_harness`** covers R8. This guard passed as soon as I wrote it, so I never saw it fail.

**Runs this session**
- The 13 touched or related test files: 1312 passed.
- `test_retro.py`: 366 passed.
- The R13 test plus `tests/test_defaults.py`: 130 passed, including `test_this_repos_setup_record_is_current`.
- `ruff check` and `ruff format --check` are clean.
- All four `checks.md` sections exit 0.
- I did not run the full gate this session; the factory's gate will run it.

**R2:** adding `Evaluates` to `BODY_KEYS` (at `scripts/sdlc.py:206`) is D1's default, built in the first pass, and R2 settles it. R13 already needs the line read as a key, so it adds no scope.

**What changed in `plan.md`:** nothing this session. Its departures section already records these:
- `Evaluates` is added to `BODY_KEYS`.
- `harness_figures()` returns `(figures, problems)` and adds a `probed` key.
- The probe reads its output after the process ends, not while it runs.
- The `test_retro.py` tests aren't marked `portable`, because that file's helpers fail `test_windows`. A portable test was added to `test_harness.py` instead.
- The `record` step.

**Left for review**
- The fixture's session shows no `ship` or `steward` command, so those markers will read `present: false`. Check their spelling after the first real probe.
- I didn't run `sdlc.py harness` for real, because it writes into the main checkout. The stand-in tests cover it.
- `notes.md`: nothing left.
- **Decisions raised:** none new this session.

```
- PERSON: run `uv run --quiet --script scripts/sdlc.py harness --probe` (one paid call), check `session` holds tools, commands and agents with no `:` or `mcp__` names and no path, and compare R18's marker names with them, the maintainer
```

## Evidence

```
$ uv run --group dev pytest -q tests/test_harness.py tests/test_feature_map.py tests/test_windows.py tests/test_skills.py tests/test_surface.py tests/test_registry.py tests/test_readiness.py tests/test_evals.py tests/test_update.py tests/test_retro_hosts.py tests/test_nothing_local.py tests/test_modules.py tests/test_guard.py
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_retro.py
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ python3 -I /tmp/h431/runchecks2.py
$ uv run --group dev pytest -q tests/test_retro.py::test_an_overlap_already_seeded_is_not_proposed_again tests/test_defaults.py
```
