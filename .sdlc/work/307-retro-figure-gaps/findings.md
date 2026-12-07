# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-08-2
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `_autopilot_calls()` compares answers as exact text.

scripts/factory_records.py:996: `_autopilot_calls()` compares answers as exact text. A person's `→ decided:` that keeps autopilot's answer but adds ` @ <version>`, or reads `CONFIRMED` where autopilot wrote `KEPT_ANSWER`, counts as `overturned`. Drop a trailing version and treat the two confirmation phrases as one answer.

Evidence: scripts/factory_records.py:996
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `cmd_mark_spec()` repeats `cmd_upgrade()`'s checks (base branch, this checkout's change, `intent.md` present) almost line for line, and `_stamp()`'s frontmatter-bounds code.

scripts/sdlc.py:2547: `cmd_mark_spec()` repeats `cmd_upgrade()`'s checks (base branch, this checkout's change, `intent.md` present) almost line for line, and `_stamp()`'s frontmatter-bounds code. A shared helper for the "this checkout's change" checks would keep the two from drifting apart.

Evidence: scripts/sdlc.py:2547
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `git hash-object -w` follows a `spec.md` that is a symlink, so it stores the target's content as a local, unreferenced blob.

scripts/sdlc.py:2575: `git hash-object -w` follows a `spec.md` that is a symlink, so it stores the target's content as a local, unreferenced blob. It's harmless, since the blob is never pushed and its text never leaves the counts, but `mark-spec` could refuse a symlinked `spec.md`

Evidence: scripts/sdlc.py:2575
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [important] [correctness] R16's "nested definitions aside" rule has no test, and the code breaks it.

tests/test_surface.py: R16's "nested definitions aside" rule has no test, and the code breaks it. `_exits()` (scripts/retro.py) skips nested scopes only among children, so when the statement itself is a `def` holding `return`, it reports an exit and every read after it is labelled `branch`. A probe with `def helper(): return 1` followed by `s["after_def"]` gave `{'s.after_def': 'branch'}`, where the spec requires `every run`. The fixture's only nested `def` sits where every later read is already `branch`. Add a read after a nested `def` containing `return`, ahead of any real exit, expect `every run`, and make `_exits()` return False for a statement that is itself a nested definition.

Evidence: tests/test_surface.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [nit] [correctness] `mark-spec`'s "intent.md has no --- frontmatter block" refusal has no case in `test_mark_spec_refuses_and_writes_nothing`

tests/test_sdlc.py: `mark-spec`'s "intent.md has no --- frontmatter block" refusal has no case in `test_mark_spec_refuses_and_writes_nothing`

Evidence: tests/test_sdlc.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] no case gives `hand_spec_counts()` a `spec_hash:` that isn't an object id, so removing the `OBJECT_ID_RE` guard before the value reaches `git cat-file` fails nothing named for it

tests/test_archive.py: no case gives `hand_spec_counts()` a `spec_hash:` that isn't an object id, so removing the `OBJECT_ID_RE` guard before the value reaches `git cat-file` fails nothing named for it

Evidence: tests/test_archive.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [important] [context] it says a `/sdlc:spec` spec gets `drift`, `drift_reqs` and `drift_ids` whenever its intent has a `spec_hash:` line.

docs/REFERENCE.md:1930: it says a `/sdlc:spec` spec gets `drift`, `drift_reqs` and `drift_ids` whenever its intent has a `spec_hash:` line. That is false for a hand-written spec the factory then built. Its `decision.md` makes `factory_records.spec_counts()` return a dict with `draft: None`, so close and `spec_view()` never call `hand_spec_counts()`, and no drift is written (the build's own `notes.md` says so). Such a change also gets the run's `untestable`, `escalations` and `restarts` fields, so "`requirements` and `model` alone" doesn't hold for it. Edit the sentence to: "`hand` for a spec written with `/sdlc:spec`. One the factory never built (no `decision.md`) gets `requirements` and `model` alone, but for `drift`, `drift_reqs` and `drift_ids` when its intent has a `spec_hash:` line; one the factory built gets the run's own fields and no drift." Keep the `mark-spec` sentences after it. `scripts/metrics.py`'s docstring has the same wording and should match. If the rework instead extends the fallback to cover this case, the current sentence needs only its "alone" clause corrected.

Evidence: docs/REFERENCE.md:1930
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [nit] [context] "read from the change's branch alone" no longer covers a hand spec's drift, whose approved blob comes from the local object store, so a clone without it gets no drift

docs/REFERENCE.md:1927: "read from the change's branch alone" no longer covers a hand spec's drift, whose approved blob comes from the local object store, so a clone without it gets no drift

Evidence: docs/REFERENCE.md:1927
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F9. [nit] [context] `drift` is defined only against `runs/spec-draft.md`; adding "(a hand spec's: the `spec_hash:` blob)" would make the definition complete on its own

docs/REFERENCE.md:1939: `drift` is defined only against `runs/spec-draft.md`; adding "(a hand spec's: the `spec_hash:` blob)" would make the definition complete on its own

Evidence: docs/REFERENCE.md:1939
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 4 of its review, which it is filed from
By: docs

## F10. [important] [correctness] no test fails if `with_hand_spec()` loses its `if counts and counts.get("writer"): return counts` guard (R8's "no spec-writer draft", and D1's "whenever `spec_counts()` has no writer").

tests/test_archive.py: no test fails if `with_hand_spec()` loses its `if counts and counts.get("writer"): return counts` guard (R8's "no spec-writer draft", and D1's "whenever `spec_counts()` has no writer"). The only spec-writer case, `test_close_writes_the_spec_line`, has no `spec_hash:`, so `hand_spec_counts()` returns None there with or without the guard. Without the guard, a spec-writer's change that was later re-marked by `/sdlc:spec` would drift against the hand blob instead of `runs/spec-draft.md`. Add a case with `runs/spec-draft.md`, a spec-writer `runs/costs.jsonl` row and an `approved=` text marked by `mark-spec` that differs from the draft, and assert that the `Sdlc-Spec` drift fields are still the ones measured against the spec-writer's draft. Make the two texts give different `drift` or `drift_ids`, for example by changing R1 in one and R2 in the other.

Evidence: tests/test_archive.py
Class: test review, round 3
Disposition: fixed
By: test

## F11. [nit] [context] "It gets `requirements` and `model` alone, the run's own fields when…, and `drift`…" says "alone" and then adds fields; "It gets `requirements` and `model`, plus the run's own fields when…" reads straight (`scripts/metrics.py`'s docstring has the same wording)

docs/REFERENCE.md:1953: "It gets `requirements` and `model` alone, the run's own fields when…, and `drift`…" says "alone" and then adds fields; "It gets `requirements` and `model`, plus the run's own fields when…" reads straight (`scripts/metrics.py`'s docstring has the same wording)

Evidence: docs/REFERENCE.md:1953
Class: docs review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
