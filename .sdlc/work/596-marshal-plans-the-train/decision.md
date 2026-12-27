DECISION: ESCALATE

**Why:** The change builds the marshal, a read-only agent. It plans the train, and it may reorder it, put a change back or stop it. The reviewers' round 1 verdicts are all PASS, the round gate is green, and every requirement has a named test that would fail without it. One Medium finding is still open. It says the check on a fault ruling's evidence is a substring test, so a very short line can pass it. That check sits on a sensitive path, so a person should decide how to handle it.

**Open items**
- security (Medium): `plugins/factory/scripts/train.py` `_fault_refusal()` tests evidence with `line in tail`. The code reviewer raised the same fault as F1. It is recorded in `findings.md`, not fixed.
- security (Low): `_red_tail()` reads the red record without `vouched()`. It can't be exploited today.
- docs (nits F3–F5), code (F2): all are weighed minor in `findings.md`.

**Decisions to confirm**
- SETTLED: D1: The spec's R24 "only this change edits" check could never pass if size and paths were measured from the merge base, because `.sdlc/last-id` makes every pair of changes overlap. The code reviewer (round 1) accepted measuring from the commit the change stacked on, and the builder's WHY and the reviewers' notes explain the departure.
- D2 is a `finding` line (an agent's note, not a blocking decision or a default). It needs no line from me, and the landing shows it.

**Every other reason I escalate for**
- ESCALATED: look: `plugins/factory/scripts/train.py: _fault_refusal()` (and `_fault_said()`) — The `EVIDENCE:` check is a substring test, so a line as short as `FAIL` or `Error` passes. A `FAULT` can then skip the bisect and put a red tip on the wrong change. Under autopilot that ejects an innocent change. The tip is gated again before any close, so nothing lands unchecked. The person can accept it as built, file it in the register or send it back for a fix. The reviewer's fix compares whole stripped lines and sets a minimum length.
  - RISK: medium: A wrong or injected FAULT ruling misplaces blame, opens a patch round on the wrong change, or ejects an innocent one under autopilot. Nothing lands unchecked.

**What the person should see at the landing**
- SHOWN: D2 — A gate failure never gets a round or loop call once two or more changes are live. The fault call takes the failure's one call, which the spec's order d > b > c > a allows.
- SHOWN: The landing question now says the marshal may reorder, put back or stop a train of two or more changes — the person's yes covers what the loop ejects itself (`RUN_EJECTS += marshal`).
- SHOWN: With no reply, an unparseable reply or a refused ruling, the train lands as it does today. A reply the ledger doesn't vouch for stops the train.

**For the person at ship**
- Look first at `plugins/factory/scripts/train.py`: `_fault_refusal()`, `order_refusal()`, `marshal_prompt()` and `_settle_call()`. Then `plugins/factory/scripts/landing.py`, the new `plugins/factory/agents/marshal.md` (tools: Read, Grep, Glob) and `scripts/run_records.py` (`RECORD_GLOBS`).
- The change touches no published interface that needed the person's approval beyond the spec's *Contracts touched*.

- IMPACT: minor — Someone holding the previous release newly gets a marshal that plans and rules on a train. It lands as before when no reply comes.

**Undone items:** `notes.md` doesn't exist, so there are no `- [ ]` items.
