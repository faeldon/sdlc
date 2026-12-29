# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-29-3] [idea] One sdlc.py command asks git each question once

One `sdlc.py` command asks git the same read-only question several times: preflight and ship read a
change's diff and status once per report part, status and the board list the worktrees and check the
ignore rules repeatedly, and `main()` asks for the repo root twice. Read each fact once per command
and hand it down, with no longer-lived cache, so a write or a later command still asks git afresh.
An estimated 32,000 to 43,000 fewer git processes in a test run, and a few fewer on every command a
person runs. Scope, evidence and what was turned down are in its design notes, from the test-speed
review of 2026-12-29.
Theme: git-reads
Raised 2026-12-29.

## [2026-12-29-4] [idea] Close and the retrospective read committed text once

Close and the retrospective ask git for the same committed text many times in one command: the
register twice in a row, a change's intent up to ten times in a close, one process per record file,
and three per closed change in the history walk. Read each once, each behind a test that pins
today's answers. Fewer git processes in the suite, and a faster retrospective, whose reads grow with
every close. Scope, evidence and what was turned down are in its design notes, from the test-speed
review of 2026-12-29.
Theme: git-reads
Raised 2026-12-29.

## [2026-12-29-5] [idea] The retrospective's figures name code and keep test time

The retrospective's hotspot and pair lists are crowded by docs and tests (3 of the top 10 hotspots
and 1 of the top 10 pairs are code), and its report keeps no test times, so it names neither the
code that costs most nor a slow test. For any host: cut the lists per kind, let the lookback cover
the window, and keep a Tests section with its trend in the committed report. In this repo alone:
read test times from a kept report, since the timed pass runs out its 600 seconds, and add an
indicator printing test processes per code unit.
Scope, evidence and what was turned down are in its design notes, from the research of 2026-12-29.
Theme: retro
Raised 2026-12-29.

## [2026-12-29-6] [idea] A survey of tests and structure the retrospective points at

The retrospective's pruning pass names at most ten slow cases and reads no test or code. Add one
read-only skill that reads the costliest test files, the test harness and the functions the tests
pay for, has a second reader try to refute each finding, and writes one report with a Tests list
and a Code list, printing the seeds for the person to file. One question prices its agent runs
first, and the retrospective names the command when a deeper look is due.
Scope, evidence and what was turned down are in its design notes, from the research of 2026-12-29.
After: 2026-12-29-5
Theme: retro
Raised 2026-12-29.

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

## [2026-12-29-11] [idea] The board's seed filters say where each seed has got to

The Seeds drawer's four filters mix two questions, whether work has started and whether someone
ranked the seed, so they overlap: a seed whose spec is being drafted still shows under "Needs a
decision", and a seed waiting on another is counted nowhere. Replace them with Not started, In
progress and All, and make the number on the Seeds button the Not started count: every seed in
the register that no draft and no open change has taken, a waiting one included.
`status` words its groups and count the same way, so the two never disagree.
Theme: board
Raised 2026-12-29.
