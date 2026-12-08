I checked that all three kept changes were made. Writing the review now.

VERDICT: PASS

No Critical or High findings. This round's rework adds two test changes and one new test. The only runtime change is a rule in `_git_class()` that stops the memo from keeping a read of the index (a `:<path>` argument). That makes the memo keep less, so it adds no new place where untrusted data enters or that it can reach.

## Notes

**Trust boundaries (rework only):**
- **What goes into git:** only argvs the factory builds itself, as in round 1. `_git_call()` still uses the list form, never `shell=True`, and passes `encoding="utf-8"`. No input reaches it that it didn't have before.
- **Tampering, or acting on an old answer:** this is still the main risk, as in round 1, and the rework narrows it:
  - `show`, `rev-parse` and `cat-file` with an argument starting with `:` (the index's `:<path>` and `:<n>:<path>`) are now `pass`, so git runs them every time.
  - `diff` is kept only when it names exactly two revisions with no `..` and no `--cached`. A one-revision `diff` still compares against the working tree, so it is never kept.
  - Reads that name a ref (`HEAD:<path>`) are still kept. That is right: they depend on refs and objects alone, and any write through `_git_call` or `_sdlc()` empties the memo first.
- **Repudiation, information disclosure, denial of service, elevation of privilege:** nothing changes in this round.
- **Destructive operations:** none added or moved.

**Kept changes, each done:**
- `tests/test_train.py:2654` (`test_train_run_ejects_a_gate_fault_and_lands_the_rest`): it now runs two changes and the first one is faulty (`check="test ! -f aa.txt"`, `n=2`). It ejects `trees[0]`, asserts `landed == [trees[1].name]` and that change two's `Close` is the base tip, and the docstring is updated. Rule 147 R5 is pinned for `train --run` again.
- `tests/test_train.py:2535` (`test_train_run_stops_at_a_kept_change_and_resumes`): the reviewer now keeps a change in change one. After the person's `--eject`, the resumed loop lands change two and lists change one's ejection with cause `review`.
- `tests/test_train.py:4134` (`test_the_memo_never_keeps_a_working_tree_or_index_read`): new and marked `portable`. Inside one `git_memo()` it reads `status --porcelain`, `ls-files`, `diff --name-only HEAD`, and `show`, `rev-parse` and `cat-file` of `:.gitignore`. It then changes the working tree and the index with the test's own `_git`, reads each again and asserts each answer changed. It covers the spec's Boundaries rule ("Never: memoise a working-tree or index read") and the new `:<path>` rule too.

**Low (carried from round 1, not a CHANGE):** a `log` with no revision is still kept, though it reads `HEAD`. It is safe because only a write moves `HEAD`, and every write empties the memo first.
- NIT: plugins/factory/scripts/factory.py:546: `log` is kept even with no revision, which reads `HEAD`; this relies on every write emptying the memo first rather than on the spec's "log with an explicit revision" — require a revision before keeping it, or say so in the docstring {robustness S low}

**What's done well:** the new index rule is checked before the `_GIT_KEPT` lookup, so a `show :path` can never be kept by mistake. The new test changes the tree and index without `factory._git`, so it actually checks the memo rather than passing because a write emptied it.

**What I checked:** I read my round-1 review, the `factory.py` diff (the memo, `_git_class()`, `_git_call()`, `load_config()`, `_sdlc()`), the three reworked or new tests, and the round-2 gate record (`build/round-2.gate.md`: `GATE: PASS`). I grepped the factory's `diff` calls for ones that compare against the working tree or index (a one-revision diff, `--cached`, `--no-index`): each is treated as `pass`, and none uses `--no-index`. I did not run the gate.
