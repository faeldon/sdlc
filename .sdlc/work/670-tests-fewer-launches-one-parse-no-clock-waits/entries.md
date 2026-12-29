# 670-tests-fewer-launches-one-parse-no-clock-waits — entries

## [2026-12-29-7] [idea] Add a communicate seam in sdlc.py so the timed-out-scope test can shorten its limit

Left undone by 670-tests-fewer-launches-one-parse-no-clock-waits, carried forward when it landed: `tests/test_host_cases.py`'s `test_a_timed_out_scope_takes_its_children_with_it` keeps its real 3 s limit: `sdlc.py` calls `proc.communicate()` there directly, with no `_communicate_whole` seam a test could wrap, and R22 keeps `scripts/` unchanged. A seam there would let it shorten only the hanging scope's limit, as the acceptance tests now do.
See .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/notes.md in its commit.
Raised 2026-12-29.

## [2026-12-29-8] [nit] send the remaining REAL_SDLC calls through sdlc_stand_in

Left undone by 670-tests-fewer-launches-one-parse-no-clock-waits, filed as a nit when it landed: `tests/test_factory_tune.py` still sends `REAL_SDLC` through a real launcher in the tests past `_no_core_run`, beyond the one R5 keeps; they could go through `sdlc_stand_in` too.
See .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/notes.md in its commit.

Theme: tests
Paths: tests/test_factory_tune.py
Cost: S
Value: low
Raised by: 670-tests-fewer-launches-one-parse-no-clock-waits

## [2026-12-29-9] [idea] Make the in-process guard also refuse sh -c children that run sdlc.py

Left undone by 670-tests-fewer-launches-one-parse-no-clock-waits, carried forward when it landed: Three of R2's five tests (`test_open_seed_writes_the_approved_intent`, `test_spike_check_holds_the_pool_and_writes_no_record`, `test_spike_runs_only_git_and_sdlc`) pass unmarked under the in-process mode, because their child is a `sh -c`, the stand-in, or their own `Popen`. Only `test_the_boundary_set_is_named` holds their mark. A guard that also refused `sh -c "…sdlc.py…"` would catch the first two.
See .sdlc/work/670-tests-fewer-launches-one-parse-no-clock-waits/notes.md in its commit.
Raised 2026-12-29.
