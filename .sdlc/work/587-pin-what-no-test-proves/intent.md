---
id: 587
slug: pin-what-no-test-proves
tier: 1
impact: none
stage: shipped
created: 2026-12-26
opened: 2026-12-26T02:25Z
updated: 2026-12-26
shipped: 2026-12-26
idea: [2026-12-25-19, 2026-12-26-2]
depends_on:
serves: [O6]
origin: self
---

# 587 — Pin three behaviours no test proves

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three behaviours the plugin relies on have no test that would fail if they broke. Each was named
by the change that left it.

- **A remote-taken round gate and `land_rest` (2026-12-25-19, from 571):** the remote-first round
  gate's `Changed:` digest and `land_rest_for()`'s paths (`plugins/factory/scripts/train.py`) both
  come from `_changed_with_fork()` (`plugins/factory/scripts/factory.py`). That function leaves
  out the change folders, so `build/round-N.md` and the reviews written after the gate enter
  neither, and the two digests should match. No test proves it. If they drifted, a host that sets
  `land_rest` would quietly run the full `check` at landing instead, or worse, reuse a gate that
  doesn't cover the tree.
- **`_Run.once()`'s two skips (2026-12-26-2, from 558):** in `scripts/register_github.py`,
  `once()` skips a call whose record says `done`, and one left `sending` that `landed()` finds on
  GitHub. Neither skip is what `test_a_stopped_filing_reruns_once` and
  `test_a_stopped_retirement_reruns_once` (`tests/test_register_github.py`) rest on:
  - `plan()`'s fresh read already shows a landed holder or comment;
  - the tracker's label, link and close calls compare first.

  With either skip broken, both tests stay green. Only a listing that lags a write, as GitHub's
  search index does, needs the skips.
- **Nit 2026-12-24-26:** the closing-reference pattern in `scripts/trackers/github.py` names `*`
  only with a task box. Nothing guards why. With `*` back in `[-+]`, a long run of `"* "` takes
  time that grows about fourfold per two stars. No case in `tests/test_pull_request.py`'s
  `test_prose_with_no_pair_is_sent_as_it_is` would catch that regression.

## Outcome

- A test runs a remote round gate taken from `check` before the builder's report exists, then the
  landing, on a host that sets `land_rest`. It shows that the round's `Changed:` digest matches
  the landing's, and that `land_rest` runs in place of the full `check`. It fails when either
  digest takes in the change folder.
- A test gives `_Run.once()` a tracker whose listing lags its writes. A filing and a retirement
  stopped after the write, then rerun, file and retire nothing twice. Breaking either skip makes
  it fail. Or, if the builder finds the fresh read already covers every case, the skips go, and
  the decision and its reason are recorded in `decisions.md`.
- `test_prose_with_no_pair_is_sent_as_it_is` holds a case with a long run of stars, such as
  `"Fix:\n" + "* " * 40 + "x"`, that would hang if `*` went back in `[-+]` without its box. A test
  timeout or a bound on the match's time keeps it from hanging the gate.
- `./check.sh` passes.
- **Moves O6:** the factory's landing gate and the register's reruns rest on tests that fail when
  they break, not on readings no test checks.

## Adds or removes

It adds three tests. The only code it may remove is `_Run.once()`'s two skips, if the builder
finds them unneeded. Removing the skips untested would weaken a rerun on a lagging GitHub
listing, so the test comes first.

## Approach

1. **The digest test,** in the factory's train or gate tests: build a change, take a round gate
   with `round_remote` standing in for `check` before `build/round-1.md` exists, write the report
   and reviews, then read `land_rest_for()` for the landing on a host config that sets
   `commands.land_rest`. Assert the same digest and the `rest` step.
2. **The lagging-listing test,** in `tests/test_register_github.py`: the fake tracker's listing
   hides each write until a later read. Stop the run after each write and rerun it, as the two
   existing tests do. Run it against `once()` with each skip removed in turn to show it fails. If
   it can't be made to fail, the skips go and the reason is recorded.
3. **The star-run case,** in `tests/test_pull_request.py`: add the long star run to
   `test_prose_with_no_pair_is_sent_as_it_is`'s cases, under a time bound.

Nits taken in: 2026-12-24-26.
