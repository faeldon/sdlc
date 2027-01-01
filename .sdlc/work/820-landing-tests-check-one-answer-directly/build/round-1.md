# 820 — build round 1

No production file changed: the diff touches six files under `tests/` and adds the change's
`checks.md`. The code under test already existed, so each new test was green from the start.
Its red is shown by R27's 37 mutations below: each one broke the rule in the production file,
the named test failed on its assertion, and the file was put back byte for byte. I left the
`plan.md` scaffold as `new` wrote it; this build has no plan.

## Slices

**`tests/test_train_marshal.py`**
- **R1.** New `test_addition_refusal_answers_each_kind_of_addition` calls
  `addition_refusal()` directly, one row for each of these:
  - the joined addition
  - autopilot's train
  - a train from before `ready_at_begin`
  - a dependency still open (004)
  - `[land] batch = 2`
  - `land.auto` off

  Removed: the five whole-landing addition tests and the before-604 second half of
  `test_a_train_from_before_the_marshal_lands_as_before`.
- **R2.** `test_a_plan_past_the_batch_limit_is_refused` also carries a late addition. It asserts
  the ruling's `adds` outcome `refused: past [land] batch = 1`.
- **R3.**
  - `test_the_loop_runs_a_pairs_steps_in_one_group` becomes
    `test_a_pairs_build_group_starts_both_builders_together`. It drives in process to
    `patch-build`, then runs one real `_run_group`, and stops once both builders have met.
  - `REAL_PROCESS_TESTS` is renamed to match.
- **R4.**
  - The second half of `test_autopilots_train_meets_the_marshals_checks` moves to
    `tests/test_train_patch.py::test_autopilot_s_train_never_opens_a_round`, which asserts the
    marshal saw only the `plan` call ("no call on a kept line").
  - The `before` side of `test_with_no_marshal_reply_the_train_lands_as_today` is gone.
- **R5.**
  - New portable `test_marshal_check_refuses_a_fault_past_the_pair`. It covers:
    - three changes
    - a change named twice
    - a pair, proved once
  - `test_fault_evidence_is_a_whole_line_of_its_length` gains a row where the path is edited
    by another live change too.
  - `test_a_fault_quoting_a_line_not_in_the_red_still_bisects` asserts the fell-back
    `OUTCOME:` in the checked record.
  - The `shared` side of `test_a_fault_on_a_path_another_live_change_edits_still_bisects` is
    gone.
- **R6.**
  - `test_a_plan_that_breaks_a_dependency_is_refused` is removed.
  - `test_a_plan_that_adds_or_drops_a_change_is_refused` now asserts two things: an ORDER that
    puts a change before its dependency is refused, and the right order is not.
- **R7.** `test_a_repeated_patcher_and_broken_pair_calls_the_marshal` drives its loop side once.
  The none and self sides become direct `_loops()` calls.

**`tests/test_train_gate.py` and `tests/test_factory_gate.py`**
- **R8.**
  - `test_a_fix_the_green_build_cant_cover_runs_it_in_full` keeps `build-when` and `moved-base`.
  - New `test_reusable_build_answers_each_earlier_build`. It takes one fixture to the commit
    step and asks `_reusable_build()` about each case:
    - the found build
    - `build_when` unset
    - `build_when` not a regex
    - a sensitive path
    - an unvouched record
    - a failed build
    - another command
    - a build that was itself a reuse
    - a batch that changed
  - `_kept_then_fixed` gains `until`.
- **R9.**
  - New `test_bisect_for_reads_bisect_check_from_the_base_branch_alone`.
  - `test_land_remote_is_read_from_the_base_branch_alone` is parametrised over `land_remote`
    and `bisect_remote`.
  - The two whole-landing tests are removed.
- **R10.**
  - The failing acceptance check is now a `git diff --quiet "$(git merge-base HEAD main)"`
    section.
  - `test_a_check_on_merge_base_fails_as_stacked` is removed.
  - `test_a_stacked_check_out_of_time_pauses_the_train` runs its run-it-again case alone.
- **R11.**
  - New `test_land_rest_for_runs_only_on_the_rounds_own_digest`.
  - The two remote-reuse landings are removed.
  - `test_a_round_scope_gate_runs_check_without_its_remainder` runs only the unset case.
- **R12.**
  - `test_reusable_gate_refuses` keeps `code-move` and `untracked`.
  - The other six are now rows in
    `test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict`:
    - a build due
    - unvouched
    - the newest attempt fails
    - another command
    - a tree git no longer holds
    - no `Worktree:` line

    Each record row is put back and re-vouched afterwards.
- **R13.** The asserts of `test_a_kept_landing_change_ejects_only_its_change` move into
  `test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh`: `landed`, the reason,
  `HEAD^`, and one `Close`. Both docstrings name the loop test.
- **R14.**
  - New `test_train_build_names_the_build_only_when_due`, with three cases:
    - no build named
    - `build_when` matching nothing
    - due
  - The two whole-landing build tests are removed.
  - `test_a_train_of_one_is_gated_at_its_tip` keeps `rebased` alone.
- **R15.** `test_a_leak_under_the_tip_ejects_the_change_that_holds_it` runs under `ejecting`.

**`tests/test_pull_request.py`**
- **R16.**
  - New portable `test_overlaps_holds_every_spelling_of_the_work_folder`.
  - The fixup test keeps its three rows: OURS, `.SDLC`, and the register.
- **R17.** `test_a_changed_command_is_asked_again` keeps two explicit rows.
- **R18.** New portable `test_one_line_quotes_each_line_break`. The preview test is now one
  case, built from `\n`, `\r` and U+2028.
- **R19.** The diverged-branch test keeps `rebased`, `reset` and `merged`.
- **R20.** Explicit `"stop, before"` rows:
  - rerun: 5 rows
  - fold: 7 rows
  - deploy: 7 rows, with no skip
- **R21.**
  - A `REQUIREMENTS` table and the new portable
    `test_merge_requirements_read_into_each_pr_check_line`.
  - The two `pr-check` tests are now one whole run each.
- **R22.**
  - The prerequisite rows are merged into a `tracker` row.
  - `test_only_a_base_that_is_behind_is_marked_behind` gains `do` and asserts exit 1 and unmet.
- **R23.** `test_allow_auto_merge_refuses_a_name_not_owner_slash_repo` builds one repo and loops
  over the six names.
- **R24.** Merged into `test_a_change_landed_after_review_is_dated_measured_and_counted`, with
  `cmd_retro` last.
- **R25.** `test_prose_with_no_pair_is_sent_as_it_is` takes no parameter and runs one child over
  every text. On a timeout it names the text it stalled on.
- **R26.** The close-check test asserts three things once `pr view` fails: exit 1, the "couldn't
  read pull request" refusal, and no `pr_gate` in the report.

**`checks.md`**
- **R28.** `## The cut tests are gone and their cover stays`. Every line passes
  `read_only_command()`.
- **R29.** `## Only tests changed`, diffing from `"$SDLC_BASE"`.

## R27: the mutations

Each line gives the break, the test that failed, and its assertion.

- **M1.** `_no_additions()`'s autopilot return → `pass`.
  `test_train_marshal.py::test_addition_refusal_answers_each_kind_of_addition`, `:1149`, the
  autopilot row, got a join, not `NO_ADDITION_AUTOPILOT`.
- **M2.** `_no_additions()`'s `ready_at_begin` return → `pass`. The same test, `:1151`, got a
  join, not `NO_ADDITION_BEFORE`.
- **M3.** `addition_refusal()`'s `depends_on` refusal removed. The same test, `:1153`, `004`
  row, got `None` where a refusal was asserted.
- **M4.** `len(kept) >= limit` refusal removed. The same test, `:1155`, got `None`, not
  `past [land] batch = 2`.
- **M5.** The `excluded`/`signals` return removed. The same test, `:1157`, got `None`, not the
  `land.auto is off` `next`.
- **M6.** `marshal_check()`'s `> PAIRED_FAULTS` refusal removed.
  `test_train_marshal.py::test_marshal_check_refuses_a_fault_past_the_pair`, `:1392`, got `None`,
  not "FAULT names 3 changes, past the 2".
- **M7.** `found in named` refusal removed. The same test, `:1395`, got `None`, not
  "FAULT names 001-aa twice".
- **M8.** `_fault_refusal()`'s path-only-it-edits refusal removed.
  `test_train_marshal.py::test_fault_evidence_is_a_whole_line_of_its_length`, `:833`,
  "a path another live change edits too".
- **M9.** `order_refusal()`'s `depends_on` loop removed.
  `test_train_marshal.py::test_a_plan_that_adds_or_drops_a_change_is_refused`, `:262`, got
  `None`, not "ORDER puts 002-bb before 001-aa, which it depends on".
- **M10.** `_loops()`'s `row["after"] == row["hit"]` removed.
  `test_train_marshal.py::test_a_repeated_patcher_and_broken_pair_calls_the_marshal`, `:646`,
  "a pair of one change".
- **M11.** `_loops()`'s earlier-pair `any(...)` → `True`. The same test, `:643`,
  "no pair earlier".
- **M12.** `_reusable_build()`'s `risk_paths()` test removed.
  `test_train_gate.py::test_reusable_build_answers_each_earlier_build`, `:981`,
  "the fix's path is sensitive".
- **M13.** `_reusable_build()`'s second `_stack_matches()` removed. Two tests failed:
  - the same test, `:1005`, "the batch changed"
  - `test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]`,
    `:926`, no `("build", "002-bb")` step
- **M14.** `when` out of the first guard.
  `test_train_gate.py::test_reusable_build_answers_each_earlier_build`, `:978`,
  "build_when unset". `re.compile(None)` raised, and the row's `is None` got the `TypeError`.
- **M15.** The `re.error` return → a pattern matching nothing. The same test, `:978`,
  "build_when no regex", got a dict.
- **M16.** `vouched()` removed. The same test, `:991`, "unvouched", got a dict.
- **M17.** `verdict != "PASS"` removed. The same test, `:991`, "failed", got a dict.
- **M18.** `command != command` removed. The same test, `:991`, "other command", got a dict.
- **M19.** `i in reused` removed. The same test, `:991`, "itself reused", got a dict.
- **M20.** `bisect_for()` reads `bisect_check` from the checkout's own `.sdlc/config.toml` file.
  `test_train_gate.py::test_bisect_for_reads_bisect_check_from_the_base_branch_alone`, `:1805`,
  "the change's own bisect_check", got the NARROW command.

  My first break read `_base_command(tree, "HEAD", ...)`. That failed on a `TypeError` at
  `:1808`, because `_ready()` leaves the change's config uncommitted, as a factory build does. So
  the break the row names is the checkout's file read, above.
- **M21.** The landing gate's remote read (`factory.py`, `remote = ...`) reads the checkout's
  config file.
  `test_factory_gate.py::test_land_remote_is_read_from_the_base_branch_alone[land_remote]` and
  `[bisect_remote]` both failed at `:872`, the scope and `Command:` assertion, with the attempt
  shown.
- **M22.** `land_rest_for()`'s digest comparison removed.
  `test_train_gate.py::test_land_rest_for_runs_only_on_the_rounds_own_digest`, `:1363`, got
  `echo rest-ran` for another digest.
- **M23.** `reusable_gate()`'s `build_due()` removed.
  `test_train_gate.py::test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict`,
  `:1138`, "a build is due".
- **M24.** `_matching_attempt()`'s `vouched()` removed. The same test, `:1150`, "unvouched".
- **M25.** `found["verdict"] != "PASS"` removed. The same test, `:1150`, "newest fails".
- **M26.** `command not in commands` removed. The same test, `:1150`, "other command".
- **M27.** A tree git no longer holds is taken as matching: `paths is None or` →
  `paths is not None and`. The same test, `:1150`, "pruned".
- **M28.** Both `worktree` guards in `_matching_attempt()` removed: the outer `any(...)` and the
  inner `continue`. The same test, `:1150`, "no worktree". The `diff-tree` call on `None` raised
  a `TypeError`, which the row's `is None` got. One guard alone is covered by the other.
- **M29.** `_train_build()`'s no-build return removed.
  `test_train_gate.py::test_train_build_names_the_build_only_when_due`, `:665`,
  "no [commands] build", got `{"next": "build"}`.
- **M30.** The `build_due()` return removed. The same test, `:668`, "no change calls for it".
- **M31.** `_overlaps()`'s `casefold()` removed.
  `test_pull_request.py::test_overlaps_holds_every_spelling_of_the_work_folder`, `:2891`,
  `.SDLC/work/001-thing/intent.md`, False.
- **M32.** `or other.startswith(one)` removed. The same test, `:2891`, `.SDLC`, False.
- **M33.** The trailing `/` removed. The same test, `:2893`, `.sdlc/workshop/x`, True.
- **M34.** `_one_line()`'s `isprintable()` → `"\n" not in path`.
  `test_pull_request.py::test_one_line_quotes_each_line_break`, `:2959`, `'\r'` left unquoted.
- **M35.** `_required_line()`'s `not read["whole"]` branch never taken.
  `test_pull_request.py::test_merge_requirements_read_into_each_pr_check_line`, `:3445`,
  `{'rules': 'fail'}` row, `'unmet' == 'unknown'`.
- **M36.** `_waits_line()`'s `read["reviews"] > 0` removed. The same test, `:3445`, one
  required review row, `'unmet' == 'met'`.
- **M37.** `_read_proposal()`'s can't-be-read refusal never taken.
  `test_pull_request.py::test_close_check_reads_each_named_check_on_the_pushed_head`, `:1412`,
  got exit 0 with no refusals, where 1 was asserted.

After each file's breaks, `git diff --quiet -- <file>` exited 0. After all 37,
`git diff --quiet -- scripts plugins` exited 0. Each break was made and put back with Edit,
with no stash and no commit.

## Decisions and findings

- DECISION: [default: spec] Write R28's block as one search per line instead of joining them with `&&`. Going ahead with one per line unless told otherwise.
  - OPTION: one per line — `read_only_command()` passes every line, and under `set -e` any failing line still fails the check; the block reads differently from the spec's wording
  - OPTION: joined by `&&` — the spec's words; the list refuses a line that ends in `&&` ("an empty command between separators"), so the factory would send the check back to the person
  - WHY: R28 requires every command to pass the read-only list, and `set -e` keeps the same exit
- FINDING: Five of R20's absent-text searches can never fail: `("_step_shape", True)`, `("_step_archive", True)`, `("_step_record_landing", True)`, `("_note_deploying", True)` and `("_push_change", True)` never appeared in `tests/test_pull_request.py` at the base, because the old cases came from a `parametrize("before", [True, False])` cross. So the Design's premise that each text was found once before is wrong for these. I kept them as the Design lists them. If the cross came back, nothing in the check would fail, but that would only run cases again. R28's present-`def` searches still hold the cover.

## Notes

- `test_overlaps_...`, `test_one_line_...` and
  `test_marshal_check_refuses_a_fault_past_the_pair` are marked `portable`: they start no
  process. I haven't run them on Windows here. The gate fix took the mark off
  `test_merge_requirements_read_into_each_pr_check_line` (see the gate fix below).
- `.sdlc/retros/2027-01-01.md:682` names the renamed
  `test_the_loop_runs_a_pairs_steps_in_one_group`. It is a dated record, so I left it unchanged.

- SKIP REVIEW: behaviour: the diff changes only files under `tests/` and the change's own folder; no production file differs from the base (`## Only tests changed`, and `git diff --quiet -- scripts plugins`), so there is no product behaviour to check

## Evidence

- **Named tests.** `uv run --quiet --group dev pytest -q -p no:cacheprovider` over every test
  function the diff adds or touches (59 ids), plus
  `tests/test_land.py::test_the_boundary_set_is_named`: 97 passed in 145 s.
- **Earlier runs while building:**
  - the 12 changed marshal tests: 12 passed
  - the 16 gate and factory-gate tests: 16 passed, after fixing the `land_rest` paths literal
  - the 51 pull-request tests: 51 passed
- **Static tests.** `uv run --quiet --group dev pytest -q -p no:cacheprovider --static`:
  8 passed.
- **Lint.** `uv run --quiet --group dev ruff check tests/`: all checks passed.
  `ruff format --check tests/`: 245 files already formatted.
- **Acceptance checks.**
  `SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 820`:
  both passed ("The cut tests are gone and their cover stays", "Only tests changed").
- **R28 block on the base.** Earlier, run against the base's `tests/`, the block exited 1 as
  intended.
- **Mutations.** Each M1–M37 run was `/tmp/820/mut.sh <file> <test id>`. It prints the file's
  `git diff -U0`, then runs pytest on the id. Each run showed the one hunk and `1 failed` (two
  for M13 and M21) on the assertions listed above.
- **Production diff.** `git diff --quiet -- scripts plugins` exited 0 at the end.
  `git status --short` lists only the six `tests/` files and the change folder.
- **Docs search.** `git grep -n` in `README.md`, `docs/`, `plugins/`, `scripts/`, `.sdlc/`
  (not this change's folder) and `AGENTS.md` for the 17 removed or renamed test names: one hit,
  the retro above. `git grep -n -i -e REAL_PROCESS_TESTS -e "boundary set"` in `README.md`,
  `docs/`, `plugins/factory/README.md` and `AGENTS.md`: only `docs/CONTRIBUTING.md:140`, which
  names no count and no test, so nothing to update.

I fixed both tests that failed the gate, and the full check now passes.

**What failed and what I changed**
- **The Windows encoding check.** `test_windows.py::test_every_portable_test_s_helpers_name_their_encoding` failed for `test_pull_request.py`. I had marked the new `test_merge_requirements_read_into_each_pr_check_line` as `portable`. It calls the file's `_repo`, `_git` and `fake` helpers, and those set no encoding, so the check refused them. I removed the mark. The spec doesn't ask for this test to be portable, and the two pr-check tests it replaces weren't portable at the base. I didn't add encodings to the helpers, because that would change code other tests share, outside this change.
- **The unused-fixture check.** `test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses` flagged `test_bisect_for_reads_bisect_check_from_the_base_branch_alone`, which took a `capsys` argument it never used. I removed it.

No break is affected: M35 and M36 ran on the same test body, which is unchanged.

**Runs**
- `tests/test_suite_shape.py`, `tests/test_windows.py` and the two edited tests: 467 passed.
- `ruff check` and `ruff format --check` on `tests/`: clean.
- The acceptance checks in `checks.md`: both passed.
- The full check, `factory.py check 820`: passed. It ran on the remote for 465 s and ended on `✔ Validation passed`, the last step of `check.sh`.
- `git diff --quiet -- scripts plugins` still exits 0, so no production file has changed.

I also corrected the round-1 report, which still said this test was portable. The decision on one search per line and the finding about the five R20 searches that can't fail both still stand from round 1.

## Evidence

- `uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_suite_shape.py tests/test_windows.py tests/test_pull_request.py::test_merge_requirements_read_into_each_pr_check_line tests/test_train_gate.py::test_bisect_for_reads_bisect_check_from_the_base_branch_alone`: 467 passed in 7.3 s. Before the fix, the two gate checks failed here with the same messages the gate showed.
- `uv run --quiet --group dev ruff check tests/`: all checks passed. `ruff format --check tests/`: 245 files already formatted.
- `SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 820`: passed. "The cut tests are gone and their cover stays" and "Only tests changed" both passed.
- `uv run --quiet --script …/factory.py check 820`: ended `✔ Validation passed`. `check.sh` is `set -euo pipefail`, so no earlier step failed. `runs/machine-use.jsonl` records a `remote-gate` step of 465 s.
- `git show HEAD:tests/test_pull_request.py`: no `portable` mark above either replaced pr-check test.
