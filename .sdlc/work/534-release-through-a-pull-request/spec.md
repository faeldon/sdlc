---
id: 534
slug: release-through-a-pull-request
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 534 — Release lands through a pull request when the repo lands changes that way · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Unless a line says otherwise, the tests are in a new `tests/test_release_pull_request.py`. It uses
`tests/test_pull_request.py`'s bare remote and fake `gh`, whose `_merge()` merges by rebase, squash
or merge commit. "The remote" is `release.remote`, "the base" is `git.base`, and "the plan" is each
released unit's version, next version, tag, notes, files and expanded `after_bump` and `prepare`,
with the remote and whether the tag is pushed.

**Which way a release goes**

R1. With `[git] land` unset or `"local"` on the base branch and no release in flight, `release` and
`release --check` do what they do today. A test spies on git and `gh`: no `fetch`, `ls-remote` or
`gh pr` call runs, no `sdlc-release.json` is written, and the report has none of the keys `land`,
`state`, `pr`, `asks`, `question`, `preview` and `approves`. `tests/test_release.py`,
`tests/test_release_units.py` and `tests/test_push.py` pass with no edit.

R2. `land` is read from the base branch's committed config. A value other than `local` or `pr` is
refused by name before anything is written. A release already proposed goes on through its pull
request after the key returns to `local`. A test covers each case.

**Proposing**

R3. With `land = "pr"`, the first run makes one `Release X.Y.Z` commit on the base's tip, pushes it
alone as `sdlc-release`, and opens one pull request into the base with auto-merge by rebase. A test
fails if the local or remote base moves, if any tag is made, if the commit's message or files
differ from what a local release of the same repo makes, or if the report doesn't say that no tag
was made yet.

R4. After a proposal the main checkout is as it was: same `HEAD`, a clean `git status` for tracked
files, and any file the release commit adds (a first changelog, a new file `after_bump` staged) gone
from the disk, so the later fast-forward isn't blocked by it. Files `after_bump` or `prepare` left
untracked are listed as today. When `after_bump`, `prepare` or the commit fails, everything is put
back and nothing is pushed or recorded. A test covers each.

R5. A release is refused before any file is written, each case with its way on, when:

- the tracker can't open pull requests, or can't run here;
- the repo doesn't allow rebase merging, or that can't be read;
- the local base has commits the remote lacks (listed);
- the local base is behind the remote's (`git pull --ff-only`);
- the remote's `sdlc-release` holds a commit release didn't push (listed, never overwritten).

One parametrized test covers these.

R6. The leased push reaches a change's own branch or `sdlc-release` and nothing else: the base
branch and any other name are refused before git runs, and a lease naming another commit is refused
by the remote. A test fails on each, and `tests/test_pull_request.py`'s own test of the push passes
unchanged.

R7. A run killed before or after the record, the push, the pull request or the tag leaves, once run
again, one pull request, one release commit on the base and one tag per unit. A parametrized test
stops it at each.

**Waiting**

R8. While the pull request is open and nothing moved, a run exits 0 with `state: "proposed"`, its
URL, approvals, checks and auto-merge, and makes no commit, tag or push. A pull request that can't
be read is refused and changes nothing. A test covers both.

R9. When the base moved and the plan is the same, a run remakes the commit on the new base, pushes
it with a lease and updates the same pull request, with `asks: false`. When a change landed since,
or `--version` or `--unit` names another release, the plan differs: `--check` gives `asks: true`,
and a run without that question's `--approved` key is refused with nothing pushed. A bare run keeps
the `--version` and `--unit` the release was proposed with. A test covers each.

**Finishing**

R10. Once GitHub merged it by rebase or fast-forward, a run brings the local base to the remote's
tip, tags the merged commit with the approved notes, pushes the tag when `git.push` names release,
deletes `sdlc-release` from the remote, and removes its record and ref. Tests cover a base unmoved
and one that moved on after the merge. Each fails if the tag names any commit but the merged one,
if that commit isn't on the remote base's first-parent line, or if `unreleased` still lists a
released change.

R11. A pull request merged by squash, with a merge commit, or with a head release didn't push is
refused, saying which. Nothing is tagged and no local branch moves. The refusal gives the exact
`git tag -a` command for the merged commit. Once every tag of the release names that commit, the
next run finishes as R10 does. A test covers the refusal for all three and the finish for the
squash.

R12. A change that landed after the release was proposed and before it merged is never lost. The
finishing run finds it, tags nothing and is refused. The next `--check` asks, naming each such
change with its impact, saying the changelog lacks it, and saying so when its impact is higher than
the release's bump. After that yes, the tag's message lists it with the others. A test covers one
such change, and one that touches another release unit, which is left out and asks nothing.

R13. The finishing run runs no host command. It notes `prepare`'s recorded output on the tag only
when the merged commit's files are the ones proposed. Otherwise the report's `prepared_stale` says
the build is of other files, and publish shows nothing prepared. A test covers both.

R14. A tag push the remote refuses is `push_failed`, and a branch that can't be deleted, or that
holds a commit release didn't push, is `branch_left`. Neither fails the release or keeps its record.
A test covers each.

R15. A pull request closed unmerged counts as no release in flight. `--check` says it was closed and
asks to propose afresh, a yes opens a new pull request, and with the key back at `local` the next
release is a local one that clears the record. If the closed one is reopened first, a run waits on
it again. A test covers each.

R16. With `[[release.unit]]`, one pull request carries every released unit, and finishing makes each
unit's tag on the one merged commit, or none if one of them fails. A test releases two units, and
one alone with `--unit`.

**What is said**

R17. In this mode `release --check` writes nothing, fetches included. It gives `land`, `state`,
`asks`, `question`, `preview` and `approves`. The first question names `sdlc-release`, the pull
request into the base, the host commands that run, and what a later run does unasked, and never says
the base is pushed. A test compares refs, files and `status` before and after, and the question's
text for each step.

R18. The release skill has one WAIT heading. For `land: "pr"` it asks the script's `question` word
for word, skips it only on `asks: false`, and passes `--approved` after a yes. The skill words none
of these questions. A test in `tests/test_skills.py` fails on any of these.

R19. `status` shows a release in flight in place of its next-release line, from the record alone,
with its URL and the next command, for each state. It never asks GitHub, and it never suggests a tag
by hand for a merged release that isn't finished. A test covers each state and counts the `gh` calls.

R20. `RELEASE_LIFECYCLE` in `scripts/run_records.py` declares the release's states, moves and
guards. A new `tests/test_release_lifecycle.py` holds the code to it with `tests/lifecycles.py`'s
checks, and `tests/test_lifecycles.py` finds its diagram in `docs/PROCESS.md`.

**Publish**

R21. With `land = "pr"`, publish pushes a tag the remote lacks although the base has moved past it,
as long as the remote's base is already where the local one is. With `land` local it refuses as
today. A test covers both, with units and without.

**The docs and the policy**

R22. A `checks.md` section, *The docs say release lands this way*, passes when:

- `docs/REFERENCE.md` no longer says a release still pushes the base branch, and describes the path
  under *Releases* and *Landing through a pull request*;
- `AGENTS.md`'s *Only the named steps push* names the release caller of each push function;
- `docs/CONTRIBUTING.md`'s table of lifecycles has a row for `RELEASE_LIFECYCLE`.

## Design

**What was checked in the code.** `cmd_release()` in `scripts/sdlc.py` works out the plan, edits the
version files in the main checkout, runs `after_bump` and `prepare` there, then commits, tags, notes
and pushes. The tracker's `propose()` and `proposal()` take a branch, a title and a body and know
nothing of changes, so `scripts/trackers/github.py` needs no edit. Close's `_read_base()`,
`_remote_tip()`, `_local_ahead()`, `_move_base()`, `_ask_remote()`, `_held_here()` and `_replayed()`
read only the checkout, the base and the remote from their `_Close`, so a release can use them as
they are. `_proposal_refusals()` can't be shared: it reads the register, which release never does.

**The pieces.**

- `cmd_release()` keeps the plan and the steps that edit files, taken out as functions that both
  endings call. It picks the ending: a release in flight goes through its pull request, else the
  base branch's `land` decides.
- The pull request's ending lives in `scripts/closing.py`, beside the helpers it uses and under the
  `[review] sensitive` path that already covers every push. `cmd_release()` calls it by one named
  entry.
- `skills/release/pull-request.md` is a side file, as close has one. `SKILL.md` names it and keeps
  the one WAIT.

**The branch is `sdlc-release`, always.** One release is in flight at a time. A fixed name lets a
version that changes while waiting update the same pull request, needs no scheme for units, and
can't clash with a host's `release/...` branches. There is no local branch: the commit is kept under
`refs/sdlc/proposed/sdlc-release`, as a change's `Close` is.

**The record is release's own:** `sdlc-release.json` in the git common dir, written under
`_main_lock()` by temp file and replace. It holds the pull request's number and URL, the base and
commit, what was pushed and told, the subject, the plan and its approved key, the `--version` and
`--unit` asked for, `prepare`'s output, and the tracker's last answer. `release_state()` reads it
through `proposal_state()`, so an unreadable answer never reads as merged or closed.

| State | When | What a run does |
|---|---|---|
| none | no record | asks, then proposes |
| `proposed` | open, nothing moved | says how it stands |
| `stale` | the base moved, or a push or the text is unfinished | remakes it, asking only if the plan changed |
| `merged` | GitHub merged it | finishes, asking only for a late change |
| `closed` | closed unmerged | asks, then proposes afresh |

**Proposing.** The run refuses unless the local base is the remote's tip, so the plan the person saw
is the plan of what is there. It then runs today's file steps in the main checkout, `prepare`
included, so a build that fails stops the release before anything is public. It builds the commit in
an index of its own with `commit-tree`, as `_pr_tree()` and `_pr_commit()` do, and puts the checkout
back. If `HEAD` moved while the host's commands ran, it puts the files back and refuses. The record
is written before the push and after each step past it.

A run killed while the files are edited leaves the checkout dirty, as a local release does today,
and the next run refuses until they are put back.

**The key.** `--check` prints `approves`, a hash of the plan and of any late changes. A run goes on
when `--approved` carries the key of its own plan, or when the record already holds that key. A
first proposal without the flag goes ahead, as a plain `release` does today.

**Finishing.** In order:

1. Fetch the base, and refuse commits only the local base has.
2. Check the shape: one commit with one parent, on the remote base's first-parent line, with the
   release's exact subject, the head release pushed, and the files `_replayed()` expects. GitHub's
   squash of a single commit is told apart by its subject, which gains `(#N)`.
3. Look for late changes: `closed_changes()` from the recorded base to the merged commit's parent,
   kept to those that touch a released unit when there are units.
4. Fast-forward the local base to the remote's tip.
5. Tag, note, push the tag, delete the remote branch with a lease, and forget the record.

A tag that already names the merged commit is taken as made. That lets a rerun resume, and it is the
way on after a wrong merge. A tag of that name on any other commit is refused.

**Why the base goes to the remote's tip and not only to the merged commit:** stopping short would
leave the local base behind, and publish's push of it would then be refused. The tag still names the
merged commit.

**Publish needs no waiting of its own.** While the pull request is open the version files hold the
old version, whose tag is out, so publish has nothing new. Merged but not finished, it refuses with
today's `no tag ...: run /sdlc:release first`. R21 covers the one gap: a tag kept local, because
`git.push` leaves release out or the push failed, after the base has moved on.

**Boundaries.**

- **Always:** tag only a commit the remote's base holds; say in the question whatever a later run
  does unasked; keep a local release as it is.
- **Asks first:** proposing, a plan that changed while waiting, and a late change.
- **Never:** merge or approve a pull request, force the base or a tag, overwrite a commit release
  didn't push, or run a host command after the merge.
- **Left out:** the board, `pr-check`, any change to how close lands or drops a change, and proposing
  any other commit made on the base (register entries, setup, a retrospective).

## Contracts touched

**This changes one invariant, which needs the person's yes.** `AGENTS.md`'s *Only the named steps
push* says `_push_change()`, the one forced push, is called only by close's `_propose()`, for a
change's own branch. This design:

- gives it a second caller, release's proposal and its branch removal, and one more name it
  accepts, `sdlc-release`;
- gives `_push()` one more caller, the finishing run's tag push, which goes only when `git.push`
  names release, read through `_push_plan()`.

The core still pushes in two functions, the forced one still needs a lease naming an exact commit,
and the base branch is still refused. The policy text and its guards in `tests/test_skills.py`
(`test_only_the_named_steps_push`, `_push_faults()`) change together. No release, publish or close
behaviour test changes.

The others hold:

- **The plugin never merges or approves a pull request, and core never calls `gh`.** Every call goes
  through the tracker's two existing methods, and
  `test_the_plugin_never_names_a_merge_or_a_review` still covers it.
- **`_release_refusals()` refuses a dirty main checkout.** It runs first in every state, so the
  commit still holds only what release changed.
- **Release never reads the register.** The pull request's ending has its own refusals for this
  reason, and the existing test keeps covering it.
- **One WAIT per writing skill, and no write before it.** `--check` writes nothing. A run that asks
  nothing does only what an earlier yes named, as close's later runs do.
- **`closed_changes()` is the one walk over landed changes.** Late changes are read with it, and
  `unreleased()` is unchanged.
- **The retrospective reads `Release` commits by subject.** A rebase merge keeps the subject, and any
  other merge is refused.
- **Lifecycle tables.** States and guards are read from `RELEASE_LIFECYCLE`, never listed inline.
- **Modules loaded by path.** The new entry joins the named entries `tests/test_modules.py` lists for
  `closing.py`, and its tables of git calls gain rows. `release_state()` gets a `PASSES_ON` row in
  `tests/test_proposal_lifecycle.py`. These are registrations: no assertion there changes.
- **`RETIRED_KEYS`.** No key is renamed or dropped, so no entry is needed.
- **The base branch is `git.base`.** No git call names `main`.

## Alternatives rejected

- **Remove something instead of adding a path.** Dropping the bump commit, with the version kept in
  the tag alone, would leave nothing to propose. But hosts and their users read the version from
  files, and `unreleased()` finds its boundary from them.
- **Share close's `PROPOSALS` record and `PROPOSAL_LIFECYCLE`.** Every reader of that record looks up
  a change by its folder name, and its moves are close's: archive, drop, `--unrecorded`. A release
  entry would need an exception in each one.
- **Name the branch `release-X.Y.Z`.** A change that lands while the release waits can raise the
  version, which would mean withdrawing one pull request and opening another. A release of several
  units has no single version to use.
- **Refuse whenever the base moved, and ask for a new release.** A busy base would never get a
  release through, and a base moved by a register commit changes nothing the person approved.
- **Refresh with no question even when a change landed.** The version and the notes would go out
  without the person having seen them.
- **Tag a late change's release with the approved notes alone.** The tag is the boundary, so the late
  change would never appear in any release's notes.
- **Run `prepare` after the merge.** A build that fails then leaves a merged version that can't be
  tagged cleanly, and the checkout may already be past the release's commit.
- **Commit on a switched main checkout, or in a temporary worktree.** Switching moves the checkout
  other sessions read. A fresh worktree lacks the ignored files a host's `after_bump` may need, and
  `prepare`'s output would be in the wrong place for publish.
- **Fetch and fast-forward the base before proposing.** The plan would then differ from the one the
  question showed. Refusing with `git pull --ff-only` keeps them the same.
- **Finish a squash merge by itself.** The intent asks for a refusal. The tag command gives the
  person the choice, and the next run does the rest.

## Verification

Run while building:

```bash
uv run --group dev pytest -q -n auto --dist worksteal \
  tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_lifecycles.py \
  tests/test_release.py tests/test_release_units.py tests/test_push.py \
  tests/test_pull_request.py tests/test_proposal_lifecycle.py \
  tests/test_skills.py tests/test_modules.py
```

Healthy is every test passing, with this change making no edit to `tests/test_release.py`,
`tests/test_release_units.py`, `tests/test_push.py` or `tests/test_pull_request.py`.

Then the whole gate, offline:

```bash
./check.sh
```

Healthy is ruff clean, the formatter with nothing to change, pytest green and
`claude plugin validate --strict` passing. Ship reruns the `checks.md` section of R22.

For a person, never a requirement's check:

- **On GitHub,** in a scratch repo with a protected base and `land = "pr"`: land a change, propose a
  release, merge it with *Rebase and merge*, and run `/sdlc:release` again. The tag on GitHub should
  name the commit the base shows, and `sdlc-release` should be gone. Do it once more with a squash,
  which should be refused with the tag command. The fake `gh` can't show how GitHub words a squash's
  subject or answers under real branch protection.
- **The skills' cases,** a paid run. Release has none in `evals/` today, and this change adds none.

