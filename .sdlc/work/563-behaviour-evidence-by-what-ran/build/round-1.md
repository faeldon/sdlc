## Build report: round 1, 563

A behaviour check is now judged by its vouched evidence record alone, and how it writes its citations can no longer stop it. Replaying history's 661 behaviour replies through the new judge gave no problems, and 560's and 561's list-item replies now pass. The builder's and resolver's evidence is judged as before: their tests that I touched were only moved to the builder's path, and the builder's list-item reply still stops.

**Slices built**
1. **The judge.** In `evidence.py`, `_judged()` has a branch for the behaviour role, placed after the existing checks for a missing, unvouched or unrecorded record (those still stop it). The reply passes when the latest `## Run` of its record holds a call with an exit. Otherwise it gets one problem, `RAN_NOTHING` ("its session ran no command"). Refused calls have no exit, so they never count. The reply's lines are never parsed, so a behaviour check gives no never-ran finding either. The now-unreachable behaviour branch in `_wrong()` is removed, and the docstring is updated.
2. **The mend.** In `factory.py`, `MEND_MARKERS` maps `RAN_NOTHING` to the existing `no-evidence` cause, so `MEND_CAUSE_NAMES` is unchanged. `evidence_mend()` sends a new part of `prompts/mend.md`, `behaviour-evidence`, for any reply under `reviews/`. It says the script checks only that its session's record holds a command that started and gave an exit, and asks for no citation. It is declared in `PROMPT_PARTS`, and the three recorded behaviour mend prompts are re-recorded.
3. **Prompt and docs.**
   - `agents/reviewer-behaviour.md` now asks for `## Evidence` in prose, with no `$ ` syntax. The "never as a `$ ` line" sentence by the gate record is gone with it.
   - The factory README's *Shown, not said* and the build skill's Step 1 line are corrected; I tightened my wording there to keep the skill under its byte budget.
   - The REFERENCE line on mend causes is still accurate, so I left it.

**Tests added**
- `test_a_behaviour_check_is_judged_by_its_record_alone`: list-item citations, no `## Evidence` at all, and a citation that never ran all pass; the latest run decides; a builder's list-item reply still stops.
- `test_a_behaviour_check_that_ran_nothing_stops`: an empty run, only refused calls, only calls with no exit, or a latest run with none of them all stop with `RAN_NOTHING`, with cause `no-evidence`. A missing or forged record still stops naming the record.
- `test_560_and_561_behaviour_checks_pass`: 560's and 561's round-1 replies and records, copied into `tests/fixtures/`, give no problem.
- `test_a_behaviour_mend_says_what_the_script_checks`: covers a build round and a landing round, and checks the builder's mend is unchanged.

**Existing tests changed**
- About 13 matcher tests in `test_evidence_record.py` used the behaviour role only so exits would be ignored. I moved them to the builder's judge, whose matching is unchanged, with a `_matched()` helper (no never-ran problem).
- Tests that stopped a behaviour check for a missing `## Evidence` now record a session that ran nothing (`_recorded()`): `_spent`, the mixed-stop test, `test_a_stop_names_its_way`, and `test_the_behaviour_check_owes_evidence_too`.
- The never-ran record tests and the `read-cited` cause now use a builder report.
- The landing reask's cause becomes `no-evidence`.
- The prompt pins in `test_evidence_record.py`, `test_factory_depth.py` and `test_skills.py` now pin the behaviour check to prose with no citation syntax.

**Each requirement's broken run** (each break made with Edit, run by name, red on its assertion, then restored and green again)
- **Ran nothing stops:** checking any call in the latest run instead of one with an exit → `test_a_behaviour_check_that_ran_nothing_stops` went red on the run of only refused calls.
- **Latest run decides:** judging run 1 instead of the latest → both new judge tests went red: the earlier-empty-then-ran case and the ran-then-refused case.
- **Mend cause:** removing the `RAN_NOTHING` marker → the same test went red, `['no-record'] == ['no-evidence']`.
- **Mend words:** pointing the `reviews/` branch elsewhere → `test_a_behaviour_mend_says_what_the_script_checks` went red on the old "Run each command named again" text.
- **Prompt:** putting `$ <command>` back into the Evidence paragraph → `test_the_evidence_prompts_ask_for_citations` went red.
- **Record alone passes, and the replay:** before the branch existed, `test_560_and_561_behaviour_checks_pass` failed on its assertion ("`## Evidence` cites no command") and `test_a_behaviour_check_is_judged_by_its_record_alone` failed too.
- **Builder unchanged:** proved by its existing tests, which I didn't edit, and the builder assertion in the first new test.

**History replay:** `/tmp/563-replay/replay.py` (outside the repo) took every `*.behaviour.evidence.md` ever added in history with its reply, treated each as vouched as it was when written, and judged it: 661 judged, 661 passed, none flagged though its session ran.

**Named runs:** 955 passed across the evidence, depth, skills, prompts and factory-docs files; 37 passed across the converted agent, loop and land tests; 373 passed (1 skipped) across train, patch lifecycle and register landing. Ruff check and format are clean on every changed Python file.

**`plan.md`:** I wrote it first, then updated it to say how the latest run is read and that the mend branches in `evidence_mend()`. It also now lists the build skill and the re-recorded prompts.

**`notes.md`:**
- `- [ ]` `_wrong()` keeps a `role` parameter it no longer reads; drop it along with its one caller.
- `- [ ]` `EVIDENCE_NOTE`, the header of every new record, still says a reply "cites commands", which is now true only for the builder and the resolver.

**Doc lists checked:** `git grep` across README, `docs/`, the factory skills, agents and prompts for the old prompt phrase, behaviour citation wording and mend part lists. The two places that restated it are fixed (factory README, build skill). The new mend part is declared in `PROMPT_PARTS`, its one list.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py tests/test_factory_docs.py
$ uv run --group dev pytest -q -p no:xdist tests/test_factory_agent.py tests/test_factory_loop.py tests/test_land.py -k "spent or mixed_stop or names_a_reask or mend_cause or never_ran or stop_names_its_way or landing_mend_records"
$ uv run --quiet --group dev python -I /tmp/563-replay/replay.py <path-to-clone>/.claude/worktrees/563-behaviour-evidence-by-what-ran
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_loop.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_loop.py tests/test_land.py tests/test_skills.py
```

## Gate fix: round 1, 563

I fixed the one failure in the round 1 gate. `tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding` flagged a write at `_judged:695` that names no `newline=`. That helper became part of the check's scope when my new portable tests started calling it; the check requires every write a portable test reaches to name its line ending, so the test would hold on Windows. The other 8,628 tests passed.

**What changed:** I added `newline="\n"` to three writes in `tests/test_evidence_record.py`:
- the reply write in `_judged()`, the one the gate flagged;
- the same write in `_streamed()`;
- the forged record write in `test_a_behaviour_check_that_ran_nothing_stops`.

No code outside the tests changed, and `plan.md` and `notes.md` are unchanged.

**Runs:** `tests/test_windows.py` together with `tests/test_evidence_record.py` gave 453 passed. Ruff check and format are clean on the edited file.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_windows.py tests/test_evidence_record.py
$ uv run --group dev ruff check tests/test_evidence_record.py && uv run --group dev ruff format --check tests/test_evidence_record.py
```
