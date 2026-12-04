---
id: 263
slug: multiline-evidence
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:40Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on: [259]
fixes: [2026-12-04-40, 2026-12-04-41, 2026-12-04-44]
serves: [O6]
origin: host
---

# 263 — The evidence check reads what actually ran: a cited command that spans lines, its latest run, and a piped one

## Problem

`cited_commands()` (`plugins/factory/scripts/factory.py`) reads each `$ <command>` line of a
reply's `## Evidence` and carries it onto the next line only when it ends in `\`. A command whose
quoted argument spans lines (`python3 -I -c "…"` over several lines) is cut at its first newline,
so the cited text never matches the session's record, and `evidence_problems()` reports "the
session never ran it; it ran <the same command>". The agent's one mend can't fix it: it cites the
command the same way again. On 2026-12-04 this ejected 254-stopped-run-assumed-decisions from a
landing train after its landing behaviour check's mend, with nothing wrong in the change. A host
hit the same: a behaviour reviewer's four-line `python -c` probe, cited twice, and the change
shipped by hand. Builders can cite such commands too.

A second fault sits beside it (bug 2026-12-04-41, from a host). `evidence_problems()` looks a
cited command up first as a whole call (`last[key]`), and only when none matches falls back to a
part of a chain (`_part_run()`, 249). So a builder that ran `npm run check` alone, saw it fail,
fixed the test, then ran `sed -i … && npm run check` (exit 0) is stopped with "its last run
exited 2": the stale red run outranks the later green one, costing the run its one mend.

A third sits with them (bug 2026-12-04-44). A builder that runs `uv run pytest … 2>&1 | tail -3`
and cites the `pytest` part gets the pipeline's exit, which is `tail`'s, 0 whatever pytest did, so
the check refuses it ("it ran only as part of `…`, whose exit doesn't tell for it: run it on its
own"), costing the run its one mend. Seen on 261-build-from-a-seed's round 1 on 2026-12-04.

## Outcome

- A cited command whose quote or heredoc is still open at a line's end is read on through the
  following lines until it closes, as the shell would run it, and matches the record as run.
- A cited command the record never ran still fails, multi-line or not.
- A cited command is judged by its latest run, whole or as a part of a chain whose exit the call
  tells (`_part_exit()`): a later green `fix && X` clears an earlier red `X`.
- A cited command run piped into another (`X | tail`) is still refused, since the pipeline's exit
  is its last stage's, but the refusal says how to cite it: run it unpiped, or with
  `set -o pipefail`, which the check reads as telling for every stage.
- The behaviour reviewer's and the builder's briefs (`plugins/factory/agents/reviewer-behaviour.md`,
  `builder.md`, and `resolver.md` for the pipe) say to cite a multi-line script as it ran, or to put
  it in a file and cite that file's run, and to run a command they'll cite unpiped.
- Tests in `tests/test_evidence_record.py` fail if a cited multi-line `python3 -c "…"` that the
  record holds is refused, or if one the record doesn't hold is accepted; and if a red `X` then a
  green `fix && X` leaves `$ X` refused; and if `X | tail` is accepted, or `set -o pipefail; X | tail`
  (exit 0) is refused.
- **Moves O6:** a correct change is no longer stopped, or ejected from a train, over how its
  evidence is quoted.

## Approach

- In `cited_commands()`, keep reading lines into the current command while it has an unclosed
  `'` or `"`, or an open `<<WORD` heredoc, using the same quote rules `command_parts()` already
  applies, and keep the `\` continuation as is.
- In `evidence_problems()`, judge the latest run of the cited command, comparing the whole-call
  match and `_part_run()`'s by their place in the record, instead of preferring the whole call.
- In `_part_exit()`, read a pipeline under `set -o pipefail` as telling for each stage; without it,
  keep refusing, and word the refusal to name the pipe and the two ways to cite it.
- One sentence in `reviewer-behaviour.md`'s, `builder.md`'s and `resolver.md`'s `## Evidence`
  instructions.
- Build on 259's wording in the refusal (`depends_on: [259]`).

## Constraints

- Evidence is judged only against the session's own record (244); this changes how a citation is
  read, never what passes.
- A fence still ends the section only outside a fence, as today.

## Open questions

- Is `set -o pipefail` worth reading at all, or is "run it unpiped" the one way to cite a check?
