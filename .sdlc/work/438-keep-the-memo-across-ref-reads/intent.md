---
id: 438
slug: keep-the-memo-across-ref-reads
tier: 1
impact: patch
stage: shipped
created: 2026-12-18
opened: 2026-12-18T04:41Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-3
depends_on:
serves: [O5]
origin: self
---

# 438 — Keep the retro memo across `-c k=v`, `tag` and `for-each-ref` reads, in the factory's and core's pinned classifier together

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

While a git memo is open (`git_memo()`), every git read the scripts make is classed by
`_git_class()` (`plugins/factory/scripts/factory.py`, with a pinned copy in `scripts/sdlc.py`,
`test_core_s_git_class_is_the_factory_s`): `keep` answers are reused, `pass` reads run every
time, and anything else counts as a `write`, which empties the whole memo before it runs. Today
only `rev-parse`, `show`, `log`, `merge-base`, `rev-list`, `cat-file`, `ls-tree`, a two-revision
`diff`, `branch --show-current` and `worktree list --porcelain` are kept.

429 (*escape figures read fairly and records read once*) left eight repeated reads in a
retrospective, each because a pure read in between is classed as a write and empties the memo:

- `retro.py`'s `_workarounds()` runs `git -c core.quotePath=false log …`. The classifier takes
  `-c` as the verb, so a plain `log` becomes a write.
- `tag --contains` and `tag --merged` (the release a change reached), `tag --list`, and
  `for-each-ref` (`_release_tags()`, `_tag_times()`) only read refs.
- `grep` against a revision reads a tree.
- `_lookback()` rereads `_change_rows()` for changes the window has already sized.

Each emptying throws away every answer read so far, so the retro, and anything else that reads
under the memo, repeats work it had already done. The cost lands on every `/sdlc:retro` run.

## Outcome

- `_git_class()` skips a leading `-c <key>=<value>` pair (one or more) before reading the verb,
  so `git -c core.quotePath=false log …` is classed as `log` is.
- `tag` with `--list`, `-l`, `--contains`, `--merged`, `--no-merged` or `--points-at` and no
  name to create, and `for-each-ref`, are kept. A `tag` that creates, deletes or moves a tag
  stays a write.
- `grep` naming a revision is kept; `grep` against the working tree or the index is `pass`.
- `_lookback()` takes each change's rows from the window's own reading when that change was
  already sized, instead of reading `_change_rows()` again.
- Core's copy in `scripts/sdlc.py` matches `factory.py`'s, kept pinned by
  `test_core_s_git_class_is_the_factory_s`, extended with each new case.
- A test counts the git calls of a retrospective over a fixture and shows the eight repeats gone,
  and the class of each new argv is pinned (kept, passed or a write). `./check.sh` passes.
- **Moves O5:** a retrospective makes fewer git calls for the same figures.

## Adds or removes

It widens what the memo keeps and removes a duplicate read in `_lookback()`. Nothing underneath
can be removed instead: the classifier is the one place that decides what may be reused.

## Affected

- **Area:** the git memo, read by the retrospective, the factory and core.
- **Files & components:** `plugins/factory/scripts/factory.py` (`_git_class()`, `_GIT_KEPT`),
  `scripts/sdlc.py` (its pinned copy), `scripts/retro.py` (`_lookback()`), and
  `tests/test_factory_eval.py`, `tests/test_git_reads.py` and the retro's tests.
- **Downstream:** every command that reads under the memo; a wrong `keep` would serve a stale
  answer after a ref moved, so a write must never be classed as kept.
- **Contracts:** the pinned copy stays equal to the factory's; anything not recognised is a
  write; the scripts run on Windows.

## Constraints

- An argv the classifier doesn't recognise stays a write. Only the forms named above are kept.
- A `tag` or `-c` form that could write (a tag name to create, `-d`, `-f`, a `-c` before a
  writing verb) keeps its writing class.

## Approach

1. In `factory.py`'s `_git_class()`, strip leading `("-c", "<k>=<v>")` pairs before taking the
   verb. Add `for-each-ref` to `_GIT_KEPT`. Class `tag` as `keep` only when every argument is one
   of the listing flags (`--list`, `-l`, `--contains`, `--merged`, `--no-merged`, `--points-at`,
   `--sort=…`, `--format=…`) or a revision or pattern following one of them; any other `tag` is a
   write. Class `grep` as `keep` when it names a revision (an argument before `--` that
   `rev-parse --verify` would read, in practice the scripts' own calls, which pass one), else
   `pass`; with `--cached` or no revision, `pass`.
2. Copy the same function into `scripts/sdlc.py`'s `_git_class()`, and extend the parametrised
   `test_core_s_git_class_is_the_factory_s` with each new argv, so the two stay equal.
3. In `scripts/retro.py`, let `_lookback()` take the rows the window already read (passed in by
   its caller, keyed by the change's name) and read `_change_rows()` only for a change the window
   didn't size.
4. Add a test, in `tests/test_git_reads.py`, that counts a retrospective's git calls over a
   fixture repo and asserts no `keep` read repeats within the run, failing on today's code with
   the eight repeats.
5. Take in nit 2026-12-18-7: in `factory.py`, wrap each `words_path.unlink()` that follows a
   written row (`tell`'s and `instruct`'s) in `contextlib.suppress(OSError)`, so a failed removal
   can't crash the command after the line is recorded and make the person send it twice.

Nits taken in: 2026-12-18-7.
