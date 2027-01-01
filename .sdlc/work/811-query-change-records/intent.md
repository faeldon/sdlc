---
id: 811
slug: query-change-records
tier: 2
impact: minor
stage: shipped
created: 2027-01-01
opened: 2027-01-01T00:29Z
updated: 2027-01-01
shipped: 2027-01-01
idea: [2027-01-01-2, 2027-01-01-1]
depends_on:
serves: [O4]
origin: host
---

# 811 — Query a repo's change records, and see when a test last failed

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Git history holds a lot about each change: its checks and which tests failed, its reviews, agent
sessions, costs and step times. Two things are hard to get out of it.

- **Each new question needs a new script** (`2027-01-01-2`). The records are text spread over
  thousands of files in the commits before each `Close`. `sdlc.py retro` answers the questions it was
  written for. Any other one, asked by a person or a skill, starts with parsing the files again.
- **Nothing says when a test last failed** (`2027-01-01-1`). A check added because models kept making
  a mistake may stop earning its time as models improve. `retro.test_times` gives each test's
  seconds, and `gate_fail` counts a change's failed gates. Neither says which test failed, when, or on
  which model, so nobody can tell a check that still catches mistakes from one that no longer does.
  It was raised from use in another repo.

The answers are there and cheap to read. In this repo's history, read on 2027-01-01, 136 of 1,357
gate records hold a failed attempt and 130 of those name a test: 131 distinct tests, of about 6,400
test functions. A prototype put 695 changes, 7,246 agent sessions, 1,472 gate attempts and 283 test
failures into a 636 KB SQLite file in 0.25 seconds.

## Outcome

- One command rebuilds a SQLite file of the repo's change records from git history, runs a query on it
  and prints the rows. The query can't change the file, open another one or reach anything else.
- The file holds nothing git doesn't. It is never committed, and deleting it loses nothing.
- Its tables cover at least the closed changes, their agent sessions, their gate attempts and the tests
  each failed attempt named.
- `/sdlc:retro` shows, for its slowest tests and for any test the repo names as a guard, in how many
  recorded gates each failed, when it last did, and the model and Claude Code version then.
  `/sdlc:survey` reads the same figures for the tests it lists.
- Those figures say that they undercount: a failure fixed before a gate, or found outside one, leaves
  no record. A test with no recorded failure is never called useless, and none is removed.
- Rows from the other repos on the person's hosts list hold only numbers and fixed words, and a label
  that isn't the repo's name: no title, path, test name or prose.
- A host with no factory records, no `retro.test_times` or no guard named gets a plain "nothing
  recorded" where a figure would be, and no error.
- **Moves O4:** a retrospective can cite when a costly test last caught something, and a question it
  wasn't written for can be answered from the same evidence.

## Adds or removes

It adds a command, a module that builds the file, a way for a repo to name its guard tests, and a few
figures in the retrospective and the survey.

Nothing underneath can go instead. Git can't be queried by field, and Claude Code's own telemetry
(OpenTelemetry) never sees a gate record or which test failed. The file is rebuilt on each use rather
than updated in place, so there is no sync, no staleness rule and no migration to add. Where the
retrospective's own reading of history can move onto it and lose code, it should, with every figure
unchanged. That isn't required here.

## Affected

- **Area:** reading history; the retrospective's and the survey's test figures.
- **Files & components:** a new module in `scripts/`, loaded by path; `scripts/sdlc.py` (the
  subcommand, and the config key if guards need one); `scripts/retro.py` (`_tests()`, `_times()`,
  `survey()`, the report's `## Tests`); the readers already in `scripts/run_records.py`
  (`read_gate_attempts()`, `parse_costs()`) and `scripts/metrics.py` (`parse_trailers()`);
  `skills/retro/SKILL.md`, `skills/survey/SKILL.md`; `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`,
  `docs/FEATURES.md`.
- **Downstream:** every host that runs `/sdlc:retro` or `/sdlc:survey`.
- **Contracts:** no host named in anything committed or printed (`_host_safe()`); modules loaded by
  path; what is in `READ_ONLY` and `ALLOW_RULES`; the scripts run on Windows; `retro` is read-only but
  for its report, and never edits or deletes a test.

## Constraints

- Git stays the only source. No service, no network and no new dependency: `sqlite3` is in Python's
  standard library.
- The file is state in the git common dir, never in a tree.
- The existing readers are reused. A second parser of the same records would drift from them.
- A gate record keeps only the last 80 lines of its output, so a name may be missing. The figures are
  minimums.
- No list of every test that never failed: about 98% of this repo's would be on it.
- Out of scope: Claude Code's telemetry, any cloud store, recording failures caught before a gate, and
  switching a quiet check off to see whether its mistake returns.

## Open questions

- ~~What is the command called, and do any questions get a name of their own, such as `last-failed`?~~
  Resolved: `sdlc.py records`, with `--schema`; no question gets a name of its own.
- ~~How does a repo name its guard tests: a config key, or a marker in the test?~~ Resolved: a config
  key, `retro.guards` (R9).
- ~~What makes a test quiet: days, recorded gates, or a change of model? Or does the report show the
  facts and leave the word out?~~ Resolved: the report shows the facts and never uses the word (R11).
- ~~How is a failed test recognised for any runner?~~ Resolved: by the names `retro.test_times` gives,
  kept for later queries and looked for in the failed attempts' output (R6, R7).
- ~~May a skill run the command without asking, given that the query text is the model's own?~~
  Resolved: no (R17).
- ~~Do changes built by hand hold enough records to be worth tables of their own?~~ Resolved: no, they
  share the tables (Design).
