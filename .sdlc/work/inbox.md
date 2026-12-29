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
