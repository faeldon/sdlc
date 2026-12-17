---
id: 429
slug: escape-figures-read-fairly-and-records-read-once
kind: spec
created: 2026-12-17
updated: 2026-12-17
---

# 429 — The retrospective's escape figures read fairly, and each change's records are read once · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

**Escapes by the window the introducing change closed in (2026-12-10-1)**

1. R1. `bugs_retro()`'s `rate` gains a `by_close` reading for this window and the one before it. Its `escapes` count is every attributed bug, open or fixed and whenever reported up to today, whose introducing change (resolved by `introducer()`, so by `names_change()`) closed in that window. Its `changes` count is the changes closed in that window, and its `rate` is the first over the second. A test fails if a bug from a change closed in this window but reported after it is left out, or if a bug from a change closed before the window is counted.
2. R2. `rate.window` gains `older`, the escapes reported in this window whose introducing change closed before the window began, and `unplaced`, those whose introducer isn't a closed change in history. A test with one escape reported in the window against a change closed two windows earlier fails unless `older` is 1 and the reported-window rate still counts it.
3. R3. The report's Escapes part names each reading: the existing row is labelled as counted by report date, and a line beneath it gives the by-close rate for this and the previous window, with how many of this window's escapes came from older changes. A `render_report()` test fails if either label or the `older` count is missing.
4. R4. The reported-window rate, its `previous`, its `trend`, `window.by_way`, the scorecard's `Escape rate` rows and `process.escapes` keep their meaning and values. Existing tests in `tests/test_bugs.py` and `tests/test_retro.py` that pin them pass unedited, and a new test fails if adding R1's reading changes `rate.window.rate` on a fixture with older escapes.

**Versions over an equal horizon (2026-12-10-2)**

5. R5. `rate.by_version` gives, for each plugin version at close (`_plugin_version()`, `mixed` and `unrecorded` left out), the changes closed with it and the attributed bugs reported within `ESCAPE_HORIZON_DAYS` of their introducing change's `close_date`. That is a module constant, 28, and not a config key. A test fails if a bug reported on day 29 after its change closed is counted, or one on day 28 isn't.
6. R6. A version is a `shown` row only once its newest change closed at least `ESCAPE_HORIZON_DAYS` before `today`. A younger version goes in `not_yet` with the date it reaches the horizon, and never gets a rate. A test with a version whose last change closed 10 days before `today` fails if it has a rate or is missing from `not_yet`. The report shows the shown rows in `_version_order()` and names the `not_yet` ones in one line.

**A finding counts against an escape only when it names it (2026-12-10-3)**

7. R7. Each finding on an escape's review gets `names`:
   - true when the escaped bug's text cites the finding, which means its own id (`F<n>`) together with the introducing change's number or slug, or the finding's `Class:` quoted whole (case and whitespace folded);
   - true when the finding's title, class, evidence or reason holds the bug's id;
   - false when the bug's text was read and does neither;
   - null when the bug's text couldn't be read.

   Each escape row gains `named`, the count of findings with `names` true. A test with a finding whose `Evidence:` shares the bug's file but which the bug never cites fails unless `on_paths` is true and `names` false. A bug whose text cites `F1` of its change must give `names` true for F1 alone.
8. R8. A fixed bug's text is read from the register as the fixing change's own commit held it, where close had not yet retired the entry, and an open bug's from `bug_entries()`. A test with a fixed bug whose entry is missing at that commit fails unless its findings' `names` is null, never false.
9. R9. `on_paths` is kept as it is, and `_on_paths()` is unchanged, since the factory's `on_paths()` copy and its eval scoring stay pinned by `tests/test_factory_eval.py`. `docs/REFERENCE.md` and `skills/retro/SKILL.md` call it "shares a file", never evidence that the review saw the bug, and the retro skill's layers read `names`. Checked by a `checks.md` section, *Escape findings read by names*, that greps both files for `names` in the escape paragraph and for `on_paths` described as sharing a file.

**Each change's records read once (2026-12-16-3)**

10. R10. Before any memo code, the build records in `notes.md`, under `## Git reads per retro()`, the git processes one `retro()` starts by calling function on a fixture of about ten factory changes, and `tests/test_retro.py`'s summed durations. After the memo it records the same two figures again. Checked by a `checks.md` section, *Profile recorded*, that fails unless the heading holds both a before and an after table.
11. R11. `sdlc.py` gains `git_memo()`, a context manager, and `_GIT_MEMO`, through which `_git()` keeps the answer of a read of refs and objects. The kept reads are `show` (not of an index path), `log`, `ls-tree`, `rev-parse`, `merge-base`, `rev-list`, `cat-file` and a two-revision `diff`, each keyed by root and argv. Any other git command empties it first. It serves the main thread alone, is opened only by `retro()`, `retro_report()` and `retro_insights()`, is the same memo when opened again inside itself, and is emptied on exit, an exception included. Nothing is written to disk. The tests are:
    - after `retro()` returns or raises, `sdlc._GIT_MEMO` is None;
    - a read made outside any `retro()` call is never kept;
    - core's read-or-write classifier gives the same class as `factory.py`'s `_git_class()` on a fixed list of argvs, a pinned copy.
12. R12. Host commands stay outside the memo: `_evidence()` runs each command with the memo suspended and emptied after (as `factory.py`'s `git_memo_off()`), and `cmd_retro_commit()` never opens one. A test whose stand-in command asserts `sdlc._GIT_MEMO is None` while it runs fails otherwise.
13. R13. The memo changes no figure. On one fixture of hand-built and factory changes with escapes, `retro()` returns an equal dict and `retro_report()` byte-identical text with the memo open and with `sdlc.git_memo` replaced by a context that opens nothing. A test fails on any difference.
14. R14. A test counts the git processes `_git()` starts in one `retro()` on fixtures of N and N+k factory changes. It fails if the per-change increase exceeds the bound R10's after-profile sets, written into the test as a number. That bound must be below R10's before-profile per-change count.

**Gate**

15. R15. `./check.sh` passes: ruff, the formatter check, the suite with `tests/test_windows.py` and `tests/test_nothing_local.py` included, and `claude plugin validate --strict`.

## Design

**Facts checked in the code.**
- `bugs_retro()` (`scripts/retro.py` ~4893) already holds `history`: every closed change, read with `read=True`, so each has `close_date`, `metrics` and `sha`.
- It also holds `introducer()`, which resolves a bug's `Introduced by:` once with `names_change()`.
- `attributed`: each attributed bug as `(reported, introduced_by)`.
- `window_rate()`, which counts by `reported` alone.
- `_plugin_version()` (~984) reads a closed change record's `Sdlc-Runtime` `plugin=`. `_cost()` already groups by it.
- `_on_paths()` has a copy in `factory.py` (`on_paths()`, ~10762), pinned identical by `tests/test_factory_eval.py::test_on_paths_is_sdlc_s_own`. The eval's `cmd_score` uses it to score a reviewer's `CHANGE:` line, which is a different question from this one.
- No `retro.py` code runs on threads; `board.py` does, so the memo serves only the main thread.
- `sdlc._git()` (~815) has no memo. Only the factory has one, `git_memo()` and `_git_class()` (`factory.py` ~545–695).

**R1–R4, by close.** Inside `bugs_retro()`, `attributed` keeps a third field, the introducer's `close_date` from `history`, or None if it is unplaced. A second function beside `window_rate()`, `close_rate(first, last, closed)`, counts the attributed bugs whose introducer's close date falls in `[first, last)`, with no bound on `reported`.
- `now["by_close"]` is computed over `changes`, and `before["by_close"]` over the previous window's closed count, which `bounds` already gives.
- `now["older"]` counts the reported-in-window bugs with a close date before `start`, and `now["unplaced"]` those with none.
- `window_rate()` itself, `by_way` and `trend` are untouched, so R4 holds by construction.
- `process_views()`'s `escapes` block passes `by_close`, `previous_by_close` and `older` through, as new keys beside the old ones.
- `render_report()`'s escapes table relabels the `Rate` and `Previous rate` headers "by report date" and appends one sentence. The scorecard's figure names, which the next report reads back by name (`_last_rows()`), are unchanged.

**R5–R6, versions.** `ESCAPE_HORIZON_DAYS = 28` is a constant beside `RATE_MIN_CHANGES`, not a key, as `RETIRE_AFTER` is. For each change in `history` with a single recorded version:
- it counts toward its version's `changes`;
- an attributed bug counts toward its introducer's version when `sdlc._days_between(close_date, reported) <= ESCAPE_HORIZON_DAYS`.

A version is shown once `today - max(close_date) >= ESCAPE_HORIZON_DAYS`, so every shown row has had the same horizon on every change. Otherwise it goes in `not_yet` with `max(close_date) + horizon`. The data is all history, since a version spans windows, and the report renders the shown rows with `_table()` in `_version_order()`.

**R7–R9, names.** A new pure `_names(finding, bug_text, bug_id, change)` returns True, False or None by R7's rule. "The change's number or slug" is matched with `names_change()`-style tokens, never `[:3]`. The bug text comes from two places:
- An open bug uses `bug_entries()`' `text` and title.
- A fixed bug uses the register at the fixing change's `rec["sha"]`. That is the change's own commit, where close has not yet retired the entry. The register is parsed once per fixing change, in a dict local to `bugs_retro()`, with `parse_entries()` on `work_rel()`'s `inbox.md`. A missing entry gives None.

`marked` adds `names` beside `on_paths`, and the row adds `named`. The skill's three layers become: no finding that `names` it; a finding that `names` it answered `wrong`, `minor`, `intentional` or `recorded`; or `unknown`. `on_paths` stays mentioned as "shares a file only", which keeps `test_retro_proposes_review_changes_as_seeds_and_never_writes_them`'s word list true.

**R10–R14, the memo.** The memo goes in `sdlc.py`, not `retro.py`. The repeats sit in three places: `closed_changes()`, which is called with the same span by `report_figures()` and `bugs_retro()`, and with `read=False` by `_rework()`, `_lookback()` and `_previous_window()`; `factory_records` through `_records_at()`; and `_review_at()`. A memo in `retro.py` would reach only the second.

`_GIT_MEMO: dict | None = None`, and `git_memo()` is shaped as the factory's: it opens on the main thread when none is open, yields, and sets None in `finally`. `_git()` asks a core copy of `_git_class()` (`_GIT_KEPT` and the `diff` rule), keyed `(str(root), args)`. A failure is kept as None, as the factory keeps one. A `write` class empties the memo. `retro.py` reaches it as `sdlc.git_memo`, read at call time, so a test's stand-in reaches it through the live binding.

`retro()`, `retro_report()` and `retro_insights()` each wrap their body in `with sdlc.git_memo():`. `_evidence()` wraps each host command in a suspension that sets `_GIT_MEMO` to None and restores it emptied, as `git_memo_off()` does. `hosts_figures()` reads other repos; the key's root keeps those apart. A symbolic ref (`main`) is safe to keep because nothing in a `retro()` call writes a ref; the one thing that could, a host command, runs suspended.

The order is fixed by the intent: the profile first (R10), then the memo, then the bound (R14) set from the after-profile. If the profile shows a repeat the memo can't reach, such as the same record read under two different argvs, the plan routes both reads through one argv. If it shows `bugs_retro()`'s whole-history `closed_changes(read=True)` dominating, that is recorded as a seed and not widened into this change.

**Edge cases.**
- A bug with `reported: unknown` is in no reading, as today.
- An introducer missing from history is `unplaced` and in no version.
- A version with no shown peers still lists its own row; "compared" means every shown row has had the horizon.
- An empty window gives `by_close.rate` None, as `window_rate()` gives with 0 changes.

## Contracts touched

- **`retro()` is read-only but for its report, and `_evidence()` is the only place host commands run.** The memo is in-process state, emptied at the end of the call. Host commands run with it suspended (R12), and `retro-commit` never opens it. Nothing is written.
- **Modules loaded by path, bound to `sdlc.py`'s live globals.** `retro.py` calls `sdlc.git_memo` and `sdlc._git` by attribute at call time and imports neither. `factory_records.py` stays pure: it still receives `show`/`listing` callbacks and gains no import or subprocess.
- **`factory.py` never imports `sdlc.py`, and each keeps copies of the other's parsing, pinned.** The classifier is copied into core and pinned against `factory.py`'s by a test (R11), the same pattern as `on_paths`. `_on_paths()` and its factory copy are unchanged (R9).
- **The metrics trailers are read, never redefined.** `Sdlc-Fixes`, `Sdlc-Runtime` and `Sdlc-Findings` are only read. No trailer is added or changes meaning.
- **`unmeasured`, never `unused`.** A version under the horizon is `not_yet` with a date, never a zero rate. A bug whose text can't be read gives `names` null, never false.
- **Always Tier 2: what something a host already has means.** The existing reported-window rate and the scorecard rows keep their meaning (R4). The new readings are additive keys in `retro`'s JSON, which the process doc names as additive. `on_paths` keeps its meaning; only the skill stops treating it as evidence.
- **The scripts run on Windows.** No new subprocess, so no new `encoding=` site. Register paths come from `work_rel()`, never a literal (`test_no_literal_work_path_in_the_script`).
- **Nothing about a project.** Fixtures use neutral names (`001-start`, `src/drafts.py`), as `tests/test_bugs.py` does.
- **Skills.** `skills/retro/SKILL.md` changes prose only: no new command, rule or WAIT.

No invariant needs to change.

## Alternatives rejected

- **Replacing the reported-window rate with the by-close one.** The scorecard's `Escape rate` row reads its `last` from the previous report by name, and hosts' pooled figures and every past report use the old meaning. A by-close rate for the newest window is also always young, since its bugs haven't had time to be reported. Both readings are kept and labelled.
- **A horizon equal to the youngest version's age.** It shrinks to a few days after each release, so every version's rate is read over its first days, and the horizon moves between retrospectives, so no two reports compare. A fixed horizon withholds young versions instead.
- **A `[retro] escape_horizon` config key.** It is a knob nobody asked for that grows the surface the retrospective counts. A constant, as `RETIRE_AFTER` is.
- **Changing `_on_paths()` to the new rule.** The factory's eval scores reviewer `CHANGE:` lines with its pinned copy, and there sharing the path is the right question. A second reading beside it leaves the eval alone.
- **Matching a finding to a bug by word overlap, or by a model's judgment in the script.** Overlap counts the same false hits sharing a file did, and the script makes no judgment calls. The `sdlc:insight` agents still read the titles beside the counts.
- **A memo inside `_records_at()` alone.** It misses the repeated `closed_changes()` walks and `_review_at()`, which the intent lists among the repeats.
- **A cache across calls or on disk.** Ruled out by the intent's constraint, and it would go stale on the next commit.
- **Rewriting the reads as one `git cat-file --batch` stream.** It is larger and touches every reader. It stays open as a later change if R10's after-profile still shows per-change cost dominated by process starts.

## Verification

- `./check.sh` should be green, with nothing skipped that was not skipped before.
- `uv run --group dev pytest -q tests/test_bugs.py tests/test_retro.py tests/test_factory_eval.py tests/test_skills.py -n auto --dist worksteal` should pass, including R1–R14's new tests.
- `uv run --group dev pytest -q tests/test_retro.py -p no:randomly --durations=0 -n 0`, run before and after, should show the summed durations recorded in `notes.md` dropping (R10).
- `uv run --quiet --script scripts/sdlc.py retro --json` in this repo should give `bugs.rate.window` with the old `rate` equal to the 2026-12-11 report's figure over the same window, plus `by_close`, `older`, `by_version.shown`/`not_yet`, and each escape's findings carrying `names` beside `on_paths`.
- The change's `checks.md` sections *Escape findings read by names* and *Profile recorded* should exit 0.
- The person's check: read the rendered Escapes part of a report from `retro_report()` on this repo. Confirm the two readings' labels say which is which, the version table names its horizon, and the old figure reads as before.

