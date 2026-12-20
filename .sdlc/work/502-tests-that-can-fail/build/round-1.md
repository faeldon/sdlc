I built all twenty requirements, and `factory.py check 502` is green: 7467 passed, 69 skipped, both validates passed. Everything is left uncommitted. No requirement is untestable, and nothing needs a person's step at the landing.

**The two code rules (R15–R17)**
- **Release and the register:** R15's test now runs `unreleased`, a checked release, a checked publish and `measure_change` with the register's readers made to raise. Its control is `analyze()`, which does read the register. On the old code the test failed with `read the register: inbox_entries`.
- **The fix (R16):** a new `_open_change_names()` in `scripts/sdlc.py` takes the open changes from the change folders. `unreleased()` calls it instead of `analyze()`. A test holds it equal to `analyze()["open"]` on six folders: open, shipped, dropped, no stage, broken YAML and no intent.
- **Retro-commit (R17):** no code changed. The test is renamed `test_retro_commit_never_holds_the_memo_across_its_writes` and records whether the memo is open at each `git add` and `git commit`. Its control runs inside an outer memo.

**The gate and the golden (R13, R14, R3)**
- `check.sh` is never edited. Its stand-in `claude` now logs too, and a stand-in fails when `STUB_FAIL` matches. Four tests cover the five steps in order, `SDLC_CPUS`, `--round` reaching only pytest, and a red step at each position stopping the rest.
- R3's grep test is deleted; R13's tests cover what it claimed.
- With `SDLC_RECORD_PROMPTS` set, the golden check writes the copy, then fails the test. The module docstring now calls the copies snapshots.

**The other ten tautological tests (R1, R2, R4–R12)** are each rewritten to fail when their rule breaks, or deleted where another test covers it (R6's self-comparison). `scripts/board.html` gains a `statusLine()` in its cards section, so the status line can run under node; what the page shows is unchanged.

**Every rewrite caught a mutation.** For each requirement I broke the line its test protects with Edit, saw the test fail on its assertion, put the line back and saw it green. `notes.md`'s `## Can it fail` table has one row per test. Highlights:
- **R8:** running the check and then refusing fails on "the check ran"; the old test, which checked only the exit code, passed this.
- **R9:** swapping the meter's two counts fails, and dropping the queue row's ` · ` fails; the old fragment checks passed both.
- **R12:** `found = every` refuses `debug.log`, which only the base branch ignores, as a stray.
- **R13:** a script outside the repo (`/tmp/502-mut/mutate_check.py`) ran seven mutants of `check.sh` on scratch copies. Every one failed at least one test, including deleting `set -euo pipefail` and either validate line.
- **R15–R17:** putting back the `analyze()` call, dropping `"dropped"` from the rule, and leaving the memo open each failed their test.

**The ten drifted files (R18):** three read-only agents read them first, and I checked each of their leads in the code before acting:
- **`test_factory_docs.py`:** `test_a_doc_naming_a_changed_path_calls_it_in` couldn't fail. Its root `AGENTS.md` triggers clause (c) for every path, so clause (b) was never tested. It now uses a reviewed `site/a.md`.
- **`test_output_checks.py`:** the dropped-change half never ran, because its `replace` changed nothing.
- **`train_driver.py`:** it skipped the resolver on `replayed` but not on `retried`, unlike the loop. It now skips both.
- **The rest:** five test files lost duplicates, each deletion naming the test that covers it, or had a test or two tightened. Two (`test_indicators.py`, `test_suite_shape.py`) are kept as they were, and `test_config_resolution.py` is kept with one test renamed.

One line per file is in `notes.md` under `## Drifted tests`. Nothing moved, so `tests/round_gate.py` is unchanged. Smaller leads I didn't act on are unticked lines under `## Left for later`.

**The method (R19):** `docs/CONTRIBUTING.md` gains `### A test that can fail`, and one sentence in *The gate* says `check.sh`'s steps are now tested.

**Record and checks (R20):** `checks.md` holds R18's, R19's and R20's sections, and all three pass. `plan.md` now says where the build departed from it: where R16 reads the stage, where R16's test lives, and that the R18 files weren't moved.

**Tests before and after:** 7527 tests in 539.45s before the first edit; 7536 in 453.42s after. The nine extra are fourteen new cases less the five deleted. Both times come from a shared, busy machine, so the change didn't cause the difference.

- DECISION: [default: spec] R16 reads each intent's `stage:` the way `load_change()` does (`frontmatter.load`), not by `frontmatter_list()` as the spec's Design says. Going ahead with that unless told otherwise.
  - OPTION: parse as `load_change()` does — exactly `analyze()`'s rule, so the two can't part; reads YAML, as `load_change()` already does for `stage:`
  - OPTION: `frontmatter_list()` text read — as the Design worded it; an intent whose YAML won't parse but says `stage: shipped` would be closed to release and open to `analyze()`, and the equality test would have to leave that case out
  - WHY: R16 says the new list must equal `analyze()["open"]`, and only the same parse makes that hold for every folder
- DECISION: [default: spec] The board half of `test_the_machine_doc_quotes_what_the_code_prints` is now a sibling test, `test_the_machine_doc_quotes_the_strip_as_the_board_builds_it`, marked `needs_node`. Going ahead with the split unless told otherwise.
  - OPTION: a sibling node test — the `status` and factory halves still run where node isn't installed
  - OPTION: keep one test and mark it `needs_node` — matches the spec's naming literally; the whole test, `status` half included, skips without node
  - WHY: putting node on the whole test would silently drop the halves that don't need it
- FINDING: `seed_preview()` in `plugins/factory/scripts/factory.py` calls `build_preview(start, check)` without `sensitive`, while `seed_question()` gets `_sensitive(main, base)`. So a seed's preview never names the docs-only round its question names, and the question and the preview disagree (210). No test catches it. It's outside this change's scope, so it is an unticked line in `notes.md`.

## Evidence

```
$ uv run --group dev pytest -q tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register tests/test_nits.py::test_release_reads_the_open_changes_as_analyze_does tests/test_retro.py::test_retro_commit_never_holds_the_memo_across_its_writes
$ uv run --group dev python -I /tmp/502-mut/mutate_check.py <path-to-clone>/.claude/worktrees/502-tests-that-can-fail
$ uv run --group dev pytest -q tests/test_evidence_record.py::test_a_call_kept_whole_names_why
$ uv run --group dev pytest -q tests/test_factory_gate.py::test_this_machine_reads_without_an_error
$ uv run --group dev pytest -q tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths
$ uv run --group dev pytest -q tests/test_git_template.py
$ uv run --group dev pytest -q tests/test_machine.py::test_both_take_holds_write_a_pid_token
$ uv run --group dev pytest -q tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list
$ uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_the_strip_as_the_board_builds_it tests/test_gate_queue.py::test_the_board_counts_holds_by_admission tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints
$ ! git grep -n "test_check_sh_takes_the_share\|test_retro_commit_never_opens_the_memo\|test_seed_question_offers_two_to_four_answers\|test_build_question_names_the_precheck\|test_the_full_depth_counts_docs_in_every_round\|test_patch_tasks_run_only_in_turn_and_never_under_autopilot\|test_status_reports_a_missing_base_and_check_doesnt" -- . ':!.sdlc/work'
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ grep -q '^### A test that can fail$' docs/CONTRIBUTING.md && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'It asserts on its own stand-in.' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'Its expected value comes from the code under test.' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "Its assertion can't fail." && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'It reads source text where the claim is behaviour.' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "Its fake's output is exactly what it asserts" && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'Its name claims X, but nothing in it would notice X breaking.'
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 502
```
