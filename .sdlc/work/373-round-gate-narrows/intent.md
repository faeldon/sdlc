---
id: 373
slug: round-gate-narrows
tier: 2
impact: none
stage: shipped
created: 2026-12-14
opened: 2026-12-14T08:42Z
updated: 2026-12-14
shipped: 2026-12-14
idea: [2026-12-13-6, 2026-12-11-16, 2026-12-11-14, 2026-12-11-15, 2026-12-12-14, 2026-12-12-15, 2026-12-12-16]
depends_on:
serves: [O5]
origin: self
---

# 373 — Make a round gate run what its round changed, and measure what it misses

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A factory round's gate runs `[commands] round_check` (`./round-check.sh`), which asks
`.sdlc/round-tests.py` for the tests the round's changed definitions reach, so a round costs a
slice of the suite and the landing's gate alone runs all of `./check.sh`. In practice the slice is
nearly the whole suite. Every round gate of the last four factory changes said `Scope: round` and
still took 451–830 s: 370's 766 and 747, 371's 723–804 across four attempts, 372's 711, 830 and
785. Their full landing gates took 794, 811 and 828 s. A round gate saves almost nothing over the
landing's, and a change runs one to three of them, more after a red, so most of a factory
change's wall time is gate.

The selector's reach is what widens it. When 352 changed `command_parts()` in
`plugins/factory/scripts/evidence.py`, `.sdlc/round-tests.py` picked nearly every test file
(adoption, autopilot, board, ...): its caller walk (`reach()`, `_bounded()`, `CALLER_DEPTH = 2`,
`HUB_READERS = 10`) followed `evidence_problems` up through hubs such as `agent` and `verdicts`,
which half the factory's tests call. A pure module like `evidence.py` should pick
`test_evidence*.py` and the factory tests that read evidence, not the suite (2026-12-13-6).
Rule (e) widens it further: it keeps every process-starting test on any change to a module loaded
by path (`evidence.py`, `landing.py`, `closing.py`, …), since none defines `main()`, though the
name graph reaches each from `factory.py`'s `main()`, and those are the modules the factory's own
rounds touch most (2026-12-11-15). A file name shared across folders widens it too:
`plugins/factory/README.md` picks 53 of 74 test files, because many tests name the core
`README.md`; a shared name could match on its path below the top level, `factory/README.md`
(2026-12-12-14). 336-round-selector-reach and 348-round-gate-narrower narrowed it before; neither
measured which chain widens it now.

Two of the selector's reads are also too narrow, so a round can drop a test the diff affects,
against 348's R3. A parameter is read as what calls in the same module pass it, but not across
modules (a `tests/` helper taking a path reads nothing for its callers in a test file), and rule
(e)'s `_starts()` reads no parameter at all (2026-12-12-15). And `lists()` resolves a value passed
to a helper only when it is a bare name: `_f(base / "ship")`, or a loop over a local's
`iterdir()`, hands the helper the caller's locals unresolved, so a listed folder under the
checkout reads as scratch (2026-12-12-16, its cases and fix in that entry).

Narrowing it safely needs the misses measured, and that measure has stopped growing. 336's R6
corpus, `CORPUS` in `tests/test_round_tests.py`, is the real gate failures of changes 321–335, each
a case the selector must still pick, with `KNOWN_MISSES` bounded to a fifth. Its seed
(2026-12-11-16) said a fixed round's record keeps only its last attempt. That is no longer so: a
round's `build/round-<N>.gate.md` keeps every attempt under `## Attempt <k>`, and the record a
`Close` commit's first parent holds has them (371's two rounds each hold a `Verdict: FAIL` before
its `PASS`). But the corpus was drawn once, by hand, and holds three cases; the round failures
since (371's two among them) are in history and in no test, so a narrower selector can't be told
from a blinder one.

And the tests that check the selector are slow themselves: the R5 and R6 tests each run
`select_names()` on the whole checkout, about 3–12 s a call, ten or more calls (2026-12-11-14). A
per-root cache of the parsed graph and the tests' reads would cut that, but must never go stale on
the scratch repos other tests change between calls.

## Outcome

- A change to a pure module's definitions picks the tests that reach it through what reads its
  results, not every test that calls a hub above it: a change to `command_parts()` in
  `evidence.py` picks the evidence tests and the factory tests that read evidence, and the
  repo's measured caps in `test_the_selection_on_this_repo_is_bounded` hold or fall, with one for
  `command_parts` added.
- The selector's misses are measured from history, not a hand-drawn list: every round or land
  gate attempt with `Verdict: FAIL` whose output names a failing `tests/test_*.py`, read from each
  `Close` commit's first parent, is a case the selector is checked against, and the bound on known
  misses still holds over the larger corpus.
- A narrower pick is one the corpus says still catches what went red; a pick that would have
  missed a real failure fails a test, not a landing.
- A change to a module loaded by path keeps only the process-starting tests its name graph reaches
  from the script that loads it, not all of them; a file whose name another folder shares matches
  on its path, so `plugins/factory/README.md` no longer picks the core README's tests.
- The selector reads a parameter across modules and in rule (e), and resolves a passed expression's
  names in the caller, so each case 2026-12-12-15 and 2026-12-12-16 name is picked; these only
  widen, and are in `WIDE_LISTERS` or beside it.
- The selector's own tests run faster: the whole-checkout selection is parsed once per test
  session for an unchanged checkout, and a scratch repo that changed between calls is never served
  a stale graph.
- **Moves O5:** a round's gate costs a slice of the suite, so a factory change's wall time is
  mostly its build and review, not three full test runs before the landing runs a fourth.

## Affected

- **Area:** this repo's round check, and its tests; nothing a host receives.
- **Files & components:** `.sdlc/round-tests.py` (the caller walk, its hub rule, rule (e), the
  file-name match, parameter and local reads),
  `tests/test_round_tests.py` (the corpus, its caps, the cache), perhaps a small reader of gate
  records from history in the test or a helper beside it.
- **Downstream:** every factory round gate in this repo, through `round-check.sh`; the landing's
  gate is unchanged and still runs `./check.sh` in full.
- **Contracts:** `[commands] check` stays the landing's whole gate; `round_check` is this repo's
  own (`.sdlc/config.toml`), so no host's config, key or file changes meaning. The gate record's
  shape (`## Attempt <k>`, `Verdict:`, `Scope:`) is read, never changed.

## Constraints

- The landing gate still runs the full `./check.sh`: a narrower round pick can let a round go
  green that the landing then catches, never a landing.
- The selector runs no process and stays offline (`test_select_names_runs_no_process`).
- No widening to "everything" is removed where the selector can't read a change (`WIDEN`,
  unparsable files): narrowing is only for what it reads.
- Reading the corpus from history is git reads alone, and names no host.

## Open questions

- ~~Which chain widens a pure module's pick today: the hub rule's threshold, `CALLER_DEPTH`, or  callers through `agent`/`verdicts` that pass a module's result through without reading it? The  spec should measure before it changes the rule.~~ Resolved: neither; 352 edited `evidence.py`'s module docstring, which `_touched()` read as a loose module-level line (spec R1, D1 confirms).
- ~~Is the corpus drawn live from history each test run (slower, always current), or regenerated by  a script into a checked-in table (fast, but stale until rerun)?~~ Resolved: checked in as `.sdlc/round-corpus.json`, drawn by `.sdlc/round-corpus.py` from history, since CI's checkout is shallow (spec R9, R10).
- ~~Do the two widening fixes (2026-12-12-15, 2026-12-12-16) cost back what the narrowing saves?  The spec should measure the caps with all of them in.~~ Resolved: measured in D1; no cap may rise (spec R3).
- ~~What does the cache key on, so a scratch repo changed between calls is never served a stale  graph: the root's path and each parsed file's mtime and size, or a hash of the tracked tree?~~ Resolved: the exact texts read, never a path, mtime or git call (spec R12, R13).
