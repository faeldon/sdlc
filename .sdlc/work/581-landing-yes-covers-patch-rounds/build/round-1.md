I've rerun every command the report cites, each on its own with no pipe, and the full gate passed in the foreground last (remote run 51890455288, exit 0). Nothing was edited after it. The work is unchanged since the last reply and still uncommitted. Under a person's or an auto yes, the landing train now patches a change in place instead of ejecting it. Autopilot's train still ejects.

## What was built, in six slices

1. **The ask record and its readers (R4, R5).** A round's ask record says the train opened it, why (a red gate or kept review lines), which gate attempt was red, and the terms the landing showed. `run_records.patch_opener()` tells a train's round from a person's. The retrospective counts a new ejection cause, `patch`, and the board shows a `patch` step, labelled "patching".
2. **Opening a round from the train (R1–R4, R11, R12, R13).** Under a person's or an auto yes, a red the bisection lays on a change, or a landing round stopped only by changes its arbiter kept, now opens a patch round in place (`train --patch <NNN>`). Every other stop still ejects. Autopilot's train never patches. The train stops for the person, as an ejection with cause `patch`, on:
   - a fourth round on the same change (the cap is 3);
   - a red that shows again a failure an earlier round said it fixed;
   - a review finding kept again;
   - a round that undoes another;
   - a round whose build changes the terms the landing showed.
3. **The round's steps under the train (R6, R7, R8, R17).** One step starts the round's gate and its reviewers together. Reviewers are chosen by what the round changed, and a reply counts only for the build it read, so a fix after a review gets reviewed again. There is a new arbiter task, `patch-arbitrate`. A done train round's kept lines are offered to the person's next patch round. Every new step is in the train's step tables and the lifecycle table.
4. **Ending a round (R9, R10, R14).** `land <NNN> --patched` amends a done round into the change's landing commit before anything else moves. The changes above it re-stack and the tip is gated again. A round that ends having changed nothing gates again, and a second such round in a row stops the train. A killed loop resumes from the round's records.
5. **Putting a change back (R15).** A put-back keeps the code of every round the train patched: each round's own diff is checked on a scratch index before anything moves, then carried. It refuses if the diffs won't apply to the change's pre-train commit, or if a round is done but not yet amended.
6. **The question and the docs (R16, R18).** The landing's question, in its long and short forms, says a red or a kept change is patched in place, up to 3 rounds a change. The docs R18 names now say the same. Earlier tests that expected an ejection under a person's or an auto yes run with patching switched off, so they keep testing what they were written for.

## Requirement by requirement: what I broke, and which test went red
- **R1**: made a red gate never open a patch round → `test_a_red_laid_on_a_change_patches_it_in_place` failed: `('eject', '002-bb', 'gate') == ('patch', …)`.
- **R2**: did the same for kept-lines-alone → `test_kept_lines_alone_patch_and_other_stops_eject` failed: `('eject', …, 'review')`.
- **R3**: let autopilot's train patch → `test_autopilot_s_train_never_opens_a_round` failed: `('patch', 'gate') == ('eject', 'gate')`.
- **R4**: gave `train --patch` a round to open when the reading named none → `test_train_patch_opens_only_what_the_reading_names` failed: `assert (0 == 1)` (it wrote an ask).
- **R5**: made `patch_opener` always say person → `test_a_train_round_reads_as_the_train_s` failed: `{'by': 'person'} == {'by': 'train', …}`.
- **R6**: split the round's gate and reviewers into two groups → `test_a_train_round_gates_and_reviews_in_one_group` failed. Then I counted every reply as current → `test_a_fix_after_a_review_reviews_again` failed: `[] == ['code', 'test', 'docs']`.
- **R7**: dropped `test` for a red's round → `test_train_round_reviewers_by_kind[gate-…]` failed: `[] == ['test']`.
- **R8, R12(a), R13**: three breaks at once → 8 tests in `test_patch_round.py` failed; restored, 40 passed.
- **R9**: made the done-but-unamended check return nothing → failed with `'patch'` against `'patch-end'`. Then I skipped the amend in `land --patched` → the driver didn't finish.
- **R10**: switched off the regate → the first gate ran on the wrong change. Switched off the halt on a second empty round → three ends instead of a halt.
- **R11**: raised the cap by one → a fourth round opened.
- **R12**: broke each loop check in turn → (a) and (c) each stopped on the cap's reason instead. In (b), the round-level break showed the train-level reason, and the train-level break let the train finish.
- **R14**: read a running round as none → the reading said `patch`.
- **R15**: three breaks → skipping the carry left no `Patched` line; skipping the stop left the round running; skipping the dry run changed the refusal text.
- **R16**: removed the short line → `test_a_landings_short_form_says_it_patches_in_place` failed. Emptied the question clause → 2 `test_land.py` question tests failed.
- **R17**: removed the `patch-fix` loop step → `test_every_train_step_has_its_commands` failed. Removed the lifecycle move → "train --patch moves None to running, which the table doesn't declare".
- **R18**: proved by `checks.md` (*The landing's docs say the train patches*). Run against the base docs, every file fails it; against this tree, `sdlc.py accept 581` passes.

Every break was put back with an edit, and each test passed again afterwards.

## Fixes found late in the round
- **`test_prompts.py`.** An earlier full gate was red there: its stand-ins for the ask record and the reading lacked the new fields. I added the fields and recorded three new prompt copies (`patch-train`, `patch-review-train`, `patch-arbitrate`), so every new prompt part is rendered. The person's existing patch-round prompts are unchanged byte for byte.
- **Land skill size.** It came out at 34,507 bytes against its 33,000 budget, and is now 32,992. Step 3's records-ledger bullet moved to `resume.md`'s *Where the loop stops*, and the `patch` bullet is shorter. I didn't raise the budget.
- **AGENTS.md.** Its factory block reached 33 lines, past the 30 the map allows. The new sentence now fits by shortening the hook sentence there to its pointer (`instruct --hook`); REFERENCE.md states the hook in full.
- **Cause lists.** REFERENCE.md's retrospective section and `_record_ejection`'s docstring now list the `patch` cause.
- **README test.** `test_land_sends_a_kept_change_back_to_the_patch_round` now expects "The landing's scripts never edit code".

## Tests run by name
- `test_prompts.py`: 109 passed
- `test_feature_map.py` with `test_factory_docs.py`: 58 passed
- The R1, R5, R6 and R7 tests: 13 passed
- The R2, R3, R4 and R6 tests: 4 passed

I've dropped the earlier whole-file runs of `test_train.py` and of `test_skills.py`, `test_board.py` and `test_retro.py` from the evidence, since I ran them behind a pipe. The full gate covers them.

## `plan.md` and `notes.md`
- **`plan.md`** gains an *As built* section. It records:
  - the helper names, and the patterns that moved into `factory.py`;
  - `open_train_round`'s refusals, and done train rounds' kept lines offered to the person;
  - the stacked commit reset once per round;
  - the put-back carrying each round's own diff;
  - the second-empty-round halt;
  - the ungated question's clause;
  - the test fixture for the old ejection tests;
  - the prompt copies;
  - the land skill's trim.
- **`notes.md`** holds two unticked items:
  - A train round whose arbiter reply can't be read stops the train instead of being mended once.
  - The land skill is 8 bytes under its budget, so the next addition to Step 3 needs another side file.

## Decisions
- DECISION: [default] Put-back carries each done train round's own diff, not the stacked tip against the first round's base. Going ahead unless told otherwise.
  - OPTION: each round's own diff — a change below's patch or a base move never rides along; one more git step per round
  - OPTION: stacked tip against the first round's base — one diff; takes in what the changes below did
  - WHY: R15 keeps the change's own patches, and the tip holds other changes' work
- DECISION: [default] R10: a second empty gate round in a row stops the train (`eject`, `cause` `patch`). Going ahead unless told otherwise.
  - OPTION: halt on the second — a flaky red can't spend rounds forever; one regate is still tried
  - OPTION: regate each time up to the cap — more chances; spends gates on a change that isn't at fault
  - WHY: R10 asks for one regate, and an unbounded loop of empty rounds is a loop
- DECISION: [default] R16: the ungated question also says a kept change is patched in place (`PATCHED_KEPT_SAID`). Going ahead unless told otherwise.
  - OPTION: say it — the yes covers kept-line rounds, which run with no gate too
  - OPTION: gated question only — shorter; the ungated yes would cover a patch it never named
  - WHY: R2's kept-lines rounds open whether or not the base branch has a check
- DECISION: [default] A put-back while a train round is done but not yet amended refuses rather than amending from `train.py`. Going ahead unless told otherwise.
  - OPTION: refuse — `train.py` commits nothing (the module rule); the loop's `patch-end` amends it first
  - OPTION: amend from `train.py` — one step fewer; breaks the rule that only `landing.py` commits
  - WHY: AGENTS.md and `tests/test_modules.py` keep every commit in `landing.py`
- DECISION: [default] The existing ejection tests run with patching switched off (`TRAIN_PATCHERS = ()`), and 456's put-back test runs in an autopilot train. Going ahead unless told otherwise.
  - OPTION: switch patching off in them — each keeps testing the ejection it was written for
  - OPTION: rewrite each to expect a patch — duplicates the R1/R2 tests; the ejection path loses its tests
  - WHY: ejection still runs in autopilot's train and on every other stop

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_prompts.py
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py
$ uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_red_laid_on_a_change_patches_it_in_place" "tests/test_train.py::test_a_train_round_gates_and_reviews_in_one_group" "tests/test_patch_round.py::test_a_train_round_reads_as_the_train_s" "tests/test_patch_round.py::test_train_round_reviewers_by_kind"
$ uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject tests/test_train.py::test_autopilot_s_train_never_opens_a_round tests/test_train.py::test_train_patch_opens_only_what_the_reading_names tests/test_train.py::test_a_fix_after_a_review_reviews_again
$ git grep -n "land --patched" -- README.md docs plugins/factory/README.md AGENTS.md plugins/factory/skills
$ git grep -n "patch-arbitrate" -- docs plugins/factory/README.md plugins/factory/skills
$ git grep -n "train --patch" -- docs plugins/factory/README.md plugins/factory/skills
$ git grep -n -E "patching|land_step|LAND_STEPS" -- docs plugins/factory/README.md
$ git grep -n -E "TASKS|patch-mend" -- plugins/factory/README.md
$ git grep -n -E "refusal\`?,? \`?stop\`?,? (or )?\`?patch" -- docs plugins/factory/README.md plugins/factory/scripts/train.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 581
```

The last command is the green gate (remote run 51890455288, exit 0).
