VERDICT: PASS

## Notes

**Scope.** I traced one trust boundary: what the factory's landing pushes compared with what the leak scan reads. The leak scan is the gate that keeps the main checkout's private `.sdlc/terms.local` terms out of a public push. The other two nits change no runtime code. The diff only touches `train.py`'s `pushed_leaks()` and the new `_pushed_texts()`, plus two tests and two doc paragraphs.

**STRIDE on the leak scan (information disclosure is the threat that matters):**
- **Before the change:** a committed symlink was read by what it points at, and a broken one wasn't read at all. A committed hit hidden by a clean working-tree edit got past the scan. Either way, private text could go out in the push.
- **After the change:** each path is read twice and the hits are combined.
  - Once from the commit, with `cat-file blob HEAD:<rel>` through `factory._git_call`. That is argv with no shell, under `git_env()`, and `HEAD:`-prefixed, so a path can't be read as an option. For a symlink this reads the link text git stores.
  - Once from the working tree, as before.
  - The file list is now `fork..worktree` plus `fork..HEAD`, so a file changed only in the commit is listed too.
  - Merging the two reads means the scan can only find more than before, never less, which is what the intent requires.
- **Fail-closed holds:** if either listing fails, the scan still returns `UNLISTED`. A path that can't be read either way (deleted, a submodule gitlink, not UTF-8) is skipped, as `forbidden_lines()` skips one, so no hit is lost. Decoding is strict UTF-8, and the `UnicodeDecodeError` is suppressed for that file alone. The output is still only `path:line`, never the text.
- **Memo:** `cat-file … HEAD:` is a `keep` read under `git_memo()`, stored under the literal name `HEAD`. That is the same exposure the existing `merge-base base HEAD` read already has, and not new.

**Low (no change needed here):** `_pushed_texts()` keeps the working-tree read, which follows symlinks. A committed link to a FIFO or to a very large file outside the repo could stall the gate, or exhaust its memory. It can't leak anything, since only line numbers come out. This was already true before 610, and keeping the read is what the "never lose a hit" constraint requires. If it's ever hardened, the fix is to skip non-regular targets with an `is_file()` check after resolving.

**The other two nits:**
- **2026-12-26-31:** `issue_drop()` already filters overflow comments by `register_github.TRUSTED` (`scripts/sdlc.py:9618–9622`), and its test exists. So the builder correctly built nothing for it.
- **2026-12-26-23:** `_post_once()`'s `there()` skip is kept, and only a test was added. Keeping the skip doesn't widen any trust. D3, where `there()` matches any earlier verdict, is a correctness concern that the builder left in `notes.md`, not a security one.

**Secrets and artifacts:** the tests use the `TERM` fixture constant. No home path, bare change number or term appears in the diff or the docs.

**What I checked and ran:**
- Read the intent, plan, decisions, notes, the diff and the round-1 gate record (PASS, round scope).
- Read `_git_call`, `_git_z` and `_git_class` (the memo rules) and the `leak_scan()` caller.
- Ran these tests in the foreground with 2 workers: `test_the_leak_scan_reads_what_the_landing_pushes` (3 cases), `test_a_pushed_file_list_git_cannot_give_is_a_hit`, `test_a_stopped_verdict_posts_once` and `test_a_drop_s_reason_is_read_from_a_member_s_comment_alone`. All 6 passed.

**Done well:** the symlink test checks that the working tree reads clean before it checks the scan, so it shows the working-tree read alone would miss the hit.
