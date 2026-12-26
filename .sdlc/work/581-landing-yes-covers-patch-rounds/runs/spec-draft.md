---
id: 581
slug: landing-yes-covers-patch-rounds
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 581 — The landing's yes covers its patch rounds · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. In a train begun `--by person` or `--by auto`, the bisection can lay a red tip on a change (today `_named_gate()`'s `eject` with `cause` `gate`). The reading now names `patch` for that change instead. The change stays live and keeps its place, nothing is put back, and `state["ejections"]` gains no row. `test_a_red_laid_on_a_change_patches_it_in_place` (`tests/test_train.py`) fails if the reading names `eject`, or if the change's branch moves before the round opens.

R2. A change's landing round can stop for one reason alone: its arbiter kept changes (`land_verdict()`'s `verified["kept"]` branch). The reading then names `patch` for that change, with the kept lines as the round's direction. Every other landing-round stop still ejects with `cause` `review`, as today: failed or timed-out acceptance checks on the stacked commit, a reply still unread after its mend and reask, an unvouched record, an agent's edit of `spec.md` or `decisions.md`. `test_kept_lines_alone_patch_and_other_stops_eject` fails on either side.

R3. A train begun `--by autopilot` reads both cases as today: the loop ejects a gate fault itself, and kept lines stop it at `eject` `cause` `review`. `train --patch` refuses under autopilot with `NO_PATCH_AUTOPILOT` and writes nothing. `test_autopilot_s_train_never_opens_a_round` fails if any round's ask record appears.

R4. The loop's `patch` step runs `train --patch <NNN>`, which opens the round. It writes `build/patch-<k>.ask.md`, vouched before it is written, and only while the train's reading names `patch` for that change. Besides today's `BASE-TREE:` (the change's stacked commit as it stands) and `UNTRACKED:` lines, the ask holds:
- `OPENED-BY: train <began>`
- `CAUSE: gate` or `CAUSE: review`
- the direction: `KEPT: <round>: <role>: <change>` lines, or `GATE: <gate file> attempt <n>` for the red it was laid
- the terms reading of R13, as `TERMS:` lines

Any other call is refused and writes nothing. `patch`, the person's command, still refuses a change a train holds. `test_train_patch_opens_only_what_the_reading_names` fails if an ask is written without the reading naming it, or lacks any of these lines.

R5. A round whose ask has `OPENED-BY: train <began>` is the train's. `run_records.patch_opener()` reads it as `{"by": "train", "train": <began>}`, and reads a round without the line as `{"by": "person"}`. `retro.py`'s `EJECT_CAUSES` gains `patch`. `test_a_train_round_reads_as_the_train_s` (`tests/test_patch_round.py`) and the ejection count in `tests/test_retro.py` fail without them.

R6. A train round's gate and its review start together. After the builder's report, its step is `patch-check`, which runs `gate <NNN> --patch` and each due reviewer's `agent <NNN> --task patch-review --role <role>` in one group of `_run_plan()`. The landing waits on the longer of the two, not their sum. A reply counts only for the build it read: the round's build id (`patch_build_id()`) is recorded as its session starts. A gate fix (`patch-fix`, at most `PATCH_FIXES`) that changes the build runs that review again, beside the next gate attempt. `test_a_train_round_gates_and_reviews_in_one_group` fails if the two are in separate groups. `test_a_fix_after_a_review_reviews_again` fails if a reply on an older build is counted.

R7. A train round's reviewers come from `train_round_reviewers()` in `patch_round.py`, a pure function of the round's cause, its kept lines, its paths and `patch_review_due()`'s answer. It always includes the roles whose kept lines the round builds, and `test` for `CAUSE: gate`. By the paths it adds:
- `docs`, where `docs_review()` holds for the round's paths with no rounds behind it
- `test`, where a path reads as a test (`TEST_PATH_RE`: a `test`, `tests`, `spec` or `__tests__` directory, or a file named `test_*`, `*_test.*`, `*.test.*` or `*.spec.*`)
- `code`, where a path is neither a test nor a reviewed doc
- every reviewer at the run's full depth, where `patch_review_due()` says due (a `[review] sensitive` path, or past `[patch] review_lines`)

Each role is one of `run_records.REVIEWERS`. A table-driven `test_train_round_reviewers_by_kind` fails on any row.

R8. If a train round's review asks for changes, its arbiter weighs them: `agent <NNN> --task patch-arbitrate` writes `reviews/patch-<k>/verified.md`, which `read_verified()` reads. With none kept and the gate green, the round ends `done`. With lines kept and the gate green, the round still ends `done`, and its done record carries each kept line as `KEPT: patch-<k>: <role>: <change>`, the next round's direction. A person's round keeps today's no-arbiter stop. `test_a_train_round_s_asks_are_arbitrated` and the unchanged `tests/test_patch_round.py` cases fail otherwise.

R9. A done train round goes into the change's landing commit through `landing._amend_patch()`, by the step `patch-end` (`patch-verdicts <NNN> --record`, then `land <NNN> --patched`), before anything else in the train moves. The changes above it then restack on it, and the tip is gated again with the whole check. The change's landing round counts its kept lines answered once a done train round's ask names them and the newest done train round holds no `KEPT:` line. `test_a_done_round_is_amended_then_the_stack_moves` fails if:
- the reading names any step of another change while a round runs, or is done but not amended
- the next change isn't restacked
- the old red verdict still reads for the new stacked commit

R10. A round opened for a red (`CAUSE: gate`) can end `done` with no path changed outside the change folders. The reading then gates that change's prefix once more on the same commit before naming another round. A pass there settles the prefix, and a red names the next round, which counts. `test_an_empty_gate_round_gates_again` fails if the prefix isn't gated again or if a second empty round is allowed.

R11. A change has at most `TRAIN_PATCHES = 3` train rounds per train. They are counted by `OPENED-BY:`'s `began`, across the train's moves of the base branch. Gate fixes inside a round (`PATCH_FIXES`) don't count. When a fourth would open, the reading names `eject` with `cause` `patch`, its reason naming the change and its three rounds. `patch` isn't in `RUN_EJECTS`, so the loop halts for the person, with `_run_plan()`'s existing ways on: leave it out and go on, or `train --stop`. `test_a_fourth_round_stops_the_train` fails if a fourth round's ask appears or the loop goes on.

R12. A loop the records show halts the train the same way (`eject`, `cause` `patch`) before another round opens, its reason naming which loop:
- (a) The same failure again. A red laid on the change after a `CAUSE: gate` round whose report has a `- FIXED: <failure>` line, whose text appears in the new red attempt's output tail. The text is compared with backticks and outer space stripped, and is at least 4 characters long.
- (b) A finding kept again. A landing round's arbiter, or a train round's, keeps a line equal to one kept earlier in this train for the change. Lines are compared after collapsing whitespace and case.
- (c) A patch undone. A round removes a line an earlier train round of the same change added, or adds back one it removed, in the same file. Lines with no letter or digit don't count.

`test_each_loop_stops_the_train` fails on each of the three. `test_fixed_lines_read_in_several_shapes` fails if a `- FIXED:` line in backticks, indented, or holding a `;` isn't read.

R13. As a train round opens, its ask records the terms the landing showed, as `TERMS:` lines read from `sdlc.py preflight` on the change's worktree as stacked: the sensitive and irreversible paths, the close keys the change's own config sets (`close_keys_set()`), and the skills' cases in scope. Before the round can end `done`, `patch_verdicts()` reads them again. The round ends `stop`, unamended, with `WHY: terms: <what changed>` worded as `land_signals()` words that signal, when any of these holds:
- a path, key or case is present now that wasn't then
- `decisions.md` gained an open or assumed line
- the round's report holds a `- DECISION:` line (`RAISED_RE`)

The reading then names `eject` with `cause` `patch` (R11's halt). Nothing else asks again, and `[land] probe` isn't run again. `test_a_patch_that_changes_the_terms_stops` fails for each of the five.

R14. A train whose loop stopped, was cancelled, or was killed mid-round resumes from the round's records. The next reading names the round's next step, opens no second round, and counts no round twice. `test_a_killed_round_resumes_from_its_records` (`tests/test_train.py`, killing the loop's process group after `patch-build`) fails otherwise.

R15. Putting a change back (`train --eject` or `--stop`) keeps every train round's code.
- A running round is recorded stopped first. Its uncommitted edits are never discarded: `git reset --keep` refuses rather than lose them.
- With done rounds amended in, the branch goes back to its pre-train commit, and the rounds' diff (from the first train round's `BASE-TREE` to the stacked tip, outside the change folders) is applied with `git apply --3way --index` and amended into the landing commit. Their `Patched (patch-<k>):` paragraphs are kept.
- Where the diff won't apply, the branch stays at its stacked commit, nothing reset. `--eject` refuses naming the rounds; `--stop` reports it as a problem.

`test_a_put_back_keeps_the_train_s_patches` and `test_a_put_back_that_cannot_carry_them_refuses` fail otherwise.

R16. The landing question says what its yes covers. `land_question()`'s gate clause reads: `a red tip bisected and the change at fault patched in place by the builder; a change whose landing review keeps changes patched in place too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by what it changes; the train stopping for you on a fourth round, a loop, or a patch that changes these terms`. The clause replaces "the change at fault left out with why and the rest landed". `land_short()` adds `A red or a kept change is patched in place, up to 3 rounds a change.`, and the land skill's literal `details` text in `SKILL.md` matches. `tests/test_land.py`'s question assertions and `tests/test_short_questions.py` fail without them.

R17. `TRAIN_STEPS` gains the round's steps (`patch`, `patch-build`, `patch-check`, `patch-fix`, `patch-arbitrate`, `patch-mend`, `patch-end`), and `RUN_STEPS` pins the commands for each. `PATCH_STEPS` gains `check` and `arbitrate`. `PATCH_LIFECYCLE` gains `(None, "running", "train --patch")` and `("done", "running", "train --patch")`. `run_records.LAND_STEPS` gains `patch`, so the board and `status` place a change whose round runs. `tests/test_patch_lifecycle.py`, `tests/test_train_lifecycle.py` and `test_every_train_step_has_its_commands` fail on a step or move the tables don't declare.

R18. The land skill's Step 1, Step 3 and Step 4, `resume.md` (the `patch` cause's two ways on), the build skill's `patch-round.md`, the factory README, `docs/REFERENCE.md`, `docs/PROCESS.md` and `AGENTS.md` stop saying the landing never edits code where a train has a person's or an auto yes. Each says the train patches in place, with the cap and the three halts. The prompts gain their train parts: `patch.md`'s `train`, `gate` and `decide`, `patch-review.md`'s `train`, and `land-arbitrate.md`'s `patch`. `checks.md`'s section *The landing's docs say the train patches* greps each file for the new wording and for the old sentence's absence. `tests/test_feature_map.py` fails if `docs/PROCESS.md`'s tables disagree with the code.

Nits taken in: none

## Design

**Where the round runs: in the train, in place.** The change keeps its place and its worktree. Its branch stays at its stacked landing commit, so the builder fixes the code as it will land, on top of the changes before it. While a train round on a live change is running, or done and not yet amended, the train's reading names that round's next step first, right after step 0's pull-request waits. Nothing else in the train moves: no stack, no gate, no landing round. Running one round at a time keeps the reading simple, and no gate is spent on a commit about to change. The changes before it lose nothing, since the tip gate that follows still covers them. The steps come from `patch_verdicts()` reading the round's own records (R14). A train round is one whose ask has `OPENED-BY: train`, and the function's train branch differs from the person's in three ways: the `check` step (gate and review together), the arbiter, and the terms and loop checks at `done`.

**Opening (R4).** `train.py`'s reading derives what the round needs (the cause, the direction, the count) and names `patch`. `train --patch <NNN>` calls a new entry in `patch_round.py`, `open_train_round()`, which writes the ask. `cmd_patch()` and `patch_offer()` are unchanged, and the person's patch round works as today. A train round's direction is the kept lines (`CAUSE: review`) or the red gate record (`CAUSE: gate`), which the new `patch.md` part `gate` sends the builder: "read `<file>`, fix what it shows, and name each failure you fixed on a `- FIXED:` line". The part `train` replaces `main`'s "the person opened" with the landing's yes. The part `decide` tells the builder that a fix needing a requirement changed, another impact, or a call only the person can make is written as `- DECISION: [blocking] …` and not built. That is a prescription, and needs a reason: the builder's report is the only place such a need surfaces, and the script reads it there (`RAISED_RE`). A raised decision is the only way "another impact" or "a requirement moved" can arise inside a round. The approver's impact and `spec.md` are untouched, and an agent's edit of either is already a stop (`edit_problems()`).

**Review by kind, beside the gate (R6–R8).** `train_round_reviewers()` picks the roles. The loop's `patch-check` step starts the gate and the reviewers in one `_run_group()`, each holding its `[machine] slots` weight as today. `patch_verdicts()` reads a reply against the build id recorded as its session started (`reviews/patch-<k>/<role>.build`, vouched by `agent` as it starts). If the gate goes red, `patch-fix` sends the builder its record. A fix that changes the build re-runs the reviews whose build is gone, beside the next gate attempt. If a review asks for changes, `patch-arbitrate` (the landing arbiter's prompt, with a `patch` part) writes `verified.md`. The kept lines go in the done record. The round's code is still amended in, since it is gated, and the change can't close while its newest train round holds a `KEPT:` line: the next round builds them, within the cap. `patch_kept()` also reads a done round's `KEPT:` lines until a later done round's ask names that round. So if the change is put back with kept lines unbuilt, the person's next round, and the next landing's `unbuilt` signal, offer them.

**Terms (R13).** The before-reading is taken as the round opens, on the same stack the after-reading sees, from `sdlc.py preflight`. That is a read-only reading whose only host command is the base branch's offline cases `scope`. Comparing two readings of the same stack means the changes below don't count as the patch's own. The comparison is by sets (paths, keys, cases, decision ids), never by the signals' rendered text, which `land_signals()` cuts at five paths. `[land] probe` isn't run again after a round: it is a host command that `land-check` runs before the yes, and no train step runs one.

**Loops and the cap (R10–R12).** The train reading checks the cap and loops (a) and (b) before naming `patch`. `patch_verdicts()` checks (b) for a train round's own arbiter, and (c) at `done`, from each round's diff (its `BASE-TREE` to a `DONE-TREE:` line its done record now carries). A stopped train round, whatever its `WHY:`, makes the reading name `eject` with `cause` `patch`. Because `patch` isn't in `RUN_EJECTS`, the loop halts there for the person and `_run_plan()` words the two ways on: rerun to leave it out and go on, or `train --stop`. Under `--by autopilot` nothing here runs (R3). A train of autopilot's still ejects a gate fault itself, and stops on a kept line.

**A flaky red (R10).** Here the round runs first, rather than the gate running twice. A builder that finds nothing to fix changes nothing. The train then sets `regate` on the change, and `_named_gate()` names `gate` for that prefix once more, ignoring its red verdict that one time. The newest verdict for the prefix then decides, as today.

**Amending and the stack (R9).** `land <NNN> --patched` is a new mode of `landing.py`'s `land`, the factory's one place that commits. It calls `_amend_patch()` for the train's done rounds. `_train_reading()`'s step 2 already re-reads a changed stacked commit ("a fix amended in: what is above re-stacks on it"), so the changes above it restack. Their stacks open fresh landing rounds, as any move does. The tip's old red no longer matches a stacked commit and is passed over. `land_verdict()` reads a landing round's kept lines as answered once a done train round's ask names them and no `KEPT:` line is left (R9).

**Putting back (R15).** `_put_back()` today resets to the pre-train commit and checks out the folder from the stacked one. That folder carries the train rounds' `.amended` records, which would claim code the branch no longer holds. So after the reset, a change with done train rounds has their diff applied three-way and amended in, with `_amend_record()`'s `also` naming the paths. Where the diff won't apply, `git reset --keep` takes the branch back to the stacked commit it just left, and the put-back reports why. The person then has the same undo line as today, and loses nothing.

**The question (R16).** Only the clause and the short line change, so the WAIT, its answers and its preview stay as they are. An auto batch approves itself under the same terms, and patches in place. The terms check (R13) keeps such a batch from landing a patch that would have needed the person's eye.

**Boundaries.**
- Always: the builder edits and `landing.py` amends; every round is gated and reviewed by kind; the tip is gated again with the whole check; every halt names the change, its rounds and why.
- Halts for the person: a fourth round, a loop, a terms change, a stopped round.
- Never: under autopilot; on a cause other than the two R1 and R2 name, so failed acceptance checks on the stacked commit still eject; an edit to `spec.md`, `decisions.md` or the stage; a change to the order the yes approved; a new question or WAIT; a run of `[land] probe` inside the train.

## Contracts touched

- **A skill's WAIT, and what it approves (`.sdlc/SDLC.md`, always Tier 2).** The landing's yes now approves patch rounds in the train, which it didn't before. The land skill keeps its one WAIT, its four answers and its preview. The question's text says the new terms (R16), so the yes is given on them.
- **456's "the landing never edits code": this change rewrites that rule, as the person decided.** It becomes "the landing's scripts never edit code. Under a person's or an auto yes the train runs patch rounds, whose builder edits, gated, reviewed by kind, and halted on changed terms." Every doc that states the old rule says the new one (R18). 456's concern was code written after the approver decided, inside a step whose question was about landing. The question now names it, and a patch that changes the terms halts (R13).
- **The factory (AGENTS.md).** Each of these stays true:
  - `landing.py` is the one place the factory commits: the amend is `_amend_patch()`, reached by `land --patched`. `train.py` commits nothing.
  - Only the builder and the resolver edit. The arbiter and reviewers judge, with no Write.
  - No agent edits an approved spec: `edit_problems()` stops the round.
  - Every record is vouched before it is written.
  - `train --run` runs `RUN_STEPS` alone, which now pin the round's commands.
  - `factory.py agent` remains the one place `claude` runs, and `_run_check()` (`gate --patch`) the one place a host's command runs, besides preflight's offline scope, which a read-only reading already runs.
  - The heavy steps hold their slot weights.
- **`NO_PATCH_AUTOPILOT` and autopilot's list ("never … opens or steps a patch round").** Unchanged (R3).
- **The lifecycle tables.** `PATCH_LIFECYCLE` gains its `train --patch` moves, and `MEMBER_LIFECYCLE` and `TRAIN_LIFECYCLE` are unchanged: a patched change stays `live`. The guards are read from the tables, never listed again.
- **`Sdlc-Landed:` and the metrics trailers.** Unchanged: `by=person` or `by=auto` is still the yes's, and a train round's code reaches the commit as a person's round's does, with a `Patched (patch-<k>):` paragraph. Rounds are told apart in the folder (`OPENED-BY:`, R5), never in a trailer.
- **`[review] sensitive`.** `train.py` and `landing.py` are listed, so this change is reviewed at full depth. `scripts/closing.py` isn't edited.
- **Modules loaded by path (`tests/test_modules.py`).** Each new function lives in the file whose named entry calls it: `open_train_round()` and `train_round_reviewers()` in `patch_round.py`, the reading's cap and loop checks in `train.py`, and `land --patched` in `landing.py`. `patch_opener()` is in `run_records.py`, the one reader both scripts load.
- **Writes before a WAIT.** None added: every write here comes after the landing's yes.
- **The scripts run on Windows.** Each new `subprocess` call names `encoding="utf-8"`, every write passes `newline="\n"`, and paths compared with git's output are `as_posix()`.

## Alternatives rejected

- **Keep the ejection and ask the second question sooner (in the background).** The intent weighed this and set it aside: the yes already covers the batch, so the question would ask nothing the yes hasn't answered.
- **Put the change back, patch it, and take it into the train again.** The rest of the batch would land without waiting on the round. But the change would land out of the order the yes approved, `MEMBER_LIFECYCLE` would need an `ejected → live` move, and the put-back and re-stack would add a stack, a resolve and a gate to every round. Patching in place keeps the order and needs no new member state. Its cost is that the changes above wait for the round.
- **Gate the red prefix again before every gate round.** That adds a full gate to every real red. Here only a round whose builder finds nothing to fix pays for a second gate (R10).
- **Compare terms with `land-check --asking`'s record.** That record is written only for a question asked: never for an auto batch, and refused under autopilot. It holds rendered text whose wording moves with unrelated state, such as a nit count, five paths cut from a longer list, or the base's CI. Two `preflight` readings on the same stack compare like with like.
- **Run `[land] probe` again after each round.** It would catch a patch that changes what a host's probe says. But it would be a host command inside the train, which runs none outside a gate, and the terms check already covers the risk paths, close keys and cases a patch can move.
- **Reset the cap with each move of the base branch.** A move doesn't make the change's own code any likelier to be fixed. Counting per train keeps a loop bounded, and a new landing (a new train) starts a new count.
- **Allow 5 rounds rather than 3.** The person first weighed 3 or even 5. Three matches the build loop's own limit. Each landing round costs a round check and a re-gated tip, and a fourth fix at landing is usually a sign of a problem in the approach.
- **Find "the same test" from the gate's output.** The plugin knows nothing about a host's test runner, and the factory never parses a host's test names. `tests/failed_gate.py` is this repo's own. The builder names what it fixed, and the script only looks for that text in the next red (R12 (a)). A name it misses is caught by the cap.
- **Review every round at full depth, or open a full landing round after each.** The person relaxed this. Most fixes are small, and full depth would put every reviewer on a 10-line test fix. Depth still applies where the patch reaches a sensitive path or passes `review_lines`.
- **No arbiter on a train round's review, as on a person's.** In a person's round the person weighs a review's asks. In the train no one would, and an unweighed ask would drive code unattended.
- **Patch rounds only behind a person's yes, not an auto batch's.** An auto batch would then eject as today. `land.auto` is the person's standing yes for a clear batch, and the terms check keeps a patch from landing what would have made the batch unclear.
- **Patch a change whose acceptance checks fail on the stacked commit.** The intent names only kept findings and a red the bisection lays, so such a change still ejects with `cause` `review`.
- **The subtraction: let the landing's own agent fix code, as before 456.** That is what 456 removed: a fix with no round gate, no review and no record of what it was asked. A patch round already has all three, so the train reuses it, keeping one way code is written after a decision.
- **A config key for the cap.** The intent fixes it at 3, and nothing asks for another value. A key can follow when a host needs one.
- **The loop leaving the change out itself on a cap, loop or terms change, and going on.** That would be quicker for the rest of the batch. But the intent says the train halts for the person, and leaving the change out is one of the two ways on the halt offers.

## Verification

- `./check.sh` passes: ruff, the format check, the whole pytest suite and `claude plugin validate --strict`, with no test skipped that ran before.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_train.py tests/test_patch_round.py tests/test_land.py tests/test_patch_lifecycle.py tests/test_train_lifecycle.py tests/test_modules.py tests/test_short_questions.py tests/test_retro.py tests/test_feature_map.py` passes, and each test R1–R18 names runs in it.
- `uv run --quiet --script plugins/factory/scripts/factory.py accept NNN`, from the change's worktree, runs `checks.md`. Its section exits 0.
- `uv run --quiet --script scripts/sdlc.py drift` reports nothing: no `defaults/` or `guide/` file is edited.
- The person's checks, none of them a requirement's:
  - The skills' cases for the land and build skills (`sdlc.py run-cases`), a paid run.
  - The remote gates (`./check.sh --remote`, `--round --remote`), which spend the mirror's minutes.
  - A real landing under `/sdlc-factory:land` where the tip goes red or a landing review keeps a change. Healthy looks like this:
    - the loop prints `train: patch NNN-slug`, then the round's build, check (gate and reviewers started together), and its end;
    - the change lands with a `Patched (patch-<k>):` paragraph and no second question;
    - `runs/land-step.md` and the board show `patch` while the round runs.

