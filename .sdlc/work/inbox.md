# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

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

## [2026-12-29-11] [idea] The board's seed filters say where each seed has got to

The Seeds drawer's four filters mix two questions, whether work has started and whether someone
ranked the seed, so they overlap: a seed whose spec is being drafted still shows under "Needs a
decision", and a seed waiting on another is counted nowhere. Replace them with Not started, In
progress and All, and make the number on the Seeds button the Not started count: every seed in
the register that no draft and no open change has taken, a waiting one included.
`status` words its groups and count the same way, so the two never disagree.
Theme: board
Raised 2026-12-29.

## [2026-12-29-10] [idea] Fold the docs pass's file listing into the shared diff reading

Left undone by 671-sdlc-commands-read-git-once, carried forward when it landed: `_docs_applies()` lists every file in the change's checkout (`ls-files --cached --others`) once in each `preflight` and `ship`, beside the diff those commands now read once. It answers another question than the diff's, so 671 left it; a reading that holds both could fold it in.
See .sdlc/work/671-sdlc-commands-read-git-once/notes.md in its commit.
Raised 2026-12-29.
