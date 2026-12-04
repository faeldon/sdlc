---
id: 258
slug: build-report-names-land
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T08:36Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-11-22-52
depends_on:
serves: [O3]
origin: host
opened_by: autopilot
---

# 258 — Build's report and overview still send a factory change to /sdlc:ship, though 103 made land do what ship does

## Problem

Change 103 (closed 2026-11-17) made `/sdlc-factory:land` do everything `/sdlc:ship` does for a factory change. Its one question covers an ESCALATE as one of its signals. But the factory's build skill, `plugins/factory/skills/build/SKILL.md`, still describes the hand-off as ship's:

- The overview (around line 50) says the change is "ready to ship. The person ships it with `/sdlc:ship`, from that worktree".
- The decisions paragraph (around line 65) says "`/sdlc:ship` shows them all".
- Step 4, "Report it ready to ship" (around line 530), has the supervisor say `NNN-slug is ready to ship (READY|ESCALATE)`.
- Land comes up only further down, when the person asks what's ready (around lines 555–557). There it is one of two equal options, beside `cd <worktree> && claude`, then `/sdlc:ship NNN`.

A supervisor that follows this text steers the person to ship by hand. This was seen in a host on 2026-11-22. A supervisor told the person to `cd` into an escalated change's worktree and run `/sdlc:ship 123`, and the person had to ask whether land would do.

## Outcome

- Build's overview, decisions paragraph and Step 4 report name `/sdlc-factory:land NNN`, run from the main checkout, as the next step for a change the factory built.
- They name `/sdlc:ship` only for what land refuses: a change built by hand, or one that touches an irreversible path with no way back proposed (no `- RECOVER:` line in `decision.md`).
- The "what's ready" paragraph also puts land first, and ship only for those cases.
- A test in `tests/test_skills.py` fails if build's Step 4 report names `/sdlc:ship` before `/sdlc-factory:land`.

## Approach

Edit `plugins/factory/skills/build/SKILL.md` and change nothing else in the skill:

- **Overview:** the paragraph "It ends before anything is committed" says each change is ready to land. The person lands it with `/sdlc-factory:land NNN` from the main checkout, in the order they choose. `/sdlc:ship` from the change's worktree is kept for a change land refuses (an irreversible path with no `- RECOVER:` line). The supervisor still never lands or ships anything itself.
- **Decisions paragraph:** "`/sdlc:ship` shows them all" becomes the landing's question showing them all. The text about `/sdlc-factory:decide NNN` stays as it is.
- **Step 4:**
  - Rename the heading to "Report it ready to land".
  - Have the supervisor say `NNN-slug is ready to land (READY|ESCALATE)`, still leading with ESCALATE when that is the decision.
  - The report ends by naming `/sdlc-factory:land NNN` from the main checkout as the next step, and `/sdlc:ship` only for what land refuses.
- **"What's ready" paragraph:** keep land as the batch path, and keep `/sdlc:ship` only for the changes land would refuse, not as an equal option.
- **Other mentions of ship stay as they are.** These are:
  - the conflict path for a refused `fresh` (around line 159);
  - "ship's or land's" at line 133;
  - the note about running a check under a prompt (around line 232);
  - the Out of scope list.

  In each of these, ship is the right reference or is already named beside land.

In `tests/test_skills.py`, add one test. It reads the build skill's Step 4 section, from its `## Step 4` heading to the next `## ` heading, with whitespace collapsed. It asserts that `/sdlc-factory:land` appears there, and that wherever `/sdlc:ship` appears, it comes after the first `/sdlc-factory:land`. Run the test against the overview paragraph too.

Held change 250-person-steps-at-landing also edits this `SKILL.md`, but only the builder's `PERSON` line, not these paragraphs. So this change does not depend on it.
