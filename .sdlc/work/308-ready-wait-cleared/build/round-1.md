I rewrote the report without the full-gate result. The script couldn't accept my run of `factory.py check 308`: it waited for a gate slot past the 600-second foreground limit and finished in the background, so it never recorded an exit. The script's own gate runs on this build next. Everything claimed below rests on the named test runs in the Evidence section, all run in the foreground and all passing.

**Slices built (R1–R13), each test seen failing for the expected reason first:**
1. **Splitting the wait (R1, R2).** `metrics.ready_split()` divides "ready and waiting" into five causes: checks, asked, train, slot and rest. A moment two causes share counts once, for the first in that order, and the slot time is capped at what's left. The `Sdlc-Lead` line gets five `wait_*` fields after `ready_wait=`. `wait_rest` is whatever minutes the other four leave, so the five always add up to `ready_wait`.
2. **Train log (R4).** `train --begin` logs when a train starts, and its end (`done` or `--stop`) logs it again with the end time. Both go to `sdlc-factory-trains.jsonl` in the git common dir. Core reads that log and the new `runs/ready-waits.jsonl` only through `factory_records`, under the factory's names, and a test pins them.
3. **Close writes the split (R3)** only for a factory change with a ready mark and transcript events. A hand-built change, or one with no events, gets no `wait_*` fields.
4. **Retrospective (R5).** It adds each cause's share (`ready_causes`) and one sentence in the report.
5. **A pass recorded during the build stays valid at `stage: test` (R6).**
6. **`precheck` (R7).**
   - It runs a change's acceptance checks only when every command is on the read-only list.
   - Otherwise it runs nothing and records a "held" attempt saying why, which no reader takes for a pass or fail.
   - It never records a landing step, and shares `accept`'s record writer.
   - It lives in `landing.py`, because the read-only helpers it calls must stay there.
7. **The loop (R8).** `verdicts` names `precheck` before `handback`, and the step is in `STEPS` and the README's table.
8. **Build skill and question (R9).** The build question now says the checks run before `stage: test`, and the build skill has the new step.
9. **Autopilot (R10).** It takes `precheck` as a normal step, and `land_batch()` skips `accept` for a change that already passed.
10. **The landing (R11, R12).** Checks show `passed`, and the question says "passed as shown, and run again as stacked" when every change with checks passed. A failed, held or stale record lands exactly as today.
11. **Docs (R13).** The metrics docstring, REFERENCE.md *Metrics*, AGENTS.md, the factory README and FEATURES.md are updated.

**Tests added:** all the tests the spec names, across `test_metrics.py`, `test_archive.py`, `test_retro.py`, `test_train.py`, `test_land.py`, `test_factory_loop.py`, `test_factory_depth.py`, `test_autopilot.py` and `test_modules.py`. The R12 test covers four cases: failed, held, stale build and edited `checks.md`.

**Bugs I caught on the way:**
- `ready_split` first counted a moment twice where the checks and the person's question overlapped. A three-way overlap test exposed it, and it now merges them first.
- `train_spans` first merged two trains begun in the same second. It now pairs each end with its start in order.
- A full gate run I made earlier caught two failures, both now fixed. `cli_accept` had drifted away from `cmd_accept`, which a test requires. And an existing factory-change test now also gets the split, which is correct under R3; its old figures still match, and I added the split to its assertions.

**Existing tests changed to match the new behaviour:**
- `test_factory_depth.py` and `test_skills.py` quote the build question word for word, so they gain the new clause.
- A `test_land.py` land-check assertion now expects the `passed` field.
- `test_retro.py`'s exact lead-view dict now includes `ready_causes: {}`.

**`plan.md`:** updated where the build differed. Close reads the git common dir through core's `_ledger_dir()`, because `_slot_dir()` exists only in the factory, and `cmd_precheck` sits in `landing.py`. Nothing went into `notes.md`, and there's no `checks.md` because every requirement has a test.

- UNTESTABLE: none

- DECISION: [default] Run a change's acceptance checks during the build using the read-only list alone, autopilot's standard. Going ahead with that unless told otherwise.
  - OPTION: the read-only list alone — no extra cost; a check off the list waits for the landing, as today
  - OPTION: the read-only list plus the approver's judgement — safer against a harmless-looking command; one more paid session per change, and a new step for autopilot
  - WHY: the spec's design default; `accept` itself stays never pre-approved
- DECISION: [default] Count every question naming the change while it waits as `asked`, including `decide` questions at `stage: test`, not only the landing's yes. Going ahead with that unless told otherwise.
  - OPTION: every question naming the change — uses the answer events close already reads; can't tell which skill asked
  - OPTION: the landing's yes alone — a cleaner figure; needs metrics to read which skill asked, a change to how transcripts are parsed that should be pinned with a real transcript
  - WHY: both are the person's answer, and the events don't say which skill asked
- DECISION: [default] Keep land-check's "acceptance checks to run: n" risk signal as it is when those checks already passed, so a batch with checks still never approves itself. Going ahead with that unless told otherwise.
  - OPTION: keep the signal — the person still sees and approves every change with checks; its wording overstates what is left to run
  - OPTION: drop it when the checks passed — such a batch could approve itself; agent-written checks would land with no person's yes
  - WHY: the spec leaves the signals unchanged, and loosening auto-landing is the person's call

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py tests/test_factory_loop.py tests/test_factory_depth.py tests/test_factory_park.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_skills.py tests/test_registry.py
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py::test_train_begin_and_end_are_logged tests/test_autopilot.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
