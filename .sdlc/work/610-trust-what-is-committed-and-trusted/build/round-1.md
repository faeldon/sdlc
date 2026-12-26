The leak scan now reads what the landing actually pushes, and the full gate passed. Of the other two nits, one was already fixed by an earlier change and the other's skip turned out to be reachable, so it stays. All of it is uncommitted in the worktree.

**The leak scan (2026-12-26-32), in `plugins/factory/scripts/train.py`.** `pushed_leaks()` now lists the files from the branch point to `HEAD` as well as those against the working tree. A new `_pushed_texts()` reads each file two ways: as `HEAD` commits it (`git cat-file blob HEAD:<path>` through `factory._git_call()`, so `git_env()`), and as the working tree holds it. A line is refused if it hits in either, so reading the commit only adds hits, as the intent's constraint asks. A landing gate always runs on the change's stacked commit, so `HEAD` is the content that gets pushed.

**The drop reader (2026-12-26-31): nothing to build.** `issue_drop()` has kept only `TRUSTED` authors' overflow comments since 590's patch (R1), and `test_a_drop_s_reason_is_read_from_a_member_s_comment_alone` already tests it. `scripts/sdlc.py` is unchanged.

**`_post_once()`'s `there()` (2026-12-26-23): kept, because a test reaches it.** A verdict comment that lands but loses GitHub's answer stays `sending` in the send record. On the rerun, `there()` finds it and nothing is posted twice. The skip is needed here, unlike in `_Run.once()`, because no fresh read of GitHub happens before `_post_once()`. Under a lagging listing `there()` can't see the post either, so that rerun posts again, the same limit 587's test records. `scripts/register_github.py` is unchanged. The change's title still says "an unreachable skip goes", which is now wrong; you may want it reworded.

**Tests added, and how each was proved able to fail:**
- `tests/test_train.py::test_the_leak_scan_reads_what_the_landing_pushes`:
  - `[symlink]`: a committed symlink whose stored target holds a term. Red before the change.
  - `[dirty]`: a clean working tree over a committed hit. Red before the change.
  - `[uncommitted]`: a term only in the working tree. Green before and after; it guards "never lose a hit".
- Leak scan, committed read: I disabled the `HEAD` blob read and `[symlink]` and `[dirty]` failed on their asserts; restored, all green.
- Leak scan, no hit lost: I emptied the working-tree read and `[uncommitted]` failed on its assert; restored, green.
- `tests/test_register_github.py::test_a_stopped_verdict_posts_once`: I removed the `there()` skip and the test failed with the verdict posted twice; restored, green.
- Trusted drop comments (existing test): I removed the `TRUSTED` filter and the drop test failed; restored, green.

**Named runs:** the 6 leak-scan tests (3 new, 1 existing, and the 594 integration test's 2 cases) passed, plus `test_a_stopped_verdict_posts_once` and the drop test (2 passed) and `tests/test_modules.py` (204 passed). The first full `check` was red on one lint, SIM105 in `_pushed_texts()`. I switched it to `contextlib.suppress`, and the second `check` passed.

**Docs:** `docs/REFERENCE.md` and `plugins/factory/README.md` both describe the landing's scan; each now says it reads the committed text (a symlink's target as git stores it) and the working tree's.

**`plan.md`:** written, since the Approach names three files. It records that `sdlc.py` and `register_github.py` need no edit.

**`notes.md`:** one item left open. `there()` matches too much. In `post_verdict()` it is any verdict on the issue, and in `post_notes()` any notes for the entry. So if a run stops before a new verdict is posted, on an issue that already has an older verdict, the rerun takes the old one for the new and never posts it. That fix is outside the named function.

- FINDING: Nit 2026-12-26-31 was already done by 590's patch round (R1), test included, so this change builds nothing for it.
- FINDING: `_post_once()`'s `there()` skip is reachable and stays; `test_a_stopped_verdict_posts_once` shows it. The change's title says it goes.
- FINDING: `there()` in `post_verdict()` and `post_notes()` matches any earlier verdict or notes, not the one being posted, so a stopped re-triage of an issue that already has a verdict can lose the new verdict. Left in `notes.md`.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py -k "leak_scan_reads_what or pushed_file_list_git or term_in_a_pushed_file"
$ uv run --group dev pytest -q tests/test_archive.py tests/test_register_github.py -k "test_a_drop_s_reason_is_read_from_a_member_s_comment_alone or stopped_verdict_posts_once"
$ uv run --group dev pytest -q tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py tests/test_register_github.py
$ git grep -n -i "terms.local" -- README.md docs plugins/factory/README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 610
```
