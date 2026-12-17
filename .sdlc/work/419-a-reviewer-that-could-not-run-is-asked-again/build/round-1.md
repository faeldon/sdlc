I reran the landing suite on its own with no pipe (269 passed); the rest of this report is unchanged.

All 17 requirements are built, and the work is left uncommitted with `HEAD` unchanged. Every named test passes, as do ruff and both acceptance checks. The full gate went green except one test, `test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo`. In a scratch repo, `git commit` failed with "could not parse HEAD". That code is outside this change, the test passed in the earlier full run, and it passes alone, so I read it as a flake under load.

Two things need your attention:
- **I changed one existing test the spec didn't list.** R10 allows only the R1 rewrite, but `test_a_stop_names_its_way` also locked in a bare CHANGES as `rerun`, which R1 reverses. That case now reads `mend`. Its "anything else is rerun" cases use a review that has no build report for its round.
- **The regex isn't called `BUSY_RE`.** That name already belongs to parking's reader, so the line and its regex are `ROOM_LINE` and `ROOM_RE` (D below).

**Slices**
1. **CHANGES with no change line, build round (R1–R3).** The run now stops with way `mend` and resumes that reviewer's own session with the new `## no-change` prompt part, cause `change-lines`. After that it goes to `reask`, then `hand`. The board sees the same problem text the round records.
2. **The same at landing (R4).** `land_reviews()` leaves such a reply out, so it goes `mend` → `reask` → ship-by-hand stop, never `arbitrate`.
3. **Detecting a starved reviewer (R5, R6, R13).**
   - `unrun_reply(calls, reply)` returns `"<k> of <n> commands refused for room"` or None.
   - A call only counts as refused when it exited 75 and its output holds the line `command-run` prints, which both the printer and `ROOM_RE` now take from one constant.
   - `holds()` accepts a reply opening `UNRUN:`.
4. **The record (R7, R9).** `_note_unrun()` keeps `runs/unrun` the way `runs/unrecorded` is kept, vouched before each write. `cmd_agent()` updates it after every reviewer session, and `unrun_replies()` reads it. An unvouched file adds `UNRUN_FORGED`, which stops the run.
5. **The reading (R8, R10, R12).** Listed replies are left out of the round's reviews in `read_rounds()`, `loop_state()` and `land_verdict()`, and each one becomes that role's mendable problem.
6. **The way on (R11).** `agent_hold(whole=True)` skips per-command holds. The mend or reask of a starved reply holds its whole session with no shell-prefix wrapper, and it is told the `## unrun` part, cause `unrun`.
7. **Copies, briefs and docs (R14–R16).** The `factory_records.py` copy is updated, all seven reviewer briefs have the `UNRUN:` paragraph, and `AGENTS.md`, `run_state.py`'s docstring and the README now name `runs/unrun`. Both checks are in `checks.md`.

**Tests added**
- **`tests/test_unrun.py`** (new) covers:
  - 11 stream cases for R5, plus the reason count and the no-stream case.
  - The printed line against `ROOM_RE`, for slots and for memory (R6).
  - All-PASS reviews that are all listed, which give a `mend` stop for each role; a later mend that ran drops its line (R7, R8).
  - A forged note (R9), a session that ran one command (R10), and `UNRUN:` with no refusal in the stream, which goes to the usual `no-verdict` mend (R13).
- **The other suites:**
  - `test_a_bare_changes_is_mended_then_reasked_then_handed` (R2, R3), plus the two new cases in `test_each_mend_cause_comes_from_its_own_stop`.
  - The landing tests `test_a_landing_bare_changes_is_mended_never_arbitrated` (R4) and `test_a_landing_unrun_pass_is_mended_not_counted` (R12).
  - The machine tests `test_an_unrun_mend_holds_its_session_whole` and `test_an_unrun_mend_past_its_wait_spends_nothing` (R11).
  - Golden prompts `mend-no-change` and `mend-unrun`.

**Seen red first:** the R1 rewrite (way was `rerun`), the landing CHANGES test, and all 15 signal tests. I also confirmed the whole-hold test fails when `whole=starved` is replaced with `False`. I wrote the R12 test after its code and never saw it fail. The bare-CHANGES walk test was also written before its code, but I didn't run it until the code was in.

**Runs:** 282 + 8 named tests passed, and the full landing suite passed (269). The full gate ran twice:
- **First run:** two landing tests used a stand-in `_rounds_at_depth()` that gave no `unrun`. I fixed `land_verdict()` to read `unrun_replies()` itself.
- **Second run:** 6427 passed and 1 failed, the retro flake above.

`test_a_direction_told_during_a_review_reads_as_direct_not_stop` fails only inside my own agent session, because of the `SDLC_FACTORY_AGENT_SESSION` marker. It passes with that marker unset.

**Changes to `plan.md`:** it now lists the new `reviewer_told()` and `tests/test_unrun.py`, notes the edited stop-way test, and records that `land_verdict()` reads `unrun_replies()` directly.

**Left in `notes.md`:** `runs/unrun` is not in `WATCHED`, so a builder session could delete it. The board's round counts still show a starved PASS as PASS until it's mended, which the spec puts out of scope.

- DECISION: [default] Name the line and its regex `ROOM_LINE`/`ROOM_RE` rather than the spec's `BUSY_RE`? Going ahead with `ROOM_*` unless told otherwise.
  - OPTION: `ROOM_LINE`/`ROOM_RE` — no clash with parking's existing `BUSY_RE`, which reads a host's `SDLC-BUSY-*` lines; differs from the spec's wording
  - OPTION: rename parking's `BUSY_RE` and take the name — matches the spec; touches `parking.py` and its tests, beyond this change's scope
  - WHY: `BUSY_RE` already exists in `factory.py`, and `parking.py` reads it, for a different line
- FINDING: R10 says the existing suites pass unchanged except the R1 rewrite, but `test_a_stop_names_its_way` also locked in a bare CHANGES as `rerun`, which R1 reverses. I updated that test so it checks R1's rule and still covers "anything else is rerun".
- UNTESTABLE: none

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/419-a-reviewer-that-could-not-run-is-asked-again && uv run --group dev pytest -q tests/test_unrun.py tests/test_prompts.py tests/test_modules.py tests/test_factory_loop.py::test_a_changes_verdict_with_nothing_to_change_stops_the_run tests/test_factory_loop.py::test_a_stop_names_its_way tests/test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop
$ cd <path-to-clone>/.claude/worktrees/419-a-reviewer-that-could-not-run-is-asked-again && uv run --group dev pytest -q tests/test_land.py::test_a_landing_bare_changes_is_mended_never_arbitrated tests/test_land.py::test_a_landing_unrun_pass_is_mended_not_counted tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_machine.py::test_an_unrun_mend_holds_its_session_whole tests/test_machine.py::test_an_unrun_mend_past_its_wait_spends_nothing tests/test_machine.py::test_a_command_past_its_wait_never_runs tests/test_machine.py::test_a_command_past_a_memory_wait_says_memory
$ cd <path-to-clone>/.claude/worktrees/419-a-reviewer-that-could-not-run-is-asked-again && uv run --group dev pytest -q -n 1 tests/test_land.py
$ cd <path-to-clone>/.claude/worktrees/419-a-reviewer-that-could-not-run-is-asked-again && uv run --group dev pytest -q tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
$ cd <path-to-clone>/.claude/worktrees/419-a-reviewer-that-could-not-run-is-asked-again && uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ cd <path-to-clone>/.claude/worktrees/419-a-reviewer-that-could-not-run-is-asked-again && for r in code security test behaviour ui ux docs; do grep -q 'UNRUN:' "plugins/factory/agents/reviewer-$r.md" || exit 1; done
$ cd <path-to-clone>/.claude/worktrees/419-a-reviewer-that-could-not-run-is-asked-again && grep -q 'runs/unrun' AGENTS.md && grep -q 'runs/unrun' plugins/factory/scripts/run_state.py && grep -q 'runs/unrun' plugins/factory/README.md
```
