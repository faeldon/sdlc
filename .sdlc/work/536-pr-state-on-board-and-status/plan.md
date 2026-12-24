---
id: 536
slug: pr-state-on-board-and-status
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 536 — The board and status show each pull request as GitHub has it, and teammates' open ones · plan

> Written after reading the code; updated when the build departs from it.

**Two parts.** R1–R12 don't rest on 535-checkout-from-remote, and were built first (slices 1–4).
R13–R18 do: `sdlc.py checkout`, `status`'s `■ On the remote`, and the rule for what the base holds no
`Close` or `Drop` of (`_ended_on_base()`) are all 535's. Slices 5 and 6 waited for it (D1), and are
built on it now that it has closed and this branch holds the base that has it (R1, the person's).

## Files to change

Code, slices 1–4:

- `scripts/trackers/github.py`: `PR_FIELDS` gains `reviewDecision` and `mergeStateStatus`;
  `proposal_of(pr)`, the one mapping, taken out of `proposal()`; `proposal(ref, timeout=None)`;
  `open_proposals(base, limit, timeout)`.
- `scripts/pr_reading.py` (new): `PR_CACHE`, `PR_EVERY`, `PR_TIMEOUT`; which entries are asked
  about, the newest usable reading of each, what is due, the bounded refresh, the write, and what is
  shown. Bound to `sdlc.py` as `ci_reading.py` is.
- `scripts/sdlc.py`: load it; `proposal_said(..., reading=None)`, `proposal_facts()` and
  `_proposal_step()` beside it; `cli_status()` reads after CI; the `READ_ONLY` comment.
- `scripts/board.py`: `pull_readings()`, its memory, lock and one background thread; `_entry()`
  takes the change's reading; the docstrings that say it makes no call.

Docs: `AGENTS.md` (*Modules loaded by path*, *Landing through a pull request*, *Updates*),
`docs/REFERENCE.md`, `docs/CONTRIBUTING.md` (Layout, *Writing a tracker*), `docs/FEATURES.md`,
`skills/status/SKILL.md`, `skills/close/SKILL.md`; `checks.md` for R22.

Tests: `tests/test_pr_reading.py` (new); `tests/conftest.py`'s fake `gh` (the listing, a slow or
held `pr` call that records itself before it waits); `tests/test_pull_request.py`'s one test the
Design names; `tests/test_proposal_lifecycle.py`'s `PASSES_ON` rows; the module lists in
`test_modules.py`, `test_sdlc.py`, `test_windows.py`, `test_work_folder.py`;
`test_agents_md_names_every_state_write`.

Slices 5 and 6: `scripts/pr_reading.py` (`PR_LIMIT`, and the listing as one more reading, under
`LISTING`), `scripts/sdlc.py` (`remote_proposals()`, the one rule and words `status` and the board
share, and 535's section), `scripts/board.py` (`remote_changes`, `remote_note`),
`scripts/board.html` (`remoteSection()`; the drawer's copy handler, now shared),
`tests/test_board.py`, `checks.md`. And three tests that must know of the new code:
`tests/in_process.py`'s `RESET` (the board's memory, which a new process starts without);
`tests/test_stage_lifecycle.py`'s `NAMES` (`board.state` asks which changes are shipped); and
`tests/test_release_pull_request.py`, whose `status` may now make the one listing, and still never
looks at the release's own pull request.

**Reused, not re-derived:** `_replace_json()`, `_checked_now()`, `git_common_dir()`, `proposals()`,
`tracker()`, `run_records.proposal_state()`, `behind_trunk()`'s count already on each record; and
535's `remote_changes()` and `_ended_on_base()`.

## Work order

1. **The tracker** (R12, and R1's inputs): the mapping, the three keys, the timeout, the listing.
2. **The words** (R1–R3): `proposal_facts()`, `_proposal_step()`, `proposal_said()`'s `reading`.
3. **`status`** (R1, R4–R7, R19): the module, the cache, the shared time limit, the call.
4. **The board** (R1, R8–R11, R19): the memory, the thread, the merge with the cache. Then the
   module lists, R20, R21 and the docs these four slices make true.
5. **`status`'s remote lines** (R13, R14, R16, R18): the listing's cache entry, joined to
   `remote_changes()` by branch.
6. **The board's section** (R13, R15–R18), and the rest of R22.

Decisions made while reading:

- A cached entry dated ahead of now is dropped as it is read. Left in, it would always be "newer"
  than the board's memory, and every poll would ask again.
- A call is started only with a tenth of `PR_TIMEOUT` left, since one given less would only time out
  and be kept as a failure for `PR_EVERY`.
- A reading that isn't in yet is said on the board too, `(not read yet)`, as in `status`: the spec's
  *Always: say when a reading is unknown*. The listing's section says the same.
- The listing is asked after a change's own pull request that is as old, so a slow GitHub costs the
  person's own state last. It is read where nothing is proposed here too.
- `/state.json` has `remote_note` beside `remote_changes`: R15 fixes what each of those holds, and
  R18's reason is of the list, not of one change.

## Tests

- R1: each table row, read in `status` and on the board. R2: every pair, pure. R3: a row each, pure.
- R4, R5, R6, R7: calls counted on the fake; a row per failure; a hanging `gh`; the record's bytes.
- R8, R9, R10, R11: the fake held open while the board is polled; twenty polls; the common dir and
  checkouts compared; `column` and `needs` with and without a reading.
- R12: a fork's, a closed one, another base, and a cut listing.
- R19: `land` unset and `local`, targets `none` and `command`, `vet` and `status --json`.
- R20: `tests/test_proposal_lifecycle.py`. R21: `test_agents_md_names_every_state_write`.
- R13: a row for each way out, and one whose tip is its `Close`. R14: a branch fetched with a pull
  request, one never fetched, one with none; 535's `tests/test_checkout.py`, unedited. R15, R17: the
  page's section under node. R16: `status`, `/state.json` and the page's counts with and without
  one, and what `column()` and `needs_of()` are given. R18: a failed listing and a cut one, in both.
- R22: `checks.md`, *The docs say GitHub is read*.

## Rollback

`git revert <sha>` covers the code. It leaves `sdlc-pull-requests.json` in the git common dir, which
nothing else reads: `rm "$(git rev-parse --git-common-dir)/sdlc-pull-requests.json"`. Nothing is
written on GitHub or in close's record.
