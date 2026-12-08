VERDICT: PASS

## Notes

I found nothing Critical or High. One part of the change tightens a control and the other changes only a figure the retrospective reports, so neither opens anything a person could exploit.

**Trust boundaries the diff touches**

- **Who ran an `accept` attempt.** `_accept_by()` writes a `By: train` or `By: autopilot` line based on the loop marker in the process environment (`loop_marker()`).
  - **Where the marker comes from:** `take_markers()` takes it out of `os.environ` as `factory.py` starts, and only `loop_env()` puts it back, for a loop's own children. So a host command, a git hook or an agent never inherits it by accident.
  - **What it can reach:** a same-user process that sets the variable on purpose can label its own attempt as the loop's. That only takes the attempt out of the `accept_stops` count. The verdict is unaffected: `_accept_state()` and `checks_clearance()` never read a `By:` line. I grepped every reader of `By:` in `factory.py`, `landing.py` and `scripts/`, and the only other ones are for `findings.md`, a different record. This is the same "guard against accident, not a boundary against a same-user process" stance AGENTS.md states for `AUTOPILOT_RUN_ENV`. In STRIDE terms it can fake a metric and nothing more: no elevation of privilege and no bypassed control.
- **Readiness to land (`landing.py`, a `[review] sensitive` path).**
  - **The gap it closes:** before this change, a person's `land --by person` rerun after a refused commit could commit a change whose `checks.md` had been edited after its checks passed. That was a real gap in the "checks passed on the change as it stands" control.
  - **What changed:** `_land_readiness()` now adds `accept` when `factory._commit_failed()` is true, and the `_commit_failed` branch of `cmd_land()` refuses with `ACCEPT_FIRST` before `_ship_args`/ship runs. That branch used to commit unconditionally.
  - **Stage `test` is the same as before:** the `impact is None` refusal and the `cases` requirement still apply only at `stage: test`, and the accept condition there is unchanged.
  - **Nothing in the landing is loosened.** `by == "auto"` is still refused on any signal before this point. The refusal text is the same wording, moved into a constant.
- **No new input, shell call, path, secret or dependency.** `ACCEPT_FIRST.format(id=…)` takes the change number from the folder name, which is shown to the person and never run.

**Medium, Low and Info**

- Low: `_accept_by()` trusts the marker without checking that the loop's lock is held. `autopilot_running()` does check it. A stale marker only mislabels a metric, so this is not worth a CHANGE.

  - NIT: plugins/factory/scripts/factory.py:8510: `_accept_by()` labels an attempt by the env marker alone, unlike `autopilot_running()`, which also checks the lock is held; a docstring line saying the label is self-reported and only counted, never trusted for a verdict, would stop a later reader from leaning on it {docs S low}

**What is done well**

- The writer adds the label and the reader doesn't guess, as the intent asked.
- The `factory_records.py` copies are pinned in `tests/test_modules.py` (`TRAIN_BY` and `AUTOPILOT_BY` are added to both `RECORD_NAMES` and the pins test).
- The new refused-commit test edits `checks.md` after the refusal. It asserts nothing is committed until `accept` passes, then that exactly one commit lands.

**What I checked**

- Read `intent.md` and the full diff for `factory.py`, `landing.py`, `factory_records.py`, `REFERENCE.md`, `test_modules.py` and `test_land.py`.
- Read `take_markers()`, `loop_marker()` and `loop_env()`, and grepped every `By:` reader.
- Read `build/round-1.gate.md`: attempt 1 failed (1 failed, 5191 passed). Attempt 2 passed, so the gate's header is `GATE: PASS`. I didn't run the gate myself.
