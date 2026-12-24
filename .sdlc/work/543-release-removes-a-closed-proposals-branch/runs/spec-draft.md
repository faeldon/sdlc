---
id: 543
slug: release-removes-a-closed-proposals-branch
kind: spec
created: 2026-12-23
updated: 2026-12-23
---

# 543 — Release removes the sdlc-release branch a closed pull request left behind · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-23-6

Each test is in `tests/test_release_pull_request.py` unless another file is named, and runs against
its bare remote and fake `gh`. "Closed release" means a proposed release whose pull request was
closed unmerged, with `[git] land` back at `local` on the base branch.

**The deletion**

- **R1.** For a closed release, `release --check` reports `leftover`, and a run given its key as
  `--approved` makes the local release and deletes `sdlc-release` from the remote. The test asserts
  the tag, no branch on the remote, `delete branch` in `done`, and no record or
  `refs/sdlc/proposed/sdlc-release` ref left. It fails if the branch is still there.
- **R2.** The deletion's lease names the commit release pushed. When someone pushes to
  `sdlc-release` between the question and the deletion, the branch stays at their commit, the
  release is still made (exit 0), and `branch_left` lists their commit. One test case pushes before
  `--check`; the other pushes after it, just before the deletion.
- **R3.** Nothing is deleted without a yes that named it. A run with no `--approved`, or with
  another key, makes the release, leaves the branch and says so in `branch_left`. The test fails if
  the branch is gone.
- **R4.** The deletion follows `git.push`. When that doesn't name `release`, `leftover.deletes` is
  null, `leftover.why` gives the reason, and a run pushes nothing even with a key. The test compares
  every ref on the remote before and after.
- **R5.** Whenever the branch is left, `branch_left` holds why and one command that removes the
  branch. Cases: no yes, `git.push` off, a remote that refuses deletions, someone else's commit. The
  test runs each printed command and asserts the branch is gone. For a remote that refuses
  deletions, it allows them first.
- **R6.** A leftover never stops or fails the local release. With the branch already gone, there is
  no `leftover` and no `branch_left`. With the branch unreadable, the release is made and
  `branch_left` says it couldn't be read.
- **R7.** `--check` on a closed release writes nothing: the test compares refs, objects, record and
  files here, and the remote's refs, before and after. A local release with nothing in flight
  still never reads the remote or a pull request, and has no `leftover`:
  `test_a_local_release_is_as_it_was` holds it.
- **R8.** Only a pull request GitHub says is closed has its branch deleted. For a record with no
  pull request number (a first run that stopped early), `leftover.deletes` is null and the branch is
  left and reported. The test stops a proposal after its push, sets the key to `local` and releases.

**The next proposal**

- **R9.** After a closed release is made locally, the next release through a pull request doesn't
  stop on the commit release itself pushed, whether the branch was deleted or left. The test covers
  both, sets the key back to `pr`, lands another change and proposes. It asserts exit 0, one new
  open pull request and the new commit on `sdlc-release`.
- **R10.** When that proposal would replace a leftover commit, its question names the commit: "in
  place of `<short sha>`, which an earlier release left there". With no leftover, the question is
  word for word what it was, which `test_check_writes_nothing_and_words_each_question` holds.
- **R11.** A commit release didn't push still stops the next proposal, listed, after a closed
  release as before one. The test pushes a teammate's commit on top of the leftover and asserts the
  refusal names it and the remote's branch hasn't moved.

**What asks and who pushes**

- **R12.** The release skill's local question carries the script's `leftover.deletes` words and
  shows them in the yes option's preview. It passes `leftover.approves` as `--approved` only after
  that yes, and reports `branch_left`. A test in `tests/test_skills.py` pins those names in Steps 1
  to 4 and that there is still one `WAIT` heading.
- **R13.** `_push_change()` keeps exactly its three callers, and `_drop_release_branch()` is called
  only by `_finish_release()` and the new `_leave_proposal()`, which reads `_push_plan()`. This
  extends `test_only_the_named_steps_push` in `tests/test_skills.py`.
- **R14.** The docs say what is now true: AGENTS.md's *Only the named steps push*, REFERENCE.md's
  *Through a pull request* and `closing.py`'s docstring. A `checks.md` section, *The docs name the
  deletion*, greps each. `test_agents_md_architecture_stays_a_map` holds the 400-line cap.

**The nit**

- **R15.** (2026-12-23-6) When a release through a pull request fails after `after_bump` created and
  staged a new file, that file is removed as the rest is put back, so a rerun isn't refused for it.
  Cases: `after_bump`, `prepare` and the commit failing, and the stray-file refusal. Each asserts
  the file is gone and the rerun proposes once the cause is fixed. The `lock.txt` cleanup by hand in
  `test_a_stray_file_after_bump_stages_is_never_taken` goes.
- **R16.** R15 never removes a file that may be the person's. One untracked before the release
  stays, and so does one git ignores that the command force-staged. A failed local release still
  leaves such files, which
  `test_a_failed_after_bump_leaves_a_new_file_it_staged_untracked` (`tests/test_release.py`) holds.

## Design

### Where the deletion happens

It happens in the local release that follows the closed pull request, while the record still says
what release pushed. `cmd_release()` already goes through `closing._release_pr()` there, because a
record exists. That function reads the pull request, finds it closed with the key at `local`, and
returns None.

**1. Reading the leftover.** Just before returning None, `_release_pr()` sets `r.leftover` with a
new `_release_leftover(r)`. It calls `_release_foreign(r)`, whose `ls-remote` is a read, so
`--check` stays read-only. With no branch on the remote it is None. Otherwise it is a dict:

| Key | Value |
|---|---|
| `branch`, `remote`, `sha`, `number` | what is there and which pull request left it |
| `deletes` | the words for the question, or null when nothing will be deleted |
| `why` | why nothing will be deleted, or null |
| `command` | the command that removes the branch, or null when it couldn't be read |
| `approves` | the key a yes gives back, or null with `deletes` |

`deletes` reads "delete sdlc-release from origin, where #12, closed without merging, left it". It is
set only when all three hold:

- the tip is release's own commit;
- the record has a pull request number, which at this point means GitHub said it is closed;
- `_push_plan(…, "release")` is on.

`approves` is `_commands_key()` over the branch, remote, commit and number. It sits inside
`leftover`, so a local report gains one key and none of the pull request's.

**2. Reporting it.** `cmd_release()` puts `r.leftover` in the local report. With `--check` and
`deletes` set, `skipped` also lists `delete branch (--check)`.

**3. Acting on it.** Once the tag is made, where `cmd_release()` calls `_forget_release()` today, it
calls a new `closing._leave_proposal(r, report)`, which:

1. calls `_drop_release_branch(r)` when `r.asked` equals `leftover.approves`. That function reads
   the tip again and deletes through `_push_change()` with its lease, so a commit pushed in between
   is seen or refused;
2. otherwise sets `branch_left` from the leftover's reason, or "no yes named its deletion";
3. calls `_forget_release()`, telling it which commit to keep when the branch was left.

It runs before the base branch and tag are pushed, as the forgetting does now. A run stopped before
it keeps the record, and the next release reads the closed pull request again.

**The wording of `branch_left`.** `_release_foreign()`'s refusal ends "and release again", and its
command puts the branch back to release's commit. Neither fits a release already made. So for a
leftover, `_leave_proposal()` words it: the reason, the others' commits as `_others_commits()` lists
them, "keep what you want of them on a branch of its own", then
`git push --force-with-lease=sdlc-release:<tip> <remote> :refs/heads/sdlc-release`. The finish after
a merge keeps its own words.

### How the next proposal knows the commit

The record still goes with the local release. What stays, only when the branch was left, is the ref
`refs/sdlc/proposed/sdlc-release`, which release already keeps. `_forget_release()` gains a `keep`
commit: it points the ref there instead of deleting it. That commit is the remote's tip when it is
release's own, else the record's `pushed`.

`_release_foreign()` then accepts one more commit as release's own: with no record, the one that ref
names. `_propose_release()` pushes over it with the lease it already uses, and `_make_release()`
moves the ref to the new commit. `_release_question()` adds R10's words when there is no record and
the remote has a branch. A teammate's commit on top is still foreign, and is listed alone.

`release_proposal()` stays None, so `status`, `unreleased` and the board show no release in flight.
`RELEASE_LIFECYCLE` needs no new state or move: `closed → None` by `release` is already there.

The ref is local, so another clone still gets today's refusal when the branch was left.

### The skill

`skills/release/SKILL.md` changes in four places, and its `allowed-tools` don't change:

- **Step 1** shows `leftover`: what will be deleted, or why the branch stays and its `command`.
- **Step 2** ends the local question with `…, and <leftover.deletes>?` when that is set, and puts
  the same words in the yes option's preview. It is set only with `push.on`, so it never appears
  beside "Nothing is pushed."
- **Step 3** adds `--approved <leftover.approves>` after a yes to a question that named it.
- **Step 4** reports `delete branch` in `done`, or `branch_left`.

### The nit

`_release_pr()` marks its plan as made off the checkout. For such a plan, once an `after_bump` has
run, `_restore_release()` also removes each of the release's files that `_untracked()` lists after
the put-back and that isn't in `rel.strays`, the untracked files from before the first command.
`_untracked()` leaves ignored files out, so one is never judged by a list it couldn't be in. An
ignored file left behind doesn't stop a rerun, since the refusal reads that same list. A local
release isn't marked and behaves as before.

### Edge cases

- **The release is refused, or a step fails before the tag:** nothing is deleted and the record
  stays.
- **The branch was remade and the last push never went:** the tip is `pushed` rather than `commit`,
  and both count as release's own.
- **The closed pull request is reopened before the release:** GitHub's answer is `open`, so the
  release is in flight again and this path isn't reached.
- **The key is still `pr`:** proposing afresh already replaces the closed one's commit. Unchanged.

### Files

`scripts/closing.py`, `scripts/sdlc.py` (`cmd_release()`, `_restore_release()`, `_Release`, the
`--approved` help and the `RELEASE_RECORD` comment), `skills/release/SKILL.md`, `docs/REFERENCE.md`,
`AGENTS.md`, and tests. `tests/test_modules.py` lists `_leave_proposal` among `CLOSING_NAMES`.
`test_a_closed_one_with_the_key_at_local_is_released_here` releases with no key, so it now expects
the branch left and the ref kept. If a new function reads `r.stands` or `r.fresh`,
`tests/test_release_lifecycle.py` needs its row.

### Boundaries

- **Always:** a lease naming the exact commit; the release made whatever happens to the branch; a
  reason and a command whenever the branch is left.
- **Asks first:** the deletion, and replacing a leftover commit with a new proposal.
- **Never:** deletes or overwrites a commit release didn't push; deletes when `git.push` doesn't
  name `release`; touches a branch other than `sdlc-release`; closes, reopens or comments on a pull
  request; adds a config key.

## Contracts touched

- **One policy sentence has to change: *Only the named steps push* (AGENTS.md).** It says
  `_push_change()` "is called only where the repo lands through a pull request". This deletion runs
  when the key is back at `local`, for a release that was proposed through one. The new text says
  so: `_drop_release_branch()` also deletes the branch a closed pull request left, during the local
  release that follows, when `git.push` names `release` and the question named it. The rest stands:
  the same three callers, the lease, the base branch refused, no push by a skill. Approving this
  spec approves that edit.
- **A skill's WAIT.** The release's one WAIT gains a clause, only after a closed proposal. It stays
  one heading with a dialog and a preview, and the clause's words come from the script.
- **Narrow `allowed-tools`.** `sdlc.py release *` already covers `--approved`. No rule is added.
- **`closing.py`'s line.** `cmd_release()` calls `_leave_proposal()`, so it is a named entry of a
  release through a pull request, as `_forget_release()` is now.
- **The lifecycle tables.** No state, move or guard is added or compared by hand.
- **The `Architecture` cap.** Its *Releasing* paragraph stays true, so nothing is added there. The
  AGENTS.md edit is under *Invariants the tests enforce*.
- **What a host already has.** The kept ref is an existing name with its existing meaning, a commit
  release made for a proposal. It now outlives the release in one case, which REFERENCE.md's "both
  gone with the release" must say.
- **Windows.** No new subprocess call: every push and remote read goes through existing functions.

## Alternatives rejected

- **Delete in the next release through a pull request.** It keeps pushes out of a `local` release,
  but the branch stays on the remote until then, or for good in a repo that stays local. By then the
  record is gone too.
- **Keep the whole record after the local release.** Then `status`, `unreleased` and every later
  release would read a release in flight that was already made. One ref holds the only fact needed.
- **Ask GitHub whose commit the leftover is.** A closed pull request's head could be anyone's push,
  so it doesn't show that release made it.
- **Subtraction: only word the refusal better, or stop refusing on `sdlc-release`.** Better words
  still leave the stop, and the person judging a commit the plugin made. Dropping the refusal could
  lose a teammate's commit.
- **Subtraction: use a new branch name for each release.** Leftovers would never collide, but they
  would pile up, and a waiting release would lose its pull request when its version changes.
- **Delete whatever `git.push` says,** as the finish after a merge does. That repo lands through
  pull requests, so pushing the branch is its way of working. A local release with `git.push` off
  asks "Nothing is pushed", which has to stay true.
- **Refuse the local release when its key doesn't match.** A local release has never needed a key,
  and the leftover is no reason to stop one.
- **Retry the deletion in later local releases.** Each would have to read the remote, which a local
  release with nothing in flight never does.
- **Keep the ref after a merged release whose branch couldn't be deleted.** It is a similar gap, but
  the intent covers closed pull requests only.
- **For the nit, only say in the failure to remove the file.** It keeps the stop. The files the
  command created can be told apart safely, so the release cleans up after itself.

## Verification

```bash
uv run --group dev pytest tests/test_release_pull_request.py tests/test_release_lifecycle.py \
  tests/test_release.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py \
  -q -n auto --dist worksteal
./check.sh
```

Healthy output is every test passing and `./check.sh` exiting 0, with ruff, the formatter check and
`claude plugin validate --strict` clean. The `checks.md` section exits 0.

For the person, and no requirement's check: in a scratch GitHub repo, propose a release, close its
pull request, set `land` back to `local` and run `/sdlc:release`. The question should name the
deletion, and after a yes the branch should be gone from GitHub.

