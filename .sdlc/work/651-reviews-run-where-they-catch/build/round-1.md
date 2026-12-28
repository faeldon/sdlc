The gate is green (11,054 passed, 94 skipped; ruff and `claude plugin validate --strict` clean), with nothing edited after it.

# Build report: 651, round 1

All 17 requirements are built and tested, and the full gate passed with nothing edited after it. Nothing is committed. Two things to flag:

- **Defect found and fixed:** the base screenshot set wasn't git-ignored on a host without `.sdlc/reports/`, so it would have shown up in the change's diff.
- **Mishap, recovered:** two of my scripted edits wiped `tests/test_train.py` and `tests/test_land.py` mid-build. I restored both from HEAD, re-applied the earlier edits from the session transcript, and used only the Edit tool after that. The diff and the full suite both check out.

## What was built
- **Landing's behaviour review (R1–R4).** The landing skips its behaviour review when all of these hold:
  - the run was full depth;
  - the newest round's behaviour reply is a `PASS` that `runs/unrun` doesn't list;
  - no patch round is done;
  - the base branch's gate is a current `PASS` and nothing read red at landing.

  After a resolved conflict the whole panel still runs. `land-verdicts` names what it left out and why. That goes on the step record (in a train too), on the board's landing card, and as a line in the landing question that is never a risk signal.
- **Patch rounds (R5–R8).**
  - A person's round that is due is reviewed by the roles that raised what it builds, or the full panel when none did.
  - A train's round is reviewed by its kept lines' roles, plus docs where that reviewer joins.
  - No review when the round changes nothing outside the change folders, or answers a red alone.
  - The patch question, its preview, and the landing question's two train clauses now say who reviews.
- **Light depth (R9–R11).** Unset, it runs `code` and `behaviour` at either tier. A host's own list is kept whole. An old test reply never makes a light run full depth.
- **UI reviewers (R12–R16).**
  - A change that names a `[ui] paths` path gets one base screenshot set, before its first build, stored where no reviewer reads it as the change's own.
  - A build round's ui/ux review whose shots match the base byte for byte starts no session and leaves a vouched left-out record.
  - The round doesn't wait for a left-out reviewer; status, the board and the landing name it.
  - Ship never reads the base set, and the build question states the rule.
- **Docs (R17):** README, `tuning.py`, REFERENCE.md and the build skill, checked by a `checks.md` section.

## Other changes
- **The base-set defect:** `take_base_shots()` now creates `.sdlc/reports/` with its `.gitignore` before shooting. The R12 test pins it, along with a new "never shot twice" case (that guard wasn't actually tested before).
- `land_parts()` now reads the rounds once for both the nits and the new landing-question line. That kept the train's git-call limits unchanged.
- The builder's skip prompt now reads "the behaviour reviewer can be left out…" rather than "any of behaviour…". The Tier 1 prompt already had that awkward wording; I re-recorded `tests/prompts/build-skip.txt`.
- `sdlc-factory:build`'s SKILL.md size limit went from 31,700 to 31,800 bytes for the quoted UI clause R16 requires, with a note beside it as 629 had.
- Test fixtures: R1 now skips the landing review on the train tests' full-depth fixtures, so tests that need one opt into the light depth (`light=True`, `LIGHT_PATH`). That matches most real runs. Two gate-then-review landing tests instead drop round 1's behaviour reply. `red_at_landing` is added to the list of functions that read the train's state.

## Each requirement's test, made to fail
- **R1:** made the landing always want `behaviour`. `test_a_clean_full_depth_landing_runs_no_behaviour_review` failed: `('review', ['behaviour']) == ('pass', [])`.
- **R2:** in `test_the_landing_behaviour_review_still_runs_when`:
  - removing the red-at-landing check failed `red-earlier-round` and `red-train-entry`;
  - removing the gate check failed `no-gate`;
  - removing the resolved-conflict branch failed `resolved`;
  - removing `trim_round`'s depth, reply, verdict, unrun and patch checks failed `light`, `changes`, `no-reply`, `unrun`, `patched-by-person` and `patched-by-train`.
- **R3:** returned no left-out list, and the clean-landing test failed (`[] == [{'role': 'behaviour', …}]`). Dropped the board label, and `test_a_landing_card_names_the_review_it_left_out` failed. I changed that test to read the title with `.get` so it fails on the assertion, not a `KeyError`.
- **R4:** dropped the landing-question line, and `test_the_landing_question_says_when_behaviour_reviews_at_landing` failed.
- **R5:** a due round took the full panel, and `test_a_patch_round_is_reviewed_by_the_roles_it_answers` failed (full panel vs `['code', 'ui']`).
- **R6:** added `code` to every train round, and `test_a_train_round_is_reviewed_by_its_kept_roles` failed.
- **R7:** disabled `no_review_why()`, and `test_an_empty_or_gate_fault_patch_round_is_not_reviewed` failed (`('review', ['code']) == ('done', [])`).
- **R8:** `reviewed_by()` always said full panel, and `test_the_patch_question_and_preview_say_who_reviews` failed. Restoring the old `PATCHED_SAID` wording failed `test_the_landing_question_names_the_marshal_for_two_or_more`.
- **R9, R11:** proved earlier in the round. Adding `test` to the light panel failed `test_the_light_depth_runs_no_test_review`. Letting a test reply count toward full depth failed `test_a_light_runs_old_test_replies_never_deepen_it` (`'full' != 'light'`).
- **R10:** dropped `test` from a host's list, and `test_a_host_s_light_list_keeps_its_test_reviewer` failed (`['code'] == ['code', 'test']`).
- **R12:**
  - Removing the empty-diff check failed `test_a_ui_change_shoots_its_base_once`.
  - Removing the shot-once check failed the new "never again" case.
  - Undoing the `.gitignore` fix failed "the set is ignored, out of the diff".
- **R13:** made any shots match, and `test_a_ui_review_whose_shots_match_the_base_is_left_out` failed. Removing the task check failed `test_a_landing_round_s_ui_review_is_never_left_out`.
- **R14:**
  - Reading unvouched records failed `test_a_forged_left_out_record_reads_as_none`.
  - Removing the left-out subtraction from round completeness failed the R13 test.
  - Removing it from `missing` while a round is under way failed the R13 test's new "a round under way expects neither" step.
  - Dropping the landing `Review:` text failed `test_the_shown_text_names_the_ui_reviewers_left_out`.
  - Dropping the board label failed `test_the_review_step_names_the_ui_reviewers_left_out`.
- **R15:** widened ship's shots glob, and `test_a_base_set_is_never_read_as_the_change_s_shots` failed.
- **R16:** removed the clause, and `test_the_build_question_says_when_the_ui_reviewers_are_left_out` failed.
- **R17:** proved by the `checks.md` section "The docs name the trimmed panels", which passes.

Each break was undone with Edit and its test rerun green.

## plan.md and notes.md
`plan.md` is the blank scaffold `new` left; a factory build doesn't owe one, so I left it alone. `notes.md` has three open items:
- the board's closed landing card stops showing what was left out once `land --close` writes its own step;
- making the train fixtures light by default;
- the build question still reads "less any of behaviour".

It also records the defect and the git-call saving above.

## Decisions
None raised. No `SKIP REVIEW` lines: the diff touches `landing.py`, `train.py` and the factory's review rules.

## Evidence
- `uv run --quiet --script …/factory.py check 651`, run last with no edit after: exit 0, 11,054 passed, 94 skipped. Ruff check and format were clean, and `claude plugin validate --strict` passed.
- The earlier `check 651` run failed 4 tests, all fixed above: the build-skip prompt copy, the static set's time limit (5.43 s against 5.0 s under load, passed on rerun), the train-state reader list, and the killed-round train test.
- Named runs before the gate:
  - `tests/test_land.py`: 356 passed, then its 6 failures fixed and rerun green.
  - `tests/test_train.py`: the 36 tests R1/R8 broke, then 3, then 1, all fixed and rerun green.
  - 28 factory test files (board, autopilot, UI, depth, patch rounds, loop, docs, skills, modules and others): 3,939 passed, 5 failed, the 5 fixed and rerun green (85 passed).
- `SDLC_BASE=$(git merge-base HEAD main) sh -c '<checks.md block>'`: PASS.
- Docs search: `git grep -n -i "reviewed by what it changes|reviewed at full depth|full-depth reviewers read its diff|adds the test reviewer|test reviewer at Tier 2|add the test reviewer too"`. The only hits left are unrelated lines about sensitive paths in `docs/RETRO-SCORECARD.md`, `landing.py` and `closing.py`.
- A `git grep` for "behaviour review" and "after every rebase" across the README, REFERENCE.md and the skills found the README's defaults bullets, already in line.

# Fix: the acceptance check now passes the read-only list (651)

I rewrote the "The docs name the trimmed panels" check in `checks.md` so the factory can run it before the landing. It proves the same R17 outcome as before.

The read-only list allows only `grep`, `cat`, `head`, `tail`, `wc`, `test`, `true`, `false` and read-only `git`. It refuses `$`, `\`, `()`, `{}` and redirects even inside double quotes, and it reads comments as text. So the old loop over `tr` with variables couldn't pass.

The new block is five plain `grep` lines:
- **Old wording is gone:** each line greps `README.md` and `tuning.py` for one of the four old phrases and ends `&& false`. Under `set -e`, a failing last command of an `&&` list fails the check, so a phrase coming back fails it, and an absent phrase passes.
- **New wording is present:** the last line checks that the README holds "screenshots match the base's".
- **Rewraps:** `grep -z` reads each file as one record, and `[[:space:]]+` between words matches across a line break and its indent, so rewrapping the prose can't hide a phrase.

The explanation moved into the section's prose, because a comment inside the block containing `[` was itself refused.

## Checks run
- `landing.read_only_command()` on the new block found nothing to refuse.
- `sh -e` on the block exited 0.
- I put "a Tier 2's add the" and "test reviewer too" back into the README, split across two lines: `sh -e` exited 1, so the check catches it even rewrapped. I then removed the phrase with Edit; the README diff is the same size as before (41 insertions, 21 deletions) and the check passes again.
- `uv run --quiet --script scripts/sdlc.py accept 651` shows `"problems": []`.

I didn't rerun the full suite. Only `checks.md` changed, and the README is back as it was, so no test reads anything new. These edits do mean the earlier green `check` no longer counts as the round's gate, so the factory will run the gate itself.

## Evidence
- `uv run --group dev python /tmp/651-ro.py` (runs `read_only_command` on the block): `REFUSAL: None`
- `sh -e /tmp/651-check-block.sh`: `CHECK PASS`; with the gone phrase back, exit 1; restored, exit 0.
- `sdlc.py accept 651`: `"problems": []`, `"warnings": []`.
