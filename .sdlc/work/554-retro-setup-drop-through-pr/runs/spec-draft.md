---
id: 554
slug: retro-setup-drop-through-pr
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 554 — The retrospective, setup's commit and a drop's record go through a pull request · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

"The record" below is what a retrospective or a setup refresh proposes. "PR mode" is
`[git] land = "pr"` as the base branch's own config holds it. A drop in PR mode proposes nothing: its
closed issue is its record (R21 to R23). New tests go in `tests/test_record_pull_request.py` and
`tests/test_record_lifecycle.py`, on the bare remote and fake `gh` that `tests/test_pull_request.py`
already has.

**Local landing**

- R1. With `land` `"local"` and nothing proposed, `retro-commit`, `setup-commit` and a drop's
  `close` make the commits they make today: same tree, message and parents. They read no remote for
  it, call no tracker for it and write no record file. The existing tests of the three pass with
  their assertions unedited, and a new test fails if a run leaves `sdlc-records.json` or if either
  commit command runs `ls-remote`, `fetch` or `gh`.

**Proposing a retrospective or a setup refresh**

- R2. In PR mode each command pushes its commit to a branch of its own and opens one pull request
  into the base branch, with auto-merge by rebase asked for. The local base branch doesn't move, and
  nothing pushes the remote's. A test per kind fails if either base ref changes or a second pull
  request opens.
- R3. The branch is `sdlc-retro-<YYYY-MM-DD>-<7 hex>` or `sdlc-setup-<7 hex>`, the hex being the
  start of the first commit made for it. A test with two clones, each proposing a retrospective on
  the same day, fails if they share a branch or if either push is refused.
- R4. `_push_change()` accepts a change's own branch, `sdlc-release` and those two shapes, always
  with a lease naming the commit expected there. A test fails if it takes the base branch, `HEAD`,
  `sdlc-retro`, `sdlc-setup-x/y` or `sdlc-release-2`. `test_only_the_named_steps_push` names the new
  callers and fails on any other.
- R5. After a record is proposed, the main checkout is as `HEAD` has it for every path the commit
  holds: edits put back, new files gone, a deleted template override restored. Any other uncommitted
  file is untouched. The commit is held by `refs/sdlc/proposed/<branch>` and the record is saved
  before a file is put back. A test stops the run at each step and fails if the approved text is ever
  in neither the checkout nor that ref.
- R6. Each command refuses before it writes anything when the local base branch has commits the
  remote lacks, the repo doesn't allow rebase merging, the tracker opens no pull requests, there is
  no remote, or GitHub can't be read. A test per refusal fails if a file, ref or record changed.

**The record, the question and reruns**

- R7. `sdlc-records.json` in the git common dir holds each record in flight, under `retro` or
  `setup`, written under `_main_lock()` by temp file and replace. A run stopped after the commit, the
  record, the push or the pull request goes on from there on the next run. A test over each stop
  fails if a rerun makes a second pull request or commit.
- R8. `run_records.py` declares `RETRO_RECORD_LIFECYCLE` and `SETUP_RECORD_LIFECYCLE`, each with the
  states `proposed`, `stale`, `merged` and `closed` and the guards `begins`, `refreshes` and
  `finishes`. The code reads those guards and holds no list of its own.
  `tests/test_record_lifecycle.py` and `tests/test_lifecycles.py` fail on a move, state or reader the
  tables don't declare, and on a missing diagram in `docs/PROCESS.md`.
- R9. `retro-commit --check` and `setup-commit --check` print `land`, `state`, `asks`, `question`,
  `preview` and `approves`, and write and fetch nothing. Before a record is first proposed, when its
  files aren't written yet, `commits` holds the clause that skill's own question takes word for word.
  A test fails if a ref, file or object is written, or if a clause leaves out the push, the pull
  request, a later leased push, the fast-forward or the deletion of the record's branch.
- R10. The run after a yes takes `--approved <key>`. The key covers the kind, the subject, the base
  branch and the remote. While those stand, every later run of the record has `asks` `false`. A test
  changes each in turn and fails if the next `--check` doesn't ask, or if a run no yes covers goes
  ahead.
- R11. While a record is proposed, a second one of its kind on the same machine is refused before it
  writes, naming the pull request. Once that is closed unmerged, the next run begins afresh and asks.
  The closed one's commit stays under its ref, which the question names, and its remote branch is
  deleted only if it still holds that commit. A test fails if a second record starts, if the old
  commit is unreachable, or if a branch somebody else pushed to is deleted.
- R12. A record in flight finishes through its pull request even after the key goes back to
  `"local"`. A test flips the key while each kind waits and fails if a local commit is made.

**While it waits**

- R13. When the base branch has moved, the next run makes the commit again on the remote's tip,
  keeping its message and author date, and pushes it with a lease. A conflict outside the register
  changes nothing and names the files. Commits somebody else pushed to the branch are listed and
  never overwritten. A test covers a clean replay, a conflict and a foreign commit.
- R14. A retrospective's register edits are replayed by entry onto the newer register. Its new
  entries are appended, and its `Priority:` and `Theme:` lines are set on entries still there. An
  entry that has since left is reported under `rerank_gone`. A new entry whose id was taken
  meanwhile gets the next free one, changed also in the lines this retrospective added to its other
  files, and reported under `renumbered`. A test lands an entry with the same id while one waits and
  fails if either entry is lost, one id names two entries, or the direction doc names the wrong one.
- R15. When another `Retrospective` commit lands while one waits, the run refuses to replay. It names
  the other by date and author, says it counted the same window, and gives the way on: close this
  pull request, and `/sdlc:retro` starts from the merged one, with this one's text still at its ref.
  A test fails if the run pushes.

**Finishing**

- R16. Once GitHub has merged the pull request, the next run fast-forwards the local base branch to
  the remote's, deletes the record's branch there unless GitHub did, and removes the record. It makes
  no commit. A test fails if a commit is made or if a branch with a foreign commit is deleted.
- R17. When the merge left no commit of the record's exact subject on the base branch's first-parent
  line (a squash or a merge commit), the run still finishes and says under `uncounted` what won't be
  counted. A test merges each kind by squash and fails if the run refuses for good or stays silent.

**The retrospective's window**

- R18. A retrospective proposed through a pull request carries `Sdlc-Counted: <full sha>`, the base
  commit its figures were counted to. Each reader of a retrospective's window starts there, and at
  the commit itself when it has no such line. A test lands a change between the proposal and the
  merge and fails if the next `retro` leaves it out, or counts one landed before the proposal.
- R19. When two merged retrospectives counted the same window, the next window starts at the furthest
  commit either counted to, and the "previous window" figures skip the repeat. `retro` run in two
  clones of the same base branch gives the same `since` and `changes`. A test fails on a change
  counted twice, one missed, or clones that differ.
- R20. `retro-commit --check` lists under `others` each open pull request from a teammate's
  `sdlc-retro-*` branch, with its number and link. An open one bounds no window until it merges. A
  test fails if it is unlisted or if it moves `since`.

**A drop in PR mode**

- R21. Closing a dropped change makes no commit on any branch, pushes nothing and opens no pull
  request. It withdraws the change's own pull request if one is open, then archives the change to its
  issue, `## Dropped` reason included, and closes that as not planned. If the issue can't be written
  or read back, it stops there with the worktree and branch in place. A test fails if a ref on the
  remote or the base branch moves, if the issue lacks the reason, or if anything is removed after a
  failed archive.
- R22. Only once the issue has read back does close keep the branch's last commit under
  `refs/sdlc/dropped/<NNN-slug>`, then remove the worktree, then the branch, then run the cleanup the
  yes named. It never uses `-D` or `--force`. A test stops it after each step and fails if that
  commit is ever unreachable, if a rerun that still finds the worktree doesn't finish, or if a rerun
  posts to the issue twice.
- R23. The clone that dropped the change treats a name under `refs/sdlc/dropped/` as ended: `status`
  doesn't list its branch as open on the remote, `checkout` refuses it, and neither `vet` nor `retro`
  says a `reworks:` line naming it names no change. The retrospective doesn't count it, and in PR
  mode lists dropped changes under `unmeasured` instead of leaving a silent zero. A test fails on
  each.

**What is shown**

- R24. `status` says what each record in flight waits on and the command that moves it on. A
  retrospective's line replaces "Retro due", and a setup's replaces the setup nudge, which the update
  hook repeats. `readiness` gives a setup's as `proposal`. All are read from the record alone. A test
  fails if `status` still says a proposed retrospective is due.
- R25. The retro, setup, close and drop skills each keep one WAIT and take the script's clause or
  question word for word. Retro and setup each name a `pull-request.md` side file that holds this
  way's steps, and look for a record in flight before they draft anything. In PR mode the drop and
  close questions name the issue and the ref kept, and no `Drop` commit. `tests/test_skills.py` fails
  otherwise.
- R26. *Its limits* in `docs/REFERENCE.md` names neither setup, a retrospective nor a `Drop`, and
  still names `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage`. The new way, `Sdlc-Counted` and what a
  drop keeps, and where, are described there. Check: a `checks.md` section, *Its limits*.
- R27. `pr-check` names none of the three, whatever the repo holds. Check: a `checks.md` section,
  *pr-check*, that runs it in a scratch repo.

## Design

### What the code does today

Checked in this checkout:

- `retro-commit` and `setup-commit` stage and commit in the main checkout. Neither calls the tracker
  or a remote.
- `_through_pr()` returns false for a dropped change that was never proposed, so `_close_here()`
  records it as a local merge. It also pushes the base branch when `[git] push` names close.
- The tracker's `archive()` already puts every artifact on a dropped change's issue, closes it as not
  planned, sends the issues on its `closes:` line back to triage, and reads the result back.
- `_base_land()` reads the key from the base branch's config. A repo's first setup has no config
  there, so it always commits locally. Only a refresh ever goes through a pull request.
- PR mode requires the GitHub tracker and its issue numbers, so there is no change counter to carry
  and every dropped change has an issue.

### One path for two kinds

A `_RecordPr` class and its steps go in `scripts/closing.py`, beside the release's, because every
push lives there and `[review] sensitive` names the file. It has the attribute names the shared
readers ask for, so these are reused as they are: `_read_base()`, `_remote_tip()`, `_local_ahead()`,
`_others_commits()`, `_no_rebase_merge()`, `_move_base()`, `_replayed()`, `_seen()`,
`_commands_key()` and the tracker's `propose()` and `proposal()`.

| Kind | Entry point | What it supplies |
|---|---|---|
| retro | `cmd_retro_commit()` | the changed paths and report, the subject, `Sdlc-Counted` |
| setup | `cmd_setup_commit()` | the named paths that differ, the subject |

One run refuses what it must, reads the pull request, fetches the base branch, works out the state
and then proposes, replays, waits or finishes. The release's own functions don't change.

### Making the commit

Every refusal the command has today still runs first. The commit is then built from the checkout's
files in an index of its own on `HEAD`, as `_release_commit()` does. The ref and the record are
written, the insights and experience drafts removed, and the files put back. If the remote's base is
ahead of `HEAD`, the same run replays the commit before it pushes, so a retrospective drafted over an
hour isn't refused for a teammate's landing.

A setup replays by git's three-way merge of its one commit. A retrospective does too, but for the
register, where two appends at the end of the file always conflict as text, so it goes by entry
(R14).

Pull request text quotes closing keywords as `_pr_text()` does, so a report that says "fixes #12"
closes nothing.

### The retrospective's boundary

The boundary is the merged `Retrospective` commit, found by its subject as now. But GitHub puts that
commit after everything that landed while it waited, and a window starting at it would leave those
changes out of every retrospective. `Sdlc-Counted` closes that gap: it survives a rebase, and it
names a commit every clone of the base branch holds.

`retrospectives()` gives each row its `counted` commit when that differs from its `sha`. Ranges
(closed and dropped changes, release tags, workarounds, the previous window, the bug rates, the
surface walk and `.sdlc/function-heat.py`) start from `counted`. Reads of what the last retrospective
wrote (its report, the docs and register as it left them) stay on `sha`.

A replay leaves the figures and `Sdlc-Counted` as they were approved. What landed since is the next
retrospective's.

### A drop

Close takes this way when the base branch's key is `"pr"` and the base branch holds no `Drop` commit
for the branch's tip; one recorded before this change finishes as it does today. It is one run
behind one yes, with no record in `sdlc-records.json` and nothing to finish later:

1. Withdraw the change's own pull request, as `_close_dropped()` does now. One that merged is still
   refused, since the change landed.
2. Archive to the issue. With no tracker to reach, close refuses here, where a local drop goes on:
   the issue is the only record there will be.
3. Keep the branch's tip under `refs/sdlc/dropped/<NNN-slug>`.
4. Remove the worktree. Then move the branch to the base branch's tip, only if it is still at the
   commit just kept, so `git branch -d` accepts it, as `--unrecorded` does now.
5. Run the cleanup, if the yes named one. The base branch isn't pushed, whatever `[git] push` says.

Commits only the local base branch has don't stop a drop, since it never touches that branch.

`measure` is left out: its numbers live on a `Close` or `Drop` commit, and there is none. The kept ref
is in one clone alone, so the retrospective never counts from it, or two clones would give different
figures. Counting these drops waits for 2026-12-24-20, which reads issue events.

A branch close pushed earlier for the change stays on the remote, as it does today. Another clone's
`status` goes on listing it until somebody deletes it, which close's report and `docs/REFERENCE.md`
say.

### The skills

- **Retro.** Step 0 also runs `retro-commit --check`. With a record in flight the skill reads its
  side file, takes that record one step on and stops, before any figures or drafts. It shows
  `others`, and `behind` when the local base should be pulled first. Its WAIT puts `commits` in place
  of `then commit both as …`.
- **Setup.** `readiness`'s `proposal` is read before `complete`. In PR mode Step 5 runs `record`,
  `readiness` and `vet` first and `setup-commit` last, since the files leave the checkout once
  proposed. The report says they come back when the pull request has merged and setup has run again.
- **Drop and close.** `drop --check` and `close --check` give the words for what is kept, in place of
  the `Drop` commit's clause.

### Boundaries

- **Always:** a lease on every push, a yes before the first proposal, one record of each kind at a
  time, and the approved text held by a ref until it has merged.
- **Asks first:** a new record after a closed one, or anything the last yes didn't name.
- **Never:** merges, approves or reviews a pull request; pushes the base branch in this mode; puts a
  register edit on a change's branch; removes a dropped change before its issue has read back; or
  lets the factory land this way.

Out of scope: counting PR-mode drops (2026-12-24-20), the register commits of idea, bug and triage
(2026-12-24-18), the factory (2026-12-24-24), what `pr-check` adds for a repo switching from solo
(2026-12-24-23), and uninstall's commit, which a person makes by hand.

## Contracts touched

**These change, and approving this spec approves the edits to `AGENTS.md`:**

- **Only the named steps push.** `_push_change()` is the one forced push, today for a change's branch
  and `sdlc-release`. It gains two branch shapes and the record's own callers. The lease, the refusal
  of the base branch and the two-push limit stay.
- **`setup-commit` never pushes, and commits on the base branch.** In PR mode it pushes its own
  branch and commits nothing on the base branch. What it may write is still `setup_writable()`'s.
- **Close records a drop on the base branch as a `Drop` merge** (*Dropping*). In PR mode it records
  it on the issue alone and keeps the branch's tip under a local ref. `dropped_changes()` doesn't see
  such a drop.

**The design stays inside these:**

- **`.sdlc/REVIEW.md`'s dropped-branch rule, which isn't edited.** It guards against deleting a
  dropped branch before its `Drop` commit makes its commits reachable. That holds as written for
  every drop that makes one. A PR-mode drop makes none, and meets the rule's purpose by its ref: the
  commits are reachable before the branch goes (R22).
- **Only `cmd_retro_commit` writes the boundary.** It still makes the commit; GitHub only rebases it.
  `Sdlc-Counted` is a new line, and a retrospective without one is read as today.
- **One WAIT for each writing skill.** Every finishing run is covered by the yes that named it.
- **The register never rides on a change's branch.** A retrospective's edits ride whole on its own.
- **Lifecycle tables declare every state and guard.** Two are added; none is changed.
- **No git call names `main`.** The base branch is `git.base` throughout.
- **Close never uses a destructive flag.** The branch goes by `-d`, after its commit has its ref.
- **`--check` writes nothing**, so no write before a WAIT is added.
- **Nothing public names the agent.** Pull request text comes from the script and the approved files.

## Alternatives rejected

- **Removing the commits instead.** For a drop, this is what was chosen: its issue already holds the
  whole folder and the reason. For the other two it doesn't work: the next window and the setup
  record are read from the commits, so they must reach the base branch.
- **A pull request for a drop.** A teammate would have to approve a record that changes no files, and
  the worktree would wait for it. A `Drop` merge can't go that way at all, since a rebase merge
  replays the dropped branch's commits and would land the code being dropped.
- **Counting drops from the kept refs until 2026-12-24-20.** Each clone holds only its own, so two
  retrospectives of one window would disagree.
- **One branch name for each kind,** as `sdlc-release` is. Two teammates' retrospectives would then
  fight over one branch, and the second would be refused as somebody else's commit.
- **Starting the window at the merged commit alone.** It is what the intent's words suggest, and it
  loses whatever landed while the retrospective waited.
- **Counting the figures again on each replay.** The report would then differ from the one approved,
  under insights written about other numbers.
- **Leaving the files uncommitted in the checkout until the merge.** Every close and release refuses
  a main checkout with uncommitted changes, so one waiting retrospective would block all landing.
- **Two separate implementations.** They would differ only in what goes into the commit, and a fix to
  one would miss the other.
- **Moving the release onto the new path.** It works, it holds plan and tag rules the others don't
  need, and rewriting it risks what already lands.

## Verification

```bash
uv run --group dev pytest tests/test_record_pull_request.py tests/test_record_lifecycle.py -q
uv run --group dev pytest tests/test_retro.py tests/test_pull_request.py tests/test_release_pull_request.py tests/test_archive.py tests/test_skills.py tests/test_modules.py tests/test_lifecycles.py -q
./check.sh
```

Healthy output is every test passing, `check.sh` exiting 0, and `sdlc.py accept` passing both
`checks.md` sections.

**The person's, since each needs a real GitHub repo or a paid run:**

- In a scratch repo with `land = "pr"` and a protected base branch, take a retrospective and a setup
  refresh from proposal to finish. Each should leave its commit on the base branch and the checkout
  clean.
- In the same repo, drop a change. Its issue should be closed as not planned with the reason on it,
  the base branch unmoved, and `git log refs/sdlc/dropped/<NNN-slug>` should show its commits.
- `sdlc.py run-cases` for the retro, setup, close and drop skills' cases, where they have them.

