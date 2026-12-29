VERDICT: PASS

## Notes

**Trust boundaries the change touches.** This change only rearranges git reads in close and the retrospective, and adds no writes. These are the boundaries it reaches:

- **Text committed to the repo.** That covers commit bodies, intents, records, and file names an `ls-tree` lists. This text now goes to git on stdin (`_blobs()` → `cat-file --batch`) as well as in argv.
- **The base branch's config.** `git.base` and the release tag globs reach `_tags_holding()`'s `rev-list` and `tag --list`.
- **Other host repos.** `read_host()` reads them, and `test_retro_hosts.py` now also allows `cat-file` there.

I ran STRIDE over each boundary and found nothing that can be exploited.

- **Injection into `cat-file --batch` (tampering).** `--batch` has no command mode, so each line on stdin can only name an object. A spec holding `\n` would break the one-line-per-spec framing, but it goes to `_git(root, "show", spec)` instead (`scripts/sdlc.py`, `_blobs()`). The same goes for a `:`-prefixed index spec.
  - The parser keys on git's header. A `missing` or `ambiguous` answer always ends in that word, so a file name shaped like a header can't fake a size and shift the next answer. The R5 test covers a blob holding a header-shaped line.
  - The process runs as an argv list with `git_env()` and no shell.
- **Option injection through argv.** `_bodies()` passes only shas from the walk's `%P` field, which are hex. `_tags_holding()` passes `trunk` as `rev-list`'s positional argument, the same config value the old code already passed to git. No new value from outside reaches argv.
- **NUL framing in `_walk()` (D3).** Git's pretty formatter writes `%B` and `%s` as C strings, so a commit body can't put a NUL into the `-z` output and shift fields. A crafted commit object therefore can't make `parents` attacker text that then reaches `_bodies()`'s `git show`.
- **Decoding (denial of service).** `_batch()` decodes strictly. `_git()` does the same (`encoding="utf-8"` with no `errors`, `scripts/sdlc.py:1282`). So a non-UTF-8 blob raises exactly as before, which the R5 test pins.
- **Host repos.** `cat-file --batch` runs no textconv, filter or hook, so the retrospective's reads of a host repo run no more of that repo's commands than `git show` did.
- **Destructive operation: `_step_delete_branch()`.**
  - The writes are the same as before: `branch -d`, then `update-ref -d` on the start ref and the resolve refs.
  - Deletion is now narrower. The old code deleted whatever `rev-parse --verify` resolved from a name. The new code deletes a ref only if it is in both the `for-each-ref` listing and `named`, so a ref under the name or a sibling branch's ref is never touched.
  - Git refuses `*`, `?` and `[` in ref names, so the branch name can't act as an `fnmatch` pattern.
  - A failed `branch -d` still returns before anything else is deleted, and `_forget_proposal()` still runs only after a clean delete. The test passes: `test_delete_branch_lists_its_refs_in_one_reading`.
- **Kept text in close (R17).** `_step_verify()` runs after `_step_merge()` (`closing.py:1665`). It keys the kept intent and `entries.md` to the branch's full commit id, so every later reader sees one commit. Before, each reader read the branch by name and could see a different commit if the branch moved. The `Close` commit's register edits are now tied more tightly to what was read, never more loosely. Nothing read before the lock is reused after it (R18).
- **The register read once (R1).** The plan's `was` now comes from the first read, so `write()`'s changed-since check covers a slightly longer window. As the spec says, that is stricter. The issues backend still reads GitHub fresh.
- **Memo (R6).** `_blobs()` uses its own keys inside `_GIT_MEMO`, only on the main thread. A write clears them with the rest, so no answer outlives `git_memo()`.
- **Secrets and dependencies.** No secret, log line or new dependency is added.
- **Low (performance, not security).** `_review_at()` now builds a fresh `_records_at()` and batches every fixed record path just to get `findings.md`. Outside a memo, each call reads around 19 blobs where it used to read one. There's no exposure, and inside `retro()` the memo absorbs it.

**Done well.** The `\n` and `:` fallbacks keep the stdin framing safe. The ref deletion now needs an exact match. The kept reads are keyed to a full commit id instead of a branch name, which closes the window where readers could see different commits.

**What I checked and ran:**
- Read the intent, the spec, `decisions.md` (D1–D3, all open defaults, none touching security) and the full diff of `scripts/sdlc.py`, `scripts/closing.py` and `scripts/retro.py`.
- Read the gate record `build/round-1.gate.md`: PASS, Scope: round.
- Ran `tests/test_archive.py::test_delete_branch_lists_its_refs_in_one_reading` and the `_blobs` and batch tests in `tests/test_retro.py` on one worker: 9 passed.
