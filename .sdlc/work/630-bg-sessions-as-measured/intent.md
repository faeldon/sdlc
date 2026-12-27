---
id: 630
slug: bg-sessions-as-measured
tier: 1
impact: none
stage: shipped
created: 2026-12-27
opened: 2026-12-27T05:48Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-11
depends_on:
serves: [O7]
origin: self
---

# 630 — The factory README says what a background session was measured to do

## Problem

624 weighed Claude Code's background sessions against `factory.py agent`'s own `claude -p` from
their help text alone, and left two things unknown: whether `claude --bg` takes `-p` with
`--output-format stream-json`, and whether its cost differs. A spike on 2026-12-27 (claude 2.1.352,
five calls, $0.024) settled both, and showed one thing the README now says wrongly:

- `--bg` refuses `--print` (exit 1, `--bg and --print conflict`), and without `-p` it takes
  `--output-format stream-json --verbose` silently and prints no stream: `claude logs` gives the
  terminal's screen. So no wrap of the session start can keep the stream the factory reads.
- `--bg` ignores `--session-id` (it warns and picks its own), so the factory couldn't choose the id
  it resumes.
- A background session's `cost-state` reaches its transcript only after `claude stop`; it then
  sits `idle`/`done` with a live process until stopped.
- On one tiny prompt, same checkout and model, a `--bg` session read 26% more input tokens and cost
  7.6% more than `claude -p`; the working directory moved the cost more than `--bg` did.
- **It ran in the directory it was started in, with no worktree of its own.** The README's *Why
  each agent is a `claude -p` of the factory's own* says a background session "runs in a worktree
  of its own rather than the change's", which this install doesn't bear out.

The findings live only in the seed's uncommitted notes, which go when the seed is built or
retired, so a later session weighing `--bg` again would start from 624's unknowns.

## Outcome

- The README's paragraph *Why each agent is a `claude -p` of the factory's own* states what was
  measured, with the version and date: `--bg` refuses `--print`, prints no stream without it,
  ignores `--session-id`, writes its cost only once stopped, and stays alive until stopped; and on
  one small prompt cost a few percent more than `-p`, with the measured figures named as one
  sample.
- The paragraph no longer says a background session runs in a worktree of its own; it says the
  spike's session ran in the directory it was started in, and that `claude rm` deletes a session's
  worktree when it has one.
- The verdict stands as 624 gave it (keep the factory's own call), and `docs/FEATURES.md`'s
  `flag:--bg` marker stays `keep`.
- No code, test or setting changes.

## Adds or removes

It changes one paragraph's facts: it corrects one claim and replaces two unknowns with what was
measured. Nothing is added beyond the paragraph, and no new doc or section.

## Affected

- **Area:** the factory's README.
- **Files & components:** `plugins/factory/README.md`, *Why each agent is a `claude -p` of the
  factory's own*.
- **Downstream:** none; no reader parses the paragraph.
- **Contracts:** nothing local in the repo (`tests/test_nothing_local.py`): no home path, no host,
  no session name from the spike.

## Constraints

- Only what the spike measured is stated as measured; what it inferred (the extra tokens being the
  interactive session's larger system prompt, a wrap reading the transcript instead of a stream)
  is said as inferred or left out.
- The paragraph stays a paragraph: the figures are one sentence, not a table.

## Approach

Rewrite the README paragraph's middle sentences from the spike's notes
(`.sdlc/reports/notes/2026-12-27-11.md`, handed to the builder as the change's notes): `--bg`
refuses `-p`; without it no `stream-json` reaches the caller (`claude logs` is the screen);
`--session-id` is ignored; `cost-state` is written only after `claude stop`, and the session
stays alive until then; on a one-word prompt, same checkout, `--bg` read ~26% more input tokens
and cost ~7.6% more, a single sample. Replace "runs in a worktree of its own rather than the
change's" with what was seen: it ran in the directory it was started in. Keep the first and last
sentences (the weighing, the verdict, the guards). Name claude 2.1.352 and 2026-12-27. The gate's
existing doc checks cover it; no test pins prose here.
