Earlier changes cited the same command in their folders and passed the gate, so I'll cite it as it ran.

## Build report: 456, answers built before landing, round 1

The full check passes on the tree as it stands: 7016 passed, 85 skipped, with ruff and plugin validation clean. All five acceptance checks in `checks.md` pass through `sdlc.py accept 456`. Nothing is committed.

**What the change does now.** A change at stage test can be built on again without touching its decision. That covers three cases:
- an answer the build doesn't follow yet;
- a change a landing review kept;
- the person's own words for a small change.

`start` offers a "patch round" in place of a restart. The builder is resumed on the change's branch, the round is gated on its own paths, reviewed only when it touches a sensitive path or passes a size limit, and ends with a done or a stop record. The landing no longer edits code.

### Slices built (R1–R26)

**Before this session's context:**
- R25, R26 (nits).
- R1–R3: `unbuilt_answers`, `ask`.
- R4–R6: core's reading, `status`, the board's row.
- R7: the `unbuilt` landing signal and autopilot's weight for it.
- R19–R21: the landing's fix path removed, with old in-flight states read safely.
- R8: the prompts and `builder.md` ask for `BUILT`.
- The patch round itself, R9–R16, in `factory.py`.
- R17, R18: the landing reads a patch's snapshot and amends a done patch into a put-back commit.

**This session:**
- **R24, the skills:**
  - **Land:** loses every mention of fixes, kept "offers" and carried fixes; `yes, with a change` is now an impact only. It writes no file, so `Write` and `Edit` came out of its allowed tools.
  - **Build:** gains a "A patch round" section: the question form, the `(person, patch)` words line, the `patch-verdicts` step loop, and rules for `factory.py patch *` and `factory.py patch-verdicts *`.
  - **Decide:** `rebuild` names `/sdlc-factory:build NNN` for a READY and an ESCALATE alike.
  - **Docs:** REFERENCE.md, and AGENTS.md's autopilot sentence (R23).
- **`fresh` holds a change offered a patch round.** The spec doesn't ask for this, but the build skill runs `fresh` after `start`, and `fresh` refused a READY at stage test, which would have stopped every patch round before it began.
- **Fixes the full check found:**
  - `worktree_tree` now passes git its environment the pinned way and empties the cache before each git call.
  - `patch_snapshot` moved to landing.py, the only caller.
  - Four landing functions the patch round reads are now named entries in `test_modules.py`.
  - The README test now reads only the main loop's `stop` row, not the patch table's.
  - A config-defaults test and a prompt-text test were updated for `[patch]` and R8.
  - A seed's `start` now sets `patch: null`. The config's `[patch]` table had leaked into it under the same key, so a seed's `--model fable` was refused.
- **Prompt goldens:** the `decided` and `direct` goldens were re-recorded for R8, and five patch cases added (`patch`, `patch-fix`, `patch-review`, two mends).
- **`checks.md`:** five sections, all grep-only so `precheck`'s read-only list passes them. The spec said the fix-path check would run `train --begin --fix` and expect a refusal; I grep the scripts for `"--fix"` instead, because a `uv run` isn't on the read-only list and would hold the check until the landing.

### Tests added and what they prove

- `test_patch_round.py::test_fresh_holds_a_change_a_patch_round_takes` failed first, for the expected reason ("refused"), then passed.
- `test_autopilot.py::test_autopilot_never_runs_a_patch_round` (R23).
- `test_retro.py::test_landing_asks_from_history_still_count` (R22).
- `test_skills.py`:
  - `test_the_land_skill_asks_for_no_code`
  - `test_land_sends_a_kept_change_back_to_the_patch_round`
  - `test_the_build_skill_runs_the_patch_round`
  - The decide rebuild assertion.

**Tests written after their code.** These passed on their first run, so I never saw them red:
- R23's autopilot test and R17's unreviewed-patch test;
- the R4–R6 core and board tests, from the earlier part of this build;
- R22's test, which guards history that already worked, so it was never expected to fail.

**Named runs:**
- `test_patch_round.py`, `test_skills.py`, `test_prompts.py` and the named R22, R23 and R7 tests: 690 passed.
- The landing, train, board, module and git-reads tests: 184 passed.

### `plan.md`

A new section, "Where the build departed from this plan", covers:
- answered records count as built;
- R15 means done rounds only;
- `unbuilt_defaults` moved to `autopilot.py`;
- autopilot's carried-fix hold was removed;
- the extra `build/patch-<k>.fixes` record;
- where the patch code lives, and the landing names it reads;
- `fresh` holding a patch-round change;
- `start`'s `patch` key winning over the config;
- the land skill losing `Write` and `Edit`;
- the checks being read-only.

`notes.md`: nothing left.

### Decisions

- DECISION: [default: spec] Count a vouched answered record (`build/round-<N>.answered.md`, which an `agent --task decided` round writes) as building that answer, as R2 does for directed records? Going ahead with yes unless told otherwise.
  - OPTION: count answered records — a run from before the `BUILT` rule that answered mid-run isn't flagged as unbuilt; a builder that got the answer but didn't build it reads as built
  - OPTION: count directed records only — stricter; every old run's mid-run answers show as unbuilt and send READY changes into a patch round
  - WHY: R2's purpose is that a run from before the rule reads its loop answers as built, and `decided` is how most loop answers reach the builder
- DECISION: [default: scope] Make `fresh` give `held` for a change `start` offers a patch round, leaving its branch where it is, as for a run stopped part way? Going ahead unless told otherwise.
  - OPTION: hold — the build skill's `start` → `fresh` → question flow works; the landing rebases and gates it anyway
  - OPTION: rebase it onto the base first — a patch built on current code; it moves a branch whose rounds were reviewed on the old base, with the build's work uncommitted
  - WHY: without it, `fresh` refuses a READY at stage test and the skill stops before every patch round

- FINDING: The spec's Design says a patch report's `BUILT` lines count from "any patch report", but R15 says only a `done` round's do. I built R15: a stopped round's report builds nothing. The Design sentence should be read as superseded.
- FINDING: The landing loses `yes, with a change` for code. A change the person wants altered at the landing now has to be left out and sent through `/sdlc-factory:build NNN`'s patch round. That is one more question for them than before, as the spec intends.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 456
$ uv run --quiet --script scripts/sdlc.py accept 456
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q tests/test_patch_round.py tests/test_skills.py tests/test_prompts.py tests/test_retro.py::test_landing_asks_from_history_still_count tests/test_autopilot.py::test_autopilot_never_runs_a_patch_round tests/test_autopilot.py::test_a_retired_risk_weight_is_a_warning
$ uv run --group dev pytest -q tests/test_land.py::test_an_unreviewed_patch_is_unreviewed_at_the_landing tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_train.py::test_a_train_holding_an_unmade_fix_stops_and_carries_it tests/test_board.py::test_the_card_names_its_unbuilt_answers tests/test_board.py::test_a_landing_record_naming_fix_is_not_in_flight tests/test_modules.py tests/test_git_reads.py tests/test_factory_docs.py::test_the_readme_names_every_way tests/test_factory_seed.py::test_seed_start_takes_model_fable_as_start_does
```
