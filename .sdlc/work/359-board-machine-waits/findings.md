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

## F1. [important] [correctness] R13's wiring into close has no test that would fail without it.

scripts/closing.py:411: R13's wiring into close has no test that would fail without it. If you remove `**records.machine_spans(...)` from `_ready_split()`, or `"pool"`/`"memory"` from `_idle_split()`'s `timed` (line 433), close writes `wait_pool=0`/`idle_pool=0`, which is what every close test in `tests/test_archive.py` expects. `test_a_wait_recorded_twice_counts_once` and the `metrics` tests call `idle_waits()`, `idle_split()` and `ready_split()` directly and never go through `closing.py`. Add a close test (or extend `test_close_splits_a_factory_changes_ready_wait` and `..._idle`) that commits a `runs/machine-waits.jsonl` on the branch, with one row inside the ready wait and one inside idle. Assert non-zero `wait_pool`/`wait_memory` and `idle_pool`/`idle_memory`, and `idle_slot=0` although a round gate has a `Waited:` line.

Evidence: scripts/closing.py:411
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] an expired `accept` wait still says "nothing was recorded" (so does `precheck`, at landing.py:1493) although a row is now appended to `runs/machine-waits.jsonl`; say no attempt was recorded, and fix the matching "nothing recorded" / "the folder as it was" comments

plugins/factory/scripts/factory.py:8424: an expired `accept` wait still says "nothing was recorded" (so does `precheck`, at landing.py:1493) although a row is now appended to `runs/machine-waits.jsonl`; say no attempt was recorded, and fix the matching "nothing recorded" / "the folder as it was" comments

Evidence: plugins/factory/scripts/factory.py:8424
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [correctness] `charge()` sets `cause` before `_note_cause()` writes it, so a failed replace (on Windows, a reader holding the ticket open) is never retried and the board shows the old cause until it changes again

plugins/factory/scripts/factory.py:5345: `charge()` sets `cause` before `_note_cause()` writes it, so a failed replace (on Windows, a reader holding the ticket open) is never retried and the board shows the old cause until it changes again

Evidence: plugins/factory/scripts/factory.py:5345
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] the `if c not in split: continue` branch serves only hand-built split dicts, since `ready_split()` and `idle_split()` always return every cause and splits are never stored

scripts/metrics.py:1892: the `if c not in split: continue` branch serves only hand-built split dicts, since `ready_split()` and `idle_split()` always return every cause and splits are never stored

Evidence: scripts/metrics.py:1892
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [contract] `_seconds_of()` lets `NaN`/`Infinity` through (`json.loads` accepts both), and `machine_spans()` then raises (checked: `ValueError: cannot convert NaN to integer ratio`).

scripts/factory_records.py:1997: `_seconds_of()` lets `NaN`/`Infinity` through (`json.loads` accepts both), and `machine_spans()` then raises (checked: `ValueError: cannot convert NaN to integer ratio`). Add `math.isfinite(value)` to the guard so a hand-edited row reads as 0, as the "Never raises" docstring promises

Evidence: scripts/factory_records.py:1997
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F6. [important] [correctness] R13 has no test that would fail without the `closing.py` wiring.

tests/test_archive.py:2519: R13 has no test that would fail without the `closing.py` wiring. No close test puts `runs/machine-waits.jsonl` on a branch, and the two close tests (lines 2519 and 2604) expect `wait_pool`, `wait_memory`, `idle_pool` and `idle_memory` to be 0. Removing `machine_spans(...)` from `_ready_split()`, or `pool`/`memory` from `_idle_split()`'s `timed`, would still pass. `test_a_wait_recorded_twice_counts_once` calls `idle_waits()` and `idle_split()` directly. Add a close test that commits rows inside both the idle window and the ready window, and asserts the four fields are non-zero, `idle_slot` is 0 and each split still adds up.

Evidence: tests/test_archive.py:2519
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] R10 says a step appends a row, but no test has two waits in one change folder.

tests/test_machine.py:1059: R10 says a step appends a row, but no test has two waits in one change folder. `_append_wait()` writing with `append=False`, so each wait overwrites the last, would pass every test. Add one that makes the same folder's step wait twice and asserts two rows, the first unchanged.

Evidence: tests/test_machine.py:1059
Class: test review, round 1
Disposition: fixed
By: test

## F8. [important] [correctness] R2 says the ticket is rewritten each time the reason changes, and the spec's edge case says a switching wait splits its seconds between the two causes.

tests/test_gate_queue.py:755: R2 says the ticket is rewritten each time the reason changes, and the spec's edge case says a switching wait splits its seconds between the two causes. Every test waits under one cause only, so noting only the first cause, or charging the whole wait to one bucket, would pass. Add one test that waits under memory and then under slots (or the reverse). It should assert that the ticket's `cause` changes and that the row has both `pool > 0` and `memory > 0`.

Evidence: tests/test_gate_queue.py:755
Class: test review, round 1
Disposition: fixed
By: test

## F9. [important] [correctness] R7 and R16 say reading the machine opens and takes no slot lock, and no test could fail on that.

tests/test_board.py:4539: R7 and R16 say reading the machine opens and takes no slot lock, and no test could fail on that. The test compares names and mtimes, so a `machine_use()` that tried each `SLOT_NAME` lock (the alternative the spec rejects) would pass. Record the paths passed to `os.open` or the lock helper during `sdlc.machine_use()` and `board.state()`, and assert none is a slot lock.

Evidence: tests/test_board.py:4539
Class: test review, round 1
Disposition: fixed
By: test

## F10. [nit] [correctness] `"memory pressure" in strip` is already satisfied by the queue row's cause, so the band's memory reading and its time are never asserted on the page; write a reading and assert `memory: under pressure at`

tests/test_board_browser.py:328: `"memory pressure" in strip` is already satisfied by the queue row's cause, so the band's memory reading and its time are never asserted on the page; write a reading and assert `memory: under pressure at`

Evidence: tests/test_board_browser.py:328
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [nit] [correctness] the static page test passes if `card()` stops calling `machineWait(c.machine_wait)` or `render()` stops passing `st.machine`, and the browser test skips without Chromium; assert both call sites

tests/test_board.py:4593: the static page test passes if `card()` stops calling `machineWait(c.machine_wait)` or `render()` stops passing `st.machine`, and the browser test skips without Chromium; assert both call sites

Evidence: tests/test_board.py:4593
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F12. [nit] [correctness] only `dominant` values `slots` and `none` are tested, so the `memory` value and its "memory dominates" text could be wrong unnoticed

tests/test_retro.py:6867: only `dominant` values `slots` and `none` are tested, so the `memory` value and its "memory dominates" text could be wrong unnoticed

Evidence: tests/test_retro.py:6867
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F13. [nit] [correctness] `read_hold()` and `read_reading()` have no test for corrupt or half-written content, which the board has to survive

scripts/factory_records.py:1957: `read_hold()` and `read_reading()` have no test for corrupt or half-written content, which the board has to survive

Evidence: scripts/factory_records.py:1957
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F14. [important] [context] it says close splits `ready_wait` "as six fields right after it", but the list that follows now names eight (`READY_CAUSES`: checks, asked, train, pool, memory, gate, slot, rest).

docs/REFERENCE.md:2111: it says close splits `ready_wait` "as six fields right after it", but the list that follows now names eight (`READY_CAUSES`: checks, asked, train, pool, memory, gate, slot, rest). Change "as six fields" to "as fields", as `scripts/metrics.py`'s docstring now does.

Evidence: docs/REFERENCE.md:2111
Class: docs review, round 1
Disposition: fixed
By: docs

## F15. [important] [context] it says close splits `idle` "as five fields right after `idle=`", but the list now names seven (`IDLE_CAUSES`: decide, asked, pool, memory, gate, slot, rest).

docs/REFERENCE.md:2127: it says close splits `idle` "as five fields right after `idle=`", but the list now names seven (`IDLE_CAUSES`: decide, asked, pool, memory, gate, slot, rest). Change "as five fields" to "as fields".

Evidence: docs/REFERENCE.md:2127
Class: docs review, round 1
Disposition: fixed
By: docs

## F16. [important] [context] the `pipeline` paragraph lists the records it is read from without `runs/machine-waits.jsonl`.

docs/REFERENCE.md:1754: the `pipeline` paragraph lists the records it is read from without `runs/machine-waits.jsonl`. Line 1787 says the report's *Speed* section "shows the gates and the landing", but it now also prints the waits for the machine (`_machine_text()`). Add `runs/machine-waits.jsonl` to the list and add "and the waits for the machine" to the *Speed* sentence. Also add a pointer such as "`machine`, those rows' waits by step and cause (see *Metrics*)" rather than repeating the text at line 2145.

Evidence: docs/REFERENCE.md:1754
Class: docs review, round 1
Disposition: fixed
By: docs

## F17. [nit] [context] the edited line "and `wait_rest`, … A moment two of the timed ones share counts" runs well past the file's wrap width; rewrap the paragraph

docs/REFERENCE.md:2118: the edited line "and `wait_rest`, … A moment two of the timed ones share counts" runs well past the file's wrap width; rewrap the paragraph

Evidence: docs/REFERENCE.md:2118
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F18. [nit] [context] the `runs/` file tree has no `runs/machine-waits.jsonl` line.

plugins/factory/README.md:699: the `runs/` file tree has no `runs/machine-waits.jsonl` line. It is described under *The gate queue*, and the tree already leaves out `ready-waits.jsonl`, so this is optional

Evidence: plugins/factory/README.md:699
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F19. [nit] [correctness] `_holder(..., seconds=1.0)` leaves under a second for the waiter to get past its grace while the slot is still held.

tests/test_gate_queue.py:816: `_holder(..., seconds=1.0)` leaves under a second for the waiter to get past its grace while the slot is still held. On a loaded machine it could miss the `slots` wait and fail `noted == [...]`. Release the holder once the ticket reads `slots` instead of on a timer

Evidence: tests/test_gate_queue.py:816
Class: code review, round 2
Disposition: recorded
Theme: tests
Cost: S
Value: med
By: code

## F20. [nit] [context] the rework's edits to the `pipeline` paragraph left lines 1755, 1763 and 1789 well past the wrap width; rewrap it along with the other one (the long line cited above is now 2119)

docs/REFERENCE.md:1755: the rework's edits to the `pipeline` paragraph left lines 1755, 1763 and 1789 well past the wrap width; rewrap it along with the other one (the long line cited above is now 2119)

Evidence: docs/REFERENCE.md:1755
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
