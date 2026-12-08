I built all 19 requirements for 313, and nothing is committed. A host's base-branch `[cases]` now feeds `cases`, `preflight`, `run-cases`, ship's refusal, the factory's landing and retro's surface. In the plugin's own repo the `evals/` suite runs exactly as before.

I didn't get a full-gate run. I queued one in a gate slot, it was still waiting after more than 11 minutes, and I cancelled it so it wouldn't hold a slot that the factory's own gate will fill anyway. I ran the change's named tests, and ruff, directly instead.

**Slices built** (each test seen failing before its code):
1. **Config (R1, R2):** `[cases]` has `scope` and `run`, both unset by default, and `config` shows them. Setting only one gives the warning `cases.scope and cases.run go together: neither is read`, and neither is read.
2. **The report's host path (R3–R9):**
   - The table is read only from the base branch's config, so a change can't add or edit its own.
   - With a change, `scope` runs once from the change's checkout, `{base}` being the merge base, with a 60s timeout.
   - Anything other than the expected JSON is reported as `unread` with why, never as an empty scope.
   - Without a change, `scope` never runs. `cap_usd` appears in both repos (the plugin's own is 5).
   - Release's cases advice moved into `_release_cases()`, which returns nothing in a host, and `cases` asks `claude --version` only for the plugin's own suite.
3. **Ship (R10):** the cases branch and ship's refusal now apply to a non-empty scope or an `unread` one. When the scope is unread, the refusal says so.
4. **`run-cases` in a host (R11–R15):** a new `_run_host_cases()`:
   - Skips `--full`, an unread scope and an empty scope.
   - Otherwise writes `scope.json` before starting `run` with `{base}` and `{out}`.
   - Trusts only `run`'s last non-empty line, and only if it is a `Skill evals:` note. Exits are read as the spec's table says, and `; run: <folder>` is added when the note lacks one.
   - New `cases_note_lists()` reads the note, pinned to the factory's `read_cases_note()`.
5. **Landing (R16, R17):** a new `_cases_due()` decides when the cases step and signal apply. The cap comes from `preflight`, falling back to $5. The question's ceiling is the sum of each change's cap, and an unread scope shows as a line and a signal. `_case_failures()` already handled a `scope.json` with no verdicts; a test now pins it.
6. **Retro (R18):** the surface uses `sdlc.has_cases()` instead of `_own_repo()`.
7. **Docs (R19):**
   - `REFERENCE.md` gets `[cases]` in the config block, its placeholders, and a new section, *Your own skills' cases*, which says plainly that `scope` is change-editable code run with no prompt.
   - `skills/ship/cases.md` names `cap_usd` instead of $5 and adds the inconclusive-run finding.
   - `AGENTS.md` and the `READ_ONLY` comment now name `preflight` running a host's `scope`; the factory README's *land-check* text says so too.

**Tests added:**
- `tests/test_host_cases.py` (new, 40 tests): R2–R15 and R19, using a neutral fake runner run through `sh`.
- `test_config_resolution.py`: R1 and R2.
- `test_land.py`: R16 and R17, 3 tests.
- `test_surface.py`: R18, 3 cases.

**Departures from `plan.md`, now written into it:**
- **New test file:** the host tests live in their own file rather than `test_evals.py`, whose `portable` mark would send `sh`-based tests to CI's Windows job.
- **R3 read as "no host command":** reading the base branch's config is itself a `git` call, so the spy allows `git` and nothing else.
- **Two existing tests changed:** in `test_retro.py` and `test_surface.py`, the stand-in for the plugin's own repo now also creates `evals/`, because `has_cases()` asks for it.
- **`.sdlc/setup.json` re-recorded:** the spec said no record was needed, but the gate's drift check counts config keys. That's the decision below.

**Results:** the named run passed 1184 tests and the landing tests 169; ruff check and format check are clean.

**`notes.md`:** nothing left.

- DECISION: [default] Re-record `.sdlc/setup.json` for the two new `cases.*` keys, though the spec said no `sdlc.py record` was needed? Going ahead with the re-record.
  - OPTION: re-record — the gate's drift check (`test_this_repos_setup_record_is_current`) passes; `setup.json` gains two key names
  - OPTION: leave it — matches the spec's wording; the gate stays red on `cases.scope (new)` and `cases.run (new)`
  - WHY: AGENTS.md requires `sdlc.py drift` to report nothing, and `drift` counts config keys, not just `defaults/`

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 8 tests/test_host_cases.py tests/test_config_resolution.py tests/test_surface.py tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills tests/test_evals.py tests/test_findings.py tests/test_factory_depth.py tests/test_defaults.py tests/test_feature_map.py tests/test_skills.py tests/test_modules.py tests/test_windows.py
$ uv run --group dev pytest -q -n 8 tests/test_land.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py record && git diff --stat .sdlc/setup.json

I've fixed the one failure in the round 1 gate. Everything else in that run passed: 5125 tests, with 30 skipped.

**What failed:** `tests/test_registry.py::test_each_command_sits_beside_its_handler[sdlc]`. That test requires each command's handler to be followed directly by its adapter in `scripts/sdlc.py`. I had put the new `_run_host_cases()` between `cmd_run_cases()` and `cli_run_cases()`, which broke that order.

**Fix:** I moved `_run_host_cases()` so it sits just above `cmd_run_cases()`. Only its position changed; the code is the same.

**Tests run:** the registry test, the host-cases tests and the evals tests (113 passed), plus ruff check on `scripts/sdlc.py`. I didn't run the whole suite; the gate runs it again on this build.

Nothing in `plan.md` or `notes.md` changed, and I have no new decisions to raise.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 8 tests/test_registry.py tests/test_host_cases.py tests/test_evals.py
$ uv run --group dev ruff format scripts/sdlc.py && uv run --group dev ruff check scripts/sdlc.py
