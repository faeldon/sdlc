---
id: 534
slug: release-through-a-pull-request
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 534 — Release lands through a pull request when the repo lands changes that way · plan

## Files to change

**Code**

- `scripts/run_records.py`: `RELEASE_LIFECYCLE` and `release_state()`, which asks
  `proposal_state()`. Guards: `begins` (no release in flight), `refreshes`, `finishes`.
- `scripts/sdlc.py`:
  - beside `PROPOSALS`: `RELEASE_RECORD`, `RELEASE_BRANCH`, the reader `release_proposal()` and
    `release_said()`, `status`'s words.
  - `_base_land()`: `[git] land` from the base branch's commit (`_config_at()`), for release and
    publish.
  - `cmd_release()` split: `_release_plan()` works out the plan and its report into a `_Release`;
    `_release_edits()` lists the steps that edit files (`_run_release_command()` is the one place
    they run a host command); `_restore_release()` puts the checkout back. Both endings call these.
  - `cmd_publish()` and `_publish_unit()`: one shared test of a base past an unpushed tag,
    `_tag_may_trail()`.
  - `print_status()`, `_print_units()`: the release in flight in place of the next-release line.
  - `cmd_unreleased()`: `in_flight`, only while a release waits. Found while writing the skill: a
    merged release reads there as `missing`, which the skill answers with a tag to make by hand.
- `scripts/closing.py`: the pull request's ending, from `_release_pr()` down, on a `_ReleasePr` that
  has the attributes close's readers use. Reused as they are: `_read_base()`, `_remote_tip()`,
  `_local_ahead()`, `_move_base()`, `_held_here()`, `_replayed()`, `_git_bytes()`, `_seen()`,
  `_commands_key()`, `_push_plan()`, `_push()`, `_main_lock()`. `_push_change()` accepts
  `sdlc-release` too, and an empty commit deletes the branch. Two pieces of close's refusals come out
  as `_others_commits()` and `_no_rebase_merge()`, which both callers use.

**Skills**

- `skills/release/SKILL.md`, `skills/release/pull-request.md` (new), `skills/status/SKILL.md`,
  `skills/publish/SKILL.md` (one clause: a base past the tag).

**Tests**

- `tests/test_release_pull_request.py` (new), `tests/test_release_lifecycle.py` (new).
- `tests/test_skills.py`: the push guards and R18. `tests/test_modules.py`: registrations, one of
  them in `KEPT_APART`: `holding.py` has a `release_state()` of its own, of another meaning.
  `tests/test_proposal_lifecycle.py`: `release_state()` in `PASSES_ON`.

**Docs**

- `docs/REFERENCE.md`, `docs/PROCESS.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `README.md`,
  `AGENTS.md`, and the docstring of `closing.py`.
- Patch round 1 (R2): `AGENTS.md`'s Architecture section goes from 400 lines to 386, eight under the
  394 it had before this change. *Closing*, *Releasing*, *Retrospectives* and *The board* keep their
  rules and leave the detail to `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and the docstrings of
  `closing.py`, `retro.py` and `board.py`, which already held it.
- `checks.md` (new): R22.

## Work order

1. **The split.** `cmd_release()` into the plan, the edits and the local ending, no behaviour
   change. The three existing release test files stay green, unedited.
2. **Propose and wait.** The lifecycle table, the record, the way chosen, the refusals, the push's
   new name, the commit off an index of its own, the checkout put back, the pull request, the wait.
   R2 to R8.
3. **Remake.** The base moved, another plan, `--approved`, kept flags, closed and proposed afresh.
   R9, R15.
4. **Finish.** The shape, late changes, tags, notes, the tag's push, the branch's removal, stops at
   each step, units. R7, R10 to R14, R16.
5. **What is said.** `--check` and its questions, `status`, the lifecycle tests. R17, R19, R20.
6. **Publish.** R21.
7. **Skill, policy and docs.** R18, R22, the push guards, the diagrams and the restated lists.

## Tests

In `tests/test_release_pull_request.py` unless named. Each requirement gets a broken run.

- R1: `git` and `gh` spied on over a local `--check` and run; the three existing files.
- R2: `land` committed and not, an unknown value, a release finished after the key goes back.
- R3, R4: compared with a local release of a copy of the repo; the checkout before and after.
- R5: one parametrized refusal test. R6: the push called with each name and lease.
- R7: stopped before and after each write, on the way to proposing and to finishing.
- R8, R9, R15: the open, moved, changed, closed and reopened states.
- R10 to R14, R16: merged by `_merge()` in each shape, with a base that moves around it.
- R17, R19: `--check` compared before and after in each state; `status` by state with `gh` counted.
- R18: `tests/test_skills.py`. R20: `tests/test_release_lifecycle.py`, `tests/test_lifecycles.py`,
  `tests/test_proposal_lifecycle.py`. R21: publish with units and without. R22: `checks.md`.

## Decisions taken while planning

- **What the record keeps of a push that never went.** A remake that stops before its push leaves
  GitHub holding the earlier commit, which can still merge. The record keeps that commit's own plan
  (`was`) until the push goes, so the finish tags what merged and not what was about to replace it.
- **`moved` holds the plan too.** `stale` is a moved base, an unfinished push, or a plan other than
  the approved one, so one state answers for `--version` and `--unit` naming another release.
- **A file only the disk has is refused, not taken** (round 1's review). A proposal takes its new
  files off the disk, so an uncommitted changelog or version file, or an untracked file `after_bump`
  staged, stops it. A local release is unchanged: it commits them and they stay.
- **The key holds the base branch too** (round 1's review), since the question names it.
- **Host commands aren't run again for a commit already made** for the same base and plan: a rerun
  after a stop pushes that commit.

## Rollback

`git revert` covers the code. It doesn't cover a release in flight in a host with `land = "pr"`:
its pull request and `sdlc-release` stay on GitHub, and `sdlc-release.json` and
`refs/sdlc/proposed/sdlc-release` in the git common dir. Close the pull request, then `git push
<remote> :sdlc-release`, `rm "$(git rev-parse --git-common-dir)/sdlc-release.json"` and `git
update-ref -d refs/sdlc/proposed/sdlc-release`. One already merged keeps its commit on the base
branch: tag it with `git tag -a <tag> <commit>`. A tag already pushed stays pushed.
