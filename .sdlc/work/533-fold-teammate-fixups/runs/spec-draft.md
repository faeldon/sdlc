---
id: 533
slug: fold-teammate-fixups
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 533 — Close takes a teammate's fixups on a change's pull request into its commit · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

A **fixup** here is a commit on the change's remote branch, on top of what close last pushed, that
close didn't push. Unless a line says otherwise, the tests are new ones in
`tests/test_pull_request.py`, on its bare remote, its second clone (`_teammate()`,
`_push_theirs()`) and the fake `gh`.

Nits taken in: none

R1. **A yes folds the fixups.** With two fixups on a proposed change's remote branch, the run that
carries the question's key leaves that branch as the base, the change's commit, then its `Close`.
The change's commit holds both fixups' files. The local branch is at that commit with a clean
worktree, the record's `pushed` and `close` are the remote's tip, and the same pull request is
still the only one, its title and body unchanged. The test fails if a fixup's commit, or a second
change commit, is on the remote branch.

R2. **The question names every fixup first.** `close --check` gives `asks: true`, even though the
proposal's yes covers other later runs. Its `question` names each fixup as `<author>: <subject>`,
oldest first, and says that none was gated or reviewed here. Its `fold` key holds the remote's tip
and each commit's sha, author, subject and paths. `--check` still writes nothing, with the fixups
not fetched yet: the test compares `_state()` (refs, object count, record, `FETCH_HEAD`, trees)
before and after.

R3. **Nothing is folded without that yes, or beyond it.** A run with no `--approved`, with the key
of an earlier question, or with a key given before another fixup arrived exits 1. It lists the
fixups, says to close again, and leaves the remote, the local branch and the record as they were.
The next `--check` names every fixup, the new one included. One test, over the three cases.

R4. **A fixup that arrives during the run is never lost.** With one pushed between the run's fetch
and its push, the lease refuses, the remote keeps the teammate's tip, and the report lists the new
commit. The next question names only that commit, and after its yes the change's commit holds all
of them.

R5. **A diverged branch is refused as today.** With the remote branch amended, rebased or reset by
somebody else, `--check` and the run both exit 1 with today's list, its "never overwrites" and its
way on, and the remote is unchanged. The same holds when any new commit is a merge, such as the one
GitHub's *Update branch* button makes. One parametrized test.

R6. **A fixup under `.sdlc/work/` is refused.** A new commit that touches the change's folder, the
register or another change's folder is refused the same way, naming the path, even when a later
fixup reverts it. One parametrized test.

R7. **The change's commit keeps its message and credits each author.** The folded commit keeps the
change's author, author date and message, every `Sdlc-*` trailer included, and adds one
`Co-authored-by: <name> <email>` for each fixup author. An author is credited once, by email
whatever its case, and never when it is the change's own author or already credited. A `portable`
test of the pure function covers a message with a trailer block, one without, and a repeat; the
fold test reads the trailers back with `metrics.parse_trailers()`.

R8. **No credit line names an agent.** A fixup authored by an address or name in the module's list
of agents (`noreply@anthropic.com`, any `[bot]`, `cursoragent@cursor.com`) is folded with no credit
line, and the report's `folded` entry says `credited: false`. A `portable` test covers each kind.

R9. **A moved base and fixups take one run.** With the base branch moved too, one yes gives a
branch on the new base holding the fixups. When the rebase or the fold conflicts, the run exits 1
naming the files, and the change's branch, the remote and the pull request are as they were. One
test for each outcome.

R10. **A change shipped again and fixups take one run.** With a new local commit and a fixup in
different files, one question names both, and the pushed branch holds both. The `Close` is measured
again, as for any change shipped again.

R11. **Any stop can be rerun.** A run killed before or after the branch moves, the record's write,
the push, or the pull request's update then finishes with one `Close`, each fixup's content once
and each credit line once. Once the record holds the fold, a rerun asks nothing more for it. One
parametrized test, in the shape of `test_a_rerun_resumes_from_any_stop`.

R12. **What reads history still finds the change.** When only fixups arrived, the new `Close` keeps
the first one's measured trailers and author date, and its `commits=` counts as before. After a
rebase merge, close finishes the change, `closed_changes()` lists it once, and `change_paths()`
includes a file only a fixup touched. One test, from proposal to finish.

R13. **The preview names what the fold takes off the disk.** The question's preview lists each
fixup with its paths, and each file a fixup deletes as `Deleted from the main checkout (removed):
<path>`; the report's `deletes` holds it too. A test has a fixup delete a tracked file.

R14. **No new proposal state.** `PROPOSAL_LIFECYCLE`'s states and moves are unchanged, and a
foldable fixup reads as `stale`. `tests/test_proposal_lifecycle.py` gets that as a third way to be
`stale`, and its move and reader tests pass on it.

R15. **The push rule holds.** `test_only_the_named_steps_push` and
`test_the_push_guard_reaches_closing_py` pass unedited: `_push_change()` is still the one forced
push and `_propose()` its one caller.

R16. **`land = "local"` is as today.** `test_a_local_close_stays_local`, `tests/test_adoption.py`
and `tests/test_archive.py` pass unedited.

R17. **The docs say what happens now.** A `checks.md` section passes only when
`docs/REFERENCE.md` no longer says a teammate's commits "aren't taken up", and
`skills/close/pull-request.md` and `docs/REFERENCE.md` both name the fold and `Co-authored-by`.

## Design

**What was checked in the code.**

- Fixups sit on top of the `Close` commit, whose tree lacks the change's folder and holds the
  register's edits. They can't be squashed into the commit below it as they are.
- `_check_pr()` neither fetches nor writes, and a test holds it to that, so today it can't name an
  unfetched commit.
- `_propose()` is the only caller allowed to push the branch. `_wait()` is not.
- Git 2.40 is already required, for `merge-tree --write-tree --merge-base`.
- Close runs no gate and no acceptance check today, not even after a refresh that rebases.

**Reading the fixups.** A new `_read_fixups()` runs in `_close_pr()` after `_read_base()`, only for
an open pull request with something pushed. It reads the remote tip with `_remote_tip()`. It then
takes as its starting point the first of the record's `close`, then `folded` (or `pushed` when no
fold is recorded), that the tip descends from.

- The tip is one of those commits: there is nothing to fold.
- The tip descends from none: diverged, refused.
- Otherwise it lists every commit since, each with its paths (`git log --no-renames --name-only
  -z`). A merge, or a path under `work_rel()`, is refused.
- What is left goes on `c.fold`: the tip, the starting point and the commits.

The paths are read commit by commit, not from the net diff, so a touch that was later reverted is
still seen.

**`--check` reads them without writing here.** The fetch's objects go to a temporary directory:
`GIT_OBJECT_DIRECTORY` points there, `GIT_ALTERNATE_OBJECT_DIRECTORIES` points at the repo's own
objects, and the fetch has `--no-write-fetch-head --no-tags --refmap=`. The log and the deletions
are read with the same environment, and the directory then goes. The run itself fetches as
`_foreign_commits()` does today. The override tables in `tests/test_modules.py` gain rows for this.

**State.** `moved` in `_close_pr()` is also true when `c.fold` is set, so a waiting change with
foldable fixups reads as `stale` and goes to `_propose()`. A refused branch leaves the state as it
was, and `_wait()` or `_propose()` refuses as today. The comments on `PROPOSAL_LIFECYCLE` and the
paragraph in `docs/PROCESS.md` say that a teammate's commits are a third cause of `stale`.
`status` and the board read the record alone, so they don't show fixups until close runs.

**The yes.** `_question()` gains a `fold` step, worded in the script: fold these commits into the
change's own, none gated or reviewed here, push with a lease, update the pull request, then today's
later steps. When the change was also shipped again, it says so. `approves` hashes the two commands
and, when there is a fold, the remote's tip under `fold`; one sha fixes every commit named. With no
fold the hash is what it is today. `_propose()` refuses before any write unless the key matches.
`_covered()` is false whenever a fold is pending, and `approved` in the record still holds only the
commands, so a fold's yes never covers a later one.

**The fold.** It runs in `_make_proposal()`, under `_main_lock()`, after `_rebased()`:

1. The tree is `git merge-tree --write-tree --merge-base=<starting point> <change's commit>
   <remote tip>`. The change's folder and unedited register survive because only the change's side
   differs there. With no re-ship and no moved base, no conflict is possible.
2. A conflict puts the branch back to where the run found it with `reset --keep`, and refuses.
3. The commit is made by `commit-tree` on the change's commit's parent, with that commit's author,
   author date and message plus the credit lines (`_credited()`, a pure function). A tree and
   message that already match keep the commit there is.
4. `git reset -q --keep` moves the branch in its worktree, and refuses if work there would be lost.
5. `_pr_commit()` makes the `Close`, as after a refresh.
6. One `_save()` records `commit`, `close` and `folded`, the remote tip just taken in.

The lease then names `folded`. After the push, `_save()` sets `pushed` and clears `folded`. `done`
gains `fold`, and the report gains `folded`.

**Why that order.** The branch moves before the record says so. A stop between them leaves the
fixups looking new: the next run asks again, and folding the same content twice changes nothing. In
the other order, a stop would leave a record claiming fixups the branch lacks, and the next push
would drop them. The one cost is that a rerun from that point measures the change again, as if it
had been shipped again.

**A change with several commits.** The fixups go into the newest, the one directly under the
`Close`, and the number of commits stays the same.

**The refusals.** `_foreign_commits()` words two cases. Foldable fixups get the list and "close
again, and it asks to fold them", never the forced-push command. Everything else keeps today's text
and way on, with the reason in front: rewritten, a merge, or the path under `.sdlc/work/`. A branch
that was never proposed is refused exactly as today.

**What it leaves alone.** A dropped change withdraws its pull request as today and folds nothing.
The pull request's text isn't sent again, since no fixup can change the intent or the findings. A
teammate's clone still holds the original commits, so `docs/REFERENCE.md` tells them to take the
branch again after a fold.

**A race it doesn't close.** Auto-merge can stay on when somebody with write access pushes, so
GitHub may merge the branch, fixups included, before close folds them. Close then refuses the shape,
as it does today. `docs/REFERENCE.md` says so under its limits, and names the GitHub rule that
dismisses approvals on a new push.

**Files.** `scripts/closing.py`; comments and help text in `scripts/sdlc.py` (`PROPOSALS`,
`--approved`) and `scripts/run_records.py`; `skills/close/pull-request.md`; `docs/REFERENCE.md`,
`docs/PROCESS.md`, `AGENTS.md`; `tests/test_pull_request.py`, `tests/test_proposal_lifecycle.py`,
`tests/test_modules.py`.

## Contracts touched

**One constraint in the intent can't hold in full.** It says the existing close tests pass
unchanged. The second half of `test_a_commit_close_didn_t_push_is_never_overwritten` pushes a plain
fixup onto a waiting change and expects a refusal, from `--check` too. That is the behaviour this
change replaces. That half is rewritten to use a diverged branch and keeps its "never overwrites"
assertion; the first half, on a branch never proposed, stays. The other edits to existing tests add
cases or table rows and weaken no assertion.

**A documented promise changes, as the intent asks.** `docs/REFERENCE.md` says a commit somebody
else pushed is "refused, listed and never overwritten", and `pull-request.md` says nothing
overwrites it. After this, a yes that names a commit lets close replace it on the remote, once its
content is in the change's commit. Without that yes, both sentences still hold.

- **Only the named steps push.** No new push and no new caller. The lease names the tip that was
  fetched, folded and approved.
- **Every git step refuses when something would be lost.** The branch moves by `reset --keep`,
  after a clean-worktree check. The new commit's tree is the old one's plus the fixups.
- **`_main_lock()`.** The fold and its record are written under it; the push stays outside, as now.
- **Nothing public names the agent.** R8 holds the credit lines to it.
- **One change commit, then its `Close`.** `closed_changes()`, `_change_base()` and
  `Sdlc-LandedVia` read the same shape as before.
- **Never a merge of the base into the branch.** A merge commit among the fixups is refused, since
  folding one would put other changes' work into this commit.
- **The register never rides on a change's branch.** R6 refuses it.
- **Writes before a WAIT.** None is added: `--check` writes nothing in the repo.
- **One WAIT, worded by the script.** `SKILL.md` keeps its one heading, and `pull-request.md` words
  no question.
- **`[review] sensitive`.** `scripts/closing.py` is on it, so ship reviews this in depth.

## Alternatives rejected

- **Better wording on today's refusal (the subtraction).** It would still leave the person four
  steps and a forced push typed by hand, which is the problem.
- **Leaving the fixups on top, with a new `Close` after them.** Nothing would be rewritten, but the
  branch would hold two `Close` commits, and a rebase merge would put both on the base branch.
- **Asking the teammate, or GitHub, to squash.** A squash merge takes the `Close` with it, and
  nothing then counts the change.
- **Cherry-picking in the worktree, then squashing.** A conflict would leave the worktree part way,
  and each pick can run the host's hooks. `merge-tree` touches nothing until the result is known.
- **Letting `--check` fetch into the repo.** Simpler, but it breaks a documented promise that a
  test holds. A first run that only fetches would cost the person a second round.
- **Reading the commits from GitHub.** It needs a new tracker method for something git can read.
- **A `fixups` state in the lifecycle.** Every reader would need a case for it, to say what `stale`
  already says: run close to bring it up to date.
- **Listing the fixups in the commit's body.** GitHub credits an author from `Co-authored-by:`, and
  not from prose.
- **Copying the fixups' own `Co-authored-by:` lines.** They are free text that may name an agent.
  Only each commit's author is credited.
- **Folding a fixup that edits the change's folder.** The spec and review records are what was
  approved here, and the `Close` commit removes that folder, so such a commit is a conflict by
  construction.
- **Running the gate or the acceptance checks before the push.** Close runs neither today, even
  after a rebase, and an acceptance check needs a person's prompt. The pull request's own checks run
  on the pushed branch, and the question says nothing was gated here.

## Verification

Run without a person:

- `uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q`: all
  pass, the new fold tests among them.
- `uv run --group dev pytest tests/test_modules.py tests/test_skills.py tests/test_adoption.py
  tests/test_archive.py -q`: all pass, with the two push tests unedited.
- `uv run --group dev pytest -q -m portable`: the credit-line tests are in the run.
- `./check.sh`: green in full.
- `sdlc.py accept NNN`: the docs check passes.

The person's, never a requirement's check:

- On a scratch GitHub repo with `[git] land = "pr"`, propose a change, push a fixup from a second
  account, and close. The question names the fixup, the pull request then shows two commits, and
  GitHub shows the second account as co-author.
- `sdlc.py run-cases` for the close skill, a paid run, since `pull-request.md` changes.

Boundaries:

- **Always:** name every commit before folding it; push with a lease on the exact tip that was
  named; leave the remote alone on any refusal.
- **Asks first:** each fold, every time, whatever an earlier yes covered.
- **Never:** overwrite a diverged branch; fold a merge or anything under `.sdlc/work/`; credit an
  agent; merge, approve or change a setting on GitHub.

