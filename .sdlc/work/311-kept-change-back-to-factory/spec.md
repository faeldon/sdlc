---
id: 311
slug: kept-change-back-to-factory
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 311 — A change the landing review kept goes back to the factory, not to ship by hand · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What this design takes as given, each checked in this checkout:

- The words that send a kept change to ship by hand are written in one place: `land_verdict()`'s `kept` branch in `plugins/factory/scripts/landing.py`. The intent's `landing.py:3220` is `_run_end()`, which only records the reason that branch wrote. The train's ejection (`_train_reading()`'s `ejecting(name, …, "review")`) and the board's `runs/land-step.md` stop both carry those words.
- After a review ejection, `_put_back()` resets the change to its pre-train commit, which is already the landing's commit (`stage: shipped`, `Sdlc-Landed:`). It amends `reviews/land-<n>/` back in, `verified.md` included, so the kept lines are still in the change's folder when the person reruns.
- A rerun can already make a fix. `land-check` lists the ejected change: `_land_readiness()` takes a shipped change whose `HEAD` carries `Sdlc-Landed:`. `train --begin --by person --fix <NNN>=R<n>` stores the fix. The stack opens a new landing round (`_fresh_round()`, or the rebase), and `land-fix --ask` takes that unanswered round (`untouched` in `cmd_land_fix()`). `land_verdict()` then reads `fixed` and asks every reviewer at the run's depth.
- Nothing today makes the rerun's question appear. `land_signals()` has no signal for a kept landing round, so a batch with no other signal is `clear`. The WAIT then approves itself with `--by auto`, and the person never gets to answer `yes, with a change`.
- Nothing today writes a fix into the commit message. `land_message()` is composed at `land`, before any fix, and `_amend_record()` amends with `--no-edit`.

Requirements:

R1. A new `kept_at_landing(folder)` in `landing.py` reads the newest landing round `land-<k>` that holds a reviewer's reply. When that round's `verified.md` keeps at least one change, it returns `{round: k, lines: ["<role>: <change>"…], offer, tried}`; otherwise None. Each change is the reviewer's text as `factory.read_verified()` resolves it. `offer` is the lines joined by `; ` on one line. `tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round` fails if any of these goes wrong:
- a round that only drops changes gives None;
- a round after the kept one that passed gives None;
- an empty newer round, opened by a stack but unanswered, is skipped;
- written as `- [x] R1 (person, fix): <offer>` in `decisions.md`, the offer doesn't read back through `read_fix_words()` exactly.

R2. `tried` is true only when the kept round `land-<k>` has its own ask (`factory.land_ask(folder, k)`) and an earlier landing round `land-<j>` (j < k) has a `- KEPT:` line in its `verified.md`. `tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried` fails if either of these is wrong:
- a kept round with no ask, or with an ask but no earlier kept round, reads as tried;
- a kept round with an ask after a kept round reads as untried.

R3. `land_signals()` gives each kept change that isn't tried a signal of a new kind, `kept`, added to `SIGNAL_KINDS`. It reads `the landing review kept <n> change(s) in land-<k>: answer yes, with a change to send them to its builder`. A batch holding such a change is never `clear`.
- A change whose kept round is tried is `excluded` instead: `the landing review kept <n> change(s) in land-<k> after a fix asked for those of land-<j>: ship it by hand`.
- `tests/test_autopilot.py::test_every_signal_has_a_kind` is extended to reach `kept`.
- `tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change` fails if land-check reads either case otherwise, or reads the batch as clear.

R4. Each `land-check` batch entry carries `kept`: `kept_at_landing()`'s dict, or None. `land_shown()` lists it under the change, and only under a change that has one, as `Kept by the landing review (land-<k>):` with each line, then `Offered as the fix: <offer>`. `tests/test_land.py::test_land_shown_offers_the_kept_lines` fails if the preview lacks them, or shows the block for a change with no kept round.

R5. When `land_verdict()` stops on kept changes and the round isn't tried (R2), its problem reads `the landing review kept <n> change(s): rerun /sdlc-factory:land <NNN> and answer yes, with a change, which offers them as the fix`, and does not say `ship it by hand`. When the round is tried, it reads `the landing review kept <n> change(s) again after a fix: ship it by hand with /sdlc:ship <NNN>`. Both keep `kept <n> change` in their text, so `test_a_kept_landing_change_ejects_only_its_change` and `test_train_run_stops_at_a_kept_change_and_resumes` still hold. `tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory` fails if either reason is worded otherwise.

R6. Every other landing stop still says `ship it by hand`, worded as today:
- a red gate as rebased;
- acceptance checks failing as stacked;
- a gate or accept record the ledger doesn't vouch for;
- a reply still unread after its mend and reask;
- a second conflict;
- land-check's existing exclusions.

`tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory` fails if any of these loses `ship it by hand`, or names `yes, with a change`.

R7. End to end, `tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing` drives two trains:
1. Change 2's landing review keeps a change, and change 2 is ejected with the R5 reason.
2. `land-check 2` shows `kept` and the `kept` signal.
3. `train --begin 2 --by person --fix 2=R1`, with `decisions.md` holding `- [x] R1 (person, fix): <offer>`, runs `fix` (`land-fix --ask`, the builder stand-in, `land-fix --commit`). Then the gate, then every reviewer at the run's depth in the new round (`fixed`), and change 2 lands.

The test fails if any of these steps is missing, or if the round after the fix is judged by the ejected round's replies.

R8. When `land-fix --commit` amends a fix into the change's commit, it adds `Fixed while landing (land-<k>): <the ask's words>` to the commit message. The paragraph goes just before the last paragraph, which holds `Refs #N` and `Sdlc-Landed:`, so that paragraph is unchanged.
- A rerun never adds the paragraph twice.
- An `already_made` fix amends nothing, so it adds nothing.

`tests/test_land.py::test_a_landing_fix_is_said_in_the_commit` fails if the paragraph is missing or doubled, if `Sdlc-Landed` is no longer the message's last paragraph, or if `parse_trailers` reads that line differently.

R9. In the land skill (`plugins/factory/skills/land/SKILL.md`):
- Step 1 shows each change's `kept` lines and offer.
- Step 2's `yes, with a change` covers a change with `kept`. When the person names it without words of their own, the skill shows its `offer` as plain text for them to accept as written or edit. What they settle on is written, in Step 3, as the `(person, fix)` line.
- Step 3's *Resuming* `eject` bullet and Step 4's report name `/sdlc-factory:land <NNN>`, answered `yes, with a change`, as the way on for a change ejected for kept changes. `/sdlc:ship` is named only where the reason says `ship it by hand`.

The skill keeps one WAIT, and its `allowed-tools` and bash blocks don't change. `tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder` pins those phrases. `test_the_land_skill_passes_a_fixs_id_never_its_words` and `test_land_runs_the_train_unattended` still pass.

R10. `plugins/factory/README.md`'s landing section says three things:
- A change the landing review kept is shown at its next landing with its kept lines offered as the fix.
- `yes, with a change` sends them to its builder.
- A second keep after such a fix is shipped by hand.

`tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder` also asserts the README holds `offered as the fix`.

## Design

**Reading what a landing round kept.** The review parsing in `land_verdict()` moves into `land_reviews(path, roles)`, which returns `{role: {verdict, changes}}` for the roles given. `land_verdict()` calls it with its `wanted`, and its behaviour doesn't change.

`kept_at_landing(folder)` (R1, R2):
1. It walks `reviews/land-*` from the highest number down and takes the first folder that holds any `<role>.md`.
2. It parses every role file there with `land_reviews()`, then `factory.read_verified()` on that folder's `verified.md`. A round with problems in `verified.md`, or with none, gives None: an unread arbitration is the mend's business, not an offer.
3. `tried` reads `factory.land_ask(folder, k)` and scans each lower `land-<j>/verified.md` for `factory.KEPT_RE`. Those rounds were judged when they ran, so a count is enough there.

It is pure apart from file reads, and only `landing.py` calls it, so it lives there (`tests/test_modules.py`'s rule).

**Signals, exclusion and the preview** (R3, R4). `land_signals()` calls `kept_at_landing(folder)` after the `fixed` signal. If the round isn't tried, it adds `add("kept", …)`. If it is tried, it appends to `excluded`. `cmd_land_check()` puts the same dict in each entry as `kept`, and `land_shown()` renders it after the nits.

The new kind goes in `SIGNAL_KINDS` after `fixed`. Autopilot's `_config()` gives every kind `RISK_OTHER` unless it has a weight of its own, so autopilot needs no change: the kind adds to its risk budget like any other. Autopilot can't ask for a fix, since `--fix` needs `--by person`.

**The ejection reason** (R5, R6). This is the only edit to stop wording: `land_verdict()`'s `elif verified and verified["kept"]` branch. It already knows `n` and `folder`, and it reads `tried` with the same helper `kept_at_landing()` uses, `_fix_tried(folder, n)`, factored out for that. The train's `ejecting(…, "review")`, `_run_plan()`'s stop and `way_on`, `_record_ejection()` and the land-step record all carry the reason as they do today, so the train, the board and the retrospective read it unchanged. The other stops listed in R6 aren't edited.

**The fix itself** (R7) uses what exists. The skill writes the `(person, fix)` line after the yes, `--begin` stores `--fix`, the train's `fix` step runs `land-fix --ask`, `agent --task land-fix` and `land-fix --commit`, and `land_verdict()` reads `fixed` and asks every reviewer at the run's depth. The ejected round's replies never judge the new round, because the stack or `_fresh_round()` opens `land-<n+1>` and the ask goes there. A fix stays a `fixed` signal (`build/land-*.ask.md`), and `land --close` still refuses a `by=auto`/`by=autopilot` landing that carries one.

**The commit's word** (R8). `cmd_land_fix()`'s `commit` branch makes its amend through `_amend_record(root, folder, also=fixed)` as now, then calls a new `_say_fixed(root, folder, k, words)`. That function:
- reads `git log -1 --format=%B`;
- returns if the paragraph is already there;
- otherwise inserts it before the last paragraph and runs `git commit -q --amend --cleanup=whitespace -F -`, the message passed as `input=` with `encoding="utf-8"`. There is no shell and the words are never an argument.

The `already_made` path amends nothing, so it never calls `_say_fixed`. An ejection after the fix resets to the pre-train commit, so the paragraph goes with the fix.

**The skill and the README** (R9, R10) are text edits only. The offer comes from the script (`kept.offer`), so the skill never words it. It reaches the person as plain text after the yes, as Step 2 already asks for a fix's words; it is not a second approval, and nothing is written before Step 3.

## Contracts touched

- **`[review] sensitive` names `landing.py`.** This change edits it, so the review runs at full depth with the security reviewer. Nothing here moves a branch, commits outside `_amend_record()` and `_say_fixed()`, or runs a host command.
- **Landing commits only through its named paths.** `_say_fixed()` amends the change's own landing commit in its worktree, as `_amend_record()` already does, and only after `land-fix --commit`'s own amend. It never runs on the base branch and never pushes.
- **A person's words never go on a command line.** The kept lines reach `decisions.md` by the skill's `Write` after the yes; `--fix` carries only the id; `_say_fixed()` passes the message on stdin. `test_the_land_skill_passes_a_fixs_id_never_its_words` holds.
- **One WAIT per writing skill, its question worded by the script.** No WAIT is added. `land_question()` is unchanged. `land_shown()`, the preview, gains the kept block, so the yes approves what it shows.
- **Narrow `allowed-tools`.** No new command or rule in the land skill.
- **The `Sdlc-*` trailers are a contract.** `Sdlc-Landed:` and its keys are unchanged. The fix is said in a body paragraph, never a trailer, and the trailer paragraph stays last (R8).
- **Factory and core stay apart.** `sdlc.py`, `board.py` and `factory_records.py` are untouched. The board shows the new reason from `runs/land-step.md` as text.
- **Autopilot's calls are its own.** Autopilot gets a signal kind at the default weight and nothing else. It can't make a fix, and how it treats a kept change is unchanged.
- **The scripts run on Windows.** The new `subprocess.run` names `encoding="utf-8"`; nothing new is written with `write_text`.

No invariant needs to change.

## Alternatives rejected

- **A fix within the same train, at the kept stop.** The train takes a fix only as stored at `--begin`, before any gate. `land-fix --ask` refuses a round that hasn't passed, and the batch's yes didn't approve a fix. Adding a mid-train fix step would give the loop a new state and a second approval. Ejecting and relanding reuses the path that exists.
- **The loop sending the kept lines to the builder unasked.** A fix is the person's call, and the reason it is a signal. Landing a kept change with no yes would make the review's keep a self-approving rework.
- **Matching "the same kept lines" by text.** Reviewers reword each round and the arbiter's answers resolve to new text. Matching by text would miss real repeats and loop. So any fix after a kept round counts as the one try (R2).
- **A `fixed=` key on `Sdlc-Landed:`.** That extends a trailer the retrospective parses. The `fixed` signal and `build/land-*.ask.md` already record the fact for the code; the paragraph is for a reader of the history.
- **Leaving relanding to `unreviewed`/other signals.** A kept change with no other signal would land by itself, judged only by a fresh round, and the person would never be offered the fix.
- **Putting the offer together in the skill.** A skill that words the offer drifts from the script. `land-check` gives it, as it gives `shown`.

## Verification

- `./check.sh` is green: ruff, ruff format, pytest across cores, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_skills.py -n auto` passes, the new tests included:
  - `test_kept_at_landing_reads_the_newest_answered_round`
  - `test_a_fix_after_a_kept_round_counts_as_tried`
  - `test_land_check_signals_or_excludes_a_kept_change`
  - `test_land_shown_offers_the_kept_lines`
  - `test_a_kept_landing_round_points_back_to_the_factory`
  - `test_only_a_kept_change_goes_back_to_the_factory`
  - `test_a_kept_change_lands_through_a_fix_at_its_next_landing`
  - `test_a_landing_fix_is_said_in_the_commit`
  - `test_land_sends_a_kept_change_back_to_its_builder`
- `uv run --group dev pytest -q -m portable` passes (the Windows job's share).
- The person's checks, which need paid agent sessions:
  1. In a host or a scratch repo, land a factory change whose landing review keeps a small change. Check that the loop's stop and the board say to rerun `/sdlc-factory:land NNN` and answer `yes, with a change`.
  2. Rerun the landing and check that the question is asked, not passed by itself, and that the preview shows the kept lines and the offer.
  3. Accept the offer and check that the builder makes the fix, the tip is gated, every reviewer reads it, the change lands, and `git log` shows the `Fixed while landing` paragraph above `Sdlc-Landed:`.

Boundaries:
- **Always:** the kept stop names the factory's way on unless a fix was already tried; the offer comes from `verified.md` through the script; a fix goes through the full gate and review.
- **Ask first:** every fix. Only the person's `yes, with a change` sends kept lines to the builder, and they see the words before Step 3 writes them.
- **Never:** reword another stop; add a WAIT, a command or a rule to the land skill; change `Sdlc-Landed:`; let autopilot make a fix; put a person's or a reviewer's words on a command line.

