---
id: 666
slug: close-refuses-when-github-is-unreachable
kind: spec
created: 2026-12-28
updated: 2026-12-28
---

# 666 — A close that can't reach GitHub stops instead of landing unarchived · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

A bug fix starts with a failing test (the process guide's *Acceptance*). R1's test is committed first, failing against today's `_close_target()`, and then the code is fixed without editing it.

R1. With `archive.target = "github"` in the main checkout's config and the GitHub tracker's `unavailable()` giving a reason, `sdlc.py close <NNN>` refuses a shipped change that isn't merged yet. It exits 1, and its `refusals` hold one that names the tracker's reason and says a rerun with GitHub reachable (`close again`) lands it archived. Its report has no `archive.kept_because`. The base branch, the start ref (`sdlc.BASE_REF` + branch), the change's worktree and its branch stay as they were. `--check` refuses the same way. Check: `test_close_with_github_unreachable_refuses_before_its_merge` in `tests/test_archive.py`, parametrized over both of the tracker's reasons (the fake `gh` taken off `PATH`, and `origin` set to a URL that isn't on github.com) and over `--check`. Today the close lands, so the test fails.

R2. Under the same conditions, the close of a dropped change refuses before its `record` step. No `Drop` commit is made, the base branch doesn't move, and the worktree and branch stay. Check: `test_a_drop_with_github_unreachable_refuses_before_its_record` in `tests/test_archive.py`.

R3. A close rerun after its merge, with GitHub unreachable and target `github`, also refuses with R1's refusal. It makes no `Close` commit, and the folder is still on the base branch. Once GitHub is reachable again, a rerun finishes the change archived: `archive` is in `done`, `archive.location` is set, and the folder leaves the base branch. Check: `test_a_rerun_past_its_merge_with_github_unreachable_refuses_then_lands_archived` in `tests/test_archive.py`, which merges with `--ff-only` by hand, as `test_a_close_resumed_after_its_merge_is_never_refused_on_its_artifacts` does.

R4. `archive.target = "none"` closes exactly as today: `archive.kept_because` is `archive.target is none`, no `archive` step runs, the folder still goes, and no `gh` call is made. A `command` target is unchanged too: one set up wrong is refused, and one that works archives. Check: the existing `test_target_none_still_removes_the_folder`, `test_target_command_without_a_command_is_a_refusal` and `test_a_host_command_archives_and_says_where` (`tests/test_archive.py`), plus `test_close_lands_removes_the_folder_in_a_commit_and_tidies` (`tests/test_sdlc.py`) and `tests/test_adoption.py`'s close, all unedited and passing.

R5. With `[git] land = "pr"` on the base branch and GitHub unreachable, close refuses with R1's refusal before anything is pushed, proposed or recorded in `sdlc.PROPOSALS`. Check: `test_a_pr_close_with_github_unreachable_refuses_with_the_archive_refusal` in `tests/test_pull_request.py`.

R6. A factory landing that meets R1's refusal stops at that change's close, with close's refusal as the reason. `landing._close_here()` records it as a stop (`_record_land(..., "stop", ...)`), the base branch doesn't move, and the change keeps its folder and worktree. Check: `test_a_close_refused_for_an_unreachable_github_stops_the_landing` in `tests/test_land.py`, which drives `land --close` on a shipped change with target `github` on the base branch and no github.com remote.

R7. `skills/close/SKILL.md` no longer says an unreachable GitHub is a fine answer. Its Step 0 says `archive.kept_because` is set only for `archive.target = "none"`, and its Step 1 names the way on for an archive refusal: put `gh` on the PATH of the process that runs close, or add a remote on github.com, and close again. `docs/REFERENCE.md`, under *Trackers*, says in the `github` bullet that close refuses before writing anything while `gh` or a github.com remote is missing, and that a rerun then lands the change archived. Check: the `checks.md` section `## Close's docs say an unreachable GitHub refuses`, one `sh` block that greps both files. It fails if the old "or GitHub can't be reached" wording comes back or the new REFERENCE sentence goes.

## Design

**What was checked in the code before designing.** These are facts, read where named:

- `sdlc.archive_unavailable()` (`scripts/sdlc.py`) returns `archive.target is none` for `none`, and otherwise asks the tracker's `unavailable()`. The GitHub tracker's (`scripts/trackers/github.py`) reads no network: `shutil.which("gh")` and `git remote -v`, giving `gh isn't installed` or `no remote on github.com`. So the constraint that the check stays offline and cheap holds as it is.
- `_close_target()` (`scripts/closing.py`) is where every close begins, whether local or through a pull request, shipped or dropped, `--check` or not. A reason there is either `archive.kept_because` (target `none` or `github`) or a refusal (any other target).
- A refusal in `report["refusals"]` at that point stops every path before anything is written. `_close_here()` returns from `_close_refusals()` before `_close_preview()` writes the start ref. `_close_pr()` returns at its first line.
- The default target is `none` (`DEFAULTS["archive"]["target"]`), so a host without GitHub never reaches the new refusal.

**The change: one branch in `_close_target()`.** Today the condition for "nowhere to mirror to" is `target in ("none", "github")`. It becomes `target == "none"`. Target `github` moves to the branch the other targets already take, a refusal. For `github` the refusal is worded with its way on: `archive: <tracker's reason>`, then that `archive.target` is `github`, so the change can't land without its issue being archived and closed. It adds that nothing was written, and that it lands archived after a rerun once `gh` is on this process's PATH and a remote names github.com. A `command` target's refusal keeps its present words. The comment above the branch changes to match: no archive is an answer only where the target is `none`.

Because the refusal is made in `_close_target()`, every path gets it and nothing else changes:

- **A shipped change before its merge (R1):** `_close_refusals()` adds its own refusals beside it, so the person sees all of them at once.
- **A dropped change (R2):** the same path. `_close_dropped()`'s `report["refusals"] = []` is reached only after `_close_pr()` has returned on a non-empty list, so it never clears this refusal.
- **A rerun past the merge (R3):** refused before any step. This is the same state a failed `archive` step leaves today: the change merged with no `Close` commit yet, and a rerun finishes it. Close's docstring already allows that state.
- **`--check`:** refuses too. So a hand close stops at Step 1 of the skill, before its question. A drop also stops at its Step 2, before its reason is written, since `/sdlc:drop` reads `close --check` there and stops on any refusal but the missing section.
- **Through a pull request (R5):** `_close_pr()` refuses on the report's refusals first.

**What follows from it, in the same file.**

- `_run_close_steps()`'s skip of `archive`, and the early returns on `c.unavailable` in `_step_archive()` and `_step_tell_issues()`, are now reached with a reason only for target `none`. They stay as they are.
- `_tracker_refusals()` loses its `if c.unavailable:` line, a subtraction. `_close_pr()` refuses on the report before calling it for `github` and `command`. For `none`, the `hasattr(found, "propose")` check returns first. So no target reaches that line any more.
- `_close_dropped()` and `_no_issue()` keep their reads of `c.unavailable`: target `none` still reaches them.
- `_Close.unavailable`'s comment says it holds a reason only for target `none` past `_close_target()`.

**The factory needs no code (R6).** `landing._close_here()` already records a refused close as a stop, with close's refusals as its words, and amends the record. `train --run` ends on any close with `refusals` (`train.py`, its loop's `out.get("refusals")`). The change is still live and unmerged, so a rerun of `/sdlc-factory:land` reaches the same close again. `plugins/factory/scripts/train.py` and `landing.py` are not edited.

**Docs (R7).**

- `skills/close/SKILL.md`, Step 0: the sentence on `archive.kept_because` drops "or GitHub can't be reached" and says it is set only where `archive.target` is `none`.
- `skills/close/SKILL.md`, Step 1: its list of what each refusal needs gains the archive refusal's way on.
- `docs/REFERENCE.md`, *Trackers*: the `github` bullet gains one sentence, after "it needs `gh` and a remote on github.com", saying close refuses without them.
- `skills/drop/SKILL.md`'s "`archive.kept_because` (why it won't be, which is fine)" is still true, since that key is now only ever `none`'s, so it stays.
- `guide/process.md`'s *Closing and the archive* speaks of `none` alone and stays too.
- No bash, rule, WAIT or question text changes in any skill.

**Scope.**

The change will always:
- refuse, before writing anything, a close or drop whose target is `github` while the tracker says it can't run here.

The change asks first about nothing new: close's one question is unchanged, and a refusal comes before it.

The change never:
- adds a network call;
- changes how `none` or `command` closes;
- adds a trailer;
- edits the factory's code;
- looks for issues older closes left open.

## Contracts touched

- **Close refuses rather than forces, and a rerun resumes** (AGENTS.md, *Closing*; `cmd_close()`'s docstring). The new refusal comes before any step and writes nothing, so a rerun starts from where the last one stopped. "A refused push, deploy or cleanup never fails a close: the change has landed" names steps after the `Close` commit, and the archive comes before it. An `archive` step that fails already stops a close today, so this makes no exception to that rule.
- **The folder goes only once a configured mirror reads it back** (REFERENCE.md, *`.sdlc/work/` and worktrees*; REVIEW.md, *Closing that can lose a change*). Today target `github` breaks this silently: the folder is removed with a mirror configured and never read back. After the change it holds for every configured target. This change applies the contract and doesn't change it.
- **Trackers: core never calls `gh`, and availability is read offline.** Unchanged. Close still asks `archive_unavailable()`, and the GitHub tracker's `unavailable()` still reads only `PATH` and `git remote -v`.
- **Mechanism vs. policy.** The target is read from the main checkout's config through `load_config()`, as today. `_checkout_refusals()` already refuses a main checkout that isn't on the base branch, so the value read is the base branch's. A change can't lift the refusal through its own branch.
- **`[review] sensitive`.** `scripts/closing.py` is edited, so the review is the heavier one. `plugins/factory/scripts/train.py` is not.
- **Skills' invariants** (`tests/test_skills.py`). Prose only: no new command, rule or WAIT, and close's literal question is unchanged.
- **Windows** (`tests/test_windows.py`). No new subprocess, write or path comparison.
- **Downstream.** A host with `archive.target = "github"`, whose close used to land unarchived when `gh` was missing, now stops and says why. This is the intended behaviour change. It isn't `breaking` in REFERENCE's sense: no key or template heading changes meaning.

## Alternatives rejected

- **Asking at close instead of refusing**, with a yes to land unarchived, as the design notes offered. A yes that skips the archive is the same downgrade, approved this time. A train's one landing yes would cover it unseen, as before, since the train never shows close's question. A repo that wants no archive says so with `target = "none"`.
- **Having the train read and report `kept_because` per change**, stopping or saying so at the run's end, as the notes recommended. With this design, `github` never skips an archive, so nothing is left for the train to report. `none` skips by design and needs no report. The intent says nothing new is needed in the train.
- **Checking at `land-check`, before the landing question.** Reachability is per process: `PATH` can differ between the session that asks and the run that closes, as the inferred cause of the fourteen misses shows. Close's own refusal is the one check that runs in the process that would write. A stop there before the merge loses nothing.
- **Finishing a past-merge rerun locally and leaving the archive owed.** The issue would be left open with no record, the bug this change fixes. Refusing keeps that rerun in a state a failed archive step already leaves today, and it finishes once GitHub is back.
- **Rewording the tracker's `gh isn't installed`** to name `PATH`. That string is shared with `upstream`, `pull_review`, `pr_reading` and their tests. The close refusal names the PATH itself.
- **The subtraction, folding `github` into `none`'s behaviour or dropping the "nowhere to mirror to" branch altogether.** `none` still needs it: no archive is the answer there. The subtraction taken is smaller: `github` leaves that special case, and `_tracker_refusals()`'s unreachable `c.unavailable` line goes.
- **An `Sdlc-Archive: skipped: <reason>` trailer.** For `github` nothing is skipped any more. For `none`, the `Close` commit's own tree holds `.sdlc/config.toml` with `target = "none"`, so history already says why there is no `Closes #N`.

## Verification

- `uv run --group dev pytest tests/test_archive.py -q -k "unreachable or target_none or host_command"`: passes, R1 to R4. Run before the fix, R1's test fails because the close exits 0 and lands.
- `uv run --group dev pytest tests/test_pull_request.py tests/test_land.py -q -k unreachable`: passes, R5 and R6.
- `uv run --group dev pytest tests/test_sdlc.py tests/test_adoption.py -q -k close`: passes unedited, the rest of R4.
- The change's `checks.md` section `## Close's docs say an unreachable GitHub refuses` exits 0, R7.
- `./check.sh`: green. A test elsewhere that closed with target `github` and no `gh` or github.com remote, expecting a landing, would fail here. If one does, fix it by giving it the fake `gh` and a github.com remote, never by loosening the refusal.
- The person's, optional and not a requirement: in a scratch host with `archive.target = "github"`, run `/sdlc:close` from a shell whose `PATH` lacks `gh`. It should stop at Step 1 with the archive refusal, and a rerun with `gh` back should land with `Closes #N`.

