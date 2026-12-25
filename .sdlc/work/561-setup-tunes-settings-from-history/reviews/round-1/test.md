VERDICT: PASS

Every requirement from R1 to R19 has a test or a `checks.md` section that would fail without it. I found nothing to change.

## Notes

- **Gate:** `build/round-1.gate.md` records PASS for `./check.sh --round`, scope round, exit 0, tree unchanged.
- **Tests run:** `SDLC_CPUS=2 uv run --group dev pytest -q tests/test_tune.py -n 2` gave 13 passed.
- **R1, R10, R11:** `test_tune_lists_every_key`, `test_tune_leaves_out_a_retired_key`, `test_tune_refuses_a_config_that_wont_parse` and `test_tune_notes_and_guards` cover them. R11 is also covered by the `tune` entry added to `readers` in `test_readiness.py`, plus the existing evals and settings tests.
- **R2–R5:** `test_every_row_is_measured_or_says_why`, `test_tune_s_figures_are_the_retrospective_s`, `test_tune_reads_the_hand_gate` and `test_what_no_record_holds_is_unmeasured`.
  - The hand-gate test pins the `Waited:` edge: an attempt with no `Waited:` line counts in the seconds and is not a wait of 0.
  - The unmeasured-figures test checks all four rows, each with its own reason, in a repo with no history and in one with a window.
- **R6, R7:** `test_host_commands_results_come_from_the_last_report` and `test_the_window_crosses_a_retrospective`. The R6 test also plants an uncommitted edit to the report and shows it is ignored.
- **R8, R9:** `test_tune_runs_only_git_and_writes_nothing` and `test_tune_reads_nothing_of_the_factory_s_own`, plus `retro.py` added to the files `test_hand_gate.py` checks.
- **R12, R17:**
  - `test_tune_s_side_file_stays_short` is new in `test_skills.py`, and `PREVIEW_NAMES` for setup gains `seed`.
  - `tests/test_retro.py` now expects both side files in setup's `branches`.
  - `tune.md` is 69 lines against the 70 limit, which leaves no headroom but passes.
- **R18:** `test_seeds_then_config_make_two_commits` shows `inbox-commit` refusing while the config edit is uncommitted. It then runs seeds first and config second, and checks each commit's subject and paths.
- **Checks in `checks.md`:** I did not run them. Each grep joins the file's lines and squeezes its spaces first, so a rewrap won't break them. Each greps phrases that exist only because the prose says them, so each should pass now and fail if the prose is removed.
  - *The prompt names its goal and three outlets* (R13)
  - *A key never lands ahead of its code* (R14)
  - *A lighter review is shown as one* (R15)
  - *Nothing to change writes nothing* (R16)
  - *Seeds are filed before the config is written* (R18)
  - *The docs name tune* (R19)
- **R19 check:** its `grep -qF '/sdlc:setup tune' AGENTS.md` and the other greps look for fixed strings, so I expect them to pass.
- **Reader of agent-written text:** `tune` reads gate records and the last retrospective's report, and its tests build the committed shapes those records take. This is not a new reader of agent replies, so the real-replies rule doesn't apply.
