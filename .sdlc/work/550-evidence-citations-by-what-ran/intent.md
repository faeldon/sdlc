---
id: 550
slug: evidence-citations-by-what-ran
tier: 2
impact: patch
stage: shipped
created: 2026-12-24
opened: 2026-12-24T08:59Z
updated: 2026-12-24
shipped: 2026-12-24
idea: 2026-12-24-1
depends_on: [549]
serves: [O7, O6]
origin: self
---

# 550 — The evidence check matches a citation by what ran, not by how it is worded

## Problem

The factory stops a builder report, a resolver report or a behaviour check whose `## Evidence`
cites a command that doesn't match, as written, a call the session ran
(`plugins/factory/scripts/evidence.py`, `_judged()`). The guard behind it is sound: a claim must
rest on a command that ran, with its exit. But most of the module is now rules about how a
citation is worded: a `cd` home and the calls that ran at home (`_home_cd()`, `_home_walk()`,
`_home_run()`), a move inside the checkout or into a scratch folder that does or doesn't carry
(`_inside()`, `_scratch()`), a part of a chain and whether its exit tells (`_part_exit()`,
`_and_chain()`), a doubled backslash, a heredoc's lines, a copied reply. Each one was added after a
spurious stop: 337, 402, 414, 441, 473, 477, then 481 and 490 under M33, and 544 for the
scratch-folder `cd` (bug 2026-12-23-17, over which 540 was shipped by hand).

Spurious stops rose all the same. Retrospective 2026-12-24 counted 47 in 33 of 58 changes, 0.81
per change against 0.67 the window before. 23 of them were "never ran", and 22 of those came from
the behaviour check. The builder's prompt (`plugins/factory/agents/builder.md`) carries a page of
citation instructions to match the rules: run each cited command as its own call, never `;`, no
pipe, a response of its own, a fenced block so a backslash isn't doubled. The behaviour reviewer's
and the resolver's prompts carry the same. M33 was revised into M36 because of this: reading one
more shape after each stop hasn't held, so the citation rules go instead.

## Outcome

- A citation counts as run when the session's record holds a call that ran that command: a
  citation that is the call, a command within it, or the call with a leading `cd` (anywhere) or an
  echoed exit dropped. No tracking of where the session's directory was. The judge is checked
  against the committed records: replaying every `build/*.evidence.md` and its reply in history
  through the new judge gives no "never ran" problem where the session did run the command.
- The guard is kept as it stands: a reply with no `## Evidence`, no record, a record the script
  didn't write, a citation no call ran at all, a citation whose run has no exit, and, for the
  builder and the resolver, one whose run exited non-zero (or zero, for a `! ` citation), each
  still stops the change, with a test for each.
- `evidence.py` loses the home, inside, scratch, undoubling, heredoc and copied-reply rules that the looser match makes unneeded, with the tests that pinned them. The module is
  measurably shorter, and the builder's, the behaviour reviewer's and the resolver's prompts lose
  the citation instructions those rules needed, keeping only "cite each command your claims rest
  on, as `$ <command>`, and cite a green run".
- **Moves O7:** the evidence rules and the prompt text that served them shrink, so what the
  plugin says to the model gets smaller (the agent prompts' tokens fall at the next release).
- **Moves O6:** factory changes stop less often on how a command was cited. The next
  retrospective's spurious-stop rate falls from 0.81 per change towards M36's 0.3, with escapes
  and rework no higher. If either rises, the rules come back, as M36 says.

## Adds or removes

Mostly removes: the citation rules listed above, the tests that pin them, and the prompt text
that taught them. It adds one looser match in their place: a citation found within a call that
ran, a leading `cd` dropped. Removing the check altogether would drop the guard (a claim resting
on a command that ran and its exit), which M36 keeps. Loosening the match is the removal of what
sits on top of it.

## Affected

- **Area:** the factory's evidence check, and the agents' prompts that tell them how to cite.
- **Files & components:** `plugins/factory/scripts/evidence.py`, `tests/test_evidence_record.py`
  and `tests/test_evidence.py`, `plugins/factory/agents/builder.md`,
  `plugins/factory/agents/reviewer-behaviour.md`, `plugins/factory/agents/resolver.md`, the
  prompts under `plugins/factory/prompts/` that restate the rules (`mend.md`, `patch.md`,
  `resolve.md`, `train-resolve.md`), and `plugins/factory/README.md` where it describes them.
- **Downstream:** every factory run's stops: `verdicts` reads the judge's problems, a mend or a
  reask answers them, and the board and `status` show the stop. The retrospective reads the
  never-ran findings (490's `never_ran_findings()`) to count spurious stops.
- **Contracts:** the evidence record's format and its vouching in the records ledger stay as they
  are: a committed record is read by every later reader. `KEPT_APART` in `tests/test_modules.py`,
  and the copies `run_records.py` holds, if a removed name is pinned there.

## Constraints

- The record itself, what `agent` writes and vouches for, doesn't change: only how a reply is
  judged against it.
- A citation of a command no call ran, by any reading, still stops the change. The looser match
  must not let an agent cite a passing run it never made.
- A builder's red run still stops it, and a command it ran inside a chain whose exit doesn't tell
  for that command is never read as a pass.
- 490's never-ran findings keep their shape, so the next retrospective can compare its rate with
  this one's.

## Open questions

- ~~How loose is a "command within a call": a whole `&&`, `;` or `|` part, or any substring at word
  boundaries?~~ Resolved: whole commands, one or several in a row, never a substring; in a call the
  script can't split, at a command's place (spec R1, R5).
- ~~Does the copied-reply rule (337) still earn its place once citations match by what ran?~~
  Resolved: no; it only reworded a refusal, and goes (spec R13, R14).
- ~~Which of `_expected_run()`'s `! ` handling, the hook-refusal words (402) and the file-read
  refusal (278) are guard, and which are wording rules?~~ Resolved: the `! ` handling and the
  hook refusal are guard; the file-read words are kept so the never-ran count stays comparable
  (spec R8).
- ~~Is replaying every committed record a test the gate can run, or a one-off check?~~ Resolved:
  a `checks.md` section the landing runs, never a suite test (spec R12).
