---
id: 400
slug: landing-keeps-fix-and-retries-refusal
kind: spec
created: 2026-12-16
updated: 2026-12-16
---

# 400 — A landing keeps its fix through an ejection, and retries a refusal whose cause is gone · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-13-3, 2026-12-14-31

**A fix survives a put-back: its code and its documents go back together, and the fix is carried to be made again.**

R1. When `train --eject` or `train --stop` puts a change back (`_put_back()`), each of the change's `FIX_DOCS` ends up as it is in the pre-train commit, and a doc the pre-train commit doesn't have is removed. The landing's run records (`build/land-<k>.ask.md`, `runs/land-step.md`, the gate files, `decisions.md`) still come back from the stacked commit, as today. The worktree is clean afterwards. `test_a_put_back_takes_a_landing_fixs_documents_with_its_code` (tests/test_train.py) fails if, after a `land-fix --commit` that added a code file and a `checks.md` section, an ejection leaves the section in `checks.md` while the code file is gone.

R2. A put-back records an approved fix that isn't on the branch any more. For any change whose train entry stores a fix (`_fix_of()`: made, opened or never reached), `_train_eject()` and `_train_stop()` write `runs/land-fix-carried` in the change's folder, holding the fix's id (`R<n>`). The ledger line goes first (`factory._vouch()`), and the file is amended in with the rest of the records when the change has a pre-train commit. `test_a_put_back_carries_its_fix` (tests/test_train.py), parametrized on eject and stop and on the fix done or not yet reached, fails if the file is missing, names another id, or isn't vouched.

R3. `land-check` shows a carried fix. Its entry gets `carried`, `{"ask": "R<n>", "words": <the ticked line's words>}`, else null. The change gets a signal of kind `fixed`: `a fix asked at an earlier landing is carried, to be made again: R<n>`. `shown` gets a `Carried fix: R<n>: <words>` line under the change. The question gets the clause `its carried fixes made again as shown`, only when some change in the batch has one. A batch with a carried fix is never `clear`. A carried file the ledger doesn't vouch for, or one naming no ticked `(person, fix)` line in `decisions.md` (`read_fix_words()`), is no carry. `test_land_check_shows_a_carried_fix_and_is_never_clear` and `test_a_carried_fix_it_cant_vouch_for_is_none` (tests/test_land.py) fail without each part. A `land_question()` case in `test_land.py` fails if the clause is missing, or appears with no carry in the batch.

R4. `train --begin --by person` stores each picked change's carried fix as that change's fix, `{"ask", "round": None, "done": False}`, unless a `--fix` names that change, in which case the person's new line replaces the carried one. `--begin --by auto` or `--by autopilot` over a change that carries a fix is refused, naming the change and the id. `test_train_begin_stores_a_carried_fix_and_a_given_fix_replaces_it` and `test_train_begin_refuses_a_carried_fix_not_by_person` (tests/test_train.py) fail otherwise.

R5. A fix lost to an ejection is made again at the next landing without the person giving it again. The new train's `fix` step runs `land-fix --ask R<n>`, the builder and `land-fix --commit` as for any stored fix. Its code and its documents land together, and the acceptance checks as stacked pass on them. `land-fix --commit` removes `runs/land-fix-carried` in the amend it makes, or, when the builder answers `FIX: ALREADY MADE`, leaves the deletion for the landing's next record amend. `test_an_ejected_fix_is_made_again_at_the_next_landing` (tests/test_train.py) uses the fake `claude`. It lands with a fix, ejects, begins a new `--by person` train with no `--fix`, and drives to `close`. It fails if the fix isn't asked again, if the closed commit lacks the code or the `checks.md` section, or if the carried file is still in it.

R6. Autopilot holds a change that carries a fix before it begins a train, with the reason `a fix asked at an earlier landing is carried: only the person's yes makes it`. Autopilot can't pass `--fix`, so landing that change unattended would ship it without the fix. `test_autopilot_holds_a_change_carrying_a_fix` (tests/test_autopilot.py) fails if `land_batch()` puts that change in a `train --begin`.

**A refusal whose cause is gone resumes. One that still holds stays an eject.**

R7. `_train_fail()` records a print of the change's worktree beside `failed`, as `failed_print`. The print is a sha256 over three things: the worktree's `HEAD`, its `_status_entries()`, and `git diff --binary HEAD`, with paths under the change's `runs/` left out of both the entries and the diff. It also records whether a rebase was under way, as `failed_in_rebase`. Old values of `retried` are cleared. `test_a_refusal_records_its_worktree_print` (tests/test_train.py) fails if a second refusal over the same worktree records another print, or if a `runs/land-step.md` rewrite changes the print.

R8. When the train's reading finds `failed` set and a readable print that differs from `failed_print`, it clears `failed`, the print and a `refusal` fault, and goes on reading. That names whatever step the change now needs (`commit`, `stack` or `resolve`), with no ejection and no new question. When the print is the same, the reading names `eject`, cause `refusal`, and its reason is the refusal's words followed by `: nothing in its worktree changed since it refused`. `test_a_refusal_whose_cause_is_removed_resumes_at_its_step` replaces `test_train_run_stops_at_a_refusal`: a stray removed means the loop's next step is `stack` and the train lands all three. `test_a_refused_commit_whose_stray_is_removed_commits` covers the `_ship_args()` refusal reported in #394. `test_a_refusal_with_nothing_changed_stays_an_eject_naming_it` checks the eject reason. All three are in tests/test_train.py and fail under today's code.

R9. Only a refusal is retried. A `gate` or `review` fault names `eject` whatever the worktree's print. `test_a_gate_or_review_fault_is_never_retried` (tests/test_train.py) fails if editing the worktree after either kind of fault changes the reading.

R10. A refusal from `resolve --continue`, retried while that same rebase is still under way (`failed_in_rebase` and `factory._rebasing()`), reads `resolve` with `retried: true`. `_run_plan()` then runs `resolve --continue` alone and starts no resolver session, the same way it handles `replayed`. A rebase that `resolve --onto` starts afresh resolves afresh. `test_a_retried_resolution_runs_only_resolve_continue` (tests/test_train.py) fails if the loop starts `agent --task train-resolve` on the retry, or skips it on a fresh stack.

R11. A `failed` with no `failed_print` (a state written before this change), or a print git can't read now, reads `eject` as it does today. `test_a_refusal_with_no_print_stays_an_eject` (tests/test_train.py) fails otherwise.

**The nits.**

R12. Nit 2026-12-13-3: `spec.md` leaves `FIX_DOCS`. A builder session that edits it is already a stop (`session_edits()`, `WATCHED`), so it is never a fix. `test_a_fix_to_the_changes_own_documents_is_a_fix` (tests/test_land.py) gains a `spec.md` case asserting that an edit to it alone is refused as `changed nothing but the change's run records` with nothing amended. That case fails while `spec.md` is in the tuple.

R13. Nit 2026-12-14-31: the factory README's *Per-command slots* paragraph scopes "nothing is newly allowed or refused" to what the 2.1.346 capture shows. It also says that a newer `claude` holds per command on the same reading, with the session audit (`sdlc-factory-command-slots-off.json`) as the guard if a later version binds otherwise. Check: `checks.md`, section *The per-command claim names its capture*.

**The docs.**

R14. `plugins/factory/skills/land/SKILL.md` and `plugins/factory/README.md` say four things, and no sentence still says the opposite:
- what a put-back keeps: the records, but not a fix's documents;
- that a carried fix is shown and made again, and that the person's `yes, with a change` naming the change replaces it, with the carried words offered for editing, followed by any `kept` offer;
- that a rerun after a refusal goes on when the worktree changed, and otherwise leaves the change out;
- `runs/land-fix-carried` in the README's table of run files.

The land skill's Step 2 *fullest form* gains the R3 clause. No bash block or `allowed-tools` rule changes. Check: `checks.md`, section *The landing docs say what a put-back keeps and what a rerun retries*.

R15. `./check.sh` passes.

## Design

**Why the fix is lost today.** `land-fix --commit` amends the fix into the change's stacked commit. `_put_back()` runs `git reset --keep <pre>` and then checks out the whole folder from that stacked commit. The code goes and the folder comes back, including the fix's `checks.md` edit.

**The fix: neither half, then replay.** The fix's two halves are first made to agree by keeping neither (R1), and then the fix is made again from the person's own approved words (R2–R5). This is the same shape a gate-ejected change's resolution already follows: kept in its folder, replayed on the next landing.

- *Put-back (R1).* In `_put_back()`, after `git checkout <kept> -- <folder>`, each `FIX_DOCS` path is handled:
  - when `<pre>` has it: `git checkout <pre> -- <path>`;
  - when it exists now and `<pre>` doesn't: `git rm -q -f -- <path>`.

  Between `pre` and the stacked commit, the change's own documents differ only by a landing fix. The impact, ship's stamp and the dispositions are all written before `pre` is committed, and no other change's stack touches this change's folder. So restoring them takes back the fix and nothing else. In-flight builder edits (dirty `FIX_DOCS` before `--commit`) are swept into the stacked commit by `_amend_record()` and then restored the same way. All git calls go through `_git_run()`/`factory._git()`, inside the change's own folder. No branch moves beyond today's reset.
- *Carry (R2).* `_carry_fix(tree, folder, fix)` is a small helper called from `_train_eject()` and `_train_stop()` after `_put_back()`:
  - It writes `runs/land-fix-carried` holding `R<n>\n`, vouched first; a ledger failure is a problem in the output, never a refusal (as `_record_ejection()` does).
  - It runs before `_amend_record()`, so the file joins that amend.
  - With no pre-train commit (ejected before its commit), the file stays in the folder, and the next `land`'s `sdlc.py ship` stages it with the change's own paths.
- *Reading the carry (R3).* `carried_fix(root, folder) -> dict | None` reads the file only while `factory.vouched()` holds, then resolves the words through `read_fix_words()`. `land-check` adds `carried` to each entry. `land_signals()` adds the `fixed`-kind signal. `land_shown()` adds the `Carried fix:` line. `land_question()` adds the clause. Using the existing kind `fixed` keeps `SIGNAL_KINDS`, autopilot's weights and the every-kind test as they are. The existing `LANDING_FIXED` signal (from the old ask file) still shows too.
- *Begin (R4).* `_stored_fixes()` gains the carried fixes of the picked changes. A `--fix` for the same change wins, since the person's newest words take its place. The refusal for `--by auto|autopilot` sits beside the existing `--fix needs --by person` one: the script's rule, not only the skill's.
- *Replay (R5).* This is the existing `fix` step, unchanged: a stored fix with `done: False`. `land-fix --commit` unlinks the carried file before `_amend_record(also=fixed)`, so its removal is in the fix's own amend. On `already_made` it unlinks it, and the next record amend picks up the deletion. A train that ejects the change again carries it again, because the entry still stores it.
- *Autopilot (R6).* `autopilot.land_batch()` reads `carried` from `land-check`'s batch entry and holds the change, next to its existing holds for `cases`, `person` and `probe`.

**Refusal retry (R7–R11).** Today `failed` means "eject" for as long as it is set. It becomes "eject unless the worktree changed".

- `_worktree_print(tree, folder) -> str | None` hashes:
  - `HEAD`;
  - the `_status_entries()` listing minus paths under `<folder>/runs/`;
  - the bytes of `git diff --binary HEAD -- . ':(exclude)<folder>/runs'`.

  It returns None when git fails. `runs/` is left out because every refusal rewrites `runs/land-step.md` there (`_record_land()`), and `_train_waits()` writes into other changes' copies. Left in, a refusal would always look changed.
- `_train_fail()` stores `failed_print`, `failed_in_rebase = factory._rebasing(root)`, and `retried = None`.
- In `_train_reading()`'s pass 1, `if mine.get("failed")` becomes a comparison:
  - *Both prints readable and different:* clear `failed`, `failed_print` and a `refusal` fault, set `retried = failed_in_rebase`, and fall through. The reading then names the step the change's own state calls for, which is the step that refused, since nothing moved: `commit` (after `_land_readiness()`, itself a read-only re-check), `stack`, or `resolve`.
  - *Otherwise:* `ejecting(name, f"{failed}: nothing in its worktree changed since it refused", "refusal")`.
- Pass 2's `resolve` reading adds `retried=bool(mine.get("retried")) and factory._rebasing(tree)`. `_run_plan()` drops the resolver template on `retried` as it does on `replayed`. `resolve --onto` clears `retried` when it starts a rebase, and `_train_cleared()` clears it with the rest.
- A retried step that refuses again calls `_train_fail()` again, with fresh words and a fresh print. The loop stops on the refusal as today. The person's next rerun, with nothing changed, reads `eject`, which is how they still leave the change out. Each retry needs a rerun by the person, so the loop's guard against "the same step twice with nothing changed" still applies.
- The loop's stop `way_on` for a refusal ("fix what it says in its worktree, then rerun"), which today's rerun contradicts, becomes true without changing its wording.

**Edge cases.**
- A cause fixed outside the worktree (a git hook, the base branch's config) doesn't change the print, so the rerun reads `eject`. Running the refused step by hand still clears it (`_train_cleared()`, as `test_a_rerun_commit_that_lands_clears_the_trains_refusal` pins).
- Git's lock never sets `failed`, as today.
- A change carrying a fix that is then shipped by hand with `/sdlc:ship`: the carried file is never read, and close removes the folder.

## Contracts touched

- **The landing's WAIT approves itself only when no change carries a risk signal (AGENTS.md, *The factory*).** A carried fix is a `fixed` signal, so `clear` is false. `--begin` refuses `--by auto|autopilot` over one, and `land --close` already refuses an `auto`/`autopilot` landing with a landing ask file. A fix is made in a later landing only after a yes whose question showed it (R3, R4). That keeps the intent's contract that a deferred fix is still one the person approved and can see.
- **Writes before a WAIT (the eight named exceptions).** None added. The carried file is written by `--eject` and `--stop`, which already run after the person's yes or as the loop's gate ejection, which that yes approved. The print is train state in the git common dir, where `failed` already lives.
- **Records read only while the ledger vouches (`vouched()`, `RECORDS_LEDGER`).** The carried file decides that a builder runs, so it is vouched before it is written and read only while vouched (R2, R3). Its words come from the person's ticked line, never from the file.
- **Branches move only by `resolve --onto`, `land --close`, `--eject` and `--stop`; never a force, stash or merge.** Unchanged. R1's restore only checks out files from `<pre>` or `git rm`s them inside the change's folder after the existing `reset --keep`, and the undo printed is the same.
- **A resolution a review or refusal stopped on is never replayed (289 R5).** Unchanged. R10 skips the resolver only for the same rebase still under way, which the person edited by hand. It replays nothing from `runs/land-resolution`.
- **Only a gate's fault is ejected by the loop (`RUN_EJECTS`).** Unchanged. A retried refusal is no ejection, and R9 keeps `gate` and `review` faults as they are.
- **Autopilot never lands what only the person may pass.** R6 adds one hold of the same kind as `person` and `probe`.
- **No agent edits an approved spec.** R12 makes `FIX_DOCS` match it: a `spec.md` edit was already a stop.
- **`[review] sensitive`.** `landing.py` and `autopilot.py` are on it, so ship's review runs deep. REVIEW.md's *A state an off-path end leaves that no step clears* applies. The carried file is cleared by `land-fix --commit` on both of its outcomes and by close's folder removal. `failed_print` and `retried` are cleared by `_train_cleared()`, `_train_eject()` (with the rest of the entry) and a fresh `_train_fail()`.
- **The scripts run on Windows.** The new git calls go through `_git_run()`, with binary for the diff. The hash is over bytes. Paths are compared as git's POSIX output.

No invariant needs to change.

## Alternatives rejected

- **Committing the fix on the change's branch so an ejection keeps it**, by re-applying the fix's diff onto `pre` during the put-back. The diff was made and gated on the stacked base and may not apply to `pre`. That puts a conflict inside `--eject`, which today is a step git refuses cleanly. And the fix would sit on the branch as a commit no landing review read on that base.
- **Storing the fix's patch in the train state and applying it at the next landing.** The state is deleted when the train ends, and the patch can fail on a newer base. The builder working from the person's words is what the person approved, and it already handles `FIX: ALREADY MADE`.
- **Keeping the fix's documents and replaying only the code.** Between landings, `checks.md` would describe code that isn't there. The `commit` step's `accept`, before any stack, would fail, which is the bug itself.
- **A new signal kind `carried`.** It would spread into autopilot's risk weights and the every-kind test with no difference in risk from `fixed`.
- **A re-check written for each kind of refusal.** Many refusals can't be re-checked without running the step: `sdlc.py ship`'s own refusal, a commit hook, a failed rebase, `--continue`'s checks on a resolution. A set of read-only copies would drift from the steps. The worktree print plus a rerun of the step uses the step's own check as the re-check.
- **Retrying every refusal on every rerun.** The person would lose the one way to leave the change out: a rerun that reads `eject`.
- **Asking at the rerun ("retry or leave out?").** That adds a question, and the intent asks for none.
- **Putting the base branch's tip or the git dir's hooks in the print.** That would catch causes outside the worktree, but every move of the base would make every refusal retry. It is left as a question for the person.

## Verification

- `./check.sh`: ruff, format, pytest, `claude plugin validate --strict`, all green.
- `uv run --group dev pytest tests/test_train.py tests/test_land.py tests/test_autopilot.py -q -n auto --dist worksteal`: every test R1–R12 names passes. `test_train_run_stops_at_a_refusal` is gone, replaced by R8's tests.
- `grep -n "spec.md" plugins/factory/scripts/landing.py` shows no `FIX_DOCS` entry for it.
- `checks.md`'s two sections pass through `factory.py accept` (R13, R14).
- **The person's:** one real landing, with the paid builder, of a change answered `yes, with a change`, then ejected (`leave one out` at a kept review, or a red tip). Then rerun `/sdlc-factory:land <NNN>` and see the `Carried fix:` line and the clause in the question, with the fix made again with no words retyped. Also rerun once after removing a stray file that stopped a train, and see it go on at `stack` with no new question.

