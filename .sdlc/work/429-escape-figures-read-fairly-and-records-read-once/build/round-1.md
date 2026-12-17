I built all four parts of change 429, and the full gate passes: 6,560 tests passed, 76 skipped, plus ruff, the format check and `claude plugin validate --strict`. One `retro()` now starts 42 git processes per change instead of 53. Some existing tests pinned the old output whole, so I had to edit three of them despite R4 saying "unedited" (first DECISION below). Nothing in the code changed since the last report; I re-ran each cited command on its own, without the `cd` prefix, and all passed. Everything is uncommitted.

**What was built**
- **Escapes by close window (R1–R4).** `bugs_retro()` now also counts each window's escapes by the window the change that introduced them closed in. `rate.window` gains `older` (from changes closed before the window) and `unplaced` (from no closed change). The existing report-date rate, its trend and the by-way split are unchanged. In the report, the table headers now say "by report date", with two sentences beneath giving the by-close rates and the older count.
- **Versions over an equal horizon (R5–R6).** `ESCAPE_HORIZON_DAYS = 28` is a constant, not a config key. A version gets a rate only once its newest change closed 28 days ago. A younger version is listed as "not yet" with the date it gets there. The report shows a version table and a one-line "Not yet 28 days…" note.
- **`names` (R7–R9).** A finding now counts against an escape only when the bug cites it (its F-id beside the change's number or slug, or its class quoted whole), or the finding holds the bug's id. If the bug's text can't be read, it is null, never false. A fixed bug's text is read from the register at the commit of the change that fixed it, before close retired the entry. Each escape row gains `named`. `on_paths` and `_on_paths()` are unchanged. The reference doc and the retro skill now describe `on_paths` as "shares a file" only, and the skill's layers read `names`. `checks.md` has the section *Escape findings read by names*.
- **The memo (R10–R14).**
  - **Before:** I took the profile before writing any memo code. It came to 53 git processes per change, 34 of them distinct, and the `tests/test_retro.py` durations summed to 234.7 s.
  - **Memo:** `sdlc.py` gained `git_memo()`, `git_memo_off()` and a copy of the factory's `_git_class()`, pinned against it in `tests/test_factory_eval.py`. `_git()` reads through the memo. Only `retro()`, `retro_report()` and `retro_insights()` open it. `_evidence()` runs each host command with the memo suspended. `cmd_retro_commit()` never opens it.
  - **Reorder:** `report_figures()` now reads releases (`tag --contains`) after the passes that read each change's records, because the classifier treats that command as a write and it was emptying the memo once per change.
  - **After:** 42 per change, and summed durations 206.7 s (the machine was shared, so the seconds are rough). R14's bound is 42.
  - `notes.md` holds both tables, and `checks.md` has the section *Profile recorded*.

**Tests**
- In `tests/test_bugs.py`:
  - R1, R2, R4: `test_the_escape_rate_by_close_counts_bugs_by_their_change_s_window`, `test_an_escape_from_an_older_change_is_counted_older`, `test_without_two_retrospectives_the_window_before_has_no_by_close_reading`
  - R3: `test_the_report_names_each_escape_reading`
  - R5, R6: `test_the_rate_by_version_counts_a_bug_within_the_horizon` (day 28 counts, day 29 doesn't), `test_a_version_short_of_the_horizon_is_not_yet`
  - R7: `test_a_finding_names_a_bug_when_either_cites_the_other` (a table of 10 cases), `test_a_finding_names_an_escape_only_when_the_bug_cites_it`
  - R8: `test_a_fixed_bug_s_text_is_read_at_its_fix`
- In `tests/test_retro.py`:
  - R11: `test_a_read_outside_retro_is_never_kept`, `test_the_memo_is_closed_after_retro_returns_or_raises` (one case for each of the three entries)
  - R12: `test_evidence_runs_with_no_memo_open`, `test_retro_commit_never_opens_the_memo`
  - R13: `test_the_memo_changes_no_figure`
  - R14: `test_git_reads_grow_by_at_most_the_bound_per_change`
- In `tests/test_factory_eval.py`: `test_core_s_git_class_is_the_factory_s`, 29 argument lists.

Each new test failed first for the expected reason. With the suspension removed, R12's test fails with "no memo while a host command runs". With no memo, R14's test counts 53 per change against the bound of 42. Those two red runs were temporary edits, put back each time.

The targeted run (`test_bugs`, `test_factory_eval`, `test_skills`, `test_modules`, `test_windows`, `test_nothing_local`, `test_feature_map`, `test_guard`) passed 1,210 tests. `tests/test_retro.py` passed 362 in its after-timing run; that run isn't cited below because it ran in the background, and the full gate covers it.

**Where `plan.md` now differs from the design**
- `by_close` sits at `rate.by_close` rather than inside `window`/`previous`.
- A window's by-close escapes are counted by whether the introducing change is one that window closed, rather than by comparing close dates.
- `process_views()` is untouched (its `escapes` dict is pinned whole), so the report reads the new readings from `bugs.rate`.
- `_review_at()` findings now also carry `reason`.
- My helper is named `_bug_texts_at()`, because `_register_at()` already existed.
- The memo is opened by a decorator on the three entry points.
- `report_figures()` runs in a new order.

**Left in `notes.md`**
- [ ] The remaining 8 repeated reads per change happen after commands the pinned classifier treats as writes (`-c core.quotePath=false …`, `tag`, `for-each-ref`, `grep`), and `_lookback()` re-reads `_change_rows()`. Fixing this means changing the factory's classifier and core's pinned copy together.

- DECISION: [default] Edit three existing `tests/test_bugs.py` tests, adding keys only, even though R4 says the pinned tests pass unedited? Going ahead with the additive edits unless told otherwise.
  - OPTION: add the new keys only — `test_retro_counts_no_bugs_as_nothing` gains `older`, `unplaced`, `by_close` and `by_version`; `test_the_escape_rate_moves_against_the_window_before` filters out `older`/`unplaced` beside `by_way`; the escape row in `test_retro_counts_bugs_reported_fixed_retired_open_and_escaped` gains `named: 0`. Every old value is still asserted as it was; R4 is met in meaning, not in its word "unedited".
  - OPTION: put the new readings outside `rate.window` and the escape row — those tests stay untouched, but R2 and R7 name exactly where the keys go.
  - WHY: R2, R5 and R7 add keys to dicts those tests pin whole, so R4's "unedited" can't hold beside them.
- DECISION: [default] Put the by-close reading at `rate.by_close.window`/`.previous`, counted by whether the introducer is a change the window closed? Going ahead with this unless told otherwise.
  - OPTION: `rate.by_close` by membership — `rate.previous` keeps its pinned shape, and a change can't fall out of its own window because of commit dates.
  - OPTION: `window.by_close` and `previous.by_close` by close date, as the design sketched — breaks one more pinned test, and commit dates can disagree with the window's bounds.
  - WHY: R1 only says `rate` gains a `by_close` reading, and membership uses the same lists that give each window's `changes`.
- FINDING: The memo takes `retro()` from 53 to 42 git processes per change, not to the 34 distinct reads, because the pinned classifier calls `tag`, `for-each-ref`, `grep` and `-c core.quotePath=false …` writes, and each empties the memo. Getting the rest means changing `factory.py`'s `_git_class()` and core's copy together, which this change didn't widen into.
- PERSON: read the Escapes part of a `retro_report()` on this repo and confirm the two readings' labels say which is which, the version table names its horizon, and the old figure reads as before, the maintainer
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev python /tmp/429prof/profile.py tests/test_retro.py 5 10
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py tests/test_factory_eval.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_guard.py
$ for f in docs/REFERENCE.md skills/retro/SKILL.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'each finding marked `names` when the bug' || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qE '`on_paths` [^.]*shares a file' || exit 1; done && tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -qF 'no finding that `names` it'
$ awk '/^## Git reads per retro\(\)/{on=1; next} /^## /{on=0} on' .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md | awk '/^### Before/{s="b"} /^### After/{s="a"} /^\| \*\*total\*\*/{t[s]=1} END{exit !(t["b"] && t["a"])}'
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 429
```
