The kept docs line is fixed. I've stopped short of the person's direction, because it changes R4, the rule I built from.

# Build report: 784, round 2

## Kept changes
- **docs, C5 (`docs/REFERENCE.md`, the `■ Pull requests no change owns` paragraph):** The paragraph now matches `_unowned_step()`:
  - A pull request that conflicts, has changes requested or has checks failing is the person's only when a bot wrote it (`fix or close it on GitHub`). A fork's or anyone else's then reads `waits on its author`.
  - Otherwise a bot's and a fork's are the person's: `/sdlc:review-pr N` until it is approved, then `merge it on GitHub` with auto-merge off, or `update its branch on GitHub` when it is behind.
  - Anyone else's in the repo is information: `waits on review`, `waits on its author to merge it` or `waits on its author`. The missing `waits on its author to merge it` step is now in.

No code changed this round, so there is no broken run to report. The paragraph's `checks.md` greps still pass.

## The person's direction
R1 says to also list a pull request whose branch is only named like a change, such as `120-hotfix`, when no such change exists. That contradicts R4. R4 leaves out the repo's own pull request on any branch with a change's name (`DIR_RE`), and its check counts `012-sort-drafts` as owned. I haven't built over it. The tree is as round 1 left it, with R4 as approved.

- DECISION: [blocking: spec] R1 against R4: list a pull request on a branch named like a change when no change of that name exists? Recommend changing R4.
  - OPTION: change R4 to: `sdlc.unowned_proposals(listing, owned)` stays pure, and leaves out an entry only when it isn't a fork's and its branch is `RELEASE_BRANCH`, a full match of `RECORD_BRANCH_RE`, or in `owned`. `owned` is the names of the change folders here and of the teammates' changes `remote_proposals()` lists. `remote_proposals()` stops listing a branch named like a change whose number a change here, or a `Close` or `Drop` on the base branch, gives another name. So `120-hotfix`, where change 120 is `120-sort-drafts`, is listed here and not under On the remote, and so is one whose own change was closed or dropped. Check: `test_which_pull_requests_no_change_owns` gains four cases, each listed: `120-hotfix` with `120-sort-drafts` here, with `Close 120-sort-drafts` on the base branch, and with `Close 120-hotfix` on it. It also gains `012-sort-drafts` with nothing here, owned. R2's `WAYS` gains `its number another change's`, not shown. — Pros: it covers the example and the ended changes, and adds no GitHub call. Cons: a name whose number nothing here has used still reads as a teammate's change, because only its branch could say, and a waiting teammate's branch tip is its `Close` commit, which holds no folder.
  - OPTION: keep R4 — the spec as approved: a branch named like a change is never listed here; such a pull request shows under On the remote, or nowhere when its change has ended
  - WHY: it is the narrowest rule local refs can decide. The base branch's history is already walked whenever such a branch is listed, so the board's poll gains nothing heavier.

## Evidence

- `uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py`: 23 passed. These cover the retired-phrasing and nothing-local rules on the edited paragraph.
- `uv run --quiet --script scripts/sdlc.py accept 784`: every check `"passed": true`, `"warnings": []`.
- I didn't run the full suite, since only REFERENCE.md changed; the round's gate runs on it.

Ownership now follows the decided R4 (D3). The full gate passed, remotely and here, and the acceptance checks pass with no warnings. Nothing is committed.

# Build report: 784, round 3

- BUILT: D3: `sdlc.unowned_proposals(listing, owned)` stays pure. It leaves out the repo's own pull request only when its branch is in `owned`, is `sdlc-release`, or fully matches `RECORD_BRANCH_RE`. `owned_changes()` gives `owned`: the change folders here plus the teammates' changes `remote_proposals()` lists. `remote_proposals()` stops listing a branch whose number another change here, or a `Close`/`Drop` on the base branch, holds under another name (`_numbered_otherwise()`). So `120-hotfix` beside `120-sort-drafts`, and a branch whose own change was closed or dropped, are listed as no change's. Status, the board and `intake` all pass `owned` in.

## What changed
- **`remote_changes()`:** It applies the same number rule, so a fetched `120-hotfix` no longer appears under On the remote. The decided R4 says it is "listed here and not under On the remote", and without this a fetched branch would still show there.
- **Worktree listings:** `owned_changes()` and `remote_changes()` now take the worktree list status and the board already hold. My first gate run failed `test_each_command_lists_the_worktrees_once[status]` and `[board]`, because they listed the worktrees twice; this fixed it.
- **`docs/REFERENCE.md`:** The status paragraph names the new ownership rule with the `120-hotfix` example. The On the remote paragraph says a branch whose number another change holds is left out.

## Tests
- `test_which_pull_requests_no_change_owns` is rewritten. Each case sets up a repo, computes `owned` through `remote_proposals()` and `owned_changes()`, and then calls `unowned_proposals()` with git and the tracker blocked. It now has 11 cases, each for the repo's own and a fork's:
  - owned: a teammate's change with nothing here, a change folder here, and the release, retrospective, setup and register branches;
  - listed: `bump-drafts-lib`, and four `120-hotfix` cases (`120-sort-drafts` here, `Close 120-sort-drafts` on the base branch, `Drop 120-sort-drafts` on it, `Close 120-hotfix` on it).
  - The decided check names three `120-hotfix` cases and counts four, so I took the `Drop` case as the fourth.
  - It is no longer marked `portable`, because it builds git repos.
- R2's `WAYS` gains `its number another change's` (not shown).
- New: `test_a_branch_whose_number_is_another_change_s_is_none_on_the_remote`. A fetched `120-hotfix` beside `120-sort-drafts` is not under On the remote, and its pull request is listed under `■ Pull requests no change owns`.
- The other calls to `unowned_proposals()` now pass `owned`.

## Broken runs
- With `_numbered_otherwise()` always false, five tests failed on their assertions:
  - `teammate_s[its number another change's]`;
  - three `no_change_owns` cases (`its number a change here`, `closed on the base`, `dropped on the base`);
  - the new On-the-remote test.
- With `_owned_branch()` owning by name again (`DIR_RE.match`), four `no_change_owns` cases failed with `[] == [7]`: the three above plus `its own change closed`.
- Both are restored, and those tests pass again.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q -p no:randomly tests/test_pr_reading.py -k "no_change_owns or teammate_s or number_is_another or holds_them_apart"`: 36 passed.
- `uv run --group dev pytest -q tests/test_git_reads.py`: 45 passed, after passing the worktree list through.
- `uv run --group dev ruff check scripts tests`: clean. `ruff format`: no changes.
- `factory.py check 784`:
  - first run: red on `test_each_command_lists_the_worktrees_once` (`status`, `board`);
  - second run: "Remote gate passed: run 52899802504", "✔ Validation passed".
- `uv run --quiet --script scripts/sdlc.py accept 784`: `"passed": true`, `"warnings": []`.
- `git grep -n "change's name|named like a change"` over the docs, skills, README and the two docstrings found nothing else stating the old ownership rule.
