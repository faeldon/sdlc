---
id: 610
slug: trust-what-is-committed-and-trusted
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 610 — The leak scan reads what is committed, a drop reads only trusted comments, and an unreachable skip goes · plan

> Written by the builder after reading the code: what changes, in what order, what proves it, and
> what a revert would leave.

## Files to change

- `plugins/factory/scripts/train.py`: `pushed_leaks()` lists the paths `fork..HEAD` changes as
  well as `fork..` the working tree, and reads each one's text as `HEAD` commits it
  (`git cat-file blob HEAD:<path>` through `factory._git_call()`, so `git_env()`) as well as
  from the working tree, in a new `_pushed_texts()`. Hits are the union, by line, so reading the
  commit only adds hits (the intent's constraint). The landing gate runs on the stacked commit,
  so `HEAD` is what is pushed.
- `scripts/sdlc.py`: no edit. `issue_drop()` already keeps an overflow `intent.md` comment only
  from a `TRUSTED` author (590 patch R1), and
  `tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone` pins it.
- `scripts/register_github.py`: no edit. `_post_once()`'s `there()` skip is reachable and kept:
  unlike `_Run.once()`, no fresh read stands before it, so a verdict that landed and lost its
  answer is found only by `there()`.
- `tests/test_train.py`: `test_the_leak_scan_reads_what_the_landing_pushes`, three cases.
- `tests/test_register_github.py`: `test_a_stopped_verdict_posts_once`.
- `docs/REFERENCE.md`, `plugins/factory/README.md`: the gate's scan says it reads the committed
  text and the working tree's.

## Work order

1. The leak scan: tests (symlink, dirty tree over a committed hit, uncommitted hit), then
   `_pushed_texts()`.
2. `_post_once()`: the rerun test, run against today's code; it passes, so the skip stays.
3. `issue_drop()`: confirm the existing test fails with the filter removed; nothing to build.
4. The two docs.

## Tests

- Leak scan, committed bytes: `[symlink]` (a committed symlink whose target text holds a term,
  pointing at a clean file) and `[dirty]` (a committed hit under a clean working tree), each red
  on the old code.
- Leak scan, no hit lost: `[uncommitted]` (a term in a tracked file's uncommitted text), green
  before and after.
- Trusted drop comments: the existing
  `test_a_drop_s_reason_is_read_from_a_member_s_comment_alone`.
- `there()` reachable: `test_a_stopped_verdict_posts_once` (the post lands, its answer is lost,
  the rerun posts nothing more), red with the skip removed.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo.
