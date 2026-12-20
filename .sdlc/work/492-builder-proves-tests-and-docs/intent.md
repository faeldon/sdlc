---
id: 492
slug: builder-proves-tests-and-docs
tier: 1
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-20T08:13Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-8
depends_on:
serves: [O6, O5]
origin: self
---

# 492 — The builder proves each new requirement's test can fail, and checks the lists its docs restate, before it hands back

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The retrospective of 2026-12-20 found that test and docs findings cause more than half of the
window's rework. Test findings cost $36.63 over 23 rounds and docs findings $21.94 over 25 rounds,
437 minutes in all, and each one is paid for as another Opus builder round. Across 59 changes the
test review raised 74 important findings. Most say a requirement "has no test that would fail
without it". Most docs findings name a count or a list that a doc restates and the diff changed
(359 F14, F15).

`plugins/factory/agents/builder.md` already asks for a red test before the code (*Then: build it,
one slice at a time*, step 1). But a test written before its code exists usually fails because the
name it calls is missing, not because its assertion checks the behaviour. So a test can go red,
then green, and still pass with the behaviour broken. Nothing in the prompt asks the builder to
look for the counts and lists its docs repeat. The reviewers find both kinds of gap one round
later, and the builder pays a whole rework round to close them.

## Outcome

Before every report, the builder does two things.

- **It proves each new requirement's test can fail.** It breaks the code the test covers, runs the
  test by name, sees it fail on the assertion, puts the code back and runs it green again. The
  report says, for each requirement, what was broken and which test failed.
- **It checks the counts and lists its docs restate.** For each count, list or enumeration its
  diff changes (commands, keys, roles, steps, files), it searches the docs that restate it and
  brings each one in line. The search goes in the report's `## Evidence`.

`builder.md` states both rules, and a check pins them.

- **Moves O6:** fewer test and docs findings reach review, so fewer escapes come from a test that
  couldn't fail.
- **Moves O5:** fewer builder rework rounds for test and docs causes, so the median agent minutes
  per build go down.

## Adds or removes

It adds two steps to the builder's prompt and nothing to the script. Removing something underneath
wouldn't do the job. The reviewers already ask both questions, and each answer currently costs a
round; the step 1 red rule stays, because it proves something different (that a test exists before
its code).

Kept as one change, not two. Both are builder prompt steps taken before the same report, one
review reads them together, and they pass or fail together.

## Affected

- **Area:** the factory's builder agent prompt.
- **Files & components:** `plugins/factory/agents/builder.md`. A check pinning the two rules, in
  `checks.md` or a prompt test beside the ones in `tests/test_factory_docs.py`. The factory README
  if it lists what the builder does before it reports.
- **Downstream:** every factory build's builder session, and the cost and length of its rounds.
  Hosts that run the factory get the same prompt.
- **Contracts:** the evidence check (`plugins/factory/scripts/evidence.py`). A cited command whose
  last run failed is a stop. So the broken run must never be the cited command's last run: the
  test is run green again after the code is put back, and the report describes the red run in
  prose rather than citing it as a result. Builder reports keep their shape (`- BUILT:`,
  `- UNTESTABLE:`, `- PERSON:`, `## Evidence`), and no new line kind is read by the script.

## Constraints

- Every change to the code under test is put back before the report. The tree the gate reads is
  the tree the builder built, with no change left from the proof.
- The proof uses Edit, never `sed -i` or `git stash`. The stash list is shared across worktrees,
  and the builder never commits.
- The proof runs only each new requirement's own tests, by name, within the session's
  `SDLC_CPUS` share. It is never a whole-suite run.
- A requirement proved by a `checks.md` check, or one marked `- UNTESTABLE:`, needs no broken
  run: the report says which.

## Open questions

- Does the proof run once per requirement, after its slice is green (beside step 2), or once over
  all requirements just before the report?
- Is the pin a `checks.md` section, since only a revert of the prompt could fail it, or a prompt
  test beside the existing ones on `builder.md`?
- Does the docs check name the docs to search (`[docs] context` and `[docs] reviewed` from the
  prompt, `README.md`, `docs/`, the module docstrings), or leave the search to the builder?

## Approach

Edit `plugins/factory/agents/builder.md` in two places.

1. In *Then: build it, one slice at a time*, add a step after **Green**: **Prove it can fail.** For
   each numbered requirement the slice adds (a Tier 1's Approach counts as its requirements), break
   the code its test covers with a small Edit, such as reverting the line, flipping the condition
   or returning early. Run that test by name and see it fail on its assertion, not on an import or
   a missing name. Then put the code back and run the test again green. A test that still passes
   with the code broken is rewritten until it fails. In the report, give one line per requirement
   in prose: what was broken and which test went red. Cite only the green run in `## Evidence`,
   since a failed last run is a stop.
2. In *What you return*, before the report, add: **The lists your docs restate.** For each count,
   list or enumeration the diff adds to or changes, search the repo's docs for each place that
   restates it (`git grep -n`), bring each one in line, and cite the search in `## Evidence`. The
   docs are the docs the prompt names, `README.md` and `docs/`, and the docstrings of the modules
   the diff touches.

Then pin both rules with a check, either a `checks.md` section or a prompt test beside the ones in
`tests/test_factory_docs.py`, whichever the process doc's *Acceptance* rule picks. If the factory
README says what the builder does before it reports, name both steps there too.
