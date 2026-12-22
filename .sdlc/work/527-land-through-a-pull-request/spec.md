---
id: 527
slug: land-through-a-pull-request
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 527 — Close can land a change through a pull request · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

"PR mode" is `[git] land = "pr"` on the base branch. "The remote" is `release.remote`. "The record"
is the change's entry in `sdlc-proposals.json` (Design, *The record*). Unless a requirement names
another file, its test is in a new `tests/test_pull_request.py`, which runs on a bare repo as the
remote and the fake `gh` in `tests/conftest.py`, extended. The phases are built and reviewed in
order, and each leaves `./check.sh` green.

**Phase 1: the key, and local mode left alone**

R1. `[git] land` takes `"local"` (the default) or `"pr"`. Any other value is a `config` warning, and
close refuses it by name instead of guessing. `config` prints `git.land` only when it isn't `local`,
so its output is unchanged while the key is unset. A test fails on each.

R2. With `land` unset or `"local"`, close is as today. `tests/test_push.py`, `tests/test_adoption.py`,
`tests/test_archive.py`, `tests/test_deploy.py` and `tests/test_cleanup.py` pass with no edit. A test
also fails if a local close fetches, calls `propose` or `proposal`, or writes a record.

R3. Close reads `land` from the base branch as it was before the merge. A change that sets
`land = "pr"` lands locally, and the next change is proposed. A change with a record is finished
through its PR even after the key goes back to `local`. A test fails when either is read otherwise.

**Phase 2: the tracker**

R4. The GitHub tracker gains two optional methods, `propose(change)` and `proposal(ref)`, with the
shapes in Design. Tests on the fake `gh` cover opening a PR, updating one already open for the
branch, withdrawing one, and reading one back open, merged, closed and unreadable. A second `propose`
for the same branch never opens a second PR. An unreadable PR is `unknown` with a `why`, never
closed or merged.

R5. Auto-merge is turned on with GitHub's `enablePullRequestAutoMerge` mutation and the `REBASE`
method. A test fails if the tracker ever runs `gh pr merge` or `gh pr review`, in any case R4 covers.
When GitHub refuses, `propose` still succeeds, and returns `auto_merge: false` with GitHub's reason.

R6. In PR mode with a tracker that lacks either method, close refuses before any write and names the
tracker. A test uses the `command` tracker. No core file calls `gh`: a test fails on one that does.

**Phase 3: proposing**

R7. Close's first run in PR mode fetches the base branch, fast-forwards the local one to it, makes
the `Close` commit on top of the change's commit, pushes that as the change's own branch, opens the
PR, turns on auto-merge and writes the record. It exits 0 with `state: proposed` and the PR's URL. A
test reads the remote and fails unless the branch there is the change's commits then `Close
NNN-slug`, the folder gone, the register edited as a local close would edit it, and the remote's base
branch unmoved.

R8. That `Close` commit carries every trailer a local one does, plus `Sdlc-LandedVia: way=pr
commits=<n>`, where `n` is the number of the change's own commits. Its body says the artifacts are in
the commit before it, never a sha GitHub will rewrite. A test parses it back.

R9. Core renders the PR's title and body: the intent, a summary of ship's findings, and a `Closes #N`
line for the change's issue and for each issue on its `closes:` line. A body over GitHub's limit is
cut and names the folder that holds the rest. `close --check` prints the same text. A test fails if
the text sent differs from the text `--check` printed for the same commit, or names an agent.

R10. Before any commit or push, a PR-mode run refuses each of these, naming it and the way on. A
test covers each and fails if the remote or the record changed:
- numbers that don't come from GitHub;
- no remote;
- a repo that doesn't allow rebase-merge;
- a local base branch with commits the remote lacks, listed;
- another change's open deploy;
- the refusals a local close already has: not shipped, a dirty worktree or main checkout, another
  change's commits, missing artifacts, a register that can't be written.

R11. A held entry whose id the base's register already gives to another entry is filed under the next
free id for its day. References to it inside the change's own held entries follow, and the report and
the `Close` body give the old id and the new one. A test fails on a clash refused in PR mode, on a
wrong mapping, or on a change to `register_plan()`'s local refusal.

R12. `_push_change()` is the only forced push. It pushes one commit to `refs/heads/NNN-slug` with
`--force-with-lease` naming the exact sha expected there, or that none exists. It refuses the base
branch and any name that isn't a change's. `tests/test_skills.py`'s push tests are changed to allow
this function and its one caller, and fail on a bare `--force`, a lease with no sha, a third push, or
`_push()` gaining a force flag.

R13. When the remote branch holds a commit close didn't push, close refuses, lists those commits and
pushes nothing. A test covers one found before the push and one that arrives in between, which the
lease refuses.

R14. A rerun resumes from any stop: after the commit, the push, the PR or the record. A test stops the
run at each point and fails if the rerun leaves two PRs, two `Close` commits on the branch or an
entry filed twice. A failed push or GitHub call exits 1, says what was done, and loses nothing.

**Phase 4: waiting, refreshing and landing**

R15. A later run on an open PR whose base hasn't moved exits 0 with `state: proposed`. It reports the
approvals, the state of the PR's checks, and whether auto-merge is on. If auto-merge is off, it tries
once to turn it on. If GitHub refuses, it gives the reason and says to use *Rebase and merge* on
GitHub. A test fails if any of these exits non-zero or appears in `refusals`.

R16. A later run on an open PR whose base has moved, or whose change was shipped again, rebases the
change's commits onto the new base, makes a new `Close` commit on them and pushes with the lease.
A new `Close` for a moved base alone keeps the first one's measured trailers and author date. A test
opens two PRs that both file an entry, merges one, and fails unless the other ends with both entries
in the register and no conflict.

R17. A rebase that conflicts is aborted. The branch, the remote and the PR stay as they were, and
close refuses, naming `/sdlc:ship NNN` to resolve it. A test then ships again and closes, and fails
unless the PR is updated.

R18. Once the PR is merged, close checks the shape before it finishes. The base's first-parent line
must hold the change's commits and then `Close NNN-slug`, each with one parent. The PR's head must be
the commit close pushed. Each merged tree must be the one the proposed commit gives on the merged
commit's parent, which is plain equality when the base didn't move. A test covers a merge onto the
same base and a clean one onto a moved base.

R19. After the shape check, close moves the change's branch to its merged commit with `git reset
--keep` in its worktree. It then archives, runs the deploy and the cleanup, and removes the worktree
and the branch (`branch -d`) as a local close does. It makes no commit and pushes nothing. An issue
GitHub already closed is archived without an error. A test fails if any step is forced, or if a
rerun after a stop at any step runs the deploy twice.

R20. A PR merged by squash or merge commit is refused as landed. The refusal names what was found and
says that release, retro and metrics won't count the change. Nothing local is removed. `close NNN
--unrecorded` then finishes the tidying without a commit on the base branch, and refuses when the
shape is right or the merged tree doesn't match. A test covers both shapes.

R21. A PR closed unmerged exits 0 with `state: closed`, and names the two ways on: `/sdlc:drop NNN`,
or reopening it on GitHub. `sdlc.py drop` takes a shipped change that has an unmerged proposal, and
still refuses any other shipped change. Closing that drop withdraws an open PR first, then records
`Drop NNN-slug` as today. A test covers a drop with the PR open, with it closed, and with it merged,
which is refused.

R22. `close --check` in PR mode writes nothing, neither a ref, a record nor a fetch. It gives the
state, the question and its preview. It gives `asks: false` only when an earlier yes covers what the
run will do. A changed deploy or cleanup command, `--unrecorded` and a drop always ask. A test
compares the repo before and after, and covers each case.

**Phase 5: the readers**

R23. `closed_changes()` finds a change landed through a PR as it finds a local one, and gives
`measured_at`, the `Close` commit's author date. The retrospective's spans end at `measured_at`. Every
other reader keeps the committer date, which is when the change landed. A test with a two-day review
fails if the span starts two days late or the landing date is the proposal's.

R24. `_change_base()` gives a change landed through a PR the parent of its first commit, counted from
`commits=`, not its `Sdlc-Base:` line. A test merges a PR onto a moved base and fails if another
change's paths are counted as this one's.

R25. The retrospective gives, only when a change in the window landed through a PR, how many did and
their median review wait (committer date less author date). Approvals and review rounds are
`unmeasured`. A test fails if the section appears in a window with none.

R26. `status` and the board show a proposed change under Landing as `waiting on review`, with its
PR's URL, from the record alone. A change last seen closed, conflicting or wrongly merged says that
and its next step. A test fails if either calls the tracker for it, or shows a local close differently.

R27. `scripts/run_records.py` gains `PROPOSAL_LIFECYCLE` and `proposal_state()`, in the shape change
523 set. `tests/test_proposal_lifecycle.py` holds them to the code through `tests/lifecycles.py`, and
`docs/PROCESS.md` gains the diagram that harness asks for. `STAGE_LIFECYCLE` gains `shipped` to
`dropped` by `drop`.

**Phase 6: the factory, the prerequisites and the docs**

R28. In PR mode `land-check`, `land`, `train --begin`, `autopilot --preview` and `autopilot --begin`
refuse before any write. Each names `/sdlc:ship NNN` and then `/sdlc:close NNN`. `git.land` joins
`CLOSE_KEYS`, so a landing's question names a change that sets it. Tests in `tests/test_land.py`,
`tests/test_train.py` and `tests/test_autopilot.py` fail on each.

R29. `sdlc.py pr-check` lists each prerequisite in Design as `met`, `unmet` or `unknown`, with what
to do. It exits 0 when none is unmet, and changes nothing on GitHub or locally. It is not in
`READ_ONLY`. A test covers each prerequisite unmet.

R30. `skills/close/SKILL.md` asks the script's question for a PR-mode run under its one WAIT heading,
and skips it only on `asks: false`. The local question stays word for word. What only PR mode needs
is in a side file. The existing tests in `tests/test_skills.py` hold, and one more pins the question's
source.

R31. The docs say it: REFERENCE.md (the key, how to switch, the known limits), CONTRIBUTING.md (the
two methods), `AGENTS.md` (the push rule, the record, the map), `docs/FEATURES.md`, the close and drop
skills and `closing.py`'s docstring. Checked by a `checks.md` section, `the docs describe landing
through a pull request`.

## Design

### Where the code lives

Proposing and landing go in `scripts/closing.py`, as named steps on the `_Close` object, so
`[review] sensitive` covers them. The record's readers go in `scripts/sdlc.py` beside
`deploy_record()`, since `status` and the board call them. Every GitHub call is in
`scripts/trackers/github.py`.

### Where the `Close` commit sits

The change's remote branch carries the `Close` commit. The local branch stays at the change's commit
while the PR is open, and `refs/sdlc/proposed/NNN-slug` keeps the pushed commit. The commit is built
with a temporary index and `commit-tree`, so no checkout is touched. It shares the message and the
register plan with `_close_commit()`.

This matters because the `Close` commit removes the change's folder. If the local branch held it,
`status`, `drop`, ship and the archive would all lose the change while it waits. It also means that
"dropping" the old `Close` on a refresh takes no step: the change's commit is rebased and a new
`Close` is made on it.

### The record

`sdlc-proposals.json` in the git common dir holds one entry per proposed change. It is written under
`_main_lock()` by temp file and replace, as the deploy record is.

| Field | Holds |
|---|---|
| `number`, `url` | the PR |
| `commit`, `commits`, `base` | the change's tip, how many commits it has, the base it sits on |
| `close`, `pushed` | the `Close` commit, and the sha last pushed |
| `seen` | the tracker's last answer, and when |
| `approved` | the deploy and cleanup commands the yes covered |
| `landed` | the merged `Close`, once the finishing steps begin |

The entry goes with the branch. The lock is held for the fast-forward and each write, never across a
push while proposing.

### The states

`proposal_state()` is pure. It takes the entry, the tracker's answer, and whether the base and the
change's commit are still the ones proposed.

| From | To | By |
|---|---|---|
| `None` | `proposed` | `close` |
| `proposed` | `stale` | by hand (another change landed, or this one was shipped again) |
| `stale` | `proposed` | `close` |
| `proposed`, `stale` | `merged`, `closed` | by hand (on GitHub) |
| `closed` | `proposed` | by hand (reopened) |
| `merged` | `None` | `close` |
| `proposed`, `stale`, `closed` | `None` | `close`, of a dropped change |

`by hand` is 523's word for a move no command of the plugin makes. The guards are `refreshes`
(`stale`) and `finishes` (`merged`). An entry with no PR yet is `None`, so a stopped first run is
simply run again.

### The tracker's two methods

- **`propose(change)`** takes `branch`, `base`, `title`, `body` and the head sha. It looks for an open
  PR from that branch in the same repo, updates it or opens one, then turns on auto-merge. With
  `withdraw` set to a reason, it closes the PR with that comment instead. It returns `{number, url,
  auto_merge, why, error}`.
- **`proposal(ref)`** returns `{number, url, state, head, sha, approvals, checks, mergeable,
  auto_merge, why}`, where `state` is `open`, `merged`, `closed` or `unknown`. With `ref` None it
  returns what the repo allows: rebase, squash, merge commits, auto-merge.

`gh pr merge --auto` is ruled out because it merges at once when nothing blocks the PR, and the plugin
must never merge. The mutation refuses such a PR instead, and close then tells the person to merge it.
This is known behaviour of `gh` and GitHub that wasn't checked here, so the trial in Verification
confirms it.

### One run of close

1. Read the record and `land`. With neither, today's code runs untouched.
2. Refuse what R10 lists.
3. Fetch the base and fast-forward the local base branch.
4. Read the PR, if there is one, and act on the state: propose, wait, refresh, finish, or say it was
   closed.

A first run whose branch is behind the fetched base takes the same path as a refresh: rebase, then
propose. Refusing there would cost a second ship each time a teammate's PR landed first. The team's
own checks run on the PR either way.

`--check` can't fetch, so it asks the remote for the base's sha with `ls-remote` and says when the
base will move.

### Finishing

The steps keep today's names and order: `merge` (the fast-forward to the remote), `verify` (the shape,
then the branch moved), `archive`, `record landing`, `remove worktree`, `delete branch`, then the
deploy and the cleanup. `record landing` replaces `remove folder`. Under the same lock it writes the
deploy's `deploying` entry and then `landed`, so a rerun never writes the deploy twice. The deploy and
cleanup commands come from the config at the merged change's parent. In the plugin's own repo the
`merge` step hands off to the merged script, as today.

GitHub can merge a PR cleanly onto a base that moved, before close runs again. The merged trees then
hold the other change too, so plain equality would refuse a good landing. The check replays the
proposed commit on the merged parent with `git merge-tree --write-tree --merge-base` and compares the
result. That needs git 2.40, which `pr-check` lists.

### The question

The first question names everything its yes covers:

> `Propose NNN-slug: push its branch with its "Close NNN-slug" commit to <remote> and open a pull
> request into <base>, which GitHub merges by rebase once its rules pass; then, on a later /sdlc:close
> NNN, bring that branch up to date with a leased push if <base> has moved, or, once merged,
> fast-forward <base>, archive it to its GitHub issue, remove its worktree and delete its branch?
> (yes / no)`

A deploy and a cleanup are added word for word, as today. The preview is the PR's title and body, then
what the fast-forward deletes. A later run asks again only as R22 says, which is how the person answers
close once.

### Local commits on the base branch

`/sdlc:idea`, `/sdlc:bug`, setup, a retrospective and a `Drop` still commit to the local base branch.
In this phase they have no PR route, and any of them blocks the next PR-mode run. The refusal lists
the commits and gives the way on:

- **The remote accepts a push:** `/sdlc:publish`.
- **The remote refuses it, or has moved too:** set the commits aside on a branch, then move the base
  back: `git branch <name> <base>`, then `git reset --keep <remote>/<base>`. Nothing is lost, but
  entries set aside are out of the register until they are brought back.

The refusal never suggests a rebase. Replaying a `Drop` merge would put the dropped change's code on
the base branch.

### The prerequisites

Required:

- the GitHub tracker, numbers from GitHub, a remote, and `gh` signed in
- rebase-merge allowed
- git 2.40
- the local base branch equal to the remote's
- no change part way through a close, and no open deploy

Advice only:

- auto-merge allowed
- squash and merge commits turned off
- `land_deploy` unset where the team's CI deploys on merge

Setting `land = "pr"` is then an ordinary change, which lands locally.

### Boundaries

- **Always:** resume on a rerun; show the PR's text before it is sent; say what GitHub answered.
- **Ask first:** any change to what a local close prints or does; any new push.
- **Never:** approve or merge a PR, call `gh pr merge`, change a repo setting, delete a remote branch,
  use GitHub's "update branch", stash, or merge the base into a change.

**Out of scope,** each its own change: a teammate's fixups, a worktree from a remote branch, release
through a PR, team views on the board, reviewing a teammate's PR, a PR route for local commits on the
base, and the factory landing through PRs. Stacked PRs are not planned.

## Contracts touched

**Three rules change, and each needs the person's yes:**

- **`Only the named steps push`** says the core has one push, never forced. This adds a second,
  `_push_change()`: leased, of the change's own branch, called only by close in PR mode. `git.push`
  doesn't govern it, because `land = "pr"` and close's question do. `_push()` stays unforced. The two
  tests in `tests/test_skills.py` that count one push are edited.
- **Close's WAIT.** One yes now covers a later run of close on the same change, within the limits in
  R22. The heading stays single, and the local question is unchanged.
- **A shipped change can be dropped,** when its PR was never merged. Today `drop` refuses every
  shipped change.

The rest hold:

- **The base branch.** No git call names `main`; every one takes `git.base`.
- **Close's resumable steps and `_main_lock()`.** Same step order, and each stop is safe to rerun.
- **The `Close` commit's first parent is the change's commit.** Rebase-merge keeps it, and R18 checks.
- **Mechanism and policy.** Core never calls `gh`, and a tracker never reads `.sdlc/`.
- **Writes before a WAIT.** None is added: `--check` writes nothing.
- **Trailers.** `Sdlc-LandedVia` is a new key and no old one changes meaning. It has no second hyphen
  because `parse_trailers()` reads letters only.
- **Risky paths.** `closing.py`, `landing.py`, `autopilot.py`, `train.py` and the trackers are
  `[review] sensitive`, so this gets the deep review.

## Alternatives rejected

- **Changing what is underneath instead of adding a mode.** A protected base refuses the push close
  makes, and only a PR gets past it.
- **Ship pushes and opens the PR,** as the register entry first said. Ship stays local, and close
  already names a push in its question.
- **The `Close` commit pushed after the merge.** The same protected base would refuse it.
- **Squash or merge commits.** Either loses the first-parent line every reader uses.
- **The plugin merges the PR.** Auto-merge leaves that to GitHub, under the team's rules.
- **The `Close` commit on the local branch too.** Every reader of the change's folder would lose the
  change while it waits.
- **Recording a wrongly merged change with a second PR.** It could rebuild the line, but with a change
  whose diff is only its folder, which release and retro would misread.
- **Marking a wrong merge as unmeasured and finishing silently.** The person should know their record
  has a gap.
- **Refreshing with GitHub's "update branch".** It merges the base into the change.
- **Reading the PR from `status`.** It would need the network on every call. A cached reading belongs
  to the later team views.
- **A setup block for switching.** Branch protection and reviewers differ too much between teams.
- **Pushing local commits on the base from close.** They belong to no change, and a protected base
  refuses them.

## Verification

Run unattended:

- `./check.sh`: green.
- `uv run --group dev pytest -q tests/test_pull_request.py tests/test_proposal_lifecycle.py`: all
  pass.
- `git diff --stat <base> -- tests/test_push.py tests/test_adoption.py tests/test_archive.py
  tests/test_deploy.py tests/test_cleanup.py`: prints nothing.
- `sdlc.py accept`: the `checks.md` section passes.

The person's, before this ships, on a scratch GitHub repo with a protected `main`, one required check
and one required approval. Nothing here lands through a PR, so no test exercises GitHub itself.

1. Run `sdlc.py pr-check`, fix what it lists, and land the change that sets `land = "pr"`. It lands
   locally.
2. Ship and close two changes that each file a nit. Two PRs open, each with auto-merge on and set to
   rebase.
3. Approve the first. GitHub merges it by itself. Run close on it: the worktree and branch go.
4. Run close on the second. It is refreshed, and its PR shows one change commit and one `Close`.
5. Approve it, let it merge, and close it.
6. `git log --first-parent --format='%h %an %ad %cd %s' main` shows each change's commit followed by
   its `Close`, and `sdlc.py unreleased` lists both.
7. Remove the protection and propose a third change. The PR stays open, with close saying auto-merge
   was refused and why. If it merges by itself, R5 has failed.
8. Merge that one by squash. Close refuses it as landed, and `--unrecorded` finishes it.

Also the person's: the close and drop skills change, so their cases (`sdlc.py run-cases`) are a paid
run to accept or skip at ship.

