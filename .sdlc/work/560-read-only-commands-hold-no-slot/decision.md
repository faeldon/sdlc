DECISION: READY

**Why:** R1 to R10 each have code, and R1 to R7 have tests that would fail without it. All three reviewers and the behaviour check passed in round 1. Gate attempt 1 failed only on an unused `capfd` fixture argument, and attempt 2 passed. `landing.py` is untouched (R9), and the spec's *Contracts touched* names the promise that changes (R10). No finding is open, there is no disagreement, and there is no `notes.md` or `decisions.md`, so there are no open defaults or blocking decisions.

**Open items**
- None. Two docs nits remain (`docs/REFERENCE.md`, `plugins/factory/README.md`) and one code-comment nit (`factory.py`, `slot_free()`). All three are minor and wording-only.

**Decisions to confirm**
- None. `decisions.md` doesn't exist.

**What the person should see at the landing**
- SHOWN: `Sdlc-Use: command` now leaves out slot-free reads, so `runs` falls against older `Close` commits. The spec and `REFERENCE.md` say why, so a retrospective doesn't read the drop as agents running fewer commands.
- SHOWN: the behaviour check ran with a free slot, so it never saw a read skip a full pool. The tests in `tests/test_machine.py` cover that case, including holding the agents' slots for real.

**A check only the person runs**
- PERSON: after it lands, with a gate and two or more builds running, watch that a builder's reads return without a wait while `sdlc.py status` shows the agents' slots full. Also check that no `sdlc-factory-command-slots-off.json` appears in the git common dir. The person who runs the factory does this.

**For the person at ship**
- Look first at `slot_free()`, `tool_command()` and `cmd_command_run()` in `plugins/factory/scripts/factory.py`. Then read the README's *Per-command slots* section.
- No published interface needed approval beyond the spec's *Contracts touched*. The change to what a slot promises is named there, and the docs were edited to match.

- IMPACT: patch — an agent's read-only commands no longer wait for a machine slot. No key, format or command changed for anyone holding the previous release.

**Undone items**
- None. There is no `notes.md`.
