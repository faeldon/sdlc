---
id: 632
slug: landing-runs-once-on-the-yes
kind: spec
created: 2026-12-27
updated: 2026-12-27
---

# 632 — The landing's one yes runs its cases and checks once, on the tree that lands · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. No case runs before the question.** `plugins/factory/skills/land/cases.md` has no
   section that runs before Step 2. `SKILL.md` Step 1 says to read it before Step 3, not "before
   the question". In the skill as a run reads it (`_land_as_run()` in `tests/test_skills.py`,
   rewritten for the new split), Steps 0–2 hold no `factory.py cases`. A test,
   `test_the_land_skill_runs_cases_after_the_yes`, fails if they do. It replaces
   `test_the_land_skill_runs_cases_before_its_question` (156 R16).
2. **R2. Step 3's order is cases, then `train --begin`, then `accept`, then `train --run`.** In
   the skill as run, Step 3 holds `factory.py cases <NNN>` before `train --begin`, `train --begin`
   before `factory.py accept <NNN>`, and that before `train --run`. The existing Step 3 test in
   `tests/test_skills.py` asserts that order. It no longer asserts `accept` before `--begin`, and it
   fails if `accept` comes before `--begin` again. Step 3 runs `accept` only for the changes named
   in `--begin`'s `accept` list (R3). It runs `cases` only for a change whose cases are due and not
   yet `noted`.
3. **R3. `train --begin` names the checks still to run, read after the bring-up.** Its output
   carries `accept`, a list of live changes. A change is on it when it has acceptance checks, has
   no landing commit yet, and has no `PASS` from `_accept_state()` for its tree as it stands once
   `_bring_up_behind()` has run. Tests in `tests/test_train.py`:
   - A far-behind change whose checks passed before `--begin` is listed once it is `brought_up`.
   - A change not behind whose precheck passed is not listed.
   - A change with no passing attempt is listed.
   - A change in `to_resolve` keeps its earlier `PASS` and is not listed.
   - A change in `left_out` is not listed.
4. **R4. The loop never stops at `commit` for an `accept` the yes covered.** A test in
   `tests/test_train.py` takes a far-behind change with acceptance checks, runs `--begin`, then
   `factory.py accept` for each change `accept` names. The train's reading must then name
   `commit` for it with an empty `before`. The test fails if the reading names
   `before: ["accept"]`, which is the bug in 2026-12-27-21.
5. **R5. One rule says whether a change's checks are due before its commit.** A function in
   `landing.py` holds the rule. Both `_land_readiness()` (for its `before`) and `train --begin`
   (for `accept`) read it, and neither has its own copy. A test replaces the function with a stub
   and fails unless both outputs follow it.
6. **R6. `--begin` leaves out a change whose cases' result the question never showed.** The check
   runs before `_bring_up_behind()`. A change is caught when its `Skill evals:` note gives a
   `failed`, `hit the environment`, `inconclusive` or `skipped` line under its cases
   (`_cases_shown()`'s lines, less a host's `scope unread`) that `LAND_SHOWN` doesn't hold among
   that change's recorded lines. A change with no record, or a record that can't be read, counts
   as unseen. Such a change:
   - is never moved;
   - is listed in `left_out` with the result and its way on, `/sdlc-factory:land <NNN>`, which
     shows the result and asks;
   - is recorded through `_record_left_out()` with cause `refusal`, its way on that command
     rather than the bring-up's.

   Tests in `tests/test_train.py`:
   - A failure noted after `land-check --asking` is left out, and its branch's HEAD is unchanged
     even though it is behind.
   - A failure noted before `--asking`, so recorded as shown, stays live.
   - A run with no failure stays live.
   - `cases <NNN> --skip "declined at landing"` after `--asking` is left out.
   - A missing `LAND_SHOWN` with a failure noted is left out.
   - A batch where every change is left out this way is refused, no train begins, and each change
     is named with its way on.
7. **R7. The same rule holds at the commit step if the skill gets the order wrong.**
   `_land_readiness()` returns a refusal, naming the unseen result and `/sdlc-factory:land <NNN>`,
   for a change at `stage: test` that fails R6's rule. The train's reading then ejects it with
   cause `refusal`, so a change whose cases ran after `--begin` still can't land a failure nobody
   saw. A test in `tests/test_train.py` runs the cases after `--begin` with a failure. It fails if
   the reading names `commit` for that change.
8. **R8. The question says the cases run after the yes.** The question changes only where some
   change in the batch has cases that are due and not `noted`. Tests in `tests/test_land.py`
   assert each of these, and that the question is word for word today's when every change's cases
   are `noted`:
   - **The full terms (`land_question()`)** carry one clause, a named constant. It says the cases
     run after the yes, at most the total cap, and that a change whose cases fail, hit the
     environment, are inconclusive or are skipped is left out of the train with the result shown,
     while the rest lands.
   - **The short form's paid-run `⚠` line** says the cases run after the yes, and that such a change
     is left out.
   - **Both totals** add up only the caps of cases still to run.
   - **The change's `Skills' cases (…)` line in `land_blocks()`** says `to run after your yes`.
9. **R9. A batch with cases due is never clear.** A test in `tests/test_land.py` asserts that a
   change whose cases are due and not `noted` has the `cases` signal and `clear` false. So
   `--by auto` and `--by autopilot` never land one, and autopilot's landing is unchanged.
10. **R10. `factory.py cases` is no longer a write before a WAIT.** AGENTS.md's *Writes before a
    WAIT* says ten, not eleven, and no longer lists the factory's `cases` (`cmd_cases()`).
    `cmd_cases()`'s docstring drops its named exception and says it runs after the landing's yes.
    Checked by `checks.md`'s section *Writes before a WAIT*.
11. **R11. The factory README and CONTRIBUTING say the new order.** The factory README's landing
    section says the cases run after the yes and a change whose cases don't pass is left out, the
    rest landing. It says a far-behind change's acceptance checks run after `train --begin` brings
    it up to date. `docs/CONTRIBUTING.md`'s line on cases at a landing says a result noted after the
    yes leaves the change out. Checked by `checks.md`'s section *Landing docs*.

## Design

**Step 3 after this change**, for a batch approved by the person:

1. **The cases.** For each change whose cases are due (`_cases_due()`) and not yet `noted`, the
   skill runs `factory.py cases <NNN>` with `run_in_background`, behind the harness's prompt. If
   the person declines that prompt, the skill runs `cases <NNN> --skip "declined at landing"`, as
   today. Nothing about `cmd_cases()` changes but its docstring. The run happens before `--begin`,
   on the tree as built, so `--begin` can leave a change out before it moves anything.
2. **`train --begin`.**
   - It builds the provisional state as today: `_member_entry()` still records `checks_sha` and
     `checks` before any branch moves.
   - It then reads `LAND_SHOWN` once (`landing.read_shown()`) and, for each picked change, checks
     its cases for an unseen result (R6). The comparison is new code: `unseen_cases(root, folder,
     record)` in `landing.py`. It builds the change's result lines from its note the way
     `_cases_part()` and `_cases_shown()` do, takes only the `failed`, `hit the environment`,
     `inconclusive` and `skipped` lines, and returns those not among `record["changes"][change]
     ["lines"]`. The record holds each change's block lines exactly as `land_blocks()` wrote them,
     so the lines match word for word.
   - A change with unseen lines goes into `left` before `_bring_up_behind()` runs. It is never in
     `due`, so its branch never moves and its state entry gets no `moved`. Its reason starts with
     its skills' cases and the result.
   - `_record_left_out()` takes the way on with each reason, so a change left out over its cases is
     told `/sdlc-factory:land <NNN>`, and one the bring-up refused keeps today's words.
   - The existing all-left-out branch refuses with the reasons, and each reason holds its way on.
   - After `_bring_up_behind()`, `--begin` lists in `accept` each live change for which
     `landing.accept_due(tree, folder)` is true (R5). This function is the condition
     `_land_readiness()` uses today: checks present, the change not yet committed (at
     `stage: test` or a failed commit), and `_accept_state()` not `PASS`.
3. **`factory.py accept <NNN>`** runs for each change in `accept`, with `run_in_background`,
   behind the harness's prompt. It now sees the brought-up tree. `accept_build()` reads `HEAD`, so
   its `PASS` covers what `_land_readiness()` will read at `commit`. Nothing stops `accept` from
   running while a train is begun but not running (`cmd_accept()` reads no train state).
4. **`train --run`** goes on as today. If an `accept` the skill ran failed, the reading still names
   `before: ["accept"]` and the loop stops at `commit`, as today.

**Why the reorder is safe.**
- `checks_sha` and `checks` hash `checks.md`, not the tree, and are written before the bring-up,
  so the stacked rerun and the approver's judgement of a changed `checks.md` read the same file the
  yes covered.
- Each bring-up writes its undo into the state before its branch moves (422), so `--eject` and
  `--stop` are unchanged.
- A change in `to_resolve` hasn't moved, so a `PASS` from before still stands and it isn't listed.

**`_land_readiness()`** reads `accept_due()` for `accept`. It also refuses an unseen cases result
for a change at `stage: test` (R7). It reads `LAND_SHOWN` from the main checkout's git common dir,
which `_slot_dir()` resolves from any worktree. The refusal comes before `before` is computed, so
the train's reading ejects it at the existing `ready_["refusal"]` branch. `cmd_land()` refuses the
same way.

**The question (R8).**
- `land_question()` and `land_short()` split the batch's cases into those still to run (due, not
  `noted`) and those already noted.
- The still-to-run changes get the new clause and the `⚠` line, and their caps make the totals.
- The noted ones keep today's `approved as shown` clause when they failed, were inconclusive or
  were skipped.
- `land_blocks()` adds `, to run after your yes` inside the cap's brackets for a change not yet
  `noted`. `SINGLE_LINE_RE` still matches the line, so `shown_changes()` reads it as one item.

**The skill.**
- `cases.md` keeps one section, `## Step 3`, holding the run, the `--skip` on a decline, and that a
  result the question didn't show leaves the change out at `--begin`.
- `SKILL.md` Step 1 points at it "before Step 3".
- Step 3's opening list becomes three ordered items: the cases (from `cases.md`), `train --begin`,
  then `factory.py accept <NNN>` for each change in its `accept`. The skill reads `--begin`'s
  `left_out` aloud as today.
- `_land_as_run()` splices `cases.md`'s one section in before the `train --begin` block.
- `allowed-tools` is unchanged: neither `cases` nor `accept` gets a rule.

**Edge cases.**
- **A change whose cases were noted at an earlier landing.** The question shows the result,
  `--asking` records it, and `--begin` finds every line seen, so the change lands. This is the
  Outcome's "approved as today".
- **`leave one out`, then asked again.** Each `--asking` rewrites the record for the batch it asks
  about, so the record is the last question's.
- **A host scope `unread`.** It is shown before the question and isn't a result line, so it never
  leaves a change out by itself.

## Contracts touched

- **The land skill's WAIT: what its yes approves, and when.** This is Tier 2 by the process doc,
  and this change is Tier 2. The yes already approved "its skills' cases run as shown". It now
  approves a run that happens after it, and the question says so (R8). There is still one WAIT
  heading, and the question is still worded by the script, never by hand. A failure the yes never
  saw is never approved by it (R6, R7).
- **Writes before a WAIT (AGENTS.md).** ⚠ **This edits the policy doc.** The list loses the
  factory's `cases`, eleven becoming ten, because nothing runs it before the landing's question
  any more. Every other exception and its rule stay as they are. It narrows an exception rather
  than adding one, but it is your policy text, so it is called out here and in R10.
- **Cases are a paid run, run only through `factory.py cases`, never in a rule.** Unchanged:
  `run-cases` is not in `ALLOW_RULES`, and no skill's `allowed-tools` grants `cases`
  (`test_autopilot_grants_no_other_skills_writes` and the narrow-`allowed-tools` tests still hold).
  The harness asks before each run, one prompt per run.
- **`accept` runs only through `factory.py accept`, behind the harness's prompt.** Unchanged. Only
  its position in Step 3 moves, and the loop's unattended stacked rerun is untouched.
- **The train's `checks_sha` is the file the yes covered.** Still recorded by `_member_entry()`
  before any branch moves.
- **`--eject`'s pre-train commit.** Unchanged. A change left out over its cases is never moved, so
  there is nothing to put back.
- **`LAND_SHOWN` is "a way to read the terms, never the terms"** (its comment in `landing.py`). The
  record is still written only by `land-check --asking`, which an agent's session and autopilot
  can't run. `--begin` and `_land_readiness()` use it only to narrow a landing: a missing,
  unreadable or shorter record leaves more out, never less. A hand-edited file in the git common
  dir could claim a failure was shown. That is a same-user process, the same trust as the train's
  own state, and is said as such in the docstring.
- **Autopilot's landing.** Unchanged (R9). It never lands a change with cases in scope, and
  `autopilot.py` is not edited.
- **Output checks, Windows rules.** No new subprocess, no new file written, and no `write_text`
  without `newline="\n"`.

## Alternatives rejected

- **Running the cases before the question with no prompt.** It spends money with no yes.
- **Approving failures unseen.** The yes would approve results nobody read, which is why the cases
  run first today.
- **Bringing a far-behind change up before the question.** That is a write before the WAIT, and the
  bring-up is part of what the yes approves.
- **Running the cases after the bring-up, on the tree that lands.** This is the intent's open
  question. It costs no more and matches the checks. But `--begin` could no longer leave a change
  out before it moves: a change with a failure would already be brought up, and the rule would live
  only at the commit step. Today's run is also on the tree as built, so this keeps what a run sees.
  R7 still covers the late order, so a skill that runs them late can't land an unseen failure.
- **The skill dropping a failing change from `--begin`'s list itself.** That is prose doing the
  script's job. The script can tell from `LAND_SHOWN` what the yes saw, and a skill that gets it
  wrong must still be unable to land the failure.
- **Skipping only the pre-begin `accept`.** It works today, but costs the loop a stop at `commit`
  for every far-behind change with checks.
- **Letting the loop run the pre-commit `accept` unattended, as it runs the stacked rerun.** This
  was the subtraction: drop the skill's `accept` step. It would remove the harness's prompt on a
  check's first run, which the intent keeps ("One harness prompt per run, as today"), and it would
  run a check that isn't on the read-only list with no prompt.
- **Folding `cases.md` into `SKILL.md`.** Its one section is read only when cases are in scope,
  which is what a side file is for. Keeping it changes the fewest tests that read the land skill's
  side files.
- **Running `accept` for every change with checks after `--begin`.** A change whose precheck passed
  on a tree that didn't move would pay a second time. `accept_due()` names only the stale ones.

## Verification

- `./check.sh` passes: ruff, format, the full pytest run, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_train.py tests/test_land.py tests/test_skills.py` passes,
  including the new tests named in R1–R9.
- `checks.md`'s sections *Writes before a WAIT* and *Landing docs* pass through `factory.py accept`.
- **The person's, a paid run.** Land a batch with skills' cases in scope with
  `/sdlc-factory:land`:
  - You are asked one question, which shows the cases as "to run after your yes" with their cap.
  - Nothing asks before it.
  - After the yes, the cases run behind one harness prompt, then the train begins.
  - A change whose case fails is in `--begin`'s `left_out`, its way on `/sdlc-factory:land <NNN>`,
    and the rest lands.
- **The person's.** Land a change `land-check` marks `behind`, with acceptance checks:
  - `--begin` names it in `brought_up` and in `accept`.
  - `factory.py accept` runs once.
  - `train --run` reaches `close` without stopping at `commit`.

