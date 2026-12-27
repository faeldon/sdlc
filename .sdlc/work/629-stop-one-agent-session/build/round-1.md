I built change 629: `factory.py stop <NNN> [--role]` stops one running agent session. The person then reruns the stopped step with `factory.py rerun`, behind the build question's yes. Everything is uncommitted.

The full gate passed on the remote mirror. The mirror warned that its GitHub Actions budget runs out today (2026-12-27), so the next round's gate will probably fall back to this machine.

## Slices built

1. **Ending a session.** `_claude()` used to run `claude` with `subprocess.run`. It now runs it through a new `_session()`, which starts the child with `Popen` and checks every second (`STOP_POLL`) whether a stop request has appeared. Each `agent` writes a session record beside its busy lock and clears it on exit (R2).
   - On a request it sends SIGINT and kills the child if it hasn't ended within 10s (`STOP_GRACE`). On Windows it calls `terminate()`.
   - The stopped run exits 130 with "stopped by the person" (R11). The 60-minute timeout still applies (R12).
   - `_session()` clears the git memo before the child starts and again once it ends.
   - The figures in the stream are still counted: by usage per message id when the stream holds no result (`_stopped_figures`). The run writes a cost row marked `"stopped": true`, with a null cost when there is no result (R3).
2. **`cmd_stop`.**
   - It refuses:
     - inside an agent's session;
     - under autopilot;
     - when no session is running;
     - when the named role isn't running;
     - when several sessions run and no `--role` is given;
     - for a landing task, pointing at `train --cancel`;
     - for a patch round.
   - Only sessions whose busy lock is still alive count (R8, R9).
   - Otherwise it writes the request and waits up to 30s (`STOP_WAIT`) for the lock to go. If the session hasn't ended, it says the request stands (R1).
   - It starts and signals no process (R10).
   - `_busy` removes a dead token's session and stop files (R14).
3. **What the stop leaves.** When a session at `stage: build` is stopped, `person_stop()` writes a vouched `runs/stopped-by-person.md` (R4).
   - `run_state.person_stop_problems` makes the change's way `rerun` (R5).
   - `start` gives `stopped`, and the build question names the stopped step (R6).
   - `factory.py rerun` spends the record with a vouched `RERUN:` line. It refuses autopilot, a missing record, an unvouched record and one already spent (R7).
4. **Skill and docs.**
   - `build/SKILL.md` grants `factory.py rerun *` and nothing for stop.
   - `rerun.md` spends the stop after the yes.
   - `words.md` gains "Words to stop a change's agent" (R13, R15).
   - The factory README covers stop and rerun in *Mechanism*, *Autopilot*, the runs listing and the loop states (R16).
   - `autopilot.py`'s docstring says autopilot never spends the person's stop.

## Tests added

`tests/test_factory_stop.py` has 17 tests covering R1–R12 and R14. They use a stand-in `claude` and a sleeping child, and as of R10 they also scan the code: no `getpid`, `kill` or `subprocess` call reachable from `cmd_stop`. `test_skills.py::test_no_skill_grants_the_stop` covers R13. `checks.md` holds two acceptance checks, for R15 and R16.

Existing tests that stubbed `subprocess.run` for `claude` (about 32) now go through `factory_helpers.session_through_run` (autouse in `test_machine` and `test_autopilot`) or patch `_session` directly (`test_factory_agent`).

## Proving each test can fail

Each break was made with Edit, the named test went red on its assertion, then the code was put back with Edit and the test went green again.

- R1: set the stop request to None; the stop test went red with `ended` False after 30s.
- R2: stopped unlinking the session record; the cleanup test went red on the leftover session files.
- R3:
  - removed the per-message-id dedupe; the figures test went red, (6, 20) against (4, 14);
  - made the row depend on `if figures:` alone; the row test went red, 2 rows against 3.
- R4: removed the stage check in `person_stop`; the plan-stage test went red because the record was written.
- R5: dropped `person_stop_problems` from `loop_state`; the verdicts test went red, ('review', None) against ('stop', 'rerun').
- R6: forced `out["stopped"] = None`; the start test went red, None against the record.
- R7: removed the already-spent check; the rerun test went red because rerun exited 0.
- R8: removed `_ticket_alive` from `_live_sessions`; the dead-lock test went red because the dead record was taken as live.
- R9: removed the role filter; the `--role` test went red, refused with "2 sessions".
- R10: added `os.getpid()` to `cmd_stop`; the scan went red on it.
- R11: flipped the stop check in `_session`; the end test went red on elapsed time. The Windows `terminate()` branch can't run here; the existing `test_windows` checks cover it.
- R12: disabled the timeout check; the timeout test went red on elapsed time.
- R13: added a stop rule to `SKILL.md`; `test_no_skill_grants_the_stop` went red.
- R14: emptied the sweep's glob tuple; the sweep test went red: "a dead token's files stayed".
- R15 (`checks.md`): removed the phrase from `words.md`; check 1 exited 1.
- R16 (`checks.md`): removed "never" from the README line; check 2 exited 1.

## Tests run

- `tests/test_factory_stop.py`: 17 passed.
- `tests/test_git_reads.py` + `tests/test_factory_stop.py`: 34 passed.
- `tests/test_stage_lifecycle.py`, `tests/test_land.py`, `tests/test_modules.py` (`-k "stage or module_cache or child or module"`): 265 passed.
- Before the last edits: `test_skills.py` 709 passed; the modules, agent, skills and stop tests 1113 passed; the Windows, loop and spike tests 675 passed.
- The full gate passed.

## Other notes

- `plan.md` was filled: files to change, work order, tests, rollback. No `notes.md`.
- Docs lists: the grep below finds `runs/stopped-by-person.md`, `factory.py stop` and `factory.py rerun` in the README's *Mechanism*, *Autopilot* and runs listing. The `stop` row of the loop states says a stopped session's rerun runs that step again. `docs/REFERENCE.md` lists the commands that write `runs/owed.md`; neither `stop` nor `rerun` writes it, so it needed no edit.
- The dev server's own `STOP_GRACE = 5` was renamed `SERVE_GRACE`, so the spec's name is free.
- An `accept` run I made wrote `build/land-accept.md`, which is a landing record; I removed it and its empty `build/` folder, and ran the checks by hand instead.
- The diff touches `autopilot.py`, a sensitive path, so I wrote no SKIP REVIEW lines.

- DECISION: [default: spec] I read R10's "runs no subprocess" as: `stop` starts and signals no process of its own. Its git reads through `_git_call` (in `find_change` and `_slot_dir`) stay, and the R10 scan exempts them. Going ahead unless told otherwise.
  - OPTION: exempt the git reads — `stop` still never touches a session's process; the scan has one named exemption
  - OPTION: no git read at all — R10 read word for word; `stop` would need its own way to find a change and its slot
  - WHY: R10 is about `stop` never reaching into a session; finding the change by git is reading, not running anything
- DECISION: [default: policy] I raised `FACTORY_BUDGETS["build"]` from 31,500 to 31,700 for the `rerun` rule and the `stopped` pointers, rather than trimming other guarded prose in the skill. Going ahead unless told otherwise.
  - OPTION: raise it by 200 — every pointer stays; the skill grows slightly
  - OPTION: trim other prose to fit — the budget holds; guarded text gets rewritten for an unrelated change
  - WHY: the extra text is one rule and two words in existing pointers, all this change needs
- PERSON: the paid run from the spec's Verification, done by the maintainer: stop a real builder mid-session and confirm it ends within about 15s, leaves no orphan child process and writes a stopped cost row. Also see whether `claude -p` writes a result after SIGINT.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff format --check .
$ uv run --group dev ruff check .
$ uv run --group dev pytest -q -n 1 tests/test_factory_stop.py
$ uv run --group dev pytest -q -n 1 tests/test_stage_lifecycle.py tests/test_land.py tests/test_modules.py -k "stage or module_cache or child or module"
$ sh /tmp/629-check-1.sh
$ sh /tmp/629-check-2.sh
$ git grep -n -e "stopped-by-person" -e "factory.py stop" -e "factory.py rerun" -- README.md docs plugins/factory/README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 629
```
