---
id: 527
slug: land-through-a-pull-request
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 527 — Close can land a change through a pull request · plan

> Written by the builder after reading the code the spec names, and kept true to what was built.
> Read by the reviewers, beside spec.md.

## Files to change

Code:

- `scripts/sdlc.py`: `CONFIG_KEYS["git"]["land"]`, its warning in `load_config()`, and its line in
  `cmd_config()` only when it isn't `local`. The record's readers beside `deploy_record()`
  (`proposals()`, and `proposal_said()`, the words `status` and the board share). `cmd_drop()`
  takes a shipped change with an unmerged proposal (`_undroppable()`), names it as `pull_request`,
  and `REACHED` gains `shipped`. `closed_changes()` gives
  `measured_at`; `_change_base()` counts from `commits=`. `cli_close` gains `--unrecorded`, and
  `pr-check` is a new command, its body `closing.cmd_pr_check()`. Reused: `_config_at()`, `_replace_json()`, `git_env()`,
  `_remote_sha()`, `next_entry_ids()`, `findings_entries()`, `_preview_cut()`, `tracker()`.
- `scripts/closing.py`: the PR mode, as steps on `_Close`: the refusals, the fetch, `Close` commit
  through a temporary index, `_push_change()`, propose, wait, refresh, finish, `--unrecorded`, and
  the drop of a proposed change. Reused: `_close_refusals()`, `_output_refusals()`,
  `register_plan()`, `measure_change()`, `_step_*`, `_hold_deploy()`, `_handoff()`. `_close_commit()`
  gives up its message building to a function both share.
- `scripts/run_records.py`: `PROPOSAL_LIFECYCLE` and `proposal_state()`.
- `scripts/trackers/github.py`: `propose()` and `proposal()`, and two optional methods the spec
  doesn't name: `owns()`, whether the change's number is its own GitHub issue, since the PR's
  `Closes #N` would otherwise close somebody else's, and `closing()`, the `Closes #N` lines, which a
  standing test keeps out of core. `command.py` is not edited: it lacks them, which R6 tests.
- `scripts/retro.py`, `templates/retro.md` untouched: the PR block is added to `{{speed}}`'s text only
  when a change in the window landed through one. Spans end at `measured_at`.
- `scripts/board.py`, `scripts/board.html`: the Landing line and the PR's link.
- `.sdlc/setup.json`: `sdlc.py record`, since the new key is setup drift here until it runs.
- `scripts/metrics.py`: the docstring's contract gains `Sdlc-LandedVia`.
- `plugins/factory/scripts/`: `landing.py` (`CLOSE_KEYS`, `pr_mode_refusal()`, `land-check`, `land`,
  `land --close`, so a train under way when the key turned on can't propose),
  `train.py` (`--begin`), `autopilot.py` (`--preview`, `--begin`).

Tests: `tests/test_pull_request.py` and `tests/test_proposal_lifecycle.py` (new),
`tests/conftest.py` (the fake `gh`'s `pr` commands and GraphQL), `tests/test_skills.py` (the push
guards, the question's source), `tests/test_modules.py` (closing's names and its git environments),
`tests/test_board.py` (the drawer's link), `tests/test_land.py`, `tests/test_train.py`,
`tests/test_autopilot.py`, and 523's lists in `tests/test_stage_lifecycle.py` and
`tests/test_deploy_lifecycle.py`.

Docs: `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `AGENTS.md`, `docs/FEATURES.md`,
`docs/PROCESS.md`, `skills/close/SKILL.md`, `skills/close/pull-request.md` (new),
`skills/drop/SKILL.md`, `closing.py`'s docstring, the factory's README, and `checks.md`.

## Work order

Each slice ends with its own tests green and local mode as it was.

1. **The key** (R1, R3's reading): `git.land`, its warning, `config`'s line; close reads it from the
   base branch's commit and refuses another value. Local mode is untouched (R2).
2. **The tracker** (R4, R5): the fake `gh`, then `propose()` and `proposal()`.
3. **Propose** (R6 to R14): the refusals, the fetch, the `Close` commit on a temporary index, the
   leased push, the PR, the record, and a rerun from each stop.
4. **Wait, refresh, land** (R15 to R22): one run per state, `--check`'s question and `asks`,
   `--unrecorded`, the drop.
5. **The readers** (R23 to R27): `measured_at`, `_change_base()`, retro, `status`, the board, the
   lifecycle table.
6. **The factory, `pr-check`, the skill and the docs** (R28 to R31).

**The rest of R27, built in round 2.** Its harness (`tests/lifecycles.py`), `STAGE_LIFECYCLE` and
the *Lifecycles* section of `docs/PROCESS.md` are change 523's, which landed on `main` during round
1; the person had the branch brought up to date (D1). On it: `tests/test_proposal_lifecycle.py`,
which builds each state from a real proposal, remote and fake pull request, runs close on each,
shipped and dropped, and holds a cell per state for each function that reads one;
`STAGE_LIFECYCLE`'s `shipped` to `dropped` by `drop`; both diagrams; and the new functions in 523's
own lists (`tests/test_stage_lifecycle.py`, `tests/test_deploy_lifecycle.py`). `proposal_state()`'s
direct tests moved from `tests/test_pull_request.py` to the new file, beside the table's. The two
conflicts, `_checkout_refusals()` in `closing.py` and `_train_begin()` in `train.py`, kept both
sides: each reads 523's table, and the train still refuses `land = "pr"` first.

**Round 1's review, answered in round 2:**

- `_unmerged()` refuses to finish, `--unrecorded` too, over work the pull request merged without: in
  `--check`, before the run's first write, and again right before the branch moves. It reads the
  branch against the commit close last pushed, which is what merged, not the record's `commit`,
  which a stopped refresh can have moved on.
- `--check` prints `approves`, a key to the commands its question names, and the run takes it as
  `--approved`. `_agreed()` is the one rule: a run records or runs only the commands a yes named, by
  that key or by the record. A run without one still proposes, waits and refreshes, which run no
  host command, and leaves `approved` as it was.
- `_base_moves()` lists what the change itself deletes beside what the base's move does, always.
- A wrong merge is found before anything is moved, and recorded, so `status` says it.
- `status` and the board name `/sdlc:close` on a change waiting on review, and say when auto-merge is
  off (D6). A drop reads the pull request again when it finds none open to withdraw, and auto-merge
  names the commit close pushed.

## How the hard parts work

- **Which way a close goes.** A recorded proposal decides first, then `land` in the base branch's
  committed config. A change that turns the key on lands locally, since the base didn't hold it.
- **The commit without a checkout.** `read-tree` of the change's tip into a temporary index, the
  folder's paths dropped, the register's new blob added, `write-tree`, `commit-tree`.
- **Held ids that clash (R11)** are renumbered in the held text before `register_plan()` reads it, in
  one pass, so `register_plan()` and its local refusal don't change.
- **Shipped again, or only a moved base (R16).** The recorded change's patch and message against the
  branch's: the same means the base moved alone, so the first `Close`'s measured trailers and author
  date are kept. It is read from the commits, so a stop in between can't confuse it.
- **The shape (R18).** The subject, one parent each, the count, the PR's head, and each tree against
  `git merge-tree --write-tree` replayed on the merged parent.
- **`asks` (R22)** is false only for a recorded PR whose approved deploy and cleanup are the ones the
  run would use, with the change not shipped again.

- **What the PR's text shows.** The record keeps one field more than the spec's table, `told`, the
  change's commit whose text GitHub has, so a refresh stopped before it told GitHub is finished.
- **A deploy or cleanup no yes named** is refused before the finish, whoever fetched it, so the next
  question names it.
- **`--unrecorded` keeps `refs/sdlc/proposed/NNN-slug`**, reported as `artifacts_kept`: after a
  squash nothing else holds the change's folder.

## Tests

In `tests/test_pull_request.py` unless named: one or more tests per requirement, each named for it
in its docstring. R2 is also the five unedited suites. R12 and R30 are in `tests/test_skills.py`,
R28 in `tests/test_land.py`, `tests/test_train.py` and `tests/test_autopilot.py`. R26's
drawer link is in `tests/test_board.py`. R27 is `tests/test_proposal_lifecycle.py`, with its stage
row in `tests/test_stage_lifecycle.py` and its diagrams in `tests/test_lifecycles.py`. R31 is `checks.md`, and so is that the five local suites were
left unedited. GitHub itself is only exercised by the person's trial in the spec's Verification.

## Rollback

`git revert` covers the code. It doesn't cover a host already in PR mode: set `land` back to
`local`, and finish or drop each proposed change with this version first, since an older one can't
read `sdlc-proposals.json`. Left behind in the git common dir are that file and
`refs/sdlc/proposed/*`, harmless and removed with `git update-ref -d`. Remote branches and PRs stay
on GitHub until the person closes them.
