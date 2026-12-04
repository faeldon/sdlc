---
id: 244
slug: evidence-from-transcript
tier: 2
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T02:46Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-1
depends_on:
serves: [O6]
origin: host
---

# 244 — Evidence comes from the agent session's transcript, not the agent's own copy of it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A builder or behaviour check runs commands with the Bash tool, then copies each into its reply's
`## Evidence` by hand (`$ <command>`, its output, `exit: <n>`), and `read_evidence()`
(`factory.py:1836`) parses that prose with `EXIT_RE`, while `sdlc.py` keeps a second rule,
`EVIDENCE_EXIT_RE`. So the evidence is a transcription, by the agent being checked, of what Claude
Code's transcript already records exactly: each Bash `tool_use` with its command, and its
`tool_result` with output and `is_error`.

That fails both ways:
- **False stops.** A run stops on the reply's format, not a failure: 039, 123, 196, 215 and 232
  each widened the grammar or the prompts for one more shape, and it keeps coming. A loop printing
  `check 1 exit: 0` stopped a build whose checks all passed, twice in one run.
- **False confidence.** The parser checks format, not truth, so an `exit: 0` nobody ran passes: a
  line typed into a report by hand to get past a stop was accepted.

And the evidence mend can't help: `prompts/mend.md`'s `evidence` part is one fixed sentence that
names neither the command nor the rule it broke, so the builder rewrites the loop the same way and
the round's one mend becomes a stop.

## Outcome

- **The script writes the evidence.** After each agent run, `factory.py` reads that session's
  transcript (its id is already in `runs/<agent>.sessions`) and writes
  `build/round-<N>.evidence.md`: each Bash call's command, its output's tail and its real exit,
  vouched for in the records ledger like a gate file.
- **The agent cites; it doesn't transcribe.** Its reply names the commands its claims rest on, and
  the script checks each against the record. A stop says what is actually wrong: the cited
  command's last run exited 1, or the session never ran it.
- **Every evidence stop and mend names the exact command and the rule it broke.**
- **First slice, shippable alone:** the `evidence` mend passes `${problems}`, as `confirm` and
  `arbitrate` do.
- Today's parser stays as the fallback when a transcript is missing or won't read, the transcript
  read in one function, tested on kept transcripts.
- **Moves O6:** a factory run stops only for a command that really failed or never ran, never for
  how a reply was typed, and a hand-typed `exit: 0` no longer passes.

## Affected

- `plugins/factory/scripts/factory.py` (`read_evidence()`, `EXIT_RE`, `agent`, mend, verdicts, the
  records ledger).
- `scripts/sdlc.py`'s `EVIDENCE_EXIT_RE`: one rule, not two copies that drift.
- `plugins/factory/prompts/mend.md` and the evidence wording in the builder's and behaviour
  reviewer's prompts.
- The factory README and the tests that pin the copies.
- Read by every factory run in every host, and by the board and `status` where they show a stop.

## Constraints

- No agent writes a record the script vouches for; a record the script didn't write is never read
  as a verdict.
- The transcript's shape is Claude Code's, not a published API: read in one place, and a missing or
  unreadable transcript falls back to today's rules rather than stopping the run.
- `factory.py` never imports `sdlc.py`; copies of shared rules stay pinned by tests.
- The scripts run on Windows.

## Open questions

- Is the first slice (the mend names its problems) its own change, landed first, or part of this
  one?
- ~~What counts as a citation: the exact command string, a prefix, or an id the script gives each
  call?~~ Resolved: the exact command, whitespace collapsed, never a prefix (spec R8).
- ~~How much output goes in the evidence file: a fixed tail, or the whole output capped in
  bytes?~~ Resolved: a fixed 20-line tail, each line capped at 240 characters (spec R4).
- ~~Do the behaviour reviewer's runs take the same path as the builder's?~~ Resolved: yes; its
  non-zero exits are findings, not stops (spec R7).
- ~~What happens to `## Evidence` in replies during the change-over: still accepted, or ignored
  once a transcript reads?~~ Resolved: with a record, its `$ ` lines are citations; without one,
  today's parser applies (spec R9).
- ~~It supersedes 2026-11-22-35 and 2026-11-22-36: are both already retired?~~ Resolved: yes.
