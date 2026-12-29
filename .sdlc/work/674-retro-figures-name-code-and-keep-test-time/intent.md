---
id: 674
slug: retro-figures-name-code-and-keep-test-time
tier: 2
impact: minor
stage: shipped
created: 2026-12-29
opened: 2026-12-29T14:14Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-29-5
depends_on:
serves: [O4]
origin: self
---

# 674 — The retrospective's figures name code and keep test time

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The retrospective already reports on tests and on structure, but neither report names the code
that costs most.

- **Its architecture lists are crowded out.** `indicators.hotspots()` and `co_change()` rank every
  path together. Read on 2026-12-29, 3 of the top 10 hotspots were code (3 docs, 4 tests) and 1 of
  the top 10 pairs was code with code. Both read the last 30 closed changes (`ARCH_LOOKBACK`),
  against 124 closed since the last retrospective.
- **Its report keeps no test time.** None of the 8 committed reports under `.sdlc/retros/` has a
  Tests section, so no retrospective can say whether the suite grew or which file's share rose.
- **In this repo the timed pass never finishes.** `retro.test_times` runs the whole suite under a
  600 second limit; the suite takes 7 min 48 s on a quiet machine and longer while factory runs
  hold it, and the direction doc records that it "ran out its 600 seconds again". No test has
  been named for its time.
- **Nothing shows what a code unit costs the tests.** A measured run started 576,501 child
  processes; the largest rows were test code itself (60,527), `factory.py:_changed_with_fork`
  (35,795) and `sdlc.py:_config_at` (23,550), and the fake `gh` was started 16,484 times. A
  process count held within 0.2% across two machines where seconds differed 2.7 times. No list
  the retrospective prints shows any of it.

## Outcome

For any host:

- `architecture`'s hotspot and pair lists are cut per kind, so the code list holds ten code files
  and the pair list its code-with-code pairs.
- The committed report holds a `## Tests` section: total seconds, cases and the top files' seconds
  and shares, each against the last report. A host with only `retro.test_times` set gets it with
  no other setup; a host with none gets one sentence and no error.
- The reference says when a suite near the limit should read a kept report, that a missing or
  stale one exits non-zero, and that a trend means something only between reports from the same
  kind of run.

In this repo alone:

- `sdlc.py retro` gives `tests.times.state` `ok` with about 11,396 cases while factory runs hold
  the machine, read from a report a full run left. With that report missing or stale the state is
  `failed` with the reason, never old figures.
- The report's `## Indicators` holds `test processes` rows per code unit, with a row for the
  tests' own starts and one for each stand-in program. A missing or stale tally reads
  `failed: exited N`, never zero.

- **Moves O4:** the retrospective's architecture pass and its next direction can cite the code
  unit and the test file that cost most, from figures the committed report keeps.

## Adds or removes

It adds a report section (`## Tests` in `templates/retro.md`), a per-kind cut of two existing
lists, a pure function that sums a JUnit report per file, and reference guidance; and, in this
repo, one measuring module under `tests/`, one script under `.sdlc/` and a changed
`retro.test_times` command. It adds no skill, command, config key, guide, agent or status nudge.

A host's own indicator row for total test seconds would need no plugin change, but it would not
do in place of the Tests section: an indicator row is one number, so it cannot carry the top
files' shares, and the next report could not say which file's share rose. Removing something
underneath does part of it: the per-kind cut replaces the mixed lists, it does not sit beside
them.

## Affected

- **Area:** the retrospective's architecture and tests passes and its committed report; this
  repo's own retro config and test harness.
- **Files & components:** `scripts/indicators.py` (`hotspots`, `co_change`, a per-file sum beside
  `junit_times`), `scripts/retro.py` (`_architecture`, `_lookback`, `render_report`),
  `templates/retro.md`, `scripts/sdlc.py` (`TEMPLATE_READS` if the section is read back),
  `docs/REFERENCE.md`, `skills/retro/SKILL.md`, `.sdlc/setup.json`; in this repo
  `.sdlc/config.toml`, a new `.sdlc/*.py`, a measuring module under `tests/`; tests in
  `tests/test_indicators.py` first.
- **Downstream:** every host's retrospective report and the Quality insight's bundle, which
  carries `architecture`. The lists' only other readers are the skill's prose and the reference.
  The survey seed, `2026-12-29-6`, reads test times from the new section.
- **Contracts:** `templates/` is `[review] irreversible`; `TEMPLATE_READS` and `drift` (the change
  runs `sdlc.py record`); `indicators.py` stays pure; the report runs no host command but
  `retro.indicators`, and `retro --report` never runs `retro.test_times`; `retro-commit` builds
  the report under the main lock; no raw host output reaches the report or an insight agent; the
  "five writes made with no WAIT" sentence and its test, if the plugin keeps new state; a new
  `.sdlc/*.py` joins the Windows rules; `GIT_PER_CHANGE` bounds any new git read in `retro()`.

## Constraints

- The plugin learns neither the test runner nor what a unit means, and never turns a class name
  into a path.
- No `crosses`, `regrew` or `series` signals; no widened due rule from git signals; no plugin-side
  join of host rows with the git lists; no host rows to the insight agents; nothing printed at
  ship. The design notes say why each was turned down.
- The measuring module is off unless asked for, leaves `tests/conftest.py`'s and
  `tests/in_process.py`'s process wrapping working, and never changes a run's exit.
- No gate, `check.sh`, workflow or `tests/remote_gate.py` loads the measuring module in this
  change unless its cost on a run has been measured first.
- This change's own tests go where the logic is: pure functions in `tests/test_indicators.py`,
  `tests/test_retro.py` only where a repo is needed.
- Entry `2026-12-29-4`, being built as 672, also edits `scripts/retro.py` and its tests.

## Open questions

- ~~One change, as asked here, or two: this repo's measuring first, then the plugin's part? The
  design notes recommend two; they share no file, and the plugin's part edits `templates/`.~~ Resolved: one change, approved as drafted, in parts A (R14–R23) and B (R1–R13) that share no file
- ~~Which run leaves the JUnit report and the process tally: a by-hand command, as the impact map
  is built, or a gate? The notes recommend by hand at first.~~ Resolved: a by-hand build, `tests/suite_tally.py build`, as the impact map is built; no gate loads it here (spec R17, R18)
- ~~When is a kept report stale? The notes recommend a fixed age in days.~~ Resolved: when its record is over two days old, `MAX_AGE`, as the impact map's is (spec R19–R21)
- ~~What names the rows that are not a code unit (the tests' own starts, each stand-in program)?~~ Resolved: `tests/` for the tests' own starts, and each stand-in's tracked path: `tests/fake_gh.py`, `tests/conftest.py::FAKE_CLAUDE` (spec R15)
- ~~Is the measuring module kept in the repo, and where?~~ Resolved: yes, as `tests/suite_tally.py`, off unless `SUITE_TALLY_DIR` is set (spec R14)
- ~~How do the test figures reach the committed report: state `retro` keeps for `retro-commit` to
  render, the report running `retro.test_times` itself, or a draft the skill writes after the yes?~~ Resolved: state `retro` keeps in the git common dir, `TESTS_READING`, which `retro-commit` renders; a sixth write with no WAIT (spec R6, R9, R12)
- ~~Does the lookback widen to the window, how does the pair threshold scale with it, and does the
  pruning pass keep the last 30?~~ Resolved: not widened: `ARCH_LOOKBACK` stays 30, the pair threshold and the pruning pass are unchanged (spec R3)
- ~~Do the lists change shape in place, keyed by kind, or gain per-kind keys beside them?~~ Resolved: in place, keyed by kind, with a `mixed` pair list for pairs across kinds (spec R1–R3)
- ~~Does the due rule change here? The notes recommend not.~~ Resolved: no: the due rule is unchanged
- ~~Is the Tests section listed in `TEMPLATE_READS`, which is breaking for a host's override, or
  optional as the pillar sections are?~~ Resolved: optional: `TEMPLATE_READS` is unchanged, as for `{{experience}}` (spec R10)
