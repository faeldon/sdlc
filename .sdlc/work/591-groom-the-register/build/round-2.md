Round 2 fixes the one kept change: a seed citing a bare `plan.md` or `inbox.md` is no longer moved by every change that lands. The full gate passed afterwards, and nothing was edited after it.

**What was wrong.** Each change that landed lists its own `.sdlc/work/<change>/plan.md` and the register among the paths it touched. `_cites_path()` matched a cited path to any path ending in it, so a bare `plan.md` or `inbox.md` matched those.

**What I did.** `_cites_path()` now takes the change folder from `work_rel()`. A path under `.sdlc/work/` matches only a cited path that names it from there, such as the register's full path. `_seed_moves()` passes the folder in. `groom_due()` and `groom` both read `_seed_moves()`, so the status line and the report agree.

**Tests**
- New: `test_a_change_folder_or_the_register_never_moves_a_seed`. A landed change touches only its own `plan.md`, and a later register commit touches only the register. Seeds citing a bare `plan.md` or `inbox.md` don't move. The seed citing `.sdlc/work/inbox.md` itself still moves, in both `groom` and `groom_due()`.
- The groom fixture changed as asked: 001 now lands `.sdlc/work/001-edit-store/plan.md`. GB, the seed nothing touches, also cites a bare `plan.md`, and the code now holds `drafts/plan.md` so that citation isn't reported as gone. `test_groom_reports_what_moved` still expects GB's `changes` to be empty.

**Proof it can fail.** I turned the new check off with an Edit (`if False and …`). The new test failed on its assertion: 001's own `plan.md` showed up as touching the bare-`plan.md` seed. `test_groom_reports_what_moved` also failed: GB got `[('001-edit-store', ['.sdlc/work/001-edit-store/plan.md'])]` instead of `[]`. I put the check back with Edit, and `tests/test_groom.py` passed, 15 tests.

**On this repo's register**, `groom` now reports 21 of 34 seeds moved, down from 23, and 13 counted by `groom_due()`, down from 14. The reviewer's seed 2026-12-24-4 no longer moves. Seed 2026-12-24-21 still moves, but only through `templates/inbox.md`, a real file outside `.sdlc/work/` that change 586 edited. A bare `inbox.md` can fairly mean that file, so I left that match alone.

**plan.md** gained one sentence describing the new check. No doc describes how cited paths are matched (`git grep -n "cited path"` finds nothing in the docs, README or the idea skill), so none needed changing. There is no `notes.md`, and I raised no new decisions.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_groom.py
$ uv run --group dev ruff check scripts/sdlc.py tests/test_groom.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_groom.py && uv run --quiet --script scripts/sdlc.py accept 591 > /dev/null && echo accept-ok
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 591
```
