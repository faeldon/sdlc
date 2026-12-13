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

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] [correctness] `test_no_accounting_writes_no_row_and_the_step_runs` is marked `portable`, but its first half asserts that a row is written before the `resource` stand-in is installed.

tests/test_machine.py:1366: [correctness] `test_no_accounting_writes_no_row_and_the_step_runs` is marked `portable`, but its first half asserts that a row is written before the `resource` stand-in is installed. On Windows `import resource` fails, `_children_usage()` returns None and no row is written, so the assertion fails in CI's Windows job (`pytest -m portable`). R5 requires the test to pass the same way there. Install a fake `resource` for the first half (move `_fake_resource` above it and pass two `_Usage` readings), so the "with accounting, a row" control holds on every platform. Alternatively, drop that control from the portable test.

Evidence: tests/test_machine.py:1366
Class: code review, round 1
Disposition: fixed
By: code

## F2. [pre-existing] [correctness] `_append_wait()` goes through `_record_write(append=True)`, which creates `runs/`.

plugins/factory/scripts/factory.py:5154: `_append_wait()` goes through `_record_write(append=True)`, which creates `runs/`. A `check` on a change built by hand that waits past the grace therefore marks it as a factory run, and the hand gate then refuses it. The builder also noted this in `notes.md`.

Evidence: plugins/factory/scripts/factory.py:5154
Class: code review, round 1
Disposition: recorded
By: code

## F3. [nit] [correctness] `_use_end()` runs `(record / MACHINE_USE).parent.is_dir()` outside its `try`.

plugins/factory/scripts/factory.py:5147: `_use_end()` runs `(record / MACHINE_USE).parent.is_dir()` outside its `try`. A `PermissionError` from that stat, inside `machine_slots()`'s `finally`, would replace the step's exit or exception, against R6. Move the check inside the `try`.

Evidence: plugins/factory/scripts/factory.py:5147
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] `cmd_check()`'s docstring still says it "Writes nothing", but in a factory change it now appends a use row on every run.

plugins/factory/scripts/factory.py:5757: `cmd_check()`'s docstring still says it "Writes nothing", but in a factory change it now appends a use row on every run. Say it writes only the machine's own records.

Evidence: plugins/factory/scripts/factory.py:5757
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [nit] [correctness] `_number()` accepts `NaN` and `Infinity`, which `json.loads` reads.

scripts/factory_records.py:2025: `_number()` accepts `NaN` and `Infinity`, which `json.loads` reads. `use_trailers()`'s `round()` then raises, so a hand-damaged row costs every `Sdlc-Use` line. Require `math.isfinite`.

Evidence: scripts/factory_records.py:2025
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [pre-existing] [contract] `_record_write(..., append=True)` follows a symlink at a record path in the change's tree.

plugins/factory/scripts/factory.py:5086: `_record_write(..., append=True)` follows a symlink at a record path in the change's tree. The builder controls that tree, so a factory-written JSON line could be appended to a file outside it (Low). The fix is to open with `O_NOFOLLOW`, or to refuse a record path that is a symlink.

Evidence: plugins/factory/scripts/factory.py:5086
Class: security review, round 1
Disposition: recorded
By: security

## F7. [nit] [contract] `_number()` accepts `inf` and `nan`.

scripts/factory_records.py:2030: `_number()` accepts `inf` and `nan`. Forged rows then give `nan` figures in the retrospective. Close is fine, because `_use_lines()` catches the error. Requiring `math.isfinite(value)` would fix it

Evidence: scripts/factory_records.py:2030
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F8. [important] [correctness] `test_no_accounting_writes_no_row_and_the_step_runs` is marked `portable`, but it first asserts a use row was written using the real `resource` module.

tests/test_machine.py:1366: `test_no_accounting_writes_no_row_and_the_step_runs` is marked `portable`, but it first asserts a use row was written using the real `resource` module. Windows has no `resource`, so CI's Windows job fails here, and R5 says the test passes the same way there. With `sys.modules['resource'] = None` set before pytest starts, it fails with `AssertionError: with the accounting, a row`. Put a stand-in `resource` in place for that first half (`_fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(2.0, 2)])`), or drop the half and keep only the no-accounting assertions.

Evidence: tests/test_machine.py:1366
Class: test review, round 1
Disposition: fixed
By: test

## F9. [important] [correctness] R6's "slots unchanged" assertion can't fail.

tests/test_machine.py:1405: R6's "slots unchanged" assertion can't fail. The check before it takes 4 of the pool's 6 slots and the probe is a `ui-agent`, which needs only 2, so it gets them even if all 4 leaked. Assert that every slot is free instead, for example `with ExitStack() as stack: _hold_all(stack, root, 6)`, after the gate half as well as after the raising-reader half.

Evidence: tests/test_machine.py:1405
Class: test review, round 1
Disposition: fixed
By: test

## F10. [important] [correctness] R3 says the row is written on every way out of the block, but no test lets an exception leave it.

tests/test_machine.py:1328: R3 says the row is written on every way out of the block, but no test lets an exception leave it. The exit 1, the timeout and `cmd_check()`'s `return 1` are all handled inside the `with`, so the context manager resumes normally. Replacing `machine_slots()`'s `try/finally` around `_use_end()` with a plain call after `yield` would still pass them. Add a case that raises inside `machine_slots(..., record=folder)` under `pytest.raises` and asserts one row, for both the pooled path and the `need == 0` path.

Evidence: tests/test_machine.py:1328
Class: test review, round 1
Disposition: fixed
By: test

## F11. [nit] [correctness] the nested-check test asserts `weight` 3 and `nested` 1 but not `share`.

tests/test_machine.py:1274: the nested-check test asserts `weight` 3 and `nested` 1 but not `share`. Computing `share` from `need` instead of the full weight would pass every test; set `usable_cores` to 18 and assert `row["share"] == 12`

Evidence: tests/test_machine.py:1274
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F12. [nit] [correctness] no use-row case runs a `ui-agent` hold, so its mapping to `kind` `agent` with weight 2 is unproven

tests/test_machine.py:1255: no use-row case runs a `ui-agent` hold, so its mapping to `kind` `agent` with weight 2 is unproven

Evidence: tests/test_machine.py:1255
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F13. [important] [context] it says "Once such a step held its slots, it also adds a row to … `runs/machine-use.jsonl`".

plugins/factory/README.md:352: it says "Once such a step held its slots, it also adds a row to … `runs/machine-use.jsonl`". The "such a step" refers back to "A step with a change folder that waited" (lines 344-346), so it reads as if only steps that waited write a use row. In fact `machine_slots()` writes one for every step with a change folder that holds its block, whether or not it waited (`_use_end()` runs on both `yield` paths, including the no-wait one). Edit: "Every step with a change folder, whether it waited or not, also adds a row to the change's `runs/machine-use.jsonl` as it lets its slots go, failed or timed out included: …".

Evidence: plugins/factory/README.md:352
Class: docs review, round 1
Disposition: fixed
By: docs

## F14. [important] [context] it says "a change with no `runs/` folder (one built by hand) gets none", and plugins/factory/README.md:359-360 says "a `check` on a change built by hand leaves it as it was".

docs/REFERENCE.md:2179: it says "a change with no `runs/` folder (one built by hand) gets none", and plugins/factory/README.md:359-360 says "a `check` on a change built by hand leaves it as it was". This isn't true of a hand-built change's `check` that waited for slots past the grace. `_append_wait()` runs before the block and creates `runs/` (`_record_write(..., append=True)` makes the parent folder). `_use_end()` then finds the folder and writes a use row. `notes.md`'s first item records that the wait row creates the folder. Edit both to say a change with no `runs/` folder gets none, and that a `check` on a hand-built change leaves it as it was *unless it had to wait for the machine*, when the wait row has already made `runs/`.

Evidence: docs/REFERENCE.md:2179
Class: docs review, round 1
Disposition: fixed
By: docs

## F15. [nit] [context] "what it used, its children's CPU seconds and their peak memory over its wall time" reads as if the peak memory were divided by wall time.

plugins/factory/README.md:353: "what it used, its children's CPU seconds and their peak memory over its wall time" reads as if the peak memory were divided by wall time. Say "its wall time, its children's CPU seconds and their peak memory".

Evidence: plugins/factory/README.md:353
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
