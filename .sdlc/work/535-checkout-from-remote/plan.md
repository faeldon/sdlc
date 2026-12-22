---
id: 535
slug: checkout-from-remote
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 535 — A change in review can be picked up on another machine from its remote branch · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `cmd_checkout()` and `cli_checkout()` after `cli_new()`, with its helpers
  `_remote_branches()`, `_checked_out()`, `_checkout_target()`, `_checkout_commit()`,
  `_branch_elsewhere()`, `_elsewhere_proposal()`, `_make_checkout()` and `_run_worktree_setup()`;
  `_add_worktree()` also takes a branch that exists; `HELP_ORDER`; the comment on `PROPOSALS`;
  `proposal_said()` for an entry with a `url` and no `number`; `_undroppable()`, which reads that
  entry too; `remote_changes()` and `_ended_on_base()`; `cli_status()` and `print_status()`;
  `_write_state()`, whose temp file is always made new.
- `scripts/closing.py`: `proposed_entry()` and `adopt_proposal()`; `_read_proposal()` and
  `_close_dropped()` refuse an unreadable pull request the entry has a `url` for; the docstring.
- `skills/status/SKILL.md`: what `■ On the remote` is and what to do with it.
- `docs/REFERENCE.md`, `docs/FEATURES.md`, `AGENTS.md`: the command, its limits, who writes the
  proposal record.
- `tests/test_checkout.py` (new), `tests/test_proposal_lifecycle.py` (rows in `PASSES_ON`),
  `tests/test_modules.py` (names in `CLOSING_NAMES`).
- `.sdlc/work/535-checkout-from-remote/checks.md` (new): the two checks of R24 and R25.

**Reused:** `trunk_refusal()`, `_change_trees()`, `_used()`, `names_change()`, `_config_at()`,
`frontmatter_list()`, `_read_number()`, `_write_state()`, `ids_mode()`, `archive_unavailable()`,
`metrics.parse_trailers()`, `_sh()`, `host_env()`, `_own_group()`, `_communicate_whole()`,
`_replace_json()`; in `closing.py`, `_ask_remote()`, `_main_lock()`.

**The module line (D1).** The Design has `sdlc.py` call `_ask_remote()`, `proposed_entry()` and
`adopt_proposal()` in `closing.py`, and
`tests/test_modules.py::test_the_line_between_script_and_module_holds` fails on any function
`sdlc.py` calls there that its `CLOSING_NAMES` doesn't list. R25, as D1 changed it, allows added
lines in that file, so the three names are listed there.

## Work order

1. **A worktree from a remote branch**: `checkout` on a hand-pushed branch and on a proposed one
   (one commit back from its `Close`), every refusal of R6 and R7, the counter.
2. **The proposal record**: written before the worktree and taken back when that fails; close goes
   on from the second machine; a pull request that can't be read refuses.
3. **`worktree_setup`**: from the base branch's config, after the worktree, its failure a warning.
4. **Finding it**: `status`'s section, the skill's paragraph, the docs and `checks.md`.

## Tests

All in `tests/test_checkout.py`, on `test_pull_request.py`'s scratch repo, bare remote and fake
`gh`, with "the second machine" a clone of the remote.

- R1, R2, R3, R4: the worktree, the branch's commit, no upstream, an existing branch kept.
- R5: the forms of the number, a unit test marked `portable`.
- R6, R7: one row a refusal, each comparing refs, record, worktrees and files before and after.
- R8, R9, R10, R14, R15: the record against the first machine's own, and each way it is written.
- R11: close, a dropped close and `drop` on an unreadable pull request; `drop`, and the close of an
  earlier drop, on one another machine refreshed that then merged.
- R12: `proposal_said()`, `portable`.
- R13: a close that waits, one that refreshes, one that finishes, and one after a teammate pushed to
  the pull request since the checkout; folding their commit needs 533, so that test is skipped
  until this sits on it.
- R16, R17: the setup's config, working folder, count, and each way it fails.
- R18, R19: the main counter's bytes, `next`, and the worktree's own counter, never written through
  a symlink the branch holds.
- R20, R21: `status`, `preflight`, `base`, the factory's `find_change()`; a local close.
- R22, R23: the permission lists; the section's four cases, no fetch.
- R24, R25: `checks.md`.

## Rollback

`git revert <sha>` takes the command away. What a run of it already made stays, on that machine
alone: a worktree (`git worktree remove .claude/worktrees/NNN-slug`), its branch (`git branch -D
NNN-slug`, the remote still holding it), a remote-tracking ref, an entry in the git common dir's
`sdlc-proposals.json` and the ref `refs/sdlc/proposed/NNN-slug` (`git update-ref -d`). Close as it
is today reads such an entry as its own, so a change part way through still finishes. Nothing is
pushed or published.
