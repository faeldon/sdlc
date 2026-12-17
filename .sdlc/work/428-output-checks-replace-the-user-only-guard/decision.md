DECISION: READY

**Why:** All four round-1 reviewers returned PASS. They found each requirement (R1–R15) built and tested, or covered by a `checks.md` section. The gate record is `GATE: PASS`. No Critical or High finding is open. The guard's removal and the doc changes are the ones the approved intent and spec name. The one blocking decision, D1, was answered by the person. The only open item is a minor doc wording nit.

**Open items:** none. The reviewers' NITs are minor:
- `BY_HAND_OPENERS["close"]` includes `sdlc:drop` (code).
- `cmd_uninstall` uses `["ask"]` where `.get("ask", [])` would be safer (code).
- The `measure_change` docstring was rewrapped (code).
- `plan.md`'s Tests section names the wrong file for R12 and R13 (test).
- `_gap_line()` doesn't escape control characters (security).
- A REFERENCE.md sentence is loosely worded (docs).

**Decisions to confirm:**
- D1 is ticked (`→ decided: you run record in the worktree`).
- SETTLED: D2: `skills/drop/SKILL.md` runs `sdlc.py close <NNN>` to record a drop. `scripts/metrics.py` therefore lists `sdlc:drop` as an opener of the close stage, with a comment saying why. A drop run through its own skill isn't a stage run by hand. This only affects how `Sdlc-ByHand` counts. It adds no stage or event kind and changes no published interface. The code reviewer saw it and raised no CHANGE.

**For the person at ship:**
- Look first at `scripts/sdlc.py`: `artifact_gaps()`, `_close_refusals()` in `scripts/closing.py`, and `_inbox_commit()`.
- Then `scripts/metrics.py`: the `step` events and `by_hand()`.
- The published interfaces this change touches were approved in the intent and spec (*Contracts touched*):
  - `guide/process.md`'s *Confirm before write*.
  - The removal of `scripts/guard.py` and the `PreToolUse` hook.
  - The new `Sdlc-ByHand` trailer.
  - The `ask` rule, which is offered in setup and defaults to no.
  - A missing `origin:` or `serves:` is now refused, where before it was read as unknown.
- The security reviewer notes that the `ask` rule matches only one command shape, so setup's wording should not promise more than a convenience prompt.
- The four person-run checks you named are treated as done by the maintainer. None stands in for a test the repo could run.

**The release impact you propose:**
- IMPACT: major — the user-only guard hook is removed. An open change with no `origin:`, or with no `serves:` while a product doc exists, is now refused at `sync`, `ship` and `close` until it gains the line.

**Each undone item's disposition:**
- UNDONE: pre-existing: [context] docs/REFERENCE.md:~550: the added sentence "No hook runs before a shell call; *Output checks*, below, say why" is loose. The section below explains why checks replace a hook only by implication. This is wording from this change, not a false statement, so I raised no CHANGE. → nit: docs/REFERENCE.md: reword "*Output checks*, below, say why" to "see *Output checks*, below" {docs S low}

**How to recover:** none. The prompt names no irreversible paths.
