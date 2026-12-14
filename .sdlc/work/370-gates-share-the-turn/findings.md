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
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

## F1. [important] [correctness] R1 says `turn: false` is written only for a `gate` the cores check governs, and every other ticket gets `true`.

plugins/factory/scripts/factory.py:5592: R1 says `turn: false` is written only for a `gate` the cores check governs, and every other ticket gets `true`. `turn = not (cores is not None and held == 0)` never looks at `kind`, so an `accept` or `agent` step admitted by fit also writes `turn: false`. Slot picking is unaffected today because `slot_pick()` ignores `turn` for those kinds, but the ticket says something the spec rules out. Fix: after `kind` is normalised, use `turn = not (kind == "gate" and cores is not None and held == 0)`. The spec's Design line gives the shorter expression, but R1 is the requirement. Add a test in `tests/test_machine.py` where an `accept` and an agent step admitted by fit write `turn: true`. No current test would fail without the guard.

Evidence: plugins/factory/scripts/factory.py:5592
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] `# fmt: skip` on `_take_ticket()`'s signature only keeps a hand-packed parameter list; drop it and let ruff format the signature

plugins/factory/scripts/factory.py:5049: `# fmt: skip` on `_take_ticket()`'s signature only keeps a hand-packed parameter list; drop it and let ruff format the signature

Evidence: plugins/factory/scripts/factory.py:5049
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] the edited paragraph wasn't rewrapped, leaving this line (and the `gate_jobs` comment at line 856) much longer than its neighbours

plugins/factory/README.md:313: the edited paragraph wasn't rewrapped, leaving this line (and the `gate_jobs` comment at line 856) much longer than its neighbours

Evidence: plugins/factory/README.md:313
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] no test fails if `turn=turn` is dropped from `mine = slot_pick(...)`.

plugins/factory/scripts/factory.py:5641: no test fails if `turn=turn` is dropped from `mine = slot_pick(...)`. The spec's Design says a fit gate that could take a slot past the turns still reads memory, so add a case beside `test_a_gate_with_no_turn_free_never_reads_memory` with a fit gate, the turn held and a ticket ahead claiming the free slots, asserting memory is read

Evidence: plugins/factory/scripts/factory.py:5641
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F5. [important] [correctness] the README still says a gate weighs three quarters of the pool, divided by `gate_jobs` when set, "(one gate at a time by default)".

plugins/factory/README.md:306: the README still says a gate weighs three quarters of the pool, divided by `gate_jobs` when set, "(one gate at a time by default)". This change makes that false, because two gates admitted by fit now run at once under the default (R3, R11).

Evidence: plugins/factory/README.md:306
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F6. [important] [context] it still says a gate and a `check` weigh three quarters of the pool, divided by `gate_jobs` when the base branch sets it, "(one gate at a time by default)".

plugins/factory/README.md:306-307: it still says a gate and a `check` weigh three quarters of the pool, divided by `gate_jobs` when the base branch sets it, "(one gate at a time by default)". After this diff, two gates admitted by measured fit run at once under the default `gate_jobs`, as lines 347-348 of the same section now say. Edit the parenthesis to "(one gate on its fixed weight at a time by default)".

Evidence: plugins/factory/README.md:306-307
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [nit] [context] "so one gate runs at a time" now holds only for gates on their fixed weight.

.sdlc/factory.toml:4: "so one gate runs at a time" now holds only for gates on their fixed weight. Gates admitted by fit can run two at once, so say that, and keep the swap figure as the history behind the fixed-weight bound.

Evidence: .sdlc/factory.toml:4
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] the `DEFAULTS["gate_jobs"]` comment, "The most `factory.py gate` runs at once, inside the pool", should say "gates on their fixed weight".

plugins/factory/scripts/factory.py:276: the `DEFAULTS["gate_jobs"]` comment, "The most `factory.py gate` runs at once, inside the pool", should say "gates on their fixed weight".

Evidence: plugins/factory/scripts/factory.py:276
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F9. [nit] [context] "A gate admitted by fit takes no turn" leaves out the exception for a `check` inside an agent's session, which keeps its turn.

docs/REFERENCE.md:319-320: "A gate admitted by fit takes no turn" leaves out the exception for a `check` inside an agent's session, which keeps its turn. The factory README states it and this paragraph could too.

Evidence: docs/REFERENCE.md:319-320
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [correctness] a fit gate waiting for cores now holds back its `weight` slots past the turns plus a free turn, one slot more than before 370, when the turn was part of its weight.

plugins/factory/scripts/factory.py:5013: a fit gate waiting for cores now holds back its `weight` slots past the turns plus a free turn, one slot more than before 370, when the turn was part of its weight. A step behind it that only just fits therefore waits. Claiming the turn as one of the `weight` slots would restore the old footprint, in both copies

Evidence: plugins/factory/scripts/factory.py:5013
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [correctness] no `take_plan(..., strict=True)` case has a fit gate waiting on cores whose whole weight doesn't fit.

tests/test_machine.py:3052: no `take_plan(..., strict=True)` case has a fit gate waiting on cores whose whole weight doesn't fit. Moving the turn removal above the `strict` `continue` would therefore fail no test, though the plan's D1 step says the turn is kept only when the whole weight fits

Evidence: tests/test_machine.py:3052
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [important] [context] the rework's new sentence, "While it waits for cores it keeps a free turn from the steps behind it, so a gate on its fixed weight never starts ahead of it", is true only under the default `gate_jobs = 1`.

plugins/factory/README.md:350-351: the rework's new sentence, "While it waits for cores it keeps a free turn from the steps behind it, so a gate on its fixed weight never starts ahead of it", is true only under the default `gate_jobs = 1`. `take_plan()` holds back one free turn, so with `gate_jobs = 2`, which is deprecated but still read, a fixed-weight gate behind takes the second turn and starts. I ran `factory_records.take_plan()` on 10 slots, with a fit gate of weight 2 waiting on `cpu` ahead of a fixed gate of weight 3: `gate_jobs = 1` gave `None`, and `gate_jobs = 2` gave `[1, 4, 5]`. Edit the end to "so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it".

Evidence: plugins/factory/README.md:350-351
Class: docs review, round 2
Disposition: recorded
By: docs

## F13. [nit] [context] the gate queue bullet's "Each step ahead claims the free slots it may take, up to its weight" now has an exception: a fit gate waiting for cores also keeps one free turn, which can be beyond its weight.

plugins/factory/README.md:385: the gate queue bullet's "Each step ahead claims the free slots it may take, up to its weight" now has an exception: a fit gate waiting for cores also keeps one free turn, which can be beyond its weight. The measured-fit paragraph above says so, and a few words or a pointer here would too.

Evidence: plugins/factory/README.md:385
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
