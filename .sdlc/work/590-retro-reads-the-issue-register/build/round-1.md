# 590: retro reads the issue register's history, round 1

All 21 requirements are built and each test has been seen to fail. The full gate, `factory.py check 590`, passed with nothing edited after it: the remote gate went green (run 51895974706), then the plugin validation. Nothing is committed.

## Slices built
1. **R20:** `_pipeline_memo()` reads `pipeline_counts()` once per change, shared by `_pipeline()` and `bugs_retro()`.
2. **R3:** the tracker's `register_history(since)` makes one paged `gh api` read of the issue comments. The fake `gh` gained that endpoint, paging and `FAKE_GH_FAIL=all`.
3. **R4, R5:** `register_github.history()` and `history_of()` read only members' marks, keep no login, and count a retirement only from `→ retired: <reason>`.
4. **R1, R2:** the window is split into spans where the config moves the register. `_register_history()` is the one memoised reader, and retro gains a `register` block. A file register that lands locally calls `gh` not once.
5. **R6, R7, R18 (figures):** bugs and register figures are summed across spans; when GitHub can't be read they are null, with a reason in `register.unmeasured`.
6. **R8, R9:** escaped bugs' text and entries come from GitHub's marks for an issues span.
7. **R10, R11:** retrospectives on issues carry an `Sdlc-Seeds:` trailer, locally and when proposed; follow-through reads it.
8. **R12:** `_milestone_verdicts(retired=)` takes a callable, so GitHub is asked only once a grouped seed has gone. `register_github.retired_ever()` backs it.
9. **R13:** a dropped change's issue carries a drop line; `issue_drop()` reads it back.
10. **R14–R17:** `dropped_issues()` feeds every reader (rework, follow-through, cost). Drops are listed as unmeasured only while GitHub is unread. The hosts' reading lists such drops as unmeasured.
11. **R18 (report), R19:** the escapes table's Reported cell and a window sentence say `unmeasured: <why>` (`_said()`, `_register_text()`). One test covers: reads alone, each reading once, no login in the output.
12. **R21:** the docs, and `checks.md`.

## Each requirement's broken run
Each test went red on its assertion with the code broken, then green once the code was put back.
- **R1:** split the spans `if False` → `test_the_register_is_read_span_by_span`.
- **R2:** always read the history → `test_a_file_register_s_retro_calls_no_gh` (calls not empty).
- **R3:** `json_arrays` returned the first page only → `test_register_history_joins_pages_and_passes_since`.
- **R4:**
  - removed the member check → `test_history_counts_members_alone`;
  - inverted the earliest-mark comparison → `test_a_moved_nit_is_filed_once`;
  - set the `since` filter always true → `test_an_entry_edited_in_the_window_is_not_filed_in_it`.
- **R5:** removed the reason check → `test_a_bug_close_retired_is_no_retirement`.
- **R6:**
  - set the bug kind to "nope" → `test_bugs_on_issues_come_from_the_issues`;
  - removed the verdicts' span cut → `test_a_switched_window_sums_both_spans`.
- **R7:** inverted the issues filed loop, and separately ignored the `Reason` line → `test_register_figures_sum_both_spans`, both times.
- **R8:** compared `on_issues` to "nope" → `test_an_escaped_bug_s_text_on_issues_names_its_finding`.
- **R9:** dropped the marked entries → `test_a_bug_seed_on_issues_classes_its_change_fix`.
- **R10:**
  - inverted the backend check → `test_retro_commit_on_issues` and `test_a_file_register_s_retrospective_names_no_seeds`;
  - put the trailer in its own paragraph → `test_a_proposed_retrospective_names_its_seeds_beside_its_count`.
- **R11:** ignored GitHub retirements → `test_a_seed_retired_on_github_follows_through_dropped`.
- **R12:** passed `retired=None` → `test_a_milestone_seed_retired_on_github_reads_dropped`.
- **R13:** changed the stage check in `drop_line` → `test_a_dropped_change_s_issue_carries_the_drop_line`.
- **R14:** removed the dedupe against committed drops → `test_drops_through_a_pull_request_are_read_from_issues`.
- **R15:** left issue drops out of rework → `test_an_issue_drop_reaches_every_reader`.
- **R16:** ignored `drops_why` → `test_drops_unmeasured_only_when_unread`.
- **R17:** changed the new `HOSTS_UNMEASURED` item's signal → `test_hosts_name_drops_through_a_pull_request_unmeasured`.
- **R18:** four breaks, each red on `test_an_unreadable_github_is_said_never_zeroed`:
  - the escapes view summed regardless (`0 is None`);
  - `_said()` returned the bare value (the Reported-cell assertion). At first this stayed green, because the window sentence also prints the reason, so I tightened the test to check the cell and the sentence separately;
  - set `unread = False` in `bugs_retro`;
  - made `register.filed` always a dict.
- **R19:** two breaks, each red on `test_retro_on_issues_reads_once_and_names_nobody`:
  - `_once` didn't cache (the each-reading-once assertion);
  - a commenter's login was put in as a retire reason (the no-login assertion).
- **R20:** set the memo to `if True` → `test_each_change_s_pipeline_counts_are_read_once`.
- **R21:** proved by the `checks.md` check, `## The docs name the issue register's history`, which needs no broken run. It passes through `sdlc.py accept 590`.

## Departures
- **R17's test** is in `tests/test_retro_hosts.py`, where the hosts' fixtures are; the spec named `tests/test_retro.py`.
- **R18's test** is in `tests/test_bugs.py`, reusing R8's escape fixture.
- **R12:** `next` is tested through `next_up()`.
- **`test_a_reworks_line_may_name_a_kept_drop`** in `tests/test_record_pull_request.py` pinned the opposite of R16 (a drop through a pull request is always unmeasured). It now reads the drop from its issue, and expects it unmeasured again only when the listing fails.
- **Structural tests:** the first full gate was red on three of them, now fixed:
  - `_file_register` added to `NAMES_THE_REGISTER` in `tests/test_modules.py`;
  - `sdlc.drop_line` added to the `dropped` group of `NAMES` in `tests/test_stage_lifecycle.py`;
  - `tests/issue_history.py` and `scripts/register_github.py` added to `test_retro.py`'s `TRIGGERS` in `tests/round_gate.py`, so a round touching either runs those tests again.
- **R2's constraint holds:** `tests/test_retro.py` and `tests/test_bugs.py` were only appended to; the diff removes no line from either.

## plan.md
Updated for:
- the `retired` callable and `retired_ever()`;
- `_marked()` and its `marked` parameters;
- `_said()` and `_register_text()`;
- the new helper module `tests/issue_history.py`;
- where the R17 and R18 tests live;
- the four test-file edits above;
- `docs/FEATURES.md` and the module docstrings.

No `notes.md` lines.

## Docs
- `docs/REFERENCE.md`:
  - a new *Where the register was* paragraph in *Retrospectives*;
  - the drop line in *A drop makes no commit*, replacing "can't count such drops yet";
  - `Sdlc-Seeds` in *A retrospective's window* and beside `Sdlc-Counted`.
- `AGENTS.md`: *Dropping* and *Retrospectives*.
- `docs/FEATURES.md`: a trailer line for `Sdlc-Seeds`.
- Docstrings: `retro.py`, `register_github.py` and the GitHub tracker.

I searched the docs for each list the diff changes (the trailers, the old drop wording, `HOSTS_UNMEASURED`, the round gate's `TRIGGERS`, retro's JSON keys). None restates them beyond what's edited above.

No decisions raised. No `- UNTESTABLE:` lines. No `- SKIP REVIEW:` lines, because the diff touches sensitive paths (`scripts/trackers/github.py`, `scripts/register_github.py`, `scripts/closing.py`).

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_register_history_joins_pages_and_passes_since tests/test_archive.py::test_a_dropped_change_s_issue_carries_the_drop_line tests/test_register_github.py::test_history_counts_members_alone tests/test_register_github.py::test_a_moved_nit_is_filed_once tests/test_register_github.py::test_a_retired_idea_s_reason_is_read tests/test_register_github.py::test_an_entry_edited_in_the_window_is_not_filed_in_it tests/test_register_github.py::test_a_bug_close_retired_is_no_retirement tests/test_register_github.py::test_history_raises_when_github_can_t_be_read tests/test_register_github.py::test_retro_commit_on_issues tests/test_register_github.py::test_a_proposed_retrospective_names_its_seeds_beside_its_count tests/test_bugs.py::test_bugs_on_issues_come_from_the_issues tests/test_bugs.py::test_a_switched_window_sums_both_spans tests/test_bugs.py::test_an_escaped_bug_s_text_on_issues_names_its_finding tests/test_bugs.py::test_an_unreadable_github_is_said_never_zeroed tests/test_retro.py::test_each_change_s_pipeline_counts_are_read_once tests/test_retro.py::test_the_register_is_read_span_by_span tests/test_retro.py::test_a_file_register_s_retro_calls_no_gh tests/test_retro.py::test_register_figures_sum_both_spans tests/test_retro.py::test_a_bug_seed_on_issues_classes_its_change_fix tests/test_retro.py::test_a_file_register_s_retrospective_names_no_seeds tests/test_retro.py::test_a_seed_retired_on_github_follows_through_dropped tests/test_retro.py::test_a_retrospective_on_issues_with_no_seeds_line_is_missing tests/test_retro.py::test_a_milestone_seed_retired_on_github_reads_dropped tests/test_retro.py::test_next_reads_no_comments tests/test_retro.py::test_drops_through_a_pull_request_are_read_from_issues tests/test_retro.py::test_an_issue_drop_reaches_every_reader tests/test_retro.py::test_drops_unmeasured_only_when_unread tests/test_retro.py::test_retro_on_issues_reads_once_and_names_nobody tests/test_retro_hosts.py::test_hosts_name_drops_through_a_pull_request_unmeasured tests/test_record_pull_request.py::test_a_reworks_line_may_name_a_kept_drop
$ uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_round_gate.py tests/test_stage_lifecycle.py tests/test_feature_map.py
$ uv run --group dev ruff check scripts tests plugins
$ uv run --group dev ruff format --check scripts tests plugins
$ uv run --quiet --script scripts/sdlc.py accept 590
$ git grep -n "Sdlc-Seeds" -- docs AGENTS.md README.md
$ ! git grep -n "can't count such drops" -- docs README.md AGENTS.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 590
```

Counts: 30 passed (the change's own tests); 337 passed (the structural suites). An earlier full run of the named suites gave 1613 passed and 1 failed, the modules test, since fixed. That run is not cited, because it was redirected to a log and ran before a `;`.
