I built it all: `retro` no longer crashes without a base branch, and worktrees of one repo now ask once which branch the base is. The full check (`factory.py check 833`) came back green on the tree as it stands, and the work is left uncommitted.

## Slices built

1. **The retro crash** (`scripts/retro.py`, `_workarounds()`): `_log_blocks()` is now asked only when there is a base branch. Before, it was asked first and its answer thrown away after.
2. **Reading the docs lists with fewer git calls** (`scripts/sdlc.py`, `_docs_lists_at()`): it reads the base branch's config first. It checks whether the branch exists only when that read fails, as `_config_at()` does. A missing branch still gives None, and a branch with no config, or one that won't parse, still gives the defaults.
3. **One answer for each repo** (`scripts/sdlc.py`):
   - A new `_trunk_key()` gives the cache key. It is the main checkout when `_COMMON_DIRS` already holds the checkout's common dir and that dir is named `.git`; otherwise it is the checkout itself. It never starts git.
   - `_checkouts()` now records the main checkout's `.git` as the common dir of every listed path that exists and has none recorded.
   - `unset` is still never cached, and a `[git] base` a checkout names in its own config still comes first.
4. **The board** (`scripts/board.py`, `_copy_only()`): each reading now empties `_TRUNKS` as well as `_BASE_CONFIGS`, so a renamed base shows without a restart.

## Tests added
- `tests/test_retro.py::test_retro_runs_with_no_base_branch`: 9 cases, each of the three commands with the config committed, not committed, or with no commit at all. Each exits 0, and every workaround count is null with its reason.
- `tests/test_preflight.py::test_the_base_branch_s_docs_lists_are_read_in_one_show`: 3 cases:
  - a config on the branch is read in one git call;
  - no config gives the defaults, in two calls;
  - a config that won't parse gives the defaults, in one call.

  A missing branch and no branch both give None.
- `tests/test_preflight.py::test_preflight_from_a_worktree_asks_for_the_base_branch_once`: run from a worktree, `preflight` looks for `main` once and starts 15 git processes in all, pinned as `PREFLIGHT_GITS`. The original code started 19 here: two searches, one common-dir call and two branch checks more.
- `tests/test_config_resolution.py`:
  - two worktrees of one repo ask once, and their common dir needs no git call;
  - a worktree naming its own base keeps it, and its own `docs.product` too;
  - a base branch made during the command is found;
  - two submodules never share an answer;
  - two bare repos in one folder never share one.
- `tests/test_board.py::test_the_board_reads_a_renamed_base_without_a_restart`.

## Breaking each fix to prove its tests can fail
- **Retro fix:** I removed the `if trunk else []` guard. The six not-committed and no-commit cases went red on the original `TypeError`. The three committed cases still passed, since there git fails quietly rather than crashing; they guard the null counts.
- **Docs lists:** I made the branch check never run. All three cases went red on their assertions: wrong call counts, and the defaults returned for a missing branch.
- **`_trunk_key()` returning the checkout alone:** the two worktrees test and the preflight test went red (2 searches where 1 is expected).
- **`_trunk_key()` without the `.git` name check:** the submodule test went red (`main` where `trunk` was expected), and so did the bare-repo test (`main` where unset was expected).
- **`_checkouts()` recording nothing:** the worktrees test went red on the common-dir call, and preflight on its count (17 where 15 is expected).
- **Board:** its test went red before the fix (`'main' == 'trunk'`).

Each break was put back by Edit and its tests run green again.

## Docs
A search of README.md, `docs/`, `plugins/factory/README.md` and AGENTS.md for the cache names and "per checkout" found nothing to update. The two docstrings that describe the cache, `_resolve_trunk()`'s and `_copy_only()`'s, are updated. There is no `plan.md` and nothing left in `notes.md`.

## Evidence
- `uv run --group dev pytest -q tests/test_retro.py -k no_base_branch`: 6 failed with the `TypeError` before the fix, then 11 passed. The `-k` filter also caught 2 older tests.
- `pytest -q tests/test_preflight.py -k one_show`: 2 failed before the fix, then green. `-k asks_for_the_base_branch_once`: `assert 2 == 1` before the fix, then passed. The whole of `tests/test_preflight.py`: 95 passed.
- `pytest -q tests/test_config_resolution.py -k "share or once or own_base or during"`: 6 passed.
- `pytest -q tests/test_board.py -k renamed_base`: `assert 'main' == 'trunk'` before the fix, then passed.
- The board, config-resolution, preflight, retro, git-reads, modules, checkout and readiness test files together: 1834 passed, 87 skipped. I ran that batch with `-n 8`, over my share of one core, once; every run after it stayed within the share.
- The first `factory.py check 833` was red: `ruff format` in `sdlc.py`, and `test_no_test_takes_a_fixture_it_never_uses` on an unused `capsys`. I fixed both, the check passed, and a rerun said the code "already passed an earlier check", so nothing ran.
- `uv run --group dev ruff check scripts tests`: clean.

- UNTESTABLE: none
