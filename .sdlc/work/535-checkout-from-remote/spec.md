---
id: 535
slug: checkout-from-remote
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 535 — A change in review can be picked up on another machine from its remote branch · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

"The remote" is `release.remote`. "The second machine" is a clone of the tests' bare remote. "The
change's commit" is the remote branch's tip, or, when that tip is the change's `Close NNN-slug`
commit, the commit before it. New tests go in `tests/test_checkout.py`, which reuses
`tests/test_pull_request.py`'s helpers, unless a requirement names another file.

**Making the worktree**

R1. `sdlc.py checkout NNN` on a branch whose tip holds the change's folder makes
   `.claude/worktrees/NNN-slug` on a local branch `NNN-slug` at that tip. The test fails if the
   main checkout's `git status --porcelain` isn't empty after it, or if any ref on the remote moved.
R2. On a proposed change, whose remote tip is its `Close` commit, the local branch is at the commit
   before the `Close` and the worktree holds `.sdlc/work/NNN-slug/intent.md`. The test fails if the
   branch is at the `Close` commit, where the folder is gone.
R3. The local branch has no upstream. The test fails if `git config branch.NNN-slug.merge` prints
   anything. The Design says why this departs from the intent's "tracking the remote's".
R4. A local `NNN-slug` branch already at the change's commit, with no worktree, gets the worktree and
   isn't moved. The test compares its sha before and after.
R5. `NNN` is matched with `names_change()`: `12`, `012` and `012-slug` name `012-slug`, and `120`
   never does. A parametrized test covers each, and a four-digit number.

**What it refuses**

R6. Each case below exits 1 with a `⚠` line naming the cause. The local branches, `refs/sdlc/`, the
   proposal record, the worktree list and the main checkout's files are as they were. One
   parametrized test has a row for each:
   - no base branch (`trunk_refusal()`), or no such remote;
   - the remote can't be read, in git's own words;
   - the remote has no branch for the change;
   - two remote branches match, both listed;
   - the change's commit holds no folder of the branch's name, or its `intent.md` has another `id:`
     or `slug:`;
   - a checkout of the change exists, one stopped mid-rebase included, with its path;
   - `.claude/worktrees/NNN-slug` exists and isn't a worktree;
   - another open change here holds the number under a different slug;
   - a local branch of that name is at another commit, with both shas.
R7. A tip whose subject is `Close NNN-slug` is taken as a proposal only when it has one parent, its
   trailers read `Sdlc-LandedVia: way=pr commits=<n>` and an `Sdlc-Base:` commit held here, and
   exactly `n` commits lie between that base and its parent. Otherwise it is refused, saying which
   part is wrong. A test has a row for each malformed part.

**The proposal, so close can go on**

R8. Checking out a proposed change writes its entry in `sdlc-proposals.json` with `commit`,
   `commits`, `base`, `close` and `pushed`, equal to the first machine's own entry, and points
   `refs/sdlc/proposed/NNN-slug` at the `Close` commit. The test compares the two machines' records
   on those five keys.
R9. The entry never holds `number` or `approved`, so the first close on the second machine asks its
   question whatever was answered on the first. The test fails if `close --check` there gives
   `asks: false`.
R10. When the tracker reads a pull request for the branch whose head is the `Close` commit, the entry
    also holds its `url`, and `told` set to the change's commit, so a close that only waits or
    refreshes leaves the pull request's text alone. The test edits the text on the fake `gh`,
    closes from the second machine and fails if the text changed. When the tracker can't be read,
    both are left out and the output says so.
R11. A close that can't read the pull request of an entry holding a `url` and no `number` refuses
    and changes nothing. The test fails if a second pull request is opened.
R12. For such an entry `proposal_said()` says `its pull request was opened from another checkout:
    /sdlc:close NNN goes on with it`, with the link. An entry with neither keeps today's words. A
    `portable` unit test holds both.
R13. From the second machine, after a checkout, each by its own test: a close waits on an open pull
    request; a close after the base moved rebases the change and proposes it again on the same pull
    request; a close after the merge finishes, archives, and removes the worktree and the branch.
R14. An entry already here is kept when its `pushed` is the remote's tip, and replaced otherwise. The
    test has a row for each.
R15. The record is written before the worktree. A `git worktree add` that fails takes back the entry
    and ref this run wrote, and a run killed between the two succeeds when run again. One test for
    each.

**Setup, numbering and readers**

R16. `commands.worktree_setup` runs once, after the worktree is made, from the main checkout, with
    `{worktree}` and `{main}` filled. It is read from the base branch's config, never the change's
    branch: the test's branch sets another command, which must not run. Unset, the output says so.
R17. A setup that fails, times out or can't start leaves the worktree in place and exits 0, with a
    `⚠` line giving the command, its exit and the end of its output.
R18. `checkout` claims no number: the main checkout's `.sdlc/last-id` is byte for byte as it was, no
    issue is opened, and `next` afterwards is never lower than before. The test has rows for a main
    counter below and above the change's number.
R19. The worktree keeps the branch's own `.sdlc/last-id`. Only under local numbering, and only when
    that file is missing or below the change's number, `checkout` writes the change's number there,
    as `new` does, for ship to commit. The tests fail if a shipped change's worktree isn't clean, or
    if closing one pushed before its counter was committed lets its number be handed out again.
R20. After a checkout, `status`, `preflight`, `base` and the factory's `find_change()` find the
    change as they find one made by `new`. One test asks each.
R21. With `[git] land` unset, a shipped change checked out from a hand-pushed branch closes locally,
    as one made by `new` does.
R22. `checkout` is in neither `READ_ONLY` nor `ALLOW_RULES`, and no skill's `allowed-tools` grants it.

**Finding it**

R23. `status` prints `■ On the remote` when a remote-tracking ref of the remote names a change with no
    checkout here and no `Close` or `Drop` commit on the local or remote-tracking base branch, one
    line each: `NNN-slug → sdlc.py checkout NNN`. It comes after `■ Train` and before `■ Stalled`,
    never fetches, and prints nothing when there is none. The test covers one listed, one with a
    worktree, one closed, one dropped, and no fetch run.
R24. The status skill, `docs/REFERENCE.md`, `docs/FEATURES.md` and `AGENTS.md` name `checkout`.
    Checked by a `checks.md` section, *The docs name checkout*, never a suite test.
R25. The existing new, close, adoption and numbering tests pass unedited. A checks.md section, *No existing test was edited*, fails if the diff touches an existing test file other than tests/test_proposal_lifecycle.py and tests/test_modules.py, and there only by added lines (changed by D1)

## Design

**What the remote branch holds.** While a change waits on its pull request, close puts its `Close`
commit on the remote branch alone (`_pr_commit()`, `_push_change()` in `scripts/closing.py`), and
that commit removes the change's folder. So the tip of every change in review has no folder. A plain
`git worktree add` from it gives a checkout no command can read, and the intent's "no folder"
refusal, read literally, would refuse the changes this is for. `checkout` therefore steps back one
commit from a `Close`, which is where the first machine's local branch sits too.

**Why close needs the record.** Without an entry in `PROPOSALS`, close on the second machine takes
the change as never proposed, finds a commit on its remote branch it didn't push, and refuses
(`_foreign_commits()`). The `Close` commit carries what rebuilds the entry: its own sha, its parent,
`Sdlc-Base:` and `Sdlc-LandedVia: … commits=`. Close already finds a pull request by its branch when
an entry has `pushed` and no `number`, and takes it only when its head is that commit
(`_read_proposal()`), so no new path through close is needed. Its state is `None` in
`PROPOSAL_LIFECYCLE` until close reads it, so the table gains no move.

**The pieces**

- `cmd_checkout(root, ident)` in `scripts/sdlc.py`, beside `cmd_new()`, registered with `@command`
  and added to `HELP_ORDER` after `new`. It prints lines as `new` does and ends with the worktree's
  path and the next step.
- `_add_worktree()` also takes an existing branch. Its call from `new` is unchanged.
- In `scripts/closing.py`, since the record is close's: `proposed_entry()`, a pure read of a `Close`
  commit giving the entry or why not, and `adopt_proposal()`, which writes the ref and the entry
  under `_main_lock()`. `_read_proposal()` gains R11's refusal.
- `_run_worktree_setup()` in `scripts/sdlc.py`: `_sh()`, `host_env()`, a process group of its own
  and a 15-minute limit, the same as the factory's `_run_setup()`.
- `remote_changes()` in `scripts/sdlc.py`, read by `status`: local refs and two `git log` reads.

**The order**

1. The checks that need no fetch: the base branch, the remote, an existing checkout.
2. `git ls-remote` for the branch, then the number and path checks.
3. One `git fetch` of that branch into its remote-tracking ref, through `closing._ask_remote()`,
   which never prompts for a password.
4. The `Close`, folder and local-branch checks, on the fetched commit.
5. One read of the pull request, for a proposed change with a tracker that has them.
6. Under `_main_lock()`: the existing-checkout and local-branch checks again, the record, the
   worktree, then the counter when R19 asks for it.
7. With the lock released, `worktree_setup`.

A refusal at step 4 has already fetched, so objects and one remote-tracking ref may be new. Nothing
the person works on is.

**No upstream.** `git branch -d` checks a branch against its upstream when it has one, and against
`HEAD` only when it has none. GitHub's rebase merge gives every commit a new sha, so with an upstream
the last step of a finishing close (`_step_delete_branch()`) would refuse. A `git pull` in the
worktree would also fast-forward onto the `Close` commit and delete the change's folder. Starting the
branch from a sha sets no upstream, as `new`'s branches have none.

**A local branch at the `Close` commit** (someone ran `git checkout NNN-slug`) is refused under R6.
The message says the remote holds everything on it, so `git branch -d NNN-slug` is safe. For any
other difference the message gives both shas and no command that deletes.

**Limits, said in `docs/REFERENCE.md`**

- Work on a change from one machine at a time. Once one refreshes it, the other's close refuses.
- The branch must still be on the remote. After a merge that deleted it, finish the change on the
  machine that proposed it.
- Finishing a merged change commits nothing, so git can't show whether another machine already did.
  When the base already holds the change's `Close`, `checkout` warns that closing here archives it
  and runs its deploy again.
- A factory run's records are vouched for in the git common dir of the machine that made them. The
  factory finds the change here, but trusts no earlier gate or build record.
- With `land = "pr"`, close still refuses a branch pushed by hand and never proposed. `checkout`
  prints that when it makes such a worktree.

**Boundaries.** Always: check what the branch holds before writing. Ask first: nothing, since the
command is the person's request and Claude Code prompts for it. Never: push, force, move or reset an
existing branch, claim a number, or write in the main checkout's tree.

## Contracts touched

- **`PROPOSALS` is "written by close alone". This changes, and approving the spec approves it.**
  `checkout` also writes it, through `closing.py`, under the same lock and only from a `Close` commit
  close itself made. The comment on `PROPOSALS`, `closing.py`'s docstring and `AGENTS.md`'s *Landing
  through a pull request* say so. `tests/test_proposal_lifecycle.py` gains the new function's row in
  `PASSES_ON`, which it demands of any function that reads the record.
- **`scripts/closing.py` is `[review] sensitive`**, so the change gets the deep review.
- **Only the named steps push.** `checkout` only reads the remote.
- **One yes covers a proposed change's later runs.** That yes stays on the machine it was given on
  (R9).
- **Paths and the base branch.** Every folder path is built from `work_rel()`, no git call names
  `main`, and `trunk_refusal()` is asked first.
- **Numbering.** Nothing calls `claim()` or a tracker's `claim()`. The new worktree counts in
  `_worktree_highest()`, as any open change does.
- **Host commands.** `worktree_setup` runs from the base branch's config with `host_env()`, as every
  core host command does. For `new`, the intent skill still runs it.
- **Writes before a WAIT.** Unchanged: no skill runs `checkout`.
- **Windows.** `encoding="utf-8"`, `newline="\n"`, `as_posix()` for paths shown, and no `shell=True`.

## Alternatives rejected

- **Documenting `git worktree add` instead of adding a command**, the subtraction. It checks out the
  `Close` commit, without the folder, and close then refuses for want of a record.
- **Tracking the remote's branch**, as the intent words it: it breaks close's last step and makes
  `git pull` destructive.
- **Having close rebuild the record itself.** Close would then trust any `Close` commit it finds on
  a remote branch, on every machine. An explicit command keeps that a person's act.
- **Recording the pull request's number at checkout.** With no deploy or cleanup configured, close
  would take the change as already approved here and ask nothing.
- **A new `/sdlc:checkout` skill.** A plain request is consent to the step it names, and the command
  makes only a local worktree. A skill would add a WAIT, a process-map node and a paid case for one
  command.
- **Granting the command to the status skill**, which is read-only.
- **Only with `land = "pr"`.** The branch says whether it was proposed, so the key needn't be read,
  and a hand-pushed branch costs nothing more to support.
- **Writing the higher of the two counters in the worktree.** It leaves a shipped change's worktree
  dirty, which close refuses. Two counters that differ are already settled to the higher at a rebase.
- **Letting close take a hand-pushed branch when the local one holds all its commits.** It loosens
  close's rule on commits it didn't push, for changes made by `new` too, so it is a change of its
  own.

## Verification

- `uv run --group dev pytest tests/test_checkout.py -q`: every test passes.
- `uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py
  tests/test_adoption.py tests/test_sdlc.py tests/test_modules.py -q`: passes, with only the added
  lines R25 allows.
- `./check.sh`: green, with ruff, the formatter, the whole suite and `claude plugin validate
  --strict`.
- `sdlc.py accept NNN`: the two `checks.md` sections pass.

For the person, never a requirement's check:

- On a real repo with `land = "pr"`: propose a change, clone the repo elsewhere, run `sdlc.py
  checkout NNN`, then `/sdlc:close NNN`. It should name the same pull request and ask its question.
- The status skill's case, a paid run, if ship's `Skill evals:` line calls for it.

