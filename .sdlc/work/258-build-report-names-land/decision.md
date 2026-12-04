DECISION: ESCALATE

**Why**
- The build is done and correct by the reviewers' account. Both rounds passed on behaviour, and the new test `test_the_build_report_names_land_before_ship` passes.
- The rounds ran out with one change still kept. Round 2's code reviewer wants `plugins/factory/README.md:752` ("ready to ship") reworded to "ready to land", and the loop can't close it.
- The remaining finding is a one-line doc wording fix, not a defect in the build.

**Open items**
- CHANGE (code): `plugins/factory/README.md:752`: "the changes ready to ship and their order (`ready`)" still uses wording the diff replaced at lines 60 and 72.

**Decisions to confirm**
- There is no `decisions.md` and no open default or blocking decision.

**Every other reason you escalate for**
- ESCALATED: look: `plugins/factory/README.md:752` — a kept CHANGE is still open after the last round. Reword it to "ready to land" or accept it as is. The docs reviewer called it optional, because the line describes the `ready` command and does not quote the report.

## Reconsider the approach
- The approach itself is sound and shouldn't change. Land comes first in the overview, the decisions paragraph, Step 4 and the "what's ready" paragraph, and ship is kept only for what land refuses.
- What kept coming back across both rounds is the same thing in a different place. The intent confined the edit to `plugins/factory/skills/build/SKILL.md`, but a "ready to ship" phrase is spread across other docs. Round 1 found it at README lines 60 and 72. Round 2 found it at line 752.
- The scope was drawn too narrowly, so the loop kept finding leftovers.
- The next step is to widen a follow-up. Do one sweep of the remaining "ready to ship" wording, listed in the first undone item below.
- For this change, either reword line 752 by hand and land, or land as is and carry the sweep forward.

**For the person at ship**
- Look first at `plugins/factory/skills/build/SKILL.md`: the overview (lines 48–54), the decisions paragraph (line 67), Step 4 (lines 532–550) and the "what's ready" paragraph (lines 561–564).
- Then look at the new test in `tests/test_skills.py`.
- The README diff is narrow: the lines at 60 and 72 only.
- The change touches no published interface and no irreversible path. No `- RECOVER:` line is needed.
- The latest gate record, `build/round-2.gate.md`, is `GATE: PASS`.

- IMPACT: patch — the build supervisor's hand-off wording now steers the person to land first. No contract or command changed.

**Each undone item's disposition**
- UNDONE: Other places still say a factory change is "ready to ship" with ship as the hand-off, left out because the intent's Approach confines the change to build's four paragraphs: the build skill's own `description` (line 3: "ready for the person to ship", "Not for committing or shipping (/sdlc:ship, which the person runs)"), `plugins/factory/README.md` line 752 (its "changes ready to ship", which names `ready`'s own help text in `factory.py`), `plugins/factory/skills/decide/SKILL.md` (line 45) and the root `README.md` (line 171). → seed: Sweep the remaining "ready to ship" hand-off wording to land-first (build description, factory README, decide skill, root README)
- UNDONE: code: [correctness] plugins/factory/README.md:752: the same "ready to ship" wording the diff replaced elsewhere remains here: "the changes ready to ship and their order (`ready`)". Edit it to "ready to land" so the README is consistent with the lines changed at 60 and 72. → seed: Reword factory README line 752 to "ready to land" (and check `ready`'s help text in `factory.py`)
