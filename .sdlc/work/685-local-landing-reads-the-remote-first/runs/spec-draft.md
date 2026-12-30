---
id: 685
slug: local-landing-reads-the-remote-first
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 685 — A local landing reads the remote before its merge · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every test named here builds its remote as a local bare repo, or as a URL the suite's git refuses (681 R18), so none reaches the network. "The remote" means `[release] remote`, and "the base" means `git.base`, as `pull_base()` reads them.

R1. **No remote, nothing read.** Where `[release] remote` isn't a remote here, `close`, `close --check`, `release` and `release --check` make no `_ask_remote()` call, their JSON has no `pull` key, and they land and release as today. Checked by `test_a_landing_with_no_remote_reads_nothing` (tests/test_base_pull.py), which spies on `_ask_remote`.

R2. **One shape for what the landing found.** With a remote, a local close of a shipped, unmerged change and a local release both report `pull` with exactly the keys `remote`, `branch`, `state`, `tip`, `commits`, `why` and `command`. `state` is one of `current`, `ahead`, `behind` (`--check` only: the run would bring the base up), `pulled` (the run only), `diverged`, `left`, `unreadable` or `absent`. `why` is set exactly where the state isn't `current`, `ahead`, `behind` or `pulled`. `test_a_landing_reports_the_pull_in_one_shape`, parametrized over every state either mode can reach, fails on a missing or extra key.

R3. **Behind, and the change isn't on the remote's tip: the base is pulled and the close refused as today.** The remote's base moves after the change was shipped. `close` brings the local base up to the remote's tip through `closing.pull_base()` (`pull.state` `pulled`), then refuses with today's "has moved past … can't fast-forward" refusal. It exits 1 with `done` empty, the change's branch, worktree and folder are kept, and there is no `Close` commit and no push. `test_a_close_behind_the_remote_pulls_then_refuses_as_behind`.

R4. **Behind, but the change already holds the remote's tip: it lands.** This covers a branch brought onto the remote's tip while the local base was left behind. `close` pulls the base (`pulled`), fast-forwards to the change and lands as today. `test_a_close_on_a_branch_holding_the_remote_tip_lands`.

R5. **A diverged base is refused before the merge.** The local base has commits the remote lacks, and the remote has commits the local base lacks. `close` refuses before any step runs, with `pull.state` `diverged`. The refusal names how many commits each side holds and says nothing has landed. `done` is empty, and the local base, the branch, the worktree and the folder are as they were. `test_a_close_on_a_diverged_base_is_refused_before_its_merge`.

R6. **A base that is only ahead lands as today.** If the remote's tip is an ancestor of the local base, `pull.state` is `ahead` with the count, and the close lands, pushing those commits when `git.push` names close. `test_a_close_on_a_base_ahead_of_the_remote_lands`.

R7. **A base the pull had to leave behind is refused, with the hand command.** When the remote has commits the local base lacks and `pull_base()` leaves the base where it is, `close` refuses with `pull.state` `left` and the pull's `why`, plus its `command` when it gives one. Two causes are covered: a file it can't overwrite, and, in the plugin's own repo read in place, a range touching `RUNNING_CODE`. `test_a_base_the_pull_left_behind_refuses_the_close`, parametrized over both causes, the second asserting the `git -C <main> merge --ff-only <remote>/<base>` command is in the refusal.

R8. **An unreadable remote refuses only a landing that would push.** When the remote can't be read (a failed or timed-out `ls-remote`, bounded by `PULL_BASE_TIMEOUT`), close refuses if `git.push` names `close`, and release refuses if it names `release`. Either way nothing is written. Otherwise the close or release goes on, with `pull.state` `unreadable` and its `why` in the JSON as a note. `test_an_unreadable_remote_refuses_only_a_landing_that_pushes`, parametrized over close and release with push on and off.

R9. **A remote with no base branch yet lands as today.** A successful `ls-remote` naming no base branch is `absent`, and is neither a refusal nor a pull. With `git.push` naming close, the push creates the branch. `test_a_remote_without_the_base_branch_lands_as_today`.

R10. **`--check` reads, never writes.** `close --check` and `release --check` read the remote by `ls-remote` alone. They make no `fetch`, and every ref `git for-each-ref` lists (`refs/remotes/` included), the base's tip and the object count are unchanged afterwards. `close --check` already lists the refusals its run would make:
- `diverged`, when the remote's tip is held here and neither side holds the other's;
- `behind` when the change's branch doesn't hold the remote's tip, either because the tip isn't in this clone, so `commits` is null, or because it is but isn't in the branch. Its way on is `/sdlc:ship` again (whose `base` step pulls and brings the change up), then close.
- `unreadable` under R8's rule.

`test_a_check_reads_the_remote_and_writes_nothing`, parametrized over `current`, `ahead`, `behind` held and not held, `diverged`, `unreadable` and `absent`, for both commands.

R11. **Reruns, drops and pull requests are unchanged.** None of these reads the remote before its steps or refuses for it: a close whose change is already on the base (a rerun after its merge), the close of a dropped change, and a close or release under `land = "pr"` or with one in flight. Checked by `test_a_rerun_or_a_drop_never_reads_the_remote`, which spies on `_ask_remote` with the remote moved after the merge. The rerun lands with today's `push_failed`. For `land = "pr"`, the existing suite in tests/test_pull_request.py and tests/test_release_pull_request.py passes unchanged.

R12. **A release brings the base up and stops, rather than releasing what its question didn't show.** With the remote's base ahead of the local one, `release` (the run) pulls the base through `pull_base()`. When that moves the base, it stops before any version file is edited: exit 1, no commit, no tag, no push, the base at the remote's tip, and a refusal saying nothing was released and to run `/sdlc:release` again so its plan includes the commits brought in. `release --check` reports `behind`, with `commits` where the remote's tip is held here, and no refusal, so the person can approve the run that pulls. `diverged`, `left`, and `unreadable` under R8 refuse before anything is written. `current`, `ahead` and `absent` release as today. Checked by `test_a_release_behind_the_remote_pulls_and_releases_nothing` and `test_a_release_on_a_diverged_base_is_refused` (tests/test_base_pull.py).

R13. **The remote is read outside the main lock.** No `_ask_remote()` call made by a landing's reading or pull runs while `_main_lock()` is held. `test_a_landing_reads_the_remote_outside_the_main_lock`, built like 681's R10 test.

R14. **Never forced.** The landing's new function, and everything it calls in `closing.py`, contains no `reset`, `--force`, `-f`, `update-ref`, `rebase`, `stash` or `--hard`, and no `merge` without `--ff-only`. `tests/test_modules.py`'s `test_pull_base_never_forces` gets a sibling, `test_the_landing_pull_never_forces`, reached from that function by the same walk.

R15. **The pins that said "a local landing reads nothing" change on purpose.** `test_a_local_close_stays_local` (tests/test_pull_request.py) and `test_a_local_release_is_as_it_was` (tests/test_release_pull_request.py) still assert there is no pull request reading, no record and no `pr`/`land`/question keys. They now allow `ls-remote` and `fetch` of the base branch alone, and still refuse `merge-tree` and `commit-tree`. `test_a_refused_push_never_fails_the_close` (tests/test_push.py) keeps its point, a refused push never fails a close, with the push refused by a `pre-receive` hook on the bare remote rather than by a remote that moved before the close, which R3 now refuses.

R16. **A factory train follows a move its close pulled in.** Under `land = "local"`, a train's next close finds the remote's base moved by commits that aren't the register alone. `sdlc.py close` pulls and refuses as behind (R3), and `landing._close_here()` reads the moved tip and answers `state: moved` without recording a stop. Nothing lands, and the train re-stacks as it does for any move. `test_a_train_follows_a_move_its_close_pulled_in` (tests/test_land.py).

R17. **The skills show what the landing found.** In `skills/close/SKILL.md`, Step 1 shows `pull` (its state, `commits` and `why`). The question gains `bring <git.base> up to <remote>'s first, then` before `fast-forward` when `pull.state` is `behind` and close refuses nothing. In `skills/release/SKILL.md`, Step 1 shows `pull`. When it is `behind`, Step 2 asks instead `Bring <git.base> up to <remote>'s and stop, releasing nothing, so /sdlc:release plans again with what it brings in? (yes / no)`, with `pull` as each yes option's preview. Neither skill gains a command. Checked by the change's `checks.md` sections `close-skill-shows-the-pull` and `release-skill-shows-the-pull`, each a `grep` for its sentence, plus `tests/test_skills.py` as it stands: one WAIT, every command covered by its rule.

R18. **The docs say the landing pulls.** docs/REFERENCE.md's *Starting from the remote's base* names close and release, after their yes. It says when they refuse (diverged, left behind, unreadable while pushing), that a release which pulled stops, and that `--check` reads by `ls-remote` alone. AGENTS.md's *Writes before a WAIT* paragraph names close and release among the pull's callers, as runs inside their own yes rather than exceptions. *Closing* says the merge is preceded by the pull. Checked by `checks.md` section `docs-name-the-landing-pull`, a `grep` for each sentence.

## Design

**One reading, shared by both commands: `closing.landing_pull(main, cfg, check_only) -> dict | None`.** It lives beside `pull_base()` in `scripts/closing.py`, so release, in `sdlc.py`, calls it as `closing.landing_pull()` as it already calls `closing._push()`.

1. It returns None, having done nothing, where the remote isn't a remote here. That is `pull_base()`'s own test: `remote get-url` fails.
2. It reads the remote's base tip `R` with `_ask_remote(main, "ls-remote", remote, "refs/heads/<base>", timeout=PULL_BASE_TIMEOUT)`, the call `_remote_tip()` and `_base_line()` already make.
   - A non-zero exit is `unreadable`, its stderr the `why`.
   - Empty output is `absent`.
   - Asking `ls-remote` first, rather than going straight to `pull_base()`'s fetch, is what tells a remote with no base branch from one that can't be read, without parsing git's stderr. It also makes the common case, `current`, one cheap round trip with no fetch.
3. With `L` the local base's tip:
   - `R == L` is `current`.
   - `R` held here and an ancestor of `L` is `ahead`, with `commits` = `R..L`.
4. With `check_only`, it stops there and classifies what it can without bringing anything in:
   - `R` held and `L` an ancestor of it: `behind`, with `commits` = `L..R`.
   - `R` held and neither an ancestor of the other: `diverged`.
   - `R` not held here: `behind` with `commits` null, since diverged and behind can't be told apart without a fetch, and the run decides.
5. Without it, it calls `closing.pull_base(main, cfg)`, which fetches, checks again under its lock and fast-forwards when it can. Its `pulled` is `pulled`. Otherwise, with the tip it fetched now held here:
   - `L` holding the new tip (the remote moved back between the two reads) is `current` or `ahead`;
   - neither side holding the other is `diverged`, with both counts;
   - anything else is `left`, carrying `pull_base()`'s `why` and `command`.

The dict always has R2's keys, and `tip` is `R`. `landing_pull()` decides no refusal: each caller turns states into refusals by its own rule, below. `pull_base()` itself is unchanged, so `new`, `base`, `resolve`, the factory's `PULL_LINE_RE` and 681's tests read what they read today.

**Close: inside `_close_refusals()`.** The reading is placed after `_checkout_refusals()` and after `c.landed` is computed. It runs only when every one of these holds:
- the change is shipped,
- `c.landed` is false,
- the report has no refusal yet (an `archive:` refusal from `_close_target()` included),
- the close isn't through a pull request. That is already true here: `_close_pr()` never reaches `_close_refusals()`.

So a rerun, a drop and a close that is refused anyway never touch the network. The result goes into `report["pull"]`.

- `diverged` and `left` add their refusal.
- `unreadable` adds one when `"close" in cfg["git"]["push"]`.
- Under `--check`, `behind` adds the predicted refusal when the branch doesn't hold `R`: `R` not held here, or `merge-base --is-ancestor R <branch>` fails.

Then the existing checks run on the base as it now stands. After a real pull, `behind_trunk()` gives today's refusal for a change that isn't on the new tip, and `_carries_others()`, `_open_deploys()` and `_branch_register_plan()` read the pulled base. So the `Close` commit's register plan, the start ref `_close_preview()` writes, and the deploy and cleanup config read through `_config_at()` all sit on the base the merge will actually move from. `_unpushed()` reads the remote-tracking ref the fetch just refreshed, so the push plan's `ahead` is current. The fetch runs before `_run_close_steps()` takes the lock, and `pull_base()` takes and drops its own around the move, so the lock isn't nested in a new way. In this repo, a close run from outside the main checkout hands off before `_close_target()` (`_handoff()`), so the reading runs in main's script. A close handed off after its merge has `c.landed` true and reads nothing.

**Release: in `cmd_release()`, on the local path only.** The reading goes after `_release_refusals()` and `_base_land_refusal()`, past the branch to `closing._release_pr()` (so `land = "local"` and nothing in flight), and before `_release_plan()`. It runs only when `refused` is empty. Its result goes in the report as `pull`. Since the report is `rel.report`, the reading is held in a local variable and set on the report once `_release_plan()` returns.

- `diverged`, `left`, and `unreadable` with `"release" in cfg["git"]["push"]` are appended to `refused`, so `_release_plan()` reports them with the rest and nothing is edited.
- `pulled` (the run only) appends the stop described in R12. The base has moved, and the plan the yes approved no longer describes it.
- `behind` under `--check` is shown, not refused.

**The skills** read `pull` from the JSON they already parse. Close's question changes only where the base moves under a run that will land, which is the one case where the yes covers a move of the base the question otherwise wouldn't name. Release's pull-and-stop question replaces the release question when `pull.state` is `behind`, as close's dropped-change question replaces its own. The WAIT heading stays one.

**Edges.**
- A remote that moves between the reading and the push leaves a window of seconds. That push is refused as today (`push_failed`), and the base diverges as today. The intent accepts this, and nothing here reorders the steps.
- A main checkout on another branch, or one with uncommitted changes, is already refused by `_checkout_refusals()` and `_release_refusals()` before any reading, so `pull_base()`'s `left` for those causes is never reached from a landing.
- A remote that can't be read at the run, after `--check` read it, follows R8's rule at the run.

## Contracts touched

- **Writes before a WAIT (AGENTS.md).** The pull of the local base is one of the eleven named exceptions because `new --worktree`, `base` and `resolve` make it before their question. Close and release make it after their yes, so it is inside an approval, not a twelfth exception. It stays forward-only, only to what the remote holds, and only from a clean main checkout with the base out, by `merge --ff-only` under `_main_lock()`. The paragraph is edited to name the new callers (R18). The count stays eleven.
- **Closing: every git step is one git refuses, a rerun resumes, a refused push never fails a close.**
  - The pull's only write is `merge --ff-only` (R14).
  - The reading runs only before the merge, so a rerun past it never reads or refuses for the remote (R11).
  - `_step_push()` and `push_failed` are untouched.
  - What changes is which closes reach the merge. A close whose remote moved underneath it is refused before anything is written, where today it would merge and diverge. That is the intent's outcome, said here so the review checks it: a refusal before the merge is the kind *Closing* allows.
- **Releasing: `_release_refusals()` refuses a main checkout with uncommitted tracked changes.** It is unchanged. The release's pull relies on it, so the pull never runs over a dirty checkout. The release commit's "every tracked file it changed" sweep runs only after `pulled` has stopped the run, so pulled commits never enter a release the person didn't see.
- **`READ_ONLY` `--check` commands stay read-only.** They `ls-remote` only, the read `_close_pr()`'s `--check` already makes (R10 checks refs and objects).
- **`[review] sensitive`: `scripts/closing.py`.** The change edits it, so ship gives it the deep review.
- **No git call names `main`.** Every call passes `trunk` (`cfg["git"]["base"]`). `test_no_git_call_names_main_itself` stays green.
- **The scripts run on Windows.** `_ask_remote()` already passes `encoding="utf-8"` and `errors="replace"`, and uses no `shell=True`. No new subprocess call is added outside it and `sdlc._git()`.
- **Only the named steps push.** No push is added, and no skill gains a `git push`.
- **The factory reaches the remote only through `sdlc.py`'s commands** (`test_the_factory_makes_no_network_git_call`). The train gets the pull through `sdlc.py close`, and `plugins/factory/` gains no network call. R16 only tests the existing move-following path.
- **Mechanism vs. policy.** The remote and base come from `load_config()`, as `pull_base()` reads them. No new config key is added. `git.push` decides R8's refusal, which reuses a host's own answer instead of adding one.
- **Design rule (prescription).** The skills gain only display lines and one question variant, rendered from facts the script prints. Every decision is in the script.

No invariant needs to change.

## Alternatives rejected

- **Push before the local merge, or reorder close's steps** (the subtraction the intent weighed). This would close the last seconds-long window, but it changes what a rerun resumes from and what `push_failed` means. A push before the `Close` commit would also send a base without the change's `Close`, which `closed_changes()` reads. The window left is seconds, not the life of the clone.
- **Have `--check` fetch.** This gives a full classification at check time, but a fetch writes `refs/remotes/` and objects. `--check` commands are in `READ_ONLY`, and `_close_pr()`'s `--check` set the precedent of asking by `ls-remote` alone.
- **Call `pull_base()` unconditionally and read its report.** It can't tell "the remote has no base branch" (land, and the push creates it) from "the remote can't be read" without parsing git's stderr. It also fetches on every close, where `ls-remote` settles `current` and `ahead` in one read.
- **Give `pull_base()` a `diverged` state or a `tip` key.** That changes the report `new`, `base`, `resolve` and the factory's `open-seed` reading consume, and 681's pins with it. The landing builds its own dict around the call instead.
- **Refuse whenever the remote can't be read, pushing or not.** This is the rule in the design notes. It isn't taken here, and the reason is in the questions. On a host whose close doesn't push, an offline landing would become impossible, and so would every close in the suite that runs against an unreachable GitHub URL with `push = []` (tests/test_adoption.py, tests/test_archive.py, tests/test_land.py).
- **Let a release pull and carry on, planning again after the pull.** The version, changelog and files the person approved could then differ from what is committed and tagged. Stopping once the base has moved keeps the yes exact. The alternative, passing a key of the approved plan through `--approved`, is machinery for a rare case.
- **Have close rebase the change onto the pulled base itself, as `_close_pr()`'s `_rebased()` does.** The tree that lands would then differ from the one ship gated and reviewed. `/sdlc:ship` again, whose `base` step pulls and rebases and whose gate runs again, is the existing way on.
- **Pull at the factory train's begin under `land = "local"`.** This would gate the train on the tip it lands on and save a re-stack, but it is a factory change, and the train already follows a move found at close (R16). It is left to the person in the questions.

## Verification

- `./check.sh`: ruff, the format check, the static budgets, the full pytest run and `claude plugin validate --strict`, all green.
- `uv run --group dev pytest tests/test_base_pull.py tests/test_pull_request.py tests/test_release_pull_request.py tests/test_push.py tests/test_modules.py -q -n auto --dist worksteal`. Healthy output is the R1–R15 tests passing, with no test reaching the network, which `test_a_github_remote_in_a_test_is_refused_at_once` still pins.
- `uv run --group dev pytest tests/test_land.py -q -n auto --dist worksteal -k "moved or close"`: R16, plus the existing landing tests, unchanged.
- The change's `checks.md` (`close-skill-shows-the-pull`, `release-skill-shows-the-pull`, `docs-name-the-landing-pull`) exits 0 under `factory.py accept` or ship's rerun.
- **The person's:** one real close in this repo after pushing an empty commit to `origin/main` from another clone. `/sdlc:close --check` should show `pull.state: behind` and a refusal pointing to `/sdlc:ship`. After ship, the close should land and push with no `push_failed`. This reaches GitHub, so no suite runs it.

