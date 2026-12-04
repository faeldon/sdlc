---
id: 278
slug: behaviour-cites-what-ran
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T13:04Z
updated: 2026-12-05
shipped: 2026-12-05
idea: 2026-12-04-53
depends_on:
serves: [O6]
origin: self
---

# 278 — The behaviour check cites only commands it ran in a shell, never a file it read

## Problem

"The behaviour reviewer cited a `cat` of the gate record it never ran (read with Read instead)
on 253–256: its brief could say to cite only a command it ran in a shell, never a file it read
with Read." Left undone by 259. Since then it has cost a mend on nearly every factory run of
2026-12-04: 262, 263, 265, 266, 268, 271, 272 and 276 each stopped after round 1's reviews on
`cat .sdlc/work/NNN-slug/build/round-<N>.gate.md: the session never ran it`, every reviewer
otherwise passing. On 265 the mend's reply then chained its citations with `;` and the run hit
the mend-spent dead end (bug 2026-12-04-42, change 264). The brief
(`plugins/factory/agents/reviewer-behaviour.md`) asks for `## Evidence` without saying that a
file read with the Read tool is no command, and the prompt hands it the gate record to read.

## Outcome

- The behaviour reviewer's brief says, where it asks for `## Evidence`, to cite only a command it
  ran in a shell, as it ran it; what it read with Read (the gate record, a review, a source file)
  it names in prose, never as a `$ ` line.
- The refusal for a cited `cat`/`head`/`sed -n` of a file the session read but never ran says
  so ("you read it; cite what you ran, or name the file in prose"), so a mend fixes it once.
- A test fails if the brief stops saying it, and one if the refusal's words drop the read case.
- **Moves O6:** a correct change no longer stops after its reviews over how a file was read.

## Approach

- One sentence in `reviewer-behaviour.md`'s `## Evidence` instructions, and the same in the
  behaviour prompt part that names the gate record, if it does.
- In `evidence_problems()` (`plugins/factory/scripts/factory.py`), when a cited `cat <path>` (or
  `head`/`tail`/`sed -n` of it) was never run but the session read that path with Read, word the
  refusal for that case; the session's record already holds its Read calls.
- Tests in `tests/test_evidence_record.py` and the brief's pin.

## Constraints

- What passes is unchanged: a cited command must still be one the session ran (244).
- 263's multi-line and latest-run reading, now landed, stays as it is.

## Open questions

- Should the builder's brief carry the same sentence, though no builder has hit it?
