# Round 1: 672, close and the retrospective read committed text once

All four parts (A–D) of the spec are built test-first and left uncommitted, and the full gate passed. The gate was red once on three tests. I fixed all three, and one of the fixes is a decision you should look at (D2 below). Two other calls were mine, raised below as defaults.

No `plan.md` was written; the scaffold is untouched. Nothing was left in `notes.md`.

## Slices built

**A. Close's mechanical reads** (`scripts/closing.py`)
- **R1:** `register_plan()` reads the register once. With the file backend it hands that text to `register_file.plan_text()`; any other backend gets `plan()` as before. `register_file.py` is not edited.
- **R2:** other backends are reached as before (`read` then `plan`), and the backend interface gains nothing.
- **R3:** `_pr_register()` returns its first plan when no held entry was renamed, and plans again only after a rename.
- **R4:** `_step_delete_branch()` lists the start ref and the four resolve refs with one `for-each-ref`, keeping only exact names. The order of deletions and the report keys are as before.

**B. The batch reader and the retrospective's records** (`scripts/sdlc.py`, `scripts/retro.py`)
- **R5:** new `sdlc._blobs(root, specs)` reads many `<rev>:<path>` specs in one `git cat-file --batch`.
  - It reads bytes, frames each blob by its header's size, decodes strictly, turns `\r\n` and a lone `\r` into `\n`, and strips.
  - It gives None for a missing path, a missing revision or an ambiguous name.
  - Anything that isn't a blob, a spec holding a newline, or an index spec (`:path`) goes through `_git show` instead.
- **R6:** while the memo is open, each spec's answer is kept under `(root, ("cat-file", "--batch", spec))`. A write empties it, and `_git_class()` is unchanged.
- **R7, R8:** `retro._records_at()` reads the fixed record paths in one batch on the first `show` of one of them. Any other path is read alone through `_blobs`. The fixed paths are `RECORD_NAMES`, built from `run_records`' constants, plus `findings.md`.
  - `_review_at()` now reads `findings.md` through `_records_at()`.
  - `RECORD_NAMES` leaves out the never-ran record (`NEVER_RAN`), which only `run_records.py` may name (490); see D2.
- **R9:** `_rules()` reads every kind's paths, at the base branch and at the start, in one batch. `_rule_items()` takes its texts from that answer.
- **R11:** the test recorder `_git_runs` now also records stdin, so two batches count as a repeat only when argv and input both match.
- **R12:** `GIT_PER_CHANGE` is lowered from 42 to 16, the count measured on that test's windows.

**C. The history walk** (`scripts/sdlc.py`, `scripts/retro.py`)
- **R13, R14:** with `read=True`, `closed_changes()` takes every commit's body from one `log -z` (`_walk()`, keyed by full id) and reads all intents in one `_blobs` call. Parents cut off by `since` are read in one `show -s -z` (`_bodies()`); see the note under D3. `read=False` keeps today's single `log` and its argv.
- **R15:** `_change_base()` gains a fifth parameter, `said`, used only when `close` is given. `change_paths()` and `retro._change_rows()` pass `rec.get("metrics")`.
- **R16:** `retro._release_of()` places release tags by their position on the base branch's first-parent line. It uses one `tag --list` (peeled id for annotated tags) and one `rev-list --first-parent`. It falls back to `tag --contains` when a tag's commit, or the change's commit, is off that line.

**D. Close's own folder** (`scripts/closing.py`)
- **R17:** `_step_verify()` reads the branch tip (`refs/heads/<branch>`) into `c.read_at`. New `_kept(c, name)` reads `intent.md` there once and `entries.md` the first time it's asked, keeping both on `c.texts`. Before any verify, it reads by branch name.
- These readers now take the kept text:
  - `measure_change`, `fix_trailers`, `origin_trailer` and `_branch_register_plan` each gain a trailing optional parameter;
  - `_use_lines` and `_machine_line` take the intent `measure_change` holds;
  - `_close_commit` and `_register_beside` gain `kept`;
  - `_step_remove_notes`, `_pr_register` and the PR commit's trailers read through `_kept`.
- To keep `measure_change()` under 100 lines, its tip-trailer parsing moved into a new helper, `_landed_by()`.
- **R18:** the base's `before`, the read that feeds the start ref, and the register at `HEAD` under the lock are unchanged.

## Tests added, and each requirement's broken run

- **R1** (`test_register_plan_reads_the_register_once[main|None]`): I replaced the backend check with `if False:`. It went red with `['main', 'main'] == ['main']`.
- **R2** (`test_another_backend_is_still_read_then_planned`): I made other backends skip `read`. It went red with `['plan'] == ['read', 'plan']`.
- **R3** (`test_pr_register_plans_once_with_no_clash[False|True]`): I planned twice when nothing was renamed. It went red with `2 == 1`.
- **R4** (`test_delete_branch_lists_its_refs_in_one_reading`): I went back to `rev-parse --verify` per ref. It went red on the `rev-parse` assertion.
- **R5** (`test_the_batch_reader_reads_as_show_does`, marked `portable`):
  - I dropped the lone-`\r` translation; it went red with `'one\rtwo' == 'one\ntwo'`.
  - Separately, I broke the framing by not skipping the newline after a blob; it went red with `None == 'one\ntwo'`.
- **R6** (`test_the_batch_reader_keeps_its_answers_in_the_memo`): I stopped storing answers in the memo. It went red on the run count.
- **R7** (`test_a_change_s_records_are_read_in_one_batch`): I turned the fixed batch off. It went red with 19 batches per change.
- **R8** (`test_every_path_a_record_reader_shows_is_in_the_batch`): I removed `COSTS` from `RECORD_NAMES`. It went red with `{'COSTS'}`.
- **R9** (`test_the_rules_are_read_in_one_batch`): I made one batch per ref. It went red on `len(_batches) == 1`.
- **R10** (`test_the_batch_reader_changes_no_figure[memo|dropped|hand-spec|previous]`): the framing break went red on the `retro()` dict equality in all four windows.
  - Two milder breaks were caught by nothing: dropping `.strip()` changes no figure, and a path missing from the batch just falls back to a single read.
- **R11** (`test_the_recorder_sees_a_repeated_batch_with_the_memo_off`, plus the existing `test_a_retrospective_repeats_no_kept_read`): I stopped recording stdin. Both went red.
- **R12** (`test_git_reads_grow_by_at_most_the_bound_per_change`): I turned the records batch off. It went red with `[111, 210]`, (210−111)/3 > 15.
  - That break ran against the bound of 15. The bound is now 16 (see D2), and that break would still fail it.
- **R13** (`test_the_walk_reads_each_change_as_it_did_one_by_one`, against a copy of today's per-change reading): I stopped reading the cut parents. It went red on the `since=cut` record.
  - While building, the same test also caught a line I had dropped that set `findings`.
- **R14** (`test_the_walk_starts_the_same_processes_however_many_changes`): I read the intents one by one. It went red with `[(3, 4), (6, 4)]`.
- **R15** (`test_a_read_record_s_paths_read_no_body`): I stopped passing `metrics`. It went red with `6 == 3`.
- **R16** (`test_a_release_is_placed_by_its_position_on_the_line[line|off-line|units]`): I flipped the position test to `>=`. The `line` and `units` cases went red on equality.
- **R17** (`test_close_reads_its_intent_and_entries_once_after_the_merge`): I made `_kept` always read by name. It went red with `5 <= 2`. Before part D the count was 10.
- **R18** (`test_close_s_own_moments_stay_their_own_reads`): I planned `_close_commit` on the working copy instead of `HEAD`. It went red with "under the lock" `0 == 1`.
- **R19** (`test_the_kept_reads_change_no_byte_of_the_close_commit`): I made `_kept` lose `entries.md`. It went red on the Close message and tree equality.
  - An earlier break, in a caller of `_kept`, passed. The test stands in `_kept` itself, so that break hit both copies alike.

All proof edits were put back with Edit. A grep of the diff for leftover breaks found none.

## Changes made after the first gate run

The first full gate was red on three tests. I fixed all three and the second run was green:
- `test_retro_hosts.py::test_host_reads_are_log_and_show_only` didn't allow `cat-file`. I added it to the allowed read verbs, with a comment.
- `test_windows.py::test_every_portable_test_s_helpers_name_their_encoding` flagged my portable R5 test, which used the file's unencoded `_git` and `_repo`. It now has its own helpers, `_blob_git` and `_blob_repo`, which use `encoding="utf-8"`.
- `test_factory_agent.py::test_the_never_ran_record_decides_nothing`: `RECORD_NAMES` named `NEVER_RAN`. See D2.

## Docs

`git grep` across `README.md`, `docs/`, `AGENTS.md`, the factory README and `.sdlc/*.md` found nothing that restates these reads. The one place that needed updating was the comment on `sdlc._GIT_MEMO`, which now also names `_blobs()`'s keys.

## Other notes

- **R7's "one batch per change":** each change's fixed records come in exactly one batch, and no spec is asked twice. A path no fixed name gives (a round's report, a review the listing found) is still read alone, as the spec's design says, so a change can have more than one `cat-file` process.
- **The re-measure** under the measuring pytest plugin, which is kept outside the repo, is not done. That step is in the spec's Verification and is yours. `TRAIN_GIT_BOUND` was not re-measured.

- DECISION: [default: spec] Update the three test stand-ins that take today's arity so they pass close's kept text through, as R17's parameters need: `measure(main, branch, cfg, *kept)` and `racing(..., at=None, kept=None)` in `tests/test_register_lands.py`, and `pausing(main, branch, cfg, *kept)` in `tests/test_train.py`. Their assertions are unchanged. Going ahead with this unless told otherwise.
  - OPTION: pass the new argument through the stand-ins — the spec's parameter design as written; three test helpers gain an argument, and R19's "pass unchanged" holds for every assertion but not word for word
  - OPTION: keep the kept texts on a per-run module holder instead of parameters — the stand-ins stay untouched; adds module state that `tests/in_process.py` must exempt, and departs from the spec's design
  - OPTION: leave `measure_change` and `_branch_register_plan` reading by name — no test edits; `intent.md` is still read about five times a close, so R17's count of at most two fails
  - WHY: R17 asks for the parameters, and R19 lists those files as passing unchanged; with the parameters, a 3-argument stand-in raises inside `_step_measure`'s catch-all and breaks the register tests, so one of the two has to give
- DECISION: [default: spec] Leave the never-ran record (`NEVER_RAN`) out of `RECORD_NAMES` and read it alone. The R8 test allows exactly that one name, and `GIT_PER_CHANGE` is set to the measured 16 instead of 15. Going ahead with this unless told otherwise.
  - OPTION: leave it out of the batch — keeps 490's rule that only `run_records.py` names it; costs one process a factory change, for a record nothing has written since 642
  - OPTION: add a tuple of its path constants to `run_records.py` — every record joins the batch; breaks the spec's "`run_records.py` gains nothing"
  - OPTION: change 490's test to allow the name in `retro.py` — one process a change saved; loosens another change's pinned rule
  - WHY: R8 asks for every constant passed to `show()`, and `test_the_never_ran_record_decides_nothing` (490 R4) forbids naming this one outside `run_records.py`; the gate refused the first build on it
- DECISION: [default: spec] Read the parents a `since` cuts off with `show -s -z --format=%H%x00%B`, framed by NUL and keyed by full id, rather than the spec's `show -s --format=%x1e%B`. Going ahead with this unless told otherwise.
  - OPTION: NUL framing keyed by full id — a body holding `\x1e` can't split a record; the same one process
  - OPTION: `%x1e` framing as the spec words it — matches `_window_trailers()`; a cut parent whose body holds `\x1e` would be misread
  - WHY: R13 requires a body holding `\x1e` to read correctly, and NUL is the one byte a commit body can't hold

- SKIP REVIEW: behaviour: none — the diff touches `scripts/closing.py`, a sensitive path, so the whole panel runs anyway.

## Evidence

- `uv run --quiet --script …/factory.py check 672`, first run: red on the three tests listed under "Changes made after the first gate run" (remote gate run 52536197426).
- Same command, second run, after the fixes: exit 0. "Remote gate passed: run 52538816834", then `claude plugin validate --strict` "✔ Validation passed". No code changed after it.
- Named runs along the way:
  - `uv run --group dev pytest -q tests/test_retro.py tests/test_tune.py tests/test_factory_eval.py`: 604 passed.
  - `tests/test_archive.py tests/test_bugs.py tests/test_metrics.py tests/test_register_lands.py tests/test_cleanup.py tests/test_deploy.py tests/test_modules.py`: 933 passed.
  - `tests/test_release.py tests/test_release_units.py tests/test_release_pull_request.py`: 293 passed, 5 skipped.
  - `tests/test_register_lands.py tests/test_register_github.py tests/test_modules.py`: 311 passed.
  - The focused re-runs after the gate fixes: 152 passed and 1 failed (the bound, at 15 before it was set to 16); then 6 passed.
  - A local run of `tests/test_pull_request.py tests/test_train.py tests/test_register_github.py tests/test_push.py` hit the time limit and was stopped. The full gate covered those files.
- Per-change process count (`/tmp/672_count.py` on `_memo_window` 2 and 5): 19 after part B, 15 after part C, 16 once the never-ran record was left out of the batch.
- `uv run --group dev ruff check scripts tests`: All checks passed. `ruff format --check`: 234 files already formatted.
- The docs search (`git grep -nE "tag --contains|_release_of|GIT_PER_CHANGE|cat-file --batch|_blobs|_change_base\(|_records_at|…"` over `README.md docs/ AGENTS.md plugins/factory/README.md .sdlc/*.md`): no output.
