---
id: 255
slug: expected-exit-evidence
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T07:54Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-29]
serves: [O6]
origin: host
---

# 255 — The evidence check accepts an absence check's expected exit

## Problem

`evidence_problems()` (`plugins/factory/scripts/factory.py`) refuses any command the builder or
the resolver cites whose last run, per the session's own record, exited non-zero: "its last run
exited <n>". 249 extended the rule to a cited part of a chained command. That's right for a test
or a gate, but a check of absence exits non-zero by design. `grep` and `git grep` exit 1 when
nothing matches, and "nothing matches" is the proof.

A host hit this on 2026-12-04. A Tier 2 factory build's builder proved stale names were gone from
the docs with `git grep -n "<old name>" -- docs tools; echo "exit: $?"`. grep found nothing and
exited 1, the right answer, and `verdicts` stopped on round 2's report. Its one mend that round
was already spent on another evidence problem, so the stop was `rerun`. A rerun reads the same
report and stops the same way, so the change had to be shipped by hand, which hid its assumed
decisions (bug 2026-12-04-30, change 254). The check has no way to tell an expected non-zero from
a failure, so the builder can't cite the proof it should.

## Outcome

- A builder or resolver can cite an absence check in a form whose expected exit the check reads.
  It passes when the run did what was expected, and still fails on any other exit. With the
  negated form, `! git grep -n "<name>" -- docs` passes when nothing matches and fails when a
  match remains.
- The builder's and the resolver's briefs (`plugins/factory/agents/builder.md`, `resolver.md`)
  tell them to use that form for any check whose success is a non-zero exit.
- Tests in `tests/` fail if a cited absence check whose record shows the expected exit is
  refused, or if one whose record shows a match is accepted.
- **Moves O6:** a build no longer stops for the person over proof that was correct.

## Approach

- Read a leading `! ` on a cited command, or on a cited part of a chained one (`command_parts()`,
  `_part_run()`), as "expects non-zero". Match it against the record's run of the command
  without the `!` when the builder ran it bare, or with it when the builder ran it negated, so
  either way of running it counts. Keep the exit rule for everything else exactly as it stands.
- Leave the behaviour reviewer's rule alone (`RUNS_THE_CHANGE` already lets its non-zero exits
  stand).
- Add a sentence to each of the two briefs' `## Evidence` instructions, with the `! git grep …`
  example.
- Nits taken in: 2026-11-22-12, 2026-11-22-29, 2026-12-04-6

## Constraints

- Evidence is judged only against the session's own record (`session_calls()`, 244), never the
  reply's own `exit:` lines or copied output.
- A cited command the record never ran still fails, `!` or not. An expected-exit form must never
  let an unrun command pass.
- `factory_records.py`'s copies stay pinned to `factory.py`'s, if this touches any parsing
  they copy.

## Open questions

- Should an `expect: <n>` note on the evidence line be accepted too, for a check whose success is
  a specific exit other than 1, or is `!` enough?
- Should a stop that a mend can't fix (`rerun` reading the same report) say so and stop asking
  for reruns? That's a separate seed, if anyone wants it.
