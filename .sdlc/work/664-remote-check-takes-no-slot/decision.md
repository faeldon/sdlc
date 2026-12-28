DECISION: READY

## Why
A command of kind `remote` now runs through `_run_unheld()`, as a slot-free read does. That leaves no hold, no ticket and no `MACHINE_HELD`. `cmd_check()` is unchanged, so its local leg still takes a gate slot. Both Outcome tests exist: `test_a_remote_command_runs_unheld` and the fallback test with `MACHINE_HELD` set and unset. The builder showed each fails when its code is reverted. All three round-1 reviewers returned PASS, and the gate record `build/round-1.gate.md` is `GATE: PASS`.

## Open items
- None. The reviewers raised only nits and one finding, covered under D1 and the nits below.

## Decisions to confirm
- D1 is a `finding` line, so it needs no confirmation. The behaviour reviewer read `machine_pool.py` line 4 as listing "a remote check, 664" among the things that hold a share of the pool. In the text, "each command it runs **but** a slot-free read, … or a remote check" makes the remote check an exception, so the line says the right thing. The landing's yes records the finding as seen.

## What the person should see at the landing
- SHOWN: D1 (behaviour round 1, finding) about `machine_pool.py` line 4 — the wording reads as an exception ("but … or a remote check"), so no edit is needed. Reading it was the reviewer's only complaint.
- SHOWN: The docs and code reviewers each flagged lines in `docs/REFERENCE.md` and `plugins/factory/README.md` as longer than the usual wrap. Both rated it a low-risk style nit.
- SHOWN: `_remote_check()` now takes one agent slot of its own for the remote leg (step `remote-gate`, about 1 slot). Under `command-run`, the session no longer holds an agent slot during a remote `factory.py check`. This is the gate's own rule, not the old ~10-core booking.
- SHOWN: The builder's own `factory.py check 664` stopped twice with exit 75, because the session's `command-run` is still the base branch's and still books the remote check. The round's gate did run the full check and passed.

## For the person at ship
- Look first at `cmd_command_run()` in `plugins/factory/scripts/factory.py`. It sizes the command before deciding whether to hold. A `suite` is re-sized with `remote=_round_remote(root)`, and `None` or `remote` goes to `_run_unheld()`.
- Then read `test_a_remote_command_runs_unheld` in `tests/test_machine.py` and `test_a_checks_fallback_holds_the_gates_cores` in `tests/test_factory_gate.py`.
- No published interface is touched. The intent's contracts are the pool's rules in the docstrings, which the change updates.

- IMPACT: patch — a remote round check no longer books cores it doesn't use, so builds wait less on an idle machine. Nobody holding the previous release has to do anything differently.

There is no `notes.md` in the change folder, so there are no undone items to dispose of.
