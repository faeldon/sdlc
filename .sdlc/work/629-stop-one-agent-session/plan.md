---
id: 629
slug: stop-one-agent-session
kind: plan
created: 2026-12-27
updated: 2026-12-27
---

# 629 — Stop one running agent session · plan

> The builder's plan for round 1, kept short: the spec is what the reviewers check against.

## Files to change

- `plugins/factory/scripts/factory.py`: `_session()` (the polled `Popen`), `_end_child()`,
  `_stopped_figures()`; `_busy()`'s token and sweep, `_session_files()`, `_live_sessions()`,
  `cmd_stop`; `person_stop()`, `read_person_stop()`, `cmd_rerun`; `start_stopped()` and the
  build question's opening; `cmd_agent()`'s session record and stop path. The dev server's
  `STOP_GRACE` renamed `SERVE_GRACE`, freeing the spec's name.
- `plugins/factory/scripts/run_state.py`: `person_stop_problems()`, read in `loop_state()`.
- `plugins/factory/scripts/autopilot.py`: the docstring's line that autopilot never spends a stop.
- `scripts/run_records.py`: `PERSON_STOP`, `PERSON_STOP_RE`.
- `plugins/factory/skills/build/SKILL.md`, `rerun.md`, `words.md`: the `rerun` rule, the
  pointers naming `stopped`, the person's words to stop.
- `plugins/factory/README.md`: *Mechanism*, *Autopilot*, the loop's states, the folder's records.
- `tests/test_factory_stop.py` (new): R1–R12, R14.
- `tests/test_skills.py`: R13, and the build skill's pinned commands, guard and budget.
- `tests/test_modules.py`, `tests/factory_helpers.py`, `tests/test_machine.py`,
  `tests/test_autopilot.py`, `tests/test_factory_agent.py`: the record's names, and the stand-ins
  for `subprocess.run` routed through `_session()`.
- `.sdlc/work/629-stop-one-agent-session/checks.md` (new): R15, R16.

## Work order

1. `_claude()`'s wait: the polled `Popen`, the stop and the timeout (R11, R12, R3's figures).
2. The busy token, the session record, the request and `stop` (R1, R2, R8–R10, R14).
3. The agent's stop path, the record, `verdicts`, `start` and `rerun` (R3–R7).
4. The skills, the README and the checks (R13, R15, R16).

## Tests

R1–R12 and R14 in `tests/test_factory_stop.py` (R1, R2, R4 and R9 against real `agent`
processes under a stand-in `claude`); R13 in `tests/test_skills.py`; R15 and R16 in `checks.md`.

## Rollback

`git revert <sha>` covers it. A session record or stop request left in the git common dir by a
killed process is removed by the next `_busy()` of its change; after a revert nothing reads them,
and `rm "$(git rev-parse --git-common-dir)"/sdlc-factory-{session,stop}-*.json` clears them.
