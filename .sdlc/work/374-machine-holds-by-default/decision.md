DECISION: READY

**Why:** All four round 2 reviews pass, every round 1 finding the arbiter kept is fixed, and the round 2 gate passed. The reviewers found code and a test or acceptance check for R1–R17, `notes.md` has no unticked items, and there is no `decisions.md`, so nothing is open.

**Open items**
- None. No CHANGE is unresolved. The two nits left are below the filing bar: the untested hook-wrapper write failure (test, F5) and the "hold … hold" wording at `docs/REFERENCE.md:315` (docs, F12).

**Decisions to confirm**
- None.

**For the person at ship**
- **Look first at default-on holds.** `command_slots()`, `settings_sources()`, `prefix_settings()` and the new `PreToolUse` hook (`hook_settings()`, `command-timeout`) in `plugins/factory/scripts/factory.py` now affect every factory agent session, with no switch to turn it off. You approved this in the intent's *Outcome* and *Constraints*.
- **Third file core writes for the factory.** The hand gate's hold joins the ledger line and the gate ticket. It is named in the approved spec's *Contracts touched* and in `AGENTS.md`. The intent's *Contracts* line speaks only of the first two being unchanged in shape.
- **Per-command holds as the documented default.** This replaces the trial wording in `AGENTS.md`, the README and `REFERENCE.md`, as the intent's *Contracts* approved.
- **Your live steps.** Run one real factory build on a supported `claude`:
  - Check that a short model-set `timeout` on a call that waited for its slot still runs to the end.
  - Check that a Bash rule in the main checkout's `settings.local.json` makes a linked worktree's session hold its slot whole.
- **What the repo already tests.** The factory side of the settings rule is tested against a real `git worktree`. Only Claude Code's own behaviour is left to the live run, so neither step stands in for a test the repo could run.
- **Full suite.** The round gates ran `./round-check.sh` only, and the builder did not rerun the whole suite after its last round 1 fixes. The landing's gate is the full run.

- IMPACT: minor — factory agent sessions now hold machine slots only while a command runs, and the board counts the hand gate's slots; a host has nothing to change.
