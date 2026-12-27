The put-back no longer removes anything through a symlink, and no longer crashes on a directory: it now refuses and names the path. I re-ran each command on its own; the full gate passed again (it ran remotely), and nothing is committed.

## What changed

There was one slice, in `plugins/factory/scripts/train.py`:

- **`_left_refusal(tree, path)`** says why the put-back won't remove a left path, without touching anything. It refuses when:
  - a parent folder inside the worktree is a symlink or not a folder;
  - the path's real location is outside the worktree;
  - the path is itself a folder.

  A missing path or parent is fine, since there is nothing to remove. A symlink at the path itself is allowed and removed as a link, never followed.
- **`_remove_left(tree, path)`** runs that check, then deletes the path. Any `OSError` becomes a reason naming the path, so it never escapes as a traceback.
- **`_clear()`** checks every path it would remove before it does anything else, so a refusal leaves the worktree as it was. It then removes them with `_remove_left()`. Its refusals start "couldn't clear the edits outside its folder: …", next to git's own refusals.
- **`_give_back()`** removes paths with `_remove_left()` too. If any is refused, its message says "…, and couldn't give them all back: <why, naming each path>". Its other messages are unchanged.

## Tests added (`tests/test_train.py`)

- **`test_a_put_back_never_removes_through_a_symlinked_parent`**: `a` is a committed symlink to a folder outside the worktree, and `a/b` is a left path. `_clear()` refuses, naming `a/b`, and the outside file survives. A left path listed before it, `0.txt`, is untouched, so nothing is removed before every path is checked. `_give_back()` says it couldn't give them all back, naming `a/b`. A symlink `l` as a left path is removed as a link, and its target survives.
- **`test_a_left_path_turned_directory_gives_a_why_not_a_traceback`**: a left path `d` that is a folder with a file in it. `_clear()` returns a reason, `_give_back()` says it couldn't give them all back, and `d/f` survives.

Both failed against the old code for the expected reasons: the first got `None` back and the outside file was deleted, the second raised `PermissionError` from `unlink`.

**Breaking the code to prove each test can fail.** All edits were put back with Edit afterwards, and the tests are green again.
- **Symlinked parent.** Disabling the symlink check alone left the test green, because the outside-the-worktree check still caught it. With both disabled, it went red on `assert why and "a/b" in why`, which got `None`.
- **Check every path first.** Making `_clear()`'s up-front check loop over nothing sent the symlink test red on "nothing removed before every path was checked". The check then moved ahead of the `checkout` of the other paths, so a refusal changes nothing.
- **Directory.** Disabling the folder check alone left the test green, because the `OSError` catch still caught it. With the catch also narrowed, it went red with the `PermissionError` traceback the bug describes.

**Tests run:** the 2 new tests plus 634's put-back tests gave 13 passed. ruff check and ruff format were clean on both files. The full gate, `factory.py check 639`, passed: its remote run reported "Remote gate passed".

There is no `plan.md` and nothing left in `notes.md`.

**Docs:** no doc lists or describes `_clear()` or `_give_back()` (the negated search below finds none), so none needed changing.

- UNTESTABLE: none
- FINDING: The remote gate warned on both of this round's runs that the gate mirror's Actions budget runs out today, 2026-12-27, before the month resets. Raising it by about $163 would last to 2027-01-01. After that, round gates fall back to this machine.

No SKIP REVIEW lines: the diff touches `train.py`, which is sensitive, so the full panel runs.

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_train.py -k "symlinked_parent or turned_directory or put_back or eject_carries or eject_never_commits or left_edits or refused_reset or amend_record_leaves"
$ uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py
$ uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
$ ! git grep -n "_clear()\|_give_back()" -- docs README.md plugins/factory/README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 639
```
