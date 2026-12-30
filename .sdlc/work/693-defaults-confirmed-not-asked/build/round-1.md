# Round 1 — build

## Slices

1. **The approver may carry any default the build follows (R1, R2, R9).** `weigh_text()` always
   gives `common.md`'s `weigh` part. `weigh-no-confirm` and `no_confirm_why()` are removed.
   `run_state.uncarried()` no longer takes the sensitive paths or `closes:`. The approver doc,
   `common.md`'s `weigh` and `mend.md`'s `confirm` now give the new rule: CONFIRM a scope, policy
   or cost default the build follows, on any change; never settle or carry a blocking line, an
   unfollowed default, or a destructive, secret or published-interface default.
2. **What the build doesn't follow (R3–R8).** New `factory.unfollowed_defaults()` (after
   `unbuilt_answers()`), built on `built_lines()`, `done_patches()` and
   `echoes_followed_builder()`. Its readers:
   - the approve prompt, through `weigh_text(…, unfollowed)` and the new `weigh-unfollowed` part;
   - the rework prompt, through the new `rework.md` `## defaults` part, given only when no docs
     round runs;
   - `uncarried()`, which says `NOT_BUILT_WHY`. It is not named `UNFOLLOWED_WHY`: that name
     holds `OWED`, which `test_the_loop_never_reads_owed` bars from the loop's code;
   - `cmd_decisions()`'s settle refusal;
   - `land_parts()`, whose `assumed` now leaves them out;
   - `land_signals()`, which leaves the change out;
   - `_dispose()`, which ticks only `assumed`.
3. **Decide stops asking carried defaults and can take one back (R10–R12).** `cmd_ask()` gains
   `carried` and `--take` (with `_take_refusal()`). `items` holds only what is asked, and `next`
   is `decide` only while something is asked. The decide skill gains the `D<n>,…` argument, the
   `--take` call, the carried block, the settled-call answers (`leave it settled` records
   nothing), and the overturn edit that writes `  - OVERTURNED: <reason>`.
4. **An overturned call (R13–R15).** In `run_records.py`: `OVERTURNED_RE`, `SHOWN_AT_LANDING`,
   `indented_run()`, `last_indented()` and `overturned_reason()`. `read_ledger()` gives
   `overturned` only on a line that has one, so an old ledger reads exactly as before (R19).
   - `unbuilt_answers()` (factory) and `unbuilt()` (core copy) list an overturned line as changed
     until a done patch round that was sent it says BUILT.
   - Both `echoes_followed_builder()` copies leave an overturned line out.
   - The landing shows `Overturned by you` with both calls, under a settled heading that names
     `/sdlc-factory:decide NNN D<n>`.
5. **Shown at landing (R16).** `train --begin` records each member's settled ids
   (`_member_entry(…, settled)`). `landing._see_settled()`, called from `cmd_land` under
   `--by person` beside `_see_findings()`, adds `  - SHOWN AT LANDING` under each one once. It is
   in `MEMBER_READERS`.
6. **The retrospective's figure (R17, R18).** `run_records.ledger_settled_marks()`.
   `autonomy_counts()` gains `settled_calls`, and overturned lines are left out of the default
   marks. `run_counts`' `defaults_settled` counts overturned lines. `retro._autonomy()` gives
   `overturned` `{count, n, rate, unmeasured}`, with count and rate None in a window with no
   marks, and `UNMEASURED` drops the entry once it is measured. The report adds the line `Settled
   calls overturned:`.
7. **Two thrown-away git reads (R20).**
   - `_landing_hashes()` lists the paths, asks `landing._unlanded()`, then hashes what is left
     (`_tree_hashes(…, paths)`).
   - New `landing._behind_count()`. `_behind_base()` uses it, and `train._bring_up_behind()`
     calls only it.
8. **A move the module rule asked for.** With the `closes:` bar gone, only `landing.py` calls
   `intent_closes()` and `_closes_items()`, so `tests/test_modules.py` moved them there.
   `test_an_agent_run_reads_the_closes_once` now counts one read a session, not two: the run's
   reading no longer reads the closes.

No plan.md was written; its scaffold is untouched.

## Tests and what they prove

All are new unless marked as rewritten.

- `tests/test_factory_decisions.py`:
  - `test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue` (R1);
  - `test_a_confirm_on_a_sensitive_change_is_carried` (R2);
  - the parametrized `unfollowed_defaults` cases, with the supervisor and echo tests (R3);
  - the approve-prompt unfollowed test (R5);
  - the uncarried-unfollowed and settled-unfollowed tests (R6);
  - rewritten: the 202 R10 carried test, plus `test_a_change_whose_only_open_line_is_carried_says_ship`
    and `test_an_unfollowed_confirm_stays_an_item` (R10);
  - the `--take` test and the parametrized take refusals (R11);
  - the four tests on the `OVERTURNED_LEDGER` fixture (R13, R14).
- `tests/test_prompts.py`:
  - `test_a_rework_prompt_names_each_unfollowed_default` (R4);
  - the recorded `approve-defaults-unfollowed`, `rework-defaults` and `mend-confirm`.
- `tests/test_land.py`:
  - `test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing` (R7);
  - `test_a_confirmed_default_alone_is_never_clear` (R8);
  - `test_the_landing_shows_an_overturned_call_with_both_calls` and
    `test_land_parts_gives_each_overturned_call` (R15);
  - three R16 tests: begin records, a person's landing marks and a rerun adds nothing, autopilot
    marks none;
  - `test_the_bring_up_reads_only_how_far_behind` (R20).
- `tests/test_retro.py`:
  - `test_autonomy_counts_reads_the_settled_calls_marks` (R17);
  - `test_retro_counts_the_settled_calls_overturned` (R17, R18);
  - `test_a_window_from_before_the_marks_never_reads_zero_overturned` (R18).
- `tests/test_factory_gate.py`: `test_landing_hashes_never_reads_an_unlanded_output` (R20).
- `tests/test_train_lifecycle.py`: a `landing._see_settled` row in `MEMBER_READERS`.

## Proved it can fail

Each requirement's code was broken with Edit, its test run by name and seen failing on its
assertion, then restored with Edit and run green again.

- R1: `weigh_text()` given `weigh-bare` in place of `weigh`: `test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue` went red.
- R2: `uncarried()`'s unfollowed condition flipped:
  `test_a_confirm_on_a_sensitive_change_is_carried` went red. So did the uncarried-unfollowed
  test (R6).
- R3:
  - dropping the done-patch clause failed the parametrized D4 case;
  - dropping the builder-raise clause failed the D1 case.
- R4:
  - `elif unfollowed` turned into `if` failed the docs case of
    `test_a_rework_prompt_names_each_unfollowed_default`;
  - the part removed failed the named case.
- R5: `weigh-unfollowed` left out: the approve-prompt unfollowed test went red.
- R6: `cmd_decisions()` passing no unfollowed ids: the settled-unfollowed test went red.
- R7:
  - the `land_signals()` exclusion removed: the batch assertion of
    `test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing` went red;
  - `_dispose()`'s filter removed: the same test went red on "never confirmed unbuilt".
- R8: the `assumed` signal removed: `test_a_confirmed_default_alone_is_never_clear` went red on its
  kinds.
- R9: proved by the `checks.md` check `the-approver-carries-scope-defaults`. It passes on this
  tree and fails against HEAD's three files.
- R10: carried lines left in `asked`: the rewritten 202 R10 test went red.
- R11: `_take_refusal()` refusing a settled line: the take test went red.
- R12: proved by the `checks.md` check `decide-takes-a-settled-call`. It passes on this tree and
  fails against HEAD's `SKILL.md`.
- R13: `overturned_reason()` made to return None: four overturned tests went red.
- R14:
  - factory: the sent check removed failed the not-sent test, and the echo check removed failed
    the echo test;
  - core: the echo check removed failed, and the `to_patch` check removed failed the not-sent
    test.
- R15: the `Overturned by you` block emptied:
  `test_the_landing_shows_an_overturned_call_with_both_calls` went red.
- R16:
  - begin recording no ids: the begin test went red;
  - the already-marked check removed: the rerun assertion went red;
  - autopilot's landing calling `_see_settled()`: the autopilot test went red.
- R17:
  - `shown` leaving out the overturned lines: the counts test went red;
  - the overturned skip in the default marks removed: the defaults counts went red.
- R18: `count` not None when `n` is 0: `test_a_window_from_before_the_marks_never_reads_zero_overturned`
  went red.
- R19: no code of its own. The R13 break above shows the overturned key is all that differs.
  `test_a_ledger_without_alternatives_reads_as_before` passes unchanged.
- R20:
  - `_landing_hashes()` hashing every path then filtering:
    `test_landing_hashes_never_reads_an_unlanded_output` went red, `gate.log` read;
  - `_bring_up_behind()` calling `_behind_base(…)[0]`:
    `test_the_bring_up_reads_only_how_far_behind` went red on the `diff --name-only` call.

## The docs' lists

- The retired names: `git grep -n "no_confirm_why\|weigh-no-confirm" -- plugins scripts docs tests`
  prints nothing.
- The old bar: `git grep -n -i confirm` over `docs`, `README.md`, the factory README, skills and
  agents, filtered for `sensitive`, `closes`, `barred` and `never on`. Only the new wording is
  left.
- `git grep` for `Settled by the approver`, `Overturned by you` and `settled by the approver`
  across the docs.
- `git grep` for `autonomy` and `overturn` across `README.md`, `docs/REFERENCE.md`,
  `docs/FEATURES.md`, `docs/PROCESS.md` and the factory README.

What I brought in line:

- `factory.py`'s module docstring (*Decisions that are a person's*);
- the factory README's default paragraph and *The patch round*;
- `docs/REFERENCE.md`'s `overturned` figure;
- `land/SKILL.md`'s blocks and excluded list;
- the docstrings of the functions above.

`tests/test_feature_map.py` passes, with no new name to map.

## Notes

`notes.md` is not written. Nothing is left over.

- DECISION: [default] An overturned settled call counts as built only by a done patch round
  whose ask record names `ANSWER: D<n>` and whose report says `- BUILT: D<n>`. A loop round's
  BUILT line, a raise built in its own round, or a directed or answered record never counts.
  Going ahead with this unless told otherwise.
  - OPTION: only a done patch round that was sent it — the loop's builds followed the approver's call, so only a build sent the person's answer builds it; a reviewer default that was settled already had a BUILT line, which would otherwise read the overturn as built
  - OPTION: any BUILT line after the raise, as an answer kept as is — no new rule; an overturn would read as built at once, and the person's answer would land unbuilt
  - WHY: R14 asks that an overturned call be built, and the only build that sees the answer is the patch round that is sent it
  - REASON: spec
- DECISION: [default] Change existing assertions beyond the ones R19 names, where this change's
  requirements contradict them. Going ahead with this unless told otherwise. The changed
  assertions:
  - the 202 R10 carried test (R10);
  - the recorded approve and mend prompts, with `approve-defaults-sensitive` and
    `approve-defaults-closes` removed (R1, R5);
  - the landing's settled-heading assertion (R15);
  - `test_skills.py`'s two approver-doc tests (R1, R9);
  - the closes-read count in `test_an_agent_run_reads_the_closes_once`, now 1 (R2 removes the
    reading's call);
  - the `intent_closes()` and `_closes_items()` callers, now `factory.landing.*` (the module rule);
  - `test_land.py`'s `_carried` fixture, the 202 R7–R9 tests' (R7): its D2 is the code
    reviewer's default with no `- BUILT:` line, which the landing now leaves out, so the fixture
    adds a round-2 report saying `- BUILT: D2`, as the R7 test does.
  - OPTION: change them — each now pins the behaviour the spec replaces; `read_ledger()` adds `overturned` only when set, so R19's fixtures still pass unchanged
  - OPTION: keep them and bend the code — the code would then contradict R1, R2, R10 or R15
  - WHY: R19 names only the retro and decisions assertions, but these others pin the very behaviour R1, R2, R10 and R15 change
  - REASON: spec

## Evidence

The named test runs, one worker (`SDLC_CPUS=1`):

- `env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py tests/test_retro.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_train_lifecycle.py tests/test_metrics.py`:
  2153 passed and 2 failed (`test_a_ledger_without_alternatives_reads_as_before`, and the module
  line for `intent_closes`). Both were fixed: the `overturned` key is now given only when set,
  and the two functions moved.
- Then a run of `tests/test_factory_decisions.py`, `tests/test_modules.py`,
  `tests/test_autopilot.py`, `tests/test_factory_seed.py` and `tests/test_register_github.py`,
  `-k "alternatives or line_between or closes or overturn or own or issue"`: 124 passed.
- `uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py`: 749 passed.
- `env -u SDLC_FACTORY_AGENT_SESSION … pytest -q tests/test_train_lifecycle.py`: 43 passed. Under
  this agent's session the file's module fixture refuses, as it does on HEAD, since the session
  marker is set before `as_the_person` applies.
- R20's two tests ran red on their assertions before the code, then green, both on the code and
  again after each proof: 2 passed.
  `test_a_printed_reset_quotes_a_tree_holding_a_space` and
  `test_a_gate_leaves_out_what_the_base_ignores` both pass: 4 passed.

The other evidence:

- `uv run --group dev ruff check plugins scripts tests`: all checks passed.
- `uv run --group dev ruff format --check plugins scripts tests`: 314 files already formatted.
- Both `checks.md` sections, run by hand under `sh -e`: pass.
- `git grep -n "no_confirm_why\|weigh-no-confirm" -- plugins scripts docs tests`: nothing.
- The first full gate through `factory.py check 693` (its remote run, 52777315565) was red on
  three tests:
  - `test_the_loop_never_reads_owed`, from the constant's name;
  - `test_the_landing_shows_each_assumed_default_with_its_default` and
    `test_the_landing_yes_confirms_carried_defaults`, from the `_carried` fixture.

  All three were fixed as above. `uv run --group dev pytest -q tests/test_prompts.py
  tests/test_factory_sweep.py` gave 151 passed, and the landing's carried and assumed tests 23
  passed. `factory.py check 693` was then run again on the finished code. It was green (remote gate
  run 52779622106 passed, `claude plugin validate --strict` passed, exit 0), and no code was
  edited after it.
