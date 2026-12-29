# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-29-1] [idea] The tests' fake gh runs in the test's own process

Tests that touch GitHub start a Python interpreter for every `gh` call: 16,484 starts and about
704 of 8,171 test-seconds in a measured run. Run the fake `gh` in the test's own process, behind the
tracker's one `gh` function, and keep a small named set of tests on a real process. Tests only,
apart from routing the tracker's one stray `gh` call through that function.
Scope, evidence and what was turned down are in its design notes, from the test-speed review of
2026-12-29.
Theme: tests
Raised 2026-12-29.

## [2026-12-29-2] [idea] Tests launch fewer children, parse the scripts once and wait on events

Three savings that touch no shipped script. Run `sdlc.py` in the test's own process in the seed and
spike tests, which start 548 of a measured run's 827 `uv` children, and in a few smaller launches.
Parse the scripts once in the tests that read their source. Replace wall-clock assertions and fixed
sleeps, which a busy machine can fail with nothing wrong in the code, with waits on what happened.
Scope, evidence and what was turned down are in its design notes, from the test-speed review of
2026-12-29.
Theme: tests
Raised 2026-12-29.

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
