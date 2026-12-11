# 339 — notes

## Times

Each of the six run alone and serially (`-n 0 --durations=0`), base and branch back to back on
the build machine at a load average of ~6. Base: a `git archive` of the base's tree in a scratch
directory, run with this checkout's environment. An earlier run under a load of ~40 (other
builds' gates) gave base times two to three times these: the line is a machine's, and a loaded
machine will cross it.

| Test | Base | Branch | How |
|---|---|---|---|
| `test_train.py::test_the_step_memos_change_no_step` | 22.5 s | 11.6 s | two changes, not three |
| `test_train.py::test_train_run_cancels_between_steps` | 11.9 s | 8.0 s | two changes, not three |
| `test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop` | 10.4 s | 5.6 s | one change, not two |
| `test_train.py::test_a_register_only_move_lands_with_no_new_gate` | 10.0 s | 5.6 s | two changes, a move before each close |
| `test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` | 9.6 s | 2.8 s | `_architecture()` alone, `ARCH_LOOKBACK + 1` changes |
| `test_train.py::test_each_landing_step_opens_one_memo_for_its_call` | 9.1 s | 2.8 s | one change, not three |

Where a train test's time goes (cProfile of the register-move test at base): ~790 subprocesses,
the `sdlc.py` calls each landing step makes through `factory._sdlc()` ~0.7 s apiece and ~1,300 git
calls ~6 ms apiece; ~7 s for each change landed. So the cut is fewer changes, kept to what each
claim needs; a shared ready host copied wouldn't help, since building one costs ~1 s of the ~22.

The suite's total under `retro.test_times` (several minutes, `-n auto`) is the person's to run
(the spec's Verification): not run here.

## Over the line

- `tests/test_train.py::test_the_step_memos_change_no_step`: 11.6 s alone (22.5 s at base; 65 s
  under a load of ~40). Its claim (326 R5) is that a train driven with `git_memo` and without it
  prints the same steps, so it drives two whole trains; two changes is the fewest that still
  stacks, gates a red tip, bisects and ejects (one change has no bisect). The rest is the code's
  own cost per step, which this change may not touch. Left out of *The six run under the line*.

## Pruned

No test is deleted or merged away: every test the nine files held still runs under its name.
Two are rewritten in place, one helper call reused; the rest of each file's edit brings its
docstrings up to date with the code. The mergers the reading found are listed as kept, with
why: each would save a scratch repo or two (well under a second), at the price of a test name
that a failure no longer points at.

### tests/test_findings.py

- Read against `scripts/sdlc.py` (`findings_entries()`, `findings_trailer()`, `cmd_findings()`,
  `cmd_ship()`, `_cases_report()`, `_passes_report()`, `ship_question()`), `scripts/metrics.py`
  (`parse_trailers()`) and `plugins/factory/scripts/factory.py` (`REVIEWERS`, `PASSES`).
- `test_ship_refuses_a_diff_with_cases_whose_note_says_nothing_of_them`: docstring rewritten:
  `_cases_report()` now finds a host's `[cases]` too (313), not only this plugin's `evals/`.
- Kept (44 of 44): each reaches a path the code takes. `test_an_older_exit_line_is_only_output`'s
  `not hasattr(sdlc, "EVIDENCE_EXIT_RE")` keeps the old reader from coming back. The parametrize
  candidates (the three `test_the_note_says_whether_…` and the four `test_ship_refuses_a_…_unsaid`)
  are kept by name; `test_the_trailer_never_counts_an_agent_finding` and
  `test_finding_by_names_every_factory_reviewer`, which `.sdlc/REVIEW.md` cites, are unchanged.

### tests/test_factory_seed.py

- Read against `plugins/factory/scripts/factory.py` (`cmd_seed()`, `cmd_seed_spec()`,
  `cmd_seed_start()`, `cmd_open_seed()`, `seed_question()`, `seed_preview()`, `not_open()`,
  `_shown_refusals()`, `held()`, `waits_on()`), `autopilot.py` (`seed_text()`) and
  `scripts/sdlc.py` (`seed_command()`, `next_up()`).
- Module docstring rewritten: it said every test builds a host; eleven read a question or a
  skill alone. It now names the groups (285), held seeds and `After:` waits (291, 294) and
  `status`'s pinned copies (284, 306) the file also covers.
- Kept (46 of 46): every name and refusal string they match is the code's.

### tests/test_factory_depth.py

- Read against `plugins/factory/scripts/factory.py` (`cmd_verdicts()`, `cmd_start()`,
  `light_reviewers()`, `risk_paths()`, `model_for()`, `max_runs()`), `landing.py`
  (`cases_failures()`, `cmd_land_verdicts()`), `run_state.py` (`cheap_nits()`) and
  `scripts/sdlc.py` (`risk_paths()`, `cases_failures()`).
- `test_the_landing_code_is_reviewed_in_depth`: rewritten to read every module this repo's
  `[review] sensitive` names, `autopilot.py` included, which it had missed since that path was
  added; its docstring says so.
- Module docstring rewritten: the gate's preview (210) and the docs round (271), and that not
  every test builds a repo.
- Kept (51 of 51). The question/preview pairs and the light-round pairs are kept by name.

### tests/test_board_browser.py

- Read against `scripts/board.py` (`serve()`) and `scripts/board.html` (every id and class the
  tests drive), and run with Chromium: 7 passed, none skipped.
- Module docstring rewritten: the file drives the folds (260, 283) and the seeds view (287 R9),
  not only the drawer.
- Kept (7 of 7). `test_an_open_fold_stays_open_across_a_poll` is kept apart from
  `test_a_stop_is_one_line_and_its_problems_fold`: a browser test that fails should name the
  one behaviour.

### tests/factory_helpers.py

- Read against `plugins/factory/scripts/factory.py`, `evidence.py` (`EXIT_RE`,
  `evidence_record()`, `write_evidence_record()`) and `scripts/sdlc.py`. Every helper is
  imported and used by at least one test file.
- `EVIDENCE`'s comment rewritten: the output and `exit:` lines are a reply's old form the code
  never reads (244).
- `said_calls`' docstring rewritten for the same reason; `_fixed`'s no longer claims it touches
  the snapshot (`build_hash()` reads the report and the snapshot together).
- Kept: every other helper (no test function here).

### tests/test_archive.py

- Read against `scripts/sdlc.py`, `scripts/closing.py`, `scripts/metrics.py`,
  `scripts/factory_records.py`, `scripts/trackers/github.py` (through the fake `gh`) and
  `plugins/factory/scripts/factory.py` (one pin).
- Module docstring rewritten: numbering follows `archive.target = "github"` (`ids_mode()`), not
  a remote; a landed issue is labelled `landed` for the push to close; the file also covers the
  handoff, drop, sync, intake and the `measure` trailers.
- The unused module-level load of `trackers/github.py` (`sdlc_github`) is removed: nothing read it.
- `test_a_change_already_mirrored_is_only_removed`: rewritten to build its failed close with
  `_hooked()`, the helper its neighbours use, and its docstring says `landed`, not closed.
- `test_close_times_a_factory_change_from_its_run_files`, `test_close_writes_the_runtime_line`:
  docstrings rewritten: a Tier 2's `Sdlc-Spec` (240) now comes after `Sdlc-Runtime`.
- `test_close_reads_the_run_rows_the_factory_writes`: docstring names the readers close calls
  now, `factory_records.timed_rows()` and `land_sinces()`.
- `test_tier_zero_never_reaches_github`: given a docstring: what refuses is `new --tier`'s
  choices, the rule that Tier 0 gets no folder.
- Kept (148 of 148). The fixture-sharing groups the reading found (the dropped-change and
  shipped-change trailer tests, the `_own_script` and `_run_own` cases, the ready-wait split
  pair) are kept by name.

### tests/test_records_ledger.py

- Read against `plugins/factory/scripts/factory.py` (`RECORDS_LEDGER`, `RECORD_GLOBS`, `_vouch()`,
  `vouched()`, `_ledger_line()`, `_record_digest()`), `landing.py` (`forged_records()`),
  `scripts/factory_records.py` and `scripts/sdlc.py` (`_vouch()`, `_hand_vouched()`).
- Module docstring rewritten: the ledger vouches for every `RECORD_GLOBS` record, not only gate,
  build and accept.
- Kept (7 of 7): `test_two_writers_at_once_leave_whole_lines` and
  `test_the_ledger_writer_is_pinned_to_core` pin core's copies and stay as they are.

### tests/test_factory.py

- Not read or touched, by the person's direction (decisions.md R1: left to 338, which moves its
  hold tests to `tests/test_holding.py`). Spec R3 asks for it; the
  person's answer to D1 follows R1 over R3.

### tests/test_base_ci.py

- Read against `scripts/ci_reading.py` (`base_ci()`, `CI_EVERY`, `CI_FRESH`, `CI_CACHE`),
  `scripts/trackers/github.py` (`Tracker.ci()`, `ci_state()`) and `scripts/sdlc.py`.
- Module docstring rewritten: `base_ci()` lives in `ci_reading.py`; ship's question and
  `preflight` read within `CI_FRESH`.
- Kept (19 of 19). `test_bad_json_is_unknown` and `test_a_hanging_gh_is_unknown` are kept apart:
  each is a different `unknown` branch of `Tracker.ci()`.

### tests/test_work_folder.py

- Read against `scripts/sdlc.py` (`work_rel()`, `work_dir()`, `checkout_of()`,
  `next_entry_ids()`, `HISTORY_WORK`), `scripts/metrics.py` (`artifact()`) and
  `plugins/factory/scripts/factory.py` (`work_rel()`).
- Module docstring rewritten: `work_rel()` is the constant `WORK`; the guard reads every `CORE`
  module.
- `test_the_old_folder_is_never_the_change_folder`: rewritten: its history and worktree steps
  reached no code, since `work_rel()` reads nothing of the repo; it keeps an old `work/` on disk.
- `test_the_factory_finds_the_folder_sdlc_finds`: rewritten without its `layout` parametrize,
  whose files reached neither constant; it checks the two copies say `.sdlc/work`.
- `MOVE`'s `move-work` alternative removed: no text names the gone command.
- Kept (12 of 12): `CORE` and `_work_paths`, which `tests/test_sdlc.py` imports, unchanged.

## For later

- [x] A train test costs ~7 s per change landed, most of it `factory._sdlc()`'s `sdlc.py` calls and → seed: 2026-12-12-3
  each reading's git calls: a faster landing step would bring
  `test_the_step_memos_change_no_step` under the line (code, so not this change).
- [x] `tests/test_decision_alternatives.py` keeps its own copy of `factory_helpers.EVIDENCE`, → seed: 2026-12-12-4
  which `factory_helpers.py`'s docstring says is never copied.
- [x] `scripts/trackers/github.py`'s refusal of an issue number a local folder holds says "Keep → seed: 2026-12-12-5
  `ids = "local"`", a key `[archive]` no longer has.
- [x] `tests/test_records_ledger.py`'s `_rows()` reads `row["record"]`, which a `closes` ledger → seed: 2026-12-12-6
  row has none of; no test writes one yet.
- [x] `test_findings.py::test_the_note_says_whether_each_pass_ran` leaves out `docs`, which → seed: 2026-12-12-7
  `PASS_LINES` has.
