I built change 769 as specified, R1 to R21, and left it uncommitted. The full gate is green: `factory.py check 769` exited 0, the remote gate run 52864716916 passed and `claude plugin validate --strict` passed.

## Slices built

- **The trial module** (`plugins/factory/scripts/trial.py`, new). It holds:
  - the `[trial] code-review` key, read from the base branch only (R1), and the trial's identity hash (R15);
  - the record, written once at round 1's review and vouched by the records ledger (R3);
  - the opus/medium models for our code reviewer and the arbiter in a taken round (R4);
  - the `/code-review` session in a scratch `git clone --local --no-checkout`, tried twice at most, with FAILED/UNCOUNTED records (R5–R7, R9, R10);
  - the reply reader (R8), and the pooling and marks (R11, R12), with `minor`/`spec` drops carried to notes (R13);
  - the count from history and open worktrees (R14), the report, result and blind sample (R16–R18).
- **Readers in `scripts/run_records.py`**: `read_trial()` and `trial_marks()`, and the three record paths under `runs/`.
- **Hooks in `factory.py`**: config, start, the build question, run fields and digest, verdicts, agent, arbitrate, carry and the model choice, plus a new `trial` command (`--json`, `--sample`). `run_state.py` names `code-review` as missing.
- **Prompt and agent text**: a `trial` part in `prompts/arbitrate.md` and an *In a trial round* section in `agents/arbiter.md`. Neither names a source.
- **Config and docs**: `[trial] code-review = true` in this repo's `.sdlc/factory.toml`. The factory README gets a bullet, the commented key, the base-branch list, the *Mechanism* line and the three record paths in its tree. CONTRIBUTING gets a *Layout* row, FEATURES a `trial` entry and a note on the build entry.
- **Acceptance**: `checks.md` covers R19 (nothing acts on the result), R20 (the trial is on here) and R21 (the docs).

## Tests

`tests/test_trial.py` has 22 tests covering R1–R18, using five neutralised `/code-review` replies in `tests/fixtures/code-review/`. Every session is a fake `claude`, so nothing is paid. I also added a golden prompt case, `arbitrate-trial`, recorded in `tests/prompts/arbitrate-trial.txt`.

## Each test fails when its code is broken

Each line says what I broke and which test went red on its assertion. Every break was then restored with Edit.

- R1: made `setting()` read the checkout's own `factory.toml` instead of the base branch's. `test_the_trial_is_read_from_the_base_branch_alone` went red: `trial` appeared in `config`. A first attempt through `load_config` recursed rather than failing on the assertion, so I replaced it.
- R2: made `run_field()` always return a `trial` key. The test still passed, so I added `"trial" not in off["fields"]`. Then `test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes` went red.
- R3: removed the `light` rule from `left_why()`. `test_a_change_is_taken_in_once_and_left_out_for_each_reason` went red: `None == 'light'`.
- R4: made `session_model()` return None. `test_a_trial_round_moves_only_ours_and_the_arbiter_to_opus` went red: `('haiku', 'low') == ('opus', 'medium')`.
- R5: dropped the "code.md filed" condition from `missing()`. `test_neither_trial_reviewer_is_given_the_other` went red: `['code', 'code-review']`.
- R6: removed the scratch's `remote remove origin`. `test_code_review_runs_in_a_scratch_that_leaves_nothing_behind` went red: `'origin' == ''`.
- R7: removed the changed-scratch check. `test_a_code_review_that_writes_fails_and_one_that_reaches_the_change_stops` went red with "a fresh scratch each try" (1 == 2).
- R8: removed the count check in `read_code_review()`. `test_a_reply_that_does_not_read_fails_and_never_reads_as_nothing_found` went red with "miscounted".
- R9: allowed one attempt instead of two. `test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change` went red: 1 == 2.
- R10: dropped the `VERSION:` line. `test_a_read_code_review_is_filed_with_its_version_head_and_diff` went red: `None == '2.1.400'`.
- R11: left the pooled list unsorted, which turned the test red on order. Then I removed the arbiter's deny rules; that first failed on a `ValueError`, so I added an assert first, and `test_the_arbiter_is_not_told_who_raised_what` went red on it.
- R12: let a `KEPT` answer marked other than important through. `test_each_mark_reads_and_a_wrong_one_is_mended` went red: `rework == stop`.
- R13: stopped carrying `minor` drops. `test_minor_and_spec_findings_reach_notes_and_never_rework` went red: 0 == 1.
- R14: stopped in-flight changes holding places. `test_the_trial_ends_by_itself_at_30_counted_or_150_dollars` went red with "in flight holds".
- R15: took the invocation out of the identity hash. `test_changing_the_rule_or_a_model_starts_the_count_again` went red: identical hashes.
- R16: counted every important finding as "alone". `test_the_report_counts_each_reviewer_from_history_and_open_folders` went red: `(2, 0, 3, 0) == (0, 2, 1, 2)`.
- R17: changed the keep threshold from `>=` to `>`. `test_the_result_follows_the_rule_and_a_short_trial_gives_none` went red: `keep code-review == keep both`.
- R18: drew the sample unseeded. `test_the_sample_is_blind_and_stable` went red with "stable".
- R19–R21: the `checks.md` sections prove these; `sdlc.py accept 769` passed all three.

After the last restore I grepped for leftover breaks (none), and the trial, prompt and stage-lifecycle tests ran green together (195 passed).

## The first gate's failures

The first `check` came back with ten failures, all from tests that every module has to satisfy:
- **Strings and the memo**: two f-strings held a literal `/reviews`, now built from path parts. The memo is now emptied after `_diff` and the scratch's `git apply`.
- **Registry lists**: `trial.py` is added to `tests/test_windows.py`'s list and `.sdlc/function-heat.py`'s.
- **Stage readers**: `trial._change_record` and `trial._stage_of` are listed in `tests/test_stage_lifecycle.py`.
- **Golden prompt and README**: the arbitrate golden case is added, and the README's record tree names the three trial files.
- **Test hygiene**: the prompt assertions now read through `unpathed()`, and an unused `capsys` fixture is gone.

## Other notes

- `plan.md` is still the unfilled template; I didn't write one.
- There is no `notes.md`.
- Docs search: I grepped `docs/`, the factory README and `AGENTS.md` for the lists this diff extends (factory modules, `tune`/`sweep` command entries, the `[models]`/base-branch table lists). Each place is updated as listed above.

## Decisions

- DECISION: [default: spec] Allow `git clone --local` in `test_the_factory_makes_no_network_git_call`? Going ahead with the exception unless told otherwise.
  - OPTION: exempt `clone` only when `--local` is in the same call — the scratch R6 needs passes, and every other clone still fails; the guard has one more rule
  - OPTION: build the scratch another way (e.g. `git worktree add` in a temp dir) — the guard stays as it was; the worktree would show in `git worktree list`, which R6 forbids
  - WHY: R6 names `git clone --local`, which never reaches the network
- DECISION: [default: spec] The spec's Verification says no other test changes but R2's comparison. Going ahead with changes to five shape and registry tests.
  - OPTION: keep them — they add the new module to `tests/test_modules.py`, `tests/test_windows.py`, `tests/test_stage_lifecycle.py` and `.sdlc/function-heat.py`'s list, plus a golden case in `tests/test_prompts.py`; each test fails on any new module otherwise
  - OPTION: build the trial inside existing modules — no registry edits; the trial can't be taken out whole, as the intent asks
  - WHY: the gate fails without them, and none loosens a rule but the `clone --local` exception above
- DECISION: [default: spec] Leave a change out with `LEFT: no code reviewer` when its panel has no `code`? Going ahead unless told otherwise.
  - OPTION: a reason of its own — the report says why it was left; one more reason to read
  - OPTION: fold it into `light` — fewer reasons; it misnames a full-depth run
  - WHY: R3's list doesn't cover a panel without `code`, and there is nothing to pool with
- DECISION: [default: spec] Write `IDENTITY:` on `LEFT:` records too? Going ahead unless told otherwise.
  - OPTION: yes — left changes are counted per trial and an earlier trial's are told apart; one more line
  - OPTION: no — the record is shorter; R15's earlier-trial counts lose the left changes
  - WHY: R15 counts earlier identities' records, and `LEFT:` records are records too
- DECISION: [default: spec] Read dropped changes from `Drop` merges and open worktrees only? Going ahead unless told otherwise.
  - OPTION: those two — reads git alone; a change dropped through a pull request (on its issue only) isn't read, so its trial spend isn't counted
  - OPTION: read the issue too — complete; the report would call `gh` from a pure reading
  - WHY: this repo lands directly, and the report says how many dropped changes it read
- DECISION: [default: spec] Leave a change out with `ended: 30 counted` once counted plus in-flight changes reach 30? Going ahead unless told otherwise.
  - OPTION: reuse that reason — one reason for the limit; it reads "30 counted" before 30 have counted
  - OPTION: a new `ended: 30 taken` — exact; one more reason
  - WHY: R14 has in-flight changes hold places, and the limit is the same
- DECISION: [default: spec] Add a line to the short build question too, beside R4's long-form clause? Going ahead unless told otherwise.
  - OPTION: yes — the person sees the extra runs and Opus in the dialog itself; one more line
  - OPTION: long form only — the short question stays as it was; the cost is only in the details
  - WHY: the start question shows the short form first, and R4 asks that the question say the trial may run

## Person's steps
- PERSON: after landing, watch the first taken change's round 1. Confirm that `claude` accepts R6's flags, `/code-review` runs after `code.md`, `runs/trial-reply.md` and `runs/trial.diff` appear, the arbiter's answers carry marks, and `factory.py trial` shows one counted change and its spend. This is a paid run, for the maintainer.
- PERSON: once the trial ends, run `factory.py trial --sample`, have it judged blind in one approved session, and compare those marks and joins with the arbiter's before using the result. This is paid, for the maintainer.

## Evidence

- **Gate, first run**: `uv run --quiet --script …/factory.py check 769` exited 1 with the ten failures above (remote run 52862748802).
- **Tests after the fixes**:
  - `pytest -q -n 4` on test_windows, test_function_heat, test_git_reads, test_factory_docs, test_pull_request (the merge-or-review test) and test_prompts: 672 passed.
  - The same on test_stage_lifecycle, test_suite_shape, test_prompt_paths, test_trial, test_modules and test_git_reads: 367 passed.
- **Golden prompt**: `SDLC_RECORD_PROMPTS=1 … test_prompts.py::…[arbitrate-trial]` failed by design and wrote `arbitrate-trial.txt`. It differs from `arbitrate.txt` only by the mark line.
- **Each requirement's test, by name** (one run each against its break, listed above): each went red on its assertion. For R1 and R11 the first break gave a recursion or `ValueError`, and the second gave a real assertion.
- **After the restores**:
  - A grep for leftover breaks found none.
  - `ruff check` on plugins/factory/scripts, scripts, tests and `.sdlc/function-heat.py`: all checks passed.
  - `ruff format --check .`: 557 files already formatted.
  - `pytest -q -n 4` on test_trial, test_prompts and test_stage_lifecycle: 195 passed.
- **Gate, second run**: `factory.py check 769` exited 0. Remote gate run 52864716916 passed, and validation passed.
- **Trial on this repo**: `factory.py trial` printed "0 of 30 counted, $0.00 of $150 spent" and "Result: none while the trial runs", exit 0. `trial --sample` printed "0 findings", exit 0.
- **Acceptance**: `sdlc.py accept 769` passed, but first warned that the docs check greps a phrase a rewrap could split. I rewrote those lines as `grep -qzE`. The rerun passed all three checks with no warnings and the working tree unchanged (19 entries before and after).

I rewrote the "Nothing acts on the trial's result" check with plain `grep`, so the factory can now run it before the landing. The read-only list passes all three sections, and `sdlc.py accept 769` runs them green with no warnings.

## The rewrite

The R19 check had four `git grep` lines, which the list refuses. Each is now plain `grep`, which the list allows, and the check still asserts the same four things:

1. `factory.py` has exactly one `trial.result(` call: `grep -cE … factory.py | grep -qx 1`.
2. Exactly one `.py` file under `plugins` and `scripts` calls it: `grep -rlE --include='*.py' … | grep -c . | grep -qx 1`. With line 1, that file must be `factory.py`. Lower-case `-r` doesn't follow symlinks, so the list accepts it.
3. The call sits inside `cmd_trial`. Plain grep has no `-p` (show the enclosing function), so I keep only the top-level `def` lines and the call, take the line just before the call with `grep -B1`, and assert that it reads `def cmd_trial(`.
4. Nothing in `trial.py` calls `result(`. This line is unchanged apart from `git grep` becoming `grep`.

My first version of line 2 checked that some listed file was `factory.py`, not how many were listed. I caught that in the failure test below, and it now counts the files.

## Can it still fail

Using a scratch copy of the two scripts, never the tree, I ran the block as built and with three violations:
- As built: exit 0.
- A second caller in another file: exit 1.
- A second call in `factory.py`: exit 1.
- A call to `result(` added to `trial.py`: exit 1.

## Evidence

- **The list**: `factory.off_list_checks()` on the change folder, which is the factory's own reading through `sdlc.py checks` and `landing.read_only_command()`, returned `[]` both before and after the line-2 fix.
- **Accept**: `uv run --quiet --script scripts/sdlc.py accept 769` gave `passed: true`, no warnings and no problems, with each of the three checks passed. The tree stayed at 19 status entries before and after.
- **Testing the greps by hand**: `grep` is a shell function in my session, and it dropped the `^def ` branch of the line-3 pattern. Under plain `sh -c`, which is how `accept` runs a check, the pipeline printed `def cmd_trial(…)` followed by `said = trial.result(out)`, as intended.
- **Gate**: only `checks.md` in the change folder changed since the last green `factory.py check 769` (remote run 52864716916), so that gate result still stands and I didn't run the suite again.
