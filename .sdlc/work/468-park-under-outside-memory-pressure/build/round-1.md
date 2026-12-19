I've built all 19 requirements of 468, uncommitted, with `plan.md` written first. The full gate passes: 7251 passed, 69 skipped, ruff clean, both plugin manifests valid. HEAD is still `b737bd66`.

I wrote and ran slices 3 to 5 red first, each failing for the expected reason. In slices 1–2 I wrote the tests and the code before running anything, so I never saw those tests fail. They would have failed because the functions didn't exist yet. R13's mend count, R16 and R17 passed as soon as I wrote them, because the code already behaved that way.

**Slices built**
1. **What the reading can tell (R1, R2, R5).** `processes_of()` reads `ps` output, `memory_split()` works out the factory's own share and the largest process outside it, and `outside_pressure()` is the one rule that decides. All three are pure and marked `portable`. `processes_of()` splits on `\n` only, because `splitlines()` breaks a name at a `\x85` character.
2. **The reading itself (R3, R4).** `_busy()` now writes its pid into its lock once it holds it. `_factory_roots()` collects the pids of live holds and live busy locks. `process_list()` runs `ps` on macOS and Linux only. Under pressure alone, `_read_memory()` adds `mem_own` and `mem_outside` to the reading and keeps a copy in `_LAST_READING`.
3. **The agent park (R6–R9).** `agent`, for a `TASK_STEP` task, reads memory once before its hold. Under outside pressure it starts no session, writes a vouched `PARKED: agent` record atomically (`parking._agent_busy()`), prints `parked` and exits 0. A session that does start removes an agent park (`drop_agent_park()`) and never a gate's. `run_state` reads an agent park once the next step is chosen: `parked` until the retry, the step itself after it, a `parked` stop past the deadline, and stale otherwise.
4. **A session already running (R11–R13).** When a command's memory wait runs out under outside pressure, `command-run`'s give-up line now says "memory held outside the factory" (a third `ROOM_WHAT` value). `unrun_reply()` marks the reply when every refused call says that. Such a reviewer gets one fresh review, recorded as `<role> <round> outside` in `runs/mended` and removed again if the session fails. `loop_state()` also removes the problem that `read_rounds()` raises for that reply.
5. **Showing the cause (R10, R14, R15, R19).** `factory_records.py` gets its copies of `PARKED_RE`, `OUTSIDE_BUSY` and `PROCESS_NAME_CUT`, and `read_reading()` keeps the two new fields. `park_line()` handles the agent park, and a new `culprit_line()` gives `status` its line. The board shows the same words in an `m-culprit` span. The board's `.flag` class is renamed `.reg-problem` and `.deploy-failed`.
6. **Autopilot, skill and docs (R16–R18).** The build `SKILL.md` now says an `agent` printing `parked` started no session. The docs are updated, and `checks.md` holds R18's and R19's checks.

**Other test changes**
- `test_gate_queue.py`'s reading tables now expect the two new keys as None.
- The guards' lists of named exceptions take the new names: `PARKING_NAMES` gets `_agent_busy` and `drop_agent_park`; `OWN_ENV` and `NO_REF_MOVES` get `process_list`; `in_process.EXEMPT` gets `_LAST_READING`.
- R14's tests are in `tests/test_sdlc.py`, as the spec names.

**What changed in `plan.md`:** the Tests section now lists the actual test names, and the file list includes the guard and table updates.

**`notes.md`** has three unticked lines, none of them bugs:
- Autopilot still runs `snapshot` after a parked agent. It writes nothing that lasts, since the next build snapshots over it.
- A gate attempt that isn't busy removes any park file, an agent's included. The two can't both be live.
- Reviewers starting together can remove a sibling's agent park. The next `verdicts` re-reads memory, so nothing is lost.

- DECISION: [default] An agent park meets a step chosen as a `stop` and is left in place, neither applied nor called stale. Going ahead with that unless told otherwise.
  - OPTION: leave it at a stop — a mend stop starts a session, so removing the park there could lose a live one
  - OPTION: call it stale at every stop — fewer leftover files; could drop a park in front of a mend
  - WHY: R8 calls a park stale only in front of a step that starts no session, and a `mend` stop starts one
- DECISION: [default] R12's case "a 75 with no line" is a session whose only call exits 75 with no room line, which is never unrun, so it gets no reason and no mark. Going ahead with that unless told otherwise.
  - OPTION: a bare-75 session alone — matches today's rule that a 75 without the line is the command's own exit
  - OPTION: outside plus a bare 75 with an `UNRUN:` reply — that would be marked, since every refused call says outside
  - WHY: R12 says only the all-outside case gets the mark, and the second reading would give it to another case

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 468
$ uv run --group dev ruff format --check . && uv run --group dev ruff check .
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_park.py tests/test_unrun.py
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py tests/test_sdlc.py tests/test_board.py tests/test_metrics.py tests/test_autopilot.py -k "processes_of or memory_split or outside_pressure or factory_roots or pid_write or take_holds or reads_no_processes or keeps_the_split or failed_process_list or process_list or culprit or agent_park_reads or read_reading_keeps or outside_rerun_line or process_names or parked_agent"
$ sh /tmp/468-check-1.sh
$ sh /tmp/468-check-2.sh
```
