---
id: 691
slug: landing-tests-split-by-subject
tier: 1
impact: none
stage: shipped
created: 2026-12-31
opened: 2026-12-30T16:23Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-30-17
depends_on:
serves: [O5]
origin: self
---

# 691 — The train's and the landing's tests are in files by subject, each under 2,600 lines

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`tests/test_train.py` is 10,332 lines and `tests/test_land.py` 9,481. Each is one file for a whole
subject: a train's gate, its loop, its marshal and its patch rounds in one; the landing's question,
its checks and the base it follows in the other. Whoever builds or reviews a landing change opens
19,800 lines to find the few that matter.

Read at `75dc1e74`:

- **The files are already in sections, and an edit stays in one or two.** `test_train.py` has 34 and
  `test_land.py` 29. Of the last 40 landed changes, 8 edited the first and 10 the second, and most of
  those edits fell in a single section.
- **The first section isn't the train's.** 727 lines of `test_train.py` test the lock close holds, in
  `scripts/closing.py`. A build round leaves the file's slow tests out unless the round touches
  `landing.py` or `train.py`, so a round that changes the lock itself leaves out the lock's own tests.
  The landing's full gate runs them, so nothing is missed, only found later.
- **The split 2026-12-30-17 asks for doesn't fit as worded.** It says to follow the modules
  2026-12-30-16 made. Those divide the core's `closing.py`; but for the lock's, these tests are the
  factory's, of `landing.py` and `train.py`, which weren't divided. Their own sections are the seam.

What this is worth: less to read and review. It isn't worth time: the two files are about 30% of the
suite's seconds, and moving a test doesn't make it faster.

Two nits come with it:

- **2026-12-30-70.** When a builder's default replaces a security reviewer's, the landing's question
  shows the new one alone, so the person confirms it without knowing a reviewer had raised it.
- **2026-12-30-71.** The test that only the named steps push reads a git call's first argument as a
  bare name, so `sdlc._git(c.main, "push", …)` would pass it unseen. No push is written so today.

- **Moves O5:** a change to one part of the landing reads one test file of at most 2,600 lines, not
  one of about 10,000.

## Outcome

- The two files' tests are in files named for their subject, none over 2,600 lines, the shared
  helpers in a module for each family. No name is defined twice across a family.
- Every test that was there is there, once, with the same name, parameters and marks, and its body is
  the same code but for where a helper is reached. Shown by comparing the old files with the new ones
  by machine, comments and docstrings included.
- A build round that changes `scripts/closing.py` runs the lock's tests. Every other new file comes
  back on what its old one did, so no round leaves out a test it runs today.
- Each rule or list that names an old file names the new ones, and each is shown to bite on a fault
  planted in a new file.
- A default shown at the landing that replaced another names who raised the first and in which round,
  through every replacement in the chain.
- The push test fails on a push whose first argument is an attribute, shown by a planted case.
- `./check.sh` passes, and so do CI's Linux and Windows jobs, with the same count of tests, plus those
  this change adds.

## Adds or removes

It adds files and no new idea: no test framework, no base class, no size rule. It removes the helpers
the two families each keep a copy of where the copies are the same. No test is pruned, merged or made
faster: that is a different change, and `/sdlc:survey` reads for it.

## Affected

- **Area:** the tests of the factory's landing and train, and of close's lock.
- **Files & components:** `tests/test_train.py`, `tests/test_land.py` and the files made from them;
  `tests/round_gate.py` (`TRIGGERS`, `UNTRIGGERED`), `tests/in_process.py` (`REAL_PROCESS_TESTS`),
  `tests/test_round_gate.py`, `tests/test_patch_round.py`, which imports `test_train`,
  `tests/test_skills.py` (`GIT_PUSH`), `plugins/factory/scripts/landing.py` (`_assumed_shown()` and
  what feeds it), `docs/CONTRIBUTING.md`, and each comment that names an old file: in `pyproject.toml`,
  `.sdlc/config.toml`, `scripts/sdlc.py`, `scripts/metrics.py` and `factory.py`.
- **Downstream:** the impact map knows tests by file, so it is rebuilt by hand once this lands. The
  retrospective's seconds for each file start again, with no earlier figure beside them.
- **Contracts:** none.

## Constraints

- A pure move for the tests. One that looks wrong, slow or doubled stays as it is and is noted.
- A list keyed to an old file's name takes the new names in this same change, since it would go quiet
  rather than fail.
- Built once nothing else open edits the two files: a test another change edits while this one moves it
  is a conflict that neither git nor a reviewer settles easily.

## Open questions

## Approach

**The files.** Sections move whole, in their order, under the headings they have. A guide, not a rule:
where the code argues for another seam, take it and say so in the report.

| New file | From | Holds | About |
|---|---|---|---|
| `test_close_lock.py` | train | close's lock | 730 |
| `test_train.py` | train | the repo, the question, stacking, the base moving, waiting, the driver, ejections, kept changes, the deploy, git reads | 2,000 |
| `test_train_gate.py` | train | the gate, a red tip bisected, `commands.build`, a gate reused, the remote gate, a train of one | 2,500 |
| `test_train_loop.py` | train | `train --run`, acceptance checks as stacked, the landing run once | 2,000 |
| `test_train_marshal.py` | train | the marshal, a change it adds, two faults patched together | 1,950 |
| `test_train_patch.py` | train | the yes that covers patch rounds, a put-back's edits | 950 |
| `test_land.py` | land | finding its `sdlc`, in-process steps, the message, a batch end to end, the step record, the register | 2,000 |
| `test_land_question.py` | land | what the approver shows, the impact, what changed since shown, nits, the panel, the behaviour review | 2,300 |
| `test_land_checks.py` | land | acceptance checks, cases, the probe, what a close runs | 2,550 |
| `test_land_base.py` | land | following the base, what no review read, a fix asked, escalations, kept changes, a patch round before a first landing | 2,600 |

**The helpers.** 74 of `test_train.py`'s names and 43 of `test_land.py`'s are used in more than one
section. Each family's go to one helper module, which loads `factory.py` and `sdlc.py` once for the
family, as `tests/factory_helpers.py` does for its own; `tests/train_driver.py` stays as it is. The two
families share 24 names and 16 of those differ, so they stay two modules: only what is already
identical is said once, in `factory_helpers.py`. A helper one file alone uses moves with it. Each file
keeps the in-process fixture and the guard that a real script process is refused.

**The lists.** `TRIGGERS` gives each new file itself, its helper module and the landing's paths, and
`test_close_lock.py` itself and `scripts/closing.py`. `REAL_PROCESS_TESTS` names each test under its new
file. Search the tree for both old names, docs and comments included.

**The proof of the move** is a script of the build's own, run and shown in its report rather than kept
in the suite: each test of the old files is in exactly one new place, its syntax tree equal once a
helper's prefix is taken off, its comments and marks equal; the collected tests before and after differ
only by what this change adds; and, for a changed path in each trigger list, the tests a round runs
after hold every one it runs before.

**Nits taken in:** 2026-12-30-70, 2026-12-30-71.

- **-70:** `land_parts()` gives each assumed default the lines it replaced, followed back through the
  ledger's `superseded_by`, and `_assumed_shown()` adds them: `(replaces D2, raised by the security
  reviewer in round 1)`, in the ledger's own words for who raised it. A line that replaced none reads as
  it does today.
- **-71:** `GIT_PUSH`'s first argument takes an attribute as well as a name, with a planted case of each.

**Steps:** take the before figures; move one family, then the other, the suite green after each; update
the lists; add the two nits, each test first; plant the faults; run the proof, then `./check.sh`.
