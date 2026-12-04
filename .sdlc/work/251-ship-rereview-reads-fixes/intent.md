---
id: 251
slug: ship-rereview-reads-fixes
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T07:43Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-10
depends_on:
serves: [O3]
origin: host
opened_by: autopilot
---

# 251 — Ship's re-review after fixes reads the fixes, and the loop has a stopping rule

## Problem

On a deep diff, every fix round in `/sdlc:ship` reruns Step 3 in full, including a new fresh-context review of the whole diff (`skills/ship/fresh.md`). This happens after a `yes` to `Fix …, then review again`, after `fix all N first`, and in Step 6 after `Fix …, then commit this`. One change in a host took five rounds:

1. 1 Important + 4 Nit
2. 1 Important + 3 Nit (the Important was a bug in round 1's own fix)
3. 2 Nit (both in round 2's fixes)
4. 3 Nit
5. 3 Nit

Each round cost one review and one gate run. The re-review is worth having, because rounds 2 and 3 caught real bugs in fixes. The trouble is that it reads the whole diff each time, so it keeps reaching further back into the original change. And nothing ends the loop except the person answering `commit without fixing`. `_question_head()` in `scripts/sdlc.py` words the question from the findings alone. It does not know how many rounds have run or what the last round raised, so its first option, `yes`, keeps recommending another fix round.

## Outcome

- After a fix round, the fresh reviewer is given the fix diff and the findings that diff answers, not the whole diff again. The fix diff is what changed since the last review.
- A full re-review runs only when a fix touches a path that no earlier round read.
- Ship's question changes its lead after N rounds (2 or 3), or after a round that raised only Nits. Its `yes`, ship's recommendation, becomes "commit, filing these as nits", not another fix round. The script words this, as it words every other ship question, and the skill never words it by hand.
- Both rules can be tested: one test where a round raises only Nits, one where the round limit is reached, and one where a fix touches a path no earlier round read and so gets a full review.

## Affected

- **Area:** core ship, both the skill and the script it calls.
- **Files & components:** `skills/ship/SKILL.md` (Step 3, Step 5's account of each answer, Step 6's fix-then-commit rerun) and `skills/ship/fresh.md`. In `scripts/sdlc.py`: `_question_head()`, `ship_question()` and `cmd_ship_question()`, plus the parts of `preflight` and `findings_entries()` that would carry a round count and the base of the last review. Also `templates/findings.md` if the record lives there. Tests in `tests/test_sdlc.py` and `tests/test_skills.py`.
- **Downstream:** every host that ships by hand on a deep diff. The board and `status` read ship's state through `shipping_of()`. Retro reads the `Sdlc-Findings:` trailer. The factory's own review loop is out of scope: seed 2026-12-04-15 is its counterpart and comes after this change.
- **Contracts:**
  - Ship asks only the question `preflight --question` words, and its first option is always ship's recommendation.
  - `findings.md` is one of the named writes before a WAIT. It decides nothing, it is rewritten each run, and ids are kept across runs.
  - Never a stash (the stash stack is shared across worktrees), so the base of the last review can't be kept that way.
  - `sdlc.py ship --fixed --through` refuses when anything new was raised.
  - Every bash block still needs its exact `allowed-tools` rule.
  - Ship's skill keeps exactly one heading containing WAIT.

## Constraints

- A fix round still runs the gate and still gets a fresh review. Only the review's scope gets narrower. A deep diff never lands with its fresh review silently missing, and the `Fresh review:` note line keeps its meaning.
- The narrower scope can't let a fix's effect on paths no earlier round read go unreviewed.
- Ending the loop stays the person's call. The new lead only changes what `yes` recommends. The other options (`fix all N first`, `edit the message`) stay available.
- Any new record of rounds goes in a write ship already makes before its WAIT (`findings.md`, or the ship marker). It adds no new write.
- No effect on the factory's landing or on autopilot.

## Open questions

- Should N be 2 or 3, and fixed or a config key? The seed says "2 or 3".
- Where are the round count and the base of the last review recorded? The diff under review is `git diff HEAD` in an uncommitted worktree, so "what changed since the last review" needs a snapshot taken without a stash and without a commit. One option is a tree object in the git common dir.
- How are "the paths a round read" recorded, so the script, not the skill, decides when a full re-review is due?
- In this mode, do ship's own four passes (correctness, contract, cost, context) also read only the fix diff, or does only the fresh reviewer's input narrow?
