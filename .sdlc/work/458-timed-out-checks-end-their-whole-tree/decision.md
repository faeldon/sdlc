DECISION: ESCALATE

**Why:** All four host-command call sites now start in their own process group, and the whole group is ended on a timeout or Ctrl-C. The record and the slots are kept, and the memory stub now survives a test's own `undo()`. Every reviewer passed it in round 1, the round gate is green, and no finding is open. D1 is a scope default, so I can't settle it. The diff also touches the sensitive path `landing.py`, so it can't be carried with CONFIRM.

**Open items:**
- NIT, code reviewer: `tests/orphans.py:30` kills the grandchild with a bare `os.kill(pid, 9)`. It should use `signal.SIGKILL` or suppress `ProcessLookupError`. It is minor and has no ledger line.
- NIT, test reviewer: `tests/test_factory_gate.py:1140` has no explicit Windows `skipif` on the `_run_check` group-kill tests. They are safe only because they aren't marked `portable`.
- NIT, docs reviewer: the `GATE_TIMEOUT` row at `plugins/factory/README.md:675` could say a timeout now ends the check's whole process tree.

**Decisions to confirm:**
- ESCALATED: D1: This default leaves the agent's per-command `command-run` wrapper out of the change. It is a scope call, and the intent's open question on it needs the person's answer. The person should choose between leaving it as is and giving it the same process-group start.
  - OPTION: leave it — `command-run` sets no timeout of its own, so only the Bash tool's own timeout ends it. This change stays the four call sites the intent names.
  - OPTION: give it the same process-group start — it would end its tree if the harness kills only the wrapper. It changes how every agent command is started, and no test here covers that.
  - WHY: the intent's Outcome names only the four commands that run under a timeout of their own, and `command-run` has none.

**Every other reason you escalate for:** none beyond D1.

**For the person at ship:**
- Look first at `_communicate_whole()` and `_kill_group()` in `plugins/factory/scripts/factory.py` and `scripts/sdlc.py`. Then look at the pinned copy in `plugins/factory/scripts/landing.py`, which is sensitive.
- A Ctrl-C on a person's own gate now ends the command with SIGKILL instead of letting it clean up after SIGINT. The intent accepts this.
- No published interface is touched.

- IMPACT: patch — a timed-out check now ends its whole process tree, and a test no longer waits on the machine's memory. No command, key or default changed.

`notes.md` doesn't exist, so there are no undone items to dispose of.
